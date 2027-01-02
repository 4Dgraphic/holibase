"""
Read everything the generated pages need from the database into one JSON file.

    DATABASE_URL=postgresql://... python web/snapshot.py      # writes web/.cache/snapshot.json

Read-only: the connection runs in a read-only transaction. The school calendars are read one country
at a time, so no single statement runs into the database's statement timeout.
The pages are built from this file by web/build.py, so the site stays fully static.
"""
import datetime as dt
import json
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).parent

# Languages the generated pages are translated into, per country (see generate.py).
SCHOOL_LANGS = {"DE": ["de"], "AT": ["de"], "CH": ["de", "fr", "it"], "FR": ["fr"], "BE": ["fr", "nl"], "NL": ["nl"],
                "LU": ["fr", "de"], "LI": ["de"], "ES": ["es"], "IT": ["it"], "SM": ["it"], "PL": ["pl"], "PT": ["pt"],
                "CZ": ["cs"], "SK": ["sk"], "RO": ["ro"], "MD": ["ro"], "MX": ["es"]}
_ES = ["ES", "MX", "AR", "CL", "CO", "PE", "VE", "EC", "GT", "CU", "BO", "DO", "HN", "PY", "SV", "NI", "CR", "PA", "UY"]
PUBLIC_LANGS = {"DE": ["de"], "AT": ["de"], "CH": ["de", "fr", "it"], "LI": ["de"], "LU": ["de", "fr"],
                "FR": ["fr"], "BE": ["fr", "nl"], "MC": ["fr"], "NL": ["nl"],
                **{cc: ["es"] for cc in _ES}, "IT": ["it"], "SM": ["it"], "VA": ["it"], "PL": ["pl"],
                "PT": ["pt"], "BR": ["pt"], "AO": ["pt"], "MZ": ["pt"], "CZ": ["cs"], "SK": ["sk"], "RO": ["ro"], "MD": ["ro"]}


def lang_case(column: str, mapping: dict) -> str:
    """SQL expression: the languages of a country code as a text[]."""
    whens = " ".join(f"when '{cc}' then array[{', '.join(repr(l) for l in ls)}]" for cc, ls in mapping.items())
    return f"(case {column} {whens} else array[]::text[] end)"

OUT = ROOT / ".cache" / "snapshot.json"

# One row per school calendar scope (region, zone, district) with its periods, calendars and
# the public holidays of the same region. Window: the current and next school years.
SCOPES_SQL = """
with scopes as (
  select distinct c.country_code::text as cc, c.subdivision_code as sub, c.authority_id as auth
    from public.school_calendars c
   where c.status = 'confirmed' {filter}
)
select coalesce(json_agg(x order by x->>'cc', x->>'sub', x->>'auth_name'), '[]'::json) from (
  select json_build_object(
    'cc', s.cc,
    'sub', s.sub,
    'auth', s.auth,
    'auth_name', a.name, 'auth_city', a.city, 'auth_kind', a.kind, 'auth_sub', a.subdivision_code,
    'auth_students', a.student_count, 'auth_ids', a.external_ids,
    'sub_name', sd.name,
    'periods', (select coalesce(json_agg(h order by h.start_date), '[]'::json)
                  from public.get_school_holidays(s.cc, %(from)s, %(to)s, s.sub, s.auth, 'en') h),
    'calendars', (select coalesce(json_agg(k order by k.school_year), '[]'::json)
                    from public.get_school_calendars(s.cc, %(from)s, %(to)s, s.sub, s.auth) k),
    'public', (select coalesce(json_agg(p order by p.date), '[]'::json)
                 from public.get_public_holidays(s.cc, %(today)s, %(year_ahead)s, coalesce(s.sub, a.subdivision_code), 'en') p),
    'l10n', (select coalesce(json_object_agg(l, json_build_object(
                'periods', (select coalesce(json_agg(h order by h.start_date), '[]'::json)
                              from public.get_school_holidays(s.cc, %(from)s, %(to)s, s.sub, s.auth, l) h),
                'public', (select coalesce(json_agg(p order by p.date), '[]'::json)
                             from public.get_public_holidays(s.cc, %(today)s, %(year_ahead)s, coalesce(s.sub, a.subdivision_code), l) p))), '{{}}'::json)
               from unnest({school_langs}) l)
  ) as x
    from scopes s
    left join public.education_authorities a on a.id = s.auth
    left join public.subdivisions sd on sd.code = coalesce(s.sub, a.subdivision_code)
) q
"""

# Nationwide public holidays per country, this year and next.
PUBLIC_SQL = """
select coalesce(json_agg(x order by x->>'cc'), '[]'::json) from (
  select json_build_object(
    'cc', c.code::text,
    'default_language', c.default_language,
    'subdivisions', (select count(*) from public.subdivisions s where s.country_code = c.code),
    'holidays', (select coalesce(json_agg(p order by p.date), '[]'::json)
                   from public.get_public_holidays(c.code::text, %(y0)s, %(y1)s, null, 'en') p),
    'l10n', (select coalesce(json_object_agg(l, (select coalesce(json_agg(p order by p.date), '[]'::json)
                from public.get_public_holidays(c.code::text, %(y0)s, %(y1)s, null, l) p)), '{{}}'::json)
               from unnest({public_langs}) l)
  ) as x
  from public.countries c {filter}
) q
"""

# Public holidays of every state (DE) and canton (CH) for the bridge day pages (bridge.py): this year and next,
# plus the January after, so that the turn of the year is complete. "optional" are the Swiss days that are not
# legal holidays but treated like one (Easter Monday in Zug). Austria has the same holidays in every state, so it is one
# region: the whole country, with no subdivision.
BRIDGE_LANGS = {"DE": ["de"], "AT": ["de"], "CH": ["de", "fr", "it"]}
BRIDGE_SQL = """
select coalesce(json_agg(x order by x->>'sub'), '[]'::json) from (
  select json_build_object(
    'cc', s.country_code::text, 'sub', s.code, 'sub_name', s.name,
    'holidays', (select json_object_agg(l, (select coalesce(json_agg(p order by p.date), '[]'::json)
                    from public.get_public_holidays(s.country_code::text, %(y0)s, %(bridge_to)s, s.code, l, array['public', 'optional']) p))
                   from unnest({bridge_langs}) l)
  ) as x
  from (select country_code, code, name from public.subdivisions where code ~ '^(DE|CH)-[A-Z]{{2}}$'
        union all
        select code, null, null from public.countries where code = 'AT') s
  where s.country_code = any(%(bridge_ccs)s)
) q
"""


def fetch(dsn: str, countries: list[str] | None = None) -> dict:
    import psycopg

    today = dt.date.today()
    params = {
        "today": today,
        "from": today - dt.timedelta(days=200),
        "to": today + dt.timedelta(days=760),
        "year_ahead": today + dt.timedelta(days=365),
        "y0": dt.date(today.year, 1, 1),
        "y1": dt.date(today.year + 1, 12, 31),
        "bridge_to": dt.date(today.year + 2, 1, 31),
        "bridge_ccs": [cc for cc in BRIDGE_LANGS if not countries or cc in countries],
    }
    f_scopes = "and c.country_code = any(%(cc)s)" if countries else ""
    f_public = "where c.code = any(%(cc)s)" if countries else ""
    if countries:
        params["cc"] = countries
    with psycopg.connect(dsn) as conn:
        conn.read_only = True
        with conn.cursor() as cur:
            # The role's default timeout (about 2 minutes) is meant for API requests, not for this batch read.
            cur.execute("set local statement_timeout = '10min'")
            cur.execute(f"select distinct c.country_code::text from public.school_calendars c where c.status = 'confirmed' {f_scopes} order by 1",
                        params)
            scopes = []
            sql = SCOPES_SQL.format(filter="and c.country_code = %(one)s", school_langs=lang_case('s.cc', SCHOOL_LANGS))
            for (cc,) in cur.fetchall():
                t = time.monotonic()
                cur.execute(sql, {**params, "one": cc})
                rows = cur.fetchone()[0]
                scopes += rows
                print(f"  {cc}: {len(rows)} scopes, {time.monotonic() - t:.1f}s", flush=True)
            scopes.sort(key=lambda x: (x["cc"], x["sub"] is None, x["sub"] or "", x["auth_name"] is None, x["auth_name"] or ""))  # as before: nulls last
            cur.execute(PUBLIC_SQL.format(filter=f_public, public_langs=lang_case('c.code::text', PUBLIC_LANGS)), params)
            public = cur.fetchone()[0]
            cur.execute(BRIDGE_SQL.format(bridge_langs=lang_case('s.country_code::text', BRIDGE_LANGS)), params)
            bridge = cur.fetchone()[0]
            cur.execute("select public.get_coverage()")
            coverage = cur.fetchone()[0]
    return {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "today": today.isoformat(), "scopes": scopes, "public": public, "bridge": bridge, "coverage": coverage}


def main() -> None:
    dsn = os.environ.get("DATABASE_URL")
    if not dsn:
        sys.exit("DATABASE_URL is not set")
    countries = [c.strip().upper() for c in sys.argv[1:]] or None
    data = fetch(dsn, countries)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(data, default=str, ensure_ascii=False))
    print(f"wrote {OUT.relative_to(ROOT.parent)}: {len(data['scopes'])} school scopes, {len(data['public'])} countries")


if __name__ == "__main__":
    main()

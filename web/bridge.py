"""
Bridge day pages (Brückentage, ponts, ponti): how many days off a few days of leave bring, per German state and Swiss canton,
and on one page for Austria, where the holidays are the same in every state.

    /de/brueckentage/   /de/brueckentage/deutschland/   /de/brueckentage/deutschland/bayern/
    /de/brueckentage/oesterreich/   /de/brueckentage/schweiz/kanton…   /fr/ponts/suisse/geneve/   /it/ponti/svizzera/ticino/

A "window" is an unbroken run of days off: weekends, public holidays and the working days taken as leave.
Only windows of four days or more with a public holiday on a weekday count, because any Friday off gives three days.
plan() picks the windows with the most days off in total for a number of leave days, and fills up with ordinary weeks
(5 days of leave, 9 days off) where those bring more than stretching a window.

Holidays that apply only in parts of a state or canton never count; the page lists them separately.
Checked against the list of the Swiss Federal Office of Justice (kant-feiertage.pdf) in January 2027.
"""
from __future__ import annotations

import calendar
import datetime as dt
from collections import defaultdict

from babel.dates import format_date, get_day_names, get_month_names

from bridge_i18n import HOME, PATHS as SEG, in_region, label, texts
from generate import (LANG_NAMES, Loc, REGION, breadcrumb, country_name, d, esc, faq_html, home_url, page, public_country_url, slugify,
                      subscribe_html)
from i18n import PATHS

DAY = dt.timedelta(days=1)
BUDGETS = [5, 10, 15, 20, 25, 30]
MAIN, BIG = 10, 25      # the number of leave days in titles, and the second one in the comparison
LEAD = 7                # leave that starts within a week can hardly be planned any more
MIN_LEN = 4
APP_ID = "6825718202"   # Holibase in the App Store; the link opens the store of the visitor's country
MAX_COST = 10           # longer runs are ordinary holidays with a bridge day somewhere in them
CCS = ["DE", "AT", "CH"]  # order of the countries
WEEK = (5, 9)           # an ordinary week: 5 days of leave, 9 days off

# Holidays that apply only in parts of a region: region -> [(source, German name, area text)].
# source: the region whose calendar has the date ("own" = the region's own, which is then not counted), or (month, day, names).
LOCAL = {
    "DE-BY": [("DE-SL", "Mariä Himmelfahrt", "by_mh"), ((8, 8, {"de": "Augsburger Friedensfest"}), None, "augsburg")],
    "DE-SN": [("DE-NW", "Fronleichnam", "sn")],
    "DE-TH": [("DE-NW", "Fronleichnam", "th")],
    "CH-AG": [("own", n, "ag") for n in ("Berchtoldstag", "Tag der Arbeit", "Fronleichnam", "Mariä Himmelfahrt", "Allerheiligen",
                                          "Mariä Empfängnis")],
    "CH-NE": [("own", "Fronleichnam", "ne")],
    "CH-FR": [("CH-LU", n, "fr") for n in ("Fronleichnam", "Mariä Himmelfahrt", "Allerheiligen", "Mariä Empfängnis")],
    "CH-SO": [("CH-LU", n, "so") for n in ("Fronleichnam", "Mariä Himmelfahrt", "Allerheiligen")],
    "CH-AI": [((9, 22, {"de": "Mauritiustag", "fr": "Saint-Maurice", "it": "San Maurizio"}), None, "ai")],
}
# Treated like a legal holiday in the whole canton, but missing in the library: region -> (source, German names).
CUSTOM = {"CH-SO": ("CH-LU", ("Ostermontag", "Pfingstmontag", "Stephanstag"))}


# ---------------------------------------------------------------- arithmetic

class Window:
    def __init__(self, a: dt.date, b: dt.date, leave: list[dt.date], holidays: list[dt.date]):
        self.a, self.b, self.leave, self.holidays = a, b, leave, holidays
        self.cost, self.len = len(leave), (b - a).days + 1


def windows(hol: set[dt.date], year: int, earliest: dt.date) -> list[Window]:
    """Every run of days off that needs 0 to MAX_COST days of leave in `year` and contains a holiday on a weekday."""
    free = lambda x: x.weekday() >= 5 or x in hol  # noqa: E731
    out = []
    a = dt.date(year, 1, 1) - 10 * DAY
    while a <= dt.date(year, 12, 31):
        if not free(a - DAY):  # otherwise the run would start earlier
            leave, hs, b = [], [], a
            while True:
                if not free(b):
                    leave.append(b)
                    if len(leave) > MAX_COST:
                        break
                elif b.weekday() < 5:
                    hs.append(b)
                if not free(b + DAY) and hs:
                    days = leave or hs
                    if all(x.year == year for x in days) and days[0] >= earliest:
                        out.append(Window(a, b, list(leave), list(hs)))
                b += DAY
        a += DAY
    return out


def plan(ws: list[Window], budget: int) -> tuple[list[Window], int]:
    """The windows, and the number of ordinary weeks besides, with the most days off in total for at most `budget` days
    of leave; on a tie, fewer and longer windows."""
    ws = sorted((w for w in ws if w.cost and w.len >= MIN_LEN), key=lambda w: w.b)
    if not ws:
        return [], budget // WEEK[0]
    first = min(w.a for w in ws)
    size = (ws[-1].b - first).days + 3
    by_end = defaultdict(list)
    for w in ws:
        by_end[(w.b - first).days + 2].append(w)
    # best[i][k]: (score, plan as a linked list) with every window ended before day i - 1, so that a working day follows it
    best = [[(0, None)] * (budget + 1)]
    for i in range(1, size):
        row = list(best[i - 1])
        for w in by_end.get(i, ()):
            before = best[max(0, (w.a - first).days)]
            for k in range(w.cost, budget + 1):
                s, chain = before[k - w.cost]
                s += w.len * 100 - 1
                if s > row[k][0]:
                    row[k] = (s, (w, chain))
        best.append(row)
    k = max(range(budget + 1), key=lambda k: (best[-1][k][0] + (budget - k) // WEEK[0] * (WEEK[1] * 100 - 1), k))
    out, chain = [], best[-1][k][1]
    while chain:
        out.append(chain[0])
        chain = chain[1]
    return out[::-1], (budget - k) // WEEK[0]


def highlights(ws: list[Window]) -> list[Window]:
    """For each holiday the best short (1-2 days of leave), one-week (3-5) and two-week (6-10) window, without repeats."""
    chosen = {}
    for h in sorted({x for w in ws for x in w.holidays}):
        for lo, hi in ((1, 2), (3, 5), (6, 10)):
            best = max((w for w in ws if lo <= w.cost <= hi and h in w.holidays and w.len >= MIN_LEN and w.len >= 2 * w.cost),
                       key=lambda w: (w.len - 2 * w.cost, w.len, -w.a.toordinal()), default=None)
            if best:
                chosen[(best.a, best.b)] = best
    return [chosen[k] for k in sorted(chosen)]


def base(n: int) -> int:
    """Days off when the same leave is taken as full weeks without a holiday: 5 days of leave, 9 days off."""
    return n // WEEK[0] * WEEK[1]


# ---------------------------------------------------------------- one region

class Region:
    def __init__(self, raw: dict, all_raw: dict[str, dict], scopes: list, today: dt.date):
        self.cc, self.raw = raw["cc"], raw
        self.sub = raw["sub"] or self.cc  # Austria is one region
        self.scopes = scopes              # the school calendars: one, or one per state for Austria
        self.langs = [l for l in raw["holidays"] if l in SEG]
        own_local = {n for src, n, _ in LOCAL.get(self.sub, []) if src == "own"}
        rows = [h for h in raw["holidays"]["de"] if h["name"] not in own_local]
        self.dates = {d(h["date"]) for h in rows}
        self.custom = {d(h["date"]) for h in rows if h["category"] == "optional"}
        self.names = {l: {} for l in self.langs}
        for l in self.langs:
            for h in raw["holidays"][l]:
                if d(h["date"]) in self.dates:
                    self.names[l].setdefault(d(h["date"]), h["name"])
        if self.sub in CUSTOM:
            src, wanted = CUSTOM[self.sub]
            for x, names in _rows(all_raw[src], wanted):
                self.dates.add(x)
                self.custom.add(x)
                for l in self.langs:
                    self.names[l][x] = names[l]
        self.custom -= {d(h["date"]) for h in rows if h["category"] == "public"}
        self.local = []  # (date, names per language, area)
        years = sorted({x.year for x in self.dates})
        for src, name, area in LOCAL.get(self.sub, []):
            if isinstance(src, tuple):
                self.local += [(dt.date(y, src[0], src[1]), src[2], area) for y in years[:2]]
            else:
                self.local += [(x, names, area) for x, names in _rows(raw if src == "own" else all_raw[src], (name,))]
        self.local.sort(key=lambda r: r[0])

        # In October the next year becomes the main one.
        self.year = today.year if today.month < 10 else today.year + 1
        self.years = [y for y in (today.year, today.year + 1) if y in years]
        self.windows = {y: windows(self.dates, y, today + LEAD * DAY) for y in self.years}
        self.plans = {n: plan(self.windows[self.year], n) for n in BUDGETS}

    def name(self, lang):
        return REGION[lang].get(self.sub) or self.raw["sub_name"] or country_name(self.cc, lang)

    def total(self, n):
        ws, weeks = self.plans[n]
        return sum(w.len for w in ws) + weeks * WEEK[1]

    def blocks(self, n):
        ws, weeks = self.plans[n]
        return len(ws) + weeks

    def weekday_holidays(self, y):
        return sorted(x for x in self.dates if x.year == y and x.weekday() < 5)

    def url(self, lang):
        return hub_url(lang, self.cc) + (slugify(self.name(lang), lang) + "/" if self.raw["sub"] else "")

    def school(self, w: Window, lang: str, t: dict) -> str | None:
        """Is the leave in the school holidays? None when the school calendar for these days is missing or incomplete.
        With several states: the names of the states where it is, if not all agree."""
        found = {s.name(lang): self._school(s, w) for s in self.scopes}
        if not found or None in found.values():
            return None
        if len(set(found.values())) == 1:
            return t[next(iter(found.values()))]
        yes = sorted(n for n, x in found.items() if x == "school_yes")
        return ", ".join(yes) if 0 < len(yes) <= 4 else t["school_part"]

    @staticmethod
    def _school(scope, w: Window) -> str | None:
        by_sy = defaultdict(list)
        for p in scope.periods("en"):
            if p["kind"] == "break":
                by_sy[p["school_year"]].append((d(p["start_date"]), d(p["end_date"])))
        full = {sy: ps for sy, ps in by_sy.items() if len(ps) >= 4}
        known = []
        for a, b in sorted((min(a for a, _ in ps), max(b for _, b in ps)) for ps in full.values()):
            if known and (a - known[-1][1]).days < 120:  # two school years in a row: nothing is missing in between
                known[-1] = (known[-1][0], b)
            else:
                known.append((a, b))
        if not all(any(a <= x <= b for a, b in known) for x in w.leave):
            return None
        hits = sum(any(a <= x <= b for ps in full.values() for a, b in ps) for x in w.leave)
        return "school_yes" if hits == len(w.leave) else "school_part" if hits else "school_no"


def _rows(raw: dict, german: tuple) -> list[tuple[dt.date, dict]]:
    """(date, name per language) of the holidays with these German names."""
    found = {d(h["date"]): {} for h in raw["holidays"]["de"] if h["name"] in german}
    for l, hs in raw["holidays"].items():
        for h in hs:
            if d(h["date"]) in found:
                found[d(h["date"])][l] = h["name"]
    return sorted(found.items())


# ---------------------------------------------------------------- pages

def index_url(lang):
    return f"{PATHS[lang]['prefix']}/{SEG[lang]}/"


def hub_url(lang, cc):
    return f"{index_url(lang)}{slugify(country_name(cc, lang), lang)}/"


def cap(s: str) -> str:
    return s[:1].upper() + s[1:]


def crumbs(L: Loc, cc: str, *more) -> tuple[str, dict]:
    t = texts(L.lang, cc)
    items = [(L.t("home"), home_url(L.lang))]
    if L.lang == "de":  # only German has pages for more than one country
        items += [(texts("de", "DE")["crumb"], index_url("de")), (L.country(cc), hub_url("de", cc))]
    else:
        items.append((f"{t['crumb']} {L.in_country(cc)}", hub_url(L.lang, cc)))
    return breadcrumb(items + list(more))


def app_card(t: dict) -> str:
    points = "".join(f"<li>{esc(x)}</li>" for x in t["app_points"])
    return f"""<aside class="card tile-mint app-card"><div><h2 class="h3">{esc(t['app_title'])}</h2>
<p>{esc(t['app_text'])}</p><ul>{points}</ul></div>
<div class="app-get"><a class="btn btn-dark" href="https://apps.apple.com/app/id{APP_ID}" rel="noopener">{esc(t['app_cta'])}</a>
<span class="body-s">{esc(t['app_req'])}</span></div></aside>"""


def with_banner(p: dict) -> dict:
    """Safari on iPhone and iPad shows its own banner for the app."""
    p["head"] = f'<meta name="apple-itunes-app" content="app-id={APP_ID}">'
    return p


def leave_days(L: Loc, leave: list[dt.date]) -> str:
    """Mon 30 Mar – Thu 2 Apr, Tue 6 Apr"""
    runs = []
    for x in leave:
        if runs and x - runs[-1][1] == DAY:
            runs[-1][1] = x
        else:
            runs.append([x, x])
    f = lambda x: format_date(x, L.p_noyear, locale=L.lang)  # noqa: E731
    return "; ".join(f(a) if a == b else f"{f(a)} – {f(b)}" for a, b in runs)


def region_page(r: Region, siblings: list[Region], today: dt.date, lang: str, school_url: str | None) -> dict:
    L, t = Loc(lang), texts(lang, r.cc)
    name = r.name(lang)
    lab, inr, year = label(lang, r.sub, name), in_region(lang, r.sub, name), r.year
    names = r.names[lang]
    holiday_list = lambda w: ", ".join(dict.fromkeys(names[x] for x in w.holidays))  # noqa: E731
    cost = lambda n: t["leave1"] if n == 1 else t["leave"].format(n=n)  # noqa: E731
    blocks = lambda n: t["block1"] if r.blocks(n) == 1 else t["blocks"].format(n=r.blocks(n))  # noqa: E731
    kw = dict(year=year, label=lab, in_region=inr, in_region_cap=cap(inr), n=MAIN, total=r.total(MAIN), base=base(MAIN),
              n2=BIG, total2=r.total(BIG), blocks=blocks(MAIN))
    answer = t["answer"].format(**kw)

    # ---- plans, one per number of leave days
    buttons, panels = [], []
    for n in BUDGETS:
        buttons.append(f'<button type="button" class="chip" data-budget="{n}" aria-pressed="{str(n == MAIN).lower()}">{esc(t["picker_btn"].format(n=n))}</button>')
        items = "".join(
            f'<li><span class="when">{esc(L.span(w.a, w.b))}</span>'
            f'<span class="what"><b>{esc(holiday_list(w))}</b><span>{esc(t["take"].format(days=leave_days(L, w.leave)))}</span></span>'
            f'<span class="pill pill-public no-dot">{esc(cost(w.cost))} → {esc(t["free"].format(n=w.len))}</span></li>' for w in r.plans[n][0])
        weeks, total = r.plans[n][1], r.total(n)
        if weeks:
            items += (f'<li><span class="when">{esc(t["any_time"])}</span>'
                      f'<span class="what"><b>{esc(t["week1"] if weeks == 1 else t["weeks"].format(n=weeks))}</b><span>{esc(t["week_note"])}</span></span>'
                      f'<span class="pill pill-neutral">{esc(cost(weeks * WEEK[0]))} → {esc(t["free"].format(n=weeks * WEEK[1]))}</span></li>')
        note = t["more"].format(extra=total - base(n), n=n, base=base(n))
        panels.append(f'<div data-plan="{n}"{"" if n == MAIN else " hidden"}><p class="plan-sum"><span class="numeral">{total}</span> '
                      f'<b>{esc(t["days_free"])}</b><span class="muted body-s">{esc(note)}</span></p><ul class="agenda">{items}</ul></div>')

    # ---- year calendar
    in_plans = defaultdict(list)
    for n in BUDGETS:
        for w in r.plans[n][0]:
            for x in w.leave:
                in_plans[x].append(n)
    months = get_month_names("wide", "stand-alone", locale=lang)
    dows = get_day_names("narrow", "stand-alone", locale=lang)
    head = "".join(f'<span class="dow">{esc(dows[i])}</span>' for i in range(7))
    grids = []
    for m in range(1, 13):
        offset, last = calendar.monthrange(year, m)
        cells = ['<span class="day empty"></span>'] * offset
        for i in range(1, last + 1):
            x = dt.date(year, m, i)
            if x in r.dates:
                cells.append(f'<span class="day public" title="{esc(names[x])}">{i}</span>')
            elif x in in_plans:
                cells.append(f'<span class="day{" leave" if MAIN in in_plans[x] else ""}" data-b="{" ".join(map(str, in_plans[x]))}">{i}</span>')
            else:
                cells.append(f'<span class="day{" weekend" if x.weekday() >= 5 else ""}">{i}</span>')
        grids.append(f'<div><h3>{esc(cap(months[m]))}</h3><div class="month">{head}{"".join(cells)}</div></div>')
    year_section = f"""<section class="gen-section"><h2>{esc(t['calendar'].format(year=year))}</h2>
<p class="legend"><span class="pill pill-public">{esc(t['legend_holiday'])}</span> <span class="pill pill-school">{esc(t['legend_leave'])}</span></p>
<div class="year-grid">{''.join(grids)}</div></section>"""

    # ---- tables per year, the main year first
    sections = []
    for y in sorted(r.years, key=lambda y: y != year):
        best = highlights(r.windows[y])
        parts = []
        if best:
            school = [r.school(w, lang, t) for w in best]
            with_school = any(school)
            rows = "".join(
                f'<tr><td class="num"><b>{esc(L.span(w.a, w.b))}</b><br><span class="muted">{esc(holiday_list(w))}</span></td>'
                f'<td>{esc(leave_days(L, w.leave))}</td><td class="num">{w.cost}</td><td class="num"><b>{w.len}</b></td>'
                + (f'<td>{esc(s or "–")}</td>' if with_school else "") + "</tr>" for w, s in zip(best, school))
            heads = ["th_free", "th_take", "th_cost", "th_len"] + (["th_school"] if with_school else [])
            parts.append(f"""<p>{esc(t['best_note'])}</p><div class="table-scroll"><table class="data">
<thead><tr>{''.join(f'<th scope="col">{esc(t[h])}</th>' for h in heads)}</tr></thead><tbody>{rows}</tbody></table></div>""")
        long = [w for w in r.windows[y] if not w.cost and w.len >= 3]
        if long:
            items = "".join(f'<tr><td class="num"><b>{esc(L.span(w.a, w.b))}</b></td><td>{esc(holiday_list(w))}</td><td class="num">{w.len}</td></tr>' for w in long)
            parts.append(f"""<h3>{esc(t['long'])}</h3><div class="table-scroll"><table class="data">
<thead><tr><th scope="col">{esc(t['th_free'])}</th><th scope="col">{esc(t['th_holiday'])}</th><th scope="col">{esc(t['th_len'])}</th></tr></thead>
<tbody>{items}</tbody></table></div>""")
        elif y == year:
            parts.append(f"<p>{esc(t['long_none'].format(year=y))}</p>")
        lost = [x for x in sorted(r.dates) if x.year == y and x.weekday() >= 5]
        if lost:
            txt = ", ".join(f"{names[x]} ({format_date(x, L.p_noyear, locale=lang)})" for x in lost)
            parts.append(f'<p class="body-s" style="margin-top: 16px">{esc(t["weekend"].format(year=y, list=txt))}</p>')
        if parts and (best or long):
            sections.append(f'<section class="gen-section"><h2>{esc(t["best"].format(year=y))}</h2>{"".join(parts)}</section>')

    local = [x for x in r.local if x[0] >= today and x[0].year in r.years and x[0].weekday() < 5]
    if local:
        rows = "".join(f'<tr><td class="num">{L.cell(x)}</td><td><b>{esc(n[lang])}</b></td><td>{esc(t["area"][area])}</td></tr>' for x, n, area in local)
        sections.append(f"""<section class="gen-section"><h2>{esc(t['local'])}</h2><p>{esc(t['local_note'].format(in_region=inr))}</p>
<div class="table-scroll"><table class="data"><thead><tr><th scope="col">{esc(t['th_date'])}</th><th scope="col">{esc(t['th_holiday'])}</th><th scope="col">{esc(t['th_where'])}</th></tr></thead>
<tbody>{rows}</tbody></table></div></section>""")

    # ---- questions
    faq = [(t["q_total"].format(n=n, year=year, in_region=inr),
            t["a_total"].format(total=r.total(n), blocks=blocks(n), base=base(n))) for n in (BIG, 30)]
    ones = [w for w in highlights(r.windows[year]) if w.cost == 1]
    if ones:
        top = max(w.len for w in ones)
        txt = ", ".join(f"{leave_days(L, w.leave)} ({holiday_list(w)})" for w in ones if w.len == top)
        faq.append((t["q_best"].format(year=year, in_region=inr), t["a_best"].format(len=top, list=txt)))
    wd = r.weekday_holidays(year)
    faq.append((t["q_count"].format(year=year, in_region=inr),
                t["a_count_custom" if r.custom & set(wd) else "a_count"].format(n=len(wd), year=year)))
    faq.append((t["q_rule"], t["a_rule"]))
    faq += t.get("more_faq", [])
    faq_section, faq_ld = faq_html(L, faq)

    custom = sorted(x for x in r.custom if x.year in r.years and x.weekday() < 5)
    custom_note = f"<p>{esc(t['custom'].format(list=', '.join(dict.fromkeys(names[x] for x in custom))))}</p>" if custom else ""
    # One page per country: link to the school holidays of the states instead of other bridge day pages.
    whole = not r.raw["sub"]
    chips = "".join(f'<a class="chip" href="{s.url(lang)}">{esc(s.name(lang))}</a>'
                    for s in sorted(r.scopes if whole else siblings, key=lambda s: s.name(lang)) if s is not r)
    crumb_html, crumb_ld = crumbs(L, r.cc, *([] if whole else [(name, r.url(lang))]))
    feed = t["feed"].format(label=lab)
    school_link = f'<a href="{school_url}">{esc(t["link_school"].format(label=lab))}</a> · ' if school_url else ""
    body = f"""<section style="padding-bottom: 0"><div class="wrap gen">
{crumb_html}
<p class="overline">{esc(t['overline'].format(country=L.country(r.cc)))}</p>
<h1 class="h1">{esc(t['h1'].format(year=year, in_region=inr))}</h1>
<p class="body-l answer">{esc(answer)}</p>
<p class="body-s muted">{esc(L.t('updated', date=L.day(today)))}</p>
<!--langs-->
<div class="card plan-card"><h2 class="h3">{esc(t['picker'])}</h2>
<div class="budgets">{''.join(buttons)}</div>
{''.join(panels)}</div>
{app_card(t)}
{year_section}
{''.join(sections)}
<div class="card subscribe-card"><h2 class="h3">{esc(L.t('add_title'))}</h2>
<p class="body-s muted" style="margin: 4px 0 16px">{esc(L.t('add_desc'))}</p>
<div class="subscribe">{subscribe_html(L, feed, f"/v1/public-holidays/{r.cc}.ics?{'' if whole else f'subdivision={r.sub}&'}lang={lang}", feed)}</div>
<p class="body-s" style="margin: 16px 0 0">{school_link}<a href="{public_country_url(lang, r.cc)}">{esc(t['link_public'].format(in_country=L.in_country(r.cc)))}</a></p></div>
{faq_section}
<section class="gen-section"><h2>{esc(t['how'])}</h2><p>{esc(t['how_text'])}</p>{custom_note}
<p class="body-s subtle">{esc(L.t('attribution'))} {t['src_ch'] if r.cc == 'CH' else ''}</p></section>
{f'<section class="gen-section"><h2>{esc(t["others"])}</h2><div class="chips">{chips}</div></section>' if chips else ''}
</div></section>"""
    if r.cc == "AT":
        body = body.replace("Januar", "Jänner")
    p = page(lang, r.url(lang), t["title"].format(**kw), t["desc"].format(**kw), body, nav="calendar", ld=[crumb_ld, faq_ld],
             lastmod=today.isoformat(), group=f"bridge:{r.sub}", meta_title=t["title"].format(**kw))
    p["script"] = "bridge.js"
    return p


def hub_table(L: Loc, regions: list[Region]) -> str:
    t, cc = texts(L.lang, regions[0].cc), regions[0].cc
    rows = "".join(
        f'<tr><td><a href="{r.url(L.lang)}"><b>{esc(r.name(L.lang))}</b></a></td><td class="num">{len(r.weekday_holidays(r.year))}</td>'
        + "".join(f'<td class="num"><b>{esc(t["free"].format(n=r.total(n)))}</b></td>' for n in (MAIN, BIG)) + "</tr>"
        for r in sorted(regions, key=lambda r: r.name(L.lang)))
    return f"""<div class="table-scroll"><table class="data"><thead><tr><th scope="col">{esc(t['unit_' + cc])}</th><th scope="col">{esc(t['th_weekday'])}</th>
<th scope="col">{esc(t['th_n'].format(n=MAIN))}</th><th scope="col">{esc(t['th_n'].format(n=BIG))}</th></tr></thead><tbody>{rows}</tbody></table></div>"""


def hub_page(cc: str, regions: list[Region], today: dt.date, lang: str) -> dict:
    L, t = Loc(lang), texts(lang, cc)
    inc, year = L.in_country(cc), regions[0].year
    totals = [r.total(MAIN) for r in regions]
    kw = dict(year=year, in_country=inc, in_country_cap=cap(inc), unit=t["unit_" + cc], n=MAIN, lo=min(totals), hi=max(totals))
    crumb_html, crumb_ld = crumbs(L, cc)
    body = f"""<section style="padding-bottom: 0"><div class="wrap gen">
{crumb_html}
<p class="overline">{esc(t['crumb'])}</p>
<h1 class="h1">{esc(t['hub_h1'].format(**kw))}</h1>
<p class="body-l answer">{esc(t['hub_answer' if min(totals) != max(totals) else 'hub_answer_same'].format(**kw))}</p>
<p class="body-s muted">{esc(L.t('updated', date=L.day(today)))}</p>
<!--langs-->
<section class="gen-section">{hub_table(L, regions)}</section>
{app_card(t)}
<section class="gen-section"><h2>{esc(t['how'])}</h2><p>{esc(t['how_text'])}</p>
<p class="body-s"><a href="{public_country_url(lang, cc)}">{esc(t['link_public'].format(in_country=inc))}</a></p></section>
</div></section>"""
    title = t["hub_title"].format(**kw)
    return page(lang, hub_url(lang, cc), title, t["hub_desc"].format(**kw), body, nav="calendar", ld=[crumb_ld],
                lastmod=today.isoformat(), group=f"bridge-country:{cc}", meta_title=title)


def index_page(by_cc: dict[str, list[Region]], today: dt.date) -> dict:
    L, t = Loc("de"), texts("de", "DE")
    year = next(iter(by_cc.values()))[0].year
    crumb_html, crumb_ld = breadcrumb([(L.t("home"), home_url("de")), (t["crumb"], index_url("de"))])
    parts = "".join(f'<section class="gen-section"><h2><a href="{hub_url("de", cc)}">{esc(L.country(cc))}</a></h2><div class="chips">'
                    + "".join(f'<a class="chip" href="{r.url("de")}">{esc(r.name("de") if r.raw["sub"] else texts("de", cc)["h1"].format(year=year, in_region=L.in_country(cc)))}</a>'
                              for r in sorted(rs, key=lambda r: r.name("de")))
                    + "</div></section>" for cc, rs in by_cc.items())
    title = t["index_title"].format(year=year)
    body = f"""<section style="padding-bottom: 0"><div class="wrap gen">
{crumb_html}
<h1 class="h1">{esc(title)}</h1>
<p class="body-l answer">{esc(t['index_answer'])}</p>
{parts}
{app_card(t)}
</div></section>"""
    return page("de", index_url("de"), title, t["index_desc"].format(year=year), body, nav="calendar", ld=[crumb_ld],
                lastmod=today.isoformat(), meta_title=title)


def home_card(lang: str, by_cc: dict[str, list[Region]]) -> str:
    """The card on a home page. The English one links to every country and language there is."""
    shown = {cc: rs for cc, rs in by_cc.items() if lang == "en" or lang in rs[0].langs}
    t, best = HOME[lang], {cc: max(r.total(MAIN) for r in rs) for cc, rs in shown.items()}
    if lang in ("en", "de") and len(best) < len(CCS):  # the text names all three countries
        return ""
    kw = dict(year=next(iter(shown.values()))[0].year, n=MAIN, **best)
    links = [(hub_url(l, cc), l, f"{country_name(cc, l)} ({LANG_NAMES[l]})" if lang == "en" else country_name(cc, l))
             for cc, rs in shown.items() for l in (rs[0].langs if lang == "en" else [lang])]
    buttons = "".join(f'<a class="btn btn-dark" href="{u}" hreflang="{l}" lang="{l}">{esc(name)}</a>' for u, l, name in links)
    return f"""<section class="bridge-days" id="bridge-days">
  <div class="wrap">
    <div class="card card-lg tile-coral bridge-home">
      <div>
        <p class="overline">{esc(t['overline'].format(**kw))}</p>
        <h2 class="h1">{esc(t['title'].format(**kw))}</h2>
        <p class="body-l">{esc(t['text'].format(**kw))}</p>
      </div>
      <div class="bridge-home-links">
        <div class="actions">{buttons}</div>
        <a class="body-s" href="https://apps.apple.com/app/id{APP_ID}" rel="noopener">{esc(t['app'])} <span aria-hidden="true">→</span></a>
      </div>
    </div>
  </div>
</section>"""


def generate(raws: list[dict], scopes: list, today: dt.date) -> tuple[list[dict], dict, dict]:
    """Returns (pages, links, home cards): links maps (language, region or country code) to (url, link text) for the
    other pages, home cards maps the language of a home page to its card."""
    all_raw = {r["sub"]: r for r in raws}
    own = [s for s in scopes if s.sub and not s.auth]
    by_cc = defaultdict(list)
    for raw in sorted(raws, key=lambda r: (CCS.index(r["cc"]), r["sub"] or "")):
        by_cc[raw["cc"]].append(Region(raw, all_raw, [s for s in own if (s.sub == raw["sub"] if raw["sub"] else s.cc == raw["cc"])], today))
    if not by_cc:
        return [], {}, {}
    pages, links = [index_page(by_cc, today)], {}
    for cc, regions in by_cc.items():
        for lang in regions[0].langs:
            t = texts(lang, cc)
            if regions[0].raw["sub"]:
                pages.append(hub_page(cc, regions, today, lang))
            links[(lang, cc)] = (hub_url(lang, cc), t["link_here"].format(label=Loc(lang).in_country(cc)))
            for r in regions:
                scope = r.scopes[0] if r.scopes and r.raw["sub"] else None
                pages.append(region_page(r, regions, today, lang, scope.url(lang) if scope and lang in scope.langs else None))
                if r.raw["sub"]:
                    links[(lang, r.sub)] = (r.url(lang), t["link_here"].format(label=label(lang, r.sub, r.name(lang))))
                else:  # the school holiday pages of the states link to the page of the country
                    links.update({(lang, s.sub): links[(lang, cc)] for s in r.scopes})
    langs = {l for rs in by_cc.values() for l in rs[0].langs}
    cards = {l: home_card(l, by_cc) for l in HOME if l == "en" or l in langs}
    return [with_banner(p) for p in pages], links, cards

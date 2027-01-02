"""
Texts for the bridge day pages (bridge.py): German for Germany and Austria, and German, French and Italian for Switzerland.
Swiss German is derived from German: "Ferientage" instead of "Urlaubstage", and no "ß".
"""

PATHS = {"de": "brueckentage", "fr": "ponts", "it": "ponti"}

DE = {
    "app_title": "Plane deinen Urlaub in der kostenlosen Holibase-App",
    "app_text": "Trag deine eigenen Arbeitstage ein und finde die längsten Pausen für deine Region.",
    "app_points": ["An den Schulferien ausrichten", "Urlaubsplan als PDF herunterladen", "Komplett kostenlos, ohne Werbung und ohne Konto"],
    "app_cta": "Im App Store laden", "app_req": "Für iPhone und iPad ab iOS 26",
    "crumb": "Brückentage",
    "overline": "Brückentage · {country}",
    "title": "Brückentage {year} {label}: {n} Urlaubstage, {total} Tage frei",
    "h1": "Brückentage {year} {in_region}",
    "answer": "Mit {n} gut gelegten Urlaubstagen kommst du {year} {in_region} auf {total} freie Tage, verteilt auf {blocks}. "
              "Wer dieselben {n} Tage in Wochen ohne Feiertag nimmt, hat nur {base} Tage frei.",
    "desc": "{in_region_cap} werden {year} aus {n} Urlaubstagen {total} freie Tage und aus {n2} Urlaubstagen {total2}. "
            "Die besten Brückentage mit genauen Terminen, Feiertagen und Schulferien.",
    "blocks": "{n} Auszeiten", "block1": "eine Auszeit",
    "picker": "Wie viele Urlaubstage willst du einsetzen?",
    "picker_btn": "{n} Tage",
    "days_free": "Tage frei",
    "more": "{extra} Tage mehr als mit {n} Urlaubstagen ohne Feiertag ({base} Tage)",
    "any_time": "Wann du willst", "week1": "Eine gewöhnliche Urlaubswoche", "weeks": "{n} gewöhnliche Urlaubswochen",
    "week_note": "Ohne Feiertag, zum Beispiel im Sommer",
    "take": "Urlaub nehmen: {days}",
    "leave1": "1 Urlaubstag", "leave": "{n} Urlaubstage", "free": "{n} Tage frei",
    "calendar": "Dein Jahr {year} im Überblick",
    "legend_holiday": "Feiertag", "legend_leave": "Urlaubstag",
    "best": "Die besten Brückentage {year}",
    "best_note": "Zu jedem Feiertag die Termine, die am meisten bringen: vom langen Wochenende bis zu zwei Wochen am Stück.",
    "th_free": "Frei von – bis", "th_take": "Urlaub nehmen", "th_cost": "Urlaubstage", "th_len": "Tage frei", "th_school": "Schulferien",
    "school_yes": "ja", "school_part": "teilweise", "school_no": "nein",
    "long": "Lange Wochenenden ohne Urlaubstag",
    "long_none": "{year} gibt es keine weiteren langen Wochenenden ohne Urlaubstag.",
    "weekend": "Diese Feiertage fallen {year} auf ein Wochenende: {list}.",
    "local": "Feiertage, die nur in Teilen gelten",
    "local_note": "Diese Tage sind in der Rechnung oben nicht enthalten, weil sie nicht überall {in_region} gelten. Arbeitest du in einem dieser Orte, kommen sie dazu.",
    "th_date": "Datum", "th_holiday": "Feiertag", "th_where": "Gilt",
    "q_total": "Wie viele freie Tage bringen {n} Urlaubstage {year} {in_region}?",
    "a_total": "Bis zu {total} freie Tage in {blocks}, Wochenenden und Feiertage mitgezählt. Ohne Feiertage wären es {base}.",
    "q_best": "Welcher Brückentag lohnt sich {year} {in_region} am meisten?",
    "a_best": "Mit nur einem Urlaubstag hast du hier jeweils {len} Tage am Stück frei: {list}.",
    "q_count": "Wie viele Feiertage fallen {year} {in_region} auf einen Werktag?",
    "a_count": "{n} gesetzliche Feiertage liegen {year} auf einem Tag von Montag bis Freitag.",
    "a_count_custom": "{n} Feiertage liegen {year} auf einem Tag von Montag bis Freitag, übliche arbeitsfreie Tage mitgezählt.",
    "q_rule": "Darf mein Arbeitgeber Brückentage ablehnen?",
    "a_rule": "Urlaub muss genehmigt werden, und an Brückentagen wollen viele gleichzeitig frei haben. Frag deshalb früh und sprich dich im Team ab.",
    "how": "So rechnen wir",
    "how_text": "Gerechnet wird mit einer Arbeitswoche von Montag bis Freitag. Als Brückentermin zählt eine zusammenhängende Auszeit ab vier Tagen "
                "mit mindestens einem Feiertag auf einem Werktag, die sich ab jetzt noch planen lässt. Bringt eine gewöhnliche Urlaubswoche mehr "
                "(5 Urlaubstage, 9 Tage frei), steht sie mit im Plan. "
                "Heiligabend und Silvester zählen als Arbeitstage, sofern sie kein gesetzlicher Feiertag sind.",
    "custom": "Kein gesetzlicher Feiertag, aber wie einer behandelt und deshalb mitgerechnet: {list}. Ob du frei hast, steht in deinem Vertrag.",
    "src_ch": 'Abgleich der kantonalen Feiertage: <a href="https://www.bj.admin.ch/dam/bj/de/data/publiservice/service/zivilprozessrecht/kant-feiertage.pdf" rel="noopener">Verzeichnis des Bundesamts für Justiz</a>.',
    "feed": "Feiertage {label}",
    "link_school": "Schulferien {label} →", "link_public": "Alle Feiertage {in_country} →",
    "link_here": "Brückentage {label} →",
    "others": "Brückentage in anderen Regionen",
    "hub_title": "Brückentage {year} {in_country}: Urlaubstage clever verlängern",
    "hub_h1": "Brückentage {year} {in_country}",
    "hub_answer": "Aus {n} Urlaubstagen werden {year} {in_country} je nach {unit} zwischen {lo} und {hi} freie Tage. Wähle dein Gebiet für die genauen Termine.",
    "hub_answer_same": "Aus {n} Urlaubstagen werden {year} {in_country} in jeder Region {lo} freie Tage. Wähle dein Gebiet für die genauen Termine.",
    "hub_desc": "Brückentage {year} {in_country} im Vergleich: So viele freie Tage bringen 10 und 25 Urlaubstage je nach {unit}, mit genauen Terminen.",
    "th_weekday": "Feiertage Mo–Fr", "th_n": "{n} Urlaubstage",
    "unit_DE": "Bundesland", "unit_CH": "Kanton",
    "index_title": "Brückentage {year}: mehr freie Tage aus deinem Urlaub",
    "index_answer": "Lege deine freien Tage um die Feiertage herum und mache aus wenigen Tagen lange Auszeiten. Die Termine gibt es für Österreich, jedes deutsche Bundesland und jeden Schweizer Kanton.",
    "index_desc": "Brückentage {year} für alle Bundesländer in Deutschland, für Österreich und alle Kantone der Schweiz: die besten Termine und wie viele freie Tage sie bringen.",
    "area": {
        "by_mh": "In Gemeinden mit überwiegend katholischer Bevölkerung", "augsburg": "Nur in der Stadt Augsburg",
        "sn": "Nur in einzelnen katholischen Gemeinden im sorbischen Siedlungsgebiet",
        "th": "Nur im Eichsfeld und in einzelnen weiteren Gemeinden",
        "ag": "Je nach Bezirk und Gemeinde", "ne": "Nur in Le Landeron", "fr": "Nicht in den reformierten Gemeinden des Seebezirks",
        "so": "Ausser im Bezirk Bucheggberg", "ai": "Nur im inneren Landesteil",
    },
}


def _swiss(x):
    if isinstance(x, dict):
        return {k: _swiss(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_swiss(v) for v in x]
    for a, b in (("Urlaubstag", "Ferientag"), ("Urlaubswoche", "Ferienwoche"), ("aus deinem Urlaub", "aus deinen Ferien"), ("Urlaub muss genehmigt", "Ferien müssen genehmigt"),
                 ("Urlaub nehmen", "Ferien nehmen"), ("deinen Urlaub in", "deine Ferien in"), ("Urlaubsplan", "Ferienplan"), ("ß", "ss")):
        x = x.replace(a, b)
    return x


DE_CH = _swiss(DE)


def _austrian(x):
    """Austrians say Fenstertag or Zwickeltag."""
    if isinstance(x, dict):
        return {k: _austrian(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_austrian(v) for v in x]
    return x.replace("Brückentermin", "Fenstertag-Termin").replace("Brückent", "Fenstert").replace("Heiligabend und Silvester", "Der 24. und der 31. Dezember")


DE_AT = _austrian(DE) | {
    "overline": "Fenstertage, Zwickeltage, Brückentage · {country}",
    "title": "Fenstertage {year} {label}: {n} Urlaubstage, {total} Tage frei",
    "desc": "Aus {n} Urlaubstagen werden {year} in Österreich {total} freie Tage, aus {n2} werden {total2}. "
            "Alle Fenstertage und Zwickeltage mit genauen Terminen, Feiertagen und Schulferien.",
    "a_rule": "Urlaub vereinbarst du mit deinem Arbeitgeber, und an Fenstertagen wollen viele gleichzeitig frei haben. Frag deshalb früh und sprich dich im Team ab.",
    "more_faq": [
        ("Was ist der persönliche Feiertag?",
         "Einen Urlaubstag pro Urlaubsjahr darfst du selbst festlegen, zum Beispiel an einem Fenstertag. Du musst ihn spätestens drei Monate vorher schriftlich ankündigen, "
         "und dein Arbeitgeber kann ihn nicht ablehnen. Er zählt zu deinem normalen Urlaub."),
        ("Was ist der Unterschied zwischen Fenstertag, Zwickeltag und Brückentag?",
         "Es gibt keinen. Alle drei meinen einen Arbeitstag zwischen einem Feiertag und dem Wochenende. In Österreich sagt man Fenstertag oder Zwickeltag, in Deutschland Brückentag."),
        ("Gelten die Fenstertage in allen Bundesländern?",
         "Ja. Die gesetzlichen Feiertage sind in ganz Österreich gleich. Nur die Schulferien unterscheiden sich je nach Bundesland."),
    ],
    "others": "Schulferien in deinem Bundesland",
}

FR = {
    "app_title": "Planifiez vos vacances dans l'app gratuite Holibase",
    "app_text": "Indiquez vos propres jours de travail et trouvez les plus longues pauses pour votre région.",
    "app_points": ["Caler les pauses sur les vacances scolaires", "Télécharger le plan en PDF", "Entièrement gratuite, sans publicité et sans compte"],
    "app_cta": "Télécharger dans l'App Store", "app_req": "Pour iPhone et iPad, dès iOS 26",
    "crumb": "Ponts",
    "overline": "Ponts · {country}",
    "title": "Ponts {year} {label} : {n} jours de vacances, {total} jours libres",
    "h1": "Ponts {year} {in_region}",
    "answer": "Avec {n} jours de vacances bien placés, vous obtenez {total} jours libres en {year} {in_region}, répartis sur {blocks}. "
              "Les mêmes {n} jours pris pendant des semaines sans jour férié ne donnent que {base} jours libres.",
    "desc": "{in_region_cap}, {n} jours de vacances donnent {total} jours libres en {year}, et {n2} jours en donnent {total2}. "
            "Les meilleurs ponts avec dates exactes, jours fériés et vacances scolaires.",
    "blocks": "{n} pauses", "block1": "une pause",
    "picker": "Combien de jours de vacances voulez-vous utiliser ?",
    "picker_btn": "{n} jours",
    "days_free": "jours libres",
    "more": "{extra} jours de plus qu'avec {n} jours de vacances sans jour férié ({base} jours)",
    "any_time": "Quand vous voulez", "week1": "Une semaine ordinaire", "weeks": "{n} semaines ordinaires",
    "week_note": "Sans jour férié, par exemple en été",
    "take": "À poser : {days}",
    "leave1": "1 jour de vacances", "leave": "{n} jours de vacances", "free": "{n} jours libres",
    "calendar": "Votre année {year} en un coup d'œil",
    "legend_holiday": "Jour férié", "legend_leave": "Jour de vacances",
    "best": "Les meilleurs ponts {year}",
    "best_note": "Pour chaque jour férié, les dates les plus avantageuses : du long week-end à deux semaines d'affilée.",
    "th_free": "Libre du – au", "th_take": "À poser", "th_cost": "Jours de vacances", "th_len": "Jours libres", "th_school": "Vacances scolaires",
    "school_yes": "oui", "school_part": "en partie", "school_no": "non",
    "long": "Longs week-ends sans poser de jour",
    "long_none": "Il n'y a plus de long week-end en {year} sans poser de jour.",
    "weekend": "Ces jours fériés tombent un week-end en {year} : {list}.",
    "local": "Jours fériés valables dans une partie du canton",
    "local_note": "Ces jours ne sont pas comptés ci-dessus, car ils ne s'appliquent pas partout {in_region}. Si vous travaillez dans l'un de ces lieux, ils s'ajoutent.",
    "th_date": "Date", "th_holiday": "Jour férié", "th_where": "Valable",
    "q_total": "Combien de jours libres donnent {n} jours de vacances en {year} {in_region} ?",
    "a_total": "Jusqu'à {total} jours libres en {blocks}, week-ends et jours fériés compris. Sans jours fériés, ce serait {base}.",
    "q_best": "Quel pont est le plus avantageux en {year} {in_region} ?",
    "a_best": "Avec un seul jour de vacances, vous avez chaque fois {len} jours libres d'affilée : {list}.",
    "q_count": "Combien de jours fériés tombent en semaine en {year} {in_region} ?",
    "a_count": "{n} jours fériés légaux tombent entre le lundi et le vendredi en {year}.",
    "a_count_custom": "{n} jours fériés tombent entre le lundi et le vendredi en {year}, jours chômés usuels compris.",
    "q_rule": "Mon employeur peut-il refuser un pont ?",
    "a_rule": "Les vacances doivent être acceptées par l'employeur, et beaucoup de monde demande les mêmes ponts. Demandez tôt et mettez-vous d'accord dans l'équipe.",
    "how": "Notre calcul",
    "how_text": "Le calcul suppose une semaine de travail du lundi au vendredi. Un pont est une pause d'au moins quatre jours d'affilée "
                "avec au moins un jour férié en semaine, que l'on peut encore planifier. Si une semaine ordinaire rapporte plus "
                "(5 jours de vacances, 9 jours libres), elle figure aussi dans le plan. "
                "Le 24 et le 31 décembre comptent comme jours de travail, sauf s'ils sont fériés.",
    "custom": "Pas un jour férié légal, mais traité comme tel et donc compté : {list}. Votre contrat indique si vous avez congé.",
    "src_ch": 'Jours fériés cantonaux comparés avec la <a href="https://www.bj.admin.ch/dam/bj/de/data/publiservice/service/zivilprozessrecht/kant-feiertage.pdf" rel="noopener">liste de l\'Office fédéral de la justice</a>.',
    "feed": "Jours fériés {label}",
    "link_school": "Vacances scolaires {label} →", "link_public": "Tous les jours fériés {in_country} →",
    "link_here": "Ponts {label} →",
    "others": "Ponts dans les autres cantons",
    "hub_title": "Ponts {year} {in_country} : plus de jours libres par canton",
    "hub_h1": "Ponts {year} {in_country}",
    "hub_answer": "{in_country_cap}, {n} jours de vacances donnent entre {lo} et {hi} jours libres en {year} selon le canton. Choisissez le vôtre pour les dates exactes.",
    "hub_answer_same": "{in_country_cap}, {n} jours de vacances donnent {lo} jours libres en {year} dans chaque canton. Choisissez le vôtre pour les dates exactes.",
    "hub_desc": "Ponts {year} {in_country} : combien de jours libres donnent 10 et 25 jours de vacances dans chaque canton, avec les dates exactes.",
    "th_weekday": "Fériés lu–ve", "th_n": "{n} jours de vacances",
    "unit_CH": "Canton",
    "area": {
        "ag": "Selon le district et la commune", "ne": "Seulement au Landeron", "fr": "Sauf dans les communes réformées du district du Lac",
        "so": "Sauf dans le district de Bucheggberg", "ai": "Seulement dans la partie intérieure du canton",
    },
}

IT = {
    "app_title": "Pianifica le vacanze nell'app gratuita Holibase",
    "app_text": "Inserisci i tuoi giorni di lavoro e trova le pause più lunghe per la tua regione.",
    "app_points": ["Allinea le pause alle vacanze scolastiche", "Scarica il piano in PDF", "Completamente gratuita, senza pubblicità e senza account"],
    "app_cta": "Scarica dall'App Store", "app_req": "Per iPhone e iPad con iOS 26 o successivo",
    "crumb": "Ponti",
    "overline": "Ponti · {country}",
    "title": "Ponti {year} {label}: {n} giorni di vacanza, {total} giorni liberi",
    "h1": "Ponti {year} {in_region}",
    "answer": "Con {n} giorni di vacanza ben scelti ottieni {total} giorni liberi nel {year} {in_region}, distribuiti in {blocks}. "
              "Gli stessi {n} giorni presi in settimane senza festivi danno solo {base} giorni liberi.",
    "desc": "{in_region_cap} {n} giorni di vacanza diventano {total} giorni liberi nel {year}, e {n2} giorni diventano {total2}. "
            "I ponti migliori con date esatte, festivi e vacanze scolastiche.",
    "blocks": "{n} pause", "block1": "una pausa",
    "picker": "Quanti giorni di vacanza vuoi usare?",
    "picker_btn": "{n} giorni",
    "days_free": "giorni liberi",
    "more": "{extra} giorni in più rispetto a {n} giorni di vacanza senza festivi ({base} giorni)",
    "any_time": "Quando vuoi", "week1": "Una settimana normale", "weeks": "{n} settimane normali",
    "week_note": "Senza festivi, per esempio in estate",
    "take": "Da prendere: {days}",
    "leave1": "1 giorno di vacanza", "leave": "{n} giorni di vacanza", "free": "{n} giorni liberi",
    "calendar": "Il tuo {year} in sintesi",
    "legend_holiday": "Giorno festivo", "legend_leave": "Giorno di vacanza",
    "best": "I ponti migliori del {year}",
    "best_note": "Per ogni festivo le date più convenienti: dal fine settimana lungo a due settimane di fila.",
    "th_free": "Libero dal – al", "th_take": "Da prendere", "th_cost": "Giorni di vacanza", "th_len": "Giorni liberi", "th_school": "Vacanze scolastiche",
    "school_yes": "sì", "school_part": "in parte", "school_no": "no",
    "long": "Fine settimana lunghi senza giorni di vacanza",
    "long_none": "Nel {year} non ci sono altri fine settimana lunghi senza giorni di vacanza.",
    "weekend": "Questi festivi cadono nel fine settimana nel {year}: {list}.",
    "local": "Festivi validi solo in una parte del cantone",
    "local_note": "Questi giorni non sono inclusi nel calcolo sopra, perché non valgono ovunque {in_region}. Se lavori in uno di questi luoghi, si aggiungono.",
    "th_date": "Data", "th_holiday": "Festivo", "th_where": "Valido",
    "q_total": "Quanti giorni liberi danno {n} giorni di vacanza nel {year} {in_region}?",
    "a_total": "Fino a {total} giorni liberi in {blocks}, fine settimana e festivi compresi. Senza festivi sarebbero {base}.",
    "q_best": "Quale ponte conviene di più nel {year} {in_region}?",
    "a_best": "Con un solo giorno di vacanza hai ogni volta {len} giorni liberi di fila: {list}.",
    "q_count": "Quanti festivi cadono in un giorno feriale nel {year} {in_region}?",
    "a_count": "{n} festivi ufficiali cadono tra lunedì e venerdì nel {year}.",
    "a_count_custom": "{n} festivi cadono tra lunedì e venerdì nel {year}, compresi i giorni normalmente non lavorativi.",
    "q_rule": "Il datore di lavoro può rifiutare un ponte?",
    "a_rule": "Le vacanze devono essere approvate e molti chiedono gli stessi ponti. Chiedi presto e mettiti d'accordo con il team.",
    "how": "Come calcoliamo",
    "how_text": "Il calcolo vale per una settimana lavorativa da lunedì a venerdì. Un ponte è una pausa di almeno quattro giorni di fila "
                "con almeno un festivo in un giorno feriale, che si può ancora pianificare. Se una settimana normale rende di più "
                "(5 giorni di vacanza, 9 giorni liberi), è inclusa nel piano. "
                "Il 24 e il 31 dicembre contano come giorni lavorativi, salvo dove sono festivi.",
    "custom": "Non è un festivo ufficiale, ma è trattato come tale e quindi contato: {list}. Il tuo contratto indica se hai libero.",
    "src_ch": 'Festivi cantonali confrontati con l\'<a href="https://www.bj.admin.ch/dam/bj/de/data/publiservice/service/zivilprozessrecht/kant-feiertage.pdf" rel="noopener">elenco dell\'Ufficio federale di giustizia</a>.',
    "feed": "Festività {label}",
    "link_school": "Vacanze scolastiche {label} →", "link_public": "Tutte le festività {in_country} →",
    "link_here": "Ponti {label} →",
    "others": "Ponti negli altri cantoni",
    "hub_title": "Ponti {year} {in_country}: più giorni liberi per cantone",
    "hub_h1": "Ponti {year} {in_country}",
    "hub_answer": "{in_country_cap} {n} giorni di vacanza diventano tra {lo} e {hi} giorni liberi nel {year}, a seconda del cantone. Scegli il tuo per le date esatte.",
    "hub_answer_same": "{in_country_cap} {n} giorni di vacanza diventano {lo} giorni liberi nel {year} in ogni cantone. Scegli il tuo per le date esatte.",
    "hub_desc": "Ponti {year} {in_country}: quanti giorni liberi danno 10 e 25 giorni di vacanza in ogni cantone, con le date esatte.",
    "th_weekday": "Festivi lu–ve", "th_n": "{n} giorni di vacanza",
    "unit_CH": "Cantone",
    "area": {
        "ag": "A seconda del distretto e del comune", "ne": "Solo a Le Landeron", "fr": "Tranne nei comuni riformati del distretto del Lago",
        "so": "Tranne nel distretto di Bucheggberg", "ai": "Solo nella parte interna del cantone",
    },
}

# French needs the right article in front of each canton.
_FR_CANTON = {
    "CH-AG": "d'Argovie", "CH-AI": "d'Appenzell Rhodes-Intérieures", "CH-AR": "d'Appenzell Rhodes-Extérieures", "CH-BE": "de Berne",
    "CH-BL": "de Bâle-Campagne", "CH-BS": "de Bâle-Ville", "CH-FR": "de Fribourg", "CH-GE": "de Genève", "CH-GL": "de Glaris",
    "CH-GR": "des Grisons", "CH-JU": "du Jura", "CH-LU": "de Lucerne", "CH-NE": "de Neuchâtel", "CH-NW": "de Nidwald",
    "CH-OW": "d'Obwald", "CH-SG": "de Saint-Gall", "CH-SH": "de Schaffhouse", "CH-SO": "de Soleure", "CH-SZ": "de Schwytz",
    "CH-TG": "de Thurgovie", "CH-TI": "du Tessin", "CH-UR": "d'Uri", "CH-VD": "de Vaud", "CH-VS": "du Valais", "CH-ZG": "de Zoug",
    "CH-ZH": "de Zurich",
}


# The card on the home pages. English has no bridge day pages of its own, so its links name the language they lead to.
HOME = {
    "en": {"overline": "Bridge days {year}", "title": "In Germany, turn {n} days of leave into up to {DE} days off.",
           "text": "Put your leave around the public holidays. In Austria you can get up to {AT}, in Switzerland "
                   "up to {CH}. The pages are in German, French and Italian.",
           "app": "Plan it in the free iPhone and iPad app"},
    "de": {"overline": "Brückentage {year}", "title": "Aus {n} Urlaubstagen bis zu {DE} freie Tage machen.",
           "text": "Leg deinen Urlaub um die Feiertage herum. {DE} Tage sind in Deutschland möglich, {AT} in Österreich "
                   "und {CH} in der Schweiz. Hier findest du die besten Termine.",
           "app": "In der kostenlosen App für iPhone und iPad planen"},
    "fr": {"overline": "Ponts {year}", "title": "En Suisse, {n} jours de vacances donnent jusqu'à {CH} jours libres.",
           "text": "Posez vos vacances autour des jours fériés. Les meilleures dates pour chaque canton suisse.",
           "app": "Planifier dans l'app gratuite pour iPhone et iPad"},
    "it": {"overline": "Ponti {year}", "title": "In Svizzera {n} giorni di vacanza diventano fino a {CH} giorni liberi.",
           "text": "Metti le vacanze intorno ai giorni festivi. Le date migliori per ogni cantone svizzero.",
           "app": "Pianifica nell'app gratuita per iPhone e iPad"},
}


def texts(lang: str, cc: str) -> dict:
    return {"fr": FR, "it": IT}.get(lang) or {"CH": DE_CH, "AT": DE_AT}.get(cc, DE)


def label(lang: str, sub: str, name: str) -> str:
    """Bayern, Kanton Zürich, canton de Genève, Canton Ticino."""
    if sub.startswith("DE-") or sub == "AT":
        return name
    return {"de": f"Kanton {name}", "fr": f"canton {_FR_CANTON.get(sub, name)}", "it": f"Canton {name}"}[lang]


def in_region(lang: str, sub: str, name: str) -> str:
    if sub.startswith("DE-") or sub == "AT":
        return "im Saarland" if sub == "DE-SL" else f"in {name}"
    return {"de": "im ", "fr": "dans le ", "it": "nel "}[lang] + label(lang, sub, name)

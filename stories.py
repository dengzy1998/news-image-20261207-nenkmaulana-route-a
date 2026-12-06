# news-image-20261207, route A — broadsheet classic, reworked for Dec 7.
# Base build, 2026-12-07 ~02:15 CST (18:15 UTC 6 Dec). 30 stories:
# 13 big cards (hero + 12) WITH a drawn illustration on every card,
# + 17 one-liners. Every story verified live on 2026-12-07 via web
# search; see stories.md for the per-story source + date ledger.
# Date rule (same as the Dec 6 build): the page covers the Dec 7 cycle
# in Asia — events first reported from Dec 6 ~16:00 UTC (midnight CST
# Dec 7) onward, plus Dec 6 daytime stories that are still the freshest
# verified version. Each story carries its real source + date.
# Labels: OFFICIAL = government/court/UN statement; REPORTED = named
# outlet; CLAIM = asserted, not independently verified.
# "pic" selects the drawn pictogram for the card's illustration panel.

STORIES = [
    # ---- HERO (id 1): resolved result, biggest number of the day ----
    dict(
        id=1, kind="big",
        headline="BITCOIN ROARS BACK 15%",
        body="Bitcoin rebounded off Saturday's $40,782 low, trading near "
             "$46,478 at 18:01 UTC after AI labs eased the quantum scare.",
        why="The short squeeze ends a week that wiped $20,000 off the coin.",
        region="Global markets", topic="Markets",
        label="REPORTED", source="Bitcoin.com / Finnhub, 6 Dec",
        pic="btc",
    ),
    # ---- BIG CARDS (ids 2-13) ----
    dict(
        id=2, kind="big",
        headline="FIGHTING ERUPTS IN BAIDOA",
        body="Heavy fighting broke out in Baidoa on Sunday, with rival "
             "accounts of who holds the city.",
        why="Somalia's south slides back to open battle.",
        region="Africa", topic="War",
        label="REPORTED", source="Reuters, 6 Dec",
        pic="burst",
    ),
    dict(
        id=3, kind="big",
        headline="NINE DEAD IN STRIKE WAVE",
        body="Russian attacks killed at least nine and hurt 52; five dead "
             "and 40 hurt in Zaporizhzhia.",
        why="Winter deepens the war on civilians.",
        region="Europe", topic="War",
        label="REPORTED", source="Ukrinform / SES, 6 Dec",
        pic="strikes",
    ),
    dict(
        id=4, kind="big",
        headline="HOUTHIS THREATEN RIYADH",
        body="Houthis threaten Riyadh's tower and Aramco HQ; the "
             "coalition downed their drones.",
        why="The Yemen war targets the Saudi skyline.",
        region="Middle East", topic="War",
        label="REPORTED", source="Reuters, 6 Dec",
        pic="rocket",
    ),
    dict(
        id=5, kind="big",
        headline="HAMAS CHIEF KILLED",
        body="Israel says it killed Al-Qassam chief Nafez Sabih overnight; "
             "a Gaza City strike killed four.",
        why="A top commander dead tests the ceasefire.",
        region="Middle East", topic="War",
        label="CLAIM", source="Israel via MEE, 6 Dec",
        pic="crosshair",
    ),
    dict(
        id=6, kind="big",
        headline="LEBANON: PM WARNS ON RPGs",
        body="PM Salam condemned Molotovs and RPG rounds at defence HQ; "
             "80+ security staff hurt.",
        why="A week of protests turns violent.",
        region="Middle East", topic="Unrest",
        label="REPORTED", source="Reuters, 6 Dec",
        pic="placard",
    ),
    dict(
        id=7, kind="big",
        headline="FIVE TANKERS BURN",
        body="IRGC says five tankers were hit by blasts on Saturday; "
             "UKMTO logged four incidents.",
        why="The strait is a shooting gallery again.",
        region="Middle East", topic="Energy",
        label="CLAIM", source="IRGC via IRNA, 5 Dec",
        pic="tanker",
    ),
    dict(
        id=8, kind="big",
        headline="'I DO NOT RECALL' x138",
        body="House released Huang's 253-page transcript: 'I do not "
             "recall' 138 times.",
        why="Congress calls it wilful blindness.",
        region="North America", topic="Tech",
        label="REPORTED", source="House committees / WSJ, 5 Dec",
        pic="chip",
    ),
    dict(
        id=9, kind="big",
        headline="SCHUMER TO QUIT IN 2028",
        body="AOC led tributes; Van Hollen called quitting in 2028 'the "
             "right decision'.",
        why="The race for the open seat starts now.",
        region="North America", topic="Politics",
        label="REPORTED", source="NBC / CBS, 6 Dec",
        pic="capitol",
    ),
    dict(
        id=10, kind="big",
        headline="US STOCKS GO 23-HOUR",
        body="Nasdaq and NYSE Arca start 23-hour trading at 9 pm ET "
             "tonight.",
        why="Wall Street never sleeps now - literally.",
        region="North America", topic="Markets",
        label="REPORTED", source="Nasdaq, 6 Dec",
        pic="chart",
    ),
    dict(
        id=11, kind="big",
        headline="INDIA-ISRAEL TALK TRADE",
        body="Trade talks resumed in Jerusalem; tariffs, market access "
             "and IP on the agenda.",
        why="Two US allies hedge the tariff war.",
        region="South Asia", topic="Trade",
        label="REPORTED", source="Reuters, 6 Dec",
        pic="globe",
    ),
    dict(
        id=12, kind="big",
        headline="SUNDERLAND WIN DERBY 1-0",
        body="Sunderland won the derby 1-0 at St James' Park - ninth win "
             "in ten meetings.",
        why="The Black Cats climb out of the drop zone.",
        region="Europe", topic="Sport",
        label="REPORTED", source="Reuters, 6 Dec",
        pic="ball",
    ),
    dict(
        id=13, kind="big",
        headline="'BARBARIC SPECTACLE'",
        body="His lawyer called it a 'barbaric spectacle'; Trump hailed "
             "an 'Act of Justice'.",
        why="America argues over the first in 65 years.",
        region="North America", topic="Justice",
        label="REPORTED", source="AP / NY Post, 6 Dec",
        pic="scales",
    ),
    # ---- ONE-LINERS (ids 14-30) ----
    # Each renders as one line: "LEAD - text - source - LABEL".
    # Keep the composed line inside one 488px column at 11px.
    dict(
        id=14, kind="one-liner",
        headline="CHESS",
        body="Game 10 live; Sindarov leads 5.5-3.5",
        why="", region="Europe", topic="Sport",
        label="REPORTED", source="Chess.com",
    ),
    dict(
        id=15, kind="one-liner",
        headline="EVERTON",
        body="Twice led Fulham, settled for 2-2",
        why="", region="Europe", topic="Sport",
        label="REPORTED", source="NBC",
    ),
    dict(
        id=16, kind="one-liner",
        headline="NFL",
        body="Week 13 kicks off with 14 Sunday games",
        why="", region="North America", topic="Sport",
        label="REPORTED", source="Sportradar",
    ),
    dict(
        id=17, kind="one-liner",
        headline="VIRGIN AUSTRALIA",
        body="Cabin crew stop work Mon, 6-7am, 5-6pm",
        why="", region="Oceania", topic="Transport",
        label="REPORTED", source="FAAA",
    ),
    dict(
        id=18, kind="one-liner",
        headline="PAPUA",
        body="1,900 police in; 64 dead, 11,100 displaced",
        why="", region="Southeast Asia", topic="Unrest",
        label="REPORTED", source="Indonesian police",
    ),
    dict(
        id=19, kind="one-liner",
        headline="FUJIAN",
        body="Tunnel fire kills 26; driver detained",
        why="", region="East Asia", topic="Disaster",
        label="REPORTED", source="CCTV",
    ),
    dict(
        id=20, kind="one-liner",
        headline="AUSTRALIA",
        body="Meta cut 1.5m teen accounts in year one",
        why="", region="Oceania", topic="Tech",
        label="REPORTED", source="Reuters",
    ),
    dict(
        id=21, kind="one-liner",
        headline="MACHADO",
        body="Nobel winner's convoy stoned; no one hurt",
        why="", region="South America", topic="Politics",
        label="REPORTED", source="Reuters",
    ),
    dict(
        id=22, kind="one-liner",
        headline="GAZA HEALTH",
        body="WHO: meningitis cases 4x last year",
        why="", region="Middle East", topic="Health",
        label="REPORTED", source="WHO",
    ),
    dict(
        id=23, kind="one-liner",
        headline="EXXON",
        body="Challenges EU carbon rule in arbitration",
        why="", region="Europe", topic="Energy",
        label="REPORTED", source="Reset",
    ),
    dict(
        id=24, kind="one-liner",
        headline="TRUMP MEDIA",
        body="$25m margin call on bitcoin loan",
        why="", region="North America", topic="Markets",
        label="REPORTED", source="Reuters",
    ),
    dict(
        id=25, kind="one-liner",
        headline="DEMOCRATS",
        body="Use shutdown deadline to curb Iran war funds",
        why="", region="North America", topic="Politics",
        label="REPORTED", source="AP",
    ),
    dict(
        id=26, kind="one-liner",
        headline="WEST BANK",
        body="18-year-old shot dead in Beit Fajjar raid",
        why="", region="Middle East", topic="Security",
        label="REPORTED", source="WAFA",
    ),
    dict(
        id=27, kind="one-liner",
        headline="IRGC",
        body="Claims it seized the rescue drone boat",
        why="", region="Middle East", topic="War",
        label="CLAIM", source="IRGC",
    ),
    dict(
        id=28, kind="one-liner",
        headline="HOUTHIS",
        body="Claim Riyadh financial district hit",
        why="", region="Middle East", topic="War",
        label="CLAIM", source="Houthis",
    ),
    dict(
        id=29, kind="one-liner",
        headline="GUTERRES",
        body="Iran may reopen Hormuz for 3.75% enrichment",
        why="", region="Middle East", topic="Diplomacy",
        label="REPORTED", source="Doha Forum",
    ),
    dict(
        id=30, kind="one-liner",
        headline="SOLIDIGM",
        body="SK hynix unit drops $45bn New York plant",
        why="", region="East Asia", topic="Tech",
        label="REPORTED", source="Argus",
    ),
]

# The day in numbers: five verified figures, drawn as one strip.
NUMBERS = [
    ("BTC", "$46,478"),
    ("DRONES OVER UKRAINE", "127"),
    ("KILLED IN UKRAINE", "9"),
    ("TANKERS HIT", "5"),
    ("TEEN ACCOUNTS CUT", "1.5M"),
]

# Map: region blocks west -> east. Numbered pins match big-card ids 1-13.
# Schematic, not to scale - no drawn continents.
MAP_BLOCKS = [
    dict(region="NORTH AMERICA", numbers=[8, 9, 10, 13]),
    dict(region="MIDDLE EAST", numbers=[4, 5, 6, 7, 11]),
    dict(region="EUROPE", numbers=[3, 12]),
    dict(region="AFRICA", numbers=[2]),
    dict(region="GLOBAL", numbers=[1]),
]

# Timeline of the overnight cycle, all times UTC. Dec 7 in Asia starts
# 16:00 UTC Dec 6 - that is why Dec 6 stories are Dec 7 news here.
TIMELINE = [
    ("04:56 UTC 6 DEC", "Tanker hit off Fujairah"),
    ("10:09 UTC 6 DEC", "Schumer: pass the torch"),
    ("13:15 UTC 6 DEC", "Bitcoin tops $46,000"),
    ("14:00 UTC 6 DEC", "Chess Game 10 begins"),
    ("16:00 UTC 6 DEC", "Monday 7 Dec starts in Asia"),
    ("18:01 UTC 6 DEC", "Bitcoin $46,478; page built"),
    ("02:00 UTC 7 DEC", "US stocks go 23-hour"),
]

# Bitcoin closes for the hero chart (Finnhub daily candles, USDT).
BTC_CLOSES = [
    ("3 DEC", 52853),
    ("4 DEC", 45500),
    ("5 DEC", 43079),
    ("6 DEC", 46478),
]
BTC_LOW = 40782

DATE_CHECK = [
    "ICJ's Myanmar genocide ruling was 19 Nov, not today; Yangon protests against it were 4 Dec. Spain's PP win and Sanchez quitting as party leader: 1 Dec.",
    "China's H-6 bomber patrol: 2 Dec. Japan-Philippines-Australia trilateral: 3 Dec. US skipping IMF/World Bank at the G20: 3 Dec. Chelsea 3-0 Liverpool: 5 Dec.",
]

FOOTER = [
    "SOURCES: Reuters - AP - AFP - CNN - WSJ - Finnhub - Nasdaq - Chess.com - WAFA - WHO - CCTV - IRNA - MEE - full ledger: stories.md.",
    "OFFICIAL = government / court / UN statement. REPORTED = named news outlet. CLAIM = asserted, not independently verified.",
    "MONDAY 7 DECEMBER 2026 - Built 7 Dec 2026, 02:14 CST (18:14 UTC 6 Dec). Chess Game 10 and NFL Week 13 finals land after this build.",
]

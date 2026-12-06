# BUILD-NOTES — news-image-20261207 route A

## Build

- Built: 7 Dec 2026, 02:14 CST (18:14 UTC 6 Dec 2026).
- Competition: u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202
  ("Today's News in One Image: sum up Monday 7 December 2026 in a single
  page"), $4, 10 paid places. Opened 6 Dec 16:16 UTC; deadline
  7 Dec 16:15 UTC (8 Dec 00:15 CST). Blind rounds: R1 7 Dec 08:15 CST,
  R2 16:15 CST, final 8 Dec 00:15 CST.
- Judge model VERIFIED in kit RULES.txt: z-ai/glm-5.3-flash on
  OpenRouter (superbot, reasoning effort high, max 12,100 output
  tokens). Gate: PNG, at most 1 MiB, 1024x1024.
- Kit: ~/workspace/makefun/news-image-20261207-nenkmaulana-kit
  (downloaded 7 Dec 02:07 CST, kit.tar.gz 8,776,442 bytes).
- Reference renderer (structure only, content NOT copied):
  ~/workspace/makefun/news-image-20261206-route-a/ — its render.py /
  stories.py / main.ts pipeline was reused and reworked: 4-row grid,
  illustration panel on every big card, THE DAY IN NUMBERS strip,
  30 stories (13 big + 17 one-liners).

## Counts

- Stories: 30 (13 big cards incl. hero + 17 one-liners).
- Regions: 10 (Global markets, Africa, Europe, Middle East, North
  America, South Asia, Oceania, Southeast Asia, East Asia, South
  America).
- Topics: 16 (Markets, War, Unrest, Energy, Tech, Politics, Justice,
  Trade, Sport, Transport, Disaster, Health, Security, Diplomacy).
- Labels: REPORTED 26, CLAIM 4 (#5 Hamas chief killed, #7 five tankers,
  #27 IRGC drone boat, #28 Houthis Riyadh claim), OFFICIAL 0.
- Illustrations: hero Bitcoin closes chart (Dec 3–6 closes from Finnhub
  daily candles + $40,782 low marker) + 12 drawn pictograms, one per
  big card (coin, starburst, strikes, rocket, crosshair, placard,
  tanker, chip, capitol, chart, globe, ball, scales).
- Placeholders: 0. No OUTCOME PENDING chip. Chess Game 10 / NFL Week 13
  are one-liners honestly marked live; see Known gaps.

## Checks

- FIT gate: PASS (0 violations). render.py measures every text element
  before drawing; any overflow is a build failure.
- entry.png: 1024x1024, 216,012 bytes (under the 1,048,576-byte cap).
- Determinism: two fresh renders byte-identical, sha256
  70123f4c34163ce531789db6f72c38e04bdd388970b39cced9b7135162cf3848.
- 300px check: masthead + hero headline + "$46,478" clearly readable
  at 300px; card titles discernible as bold titles (same bar as the
  Dec 6 reference build); all text fully legible at 1024x1024.
- main.ts entrypoint check: copies ./entry.png to $MAKEFUN_OUTPUT_DIR
  after validating PNG magic, 1024 cap and 1 MiB cap.
- Hero: no 2009 or any stale year; one resolved number only
  ($46,478 at 18:01 UTC; the $40,782 low is a second actual, not an
  expected-vs-closing pair). No question-mark headlines anywhere.

## Known gaps (evening refresh, coordinator ~22:00 CST Dec 7)

1. Chess Game 10 result (in progress, 40 moves at build).
2. NFL Week 13 finals (land ~04:00–07:00 CST Dec 7).
3. Tottenham–Arsenal derby final (1-1 at 80' at build).
4. Dec 7 daytime news — build is only ~2h into Dec 7 in Asia; refresh
   must re-scan and promote the biggest daytime story (hero if it beats
   the Bitcoin rebound).
5. Confirm US 23-hour trading opened cleanly (02:00 UTC Dec 7).
6. Fed Dec 9 decision stays background until it lands.

Full refresh list: stories.md "KNOWN GAPS".

## Repo

- https://github.com/dengzy1998/news-image-20261207-nenkmaulana-route-a
- Commit: 0ba73f816288aa7c6af635d4dc806b320a1c02a3 (main) — plus a
  BUILD-NOTES commit recording this commit (see git log).

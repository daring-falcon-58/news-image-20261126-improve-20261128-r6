# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/daring-falcon-58/news-image-20261126-improve-20261128-r6/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/daring-falcon-58/news-image-20261126-improve-20261128-r6/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Round 6 entry for the make.fun `news-image-20261126` competition:
one 1024×1024 image summing up the world's news of Thursday
26 November 2026. Built with Recipe B ("The Verdict Strip").

## Methodology

**One day, one front page.** Every story in the image happened on,
or was first reported on, Thursday 26 November 2026. Nothing from
Wednesday 25 November leads the page — the three stories most likely
to be confused with the day (US tariffs, the Cairo fire, Kospi −6.2%)
are named in a DATE CHECK strip and explicitly excluded.

**The verdict strip.** Under the masthead, three columns name the
three stories that define the day, each with its key number, why it
matters, and the proof it belongs to Thursday 26 November:

1. **EU SUMMIT: NO DEAL** — €1.6tn budget + €45bn loan stall. The
   year's biggest summit ends with nothing. Dated Thu 26 Nov; talks
   resume 17–18 Dec.
2. **EAGLES 39–38** — Biggest Thanksgiving comeback ever. 21 down,
   59-yard field goal with 2 seconds left. Thanksgiving Day game,
   played Thursday in Dallas.
3. **GAZA: 10 KILLED** — Israel kills 10 in Gaza. Ten killed as
   strikes continue. Reported Thu 26 Nov. (The US nor'easter storm
   is a separate story — scene 16 — not part of the Gaza lead.)

**Lead hierarchy.** The three leads repeat the verdict in newspaper
order: EU no-deal (Europe), Eagles comeback (North America), Gaza
(Middle East). The Eagles game — a 21-point Thanksgiving comeback —
is Lead 2, ahead of the Gaza toll, because it is the story a reader
of this day will remember; its sub carries the timezone disclosure
"(final Fri UTC)". The storm (900,000+ out, 2,400 flights delayed)
is kept as its own pictured story (scene 16, Nor'easter), never
folded into the Gaza lead.

**Breadth.** 50 stories, 10 regions, 19 fields, 18 drawn scenes, a
full-day UTC timeline, a schematic world map with 18 numbered pins,
and a 32-item "rest of the day" list. Badges mark sourcing:
O = official, C = confirmed, R = reported, CL = claim. Counts: 42
confirmed, 3 official, 5 reported, 0 claims.

**Legibility first.** The page is designed to read at ~300px: the
masthead, the verdict strip, the three leads and the DATE CHECK are
all readable at thumbnail size; every headline and sub-line is
fitted to its box (no overflow, no truncation in the 18 scenes);
the 32-item list is one complete line per story.

**Determinism.** The image is rendered once by `compose.py`
(Python + Pillow, local run only — not part of the submitted
program) and the entrypoint `main.py` copies it byte-for-byte with
a SHA-256 guard. Two runs write identical bytes (verified).

## The 18 pictured scenes

| # | Story | Badge |
|---|-------|-------|
| 1 | EU summit ends with NO DEAL | C |
| 2 | Drones kill 2 Italians in Kuwait | C |
| 3 | Bournemouth stay perfect | C |
| 4 | Bears stun Lions 39–35 | C |
| 5 | Eagles stun Cowboys 39–38 | C |
| 6 | Bills edge Chiefs 13–10 | C |
| 7 | Asia bounces after rout | C |
| 8 | Russia's blitz | C |
| 9 | BOK hikes to 3.25% | O |
| 10 | Israel kills 10 in Gaza | C |
| 11 | Cairo mourns 31 dead | C |
| 12 | Ebola passes 12,021 | C |
| 13 | Sensex closes at 84,329 | C |
| 14 | Oil jumps to $96.57 | C |
| 15 | 76ers beat Heat 111–104 | C |
| 16 | Nor'easter batters coast | C |
| 17 | De Cos to lead the ECB | C |
| 18 | Nvidia halts chip shipments | C |

## The rest of the day — 32 more stories

19 Bogor mine toll 13; 13 trapped · 20 Kim: widen nuke rollout —
KCNA · 21 Puerto Rico: Luma void, 5–4 · 22 Bangkok refinery blast,
9 hurt · 23 Kharkiv flats hit; 2 killed, 3 hurt · 24 Kushner
confirms Iran talks · 25 Gukesh–Sindarov 1.5–1.5 · 26 Runaway
pulsar — 1,400 km/s · 27 Beijing warns Japan · 28 UK net migration
77,000 — ONS · 29 Kenya: Ebola site ruled illegal · 30
Guinea-Bissau vote to 2028 · 31 Gold $3,567, −0.4% · 32 India marks
18 years since 26/11 · 33 Grekhov arrested — bribery · 34 Korail
work-to-rule · 35 Brighton 4–0, Monaco 3–2 Hearts · 36 Zelenskiy:
new mass strike coming · 37 US markets shut — NYSE closed · 38
Jazan hit; 1 Nepali killed · 39 Depardieu to stand trial for rape ·
40 Germany arrests 2 in bomb plot · 41 Iraq Kurds protest oilfield
seizure · 42 Russia hits grain ships off Odesa · 43 Trump: "I told
Putin to pull back" · 44 N. Korea halts missile shipments · 45
Omokore convicted in $823m fraud · 46 Five nations buy 430 CV90s ·
47 Dangote shares debut NGX 1 Dec · 48 Waikato gastro bug at camp ·
49 Rory Peck award for Mariam Dagger · 50 Amtrak halts Surfliner.

## Sources

Reuters, AP, BBC, FT, ONS, BOK, BSE, KCNA, phys.org, Al Jazeera,
h.ua, Saudi Energy Ministry, PowerOutage.us, FlightAware,
Sportradar, NFL. Every story first reported Thu 26 Nov 2026.
All drawings original.

## Files

- `main.py` — entrypoint: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR`
  with a SHA-256 guard (stdlib only).
- `entry.png` — the front page (JPEG bytes, 211,362 bytes,
  sha256 `4eb41344a4f3ed17dc54b665c625c15925d3267052aa4911081a535570c54a86`).
- `compose.py` — local render script (build-time only, not shipped).
- `LICENSE` — MIT.

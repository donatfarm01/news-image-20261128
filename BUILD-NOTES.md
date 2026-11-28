# Build notes — news-image-20261128

## What the entry is

A newspaper front page, "THE WORLD IN ONE DAY — Saturday 28 November 2026",
drawn programmatically with PIL (flat vector-style shapes, DejaVu fonts; no
photos, no downloaded artwork, no network). `main.ts` (Node 22, stdlib only)
copies the shipped `entry.png` to `/output/entry.png` and validates it
(PNG magic, IHDR dimensions, IEND trailer, 1 MiB cap) before reporting
its sha256.

## The day's news (all verified 2026-11-29 against reputable sources)

Lead — **Afghanistan**: explosion at a mining-explosives depot beside a
middle school in Asadabad, Kunar; 10 killed, about 110 wounded, most of
them children. Sources: BBC, NPR, CBC via OneTurn day page
(https://oneturn.news/day/2026-11-28/); AP/Reuters same day.

- **Taiwan**: local elections in 22 cities and counties; the opposition
  Kuomintang holds Taipei and New Taipei while the ruling DPP gains seats
  (best local result in a decade); China sent 33 warplanes and 8 warships
  around the island; referendum on reversing the nuclear-free policy.
  Sources: The Guardian, France 24, SCMP via OneTurn; Reuters.
- **Ukraine**: Russia says its air defences downed 1,246 Ukrainian drones
  overnight (a record claim); nine people killed across Ukraine; Kyiv
  proposes a Black Sea ceasefire so food exports can flow. Sources: The
  Straits Times, SCMP, The Hindu via OneTurn; Reuters/RFE-RL.
- **Spain**: snap general election on Sunday; polls put the conservative
  People's Party ahead of PM Pedro Sánchez's Socialists, with Vox third;
  eight years of Sánchez rule at stake. Sources: The Guardian, BBC, Al
  Jazeera via OneTurn.
- **Australia**: Labor loses the Victorian state election after 12 years;
  Liberal leader Jess Wilson to become the state's first woman to win the
  premiership at an election; Premier Ben Carroll conceded and lost his own
  seat. Sources: The Guardian via OneTurn.
- **Gaza**: Israeli strike kills two Médecins Sans Frontières guards outside
  the charity's Gaza City clinic; the Israeli military confirmed the strike.
  Sources: France 24, BBC, Middle East Eye via OneTurn.
- Footer briefs — **Myanmar**: airstrike on a wedding venue kills about 20
  (Al Jazeera, SCMP, The Hindu); **Gulf of Oman**: US forces disable the
  Palau-flagged ship Pacific Archer (CBS, PBS, Japan Times); **Riyadh**:
  Saudi air defences intercept a Houthi cruise missile (Africanews, Middle
  East Eye, The Hindu).

Early wire reports put the Kunar toll at 7 students killed / ~99 hurt; the
image uses the updated toll (10 killed, ~110 wounded) from the day's later
reporting.

## How the image was made

`draw.py` (Pillow 10.2, DejaVu Serif/Sans) draws the whole page: masthead,
lead illustration (schoolhouse, mountains, explosion burst), ballot-box,
drone, parliament and clinic-cross pictograms, and every line of text with
pixel-measured wrapping. I viewed the render three times and fixed real
defects each round: explosion overlapping the headline, body text crossing
section rules, and a footer line running past the frame edge. Final render
checked visually: no overlaps, no garbled text, nothing cut off.

## Local verification (2026-11-29, this session)

- `python3 draw.py` → entry.png, 1024x1024, 134,926 bytes.
- `node main.ts` run twice (MAKEFUN_OUTPUT_DIR=out / out2): both wrote
  134,926 bytes, 1024x1024, sha256
  ac809393fd1c8a46858aa68c1d02bbedbd01931ec341a785de51e1d53d4573ea —
  byte-identical across runs, identical to the shipped entry.png.
- Limits: 134,926 ≤ 1,048,576 bytes; 1024 ≤ 1024 px; valid PNG with
  IEND trailer (checked by main.ts itself).
- Repo files: main.ts, draw.py, entry.png, README.md (3 live make.fun
  badges), LICENSE (MIT + SPDX line), .makefun/owner.json (primary wallet),
  BUILD-NOTES.md.

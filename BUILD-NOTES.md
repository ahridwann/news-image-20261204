# BUILD NOTES — news-image-20261204

Status: FROZEN build, ~10:15 UTC Fri 4 Dec 2026 (17:15 WIB). All 24 stories
verified and rendered; zero "SWEEP SLOT" cells. Research cut-off 12:00 UTC
(19:00 WIB). One last check (~11:00–11:15 UTC) may update the Paris hero
deck if a joint declaration is published before the cut-off; otherwise this
build is final. Report to parent by ~18:45 WIB.

## Layout (draw.py, fresh code this session, Python + PIL)
- 1024×1024 PNG; paper (248,244,233), ink (26,26,26), red (176,42,30).
- Masthead "THE DAILY GLOBE", date line "Friday, 4 December 2026".
- Numbers strip: 6 verified numbers (44 / 6.00% / 12+ / +1.7% / +0.4% / 2).
- 3 heroes with drawn art: train (Kim return), bank (RBI), tanker (shadow fleet).
- Equirectangular map, coarse lon/lat continent polygons, two-pass pin
  placement (labels first, dot only if label placed; deduped by place).
  18 pins placed: Los Angeles, Washington, New York, Asunción, Barcelona,
  Paris, Rome, Kyiv, Abu Dhabi, Nagpur, Mumbai, Beijing, Manila, Seoul,
  Tokyo, Sydney, Adelaide, Melbourne.
- UTC timeline, 5 timed items (00:01, 01:15, 04:30, 05:30, 09:30).
- 24-story grid 4×6, ~18 regions.
- Footer: DATE CHECK with 12:00 UTC / 19:00 WIB cut-off.
- Headline ≤2 lines, deck ≤3 lines, checked with real DejaVu metrics;
  draw.py asserts and shrinks; one truncation was caught in QC (Chiefs deck)
  and fixed by shortening the deck text.
- main.ts: own copy-only code (not kit starter verbatim). Validates PNG
  signature + IHDR dims + 1 MiB / 1024 limits, exits 1 if over, else copies
  entry.png to MAKEFUN_OUTPUT_DIR or /output. No network at run time,
  no secrets, no Date/random in the output path.

## Determinism (frozen build, ~10:11 UTC)
- draw.py 2× → byte-identical: entry.png 189,966 bytes,
  sha256 9fd51af508a4e500ce908a9ed90f378d75f052a29aba042113529b4ec2aaf800,
  1024×1024.
- main.ts 2× into /tmp/out1, /tmp/out2 → both hash-identical to entry.png.

## Visual check (Playwright chromium-1255, ~10:11 UTC)
- Full page + 300px thumbnail + crops (masthead, heroes, map, grid top/bottom).
- Pass: masthead/date clean, footer present, thumbnail reads as a newspaper
  front page, no clipping/overlap in heroes or grid, all 18 pin labels
  legible (Seoul placed cleanly between Beijing and Tokyo; Kyiv, Rome,
  Asunción all readable), no truncation in any cell, ₱ glyph renders
  correctly in the Duterte cell.
- Fixed during the day: Chiefs deck truncation (deck shortened, re-checked);
  shadow-fleet hero deck "seized" → "boarded" for the SOUFIA1 (it was
  inspected, not detained); F1 cell rewritten after the 2025 re-serve trap
  (see below).

## Research corrections (the big ones)
- NBA Dec 2 US slate wrongly filed as 4 Dec UTC (Doncic 45, Wolves comeback,
  Spurs, Nets) — dropped; proof in RESEARCH.md.
- Chiefs 33–23 was a pre-game staff prediction, not a final; real final
  17–10 verified ~04:50 UTC.
- Ashes 2nd Test day two (Gabba, Root 135*, Starc 6/75) was the Dec 2025
  match re-served — dropped; proof in RESEARCH.md.
- F1 FP1 "Norris 1:24.485, 0.008s" reports are the 2025 Abu Dhabi race
  re-served (identical margins, P3/P4, Piastri 11th, "12 points clear";
  Reuters URL dated 2025-12-05). Real 2026 FP1 (crash.net live blog,
  Dec 4): Verstappen led at halfway (1:26.381), Norris had a lap deleted.
  Cell rewritten to verified mid-session facts only; the "12 points" claim
  dropped (not verified for 2026).
- RBI: one live-blog item wrongly said the pre-decision rate was 5.75%;
  five sources agree 5.50% → 6.00% after a 50bp hike. The 5.75% figure is
  not used anywhere.
- USA TODAY live-blog still shows a stale "Chiefs 33, Rams 23" prediction
  line — not the final; every recap agrees 17–10.
- Date traps dropped (all with true dates in RESEARCH.md): Alaska/Mexico
  quakes, Myanmar bus crash, India Parliament bills, UAE/Sudan Quad, UN
  Horn of Africa appeal, Turkey quake, Gukesh–Sindarov, Huang grilling,
  WMO El Niño, Nepal flood deaths, Mauritania boat, West Bank arson,
  ISF Gaza deployment, Nidal Hasan, Rubio NATO warning, Nobel chair
  ouster, Gagan Narang, Abhishek 140 (Dec 2), South Korea EV plan,
  Riemann AI proof, Premier League Dec 3, SpaceX launches (after cut-off),
  UK Refugee Council report, Germany KBA EV data, Trump 63 pardons,
  NHS flu data, Thames Water, ICE hunger strikes, Lebanon (1–3 Dec),
  Brand appeal, NASA wheel plea, Somalia strikes, La Scala, T. Rowe
  Price, post-quantum encryption, Riyadh missile, Germany summons,
  West Health-Gallup, CMHR resignation, Gambia election, Bucks New
  licence, San Sebastian, Toluca, Sauce Walka, Mexico mayors, WBBL,
  Colombia Tibú, Sylhet fire, Dundalk fire, UNESCO Chinese cuisine,
  Estonia border, Bolton sentencing (after cut-off), Kyiv mall strike,
  Nizhnekamsk, CAF Awards, Rubio/Ukraine, midweek football, Bitcoin
  two-year low, González return, California ranch, Carney/Bill C-39,
  BAAJA signing, Russia summons, Papua, Meloni–von der Leyen, NYC ebike
  ban, Vatican abuse report, Haiti operation, Ford recall, Ocampos
  house arrest, Jake Johnson recount, EU asylum pledges, Vučić boycott,
  Guatemala Maya tombs, Palantir Poland, Darfur drone strike, Eurozone
  PPI, UK murder probe, Gaia DR4, Brazil Amazon PRODES, Mahama Power 100,
  Korea–Japan summit, Kushner lawsuit, Russian journalist warning.
- Verified but NOT used: Baroda beat Vidarbha (SMAT) — left out to avoid
  two SMAT cells in one grid.
- Not verified / not used: Kyiv mourning was later verified and added;
  Hormuz mine claim, Gaia map release date (later found to be Dec 2).

## Files in workdir
- RESEARCH.md, stories.json, draw.py, main.ts, entry.png, LICENSE (MIT),
  qc.js + qc-*.png (visual-check shots), BUILD-NOTES.md, STATUS.md.
- No repo created, no bundle, no submit (parent handles those).
- No claim codes written anywhere (none exist yet).

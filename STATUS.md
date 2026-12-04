# STATUS — news-image-20261204

## Current state (FROZEN, ~11:00 UTC Fri 4 Dec 2026 / 18:00 WIB)
- Entry FROZEN. All 24 stories are real and verified; zero "SWEEP SLOT"
  cells. Research cut-off 12:00 UTC (19:00 WIB) — frozen before it.
- entry.png: 189,966 bytes, 1024×1024, ≤1 MiB.
  sha256 9fd51af508a4e500ce908a9ed90f378d75f052a29aba042113529b4ec2aaf800
- Determinism: draw.py 2× byte-identical; main.ts 2× hash-identical to
  entry.png (final confirmation run ~11:00 UTC).
- Visual check: PASS (Playwright chromium-1255, ~10:11 UTC) — full page,
  heroes, map, grid top/bottom, 300px thumbnail; 18 map pins placed and
  legible; no clipping, overlap or truncation; footer present; thumbnail
  reads as a newspaper front page.
- Stories: 3 heroes, 6 numbers, 18 map pins, 5 UTC timeline items,
  24 grid stories, ~18 regions.
- Paris joint declaration was NOT published before the freeze; the hero
  stands as verified (meeting + Barrot's Dec 4 fuel-supply statement).
- Final report delivered to parent ~11:00–11:45 UTC (before the 12:00 UTC
  cut-off).

## Files in workdir
- RESEARCH.md, stories.json, draw.py, main.ts, entry.png, LICENSE (MIT),
  qc.js + qc-*.png, BUILD-NOTES.md, STATUS.md.
- No repo created, no bundle, no submit (parent handles those).
- No claim codes written anywhere (none exist yet).

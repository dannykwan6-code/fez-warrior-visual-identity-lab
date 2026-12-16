# Architecture — MUSE-09 Warrior Visual Identity Lab

Python project (no `package.json`, no build system). Layout as found
2026-12-16:

| Path | Role |
|---|---|
| `generate.py` | Procedural stylised-illustration generator (Pillow polygons). Parameters in the `PARAMETERS` block at the top. Writes `renders/*.png` and `metrics.json`; computes the six recognition-test pixel metrics from classification masks. |
| `build_board.py` | Builds `MUSE-09-Visual-Board.html`, a single-file offline board with the render images embedded as base64 `data:image/png` URIs (25 embedded images at archive time). Four view modes: colour / greyscale / silhouette / 64px. |
| `validate.py` | Validation gate: render existence/dimensions, greyscale R=G=B, pure-black silhouettes, required labels (PROPOSED / UNKNOWN / CANDIDATE / evidence IDs), no external refs in the board HTML, base64 embedding present, negation-aware forbidden-claim scan, and negative controls (CANDIDATE→VERIFIED promotion and an HK-original claim must fail the gate). 55 checks. |
| `verify-board.js` | Prior headless-browser check of the board (playwright-core, file://, offline). Not part of the Python pipeline; not rerun for the archive. |
| `metrics.json` | Raw pixel metrics per scheme (weapon ratio/area, 64px weapon pixels, grey contrast, head occlusion, masked-weapon width reduction, IoU values, etc.). |
| `renders/` | Generated PNGs: A/B/C colour/silhouette/greyscale/masked-armour/masked-weapon/64px, lineups, axe-vs-greatsword, v1 controls, shield-warrior and blue-hat comparison figures. Binary — NOT UPLOADED in the archive (see `EVIDENCE.md`); regenerable with `python3 generate.py`. |
| `evidence/` | Prior headless board screenshots (4 modes, PNG, NOT UPLOADED) plus `headless-log.txt` and `validation-log.txt` (text, uploaded). |
| `README.md`, `MUSE-09-REPORT.md`, `MUSE-09-TEST-RESULTS.md`, `MODELLING-BRIEF-A.md` | Original delivery docs: usage/parameters, three-scheme comparison and recommendation, six-test results with thresholds, and the locked modelling baseline for scheme A. |
| `docs/final-handoff/` | Copied Final Handoff text docs (8 `.md` + `validate_handoff.py`), byte-identical to the handoff package. Its `reference/` images were not copied (binary, NOT UPLOADED). |
| `docs/` (archive) | Archive documentation added 2026-12-16; see `IMPLEMENTATION-REPORT.md`. |

Data flow: `generate.py` → `renders/` + `metrics.json` → `build_board.py` →
`MUSE-09-Visual-Board.html`; `validate.py` checks renders + docs + board.
The three schemes share one body-drawing function and pose; only the armour
layer and weapon differ, so "same pose" holds structurally. These are 2D
procedural illustrations, not 3D models.

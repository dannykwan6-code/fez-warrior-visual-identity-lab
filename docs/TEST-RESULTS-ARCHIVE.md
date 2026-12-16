# Test results — archive rerun (2026-12-16)

Environment: local archive-preparation machine, `python3`. This is a Python
project; there is no `package.json`, no test runner, and **no build script**
— `generate.py` / `build_board.py` regenerate outputs but were not run for
the archive (outputs already on disk; regenerating would change binaries).
Browser rerun was not required and was not done.

## Commands run today

### 1. Lab validator

```bash
cd ~/workspace/MUSE-09-Warrior-Visual-Identity-Lab && python3 validate.py
```

- Exit code: 0
- Result: `55 PASS / 0 FAIL` (render dimensions, greyscale R=G=B, pure-black
  silhouettes, label presence, offline board HTML, forbidden-claim scan,
  CANDIDATE gate, and both negative controls PASS).

### 2. Final Handoff validator (documented way, from its own directory)

```bash
cd ~/workspace/MUSE-09-Final-Handoff && python3 validate_handoff.py
```

- Exit code: 0
- Result: `60/60 PASS` (8 docs, 7 reference images present in the original
  handoff package, A-64px height 64, required tokens, no forbidden claims,
  9 zip-content checks against the existing handoff zip, and the negative
  control: a mutated copy with CANDIDATE→VERIFIED promotion plus an
  HK-original claim correctly fails).

Note: the copied `docs/final-handoff/validate_handoff.py` validates the
package layout it sits in (docs + `reference/` images); in the archive the
reference images are NOT UPLOADED, so it is expected to report those as
missing if run inside `docs/final-handoff/` — that is an archive-exclusion
effect, not a code failure. It was run against the original handoff
package above.

## Prior evidence (dated, not rerun today)

- 2026-12-16 delivery: validate 55/55; board single-file offline, 4 modes
  headless, zero console errors (`evidence/headless-log.txt`: 64px mode
  rendered 64/natural 64, console errors 0, external requests 0, broken
  images 0/16). Six recognition tests PASS for A/B/C — see
  `MUSE-09-TEST-RESULTS.md`.

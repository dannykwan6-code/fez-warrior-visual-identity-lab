# Implementation report (archive summary)

MUSE-09 Warrior Visual Identity Lab: three same-pose procedural stylised
illustrations (not 3D models) for the FEZ Reborn two-handed Warrior —
A plain chainmail + oversized axe (main showcase; user verdict 2026-12-16
「A 做主展示，收貨」; proportions locked as the modelling baseline in
`MODELLING-BRIEF-A.md`), B ceiling equipment + oversized axe (JP-layer
reference, appearance PROPOSED, not an HK original), C plain chainmail +
greatsword (post-2009 historical layer, second weapon direction). Weapon
length 1.00× height, head occlusion 0.

Full original reports (not duplicated here):

- `MUSE-09-REPORT.md` — three-scheme comparison, axe-vs-greatsword, final
  recommendation, evidence base. Headline results: all six recognition
  tests PASS for A/B/C (64px / silhouette / greyscale / armour-occluded /
  weapon-occluded degradation / side-by-side with shield-warrior and blue
  hat); v1 at weapon 0.70× failed 3 tests and only proportions/contour/
  values changed to v2, no decoration added; A↔B silhouette IoU 0.952; axe
  beat greatsword (64px 138 vs 107px, body occlusion 5.8% vs 8.6%).
- `MUSE-09-TEST-RESULTS.md` — thresholds, per-test PASS/FAIL, v1→v2 record.
- `MODELLING-BRIEF-A.md` — locked scheme-A modelling baseline.
- `docs/final-handoff/` — Final Handoff text docs copied byte-identical for
  the archive (8 docs + `validate_handoff.py`): modelling brief, technical
  spec (height 1.80m PROPOSED, weapon 1.80m, grip points 0.54/0.83m, single
  GLB with embedded textures, +Y up, forward +Z, weapon as separate mesh,
  26 bones, clips idle/walk/attack/hop/display_pose/rest, MUSE-05 five
  event names), rig/animation/VFX-anchor requirements, acceptance
  checklist, asset provenance. The 3D model is not built and not
  integrated; the six tests must be rerun on 3D renders.

Archive preparation (2026-12-16) added documentation only; see
`CHANGELOG.md`, `docs/EVIDENCE.md`, and `docs/TEST-RESULTS-ARCHIVE.md`.

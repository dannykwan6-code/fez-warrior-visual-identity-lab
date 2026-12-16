# Limitations and untested areas

Labelling discipline is preserved throughout: appearance/proportions/colours
are PROPOSED, HK appearance is UNKNOWN, and `m_gaxe44` / `m_gswd08` /
`m_gswd09` remain CANDIDATE. Anything not evidenced below is unconfirmed.

- **2D illustrations, not 3D.** A/B/C are same-pose procedural stylised
  illustrations (Pillow polygons). No 3D model has been built or integrated;
  the Final Handoff in `docs/final-handoff/` is a modelling specification
  only. The six recognition tests must be rerun on 3D renders — the 2D PASS
  does not carry over.
- **Real-human recognition untested.** The real-human 2-second recognition
  test was NOT done. The six PASS results are pixel metrics plus visual
  checks; they do not prove a player recognises the class at a glance. The
  user verdict 「A 做主展示，收貨」 (2026-12-16) accepted scheme A as the main
  showcase; it is not a substitute for the human recognition test.
- **Historical appearance UNKNOWN.** HK two-handed-weapon/armour appearance,
  chainmail colours, and male/female silhouette differences are UNKNOWN.
  Scheme B (ceiling equipment) is a JP-layer reference with PROPOSED
  appearance, not an HK original. Scheme C's greatsword belongs to the
  post-2009 historical layer. 死神斧 / 惡龍斧 are name evidence only; this
  axe is an original reconstruction and is not claimed to be either.
- **CANDIDATE assets.** `m_gaxe44` / `m_gswd08` / `m_gswd09` stay CANDIDATE;
  identity/pairing UNKNOWN; filenames must not be used to infer identity.
- **Thresholds are PROPOSED.** All six test thresholds, proportions
  (weapon 1.00× height etc.), colours, and pose are design parameters set
  before measuring, not historical measurements.
- **Archive binaries excluded.** Render/evidence PNGs, the base64-embedding
  board HTML, and the Final Handoff `reference/` images are NOT UPLOADED
  (inventory in `EVIDENCE.md`). NOT UPLOADED ≠ verified; a fresh clone must
  regenerate renders/board with `generate.py` / `build_board.py` (Pillow
  required) before `validate.py` can pass, since the validator checks the
  PNG files and board HTML on disk.
- **Environment unconfirmed.** Regeneration depends on Pillow and, for
  labelled strips, the system font `/usr/share/opentype/noto/NotoSerifCJK-Bold.ttc`
  referenced by `generate.py`; availability on other machines is unconfirmed.
  No Windows/Dell real-device check is recorded for this tool (unconfirmed).
- **Browser evidence is prior, dated.** Board headless evidence is from the
  2026-12-16 delivery; it was not rerun for the archive.

# Evidence — MUSE-09 Warrior Visual Identity Lab (archive, 2026-12-16)

## Implemented

- Three same-pose procedural stylised illustrations (2D, not 3D models):
  A plain chainmail + oversized axe (main showcase), B ceiling equipment +
  oversized axe (JP-layer reference, appearance PROPOSED), C plain
  chainmail + greatsword (post-2009 historical layer). Weapon 1.00× height,
  head occlusion 0. Generator `generate.py`, board builder `build_board.py`,
  validator `validate.py`, metrics in `metrics.json`.
- Final Handoff text docs copied byte-identical into `docs/final-handoff/`
  (8 `.md` + `validate_handoff.py`; SHA-256 verified identical at copy time).
  Modelling spec: height 1.80m PROPOSED, weapon 1.80m, grip points
  0.54/0.83m, single GLB embedded textures, +Y up forward +Z, weapon
  separate mesh, 26 bones, clips idle/walk/attack/hop/display_pose/rest,
  MUSE-05 five event names. 3D model not built, not integrated.

## Unit-tested (today's validator reruns, 2026-12-16)

- `cd ~/workspace/MUSE-09-Warrior-Visual-Identity-Lab && python3 validate.py`
  → exit 0, `55 PASS / 0 FAIL`.
- `cd ~/workspace/MUSE-09-Final-Handoff && python3 validate_handoff.py`
  → exit 0, `60/60 PASS` (including negative controls: CANDIDATE→VERIFIED
  promotion and HK-original claim correctly blocked).
- No build script exists (Python project, no `package.json`); nothing built.
- Details: `docs/TEST-RESULTS-ARCHIVE.md`.

## Browser-tested (prior evidence only, dated 2026-12-16, not rerun)

- Prior delivery evidence: board single-file offline, 4 modes headless,
  zero console errors; `evidence/headless-log.txt` records 64px mode
  rendered 64 / natural 64, console errors 0, external requests 0, broken
  images 0/16. Screenshots in `evidence/*.png` are NOT UPLOADED (below).

## Manually verified

- User verdict 2026-12-16: 「A 做主展示，收貨」 — scheme A accepted as main
  showcase; proportions locked as modelling baseline in
  `MODELLING-BRIEF-A.md`.
- Prior delivery evidence (2026-12-16): six recognition tests PASS for all
  three schemes (64px / silhouette / greyscale / armour-occluded /
  weapon-occluded degradation / side-by-side with shield-warrior and blue
  hat), pixel metrics + real images; v1 weapon 0.70× failed 3 tests, only
  proportions/contour/values changed to v2; A↔B silhouette IoU 0.952; axe
  beat greatsword (64px 138 vs 107px, occlusion 5.8% vs 8.6%).

## Not tested

- Real-human 2-second recognition test: NOT done.
- 3D model: not built, not integrated; six tests must be rerun on 3D
  renders — 2D PASS does not carry over.
- Browser/board: not rerun for the archive (prior dated evidence only).
- Fresh-clone regeneration (Pillow + system CJK font) not exercised for the
  archive; Windows/Dell real-device check unconfirmed.

## Known limitations

- See `docs/LIMITATIONS-AND-UNTESTED.md`. In short: appearance PROPOSED,
  HK appearance UNKNOWN, `m_gaxe44`/`m_gswd08`/`m_gswd09` CANDIDATE
  throughout, 死神斧/惡龍斧 name evidence only, thresholds PROPOSED,
  2D illustrations not 3D.

## NOT UPLOADED binary inventory

NOT UPLOADED ≠ verified. These files exist locally but are excluded from
the archive manifest; listing them here is an inventory record, not a
verification of their content. Regenerate renders/board locally with
`python3 generate.py` and `python3 build_board.py` (Pillow required).

`MUSE-09-Visual-Board.html` decision: UTF-8 and 2,045,976 bytes (< 2 MiB)
and secret-clean, BUT it embeds 25 render images as base64
`data:image/png` URIs. Uploading it would upload those binaries inside an
HTML file, so it is EXCLUDED and inventoried here.

| Path | Bytes | SHA-256 |
|---|---|---|
| `MUSE-09-Visual-Board.html` (embeds 25 base64 PNGs) | 2045976 | `42c663bc655b012c184def7633f6724ab9c3068ca8368c86bb90e39d83f19379` |
| `renders/64px-strip-ABC.png` | 28311 | `463f625093d7acfe6946435486dc10492030c26070729c3a49e9b5bc0f1a9b74` |
| `renders/A-64px.png` | 3643 | `48af3d4468f9fa3ab382fde7b7815d91758ff4a3baeed2c67ea8cc507970cd0d` |
| `renders/A-colour.png` | 151084 | `e597566363a6ec3ae1ee68dc39f08d6ab530e0fe8b8f491eff93d14727151048` |
| `renders/A-grayscale.png` | 106847 | `3a98fb430f3c7592f5e086aa9a07b182b037552e6503a81dcaaa27472a4c8516` |
| `renders/A-masked-armour.png` | 88422 | `552aca035e6b1d4d0aa139ddda233760256f3cf0297ec48ff5f4cdfb9d568c51` |
| `renders/A-masked-weapon.png` | 114699 | `fa965fa3288c1593873b3de73498aeb33468f7764a5dcb5db1126c065f902155` |
| `renders/A-silhouette.png` | 13337 | `fe75135958c53e0873247108d26ee435d174bd7c7d2b97cf7ba8aeffac1f3748` |
| `renders/A-v1-64px.png` | 3197 | `397a159e143b777989d6da6bf4e6b414295f9ff1407a209fa5571e2edbf1927a` |
| `renders/A-v1-colour.png` | 139518 | `d80fb56eeccad9855cfc4e00d06238bf27501633a478340a123ccf6485d3df37` |
| `renders/A-v1-silhouette.png` | 11968 | `bb89f813f2d36cd2e2155e8e89113a928e7c8ef21fb774ed470f10e95f1f2969` |
| `renders/B-64px.png` | 3599 | `45f131eb522004cbf117018cbcaf7485c2b9a0b189cdab12c27823e1782c58c0` |
| `renders/B-colour.png` | 132176 | `1bbdeb413c860b88777bb629873c37941df205df7e3d6bdd8d737307f3b4940b` |
| `renders/B-grayscale.png` | 96000 | `b7cfc55d0116127ea80729b9e756f85021b110dff89f8cc3728372e7b6f46318` |
| `renders/B-masked-armour.png` | 89672 | `b66e08288a7cf8323156e70683c9b774b3fcf147a1ffcffccaf64dd696b999aa` |
| `renders/B-masked-weapon.png` | 96285 | `71807aed0f7f6065fd591b7bdf6ba4236e9681eee3e626ed064c4bc323e145ab` |
| `renders/B-silhouette.png` | 13339 | `d6374b0558b4dc64393c2dd87f8feac81a49ae41ace1ac2b7946641f81ef4c4b` |
| `renders/C-64px.png` | 3578 | `d5e53bb40d9bf10eedc63d02cddcad76a8f4b098b6d45e7475436528e6e69440` |
| `renders/C-colour.png` | 144035 | `2fdc65669a9a078d78258863597c7fc54953c35a916af4890a31737a574a9b99` |
| `renders/C-grayscale.png` | 101301 | `1f7f0e6e0c9ab6062ed35d02a75068e31fd142bf3762a7d1760fa2fb276bb155` |
| `renders/C-masked-armour.png` | 85384 | `239a35dfe7e7fcdeb6cd524f28d140a5c5fc0ded1a45276b29bae4ba6853fe23` |
| `renders/C-masked-weapon.png` | 114699 | `fa965fa3288c1593873b3de73498aeb33468f7764a5dcb5db1126c065f902155` |
| `renders/C-silhouette.png` | 13099 | `00e3d400713576d8272265d323aa90e821f3defe9488986ce8902fba5c9e8c21` |
| `renders/axe-vs-greatsword-weapons-only.png` | 110774 | `ace839630b8709f02436b492633629743c971e882351795d30138f0b43d496e7` |
| `renders/axe-vs-greatsword.png` | 197680 | `4d40ca59ea8128d3948b02a784c6816fce11582b6815276518ad0916ffec738e` |
| `renders/before-after-v1-v2.png` | 176074 | `6e3135f315f6246e55e91b34730e856b755cb3a067a6ee3fe265fb86161e148b` |
| `renders/blue-hat-colour.png` | 74920 | `993dafe4ecdaf99cad95ffb7e0625b88bfbe4f21ec72b76eec668e51320e66ee` |
| `renders/blue-hat-silhouette.png` | 10732 | `197e5c4529cf367adadd96e99026ecefdde70ff8b2ebdbf185ca5e3fbec87127` |
| `renders/lineup-ABC.png` | 226910 | `65c1c80b6fb1db521038fd248f13e0b037890cce1ca3c00dd19872348ffba1c1` |
| `renders/lineup-classes.png` | 226954 | `6a165a84c1c5ed30fb703155e5e81bb7e9994d37fe7eadf351edebc61cf4f579` |
| `renders/shield-warrior-colour.png` | 123879 | `ef7d67fc1360b81b7c43b77bd575585567701ffe438393ef823c27df53007589` |
| `renders/shield-warrior-silhouette.png` | 11125 | `a0263bea674dc2951a9defcc65d46ddcfe61d96ee1e3f2c9cddba7a045e98337` |
| `renders/silhouette-strip-ABC.png` | 92409 | `8242cf9f20ffb52d4e0194983c587b3eba3185199c31fc81e8b3460d12908fb8` |
| `evidence/board-colour.png` | 258728 | `59524180be10c5605ed5af448078d35afb86d717d120bffa92cb7079bd049a4b` |
| `evidence/board-grayscale.png` | 221462 | `c95c518aa58a2bdcd92e9f6b42fe847551e22fdb46dfc4087e45783becf42f34` |
| `evidence/board-px64.png` | 226176 | `2299d278c5f94f4e20bd123a455c9768f0b0e75c94eb1f272fa44863124c214a` |
| `evidence/board-silhouette.png` | 191141 | `9751144c15f6b1a7a74b5742bd0d5ab8b7fa4c6c718c0ed0b4e6ca3a8f5eb2fd` |

Final Handoff reference images (not copied into this repo, not uploaded):

| Path | Bytes | SHA-256 |
|---|---|---|
| `docs/final-handoff/reference/A-64px.png` NOT COPIED / NOT UPLOADED | 3643 | `48af3d4468f9fa3ab382fde7b7815d91758ff4a3baeed2c67ea8cc507970cd0d` |
| `docs/final-handoff/reference/A-colour.png` NOT COPIED / NOT UPLOADED | 151084 | `e597566363a6ec3ae1ee68dc39f08d6ab530e0fe8b8f491eff93d14727151048` |
| `docs/final-handoff/reference/A-grayscale.png` NOT COPIED / NOT UPLOADED | 106847 | `3a98fb430f3c7592f5e086aa9a07b182b037552e6503a81dcaaa27472a4c8516` |
| `docs/final-handoff/reference/A-silhouette.png` NOT COPIED / NOT UPLOADED | 13337 | `fe75135958c53e0873247108d26ee435d174bd7c7d2b97cf7ba8aeffac1f3748` |
| `docs/final-handoff/reference/axe-dimensions.png` NOT COPIED / NOT UPLOADED | 126395 | `21790c082b5b6514ce6b2c2178fb70df012a6520d263637b2a61cd1f2647786a` |
| `docs/final-handoff/reference/front-side-back-schematic.png` NOT COPIED / NOT UPLOADED | 70353 | `0fdf8391a0b901644402ef7976974772251babe4222cb53f05c5660ae9d55cdf` |
| `docs/final-handoff/reference/lineup-classes.png` NOT COPIED / NOT UPLOADED | 226954 | `6a165a84c1c5ed30fb703155e5e81bb7e9994d37fe7eadf351edebc61cf4f579` |

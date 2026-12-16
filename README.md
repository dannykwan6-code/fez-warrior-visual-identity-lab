# MUSE-09 — Warrior Visual Identity Lab

FEZ Reborn 雙手戰士第一版視覺展示：三套同姿勢方案（A 素鏈甲＋特大斧／B 天花板裝備＋特大斧／
C 素鏈甲＋大劍）＋六項辨識度實測。原創視覺重構，唔係歷史復刻宣稱。
冇修改 FEZ-Reborn 主遊戲、M009／M010、MUSE-04 至 MUSE-08。

## 點開

- **睇板**：雙擊 `MUSE-09-Visual-Board.html`（單檔離線，圖片已內嵌 base64，唔需要網絡／server）。
  頂部掣切換原色／灰階／純黑剪影／64px 縮圖；64px 模式上面係實尺寸（高 64px），
  下面係標明「放大預覽」嘅 nearest-neighbour 放大圖。
- **睇報告**：`MUSE-09-REPORT.md`（三套比較、斧劍比較、推薦）。
- **睇測試**：`MUSE-09-TEST-RESULTS.md`（六項逐項 PASS／FAIL、門檻、v1→v2 迭代）。
- **原圖**：`renders/`（864×1280 原色／剪影／灰階、43×64 實尺寸縮圖、遮甲／遮武器、
  並排圖、武器獨立展示、修改前後圖）。

## 點改比例同武器

全部參數喺 `generate.py` 頂部 `PARAMETERS` 區，改完重跑即可重現全部 renders 同指標：

```bash
python3 generate.py        # 重出 renders/ + metrics.json（需要 Pillow）
python3 build_board.py     # 重出 MUSE-09-Visual-Board.html（內嵌新圖）
python3 validate.py        # 檔案／尺寸／標籤／禁用宣稱檢查
```

主要參數（全部 PROPOSED，單位係身高比例）：

| 參數 | 意思 | 定版值 |
|---|---|---|
| `V2.weapon_ratio` | 武器全長／身高（目標 0.9–1.1） | 1.00（v1 對照 0.70） |
| `V2.axe_bulge` | 斧面最大闊度／身高 | 0.190（v1 0.105） |
| `V2.sword_width` | 大劍劍身闊／身高 | 0.068 |
| `WEAPON_ANGLE_DEG` | 武器斜舉角度 | 50° |
| `HAND_T` | 雙手握點沿柄位置 | (0.30, 0.46) |
| `POSE` | 頭／肩／肘／髖／膝／踝／柄尾座標 | 三分側身站姿 |
| `COL` | 全部配色（PROPOSED） | 鐵灰鏈甲、深色拋光板甲、冷鋼刃 |

改任何比例後，記得睇 `metrics.json` 六項指標有冇跌穿 `MUSE-09-TEST-RESULTS.md` 嘅門檻；
跌穿就先改比例／輪廓／明暗，唔好加花紋、金飾或粒子掩蓋（任務規則）。

## 交俾建模工作線

交接包就係呢個目錄。建模時守住：

1. **身份符號**：武器全長 0.9–1.1×身高、斧面闊約 0.19×身高（約肩闊 0.9 倍）、
   雙手握距約 0.16×身高、武器斜舉過肩唔遮頭。縮到 64px、剪影、灰階都要讀得出——
   用 `renders/*-silhouette.png` 同 `*-64px.png` 做驗收對照。
2. **素甲原則**：A／C 鏈甲低反光環扣質感、皮帶布邊；B 板甲深色拋光＋金邊，
   剪影唔靠花紋（A↔B 剪影 IoU 目標 ≥0.9）。
3. **標籤唔好甩**：所有外觀 PROPOSED；HK 外形／配色／男女差異 UNKNOWN；
   大劍標 2009 後歷史層（R02-E10／E11）；m_gaxe44／m_gswd08／m_gswd09 保持 CANDIDATE，
   唔可以用嚟宣稱展示緊邊把歷史武器，唔由檔名推斷身份。
4. **唔好發明歷史**：唔加龍紋／骷髏等「死神／惡龍」字面裝飾（外形 UNKNOWN）；
   JP／TW 證據唔改寫成 HK 官方事實。
5. 建模完成後重跑六項測試（同一門檻），真人兩秒辨認要用戶 verdict 先算過。

## 檔案清單

| 檔案 | 內容 |
|---|---|
| `MUSE-09-Visual-Board.html` | 單檔離線展示板（可切換四種檢視模式） |
| `MUSE-09-REPORT.md` | 三套比較、斧劍比較、最終推薦、證據底座 |
| `MUSE-09-TEST-RESULTS.md` | 六項測試逐項結果、門檻、迭代記錄 |
| `renders/` | 全部渲染圖（原色／剪影／灰階／64px／遮甲／遮武器／並排／獨立武器／前後對照） |
| `generate.py` | 程序化生成器（參數喺頂部） |
| `build_board.py` | HTML 板生成器（base64 內嵌） |
| `validate.py` | 驗證閘門（尺寸、灰階 R=G=B、剪影純黑、標籤、禁用宣稱、陰性對照） |
| `metrics.json` | 全部像素指標原始數值 |
| `evidence/` | headless 瀏覽器截圖（四種模式）＋驗證 log |

## Public archive (2026-12-16)

This repository is a public archive snapshot (unversioned, 2026-12-16) of
the MUSE-09 Warrior Visual Identity Lab. No open-source licence is granted
for this repository's own code or content — see `docs/ATTRIBUTION.md`.
Binary files (render/evidence PNGs and the base64-embedding
`MUSE-09-Visual-Board.html`) are NOT UPLOADED; the full inventory with
sizes and SHA-256 is in `docs/EVIDENCE.md`. Regenerate them locally:

```bash
python3 generate.py        # needs Pillow; writes renders/ + metrics.json
python3 build_board.py     # writes MUSE-09-Visual-Board.html
python3 validate.py        # 55-check validation gate
```

The MUSE-09 Final Handoff text documents are in `docs/final-handoff/`
(its `reference/` images are binary and were not copied/uploaded).
Archive docs: `CHANGELOG.md`, `docs/ARCHITECTURE.md`,
`docs/LIMITATIONS-AND-UNTESTED.md`, `docs/IMPLEMENTATION-REPORT.md`,
`docs/EVIDENCE.md`, `docs/TEST-RESULTS-ARCHIVE.md`.

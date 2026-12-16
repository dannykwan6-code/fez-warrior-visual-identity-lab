# MUSE-09 Final Handoff — Warrior A 建模交接

A 方案（素鏈甲＋特大雙手斧）已獲用戶批准（2026-12-16「A 做主展示，收貨」），
本包將鎖定設計轉化成 Antigravity 可執行、可驗收嘅 3D 建模規格。
**3D 模型尚未建立、尚未整合**——本包係規格同參考，唔係完成品。

## Antigravity 任務卡（可直接複製貼上）
```
任務：建立 FEZ Reborn Warrior A 第一版 3D 模型（素鏈甲＋特大雙手斧）。
先讀 MUSE-09-Final-Handoff 全部文件，閱讀次序見 README。
鎖定數值唔可以改：身高 1.80m、武器全長 1.00×身高=1.80m（不得低於 0.90×）、
斧面外凸 0.190×=0.342m、展示姿勢 50° 斜舉過肩、雙手握點距柄尾 0.54m/0.83m、
遮頭=0、辨識嚟自武器比例/剪影/雙手握姿，唔准加花紋金飾補辨識。
交付：warrior_a.glb（單檔、貼圖內嵌、米、+Y上、forward +Z、原點地面雙腳之間、
一個skin、武器獨立mesh、骨名跟RIG表、clip: idle/walk/attack/hop/display_pose/rest）
＋驗收證據（六項辨識測試用3D render重跑、MUSE-04載入截圖、尺寸量度截圖）。
唔做：B天花板版、C大劍版、主遊戲整合、改鎖定比例。
技術限制先記錄問題＋替代方案，唔好直接改設計。
標籤：外觀細節PROPOSED、HK外形UNKNOWN、m_gaxe44/m_gswd08/m_gswd09 CANDIDATE，
原創斧唔係死神斧/惡龍斧，唔宣稱HK原版，唔宣稱已整合。
```

## 閱讀次序
1. `WARRIOR-A-MODELING-BRIEF.md` — 鎖定設計、角色／武器／姿勢尺寸
2. `WARRIOR-A-TECHNICAL-SPEC.md` — GLB 格式、座標、預算、材質、MUSE-04 相容
3. `WARRIOR-A-RIG-REQUIREMENTS.md` — 骨表、socket、skinning
4. `WARRIOR-A-ANIMATION-REQUIREMENTS.md` — clip 清單、握持、event marker
5. `WARRIOR-A-VFX-ANCHORS.md` — MUSE-05 錨點同 event 名
6. `WARRIOR-A-ACCEPTANCE-CHECKLIST.md` — 六項測試重跑＋證據要求
7. `ASSET-PROVENANCE.md` — 證據 ID、UNKNOWN／PROPOSED／CANDIDATE
8. `reference/` — A 展示圖、64px／灰階／剪影、斧尺寸圖、三面示意、並排圖

## 先做乜、唔做乜
- **先做**：A 角色＋斧 blockout（比例先行）→ display_pose 剪影對照 reference → 六項測試預跑 → 細化鏈甲／刃口弧度 → rig／skin → clip greybox → MUSE-04 驗收。
- **唔做**：B／C 完整模型、主遊戲整合、重新研究 2000FUN、新角色設計、改鎖定數值。
- 驗證本包完整性：`python3 validate_handoff.py`

# Warrior A — 技術規格（接入 FEZ Reborn 架構）

> 本文件講模型點樣**準備**接入現有架構。**尚未整合、唔可以宣稱已整合。** 整合係之後嘅工作，唔係今次建模交付。

## 1. 現有架構事實（已核實，建模要配合）
- FEZ Reborn：Three.js ^0.170 + TypeScript + Vite。
- 現有 Warrior 係 placeholder：capsule r=0.35、length 0.9、centre y=0.95（頂約 1.75 m）；placeholder sword box 長 1.7 m。
- weaponMount Group 位置 (0.45, 1.15, 0)、rotZ=-0.5（placeholder 掛法，正式模型用 socket_weapon，見 RIG）。
- 模型 forward = **+Z**（nose cone 喺 +Z；facingYaw=atan2(vx,vz)；group.rotation.y=facingYaw）。
- Root 喺腳底 y=0 地面。
- **Scale 檢查項**：正式模型 1.80 m vs placeholder 頂約 1.75 m，相差約 3%——整合時要核對碰撞／鏡頭／名牌高度，記錄結果，唔好喺建模階段自行縮到 1.75 m 改設計。

## 2. 格式與座標（硬性）
- **單檔 GLB**（glTF 2.0 binary），貼圖內嵌。`.gltf`＋外部 .bin／貼圖**唔接受**（MUSE-04 單檔 picker 限制，拖唔入）。
- 單位：米。+Y 上、forward **+Z**、原點喺地面雙腳之間中心（y=0 接地）。
- Apply transforms；scale 全部 1.0；**無負 scale**；無 leftover camera／light；法線正確向外。
- 武器獨立 mesh／node（見 §4），角色一個 skin（見 RIG）。

## 3. 預算（PROPOSED，超出要記錄理由）
| 項目 | 建議範圍 |
|---|---|
| 角色三角面 | 8,000–15,000 |
| 斧三角面 | 1,500–3,000 |
| 貼圖 | 角色 1024×1024（或 2×512 分組）；斧 512×512 |
| 材質數 | ≤5（見 §5 分組） |
| GLB 檔大小 | 目標 ≤8 MB（含動畫） |

## 4. 武器獨立 Mesh
- 斧係獨立 mesh＋獨立 node，唔 skin 入身體；經 socket_weapon（右手骨下 empty）掛載。
- 理由：日後換 C 大劍（第二武器方向）唔使重做角色；MUSE-05 trail 錨點掛喺武器 node。
- 武器 node 原點放 grip_primary（距柄尾 0.54 m 處），柄軸對齊本地 +Y（記錄軸向，唔好俾整合方猜）。
- grip_secondary、vfx 錨點係武器 node 下嘅 empty（見 VFX-ANCHORS）。

## 5. 材質及貼圖分組（PBR metallic-roughness）
材質名固定（ASCII）：`chainmail`／`leather_cloth`／`skin_hair`／`steel_weapon`／`wood_shaft`。
- chainmail：鐵灰、低反光（roughness 高、metallic 中低），環扣用 normal／roughness 貼圖表現，唔好逐環建模爆面數。
- steel_weapon：冷鋼，刃口較亮；灰階明度要維持武器 vs 甲差 ≥25（驗收測試 3）。
- Vertex colour 可選，但注意 MUSE-04 skin weight 檢視會覆蓋顯示，唔好靠 vertex colour 做唯一上色。
- 貼圖色彩空間：baseColor 用 sRGB，normal／roughness／metallic 用 linear；UV 無重疊到影響烘焙（如有烘焙記錄）。

## 6. GLB 匯出檢查清單
- [ ] Modifiers 已 apply（或記錄保留邊啲）
- [ ] Transforms applied、scale=1、無負 scale
- [ ] 法線正確、tangent 已匯出（如用 normal map）
- [ ] UV 齊全、貼圖內嵌、材質名跟 §5
- [ ] 骨骼名跟 RIG 表、一個 skin、武器獨立 node
- [ ] 動畫 clip 名跟 ANIMATION 表、sampling 30fps、in-place、root motion off
- [ ] 無 camera／light／多餘 empty（規格要求嘅 socket／錨點除外）
- [ ] 檔名：`warrior_a.glb`（版本另加後綴記錄，唔好覆蓋唔留版本）

## 7. MUSE-04 Skeleton & Animation Studio 相容
- 拖放 GLB 載入；骨骼樹可選骨、skin weight 色階＋統計可查；clip list 可 play／pause／scrub／loop／速度。
- 工具無 IK、只有手動旋轉——bind pose 必須乾淨，唔好靠 IK 修正先企得正。
- Multi-skin 注意：工具以第一個 skin 骨序為主——身體保持**一個 skin**，武器唔 skin。
- MUSE-04 內置測試 rig 係程序生成 15 骨，唔係要跟嘅目標骨架；跟 RIG-REQUIREMENTS 骨表。
- 驗收要附 MUSE-04 載入截圖證據（見 ACCEPTANCE-CHECKLIST）。

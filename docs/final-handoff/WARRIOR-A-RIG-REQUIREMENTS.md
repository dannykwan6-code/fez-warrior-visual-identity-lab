# Warrior A — Rig 規格

> 骨名 ASCII、camelCase，一套到底，唔好混 DEF- 前綴。座標：米、+Y 上、forward +Z、原點地面雙腳之間。
> 3D 模型尚未建立；本文件係 rig 要求，唔係完成宣稱。

## 1. 骨骼表（26 骨＋手指可選）
| 骨名 | 父骨 | 用途 |
|---|---|---|
| root | — | 角色根，喺原點 (0,0,0)，in-place clip 唔郁 |
| hips | root | 骨盆，y≈0.97 m，hop 垂直位移經 hips |
| spine | hips | 腰 |
| chest | spine | 胸，扭轉主要骨 |
| neck | chest | 頸 |
| head | neck | 頭，頭中心 y≈1.665 m |
| clavicleL / clavicleR | chest | 鎖骨，肩甲跟呢度＋upperArm 混合 |
| upperArmL / upperArmR | clavicleL/R | 上臂，肩 y≈1.51 m |
| forearmL / forearmR | upperArmL/R | 前臂 |
| handL / handR | forearmL/R | 手；handR 下掛 socket_weapon |
| thighL / thighR | hips | 大腿 |
| shinL / shinR | thighL/R | 小腿 |
| footL / footR | shinL/R | 腳 |
| toeL / toeR | footL/R | 腳趾 |
| finger bones（可選，建議） | handL/R | 每手至少 thumb＋index／middle／ring 合併組，包柄用；如唔做手指骨，手型要預先握柄形並記錄 |

## 2. 必須保留嘅 Empty／Socket
| 名 | 掛喺 | 用途 |
|---|---|---|
| socket_weapon | handR | 斧 node 掛點；原點對 grip_primary，柄軸本地 +Y |
| grip_primary | 武器 node | 右手主握標記（距柄尾 0.54 m） |
| grip_secondary | 武器 node | 左手副握標記（距柄尾 0.83 m），左手 IK／約束目標 |
| ik_target_handL | root（動畫層） | 雙手握持約束目標，位置跟 grip_secondary |
| vfx_* 錨點 | 見 VFX-ANCHORS | 特效掛點，唔參與 skinning |

Socket／錨點唔可以有 skin weight，唔可以俾動畫刪走或改名。

## 3. Skinning 要求
- 每 vertex 最多 **4** 個 influence，weights normalized（總和 1）。
- 身體**一個 skin**；武器唔 skin、獨立 mesh。
- 鏈甲裙：前片 weight 分俾 thighL／thighR＋hips 混合，跨步／hop 唔穿腿、唔硬拉。
- 肩甲：clavicle＋upperArm 混合，舉手唔切入頸／胸。
- 袖口／護腕跟 forearm；手套跟 hand＋finger（如有）。
- Bind pose：T-pose 或 A-pose（記錄選擇），骨方向一致、無 twist 錯誤；MUSE-04 無 IK，bind pose 要乾淨。
- 變形測試姿勢（逐個截圖交回）：雙手舉斧過頭、display_pose 50°、深蹲、側跳落地、軀幹扭轉 35°、單膝跪、武器下垂。

## 4. Root Motion 政策
- 所有 clip **in-place**，root 留喺原點，位移由遊戲邏輯控制。
- Hop 垂直位移經 hips 上落（記錄幅度，PROPOSED greybox），唔好郁 root。
- Walk 原地循環，步幅同遊戲移動速度嘅對應留整合階段校準，記錄假設速度。

## 5. MUSE-04 檢查要求
- GLB 拖入 MUSE-04：骨骼樹齊 26 骨可選、逐骨 skin weight 色階＋統計正常、clip list 齊全可 scrub。
- socket_weapon／grip 位置喺工具入面要睇得出、量得到（empty 顯示或記錄座標）。
- 附截圖：骨骼樹、handR weight、display_pose 握柄對位。

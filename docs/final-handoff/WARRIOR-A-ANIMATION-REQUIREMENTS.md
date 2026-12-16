# Warrior A — 動畫規格（第一版 greybox）

> 所有時長／節奏係 **PROPOSED greybox 佔位**。歷史起手／active／後搖時間 **UNKNOWN**（Mission 004 量度唔可靠），唔可以當 FEZ 原版 timing。
> 戰鬥邏輯擁有傷害／命中判定；動畫只提供視覺＋event marker 數據。VFX 見 VFX-ANCHORS。
> 3D 模型同動畫尚未建立；本文件係要求規格。

## 1. Clip 清單（v1）
| Clip 名 | 內容 | Loop | 時長（PROPOSED） |
|---|---|---|---|
| idle | 基本站姿呼吸微動、雙手握柄、斧斜靠肩側唔遮頭 | loop | 2.0 s |
| walk | 原地行走循環、斧隨步微晃唔打腿 | loop | 0.8 s |
| attack | 一招通用雙手揮斧 greybox（舉斧→斜劈→收勢） | once | 0.9 s |
| hop | Q/E 側跳＋垂直跳（遊戲已有 placeholder 行為） | once | 0.45 s |
| display_pose | **50° 斜舉過肩**靜態展示姿勢（辨識測試用） | static/loop | 1.0 s 靜止 |
| rest | 武器下垂低握、刃唔穿地唔穿腿 | loop | 2.0 s |

命名：全小寫 snake_case，跟上表一字不改。Sampling 30fps，in-place，root motion off（見 RIG）。

## 2. Event Marker（數據，唔係判定）
attack clip 必須標（時間點 PROPOSED，整合時由戰鬥邏輯校準）：
`skill_start`（起手）→ `attack_active`（揮動生效窗開始）→ `hit_confirmed`（由戰鬥邏輯觸發，動畫只預留位置）→ `skill_recovery`（後搖）→ `skill_finished`（結束）。
Marker 以 clip 時間／frame 記錄成交付文件，唔好燒死喺模型入面扮判定。

## 3. 雙手握持（硬性）
- 全程雙手握柄：右手跟 socket_weapon／grip_primary（0.54 m），左手 IK／約束跟 grip_secondary（0.83 m），手距 0.288 m。
- attack 揮動期間左手唔可以甩柄、穿柄或滑到斧頭；如 IK 喺工具鏈做唔到，逐 frame 手動對位並記錄。
- idle／display_pose 武器唔遮頭（遮頭 = 0）；斧掃路徑唔穿頭、唔穿腿、唔穿地。
- 鏈甲裙喺 walk／hop／attack 唔穿腿（變形截圖見 RIG 測試姿勢）。

## 4. 活動空間預留
肩屈 ≥120°、肘屈 ≥130°、髖屈 ≥90°、膝屈 ≥110°、軀幹扭轉 ≥35°（PROPOSED 下限，見 MODELING-BRIEF §4）。
如模型／rig 達唔到：記錄邊個關節、差幾多、替代方案，唔好靜靜縮細斧或改握點就交貨。

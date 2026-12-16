# Warrior A — VFX 錨點規格（配合 MUSE-05）

> VFX 只負責視覺，**唔負責傷害或碰撞判定**。判定由戰鬥邏輯擁有。
> Event 名跟 MUSE-05 一字不改：`skill_start`、`attack_active`、`hit_confirmed`、`skill_recovery`、`skill_finished`。
> Slash trail 掛 `attack_active`；impact 掛 `hit_confirmed`。

## 1. 錨點 Empty（ASCII 名，唔可以改名／刪走）
| 錨點 | 父節點 | 位置（本地座標，米） | 用途 |
|---|---|---|---|
| vfx_axe_tip | 武器 node | 斧頭頂端（距柄尾 1.80 m 沿柄軸） | trail 頂點、揮動軌跡 |
| vfx_axe_edge_mid | 武器 node | 刃口弧中點（外凸 0.342 m 處） | trail 中線 |
| vfx_axe_edge_heel | 武器 node | 刃口下端（近柄，距柄尾約 1.32 m） | trail 底點 |
| vfx_grip_primary | 武器 node | grip_primary（距柄尾 0.54 m） | 手部光效／蓄力參考 |
| vfx_ground | root | (0, 0, 0) 雙腳之間地面 | 地面衝擊／落地震波 |
| vfx_chest | chest 骨 | 胸口前方 0.15 m | 受擊／狀態光效參考 |

武器本地座標：原點 grip_primary、柄軸 +Y（向斧頭）、刃口方向記錄為本地 +X 或 +Z（二揀一寫明，整合方唔使猜）。
Trail ribbon 參考線＝vfx_axe_tip → vfx_axe_edge_mid → vfx_axe_edge_heel 嘅刃口線，唔係柄線。

## 2. Event 對應
| Event | 視覺觸發 |
|---|---|
| skill_start | 起手微光（可選，低調，唔遮剪影） |
| attack_active | slash trail 沿刃口線生成 |
| hit_confirmed | impact 喺命中點（戰鬥邏輯俾位置，錨點只作參考） |
| skill_recovery | trail 消散 |
| skill_finished | 清理殘留 |

## 3. 限制
- 錨點唔參與 skinning、無 weight。
- 特效唔可以靠加粒子掩蓋辨識問題；辨識失敗改比例／輪廓／明暗（見 ACCEPTANCE）。
- 錨點位置如因建模調整，更新本表數字交回，唔好靜靜移位。

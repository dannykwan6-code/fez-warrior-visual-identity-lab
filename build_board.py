#!/usr/bin/env python3
"""Build MUSE-09-Visual-Board.html — single-file offline, images embedded base64."""
import base64, io, json, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "renders")
M = json.load(open(os.path.join(HERE, "metrics.json"), encoding="utf-8"))


def uri(name, width=None, light_bg=False):
    img = Image.open(os.path.join(R, name))
    if light_bg and img.mode == "RGBA":
        bg = Image.new("RGB", img.size, (238, 238, 240))
        bg.paste(img, (0, 0), img.split()[3])
        img = bg
    if width and img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


schemes = {}
for s in "ABC":
    schemes[s] = dict(
        colour=uri(f"{s}-colour.png", 480),
        grayscale=uri(f"{s}-grayscale.png", 480),
        silhouette=uri(f"{s}-silhouette.png", 480, light_bg=True),
        px64=uri(f"{s}-64px.png"),  # actual 64px-high file, no resize
    )
extra = dict(
    classes=uri("lineup-classes.png", 1200),
    axe_sword=uri("axe-vs-greatsword.png", 1100),
    weapons_only=uri("axe-vs-greatsword-weapons-only.png", 1100),
    masked_armour=uri("A-masked-armour.png", 420),
    masked_weapon=uri("A-masked-weapon.png", 420),
    before_after=uri("before-after-v1-v2.png", 1100),
    strip64=uri("64px-strip-ABC.png", 900),
)

cards = {
    "A": ("A — 素鏈甲＋特大斧", "主展示建議",
          "素鏈甲、低裝飾；特大雙手斧係主要身份符號。鏈甲起手層證據：JP R02-E05；雙手武天花板 125：JP R02-E03。",
          "PROPOSED：配色／站姿／比例／斧形全部原創重構", "UNKNOWN：HK 外形／鏈甲實際配色／男女剪影差異"),
    "B": ("B — 天花板裝備＋特大斧", "甲升級、符號不變",
          "參考 JP 勇者／パーシヴァル 天花板層（R02-E05／E06）；無原始圖像證據嘅外觀一律原創重構。深色拋光板甲＋金邊，剪影唔靠花紋。",
          "PROPOSED：板甲外觀／配色／裝飾全部原創；不是 HK 原版、不是準確復刻",
          "UNKNOWN：HK 天花板外形同數值；JP 外觀細節無圖像證據"),
    "C": ("C — 素鏈甲＋大劍", "第二武器方向",
          "保留素鏈甲，改特大雙手大劍。大劍類別屬 2009 年後歷史層：JP 2009-04-26（R02-E10）、HK 2010-01 轉載層（R02-E11），不是開服武器。",
          "PROPOSED：劍形／配色／比例原創重構", "UNKNOWN：HK 大劍實際外形"),
}

card_html = ""
for s in "ABC":
    title, sub, desc, prop, unk = cards[s]
    m = M[s]
    card_html += f"""
    <article class="card">
      <h3>{title}</h3><p class="sub">{sub}</p>
      <div class="stage"><img id="img-{s}" alt="{title}" src="{schemes[s]['colour']}"></div>
      <div class="stage64" id="stage64-{s}" hidden>
        <img class="px64actual" alt="{title} 64px 實尺寸" src="{schemes[s]['px64']}">
        <span class="cap">64px 實尺寸（高 64px）</span>
        <img class="px64zoom" alt="{title} 64px 放大預覽" src="{schemes[s]['px64']}">
        <span class="cap">放大預覽（nearest-neighbour，唔係實尺寸）</span>
      </div>
      <p>{desc}</p>
      <p class="tag proposed">{prop}</p>
      <p class="tag unknown">{unk}</p>
      <table class="mini">
        <tr><td>武器／身高</td><td>{m['weapon_ratio_param']:.2f}（bbox 對角 {m['weapon_bbox_diag_ratio']:.2f}）</td></tr>
        <tr><td>武器面積佔比</td><td>{m['weapon_area_pct']:.1f}%</td></tr>
        <tr><td>64px 武器像素</td><td>{m['px64_weapon']} px（{m['px64_weapon_pct']:.1f}%）</td></tr>
        <tr><td>灰階對比（武器 vs 甲）</td><td>{m['grey_contrast']:.1f}</td></tr>
        <tr><td>遮頭像素</td><td>{m['head_occlusion_px']}</td></tr>
      </table>
    </article>"""

cmp_ = M["comparison"]
html = f"""<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MUSE-09 — 雙手戰士視覺身份實驗室</title>
<style>
 body{{margin:0;background:#14171d;color:#ece9e2;font-family:"Noto Serif TC","PingFang TC","Microsoft JhengHei",serif}}
 main{{max-width:1240px;margin:0 auto;padding:28px 20px 60px}}
 h1{{font-size:30px;margin:0 0 6px}} h2{{font-size:22px;margin:38px 0 12px;border-bottom:1px solid #3a3f4a;padding-bottom:8px}}
 .core{{font-size:19px;color:#e8c97a}} p{{line-height:1.65;color:#cfd3db}}
 .warn{{background:#23262f;border-left:4px solid #e8c97a;padding:12px 16px;border-radius:6px}}
 .modes{{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}}
 button{{background:#23262f;color:#ece9e2;border:1px solid #4a505e;border-radius:8px;padding:10px 20px;font-size:16px;cursor:pointer;font-family:inherit}}
 button.active{{background:#e8c97a;color:#1a1c22;border-color:#e8c97a;font-weight:bold}}
 .cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px}}
 .card{{background:#1c1f27;border:1px solid #333845;border-radius:12px;padding:16px}}
 .card h3{{margin:0;font-size:19px}} .sub{{color:#e8c97a;margin:2px 0 10px}}
 .stage img{{width:100%;border-radius:8px;display:block}}
 .stage64{{background:#2a2e38;border-radius:8px;padding:16px;text-align:center}}
 .px64actual{{height:64px;image-rendering:auto;display:block;margin:0 auto}}
 .px64zoom{{height:256px;image-rendering:pixelated;display:block;margin:14px auto 0}}
 .cap{{display:block;color:#aab0bc;font-size:13px;margin-top:6px}}
 .tag{{font-size:13px;padding:7px 10px;border-radius:6px;line-height:1.5}}
 .proposed{{background:#2b3350;color:#c3d2ff}} .unknown{{background:#40342a;color:#f0cf9f}}
 table{{border-collapse:collapse;width:100%;margin:12px 0}}
 td,th{{border:1px solid #3a3f4a;padding:8px 10px;text-align:left;font-size:15px}}
 th{{background:#23262f}} .mini td{{font-size:14px;padding:6px 8px}}
 .pass{{color:#8fd98a;font-weight:bold}} .fail{{color:#f0927f;font-weight:bold}}
 img.wide{{width:100%;border-radius:10px;display:block}}
 .pair{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}}
 .pair img{{width:100%;border-radius:10px}}
 footer{{color:#8b919e;font-size:14px;margin-top:44px;line-height:1.7}}
</style></head><body><main>
<h1>MUSE-09 — Warrior Visual Identity Lab</h1>
<p class="core">核心定位：「一把大過人嘅武器，揸喺著素甲嘅人手上。」身份辨識度優先於華麗程度（R02-E31，用戶決定）。</p>
<div class="warn"><p style="margin:0">本板係<b>原創視覺重構</b>，不是聲稱還原歷史原版裝備。三套同一人物比例、同一姿勢、同一鏡頭、同一光源（左上光），只換甲層同武器。所有配色／站姿／比例／裝飾標 <b>PROPOSED</b>；無證據嘅顏色／剪影／男女差異保持 <b>UNKNOWN</b>。HK／JP／TW 證據分開標示，JP／TW 證據唔會改寫成 HK 官方事實。M009 候選 m_gaxe44／m_gswd08／m_gswd09 全程保持 <b>CANDIDATE</b>，唔用作主視覺身份宣稱，唔由檔名推斷歷史武器身份。</p></div>

<h2>三套方案並排（可切換檢視模式）</h2>
<div class="modes" role="group" aria-label="檢視模式">
 <button data-mode="colour" class="active">原色</button>
 <button data-mode="grayscale">灰階</button>
 <button data-mode="silhouette">純黑剪影</button>
 <button data-mode="px64">64px 縮圖</button>
</div>
<section class="cards">{card_html}</section>
<p>人物高約佔畫面 {M['A']['body_height_pct']:.0f}%（含武器尖約 {M['A']['figure_height_pct']:.0f}%）；武器全長 {M['A']['weapon_ratio_param']:.2f} 倍身高（目標 0.9–1.1，PROPOSED）；武器遮頭像素 = 0。三分側身、雙腳前後、雙手握柄、武器斜舉過肩，非 T-pose。</p>

<h2>六項辨識測試摘要（門檻 PROPOSED，詳見 MUSE-09-TEST-RESULTS.md）</h2>
<table>
<tr><th>測試</th><th>門檻</th><th>A</th><th>B</th><th>C</th><th>v1 第一版（對照）</th></tr>
<tr><td>1. 64px 縮圖</td><td>武器 ≥90px 且 ≥18%</td>
<td class="pass">PASS {M['A']['px64_weapon']}px／{M['A']['px64_weapon_pct']:.1f}%</td>
<td class="pass">PASS {M['B']['px64_weapon']}px／{M['B']['px64_weapon_pct']:.1f}%</td>
<td class="pass">PASS {M['C']['px64_weapon']}px／{M['C']['px64_weapon_pct']:.1f}%</td>
<td class="fail">FAIL {M['A_v1']['px64_weapon']}px／{M['A_v1']['px64_weapon_pct']:.1f}%</td></tr>
<tr><td>2. 純黑剪影</td><td>武器 ≥0.90×身高、面積 ≥18%、雙手握柄</td>
<td class="pass">PASS {M['A']['weapon_area_pct']:.1f}%</td><td class="pass">PASS {M['B']['weapon_area_pct']:.1f}%</td>
<td class="pass">PASS {M['C']['weapon_area_pct']:.1f}%</td>
<td class="fail">FAIL 0.70×／{M['A_v1']['weapon_area_pct']:.1f}%</td></tr>
<tr><td>3. 灰階</td><td>武器 vs 甲明度差 ≥25</td>
<td class="pass">PASS {M['A']['grey_contrast']:.1f}</td><td class="pass">PASS {M['B']['grey_contrast']:.1f}</td>
<td class="pass">PASS {M['C']['grey_contrast']:.1f}</td>
<td class="fail">FAIL {M['A_v1']['grey_contrast']:.1f}</td></tr>
<tr><td>4. 遮甲（剩武器＋姿勢）</td><td>武器面積 ≥18%、長度 ≥0.90×</td>
<td class="pass">PASS</td><td class="pass">PASS</td><td class="pass">PASS</td><td class="fail">FAIL</td></tr>
<tr><td>5. 遮武器（應退化普通戰士）</td><td>武器像素 = 0、剪影闊度跌 ≥25%</td>
<td class="pass">PASS −{M['A']['masked_weapon_width_reduction_pct']:.0f}%</td>
<td class="pass">PASS −{M['B']['masked_weapon_width_reduction_pct']:.0f}%</td>
<td class="pass">PASS −{M['C']['masked_weapon_width_reduction_pct']:.0f}%</td><td>—</td></tr>
<tr><td>6. 同盾戰／小藍帽並排</td><td>剪影 IoU ≤0.65／≤0.60</td>
<td class="pass">PASS {cmp_['iou_A_shield']:.2f}／{cmp_['iou_A_bluehat']:.2f}</td>
<td class="pass">PASS（同 A 武器）</td>
<td class="pass">PASS {cmp_['iou_C_shield']:.2f}／{cmp_['iou_C_bluehat']:.2f}</td><td>—</td></tr>
</table>
<p>A↔B 剪影 IoU = {cmp_['iou_A_B']:.3f}：甲升級咗，職業符號冇變。注意：兩秒真人辨認未做真人測試，以上係像素指標＋視覺檢查，用戶 verdict 待定。</p>
<img class="wide" alt="64px 實尺寸同放大預覽" src="{extra['strip64']}">

<h2>遮甲／遮武器（方案 A 示範）</h2>
<div class="pair">
 <div><img alt="遮甲：只剩武器同姿勢" src="{extra['masked_armour']}"><p>遮甲：甲變灰色剪影，剩武器＋姿勢，仍然讀得出雙手戰。</p></div>
 <div><img alt="遮武器：退化普通戰士" src="{extra['masked_weapon']}"><p>遮武器：即刻退化普通戰士——辨識嚟自武器，唔係甲花紋（陰性對照）。</p></div>
</div>

<h2>斧 vs 大劍（同人物比例獨立展示）</h2>
<img class="wide" alt="特大斧同特大劍人物比例比較" src="{extra['axe_sword']}">
<img class="wide" style="margin-top:14px" alt="兩把武器獨立展示，左棒係身高" src="{extra['weapons_only']}">
<table>
<tr><th>比較</th><th>特大斧（A）</th><th>特大劍（C）</th></tr>
<tr><td>64px 武器像素</td><td>{M['A']['px64_weapon']}px（{M['A']['px64_weapon_pct']:.1f}%）</td><td>{M['C']['px64_weapon']}px（{M['C']['px64_weapon_pct']:.1f}%）</td></tr>
<tr><td>武器面積佔比</td><td>{M['A']['weapon_area_pct']:.1f}%</td><td>{M['C']['weapon_area_pct']:.1f}%</td></tr>
<tr><td>灰階對比</td><td>{M['A']['grey_contrast']:.1f}</td><td>{M['C']['grey_contrast']:.1f}</td></tr>
<tr><td>武器遮擋人物（佔身體面積）</td><td>{M['A']['weapon_over_body_pct']:.1f}%</td><td>{M['C']['weapon_over_body_pct']:.1f}%（長柄斜過軀幹）</td></tr>
<tr><td>同盾戰剪影 IoU／同小藍帽 IoU</td><td>{cmp_['iou_A_shield']:.2f}／{cmp_['iou_A_bluehat']:.2f}</td><td>{cmp_['iou_C_shield']:.2f}／{cmp_['iou_C_bluehat']:.2f}</td></tr>
<tr><td>歷史層</td><td>雙手斧早期層；死神斧 TW R02-E18、惡龍斧 HK-oriented 混合來源 R02-E24——名有證據，外形 UNKNOWN，本斧不是宣稱其中任何一把</td>
<td>大劍 2009 後層：JP 2009-04-26 R02-E10、HK 2010-01 轉載層 R02-E11</td></tr>
</table>
<p><b>推薦：主展示用特大斧</b>（64px／剪影／灰階三項都領先，遮擋較少，年代讀法啱「經典」定位）；大劍保留第二武器方向，標明年代較後。</p>

<h2>同盾戰、小藍帽並排（測試 6）</h2>
<img class="wide" alt="雙手戰、盾戰、小藍帽並排" src="{extra['classes']}">
<p>盾戰同小藍帽係 PROPOSED 對照圖（同一畫風／身高）。小藍帽嘅藍只係綽號層證據，袍色 PROPOSED，唔宣稱成套藍色。盾戰武器面積佔比 {cmp_['shield_weapon_area_pct']:.1f}%、小藍帽法杖 {cmp_['bluehat_weapon_area_pct']:.1f}%，雙手戰 A 係 {M['A']['weapon_area_pct']:.1f}%——武器焦點唔會被搶走。</p>

<h2>v1 → v2 迭代（先改比例，唔加裝飾）</h2>
<img class="wide" alt="v1 同 v2 修改前後比較" src="{extra['before_after']}">
<p>v1 武器 0.70×身高、斧面細：64px／剪影／灰階三項 FAIL。v2 只改武器比例（1.00×身高、斧面加闊）同明暗結構（B 板甲改深色拋光，灰階對比 16.7 → {M['B']['grey_contrast']:.1f}），冇加花紋、金飾或粒子，三項轉 PASS。詳見 MUSE-09-TEST-RESULTS.md。</p>

<h2>證據底座（歷史同提案分開）</h2>
<table>
<tr><th>主張</th><th>證據</th><th>地區</th><th>分級</th></tr>
<tr><td>素鏈甲 チェイン 戰士起手經典層</td><td>R02-E05</td><td>JP</td><td>HISTORICAL_DOCUMENT</td></tr>
<tr><td>雙手武天花板 125、大劍 135</td><td>R02-E03</td><td>JP</td><td>HISTORICAL_DOCUMENT</td></tr>
<tr><td>天花板層：勇者／パーシヴァル</td><td>R02-E05／E06</td><td>JP</td><td>HISTORICAL_DOCUMENT</td></tr>
<tr><td>死神斧名（外形 UNKNOWN）</td><td>R02-E18</td><td>TW</td><td>VETERAN_REPORT</td></tr>
<tr><td>惡龍斧名（外形 UNKNOWN）</td><td>R02-E24</td><td>HK-oriented 混合來源</td><td>HISTORICAL_DOCUMENT（唔係 HK 官方）</td></tr>
<tr><td>大劍類別 JP 2009-04-26</td><td>R02-E10</td><td>JP</td><td>HISTORICAL_DOCUMENT</td></tr>
<tr><td>大劍 HK 2010-01（轉載層）</td><td>R02-E11</td><td>HK</td><td>HISTORICAL_DOCUMENT（轉載層）</td></tr>
<tr><td>玩家以造型認人</td><td>R02-E29</td><td>EN/NA</td><td>VETERAN_REPORT</td></tr>
<tr><td>辨識度優先準則</td><td>R02-E31</td><td>Project</td><td>PROPOSED（用戶決定）</td></tr>
<tr><td>M009 m_gaxe44／m_gswd08／m_gswd09</td><td>—</td><td>—</td><td>CANDIDATE，身份 UNKNOWN，配對 UNKNOWN</td></tr>
</table>
<p>UNKNOWN（唔填）：HK 雙手武官方外形、死神斧／惡龍斧實際剪影配色、鏈甲實際配色、男女剪影差異、HK 天花板外形。RESEARCH-02B 已補 HK 名／等級層，剪影／顏色仍 UNKNOWN。</p>

<footer>MUSE-09 Warrior Visual Identity Lab・程序化風格插畫（非 3D 模型、非歷史復刻）・單檔離線 HTML，圖片已內嵌，雙擊即可開啟，唔需要網絡。生成腳本 generate.py／build_board.py 可重跑。真人兩秒辨認未測試，用戶 verdict 待定。</footer>
</main>
<script>
const SRC = {json.dumps({s: {k: schemes[s][k] for k in ("colour", "grayscale", "silhouette")} for s in "ABC"})};
document.querySelectorAll("[data-mode]").forEach(btn => {{
  btn.addEventListener("click", () => {{
    document.querySelectorAll("[data-mode]").forEach(b => b.classList.toggle("active", b === btn));
    const mode = btn.dataset.mode;
    for (const s of ["A", "B", "C"]) {{
      const img = document.getElementById("img-" + s);
      const stage64 = document.getElementById("stage64-" + s);
      if (mode === "px64") {{ img.parentElement.hidden = true; stage64.hidden = false; }}
      else {{ img.parentElement.hidden = false; stage64.hidden = true; img.src = SRC[s][mode]; }}
    }}
  }});
}});
</script></body></html>"""

out = os.path.join(HERE, "MUSE-09-Visual-Board.html")
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, os.path.getsize(out), "bytes")

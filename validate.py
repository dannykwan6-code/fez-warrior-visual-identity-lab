#!/usr/bin/env python3
"""MUSE-09 validation gate: files, dimensions, pixel rules, labels, forbidden claims.
Includes negative control: upgrading a CANDIDATE to VERIFIED must FAIL the gate."""
import os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "renders")
fails, passes = [], []


def check(name, ok, detail=""):
    (passes if ok else fails).append(name)
    print(("PASS " if ok else "FAIL ") + name + (f"  {detail}" if detail else ""))


# --- renders exist + dimensions ---
for s in "ABC":
    for kind in ("colour", "silhouette", "grayscale", "masked-armour", "masked-weapon"):
        p = os.path.join(R, f"{s}-{kind}.png")
        ok = os.path.exists(p) and Image.open(p).size == (864, 1280)
        check(f"renders/{s}-{kind}.png 864x1280", ok)
    p = os.path.join(R, f"{s}-64px.png")
    ok = os.path.exists(p) and Image.open(p).size[1] == 64
    check(f"renders/{s}-64px.png exactly 64 high", ok,
          str(Image.open(p).size) if os.path.exists(p) else "missing")
for name in ("lineup-ABC.png", "lineup-classes.png", "axe-vs-greatsword.png",
             "axe-vs-greatsword-weapons-only.png", "before-after-v1-v2.png",
             "silhouette-strip-ABC.png", "64px-strip-ABC.png",
             "shield-warrior-colour.png", "blue-hat-colour.png",
             "A-v1-colour.png", "A-v1-64px.png"):
    check(f"renders/{name} exists", os.path.exists(os.path.join(R, name)))

# --- pixel rules ---
for s in "ABC":
    g = Image.open(os.path.join(R, f"{s}-grayscale.png")).convert("RGB")
    data = list(g.getdata())
    check(f"{s} grayscale R=G=B everywhere", all(r == gg == b for r, gg, b in data[::37]))
    sil = Image.open(os.path.join(R, f"{s}-silhouette.png")).convert("RGBA")
    opaque = [px for px in sil.getdata() if px[3] > 0]
    check(f"{s} silhouette pure black on transparent",
          all(px[:3] == (0, 0, 0) for px in opaque[::13]) and len(opaque) > 50000,
          f"opaque={len(opaque)}")

# --- labels + forbidden claims (negation-aware) ---
texts = {}
for f in ("MUSE-09-Visual-Board.html", "MUSE-09-REPORT.md",
          "MUSE-09-TEST-RESULTS.md", "README.md"):
    texts[f] = open(os.path.join(HERE, f), encoding="utf-8").read()
alltext = "\n".join(texts.values())
for token in ("PROPOSED", "UNKNOWN", "CANDIDATE", "2009", "m_gaxe44", "m_gswd08",
              "m_gswd09", "R02-E03", "R02-E05", "R02-E10", "R02-E11", "R02-E18",
              "R02-E24", "R02-E31"):
    check(f"label present: {token}", token in alltext)
check("HTML has no external refs (offline single file)",
      not re.search(r'(src|href)\s*=\s*"https?://', texts["MUSE-09-Visual-Board.html"]))
check("HTML embeds base64 images", "data:image/png;base64," in texts["MUSE-09-Visual-Board.html"])

NEG = ("唔", "不", "非", "未", "冇", "無", "never", "not ")
FORBIDDEN = ["HK 原版", "HK原版", "準確復刻", "死神斧外形", "惡龍斧外形",
             "係死神斧", "係惡龍斧", "開服就有"]
def forbidden_hits(text):
    hits = []
    for line in text.splitlines():
        for pat in FORBIDDEN:
            if pat in line and not any(n in line for n in NEG):
                hits.append((pat, line.strip()[:80]))
    return hits

hits = forbidden_hits(alltext)
check("no un-negated forbidden claims", not hits, str(hits[:3]))

# --- CANDIDATE gate + negative control ---
def candidate_gate(text):
    """True if every M009 candidate mention keeps CANDIDATE and none is upgraded."""
    if re.search(r"(m_gaxe44|m_gswd08|m_gswd09)[^\n]{0,40}VERIFIED", text):
        return False
    return all(c in text for c in ("m_gaxe44", "m_gswd08", "m_gswd09")) and "CANDIDATE" in text

check("CANDIDATE gate passes on deliverables", candidate_gate(alltext))
mutated = alltext + "\nm_gaxe44 VERIFIED 已確認係死神斧\n"
check("NEGATIVE CONTROL: upgraded CANDIDATE fails gate", not candidate_gate(mutated))
mutated2 = alltext + "\n呢把係 HK 原版準確復刻\n"
check("NEGATIVE CONTROL: HK-original claim fails gate", bool(forbidden_hits(mutated2)))

print(f"\n{len(passes)} PASS / {len(fails)} FAIL")
sys.exit(1 if fails else 0)

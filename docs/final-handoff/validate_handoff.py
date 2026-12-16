#!/usr/bin/env python3
"""Validate MUSE-09 Final Handoff package. Includes negative-control self-test."""
import os, re, sys, tempfile, shutil, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ["WARRIOR-A-MODELING-BRIEF.md","WARRIOR-A-TECHNICAL-SPEC.md","WARRIOR-A-RIG-REQUIREMENTS.md",
"WARRIOR-A-ANIMATION-REQUIREMENTS.md","WARRIOR-A-VFX-ANCHORS.md","WARRIOR-A-ACCEPTANCE-CHECKLIST.md",
"ASSET-PROVENANCE.md","README.md"]
REFS = ["A-colour.png","A-64px.png","A-grayscale.png","A-silhouette.png",
"axe-dimensions.png","front-side-back-schematic.png","lineup-classes.png"]
EVENTS = ["skill_start","attack_active","hit_confirmed","skill_recovery","skill_finished"]
results = []
def check(name, ok):
    results.append((name, bool(ok))); return ok

def png_height(path):
    with open(path,"rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n": return None
    return int.from_bytes(head[20:24],"big")

def scan_forbidden(text):
    """Negation-aware: flag claim phrases not preceded by negation in same clause."""
    bad = []
    for pat in [r"HK 原版(?!.*UNKNOWN)", r"準確復刻", r"已與主遊戲整合", r"已完成.*3D 模型"]:
        for m in re.finditer(pat, text):
            ctx = text[max(0,m.start()-30):m.start()]
            if not re.search(r"(唔|不|非|無|未|禁止|不得|唔可以|唔好)", ctx):
                bad.append((pat, text[m.start():m.start()+20]))
    # CANDIDATE upgraded
    if re.search(r"(m_gaxe44|m_gswd08|m_gswd09)[^\n]{0,20}VERIFIED", text):
        bad.append(("CANDIDATE->VERIFIED",""))
    return bad

def validate(root, zip_path=None):
    local = []
    def c(name, ok): local.append((name, bool(ok)))
    for d in DOCS: c(f"doc {d}", os.path.isfile(os.path.join(root,d)))
    for r in REFS: c(f"ref {r}", os.path.isfile(os.path.join(root,"reference",r)))
    p64 = os.path.join(root,"reference","A-64px.png")
    c("A-64px height==64", os.path.isfile(p64) and png_height(p64)==64)
    alltext = ""
    for d in DOCS:
        p = os.path.join(root,d)
        if os.path.isfile(p): alltext += open(p,encoding="utf-8").read()+"\n"
    for token in ["1.00","0.190","50°","138","0.54","0.83","1.80",
                  "PROPOSED","UNKNOWN","CANDIDATE","m_gaxe44","m_gswd08","m_gswd09",
                  "R02-E03","R02-E05","R02-E10","R02-E18","R02-E24","R02-E31",
                  "socket_weapon","grip_primary","grip_secondary",
                  "idle","walk","attack","hop","display_pose","rest"] + EVENTS:
        c(f"token {token}", token in alltext)
    c("no forbidden claims", not scan_forbidden(alltext))
    if zip_path and os.path.isfile(zip_path):
        names = zipfile.ZipFile(zip_path).namelist()
        for d in DOCS: c(f"zip has {d}", any(n.endswith("/"+d) or n==d for n in names))
        c("zip has reference/A-64px.png", any(n.endswith("reference/A-64px.png") for n in names))
    return local

if __name__ == "__main__":
    zip_path = os.path.expanduser("~/workspace/your_files/MUSE-09-Final-Handoff.zip")
    res = validate(HERE, zip_path if os.path.isfile(zip_path) else None)
    # negative control: mutated copy must FAIL
    with tempfile.TemporaryDirectory() as td:
        mut = os.path.join(td,"mut"); shutil.copytree(HERE, mut)
        with open(os.path.join(mut,"ASSET-PROVENANCE.md"),"a",encoding="utf-8") as f:
            f.write("\nm_gaxe44 已確認 VERIFIED，呢個係 HK 原版準確復刻。\n")
        mut_res = validate(mut)
        mut_failed = [n for n,ok in mut_res if not ok]
        res.append((f"negative control mutated copy fails ({len(mut_failed)} checks)", len(mut_failed)>0))
    passed = sum(1 for _,ok in res if ok)
    for n,ok in res: print(("PASS " if ok else "FAIL ")+n)
    print(f"\n{passed}/{len(res)} PASS")
    sys.exit(0 if passed==len(res) else 1)

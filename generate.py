#!/usr/bin/env python3
"""
MUSE-09 — Warrior Visual Identity Lab generator.
Procedural stylised illustration (PIL polygons), NOT a 3D model, NOT historical replica.
Same body/pose/camera/light for A/B/C; only armour layer + weapon differ.
All proportions/colours/pose = PROPOSED. HK appearance = UNKNOWN (RESEARCH-02B pending).
m_gaxe44 / m_gswd08 / m_gswd09 remain CANDIDATE; nothing here claims their identity.

HOW TO MODIFY (see README.md):
  Edit PARAMETERS below (weapon length ratio, axe head width, pose points, colours),
  then re-run:  python3 generate.py
"""
import json, math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RENDERS = os.path.join(HERE, "renders")
os.makedirs(RENDERS, exist_ok=True)

# ============================ PARAMETERS (PROPOSED) ============================
CANVAS_W, CANVAS_H = 864, 1280          # final px; figure = 75% of frame height
SS = 2                                    # supersample factor
BODY_H = 0.75 * CANVAS_H                  # 960 px body height
ORIGIN_X, FEET_Y = 0.345 * CANVAS_W, 0.88 * CANVAS_H

WEAPON_ANGLE_DEG = 50.0                   # diagonal over shoulder, from horizontal
V2 = dict(weapon_ratio=1.00, axe_bulge=0.190, sword_width=0.068)   # final: 0.9-1.1x
V1 = dict(weapon_ratio=0.70, axe_bulge=0.105, sword_width=0.045)   # first pass (iteration)
HAND_T = (0.30, 0.46)                     # grip points along weapon, fraction of body height
# NOTE: hand points are in body-height units along the shaft, identical for A/B/C and v1/v2
# (same pose). In v1 the shorter weapon means the front hand sits near the axe head.

# Pose points, body-height units, x right, y up from feet. 3/4 side, feet front/back.
POSE = dict(
    head_c=(0.020, 0.925), head_r=0.058,
    shoulder_l=(-0.105, 0.845), shoulder_r=(0.105, 0.835),
    elbow_l=(-0.148, 0.612), elbow_r=(0.215, 0.715),
    hip_l=(-0.050, 0.540), hip_r=(0.050, 0.540),
    knee_l=(-0.100, 0.290), knee_r=(0.110, 0.300),
    ankle_l=(-0.140, 0.050), ankle_r=(0.130, 0.050),
    pommel=(-0.160, 0.340),
)
# Colours (all PROPOSED; historical colour = UNKNOWN)
COL = dict(
    bg_top=(23, 26, 33), bg_bot=(38, 42, 52), pool=(86, 92, 104),
    skin=(232, 180, 143), skin_sh=(198, 145, 108), hair=(58, 44, 34),
    chain=(125, 133, 144), chain_dk=(86, 94, 104), chain_lt=(167, 176, 186),
    cloth=(74, 66, 56), leather=(110, 74, 47), leather_dk=(79, 52, 33),
    plate=(98, 108, 122), plate_dk=(70, 79, 92), plate_lt=(152, 162, 176),
    trim=(201, 164, 78), steel=(216, 224, 234), steel_dk=(143, 160, 179),
    edge=(242, 247, 252), wood=(90, 64, 48), wood_dk=(64, 44, 32),
    outline=(24, 22, 20), robe=(91, 83, 72), robe_dk=(66, 60, 51),
    hat_blue=(46, 95, 163), hat_blue_dk=(33, 70, 122),
)
FONT_CJK = "/usr/share/opentype/noto/NotoSerifCJK-Bold.ttc"
# ===============================================================================

U = (math.cos(math.radians(WEAPON_ANGLE_DEG)), math.sin(math.radians(WEAPON_ANGLE_DEG)))
V = (U[1], -U[0])  # perpendicular, screen right-down side (blade side)


def T(p):
    """body units -> supersampled canvas px"""
    return (ORIGIN_X * SS + p[0] * BODY_H * SS, FEET_Y * SS - p[1] * BODY_H * SS)


def shaft(t, off=0.0):
    """point t body-units along weapon from pommel, offset perpendicular (blade side +)"""
    px, py = POSE["pommel"]
    return (px + U[0] * t + V[0] * off, py + U[1] * t + V[1] * off)


HANDS = [shaft(HAND_T[0]), shaft(HAND_T[1])]

# ---- drawing context with category routing (colour / mask / masked modes) ----
class Ctx:
    def __init__(self, mode):
        self.mode = mode  # colour | masked_armour | masked_weapon | mask:<cats>
        self.img = Image.new("RGBA", (CANVAS_W * SS, CANVAS_H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def _visible(self, cat):
        m = self.mode
        if m == "colour":
            return True
        if m == "masked_weapon":
            return cat != "weapon"
        if m == "masked_armour":
            return cat in ("weapon", "hands")
        if m.startswith("mask:"):
            return cat in m[5:].split(",")
        return True

    def _fill(self, fill, cat):
        if self.mode.startswith("mask:"):
            return (255, 255, 255, 255)
        return fill + (255,) if len(fill) == 3 else fill

    def poly(self, pts, fill, cat, outline=True, width=3):
        if not self._visible(cat):
            return
        px = [T(p) for p in pts]
        ol = None
        if outline and not self.mode.startswith("mask:"):
            ol = COL["outline"] + (255,)
        self.d.polygon(px, fill=self._fill(fill, cat), outline=ol,
                       width=int(width * SS) if ol else 1)

    def ellipse(self, c, rx, ry, fill, cat, outline=True):
        if not self._visible(cat):
            return
        cx, cy = T(c)
        box = [cx - rx * BODY_H * SS, cy - ry * BODY_H * SS,
               cx + rx * BODY_H * SS, cy + ry * BODY_H * SS]
        ol = COL["outline"] + (255,) if outline and not self.mode.startswith("mask:") else None
        self.d.ellipse(box, fill=self._fill(fill, cat), outline=ol, width=int(3 * SS))

    def line(self, pts, width_units, fill, cat):
        if not self._visible(cat):
            return
        px = [T(p) for p in pts]
        self.d.line(px, fill=self._fill(fill, cat), width=max(1, int(width_units * BODY_H * SS)),
                    joint="curve")
        for p in px:  # round caps
            r = width_units * BODY_H * SS / 2
            self.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=self._fill(fill, cat))

    def limb(self, a, b, w0, w1, fill, cat):
        """tapered limb segment a->b"""
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        pts = [(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2), (b[0] + nx * w1 / 2, b[1] + ny * w1 / 2),
               (b[0] - nx * w1 / 2, b[1] - ny * w1 / 2), (a[0] - nx * w0 / 2, a[1] - ny * w0 / 2)]
        self.poly(pts, fill, cat)
        self.ellipse(a, w0 / 2, w0 / 2, fill, cat, outline=False)
        self.ellipse(b, w1 / 2, w1 / 2, fill, cat, outline=False)


def background(img):
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(CANVAS_H * SS):
        f = y / (CANVAS_H * SS)
        c = tuple(int(COL["bg_top"][i] + (COL["bg_bot"][i] - COL["bg_top"][i]) * f) for i in range(3))
        d.line([(0, y), (CANVAS_W * SS, y)], fill=c + (255,))
    # ground light pool + shadow (same light for all schemes: upper left)
    cx, cy = T((0.02, 0.0))
    for i, (rx, ry, a) in enumerate([(0.34, 0.045, 40), (0.27, 0.035, 46), (0.20, 0.026, 52)]):
        d.ellipse([cx - rx * BODY_H * SS, cy - ry * BODY_H * SS,
                   cx + rx * BODY_H * SS, cy + ry * BODY_H * SS],
                  fill=COL["pool"] + (a,))
    d.ellipse([cx - 0.30 * BODY_H * SS, cy - 0.020 * BODY_H * SS,
               cx + 0.30 * BODY_H * SS, cy + 0.020 * BODY_H * SS], fill=(0, 0, 0, 110))


def chainmail_pattern(ctx, polys):
    """small ring dots clipped to armour polys (colour modes only)"""
    if ctx.mode not in ("colour", "masked_weapon"):
        return
    mask = Image.new("L", ctx.img.size, 0)
    md = ImageDraw.Draw(mask)
    for pts in polys:
        md.polygon([T(p) for p in pts], fill=255)
    pat = Image.new("RGBA", ctx.img.size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(pat)
    step = int(0.016 * BODY_H * SS)
    r = step * 0.30
    row = 0
    for y in range(0, ctx.img.size[1], step):
        off = step // 2 if row % 2 else 0
        for x in range(off, ctx.img.size[0], step):
            pd.ellipse([x - r, y - r, x + r, y + r], outline=COL["chain_dk"] + (170,), width=max(1, SS))
            pd.ellipse([x - r * 0.45, y - r * 0.7, x + r * 0.1, y - r * 0.15],
                       fill=COL["chain_lt"] + (120,))
        row += 1
    ctx.img.paste(Image.composite(pat, Image.new("RGBA", ctx.img.size, (0, 0, 0, 0)), mask),
                  (0, 0), Image.composite(pat, Image.new("RGBA", ctx.img.size, (0, 0, 0, 0)), mask))
    ctx.d = ImageDraw.Draw(ctx.img, "RGBA")


# ============================ CHARACTER (shared body) ============================
TORSO = [(-0.115, 0.855), (0.115, 0.845), (0.098, 0.700), (0.085, 0.605),
         (0.095, 0.545), (-0.095, 0.545), (-0.085, 0.605), (-0.098, 0.700)]
SKIRT = [(-0.098, 0.560), (0.098, 0.560), (0.118, 0.455), (0.060, 0.435),
         (0.000, 0.455), (-0.060, 0.435), (-0.118, 0.455)]


def draw_legs(ctx, scheme):
    p = POSE
    greave = COL["plate"] if scheme == "B" else COL["chain_dk"]
    for side in ("l", "r"):  # back leg first
        hip, knee, ank = p[f"hip_{side}"], p[f"knee_{side}"], p[f"ankle_{side}"]
        ctx.limb(hip, knee, 0.085, 0.062, COL["cloth"], "body")
        ctx.limb(knee, ank, 0.060, 0.045, greave, "armour")
        if scheme == "B":
            ctx.line([knee, ank], 0.012, COL["plate_lt"], "armour")
        # boot
        toe = (ank[0] + 0.075, 0.012)
        ctx.poly([(ank[0] - 0.032, 0.075), (ank[0] + 0.030, 0.075), (toe[0], 0.030),
                   (toe[0] + 0.012, 0.004), (ank[0] - 0.038, 0.004)],
                 COL["leather_dk"], "body")
        ctx.line([(ank[0] - 0.032, 0.075), (ank[0] + 0.030, 0.075)], 0.014,
                  COL["leather"], "body")


def draw_torso(ctx, scheme):
    if scheme in ("A", "C"):  # plain chainmail, low ornament
        ctx.poly(TORSO, COL["chain"], "armour")
        ctx.poly(SKIRT, COL["chain"], "armour")
        chainmail_pattern(ctx, [TORSO, SKIRT])
        # shaded right side (light upper-left), collar, belt, strap
        ctx.poly([(0.045, 0.850), (0.115, 0.845), (0.098, 0.700), (0.085, 0.605),
                  (0.030, 0.605), (0.035, 0.720)], COL["chain_dk"], "armour", outline=False)
        ctx.poly([(-0.055, 0.862), (0.055, 0.858), (0.040, 0.828), (-0.040, 0.830)],
                 COL["leather_dk"], "armour")
        ctx.poly([(-0.090, 0.612), (0.090, 0.612), (0.092, 0.562), (-0.092, 0.562)],
                 COL["leather"], "armour")
        ctx.poly([(-0.020, 0.608), (0.020, 0.608), (0.020, 0.566), (-0.020, 0.566)],
                 COL["steel_dk"], "armour")
        ctx.line([(-0.085, 0.800), (0.070, 0.640)], 0.020, COL["leather_dk"], "armour")
    else:  # B ceiling plate (original PROPOSED appearance; JP layer ref R02-E05/E06 only)
        ctx.poly(TORSO, COL["plate"], "armour")
        ctx.poly([(0.000, 0.858), (0.115, 0.845), (0.098, 0.700), (0.085, 0.605),
                   (0.000, 0.605)], COL["plate_dk"], "armour", outline=False)
        ctx.poly([(-0.115, 0.855), (-0.020, 0.858), (-0.030, 0.700), (-0.060, 0.605),
                  (-0.085, 0.605), (-0.098, 0.700)], COL["plate_lt"], "armour", outline=False)
        ctx.line([(0.000, 0.855), (0.000, 0.612)], 0.010, COL["plate_dk"], "armour")
        ctx.line([(-0.105, 0.800), (0.105, 0.795)], 0.008, COL["trim"], "armour")
        ctx.line([(-0.098, 0.705), (0.098, 0.705)], 0.008, COL["trim"], "armour")
        ctx.poly([(-0.055, 0.866), (0.055, 0.862), (0.042, 0.830), (-0.042, 0.832)],
                 COL["trim"], "armour")
        for i, y in enumerate((0.560, 0.522, 0.484)):  # fauld bands
            w = 0.100 + i * 0.009
            ctx.poly([(-w, y + 0.038), (w, y + 0.038), (w + 0.006, y), (-w - 0.006, y)],
                     COL["plate"] if i % 2 == 0 else COL["plate_dk"], "armour")
            ctx.line([(-w, y + 0.004), (w, y + 0.004)], 0.006, COL["trim"], "armour")
        ctx.poly([(-0.090, 0.612), (0.090, 0.612), (0.092, 0.580), (-0.092, 0.580)],
                 COL["leather_dk"], "armour")


def draw_arms(ctx, scheme):
    p = POSE
    sleeve = COL["plate"] if scheme == "B" else COL["chain"]
    ctx.limb(p["shoulder_l"], p["elbow_l"], 0.072, 0.056, sleeve, "armour")
    ctx.limb(p["elbow_l"], HANDS[0], 0.046, 0.040,
             COL["plate_dk"] if scheme == "B" else COL["leather"], "armour")
    ctx.limb(p["shoulder_r"], p["elbow_r"], 0.072, 0.056, sleeve, "armour")
    ctx.limb(p["elbow_r"], HANDS[1], 0.046, 0.040,
             COL["plate_dk"] if scheme == "B" else COL["leather"], "armour")
    # pauldrons (B larger; silhouette must not rely on ornament)
    for sh, r in ((p["shoulder_l"], 0.054), (p["shoulder_r"], 0.054)):
        rr = r * 1.35 if scheme == "B" else r
        ctx.ellipse((sh[0], sh[1] + 0.018), rr, rr * 0.82,
                    COL["plate"] if scheme == "B" else COL["chain_dk"], "armour")
        ctx.ellipse((sh[0] - rr * 0.3, sh[1] + 0.045), rr * 0.45, rr * 0.30,
                    COL["plate_lt"] if scheme == "B" else COL["chain_lt"], "armour",
                    outline=False)


def draw_head(ctx, scheme):
    c, r = POSE["head_c"], POSE["head_r"]
    ctx.poly([(-0.020, 0.885), (0.045, 0.885), (0.045, 0.845), (-0.020, 0.845)],
             COL["skin_sh"], "head")  # neck
    ctx.ellipse(c, r * 0.88, r, COL["skin"], "head")
    ctx.poly([(c[0] + r * 0.82, c[1] - 0.004), (c[0] + r * 1.02, c[1] - 0.020),
              (c[0] + r * 0.80, c[1] - 0.028)], COL["skin_sh"], "head", outline=False)  # nose hint
    if scheme == "B":  # open helm (PROPOSED)
        ctx.poly([(c[0] - r * 0.95, c[1] + r * 0.25), (c[0] - r * 0.80, c[1] + r * 0.95),
                  (c[0] + r * 0.10, c[1] + r * 1.12), (c[0] + r * 0.88, c[1] + r * 0.80),
                  (c[0] + r * 0.92, c[1] + r * 0.28), (c[0] + r * 0.55, c[1] + r * 0.42),
                  (c[0] - r * 0.45, c[1] + r * 0.48)], COL["plate"], "armour")
        ctx.line([(c[0] - r * 0.92, c[1] + r * 0.30), (c[0] + r * 0.90, c[1] + r * 0.30)],
                 0.010, COL["trim"], "armour")
        ctx.poly([(c[0] - r * 0.95, c[1] + r * 0.25), (c[0] - r * 0.55, c[1] + r * 0.40),
                  (c[0] - r * 0.55, c[1] - r * 0.75), (c[0] - r * 0.92, c[1] - r * 0.55)],
                 COL["plate_dk"], "armour")  # cheek guard
    else:  # hair, same person
        ctx.poly([(c[0] - r * 0.92, c[1] + r * 0.10), (c[0] - r * 0.78, c[1] + r * 0.92),
                  (c[0] + r * 0.15, c[1] + r * 1.08), (c[0] + r * 0.90, c[1] + r * 0.72),
                  (c[0] + r * 0.86, c[1] + r * 0.30), (c[0] + r * 0.35, c[1] + r * 0.55),
                  (c[0] - r * 0.30, c[1] + r * 0.48), (c[0] - r * 0.70, c[1] + r * 0.30)],
                 COL["hair"], "head")
        ctx.poly([(c[0] - r * 0.92, c[1] + r * 0.10), (c[0] - r * 0.70, c[1] + r * 0.30),
                  (c[0] - r * 0.62, c[1] - r * 0.85), (c[0] - r * 0.95, c[1] - r * 0.70)],
                 COL["hair"], "head")  # back hair fall
    ctx.line([(c[0] + r * 0.28, c[1] + r * 0.08), (c[0] + r * 0.58, c[1] + r * 0.10)],
             0.007, COL["outline"], "head")  # eye
    ctx.line([(c[0] + r * 0.30, c[1] - r * 0.48), (c[0] + r * 0.55, c[1] - r * 0.46)],
             0.006, COL["skin_sh"], "head")  # mouth hint


def draw_hands(ctx, scheme):
    glove = COL["plate_dk"] if scheme == "B" else COL["leather"]
    for h in HANDS:
        ctx.ellipse(h, 0.030, 0.034, glove, "hands")
        ctx.line([(h[0] - 0.026, h[1] + 0.018), (h[0] + 0.026, h[1] - 0.014)],
                 0.007, COL["leather_dk"] if scheme != "B" else COL["trim"], "hands")


# ============================ WEAPONS ============================
def draw_axe(ctx, prm):
    L, bulge = prm["weapon_ratio"], prm["axe_bulge"]
    ctx.line([shaft(0.0), shaft(L * 0.985)], 0.024, COL["wood"], "weapon")
    ctx.line([shaft(0.0, -0.006), shaft(L * 0.985, -0.006)], 0.008, COL["wood_dk"], "weapon")
    for t in (0.24, 0.30, 0.36, 0.42, 0.48):  # grip wraps
        ctx.line([shaft(t, -0.015), shaft(t + 0.012, 0.015)], 0.009, COL["leather_dk"], "weapon")
    ctx.ellipse(shaft(0.0), 0.026, 0.026, COL["steel_dk"], "weapon")  # pommel cap
    # blade crescent on +V side, t from 0.76L..0.995L
    prof = [(0.995, 0.010), (0.970, 0.40), (0.925, 0.76), (0.865, 1.00),
            (0.800, 0.96), (0.755, 0.58), (0.740, 0.10)]
    blade = [shaft(t * L, b * bulge) for t, b in prof] + [shaft(0.740 * L, -0.012),
                                                          shaft(0.995 * L, -0.012)]
    ctx.poly(blade, COL["steel"], "weapon")
    inner = [shaft(t * L, b * bulge * 0.72) for t, b in prof[1:-1]] + \
            [shaft(0.790 * L, 0.0), shaft(0.955 * L, 0.0)]
    ctx.poly(inner, COL["steel_dk"], "weapon", outline=False)
    edge = [shaft(t * L, b * bulge) for t, b in prof] + \
           [shaft(t * L, b * bulge * 0.86) for t, b in reversed(prof)]
    ctx.poly(edge, COL["edge"], "weapon", outline=False)
    ctx.poly([shaft(0.855 * L, -0.024), shaft(0.915 * L, -0.024),
              shaft(0.915 * L, 0.024), shaft(0.855 * L, 0.024)],
             COL["steel_dk"], "weapon")  # socket
    ctx.poly([shaft(0.885 * L, -0.020), shaft(0.885 * L, -0.105), shaft(0.925 * L, -0.020)],
             COL["steel"], "weapon")  # back spike
    ctx.poly([shaft(0.970 * L, -0.014), shaft(1.0 * L, 0.0), shaft(0.970 * L, 0.014)],
             COL["steel"], "weapon")  # top spike


def draw_greatsword(ctx, prm):
    L, w = prm["weapon_ratio"], prm["sword_width"] / 2
    ctx.line([shaft(0.0), shaft(0.52)], 0.026, COL["wood_dk"], "weapon")  # long grip (same pose)
    for t in (0.24, 0.30, 0.36, 0.42, 0.48):
        ctx.line([shaft(t, -0.016), shaft(t + 0.012, 0.016)], 0.009, COL["leather"], "weapon")
    ctx.ellipse(shaft(0.0), 0.030, 0.030, COL["steel_dk"], "weapon")
    ctx.line([shaft(0.52, -0.095), shaft(0.52, 0.095)], 0.022, COL["steel_dk"], "weapon")
    ctx.ellipse(shaft(0.52, -0.098), 0.016, 0.016, COL["steel"], "weapon")
    ctx.ellipse(shaft(0.52, 0.098), 0.016, 0.016, COL["steel"], "weapon")
    blade = [shaft(0.535, -w), shaft(0.88 * L, -w * 0.92), shaft(L, 0.0),
             shaft(0.88 * L, w * 0.92), shaft(0.535, w)]
    ctx.poly(blade, COL["steel"], "weapon")
    ctx.poly([shaft(0.535, 0.0), shaft(0.88 * L, 0.0), shaft(L, 0.0),
              shaft(0.88 * L, w * 0.92), shaft(0.535, w)], COL["steel_dk"], "weapon",
             outline=False)
    ctx.line([shaft(0.55, 0.0), shaft(0.92 * L, 0.0)], 0.007, COL["edge"], "weapon")


def draw_warrior(scheme, prm, mode="colour"):
    ctx = Ctx(mode)
    if mode in ("colour", "masked_weapon", "masked_armour"):
        background(ctx.img)
        ctx.d = ImageDraw.Draw(ctx.img, "RGBA")
    if mode == "masked_armour":
        body = draw_warrior(scheme, prm, "mask:body,armour,head,hands")
        grey = Image.new("RGBA", ctx.img.size, (58, 63, 71, 255))
        ctx.img.paste(grey, (0, 0), body.split()[3])
        ctx.d = ImageDraw.Draw(ctx.img, "RGBA")
    draw_legs(ctx, scheme)
    draw_torso(ctx, scheme)
    if scheme == "C":
        draw_greatsword(ctx, prm)
    else:
        draw_axe(ctx, prm)
    draw_arms(ctx, scheme)
    draw_head(ctx, scheme)
    draw_hands(ctx, scheme)
    return ctx.img


# ============================ COMPARISON FIGURES (PROPOSED) ============================
def draw_shield_warrior(mode="colour"):
    """Tower shield + 1H sword, same body style/height. PROPOSED comparison figure."""
    ctx = Ctx(mode)
    if mode == "colour":
        background(ctx.img); ctx.d = ImageDraw.Draw(ctx.img, "RGBA")
    draw_legs(ctx, "A")
    draw_torso(ctx, "A")
    p = POSE
    ctx.limb(p["shoulder_l"], (-0.02, 0.66), 0.072, 0.052, COL["chain"], "armour")
    hand = (0.305, 0.545)
    ctx.limb(p["shoulder_r"], (0.205, 0.685), 0.072, 0.056, COL["chain"], "armour")
    ctx.limb((0.205, 0.685), hand, 0.046, 0.040, COL["leather"], "armour")
    # 1H sword pointing down-forward (weapon cat for metrics)
    tip = (0.445, 0.220)
    ctx.line([hand, tip], 0.030, COL["steel"], "weapon")
    ctx.line([(0.285, 0.575), (0.355, 0.500)], 0.018, COL["steel_dk"], "weapon")
    ctx.ellipse((0.295, 0.560), 0.020, 0.020, COL["steel_dk"], "weapon")
    # tower shield front
    shield = [(0.030, 0.815), (0.245, 0.795), (0.260, 0.300), (0.175, 0.115),
              (0.060, 0.135), (0.025, 0.320)]
    ctx.poly(shield, COL["steel_dk"], "armour")
    inner = [(0.055, 0.785), (0.222, 0.768), (0.235, 0.315), (0.170, 0.165),
             (0.082, 0.182), (0.050, 0.330)]
    ctx.poly(inner, COL["chain"], "armour")
    ctx.line([(0.145, 0.780), (0.155, 0.180)], 0.014, COL["steel"], "armour")
    ctx.ellipse((0.150, 0.520), 0.038, 0.045, COL["steel"], "armour")
    ctx.ellipse((p["shoulder_l"][0], p["shoulder_l"][1] + 0.018), 0.062, 0.051,
                COL["chain_dk"], "armour")
    ctx.ellipse((p["shoulder_r"][0], p["shoulder_r"][1] + 0.018), 0.062, 0.051,
                COL["chain_dk"], "armour")
    draw_head(ctx, "A")
    ctx.ellipse(hand, 0.034, 0.038, COL["leather"], "hands")
    return ctx.img


def draw_blue_hat(mode="colour"):
    """Robe + blue pointed hat + staff. Hat blue = nickname-layer evidence only;
    robe colour PROPOSED (not a whole-outfit blue claim)."""
    ctx = Ctx(mode)
    if mode == "colour":
        background(ctx.img); ctx.d = ImageDraw.Draw(ctx.img, "RGBA")
    robe = [(-0.105, 0.850), (0.105, 0.845), (0.135, 0.450), (0.165, 0.030),
            (0.060, 0.012), (-0.020, 0.030), (-0.105, 0.012), (-0.160, 0.035),
            (-0.130, 0.450)]
    ctx.poly(robe, COL["robe"], "armour")
    ctx.poly([(0.020, 0.848), (0.105, 0.845), (0.135, 0.450), (0.165, 0.030),
              (0.060, 0.012), (0.010, 0.450)], COL["robe_dk"], "armour", outline=False)
    ctx.poly([(-0.088, 0.615), (0.090, 0.612), (0.094, 0.565), (-0.092, 0.568)],
             COL["leather_dk"], "armour")
    ctx.limb((-0.095, 0.830), (-0.165, 0.640), 0.085, 0.070, COL["robe"], "armour")
    ctx.limb((-0.165, 0.640), (-0.120, 0.520), 0.068, 0.055, COL["robe_dk"], "armour")
    ctx.ellipse((-0.118, 0.505), 0.030, 0.034, COL["skin"], "hands")
    ctx.limb((0.095, 0.828), (0.175, 0.690), 0.085, 0.070, COL["robe"], "armour")
    ctx.limb((0.175, 0.690), (0.205, 0.590), 0.068, 0.055, COL["robe_dk"], "armour")
    # staff (weapon cat)
    ctx.line([(0.215, 0.020), (0.215, 1.000)], 0.020, COL["wood"], "weapon")
    ctx.ellipse((0.215, 1.035), 0.038, 0.038, COL["steel"], "weapon")
    ctx.ellipse((0.203, 1.048), 0.014, 0.014, COL["edge"], "weapon", outline=False)
    ctx.ellipse((0.207, 0.580), 0.032, 0.036, COL["skin"], "hands")
    c, r = POSE["head_c"], POSE["head_r"]
    ctx.ellipse(c, r * 0.88, r, COL["skin"], "head")
    ctx.poly([(c[0] - r * 0.55, c[1] - r * 0.35), (c[0] + r * 0.55, c[1] - r * 0.35),
              (c[0] + r * 0.30, c[1] - r * 1.55), (c[0] - r * 0.05, c[1] - r * 1.85),
              (c[0] - r * 0.35, c[1] - r * 1.20)], (216, 214, 208), "head")  # beard PROPOSED
    ctx.line([(c[0] + r * 0.28, c[1] + r * 0.08), (c[0] + r * 0.58, c[1] + r * 0.10)],
             0.007, COL["outline"], "head")
    # pointed blue hat, bent tip
    ctx.poly([(c[0] - r * 1.55, c[1] + r * 0.55), (c[0] + r * 1.55, c[1] + r * 0.55),
              (c[0] + r * 1.30, c[1] + r * 0.78), (c[0] - r * 1.30, c[1] + r * 0.78)],
             COL["hat_blue_dk"], "armour")
    ctx.poly([(c[0] - r * 1.05, c[1] + r * 0.72), (c[0] + r * 1.05, c[1] + r * 0.72),
              (c[0] + r * 0.55, c[1] + r * 2.55), (c[0] + r * 1.45, c[1] + r * 3.15),
              (c[0] + r * 0.10, c[1] + r * 2.95), (c[0] - r * 0.45, c[1] + r * 1.60)],
             COL["hat_blue"], "armour")
    return ctx.img


# ============================ OUTPUT + METRICS ============================
def final(img):
    return img.resize((CANVAS_W, CANVAS_H), Image.LANCZOS)


def save(img, name):
    path = os.path.join(RENDERS, name)
    img.save(path)
    print("wrote", name, img.size)
    return path


def mask_final(img):
    return final(img).split()[3].point(lambda a: 255 if a > 127 else 0)


def px(mask):
    return sum(1 for v in mask.getdata() if v)


def iou(a, b):
    A, B = list(a.getdata()), list(b.getdata())
    inter = sum(1 for x, y in zip(A, B) if x and y)
    union = sum(1 for x, y in zip(A, B) if x or y)
    return inter / union if union else 0.0


def bbox(mask):
    return mask.getbbox()


def font(size):
    return ImageFont.truetype(FONT_CJK, size)


def labelled(panels, labels, out, panel_w=560, label_h=64, bg=(23, 26, 33)):
    """panels: list of final-size images; labels: list of (line1, line2)"""
    ph = int(panel_w * CANVAS_H / CANVAS_W)
    sheet = Image.new("RGB", (panel_w * len(panels), ph + label_h), bg)
    d = ImageDraw.Draw(sheet)
    for i, (img, (l1, l2)) in enumerate(zip(panels, labels)):
        sheet.paste(img.convert("RGB").resize((panel_w, ph), Image.LANCZOS), (i * panel_w, 0))
        d.text((i * panel_w + panel_w // 2, ph + 6), l1, font=font(30),
               fill=(240, 238, 232), anchor="ma")
        d.text((i * panel_w + panel_w // 2, ph + 38), l2, font=font(21),
               fill=(170, 176, 188), anchor="ma")
    save(sheet, out)
    return sheet


def scheme_metrics(scheme, prm):
    colour = final(draw_warrior(scheme, prm))
    weapon_m = mask_final(draw_warrior(scheme, prm, "mask:weapon"))
    body_m = mask_final(draw_warrior(scheme, prm, "mask:body,armour,head,hands"))
    head_m = mask_final(draw_warrior(scheme, prm, "mask:head"))
    armour_m = mask_final(draw_warrior(scheme, prm, "mask:armour"))
    union = Image.new("L", weapon_m.size, 0)
    union.paste(255, (0, 0), weapon_m); union.paste(255, (0, 0), body_m)
    wb, ub = bbox(weapon_m), bbox(union)
    wdiag = math.hypot(wb[2] - wb[0], wb[3] - wb[1])
    # 64px test: downscale masks by area, count weapon-dominant pixels
    w64 = weapon_m.resize((round(CANVAS_W * 64 / CANVAS_H), 64), Image.BOX)
    u64 = union.resize(w64.size, Image.BOX)
    w64_px = sum(1 for v in w64.getdata() if v > 127)
    u64_px = sum(1 for v in u64.getdata() if v > 127)
    # grayscale contrast weapon vs armour (mean luminance on colour render)
    grey = colour.convert("L")
    def mean_lum(mask):
        vals = [g for g, m in zip(grey.getdata(), mask.getdata()) if m]
        return sum(vals) / len(vals) if vals else 0
    # grip check: both hand centres within dilated weapon mask
    dil = weapon_m.filter(ImageFilter.MaxFilter(25))
    grips = []
    for h in HANDS:
        hx, hy = ORIGIN_X + h[0] * BODY_H, FEET_Y - h[1] * BODY_H
        grips.append(bool(dil.getpixel((int(hx), int(hy)))))
    head_occ = sum(1 for a, b in zip(weapon_m.getdata(), head_m.getdata()) if a and b)
    return dict(
        weapon_ratio_param=prm["weapon_ratio"],
        weapon_bbox_diag_ratio=round(wdiag / BODY_H, 3),
        weapon_area_pct=round(100 * px(weapon_m) / px(union), 2),
        figure_height_pct=round(100 * (ub[3] - ub[1]) / CANVAS_H, 1),
        body_height_pct=round(100 * (bbox(body_m)[3] - bbox(body_m)[1]) / CANVAS_H, 1),
        silhouette_width_px=ub[2] - ub[0],
        px64_weapon=w64_px, px64_figure=u64_px,
        px64_weapon_pct=round(100 * w64_px / u64_px, 2) if u64_px else 0,
        grey_weapon_lum=round(mean_lum(weapon_m), 1),
        grey_armour_lum=round(mean_lum(armour_m), 1),
        grey_contrast=round(abs(mean_lum(weapon_m) - mean_lum(armour_m)), 1),
        grip_both_on_shaft=all(grips),
        hand_spacing_body=round(HAND_T[1] - HAND_T[0], 3),
        head_occlusion_px=head_occ,
        weapon_over_body_pct=round(100 * sum(
            1 for a, b in zip(weapon_m.getdata(), body_m.getdata()) if a and b) / px(body_m), 2),
    ), colour, weapon_m, body_m, union


def main():
    metrics = {}
    finals, unions, weapons = {}, {}, {}
    for scheme in "ABC":
        m, colour, wm, bm, union = scheme_metrics(scheme, V2)
        metrics[scheme] = m
        finals[scheme], unions[scheme], weapons[scheme] = colour, union, wm
        save(colour, f"{scheme}-colour.png")
        sil = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        sil.paste((0, 0, 0, 255), (0, 0), union)
        save(sil, f"{scheme}-silhouette.png")
        save(colour.convert("L").convert("RGB"), f"{scheme}-grayscale.png")
        save(colour.resize((round(CANVAS_W * 64 / CANVAS_H), 64), Image.LANCZOS),
             f"{scheme}-64px.png")
        save(final(draw_warrior(scheme, V2, "masked_armour")), f"{scheme}-masked-armour.png")
        save(final(draw_warrior(scheme, V2, "masked_weapon")), f"{scheme}-masked-weapon.png")
        # masked-weapon metrics (negative control)
        mw = mask_final(draw_warrior(scheme, V2, "mask:body,armour,head,hands"))
        mb = bbox(mw)
        metrics[scheme]["masked_weapon_sil_width_px"] = mb[2] - mb[0]
        metrics[scheme]["masked_weapon_width_reduction_pct"] = round(
            100 * (1 - (mb[2] - mb[0]) / m["silhouette_width_px"]), 1)
        metrics[scheme]["masked_weapon_weapon_px"] = 0

    # v1 iteration (scheme A proportions, first pass)
    m1, colour1, wm1, bm1, union1 = scheme_metrics("A", V1)
    metrics["A_v1"] = m1
    save(colour1, "A-v1-colour.png")
    sil1 = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    sil1.paste((0, 0, 0, 255), (0, 0), union1)
    save(sil1, "A-v1-silhouette.png")
    save(colour1.resize((round(CANVAS_W * 64 / CANVAS_H), 64), Image.LANCZOS), "A-v1-64px.png")

    # comparison figures
    shield_c, hat_c = final(draw_shield_warrior()), final(draw_blue_hat())
    save(shield_c, "shield-warrior-colour.png")
    save(hat_c, "blue-hat-colour.png")
    shield_u = mask_final(draw_shield_warrior("mask:body,armour,head,hands,weapon"))
    hat_u = mask_final(draw_blue_hat("mask:body,armour,head,hands,weapon"))
    shield_w = mask_final(draw_shield_warrior("mask:weapon"))
    hat_w = mask_final(draw_blue_hat("mask:weapon"))
    for name, u in (("shield-warrior", shield_u), ("blue-hat", hat_u)):
        sil = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
        sil.paste((0, 0, 0, 255), (0, 0), u)
        save(sil, f"{name}-silhouette.png")
    metrics["comparison"] = dict(
        iou_A_B=round(iou(unions["A"], unions["B"]), 3),
        iou_A_C=round(iou(unions["A"], unions["C"]), 3),
        iou_A_shield=round(iou(unions["A"], shield_u), 3),
        iou_C_shield=round(iou(unions["C"], shield_u), 3),
        iou_A_bluehat=round(iou(unions["A"], hat_u), 3),
        iou_C_bluehat=round(iou(unions["C"], hat_u), 3),
        iou_axe_vs_1hsword=round(iou(weapons["A"], shield_w), 3),
        iou_greatsword_vs_1hsword=round(iou(weapons["C"], shield_w), 3),
        iou_axe_vs_staff=round(iou(weapons["A"], hat_w), 3),
        iou_greatsword_vs_staff=round(iou(weapons["C"], hat_w), 3),
        shield_weapon_area_pct=round(100 * px(shield_w) / px(shield_u), 2),
        bluehat_weapon_area_pct=round(100 * px(hat_w) / px(hat_u), 2),
    )

    # composite sheets
    labelled([finals["A"], finals["B"], finals["C"]],
             [("A 素鏈甲＋特大斧", "PROPOSED 原創重構"), ("B 天花板裝備＋特大斧", "PROPOSED・非 HK 原版"),
              ("C 素鏈甲＋大劍", "大劍 2009 後歷史層")], "lineup-ABC.png")
    labelled([finals["A"], shield_c, hat_c],
             [("雙手戰 A", "PROPOSED"), ("盾戰（對照）", "PROPOSED 對照圖"),
              ("小藍帽（對照）", "PROPOSED 對照圖")], "lineup-classes.png")
    labelled([finals["A"], finals["C"]],
             [("特大斧（主展示建議）", f"武器/身高 {V2['weapon_ratio']:.2f}・PROPOSED"),
              ("特大劍（第二方向）", "2009 後歷史層・PROPOSED")],
             "axe-vs-greatsword.png", panel_w=640)
    # weapon-only independent comparison on plain ground
    wp = []
    for scheme in ("A", "C"):
        ctx = Ctx("colour"); background(ctx.img); ctx.d = ImageDraw.Draw(ctx.img, "RGBA")
        # ghost figure scale reference: body-height bar
        x0 = ORIGIN_X * SS - 0.24 * BODY_H * SS
        ctx.d.line([(x0, FEET_Y * SS), (x0, FEET_Y * SS - BODY_H * SS)],
                   fill=(200, 205, 215, 255), width=int(4 * SS))
        ctx.d.line([(x0 - 14 * SS, FEET_Y * SS), (x0 + 14 * SS, FEET_Y * SS)],
                   fill=(200, 205, 215, 255), width=int(4 * SS))
        ctx.d.line([(x0 - 14 * SS, FEET_Y * SS - BODY_H * SS),
                    (x0 + 14 * SS, FEET_Y * SS - BODY_H * SS)],
                   fill=(200, 205, 215, 255), width=int(4 * SS))
        (draw_axe if scheme == "A" else draw_greatsword)(ctx, V2)
        wp.append(final(ctx.img))
    labelled(wp, [("特大斧・獨立展示", "左棒＝身高 1.0・PROPOSED"),
                  ("特大劍・獨立展示", "左棒＝身高 1.0・PROPOSED")],
             "axe-vs-greatsword-weapons-only.png", panel_w=640)
    # before / after iteration
    labelled([colour1, finals["A"]],
             [("v1 第一版", f"武器 {V1['weapon_ratio']:.2f}×身高・斧面細"),
              ("v2 定版", f"武器 {V2['weapon_ratio']:.2f}×身高・斧面加大")],
             "before-after-v1-v2.png", panel_w=640)
    # silhouette + 64px strip (evidence)
    strip_panels, strip_labels = [], []
    for scheme in "ABC":
        sil = Image.new("RGB", (CANVAS_W, CANVAS_H), (238, 238, 240))
        sil.paste((0, 0, 0), (0, 0), unions[scheme])
        strip_panels.append(sil)
        strip_labels.append((f"{scheme} 純黑剪影", "武器比例＋雙手握姿"))
    labelled(strip_panels, strip_labels, "silhouette-strip-ABC.png")
    # 64px actual-size strip on light ground with magnified neighbour preview
    small = [finals[s].resize((round(CANVAS_W * 64 / CANVAS_H), 64), Image.LANCZOS)
             for s in "ABC"]
    sheet = Image.new("RGB", (900, 385), (238, 238, 240))
    d = ImageDraw.Draw(sheet)
    for i, (s, img) in enumerate(zip("ABC", small)):
        x = 60 + i * 290
        sheet.paste(img, (x, 40))
        d.text((x + img.width // 2, 112), f"{s} 64px 實尺寸", font=font(24),
               fill=(30, 30, 34), anchor="ma")
        big = img.resize((img.width * 3, 192), Image.NEAREST)
        sheet.paste(big, (x - 20, 150))
        d.text((x + img.width // 2, 352), "3× 放大預覽", font=font(20),
               fill=(90, 90, 96), anchor="ma")
    save(sheet, "64px-strip-ABC.png")

    with open(os.path.join(HERE, "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, ensure_ascii=False, indent=2)
    print(json.dumps(metrics, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

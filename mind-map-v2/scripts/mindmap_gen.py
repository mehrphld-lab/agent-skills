#!/usr/bin/env python3
"""
mind-map-v2 :: iMindMap 10 / Buzan-style renderer for Supermind book mindmaps.

Fidelity target: 0191 "Old Man and the Sea" mindmap (see references/standard.md).
Input: spec JSON -> PNG (+ optional PDF with exact point page size).
Deterministic: seed from meta.seed (default: hash of the spec).

Persian: shaping via arabic-reshaper + python-bidi; primary font Parastoo
(variable): label weight 700, leaf weight 400.

Usage:
    python mindmap_gen.py spec.json --out map.png [--scale 2.0] [--pdf map.pdf] [--preview p.jpg]
Needs: Pillow, arabic-reshaper, python-bidi.
"""

import argparse
import hashlib
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageOps

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    _RS = arabic_reshaper.ArabicReshaper({"delete_harakat": False, "support_zwj": True})

    def shape_text(t: str) -> str:
        return get_display(_RS.reshape(t)) if t else ""
except Exception:
    def shape_text(t: str) -> str:
        return t

# Pillow with libraqm shapes Arabic/Persian natively from raw Unicode.
# arabic-reshaper+bidi is only the fallback for raqm-less builds, and it
# requires a font that embeds Arabic Presentation Forms (FExx block).
from PIL import features as _features
HAS_RAQM = bool(_features.check("raqm"))


def disp_text(t: str) -> str:
    return shape_text(t) if not HAS_RAQM else t


def draw_text(d, xy, text, font, fill, anchor=None):
    if HAS_RAQM:
        return d.text(xy, text, font=font, fill=fill, anchor=anchor,
                      direction="rtl", language="fa")
    return d.text(xy, shape_text(text), font=font, fill=fill, anchor=anchor)


def text_length(d, text, font):
    if HAS_RAQM:
        return d.textlength(text, font=font, direction="rtl", language="fa")
    return d.textlength(shape_text(text), font=font)


# ----------------------------------------------------------------------
# Visual standard (sampled from the 0191 reference map)
# ----------------------------------------------------------------------
INK = (40, 43, 50)
INK_LEAF = (46, 49, 56)
BADGE_GREEN = (155, 196, 93)      # #9bc45d ring + digit
CLOUD_FILL = (216, 246, 229)
CLOUD_STROKE = (66, 204, 130)
SHADOW = (128, 128, 132)

DEFAULT_PALETTE = [
    "#a463f3",  # 1 purple
    "#384ce1",  # 2 royal blue
    "#03e6e6",  # 3 cyan
    "#04ea76",  # 4 spring green (thickest trunk)
    "#e9d603",  # 5 gold
    "#ff6d9a", "#ff8c42", "#8bc34a", "#26c6da", "#ffb300",
]

FONT_CANDIDATES = [
    "~/Library/Fonts/Vazirmatn-Regular.ttf",
    "~/Library/Fonts/Parastoo-VariableFont_wght.ttf",
    "/Library/Fonts/Parastoo-VariableFont_wght.ttf",
    "/System/Library/Fonts/GeezaPro.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
]


def hex2rgb(h, fallback=(0, 0, 0)):
    h = str(h).strip().lstrip("#")
    try:
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    except Exception:
        return fallback


def clamp(v, a, b):
    return max(a, min(b, v))


class Fonts:
    def __init__(self, meta):
        self.primary = meta.get("font_path")
        self.cache = {}

    def get(self, pt, weight=400, scale=2.0):
        px = max(10, int(round(pt * scale)))
        key = (px, weight)
        if key in self.cache:
            return self.cache[key]
        cands = ([Path(self.primary).expanduser()] if self.primary else []) + \
                [Path(p).expanduser() for p in FONT_CANDIDATES]
        for p in cands:
            if p.exists():
                try:
                    f = ImageFont.truetype(str(p), size=px)
                    try:
                        f.set_variation_by_axes([clamp(weight, 100, 900)])
                    except Exception:
                        pass
                    self.cache[key] = f
                    return f
                except Exception:
                    continue
        self.cache[key] = ImageFont.load_default()
        return self.cache[key]


# ----------------------------------------------------------------------
# Geometry
# ----------------------------------------------------------------------
def hermite(p0, m0, p1, m1, steps=96):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        h00 = 2 * t ** 3 - 3 * t ** 2 + 1
        h10 = t ** 3 - 2 * t ** 2 + t
        h01 = -2 * t ** 3 + 3 * t ** 2
        h11 = t ** 3 - t ** 2
        pts.append((h00 * p0[0] + h10 * m0[0] + h01 * p1[0] + h11 * m1[0],
                    h00 * p0[1] + h10 * m0[1] + h01 * p1[1] + h11 * m1[1]))
    return pts


def tangent_at(pts, i, span=3):
    a = pts[max(0, i - span)]
    b = pts[min(len(pts) - 1, i + span)]
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1.0
    return dx / L, dy / L


def strip_pts(pts, w0, w1, taper_pow=0.9):
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        tx, ty = tangent_at(pts, i)
        nx, ny = -ty, tx
        t = i / (n - 1)
        w = (w0 + (w1 - w0) * (t ** taper_pow)) / 2.0
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def draw_ribbon(draw, pts, w0, w1, color, cap=True):
    draw.polygon(strip_pts(pts, w0, w1), fill=color)
    if cap:
        for p, w in ((pts[0], w0), (pts[-1], w1)):
            r = w / 2.0
            draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=color)


def shift_pts(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


def arc_len(pts):
    total = 0.0
    for i in range(1, len(pts)):
        total += math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1])
    return total


def dist_map(pts):
    dm = [0.0]
    for i in range(1, len(pts)):
        dm.append(dm[-1] + math.hypot(pts[i][0] - pts[i - 1][0],
                                      pts[i][1] - pts[i - 1][1]))
    return dm


def point_at(pts, dm, s):
    if s <= 0:
        return pts[0]
    if s >= dm[-1]:
        return pts[-1]
    for i in range(1, len(pts)):
        if dm[i] >= s:
            t = (s - dm[i - 1]) / max(1e-6, dm[i] - dm[i - 1])
            return (pts[i - 1][0] + t * (pts[i][0] - pts[i - 1][0]),
                    pts[i - 1][1] + t * (pts[i][1] - pts[i - 1][1]))
    return pts[-1]


def tangent_at_s(pts, dm, s, span=40.0):
    a = point_at(pts, dm, max(0.0, s - span))
    b = point_at(pts, dm, min(dm[-1], s + span))
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1.0
    return dx / L, dy / L


def draw_dashed(pts, draw, color, width, dash=15.0, gap=9.0):
    dm = dist_map(pts)
    L = dm[-1]
    if L < 1:
        return
    s, on = 0.0, True
    while s < L:
        e = min(L, s + (dash if on else gap))
        if on:
            a, b = point_at(pts, dm, s), point_at(pts, dm, e)
            draw_ribbon(draw, [a, b], width, width, color, cap=True)
        s, on = e, not on


# ----------------------------------------------------------------------
# Renderer
# ----------------------------------------------------------------------
class Renderer:
    def __init__(self, spec, out_png, scale=None, out_pdf=None, out_preview=None):
        self.spec = spec
        self.meta = spec.get("meta", {})
        self.scale = float(scale or self.meta.get("scale", 2.0))
        self.fonts = Fonts(self.meta)
        self.out_png = out_png
        self.out_pdf = out_pdf
        self.out_preview = out_preview
        seed = self.meta.get("seed")
        if not seed:
            seed = int(hashlib.md5(json.dumps(spec, sort_keys=True, ensure_ascii=False)
                                   .encode()).hexdigest()[:8], 16)
        self.rng = random.Random(seed)

        cw, ch = self.meta.get("canvas", [3500, 1465])
        self.Wpt, self.Hpt = float(cw), float(ch)
        self.W, self.H = int(self.Wpt * self.scale), int(self.Hpt * self.scale)

        cc = spec.get("center", {}).get("at", [0.46, 0.51])
        self.center = (cc[0] * self.Wpt, cc[1] * self.Hpt)
        self.palette = [hex2rgb(x) for x in self.meta.get("palette", DEFAULT_PALETTE)]

        t = self.meta.get("type", {})
        self.pt_label = t.get("label", 40)
        self.pt_leaf = t.get("leaf", 21)
        self.pt_badge = t.get("badge_digit", 18)
        self.pt_cloud = t.get("cloud", 27)

    # ---------------- measurement helpers ----------------
    def measure_leaf(self, text):
        """Returns (w, h) in POINT units."""
        d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        f = self.fonts.get(self.pt_leaf, 400, self.S)
        w = text_length(d, text, f)
        asc, desc = f.getmetrics()
        return w / self.S, (asc + desc) / self.S

    S = property(lambda self: self.scale)

    def draw_leaf_text(self, layer, tip_px, dirx, text):
        """Horizontal keyword above its terminal underline.
        tip_px: child-curve end (px). RTL text's inner (attach) end sits 14pt
        from the tip; underline extends outward past the text."""
        d = ImageDraw.Draw(layer)
        f = self.fonts.get(self.pt_leaf, 400, self.S)
        x = tip_px[0] + dirx * self.px(14)
        anchor = "ls" if dirx > 0 else "rs"
        d.text((x, tip_px[1] - self.px(2.6)),
               text if HAS_RAQM else shape_text(text),
               font=f, fill=INK_LEAF, anchor=anchor,
               **({"direction": "rtl", "language": "fa"} if HAS_RAQM else {}))

    def px(self, v_pt):
        return v_pt * self.scale

    # ---------------- badge ----------------
    def draw_badge(self, layer, num, cx, cy, r=15.5):
        if not num:
            return
        d = ImageDraw.Draw(layer)
        rp = self.px(r)
        d.ellipse([cx - rp, cy - rp, cx + rp, cy + rp],
                  fill=(255, 255, 255, 255), outline=BADGE_GREEN + (255,),
                  width=max(2, int(self.px(2.6))))
        f = self.fonts.get(self.pt_badge, 700, self.scale)
        sh = str(num)
        w = d.textlength(sh, font=f)
        asc, desc = f.getmetrics()
        d.text((cx - w / 2, cy - (asc + desc) / 2), sh, font=f, fill=BADGE_GREEN)

    # ---------------- label (rotated) ----------------
    def draw_rot_label(self, layer, pos, text, ang_deg):
        f = self.fonts.get(self.pt_label, 700, self.scale)
        d = ImageDraw.Draw(layer)
        w = text_length(d, text, f)
        asc, desc = f.getmetrics()
        pad = int(self.px(10))
        tmp = Image.new("RGBA", (int(w) + 2 * pad, int(asc + desc) + 2 * pad), (0, 0, 0, 0))
        td = ImageDraw.Draw(tmp)
        draw_text(td, (pad, pad + int(self.px(2.0))), text, f, (0, 0, 0, 55))
        draw_text(td, (pad, pad), text, f, INK + (255,))
        rot = tmp.rotate(ang_deg, expand=True, resample=Image.BICUBIC)
        layer.alpha_composite(rot, (int(pos[0] - rot.width / 2), int(pos[1] - rot.height / 2)))

    # ---------------- branch curve ----------------
    def branch_path(self, root, tip, ang0_deg, dirx, curv):
        chord = math.hypot(tip[0] - root[0], tip[1] - root[1])
        if ang0_deg is None:
            ang0 = math.atan2(tip[1] - root[1], tip[0] - root[0])
        else:
            ang0 = math.radians(ang0_deg)
        c0 = curv * chord
        m0 = (math.cos(ang0) * c0, math.sin(ang0) * c0)
        m1 = (dirx * 0.30 * chord, 0.0)
        return hermite(root, m0, tip, m1)

    # ---------------- node ----------------
    def render_node(self, nd, layers, depth=0):
        """nd coords/root/tip/widths must already be in PIXEL units."""
        G = self.scale
        layer_sh, layer_br, layer_tx = layers
        root, tip, dirx = nd["root"], nd["tip"], nd["dirx"]
        color = nd["color"]
        w0 = nd.get("width_root", 26.0 * G if depth == 0 else 9.0 * G)
        w1 = nd.get("width_tip", 9.0 * G if depth == 0 else 3.2 * G)
        pts = self.branch_path(root, tip, nd.get("angle"), dirx, nd.get("curv", 0.55))
        dm = dist_map(pts)
        L = dm[-1]

        draw_ribbon(ImageDraw.Draw(layer_sh),
                    shift_pts(pts, self.px(3.5), self.px(6.5)), w0, w1, SHADOW + (150,))
        draw_ribbon(ImageDraw.Draw(layer_br), pts, w0, w1, color + (255,))

        # ---- own text + badge ----
        has_arms = depth == 0 and nd.get("arms")
        if depth == 0 and not has_arms and nd.get("label"):
            i = int(len(pts) * nd.get("label_at", 0.76))
            lp = pts[i]
            tx, ty = tangent_at(pts, i)
            angd = math.degrees(math.atan2(ty, tx))
            if tx < 0:
                angd -= 180.0
            angd = (angd + 180.0) % 360.0 - 180.0   # normalize to [-180, 180)
            angd = clamp(angd, -38.0, 38.0)
            nx, ny = -ty, tx
            if ny > 0:
                nx, ny = -nx, -ny
            off = self.px(36)
            self.draw_rot_label(layer_tx, (lp[0] + nx * off, lp[1] + ny * off), nd["label"], -angd)
        elif depth == 1 and nd.get("label"):
            self.draw_leaf_text(layer_tx, tip, dirx, nd["label"])
        if depth == 0:
            b = point_at(pts, dm, L * nd.get("badge_at", 0.94))
            self.draw_badge(layer_tx, nd.get("badge", 0), b[0], b[1] - self.px(0.8), 15.5)

        # ---- fork arms (main trunks only) ----
        if has_arms:
            fp = point_at(pts, dm, L * nd.get("fork", 0.48))
            for arm in nd["arms"]:
                aT = (arm["tip"][0] * self.Wpt * G, arm["tip"][1] * self.Hpt * G)
                self.render_node({
                    "label": arm.get("label", ""), "badge": nd.get("badge", 0),
                    "root": fp, "tip": aT, "dirx": -1 if aT[0] < fp[0] else 1,
                    "color": color, "width_root": arm.get("width_root", 17.0) * G,
                    "width_tip": arm.get("width_tip", 8.0) * G,
                    "angle": arm.get("angle"), "curv": arm.get("curv", 0.5),
                    "children": arm.get("children", []),
                    "attach": arm.get("attach", 0.985),
                }, layers, depth=0)

        # ---- children fans (absolute per-side vertical slots at trunk tip) ----
        G = self.scale
        kids = nd.get("children", []) or []
        gap = self.px(30) if depth == 0 else self.px(24)
        tipT = pts[-1]

        def side_of(j, ch):
            return ch.get("side") or ("up" if j % 2 == 0 else "down")

        # pre-measure and build per-side cumulative offsets (pt)
        meas = []
        cum = {"up": [0.0], "down": [0.0]}
        for j, ch in enumerate(kids):
            w_pt, h_pt = self.measure_leaf(ch["label"])
            side = side_of(j, ch)
            meas.append((ch, side, w_pt, h_pt))
            cum[side].append(cum[side][-1] + h_pt * 1.35 + 34)
        off0 = 44.0   # clearance above/below trunk tip (pt)

        for j, (ch, side, w_pt, h_pt) in enumerate(meas):
            i = j
            sgn = -1.0 if side == "up" else 1.0
            A = point_at(pts, dm, max(0.0, L - self.px(8) - i * gap))
            # slot index within side (count occurrences up to j)
            slot = sum(1 for (c2, s2, *_ ) in meas[:j + 1] if s2 == side) - 1
            Tc = (A[0] + dirx * G * (50 + 40 * slot + 0.55 * w_pt),
                  tipT[1] + sgn * G * (off0 + cum[side][slot] + h_pt * 0.55))
            dep = depth + 1
            chord = math.hypot(Tc[0] - A[0], Tc[1] - A[1])
            ang_a = math.atan2(sgn * 0.9, dirx * 0.45)
            m0 = (math.cos(ang_a) * 0.42 * chord, math.sin(ang_a) * 0.42 * chord)
            m1 = (dirx * 0.34 * chord, 0.0)
            cpts = hermite(A, m0, Tc, m1)
            draw_ribbon(ImageDraw.Draw(layer_sh),
                        shift_pts(cpts, self.px(3), self.px(5.5)),
                        7.0 * G if depth == 0 else 5.0 * G,
                        3.1 * G if depth == 0 else 2.3 * G, SHADOW + (140,))
            draw_ribbon(ImageDraw.Draw(layer_br), cpts,
                        8.4 * G if dep == 1 else 5.4 * G,
                        3.2 * G if dep == 1 else 2.3 * G, color + (255,))
            # explicit terminal underline: text always ends on a straight tail
            tail = [Tc, (Tc[0] + dirx * self.px(14 + w_pt + 24), Tc[1])]
            draw_ribbon(ImageDraw.Draw(layer_sh), shift_pts(tail, self.px(3), self.px(5.5)),
                        2.9 * G if dep == 1 else 2.2 * G,
                        2.7 * G if dep == 1 else 2.0 * G, SHADOW + (140,))
            draw_ribbon(ImageDraw.Draw(layer_br), tail,
                        3.2 * G if dep == 1 else 2.3 * G,
                        3.0 * G if dep == 1 else 2.1 * G, color + (255,))
            self.draw_leaf_text(layer_tx, Tc, dirx, ch["label"])
            if ch.get("children") and dep < 3:
                self.render_children(ch, Tc, dirx, color, layers, dep)

    def render_children(self, ch, tip_px, dirx, color, layers, depth):
        """Grand-children (L3+): alternate up/down around the leaf tip. tip_px in px."""
        G = self.scale
        layer_sh, layer_br, layer_tx = layers
        kids = ch.get("children", []) or []
        meas = []
        cum = {"up": [0.0], "down": [0.0]}
        for j, gch in enumerate(kids):
            w_pt, h_pt = self.measure_leaf(gch["label"])
            side = gch.get("side") or ("up" if j % 2 == 0 else "down")
            meas.append((gch, side, w_pt, h_pt))
            cum[side].append(cum[side][-1] + h_pt * 1.35 + 26)
        off0 = 30.0
        for j, (gch, side, w_pt, h_pt) in enumerate(meas):
            sgn = -1.0 if side == "up" else 1.0
            slot = sum(1 for (c2, s2, *_ ) in meas[:j + 1] if s2 == side) - 1
            A = (tip_px[0] + dirx * G * (14 + 12 * j), tip_px[1])
            Tc = (A[0] + dirx * G * (40 + 26 * slot + 0.55 * w_pt),
                  tip_px[1] + sgn * G * (off0 + cum[side][slot] + h_pt * 0.5))
            chord = math.hypot(Tc[0] - A[0], Tc[1] - A[1])
            ang_a = math.atan2(sgn * 1.0, dirx * 0.7)
            m0 = (math.cos(ang_a) * 0.36 * chord, math.sin(ang_a) * 0.36 * chord)
            m1 = (dirx * 0.30 * chord, 0.0)
            cpts = hermite(A, m0, Tc, m1)
            draw_ribbon(ImageDraw.Draw(layer_sh),
                        shift_pts(cpts, self.px(2.6), self.px(5)),
                        4.6 * G, 2.1 * G, SHADOW + (130,))
            draw_ribbon(ImageDraw.Draw(layer_br), cpts, 5.4 * G, 2.1 * G, color + (255,))
            tail = [Tc, (Tc[0] + dirx * self.px(10 + w_pt + 18), Tc[1])]
            draw_ribbon(ImageDraw.Draw(layer_sh),
                        shift_pts(tail, self.px(2.6), self.px(5)), 2.2 * G, 2.0 * G, SHADOW + (130,))
            draw_ribbon(ImageDraw.Draw(layer_br), tail, 2.3 * G, 2.0 * G, color + (255,))
            self.draw_leaf_text(layer_tx, Tc, dirx, gch["label"])
            if gch.get("children") and depth + 1 < 3:
                self.render_children(gch, Tc, dirx, color, layers, depth + 1)

    # ---------------- cloud callout ----------------
    def render_cloud(self, layer, cl):
        cx, cy = cl["at"][0] * self.Wpt, cl["at"][1] * self.Hpt
        d = ImageDraw.Draw(layer)
        f = self.fonts.get(self.pt_cloud, 700, self.scale)
        text = cl["text"]
        w = text_length(d, text, f)
        asc, desc = f.getmetrics()
        th = asc + desc
        wpt, hpt = w / self.scale + 54, th / self.scale + 30
        wpx, hpx = int(wpt * self.scale), int(hpt * self.scale)
        stroke_px = max(2, int(self.px(3.2)))
        pad = stroke_px + int(self.px(8))

        fill = Image.new("L", (wpx + 2 * pad, hpx + 2 * pad), 0)
        fs = ImageDraw.Draw(fill)
        bx0, by0 = pad, pad
        fs.rounded_rectangle([bx0, by0, bx0 + wpx, by0 + hpx], radius=hpx // 2, fill=255)
        rr = hpx // 2
        nb = max(3, wpx // max(1, int(self.px(34))))
        for i in range(1, nb):
            x = bx0 + i * wpx // nb
            fs.ellipse([x - rr, by0, x + rr, by0 + 2 * rr], fill=255)
            fs.ellipse([x - rr, by0 + hpx - 2 * rr, x + rr, by0 + hpx], fill=255)

        stroke = fill.filter(ImageFilter.MaxFilter(stroke_px * 2 + 1))

        def paste_mask(mask, pt_origin):
            m_full = Image.new("L", (self.W, self.H), 0)
            m_full.paste(mask, (int(pt_origin[0]), int(pt_origin[1])))
            return m_full

        ox = cx * self.scale - (pad + wpx / 2)
        oy = cy * self.scale - (pad + hpx / 2)

        # shadow
        m_sh = paste_mask(stroke, (ox + self.px(4), oy + self.px(7)))
        sh_layer = Image.new("RGBA", (self.W, self.H), SHADOW + (120,))
        sh_layer.putalpha(m_sh.filter(ImageFilter.GaussianBlur(self.px(2.6))))
        layer.alpha_composite(sh_layer)
        # stroke pass
        m_st = paste_mask(stroke, (ox, oy))
        st_layer = Image.new("RGBA", (self.W, self.H), CLOUD_STROKE + (255,))
        st_layer.putalpha(m_st)
        layer.alpha_composite(st_layer)
        # fill pass
        m_fl = paste_mask(fill, (ox, oy))
        fl_layer = Image.new("RGBA", (self.W, self.H), CLOUD_FILL + (255,))
        fl_layer.putalpha(m_fl)
        layer.alpha_composite(fl_layer)
        # text
        draw_text(d, (cx * self.scale, cy * self.scale - th / 2), text, f,
                  INK + (255,), anchor="ma")

    # ---------------- connector stub into a cloud ----------------
    def render_stub(self, stub, color, layers):
        layer_sh, layer_br, layer_tx = layers
        G = self.scale
        A = (stub[0] * self.Wpt * G, stub[1] * self.Hpt * G)
        B = (stub[2] * self.Wpt * G, stub[3] * self.Hpt * G)
        chord = math.hypot(B[0] - A[0], B[1] - A[1])
        ang = math.atan2(B[1] - A[1], B[0] - A[0])
        pts = hermite(A, (math.cos(ang) * 0.3 * chord, math.sin(ang) * 0.3 * chord),
                      B, (math.cos(ang) * 0.2 * chord, math.sin(ang) * 0.2 * chord))
        draw_ribbon(ImageDraw.Draw(layer_br), pts, 9.0 * G, 7.0 * G, color + (255,))

    # ---------------- watercolor blob ----------------
    def render_blob(self, dec):
        an = self.rng
        G = self.scale
        tmp = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        d = ImageDraw.Draw(tmp)
        cx, cy = dec["at"][0] * self.Wpt * G, dec["at"][1] * self.Hpt * G
        W, H = dec.get("w", 0.12) * self.Wpt * G, dec.get("h", 0.05) * self.Hpt * G
        col = hex2rgb(dec.get("color", "#7fb2df"))
        n = dec.get("splats", 30)
        seed_defined = self.meta.get("seed") is not None
        for i in range(n):
            fx = an.uniform(-0.5, 0.3) if dec.get("side") == "left" else an.uniform(-0.2, 0.5)
            fy = an.uniform(-0.5, 0.5)
            rw = an.uniform(0.14, 0.30)
            rh = rw * an.uniform(0.35, 0.75)
            ox, oy = cx + fx * W, cy + fy * H
            d.ellipse([ox - rw * W, oy - rh * H, ox + rw * W, oy + rh * H],
                      fill=col + (int(dec.get("alpha", 150)),))
        if dec.get("blur", True):
            tmp.putalpha(tmp.split()[3].filter(ImageFilter.GaussianBlur(self.px(1.6))))
        return tmp

    # ---------------- center image ----------------
    def load_center(self, path, width_frac):
        im = Image.open(path).convert("RGBA")
        target_w = max(2, int(self.W * width_frac))
        im = im.resize((target_w, int(im.height * target_w / im.width)), Image.LANCZOS)
        ext = im.getchannel("A").getextrema()
        if ext[0] == 255:   # fully opaque: knock out near-white background
            lum = im.convert("L")
            mask = lum.point(lambda p: clamp(int((242 - p) * 2.4), 0, 255))
            mask = mask.filter(ImageFilter.GaussianBlur(2))
            im.putalpha(mask)
        return im

    # ---------------- main run ----------------
    def run(self):
        img_bg = Image.new("RGBA", (self.W, self.H), (255, 255, 255, 255))
        img_links = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        img_sh = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        img_br = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        img_tx = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
        layers = (img_sh, img_br, img_tx)

        c = self.spec.get("center", {})
        # decorations are drawn AFTER branches in the reference (watercolor over trunk)

        G = self.scale
        c_px = (self.center[0] * G, self.center[1] * G)

        for idx, br in enumerate(self.spec.get("branches", [])):
            raw_col = br.get("color") or self.palette[idx % len(self.palette)]
            color = raw_col if isinstance(raw_col, (tuple, list)) else hex2rgb(raw_col)
            tf = br.get("tip", [0.2, 0.5])
            T = (tf[0] * self.Wpt * G, tf[1] * self.Hpt * G)
            dirx = -1 if T[0] < c_px[0] else 1
            r = br.get("root")
            if r:
                R = (r[0] * self.Wpt * G, r[1] * self.Hpt * G)
            else:
                ux, uy = T[0] - c_px[0], T[1] - c_px[1]
                L = math.hypot(ux, uy) or 1
                R = (c_px[0] + ux / L * 46 * G, c_px[1] + uy / L * 46 * G)
            node = {
                "label": br.get("label", ""), "badge": br.get("badge", idx + 1),
                "root": R, "tip": T, "dirx": dirx, "color": color,
                "width_root": br.get("width_root", 26.0) * G,
                "width_tip": br.get("width_tip", 9.0) * G,
                "angle": br.get("angle"), "curv": br.get("curv", 0.55),
                "arms": br.get("arms"), "fork": br.get("fork", 0.48),
                "children": br.get("children", []), "attach": br.get("attach", 0.985),
            }
            self.render_node(node, layers, depth=0)

        for dec in c.get("decorations", []):
            img_br.alpha_composite(self.render_blob(dec))

        for cl in self.spec.get("clouds", []):
            col = hex2rgb(cl.get("color", "#04ea76"))
            if cl.get("stub"):
                self.render_stub(cl["stub"], col, layers)
        for cl in self.spec.get("clouds", []):
            self.render_cloud(img_tx, cl)

        for lk in self.spec.get("links", []):
            G = self.scale
            A = (lk["from"][0] * self.Wpt * G, lk["from"][1] * self.Hpt * G)
            B = (lk["to"][0] * self.Wpt * G, lk["to"][1] * self.Hpt * G)
            mx, my = (A[0] + B[0]) / 2, min(A[1], B[1]) - 120 * G
            pts = hermite(A, (0.28 * (mx * 2 - A[0] - A[0]), 0.3 * (my - A[1])),
                          B, (0.28 * (2 * mx - B[0] - B[0]), 0.3 * (my - B[1])))
            col = hex2rgb(lk.get("color", "#a463f3"))
            draw_dashed(pts, ImageDraw.Draw(img_links), col + (255,),
                        self.px(lk.get("width", 3.4)),
                        dash=self.px(lk.get("dash", 15)), gap=self.px(lk.get("gap", 9)))

        img_sh = img_sh.filter(ImageFilter.GaussianBlur(self.px(2.4)))

        center_img = None
        if c.get("image"):
            center_img = self.load_center(Path(c["image"]).expanduser(),
                                          c.get("width", 0.34))

        out = Image.alpha_composite(img_bg, img_links)
        out = Image.alpha_composite(out, img_sh)
        out = Image.alpha_composite(out, img_br)
        out = Image.alpha_composite(out, img_tx)
        if center_img:
            out.alpha_composite(center_img,
                                (int(self.center[0] * self.scale - center_img.width // 2),
                                 int(self.center[1] * self.scale - center_img.height // 2)))

        final = out.convert("RGB")
        final.save(self.out_png)
        if self.out_pdf:
            final.save(self.out_pdf, "PDF", resolution=72.0 * self.scale)
        if self.out_preview:
            pw = min(1560, self.W)
            small = final.resize((pw, int(self.H * pw / self.W)), Image.LANCZOS)
            small.save(self.out_preview, quality=86)
        print(f"[mind-map-v2] {self.W}x{self.H}px -> {self.out_png}"
              + (f"  (+PDF {self.Wpt:.0f}x{self.Hpt:.0f}pt)" if self.out_pdf else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default=None)
    ap.add_argument("--pdf", default=None)
    ap.add_argument("--preview", default=None)
    ap.add_argument("--scale", type=float, default=None)
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    out = a.out or spec.get("meta", {}).get("out_png") or "mindmap.png"
    Renderer(spec, out, a.scale, a.pdf, a.preview).run()


if __name__ == "__main__":
    main()

from __future__ import annotations

import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "game" / "images"
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1600, 900
NAVY = "#101827"
NAVY_2 = "#182438"
INK = "#0a101b"
AMBER = "#e8bd82"
GOLD = "#f4d49b"
CYAN = "#7fc7d4"
ROSE = "#c98b9a"
CREAM = "#f4f0e8"


def rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def mix(a: str, b: str, t: float) -> tuple[int, int, int]:
    ca, cb = rgb(a), rgb(b)
    return tuple(round(ca[i] * (1 - t) + cb[i] * t) for i in range(3))


def gradient(top: str, bottom: str, width=W, height=H) -> Image.Image:
    t = np.linspace(0, 1, height, dtype=np.float32)[:, None, None]
    a = np.array(rgb(top), dtype=np.float32)[None, None, :]
    b = np.array(rgb(bottom), dtype=np.float32)[None, None, :]
    arr = np.repeat(a * (1 - t) + b * t, width, axis=1)
    return Image.fromarray(np.uint8(np.clip(arr, 0, 255)), "RGB")


def add_glow(im: Image.Image, box, color, radius=50, alpha=120):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=(*rgb(color), alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(radius))
    im.paste(layer, (0, 0), layer)


def finish(im: Image.Image, seed: int, vignette=0.28) -> Image.Image:
    rng = np.random.default_rng(seed)
    arr = np.asarray(im.convert("RGB"), dtype=np.float32)
    noise = rng.normal(0, 2.2, arr.shape[:2])[..., None]
    arr = np.clip(arr + noise, 0, 255)

    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W / 2) / (W / 2)
    ny = (yy - H / 2) / (H / 2)
    dist = np.clip((nx * nx + ny * ny) / 2, 0, 1)
    arr *= (1 - vignette * dist[..., None])
    return Image.fromarray(np.uint8(np.clip(arr, 0, 255)), "RGB")


def rain(d: ImageDraw.ImageDraw, count=160, seed=1, area=(0, 0, W, H), color=(150, 190, 215, 55)):
    rng = random.Random(seed)
    x0, y0, x1, y1 = area
    for _ in range(count):
        x = rng.randint(x0, x1)
        y = rng.randint(y0, y1)
        length = rng.randint(10, 32)
        d.line((x, y, x - 5, y + length), fill=color, width=1)


def city_lights(d: ImageDraw.ImageDraw, y_base, seed=1, density=70, scale=1.0):
    rng = random.Random(seed)
    for _ in range(density):
        x = rng.randint(0, W)
        y = rng.randint(int(y_base - 260 * scale), y_base)
        w = rng.randint(4, 14)
        h = rng.randint(5, 16)
        c = rng.choice([AMBER, CYAN, "#d7dee8", "#8290a8"])
        d.rectangle((x, y, x + w, y + h), fill=c)


def plant(d, x, y, s=1.0, pot="#9a6b55"):
    d.polygon([(x - 28 * s, y), (x + 28 * s, y), (x + 20 * s, y + 48 * s), (x - 20 * s, y + 48 * s)], fill=pot)
    for dx, dy, ang in [(-34, -54, -0.5), (30, -70, 0.45), (-8, -92, 0.0), (42, -38, 0.8), (-45, -25, -0.8)]:
        ex, ey = x + dx * s, y + dy * s
        d.line((x, y, ex, ey), fill="#416b5b", width=max(2, int(4 * s)))
        d.ellipse((ex - 15 * s, ey - 8 * s, ex + 15 * s, ey + 8 * s), fill="#4f806b")


def pendant(d, x, y, s=1.0):
    d.line((x, 0, x, y), fill="#2a3445", width=max(2, int(3 * s)))
    d.pieslice((x - 42 * s, y - 10 * s, x + 42 * s, y + 54 * s), 180, 360, fill="#263247", outline="#59657a", width=2)
    d.ellipse((x - 12 * s, y + 30 * s, x + 12 * s, y + 48 * s), fill=GOLD)


def draw_apartment():
    im = gradient("#172235", "#0b111c")
    add_glow(im, (1020, 80, 1520, 520), "#4d7592", 90, 90)
    add_glow(im, (130, 470, 520, 780), "#e8bd82", 80, 70)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 640, W, H), fill="#17151a")
    for x in range(-200, W + 300, 190):
        d.line((800, 470, x, H), fill="#24202a", width=2)

    d.rectangle((930, 70, 1510, 570), fill="#0d1725", outline="#3b4a61", width=14)
    d.rectangle((948, 88, 1492, 552), fill="#20344b")
    city_lights(d, 552, seed=11, density=95)
    rain(d, 210, seed=3, area=(948, 88, 1492, 552))
    d.line((1220, 88, 1220, 552), fill="#3b4a61", width=10)
    d.line((948, 315, 1492, 315), fill="#3b4a61", width=8)
    d.polygon([(930, 70), (1030, 70), (960, 570), (930, 570)], fill="#9db0c522")

    d.rectangle((80, 150, 610, 178), fill="#5b4337")
    d.rectangle((80, 315, 610, 343), fill="#5b4337")
    for x, c, hw in [(120, "#7f9aa5", 26), (165, "#b9876d", 22), (205, "#d6c39b", 30), (260, "#60766f", 24), (520, "#a86f74", 28)]:
        d.rectangle((x, 150 - hw * 2, x + 26, 150), fill=c)
    for x, c, hw in [(110, "#6d8392", 28), (155, "#c2a274", 24), (200, "#9a6d69", 30), (540, "#78947d", 26)]:
        d.rectangle((x, 315 - hw * 2, x + 28, 315), fill=c)

    d.rounded_rectangle((150, 560, 790, 650), radius=12, fill="#5a4033", outline="#8c654c", width=4)
    d.rectangle((190, 648, 225, 820), fill="#3f2c25")
    d.rectangle((710, 648, 745, 820), fill="#3f2c25")
    d.polygon([(390, 485), (610, 485), (650, 565), (350, 565)], fill="#273244", outline="#65748b")
    d.polygon([(410, 495), (590, 495), (620, 552), (380, 552)], fill="#182236")
    d.rectangle((475, 565, 515, 580), fill="#8c99ac")
    d.ellipse((292, 505, 350, 535), fill="#d8dee7")
    d.rounded_rectangle((298, 514, 344, 552), radius=8, fill="#d8dee7")
    d.arc((314, 514, 336, 538), 270, 90, fill="#7d8798", width=3)

    d.line((250, 565, 250, 410), fill="#a88b62", width=8)
    d.polygon([(190, 410), (310, 410), (285, 350), (215, 350)], fill="#d7ad70")
    add_glow(im, (160, 330, 350, 570), "#f4d49b", 45, 95)
    d = ImageDraw.Draw(im)
    plant(d, 835, 610, 1.25)
    d.rounded_rectangle((90, 700, 380, 790), radius=22, fill="#263247", outline="#4b5b72", width=4)
    d.rectangle((105, 715, 365, 775), fill="#31415a")
    return finish(im, 101)


def draw_cafe():
    im = gradient("#2b2228", "#121722")
    add_glow(im, (260, 80, 660, 430), "#e8bd82", 80, 85)
    add_glow(im, (1050, 80, 1460, 430), "#e8bd82", 80, 75)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 620, W, H), fill="#2a2023")
    for y in (650, 720, 810):
        d.line((0, y, W, y), fill="#403037", width=3)

    d.rectangle((90, 80, 1510, 560), fill="#111b29", outline="#5b4650", width=18)
    city_lights(d, 560, seed=21, density=85)
    rain(d, 240, seed=4, area=(110, 100, 1490, 550), color=(160, 200, 220, 65))
    for x in (420, 800, 1180):
        d.line((x, 90, x, 555), fill="#5b4650", width=10)

    pendant(d, 300, 135, 1.0)
    pendant(d, 800, 105, 0.85)
    pendant(d, 1300, 135, 1.0)

    d.rounded_rectangle((180, 480, 1420, 690), radius=18, fill="#6b4638", outline="#a97855", width=6)
    d.rectangle((180, 520, 1420, 690), fill="#4c332c")
    for x in range(240, 1400, 130):
        d.line((x, 525, x, 685), fill="#765043", width=4)
    d.rounded_rectangle((620, 430, 930, 535), radius=14, fill="#283342", outline="#8793a5", width=5)
    d.rectangle((650, 455, 900, 500), fill="#111927")
    d.ellipse((680, 462, 710, 492), fill="#c98b9a")
    d.ellipse((860, 462, 890, 492), fill="#7fc7d4")
    d.rectangle((730, 505, 820, 520), fill="#aab5c4")

    for x, y, s in [(120, 720, 1.0), (1270, 735, 1.15)]:
        d.ellipse((x - 100 * s, y - 35 * s, x + 100 * s, y + 35 * s), fill="#7a5647", outline="#b48768", width=5)
        d.rectangle((x - 12 * s, y + 20 * s, x + 12 * s, y + 150 * s), fill="#49332c")
        plant(d, x + 70 * s, y - 20 * s, 0.55 * s, "#8e5f52")

    d.rectangle((40, 180, 250, 600), fill="#3c2c2c", outline="#755347", width=5)
    for y in (260, 360, 460, 560):
        d.line((45, y, 245, y), fill="#755347", width=5)
        for x in (65, 120, 175):
            d.rounded_rectangle((x, y - 58, x + 35, y - 8), radius=5, fill=["#8fa6a2", "#c49b7a", "#9d7d86"][(x + y) % 3])
    return finish(im, 202)


def draw_street():
    im = gradient("#111a2b", "#0a101b")
    add_glow(im, (1160, 100, 1510, 500), "#3d7187", 100, 80)
    add_glow(im, (240, 260, 620, 650), "#e8bd82", 90, 65)
    d = ImageDraw.Draw(im)
    rng = random.Random(33)
    for i in range(11):
        x = i * 155 - 40
        bw = rng.randint(105, 145)
        bh = rng.randint(260, 520)
        d.rectangle((x, 610 - bh, x + bw, 610), fill=rng.choice(["#172235", "#1c293d", "#141d2e"]))
        for wy in range(620 - bh + 30, 590, 42):
            for wx in range(x + 18, x + bw - 12, 30):
                if rng.random() > 0.45:
                    d.rectangle((wx, wy, wx + 10, wy + 16), fill=rng.choice([AMBER, "#6f8fa3", "#c8d3df"]))

    d.polygon([(0, 610), (W, 610), (W, H), (0, H)], fill="#151d29")
    d.polygon([(650, 610), (950, 610), (1320, H), (280, H)], fill="#202b3a")
    for y in range(650, H, 70):
        d.line((0, y, W, y), fill="#273347", width=2)
    for i in range(7):
        x = 430 + i * 115
        d.polygon([(x, 760), (x + 70, 760), (x + 135, H), (x + 30, H)], fill="#8995a5")
    for x, y, c in [(120, 630, AMBER), (360, 640, CYAN), (1220, 630, ROSE), (1450, 650, AMBER)]:
        add_glow(im, (x - 90, y - 80, x + 90, y + 120), c, 35, 110)
    d = ImageDraw.Draw(im)
    rain(d, 340, seed=8, color=(160, 195, 220, 75))
    for i in range(45):
        y = rng.randint(650, H)
        x = rng.randint(0, W)
        d.line((x, y, x + rng.randint(15, 70), y), fill=rng.choice(["#3d536a", "#6b5b55", "#40566c"]), width=2)
    d.rectangle((70, 330, 330, 610), fill="#243247", outline="#506079", width=6)
    d.rectangle((95, 365, 305, 520), fill="#e8bd82")
    d.rectangle((115, 390, 285, 495), fill="#3b2d2b")
    plant(d, 1040, 610, 1.2)
    return finish(im, 303, 0.34)


def draw_office():
    im = gradient("#162235", "#0b111c")
    add_glow(im, (980, 60, 1540, 520), "#416b88", 90, 80)
    add_glow(im, (250, 360, 720, 720), "#e8bd82", 70, 55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 590, W, H), fill="#1a2230")
    for x in range(0, W + 200, 220):
        d.line((800, 480, x, H), fill="#263246", width=2)

    d.rectangle((880, 55, 1540, 520), fill="#0f1c2d", outline="#3d5069", width=12)
    city_lights(d, 520, seed=44, density=110)
    for x in (1080, 1280):
        d.line((x, 60, x, 515), fill="#3d5069", width=8)

    for row, y in enumerate((500, 690)):
        for col, x in enumerate((90, 470, 850, 1230)):
            d.polygon([(x, y), (x + 300, y), (x + 350, y + 100), (x - 40, y + 100)], fill="#3a4658", outline="#65748a")
            d.rectangle((x + 70, y - 130, x + 245, y - 5), fill="#101927", outline="#718096", width=5)
            c = ["#385a78", "#6b4d63", "#3f6b64", "#6b5b3f"][(row + col) % 4]
            d.rectangle((x + 82, y - 118, x + 233, y - 17), fill=c)
            for k in range(4):
                d.rectangle((x + 92, y - 105 + k * 20, x + 150 + (k % 2) * 55, y - 96 + k * 20), fill="#b7c7d8")
            d.rectangle((x + 135, y - 5, x + 180, y + 18), fill="#7f8da2")
            d.rounded_rectangle((x + 25, y + 35, x + 95, y + 75), radius=8, fill="#d8dee7")
            d.arc((x + 70, y + 38, x + 100, y + 68), 270, 90, fill="#7d8798", width=3)

    d.rounded_rectangle((1370, 560, 1515, 720), radius=12, fill="#2b3b4f", outline="#596b82", width=4)
    plant(d, 1515, 620, 0.9)
    return finish(im, 404)


def draw_bookstore():
    im = gradient("#2a2230", "#121722")
    add_glow(im, (300, 80, 760, 500), "#e8bd82", 90, 80)
    add_glow(im, (1080, 100, 1470, 480), "#7fc7d4", 80, 55)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 650, W, H), fill="#241d24")
    for x in range(0, W, 180):
        d.line((x, 650, x - 80, H), fill="#3a2e35", width=2)

    for x in (70, 610, 1150):
        d.rectangle((x, 80, x + 380, 620), fill="#3b2b2b", outline="#785444", width=8)
        for y in (190, 320, 450, 580):
            d.line((x + 8, y, x + 372, y), fill="#785444", width=7)
            bx = x + 25
            while bx < x + 340:
                bw = random.Random(bx * 7 + y).randint(18, 34)
                bh = random.Random(bx * 3 + y).randint(55, 95)
                c = random.Random(bx + y).choice(["#8da6a2", "#c49b7a", "#9d7d86", "#6f849b", "#c2b07a"])
                d.rectangle((bx, y - bh, bx + bw, y - 8), fill=c)
                bx += bw + 5

    d.line((80, 70, 1520, 70), fill="#4c3b42", width=4)
    for x in range(110, 1510, 95):
        d.ellipse((x, 82, x + 14, 96), fill=GOLD)
        add_glow(im, (x - 20, 65, x + 34, 125), AMBER, 14, 70)
    d = ImageDraw.Draw(im)
    d.line((520, 140, 430, 690), fill="#8c654c", width=12)
    d.line((580, 140, 670, 690), fill="#8c654c", width=12)
    for y in range(210, 660, 70):
        d.line((500 - (y - 210) * 0.15, y, 610 + (y - 210) * 0.15, y), fill="#a97855", width=8)

    d.ellipse((690, 650, 1040, 760), fill="#6b4638", outline="#a97855", width=6)
    d.rectangle((850, 730, 880, 860), fill="#49332c")
    d.rounded_rectangle((770, 620, 900, 680), radius=8, fill="#d8dee7")
    d.polygon([(900, 625), (950, 635), (905, 670)], fill="#d8dee7")
    plant(d, 1450, 690, 1.1)
    return finish(im, 505)


def draw_riverside():
    im = gradient("#1a2942", "#0c1421")
    add_glow(im, (1120, 90, 1480, 390), "#e8bd82", 110, 75)
    d = ImageDraw.Draw(im)
    d.ellipse((1190, 130, 1320, 260), fill="#f1d5a2")
    rng = random.Random(66)
    for i in range(18):
        x = i * 100 - 30
        bh = rng.randint(90, 260)
        d.rectangle((x, 520 - bh, x + rng.randint(65, 95), 520), fill=rng.choice(["#162235", "#1b2b40", "#122031"]))
        for yy in range(530 - bh, 510, 35):
            if rng.random() > 0.5:
                d.rectangle((x + 15, yy, x + 24, yy + 9), fill=AMBER)

    d.rectangle((0, 520, W, 650), fill="#17263a")
    for i in range(70):
        x = rng.randint(0, W)
        y = rng.randint(535, 645)
        d.line((x, y, x + rng.randint(10, 55), y), fill=rng.choice(["#36536b", "#6b5b55", "#3b596c"]), width=2)
    d.polygon([(0, 650), (W, 650), (W, H), (0, H)], fill="#111a28")
    d.line((0, 650, W, 650), fill="#65748b", width=10)
    for x in range(0, W + 1, 160):
        d.line((x, 650, x, 790), fill="#65748b", width=8)
    d.line((0, 710, W, 710), fill="#65748b", width=6)

    for x in (80, 1510):
        d.line((x, 650, x, 250), fill="#1b2432", width=18)
        d.line((x, 280, x - 130 if x < W / 2 else x + 130, 250), fill="#1b2432", width=12)
        add_glow(im, (x - 55, 245, x + 55, 355), AMBER, 30, 110)
        d = ImageDraw.Draw(im)
        d.ellipse((x - 22, 265, x + 22, 309), fill=GOLD)

    for i in range(16):
        x = rng.randint(-50, W)
        y = rng.randint(-30, 170)
        d.line((x, y, x + rng.randint(80, 180), y + rng.randint(80, 180)), fill="#233b3b", width=3)
        for k in range(4):
            ex = x + k * 28
            ey = y + k * 24
            d.ellipse((ex, ey, ex + 34, ey + 10), fill="#2f5148")
    return finish(im, 606, 0.32)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def character_base(hair_back, hair_front, skin, shirt, accent, style):
    S = 2
    im = Image.new("RGBA", (720 * S, 1040 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def b(box):
        return tuple(round(v * S) for v in box)

    def p(points):
        return [(round(x * S), round(y * S)) for x, y in points]

    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse(b((110, 920, 610, 1010)), fill=(0, 0, 0, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18 * S))
    im.alpha_composite(shadow)
    d = ImageDraw.Draw(im)

    if style == "long":
        d.rounded_rectangle(b((155, 170, 565, 780)), radius=150 * S, fill=hair_back)
    elif style == "bob":
        d.rounded_rectangle(b((165, 180, 555, 610)), radius=130 * S, fill=hair_back)
    elif style == "short":
        d.ellipse(b((170, 130, 555, 430)), fill=hair_back)
    elif style == "twin":
        d.ellipse(b((105, 170, 260, 360)), fill=hair_back)
        d.ellipse(b((460, 170, 615, 360)), fill=hair_back)
        d.rounded_rectangle(b((170, 150, 550, 650)), radius=130 * S, fill=hair_back)

    d.polygon(p([(175, 980), (210, 650), (275, 565), (445, 565), (510, 650), (545, 980)]), fill=shirt)
    d.polygon(p([(275, 565), (360, 640), (445, 565), (420, 545), (300, 545)]), fill=skin)
    d.rounded_rectangle(b((318, 475, 402, 585)), radius=28 * S, fill=skin)
    d.ellipse(b((210, 205, 510, 545)), fill=skin)
    d.ellipse(b((190, 360, 235, 430)), fill=skin)
    d.ellipse(b((485, 360, 530, 430)), fill=skin)

    if style == "long":
        d.pieslice(b((160, 120, 560, 430)), 180, 360, fill=hair_front)
        d.polygon(p([(175, 260), (205, 410), (250, 330), (235, 215)]), fill=hair_front)
        d.polygon(p([(545, 260), (515, 410), (470, 330), (485, 215)]), fill=hair_front)
    elif style == "bob":
        d.pieslice(b((165, 125, 555, 420)), 180, 360, fill=hair_front)
        d.polygon(p([(175, 265), (195, 430), (245, 340), (230, 205)]), fill=hair_front)
        d.polygon(p([(545, 265), (525, 430), (475, 340), (490, 205)]), fill=hair_front)
    elif style == "short":
        d.pieslice(b((165, 115, 555, 405)), 180, 360, fill=hair_front)
        d.polygon(p([(185, 235), (250, 165), (330, 145), (420, 165), (515, 230), (470, 260), (390, 210), (280, 225)]), fill=hair_front)
    else:
        d.pieslice(b((160, 115, 560, 420)), 180, 360, fill=hair_front)
        d.polygon(p([(175, 255), (230, 185), (300, 215), (245, 330)]), fill=hair_front)
        d.polygon(p([(545, 255), (490, 185), (420, 215), (475, 330)]), fill=hair_front)

    eye_y = 390
    for x in (285, 435):
        d.arc(b((x - 32, eye_y - 18, x + 32, eye_y + 22)), 195, 345, fill="#2a2430", width=5 * S)
        d.ellipse(b((x - 10, eye_y - 2, x + 10, eye_y + 18)), fill="#3b2d3a")
        d.ellipse(b((x - 5, eye_y, x + 1, eye_y + 6)), fill="#ffffff")
    d.line(p([(250, 345), (310, 338)]), fill=hair_back, width=5 * S)
    d.line(p([(410, 338), (470, 345)]), fill=hair_back, width=5 * S)
    d.line(p([(360, 405), (352, 445), (365, 450)]), fill="#b97f75", width=3 * S)
    d.arc(b((325, 445, 395, 495)), 15, 165, fill="#9c5f68", width=4 * S)
    d.ellipse(b((230, 430, 290, 455)), fill=(224, 143, 145, 55))
    d.ellipse(b((430, 430, 490, 455)), fill=(224, 143, 145, 55))

    if style == "long":
        d.line(p([(465, 280), (500, 320)]), fill=accent, width=8 * S)
        d.ellipse(b((492, 312, 512, 332)), fill=accent)
        d.line(p([(255, 620), (360, 690), (465, 620)]), fill=accent, width=6 * S)
    elif style == "bob":
        d.polygon(p([(235, 590), (360, 700), (485, 590), (455, 760), (265, 760)]), fill="#efe6d8")
        d.line(p([(235, 590), (360, 700), (485, 590)]), fill=accent, width=6 * S)
        d.ellipse(b((205, 405, 225, 425)), fill=accent)
        d.ellipse(b((495, 405, 515, 425)), fill=accent)
    elif style == "short":
        d.polygon(p([(220, 600), (360, 690), (500, 600), (470, 690), (360, 760), (250, 690)]), fill="#d8dee7")
        d.polygon(p([(250, 600), (360, 690), (300, 650)]), fill=accent)
        d.polygon(p([(470, 600), (360, 690), (420, 650)]), fill=accent)
        d.rounded_rectangle(b((270, 365, 330, 420)), radius=12 * S, outline="#39485e", width=4 * S)
        d.rounded_rectangle(b((390, 365, 450, 420)), radius=12 * S, outline="#39485e", width=4 * S)
        d.line(p([(330, 385), (390, 385)]), fill="#39485e", width=4 * S)
    else:
        d.polygon(p([(230, 590), (360, 700), (490, 590), (460, 760), (260, 760)]), fill="#f2d58c")
        d.line(p([(230, 590), (360, 700), (490, 590)]), fill=accent, width=6 * S)
        d.rounded_rectangle(b((430, 720, 585, 870)), radius=12 * S, fill="#f4f0e8", outline=accent, width=4 * S)
        d.line(p([(455, 760), (550, 825)]), fill="#9d7d86", width=4 * S)
        d.ellipse(b((105, 260, 135, 290)), fill=accent)
        d.ellipse(b((585, 260, 615, 290)), fill=accent)

    return im.resize((720, 1040), Image.Resampling.LANCZOS)


def draw_characters():
    character_base("#3a2b35", "#4a3540", "#f0c9b5", "#416f73", "#e8bd82", "long").save(OUT / "lin_qiao.png")
    character_base("#242433", "#303044", "#efc6ae", "#7c4355", "#e8bd82", "bob").save(OUT / "tang_tang.png")
    character_base("#202838", "#273349", "#e8bea7", "#26354d", "#7fc7d4", "short").save(OUT / "zhou_yue.png")
    character_base("#4a3550", "#5b3d61", "#f2cbb7", "#d3a84f", "#c98b9a", "twin").save(OUT / "xu_zhixia.png")


def draw_icon():
    S = 4
    im = Image.new("RGBA", (256 * S, 256 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def b(box):
        return tuple(round(v * S) for v in box)

    d.rounded_rectangle(b((18, 18, 238, 238)), radius=54 * S, fill="#101827", outline="#e8bd82", width=6 * S)
    d.ellipse(b((55, 62, 201, 208)), fill="#182438")
    d.pieslice(b((48, 42, 208, 142)), 180, 360, fill="#7fc7d4")
    d.line(b((128, 86, 128, 190)), fill="#e8bd82", width=6 * S)
    d.arc(b((78, 118, 178, 198)), 0, 180, fill="#e8bd82", width=7 * S)
    d.ellipse(b((119, 180, 137, 198)), fill="#e8bd82")
    for x, y in [(45, 175), (205, 55), (210, 185)]:
        d.line(b((x, y, x - 8, y + 20)), fill="#7fc7d4", width=3 * S)
    im = im.resize((256, 256), Image.Resampling.LANCZOS)
    im.save(OUT / "icon.png")


def main():
    draw_apartment().save(OUT / "bg_apartment.png")
    draw_cafe().save(OUT / "bg_cafe.png")
    draw_street().save(OUT / "bg_street.png")
    draw_office().save(OUT / "bg_office.png")
    draw_bookstore().save(OUT / "bg_bookstore.png")
    draw_riverside().save(OUT / "bg_riverside.png")
    draw_characters()
    draw_icon()
    print("Drew 11 original assets to", OUT)


if __name__ == "__main__":
    main()

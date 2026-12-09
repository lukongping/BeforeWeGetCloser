from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "game" / "images"
ASSETS.mkdir(parents=True, exist_ok=True)
FONT_PATH = ROOT / "game" / "fonts" / "NotoSansSC-Regular.ttf"
W, H = 1600, 900


def gradient(top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    image = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        t = y / max(1, H - 1)
        color = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom))
        draw.line((0, y, W, y), fill=color)
    return image


def glow(image: Image.Image, center: tuple[int, int], radius: int, color: tuple[int, int, int]) -> None:
    layer = Image.new("RGBA", image.size)
    draw = ImageDraw.Draw(layer)
    x, y = center
    draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=(*color, 110))
    layer = layer.filter(ImageFilter.GaussianBlur(radius // 2))
    image.paste(layer, (0, 0), layer)


def add_grain(image: Image.Image, seed: int) -> Image.Image:
    rng = random.Random(seed)
    noise = Image.new("RGBA", image.size)
    pixels = noise.load()
    for _ in range(18000):
        x = rng.randrange(W)
        y = rng.randrange(H)
        alpha = rng.randrange(2, 12)
        pixels[x, y] = (255, 255, 255, alpha) if rng.random() > 0.5 else (0, 0, 0, alpha)
    image.paste(noise, (0, 0), noise)
    return image


def draw_window(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    left, top, right, bottom = box
    draw.rounded_rectangle(box, radius=8, fill=(16, 29, 45), outline=(83, 96, 111), width=7)
    middle_x = (left + right) // 2
    middle_y = (top + bottom) // 2
    draw.line((middle_x, top, middle_x, bottom), fill=(83, 96, 111), width=6)
    draw.line((left, middle_y, right, middle_y), fill=(83, 96, 111), width=6)
    rng = random.Random(41)
    for _ in range(65):
        x = rng.randint(left + 18, right - 18)
        y = rng.randint(top + 18, bottom - 18)
        color = rng.choice([(242, 188, 91), (125, 180, 190), (224, 140, 89), (111, 133, 173)])
        draw.rectangle((x, y, x + rng.randint(3, 8), y + rng.randint(3, 7)), fill=color)
    for _ in range(110):
        x = rng.randint(left + 10, right - 10)
        y = rng.randint(top + 10, bottom - 10)
        draw.line((x, y, x - 5, y + 24), fill=(93, 121, 145, 110), width=2)


def apartment() -> Image.Image:
    image = gradient((29, 35, 49), (51, 48, 53))
    draw = ImageDraw.Draw(image, "RGBA")
    draw.polygon([(0, 690), (W, 620), (W, H), (0, H)], fill=(38, 35, 39, 255))
    draw.line((0, 690, W, 620), fill=(91, 75, 67, 255), width=5)
    draw_window(draw, (85, 90, 660, 545))
    draw.rounded_rectangle((720, 570, 1510, 655), radius=10, fill=(91, 67, 55, 255))
    draw.rectangle((760, 655, 795, 790), fill=(54, 43, 39, 255))
    draw.rectangle((1430, 655, 1465, 790), fill=(54, 43, 39, 255))
    draw.polygon([(980, 570), (1110, 570), (1080, 485), (1010, 485)], fill=(28, 32, 39, 255))
    draw.line((1005, 485, 1085, 485), fill=(111, 125, 137, 255), width=4)
    draw.rectangle((1180, 510, 1245, 570), fill=(207, 194, 174, 255))
    draw.arc((1172, 492, 1252, 555), 180, 360, fill=(207, 194, 174, 255), width=8)
    draw.rectangle((1290, 535, 1320, 570), fill=(143, 103, 83, 255))
    draw.rectangle((1260, 525, 1290, 570), fill=(73, 103, 109, 255))
    glow(image, (1380, 405), 165, (240, 178, 88))
    draw = ImageDraw.Draw(image, "RGBA")
    draw.line((1380, 405, 1380, 565), fill=(160, 122, 75, 255), width=7)
    draw.ellipse((1310, 360, 1450, 420), fill=(234, 180, 102, 255))
    draw.polygon([(1320, 420), (1440, 420), (1470, 470), (1290, 470)], fill=(218, 158, 83, 210))
    draw.rounded_rectangle((145, 700, 345, 780), radius=18, fill=(52, 73, 74, 255))
    draw.ellipse((145, 630, 345, 735), fill=(48, 82, 68, 255))
    for x, y in [(195, 650), (240, 620), (290, 655)]:
        draw.ellipse((x - 35, y - 55, x + 35, y + 30), fill=(65, 105, 82, 255))
    return add_grain(image, 7)


def cafe() -> Image.Image:
    image = gradient((42, 37, 36), (30, 35, 39))
    draw = ImageDraw.Draw(image, "RGBA")
    draw.rectangle((0, 585, W, H), fill=(46, 38, 34, 255))
    draw_window(draw, (70, 85, 770, 520))
    draw.rectangle((0, 515, W, 545), fill=(94, 67, 52, 255))
    draw.rectangle((845, 250, 1550, 575), fill=(59, 45, 40, 255))
    draw.rectangle((880, 290, 1515, 520), fill=(74, 55, 46, 255))
    draw.line((880, 290, 1515, 520), fill=(103, 76, 60, 255), width=3)
    draw.rounded_rectangle((900, 165, 1260, 255), radius=22, fill=(34, 34, 35, 255))
    draw.rectangle((940, 245, 975, 290), fill=(71, 65, 59, 255))
    draw.rectangle((1185, 245, 1220, 290), fill=(71, 65, 59, 255))
    for cx in (980, 1370):
        glow(image, (cx, 205), 130, (236, 172, 91))
        draw = ImageDraw.Draw(image, "RGBA")
        draw.line((cx, 0, cx, 145), fill=(35, 31, 30, 255), width=5)
        draw.polygon([(cx - 65, 180), (cx + 65, 180), (cx + 35, 125), (cx - 35, 125)], fill=(214, 151, 76, 255))
    draw = ImageDraw.Draw(image, "RGBA")
    for x, y in [(250, 660), (610, 720), (1110, 680), (1420, 760)]:
        draw.ellipse((x - 95, y - 35, x + 95, y + 35), fill=(105, 73, 54, 255))
        draw.rectangle((x - 12, y + 20, x + 12, y + 115), fill=(58, 45, 39, 255))
        draw.ellipse((x - 45, y - 65, x + 45, y - 20), fill=(197, 182, 160, 255))
        draw.arc((x - 50, y - 70, x + 50, y - 15), 180, 360, fill=(197, 182, 160, 255), width=6)
    return add_grain(image, 11)


def street() -> Image.Image:
    image = gradient((22, 29, 44), (39, 45, 56))
    draw = ImageDraw.Draw(image, "RGBA")
    rng = random.Random(23)
    x = -20
    while x < W:
        width = rng.randint(110, 210)
        height = rng.randint(260, 510)
        top = H - 250 - height
        color = rng.choice([(30, 36, 49), (37, 42, 55), (28, 34, 47)])
        draw.rectangle((x, top, x + width, H - 220), fill=color)
        for wy in range(top + 35, H - 270, 52):
            for wx in range(x + 22, x + width - 20, 42):
                if rng.random() > 0.45:
                    draw.rectangle((wx, wy, wx + 15, wy + 22), fill=(219, 172, 96, 220))
        x += width + rng.randint(8, 22)
    draw.polygon([(0, 700), (W, 700), (W, H), (0, H)], fill=(25, 31, 41, 255))
    for i in range(8):
        draw.polygon([(i * 240 - 100, H), (i * 240 + 70, H), (i * 240 + 165, 735), (i * 240 + 5, 735)], fill=(151, 153, 154, 85))
    for x in (210, 770, 1330):
        draw.line((x, 260, x, 700), fill=(20, 24, 31, 255), width=12)
        draw.line((x, 280, x + 90, 280), fill=(20, 24, 31, 255), width=9)
        glow(image, (x + 90, 292), 90, (239, 190, 104))
        draw = ImageDraw.Draw(image, "RGBA")
        draw.ellipse((x + 65, 270, x + 115, 300), fill=(246, 202, 122, 255))
    return add_grain(image, 19)


def character() -> Image.Image:
    scale = 2
    cw, ch = 720, 1040
    image = Image.new("RGBA", (cw * scale, ch * scale))
    draw = ImageDraw.Draw(image, "RGBA")
    s = scale

    def box(values):
        return tuple(int(v * s) for v in values)

    draw.ellipse(box((130, 870, 610, 1010)), fill=(9, 13, 22, 90))
    draw.polygon([(205 * s, 610 * s), (525 * s, 610 * s), (620 * s, 985 * s), (105 * s, 985 * s)], fill=(206, 191, 166, 255))
    draw.polygon([(275 * s, 560 * s), (455 * s, 560 * s), (505 * s, 700 * s), (225 * s, 700 * s)], fill=(225, 211, 187, 255))
    draw.rounded_rectangle(box((305, 500, 425, 605)), radius=35 * s, fill=(218, 177, 153, 255))
    draw.ellipse(box((215, 165, 515, 510)), fill=(232, 190, 165, 255))
    draw.pieslice(box((190, 115, 540, 455)), 175, 355, fill=(40, 36, 43, 255))
    draw.polygon([(195 * s, 275 * s), (230 * s, 485 * s), (285 * s, 400 * s), (250 * s, 240 * s)], fill=(40, 36, 43, 255))
    draw.polygon([(505 * s, 260 * s), (535 * s, 475 * s), (470 * s, 420 * s), (480 * s, 220 * s)], fill=(40, 36, 43, 255))
    draw.arc(box((255, 290, 330, 338)), 190, 345, fill=(58, 48, 49, 255), width=5 * s)
    draw.arc(box((395, 290, 470, 338)), 195, 350, fill=(58, 48, 49, 255), width=5 * s)
    draw.ellipse(box((285, 308, 303, 325)), fill=(49, 41, 43, 255))
    draw.ellipse(box((420, 308, 438, 325)), fill=(49, 41, 43, 255))
    draw.arc(box((330, 345, 392, 402)), 25, 145, fill=(159, 94, 86, 255), width=4 * s)
    draw.line(box((358, 325, 350, 362, 367, 365)), fill=(184, 135, 119, 255), width=3 * s)
    draw.arc(box((205, 365, 310, 455)), 100, 225, fill=(210, 139, 127, 150), width=9 * s)
    draw.arc(box((420, 365, 525, 455)), 315, 80, fill=(210, 139, 127, 150), width=9 * s)
    draw.line((310 * s, 606 * s, 360 * s, 680 * s), fill=(176, 159, 137, 255), width=3 * s)
    draw.line((420 * s, 606 * s, 370 * s, 680 * s), fill=(176, 159, 137, 255), width=3 * s)
    draw.ellipse(box((347, 668, 383, 704)), outline=(166, 145, 122, 255), width=4 * s)
    draw.line((135 * s, 710 * s, 245 * s, 965 * s), fill=(184, 166, 142, 220), width=3 * s)
    draw.line((590 * s, 710 * s, 485 * s, 965 * s), fill=(184, 166, 142, 220), width=3 * s)
    return image.resize((cw, ch), Image.Resampling.LANCZOS)


def icon() -> Image.Image:
    size = 256
    image = Image.new("RGBA", (size, size))
    draw = ImageDraw.Draw(image)
    draw.ellipse((18, 18, 238, 238), fill=(26, 32, 46, 255), outline=(225, 191, 132, 255), width=6)
    draw.ellipse((70, 52, 190, 172), fill=(232, 198, 139, 255))
    draw.ellipse((105, 35, 215, 145), fill=(26, 32, 46, 255))
    draw.arc((60, 130, 205, 215), 200, 340, fill=(225, 191, 132, 255), width=5)
    return image


def main() -> None:
    apartment().save(ASSETS / "bg_apartment.png", optimize=True)
    cafe().save(ASSETS / "bg_cafe.png", optimize=True)
    street().save(ASSETS / "bg_street.png", optimize=True)
    character().save(ASSETS / "lin_qiao.png", optimize=True)
    icon().save(ASSETS / "icon.png", optimize=True)
    print(f"Generated placeholder assets in {ASSETS}")


if __name__ == "__main__":
    main()

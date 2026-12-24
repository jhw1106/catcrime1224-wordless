"""Draw one wordless comic picture: a cat, a fallen flowerpot, no remorse.

No caption, no lettering, no speech bubble -- the overturned pot, the
soil paw prints and the leaf balanced on the cat's head tell the story.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 1024
INK = (58, 52, 66)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def leaf(d, cx, cy, angle, length, width, colour):
    """One pointed leaf, rotated to `angle` radians from vertical."""
    pts = []
    for t in range(0, 21):
        u = t / 20
        w = math.sin(u * math.pi) * width
        pts.append((cx + math.sin(angle) * length * u - math.cos(angle) * w,
                    cy - math.cos(angle) * length * u - math.sin(angle) * w))
    for t in range(20, -1, -1):
        u = t / 20
        w = math.sin(u * math.pi) * width
        pts.append((cx + math.sin(angle) * length * u + math.cos(angle) * w,
                    cy - math.cos(angle) * length * u + math.sin(angle) * w))
    d.polygon(pts, fill=colour)
    tip = (cx + math.sin(angle) * length, cy - math.cos(angle) * length)
    d.line([cx, cy, tip[0], tip[1]], fill=(34, 96, 58), width=5)


def paw_print(d, cx, cy, angle, scale=1.0):
    colour = (84, 56, 36, 205)
    ellipse(d, [cx - 18 * scale, cy - 14 * scale, cx + 18 * scale,
                cy + 14 * scale], colour)
    for offset in (-0.85, -0.3, 0.3, 0.85):
        a = angle + offset
        tx, ty = cx + math.sin(a) * 32 * scale, cy - math.cos(a) * 30 * scale
        r = 10 * scale
        ellipse(d, [tx - r, ty - r * 1.25, tx + r, ty + r * 1.25], colour)


def draw_pot_and_plant(d):
    terra = (196, 96, 58)
    terra_dark = (158, 70, 40)
    # Spilled soil fan with crumbs flung wide.
    ellipse(d, [60, 800, 620, 975], (104, 72, 44))
    ellipse(d, [150, 828, 520, 945], (128, 90, 56))
    rng = random.Random(7)
    for _ in range(90):
        cx, cy = rng.uniform(60, 680), rng.uniform(800, 980)
        r = rng.uniform(3, 10)
        ellipse(d, [cx - r, cy - r, cx + r, cy + r],
                rng.choice([(84, 56, 36), (140, 100, 64), (66, 44, 30)]))
    # The plant, sprawled dramatically across the floor.
    for angle, length in ((-1.25, 300), (-0.95, 360), (-0.6, 320),
                          (-1.55, 240), (-0.3, 260)):
        base = (330, 790)
        tip = (base[0] + math.sin(angle) * length,
               base[1] - math.cos(angle) * length * 0.42)
        d.line([base[0], base[1], tip[0], tip[1]], fill=(44, 120, 70), width=11)
        leaf(d, tip[0], tip[1], angle + 0.35, 120, 34, (74, 168, 96))
        leaf(d, tip[0], tip[1], angle - 0.45, 95, 28, (96, 190, 112))
    # The pot on its side, rim toward the viewer, one shard escaped.
    d.polygon([(300, 640), (560, 700), (520, 880), (330, 855)], fill=terra)
    d.polygon([(300, 640), (560, 700), (545, 770), (315, 725)], fill=terra_dark)
    ellipse(d, [500, 675, 620, 905], (232, 150, 105), INK, 6)
    ellipse(d, [530, 705, 600, 875], (92, 62, 40))
    ellipse(d, [545, 735, 592, 845], (70, 46, 30))
    d.polygon([(655, 905), (745, 880), (725, 945), (660, 950)], fill=terra)
    d.line([668, 922, 728, 905], fill=terra_dark, width=7)
    # Soil paw prints: the getaway route, straight to the cat.
    paw_print(d, 470, 950, 0.55, 0.95)
    paw_print(d, 565, 962, 0.75, 0.9)
    paw_print(d, 650, 950, 0.5, 0.85)


def draw_cat(d):
    fur = (112, 122, 148)
    fur_dark = (82, 92, 118)
    cream = (238, 240, 248)
    # Tail held high in a proud question mark.
    pts = [(880, 820), (950, 720), (965, 580), (930, 450), (855, 385)]
    d.line(pts, fill=fur_dark, width=58, joint="curve")
    d.line(pts, fill=fur, width=42, joint="curve")
    ellipse(d, [822, 352, 888, 418], cream)
    # Upright, chest-out sitting body.
    ellipse(d, [585, 455, 905, 930], fur)
    ellipse(d, [665, 560, 835, 915], cream)
    ellipse(d, [560, 730, 705, 935], fur)
    ellipse(d, [795, 730, 930, 935], fur)
    # Front legs planted like a statue, paws dusty with soil.
    for x in (680, 775):
        d.rounded_rectangle([x, 700, x + 62, 930], radius=30, fill=fur)
        ellipse(d, [x - 4, 875, x + 66, 938], fur, INK, 5)
        ellipse(d, [x + 4, 892, x + 58, 930], (104, 72, 44, 170))
    # Ears up, chin up.
    d.polygon([(625, 315), (600, 140), (740, 240)], fill=fur)
    d.polygon([(640, 288), (628, 185), (712, 245)], fill=(244, 178, 190))
    d.polygon([(870, 315), (900, 145), (765, 238)], fill=fur)
    d.polygon([(855, 288), (875, 190), (792, 245)], fill=(244, 178, 190))
    ellipse(d, [585, 210, 915, 575], fur)
    ellipse(d, [660, 415, 845, 575], cream)
    for x, tilt in ((700, -12), (752, 0), (804, 12)):
        d.line([x, 238, x + tilt, 312], fill=fur_dark, width=15)
    # Smug closed eyes -- a cat at peace with its choices.
    d.arc([625, 340, 725, 425], 15, 165, fill=INK, width=11)
    d.arc([780, 340, 880, 425], 15, 165, fill=INK, width=11)
    # Nose and a deeply satisfied smile.
    d.polygon([(735, 455), (772, 455), (753, 482)], fill=(226, 110, 128))
    d.arc([700, 455, 755, 520], 20, 160, fill=INK, width=8)
    d.arc([752, 455, 808, 520], 20, 160, fill=INK, width=8)
    for dy, tilt in ((-16, -24), (2, 0), (20, 24)):
        d.line([665, 472 + dy, 505, 472 + dy + tilt], fill=(250, 250, 252), width=6)
        d.line([842, 472 + dy, 995, 472 + dy + tilt], fill=(250, 250, 252), width=6)
    # The incriminating leaf, worn like a tiny hat.
    leaf(d, 748, 232, 0.5, 130, 40, (74, 168, 96))
    leaf(d, 748, 232, -0.55, 95, 30, (96, 190, 112))


def render():
    img = Image.new("RGB", (S, S), (206, 232, 220))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(0, 740):
        t = y / 740
        d.line([0, y, S, y], fill=(int(214 - 26 * t), int(236 - 30 * t),
                                   int(224 - 28 * t)))
    # A round window and a hanging plant that survived. Barely.
    ellipse(d, [80, 70, 400, 390], (255, 250, 235), (150, 170, 155), 12)
    ellipse(d, [105, 95, 375, 365], (190, 226, 238))
    ellipse(d, [150, 250, 340, 320], (255, 255, 255, 200))
    d.line([240, 95, 240, 365], fill=(255, 250, 235), width=14)
    d.line([105, 230, 375, 230], fill=(255, 250, 235), width=14)
    d.line([480, 0, 480, 105], fill=(120, 96, 70), width=7)
    d.polygon([(420, 105), (540, 105), (518, 182), (442, 182)], fill=(196, 96, 58))
    for angle in (-0.9, -0.45, 0.0, 0.45, 0.9):
        leaf(d, 480, 110, angle, 92, 24, (74, 168, 96))
    # Floorboards.
    d.rectangle([0, 735, S, S], fill=(214, 178, 138))
    d.rectangle([0, 735, S, 762], fill=(232, 198, 158))
    for x in range(-160, S, 250):
        d.line([x, S, x + 120, 762], fill=(192, 154, 112), width=7)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([545, 860, 960, 978], fill=(70, 80, 70, 105))
    img.paste(Image.alpha_composite(
        img.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(18))
    ).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    draw_pot_and_plant(d)
    draw_cat(d)
    return img


def main():
    img = render()
    assert img.size == (1024, 1024)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)
    assert os.path.getsize("/output/entry.png") <= 1_048_576


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the 6 December 2026 front page: one PNG, 1024x1024, deterministic.

Everything on the page (stories, sources, dates) is baked into this file,
so the program needs no network. Run: python3 draw.py [output_path]
Default output: /output/entry.png
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"

PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (31, 58, 95)
GREY = (90, 88, 82)
RULE = (60, 60, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading, color=INK, max_lines=3):
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def make_scene(fn, w, h):
    """Render one scene into its own image so it can never spill outside
    the box it is pasted into."""
    img = Image.new("RGB", (w, h))
    fn(ImageDraw.Draw(img), w, h)
    return img


def scene_hormuz(d, w, h):
    sea_y = int(h * 0.55)
    d.rectangle([0, 0, w, sea_y], fill=(207, 227, 238))
    d.rectangle([0, sea_y, w, h], fill=(46, 95, 122))
    d.ellipse([w - 52, 12, w - 16, 48], fill=(250, 214, 130))
    for fx, fw in [(10, 110), (140, 140), (268, 92)]:
        deck = sea_y + 16
        d.rectangle([fx, deck, fx + fw, deck + 20], fill=(28, 28, 34))
        d.rectangle([fx + fw - 32, deck - 14, fx + fw - 8, deck],
                    fill=(240, 240, 235))
        d.rectangle([fx + 8, deck - 8, fx + 16, deck], fill=(120, 40, 40))
        d.polygon([(fx + 22, deck - 6), (fx + 34, deck - 28), (fx + 46, deck - 6)],
                  fill=(245, 140, 40))
        for j, r in enumerate((13, 10, 7)):
            cx, cy = fx + 34, deck - 34 - j * 16
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 112))
    for wy in (sea_y + 46, sea_y + 58):
        d.line([(0, wy), (w, wy)], fill=(120, 170, 200), width=2)


def scene_pakistan(d, w, h):
    d.rectangle([0, 0, w, h], fill=(232, 217, 176))
    d.polygon([(0, h), (90, 6), (190, h)], fill=(150, 118, 82))
    d.polygon([(140, h), (260, 2), (w, h)], fill=(120, 94, 64))
    d.rectangle([0, h - 10, w, h], fill=(196, 164, 110))
    for bx in (24, 170, 320):
        d.rectangle([bx, h - 28, bx + 64, h - 10], fill=(96, 78, 58))
        d.polygon([(bx - 5, h - 28), (bx + 32, h - 42), (bx + 69, h - 28)],
                  fill=(70, 56, 42))


def scene_gambia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(46, 125, 70))
    colours = [(220, 60, 60), (60, 90, 200), (240, 200, 40), (240, 240, 240),
               (40, 160, 90), (200, 90, 160)]
    for i, c in enumerate(colours):
        cx = 52 + i * 52
        d.ellipse([cx, 2, cx + 26, 28], fill=c, outline=(20, 20, 20), width=2)
    d.ellipse([30, 22, w - 30, 38], fill=(200, 170, 60))
    d.rectangle([30, 30, w - 30, h - 2], fill=(150, 120, 40))
    d.ellipse([30, h - 12, w - 30, h + 4], fill=(110, 86, 26))


def scene_riyadh(d, w, h):
    d.rectangle([0, 0, w, h], fill=(240, 201, 138))
    for bx, bh in [(0, 30), (70, 38), (150, 32), (230, 42), (320, 34), (400, 26)]:
        d.rectangle([bx, h - bh, bx + 58, h], fill=(52, 48, 60))
        for wy in range(h - bh + 6, h - 4, 12):
            d.rectangle([bx + 10, wy, bx + 20, wy + 6], fill=(250, 214, 130))
    d.line([(30, h - 6), (w - 60, 8)], fill=(255, 255, 255), width=3)
    for dx, dy in [(0, 0), (12, 5), (-10, 7), (5, -10)]:
        d.line([(w - 60, 8), (w - 60 + dx, 8 + dy)], fill=(255, 220, 90), width=3)


def scene_flag(d, w, h):
    for i in range(7):
        d.rectangle([0, i * (h // 7), w, (i + 1) * (h // 7)],
                    fill=(178, 34, 34) if i % 2 == 0 else (245, 245, 240))
    d.rectangle([0, 0, int(w * 0.42), int(h * 0.55)], fill=(31, 58, 95))
    for r in range(4):
        for c in range(5):
            cx = 14 + c * 34
            cy = 8 + r * 10
            d.ellipse([cx, cy, cx + 6, cy + 6], fill=(255, 255, 255))


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 26

    # Masthead
    title = "THE WORLD TODAY"
    tf = SERIF_B(60)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 22), title, font=tf, fill=INK)
    d.line([(mx, 96), (W - mx, 96)], fill=RULE, width=3)
    d.line([(mx, 102), (W - mx, 102)], fill=RULE, width=1)
    d.text((mx, 110), "SUNDAY, 6 DECEMBER 2026", font=SANS_B(20), fill=INK)
    right = "ONE PAGE, ONE DAY"
    d.text((W - mx - d.textlength(right, font=SANS_B(20)), 110), right,
           font=SANS_B(20), fill=INK)
    d.text((mx, 138), "Every story below names its source and the date 6 December 2026.",
           font=SERIF(15), fill=GREY)

    # Lead story
    ly, lh = 164, 300
    d.rectangle([mx, ly, W - mx, ly + lh], outline=INK, width=2)
    img.paste(make_scene(scene_hormuz, 372, lh - 4), (mx + 2, ly + 2))
    lx = mx + 392
    lw = W - mx - lx - 14
    y = ly + 12
    d.text((lx, y), "LEAD STORY  —  STRAIT OF HORMUZ", font=SANS_B(17), fill=RED)
    y += 28
    y = headline(d, lx, y, "Five tankers ablaze in the Strait of Hormuz",
                 SERIF_B(33), lw, 40, max_lines=2)
    y += 6
    y = para(d, lx, y,
             "Iran's Revolutionary Guards said five oil tankers were hit by "
             "explosions and caught fire in the Strait of Hormuz while "
             "transferring crude to supertankers by a route Tehran calls "
             "unauthorised. Britain's maritime agency said a tanker was also "
             "struck off Fujairah on Saturday. The claims could not be "
             "independently verified.",
             SANS(19), lw, 25)
    d.text((lx, ly + lh - 30), "Source: Geo TV  —  6 December 2026",
           font=SANS_B(15), fill=NAVY)

    # Grid of four stories
    grid = [
        ("PAKISTAN  —  REKO DIQ MINE", "Eight hostages killed at mine camp",
         "Pakistan said eight hostages, an Australian, two South Africans and "
         "five Pakistanis, were killed at Barrick's Reko Diq camp. All seven "
         "attackers and a soldier died in the rescue.",
         "Source: Arab News  —  6 December 2026", scene_pakistan),
        ("THE GAMBIA  —  ELECTION", "Marble votes counted, result due",
         "Gambians voted on Saturday by dropping marbles into drums. President "
         "Adama Barrow seeks a third term against six rivals; the official "
         "result is expected on Sunday.",
         "Source: Associated Press  —  6 December 2026", scene_gambia),
        ("YEMEN  —  RIYADH", "Coalition answers Houthi attacks",
         "The Saudi-led coalition said on Saturday it launched a decisive "
         "military response against the Houthis, hours after shooting down a "
         "missile aimed at Riyadh.",
         "Source: Gulf News  —  6 December 2026", scene_riyadh),
        ("UNITED STATES  —  FORT HOOD", "Trump calls execution 'act of justice'",
         "President Trump on Sunday called Saturday's firing-squad execution of "
         "Nidal Hasan, who killed 13 people at Fort Hood in 2009, an act of "
         "justice, in a post on his Truth Social platform.",
         "Source: Agence France-Presse  —  6 December 2026", scene_flag),
    ]
    gx, gy = mx, 476
    cw, ch, gap = 473, 200, 12
    for i, (kicker, head, body, source, scene) in enumerate(grid):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=INK, width=2)
        img.paste(make_scene(scene, cw - 4, 44), (cx + 2, cy + 2))
        y = cy + 52
        d.text((cx + 12, y), kicker, font=SANS_B(14), fill=RED)
        y += 22
        y = headline(d, cx + 12, y, head, SERIF_B(21), cw - 24, 26, max_lines=1)
        y += 2
        y = para(d, cx + 12, y, body, SANS(14), cw - 24, 18)
        d.text((cx + 12, cy + ch - 22), source, font=SANS_B(13), fill=NAVY)

    # Bottom strip: also today
    by = 896
    d.rectangle([mx, by, W - mx, by + 100], outline=INK, width=2)
    d.text((mx + 12, by + 8), "ALSO TODAY  —  6 DECEMBER 2026", font=SANS_B(16), fill=RED)
    cols = [
        ("Japan backs households",
         "Japan eyes household support of up to $18.8bn a year.",
         "Manila Times"),
        ("India: police chiefs meet",
         "PM Modi attends the police chiefs' conference in Tirupati.",
         "Daily Jagran"),
        ("London: corgis in jumpers",
         "Corgis in Christmas jumpers stroll for the late Queen Elizabeth II.",
         "Manila Times"),
    ]
    col_w = (W - 2 * mx - 24) // 3
    for i, (head, body, source) in enumerate(cols):
        cx = mx + 12 + i * col_w
        y = by + 32
        y = headline(d, cx, y, head, SANS_B(15), col_w - 16, 19, max_lines=1)
        y = para(d, cx, y, body, SANS(13), col_w - 16, 16)
        d.text((cx, by + 100 - 16), source + "  —  6 Dec 2026",
               font=SANS_B(12), fill=NAVY)

    d.text((mx, 1002), "The World Today  •  All stories dated 6 December 2026  •  Sources named on each story",
           font=SANS(13), fill=GREY)
    return img


def main():
    img = draw_page()
    out_dir = os.path.dirname(OUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()

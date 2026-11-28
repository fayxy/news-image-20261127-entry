"""Friday 27 November 2026, in one picture.

A newspaper front page. Six stories, each drawn first and captioned
second: the picture panel of every story carries its key fact as a
big number or banner printed INSIDE the picture, so a viewer who
reads no headline at all can still say what happened:

  1. Norse Atlantic -- a grounded Dreamliner on the tarmac,
     banner: 12 JETS GROUNDED.
  2. New Zealand -- the Beehive and a ballot box,
     banner: 65 / 130.
  3. Canary Islands -- a rescue boat beside a wooden boat,
     banner: 14 DEAD.
  4. Guangxi -- a gavel over a courthouse, banner: 587M YUAN.
  5. Mecca pact -- three flags around a shield,
     banner: ONE FOR ALL.
  6. NHK Trophy -- a skater mid-spin on the ice,
     banner: 114.81.

Every story is an event of 27 November 2026, checked by event
date against its source, not by the date it was first seen in
print. The Canary boat's toll is 14, the figure the rescue
authorities gave once the bodies were brought ashore on the
same day; the first reports said 8-10. Nothing here is a guess
presented as fact: no figure beyond what the sources reported,
and the Malinin sub-line names no old record figure (reports
disagree on it). No body paragraphs anywhere. All geometry is
fixed: no clock, no network, no random numbers, so two runs
write the same bytes. Writes $MAKEFUN_OUTPUT_DIR/entry.png,
or /output.
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
EDGE = 24

INK = (16, 22, 32)
PAPER = (247, 242, 232)
CARD = (255, 255, 255)
NAVY = (15, 29, 50)
NIGHT = (18, 36, 64)
DUSK = (232, 126, 52)
SAND = (214, 164, 96)
SEA = (18, 84, 128)
DEEP = (10, 48, 84)
GOLD = (198, 155, 28)
PALE = (233, 197, 92)
WHITE = (255, 255, 255)
GREY = (71, 80, 93)
MIST = (150, 158, 170)
RED = (184, 27, 27)
FLAME = (232, 110, 24)
EMBER = (245, 176, 44)
TEAL = (13, 115, 143)
GREEN = (0, 122, 61)
BLUE = (28, 77, 215)
ICE = (214, 232, 242)
DARK = (8, 14, 30)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


class Canvas:
    """Small drawing helper: centred text, banners, bursts."""

    def __init__(self, image):
        self.d = ImageDraw.Draw(image)
        self.img = image

    def box(self, xy, fill, outline=None, width=1, radius=0):
        if radius:
            self.d.rounded_rectangle(xy, radius=radius, fill=fill,
                                     outline=outline, width=width)
        else:
            self.d.rectangle(xy, fill=fill, outline=outline, width=width)

    def line(self, points, fill, width=1):
        self.d.line(points, fill=fill, width=width)

    def ellipse(self, xy, fill):
        self.d.ellipse(xy, fill=fill)

    def polygon(self, points, fill):
        self.d.polygon(points, fill=fill)

    def text(self, xy, s, fnt, fill):
        self.d.text(xy, s, font=fnt, fill=fill)

    def text_w(self, s, fnt):
        return self.d.textlength(s, font=fnt)

    def centred(self, cx, y, s, fnt, fill):
        self.d.text((cx - self.text_w(s, fnt) / 2, y), s, font=fnt, fill=fill)

    def wrap(self, s, fnt, max_w):
        """Greedy word wrap; returns lines that fit max_w."""
        words = s.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if self.text_w(trial, fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def banner(self, xy, label, size, bg, fg=WHITE, pad=10):
        """A filled ribbon with centred bold text; returns its height."""
        x, y, w = xy
        h = size + pad * 2
        self.box((x, y, x + w, y + h), fill=bg)
        f = font(SANS, size)
        self.centred(x + w / 2, y + pad - 2, label, f, fg)
        return h

    def burst(self, cx, cy, r_out, r_in, points, fill):
        """A many-pointed starburst centred on cx, cy."""
        pts = []
        for i in range(points * 2):
            r = r_out if i % 2 == 0 else r_in
            a = math.pi * i / points - math.pi / 2
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.polygon(pts, fill)


def gradient(c, box, top, bottom):
    """Horizontal colour bands, top colour to bottom colour."""
    x0, y0, x1, y1 = box
    steps = 24
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        yy0 = y0 + (y1 - y0) * i / steps
        yy1 = y0 + (y1 - y0) * (i + 1) / steps
        c.box((x0, yy0, x1, yy1), fill=col)


# ---------------------------------------------------------------- scenes
# Every scene draws its story in pictures only. The big fact is
# printed inside the scene, never in the headline area below it.


def scene_norse(c, box):
    """A grounded Dreamliner on the tarmac at dusk. Banner: 12 JETS GROUNDED."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    gradient(c, box, (238, 148, 66), (188, 92, 46))
    # low sun
    c.ellipse((x0 + w * 0.82, y0 + h * 0.10, x0 + w * 0.82 + 52,
               y0 + h * 0.10 + 52), fill=PALE)
    # distant parked tails on the horizon
    for tx in (0.08, 0.20, 0.32):
        c.box((x0 + w * tx, y0 + h * 0.52, x0 + w * (tx + 0.02), y0 + h * 0.66),
              fill=(90, 60, 44))
    # tarmac
    tarmac = y0 + h * 0.62
    c.box((x0, tarmac, x1, y1), fill=(52, 56, 64))
    for dx in range(8):
        c.box((x0 + w * (0.03 + dx * 0.12), tarmac + 14,
               x0 + w * (0.09 + dx * 0.12), tarmac + 18), fill=PALE)
    # the Dreamliner, side-on: fuselage, nose, tail, wing, engines
    fx0, fy = x0 + w * 0.10, tarmac - h * 0.16
    fx1 = x0 + w * 0.88
    c.ellipse((fx0, fy - 26, fx1, fy + 26), fill=(228, 232, 238))
    c.polygon([(fx1 - 60, fy - 24), (fx1 + 26, fy - 6), (fx1 - 60, fy + 8)],
              fill=(228, 232, 238))
    # tail fin
    c.polygon([(fx0 + 30, fy - 20), (fx0 + 70, fy - 92), (fx0 + 108, fy - 20)],
              fill=NAVY)
    # cheatline and windows
    c.box((fx0 + 10, fy - 4, fx1 - 40, fy + 4), fill=RED)
    for wx in range(12):
        c.box((fx0 + 40 + wx * 34, fy - 16, fx0 + 52 + wx * 34, fy - 8),
              fill=NAVY)
    # wing sweeping back, two engines under it
    c.polygon([(x0 + w * 0.42, fy + 10), (x0 + w * 0.58, fy + 10),
               (x0 + w * 0.72, fy + 66), (x0 + w * 0.60, fy + 66)],
              fill=(200, 206, 214))
    for ex in (0.50, 0.62):
        c.ellipse((x0 + w * ex - 16, fy + 34, x0 + w * ex + 16, fy + 58),
                  fill=(70, 76, 86))
    # wheels down, going nowhere
    c.box((fx1 - 8, fy + 22, fx1 - 2, fy + 34), fill=INK)
    c.box((fx0 + w * 0.30, fy + 22, fx0 + w * 0.30 + 6, fy + 34), fill=INK)
    # the fact, inside the picture
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "12 JETS GROUNDED", 34, RED)


def scene_nz(c, box):
    """The Beehive and a ballot box. Banner: 65 / 130."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.box(box, fill=(232, 238, 244))
    # sky band
    c.box((x0, y0, x1, y0 + h * 0.30), fill=(168, 196, 224))
    # the Beehive: stacked rounded tiers
    bx, bw = x0 + w * 0.50, w * 0.34
    tiers = [(0.46, 0.16), (0.40, 0.14), (0.33, 0.14), (0.26, 0.12)]
    ty = y0 + h * 0.72
    for tw, th in tiers:
        c.box((bx - bw * tw / 2, ty - h * th, bx + bw * tw / 2, ty),
              fill=NAVY, radius=6)
        ty -= h * th
    c.box((bx - 4, ty - 10, bx + 4, ty), fill=NAVY)
    # thin gold seams between the tiers, so the Beehive reads
    for wy in range(3):
        yy = y0 + h * (0.44 + wy * 0.07)
        c.line([(bx - bw * 0.17, yy), (bx + bw * 0.17, yy)], fill=GOLD,
               width=2)
    # lit windows on the tiers
    for wy in range(4):
        yy = y0 + h * (0.44 + wy * 0.07)
        for wx in range(5):
            c.box((bx - bw * 0.16 + wx * 14, yy, bx - bw * 0.16 + wx * 14 + 7,
                   yy + 6), fill=PALE)
    # ballot box at the foot of the Beehive
    bx0, by0 = x0 + w * 0.62, y0 + h * 0.60
    bx1, by1 = x0 + w * 0.90, y0 + h * 0.84
    c.box((bx0, by0, bx1, by1), fill=TEAL)
    c.box((bx0 - 6, by0 - 10, bx1 + 6, by0 + 4), fill=TEAL)
    c.polygon([(x0 + w * 0.70, by0 - 40), (x0 + w * 0.82, by0 - 40),
               (x0 + w * 0.84, by0 - 8), (x0 + w * 0.68, by0 - 8)],
              fill=WHITE)
    c.line([(x0 + w * 0.72, by0 - 32), (x0 + w * 0.80, by0 - 32)],
           fill=GREY, width=2)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "65 / 130", 36, NAVY)


def scene_canary(c, box):
    """A rescue boat beside a wooden boat at sea. Banner: 14 DEAD."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    gradient(c, box, (176, 196, 208), (120, 150, 172))
    horizon = y0 + h * 0.34
    c.box((x0, horizon, x1, y1), fill=SEA)
    for wy in range(4):
        yy = horizon + 14 + wy * 16
        c.line([(x0 + 8, yy), (x1 - 8, yy)], fill=(120, 170, 200), width=2)
    # the wooden boat, low in the water, crowded
    wx0, wy = x0 + w * 0.08, horizon + 8
    c.polygon([(wx0, wy), (wx0 + w * 0.42, wy), (wx0 + w * 0.38, wy + 34),
               (wx0 + w * 0.04, wy + 34)], fill=(122, 84, 52))
    for i in range(7):
        c.ellipse((wx0 + 14 + i * 22, wy - 16, wx0 + 26 + i * 22, wy - 4),
                  fill=INK)
    # the orange rescue boat, larger, alongside
    rx0, ry = x0 + w * 0.52, horizon + 6
    c.polygon([(rx0, ry), (rx0 + w * 0.40, ry), (rx0 + w * 0.36, ry + 40),
               (rx0 + w * 0.04, ry + 40)], fill=FLAME)
    c.box((rx0 + w * 0.10, ry - 26, rx0 + w * 0.24, ry), fill=WHITE)
    c.box((rx0 + w * 0.14, ry - 20, rx0 + w * 0.20, ry - 6), fill=TEAL)
    c.ellipse((rx0 + w * 0.30, ry - 14, rx0 + w * 0.30 + 12, ry - 2),
              fill=INK)
    c.ellipse((rx0 + w * 0.34, ry - 14, rx0 + w * 0.34 + 12, ry - 2),
              fill=INK)
    # helicopter overhead
    hx, hy = x0 + w * 0.74, y0 + h * 0.10
    c.ellipse((hx - 26, hy - 10, hx + 26, hy + 10), fill=INK)
    c.line([(hx - 52, hy - 8), (hx + 52, hy - 8)], fill=INK, width=5)
    c.line([(hx + 24, hy), (hx + 46, hy + 6)], fill=INK, width=4)
    c.line([(hx, hy + 10), (hx, hy + 34)], fill=INK, width=3)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "14 DEAD", 36, RED)


def scene_gavel(c, box):
    """A gavel over a courthouse. Banner: 587M YUAN."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.box(box, fill=(238, 236, 228))
    # courthouse columns
    for i in range(4):
        cx = x0 + w * (0.12 + i * 0.25)
        c.box((cx, y0 + h * 0.16, cx + 18, y0 + h * 0.58), fill=NAVY)
        c.box((cx - 6, y0 + h * 0.12, cx + 24, y0 + h * 0.16), fill=NAVY)
        c.box((cx - 6, y0 + h * 0.58, cx + 24, y0 + h * 0.62), fill=NAVY)
    c.box((x0 + w * 0.06, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.13),
          fill=NAVY)
    # the gavel, head down on its block
    gx, gy = x0 + w * 0.50, y0 + h * 0.68
    c.box((gx - 52, gy - 16, gx + 52, gy + 16), fill=(120, 82, 52), radius=6)
    c.line([(gx, gy + 14), (gx + 70, gy + 62)], fill=(120, 82, 52), width=10)
    c.box((gx - 34, gy + 22, gx + 34, gy + 34), fill=GOLD)
    # sound burst where the gavel lands
    c.burst(gx, gy + 28, 26, 12, 8, EMBER)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "587M YUAN", 34, NAVY)


def scene_pact(c, box):
    """Three flags around a gold shield. Banner: ONE FOR ALL."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.box(box, fill=(226, 232, 240))
    # three flag poles: Turkey red, Pakistan green, Saudi green
    flags = [(0.14, RED, "crescent"), (0.42, GREEN, "crescent"),
             (0.70, GREEN, "sword")]
    for fx, col, mark in flags:
        px = x0 + w * fx
        c.line([(px, y0 + h * 0.16), (px, y1 - h * 0.34)], fill=INK, width=4)
        c.box((px, y0 + h * 0.16, px + w * 0.22, y0 + h * 0.42), fill=col)
        if mark == "crescent":
            c.ellipse((px + w * 0.05, y0 + h * 0.22, px + w * 0.05 + 26,
                       y0 + h * 0.22 + 26), fill=WHITE)
            c.ellipse((px + w * 0.08, y0 + h * 0.22, px + w * 0.08 + 26,
                       y0 + h * 0.22 + 26), fill=col)
            c.burst(px + w * 0.17, y0 + h * 0.28, 8, 4, 5, WHITE)
        else:
            c.line([(px + w * 0.04, y0 + h * 0.36), (px + w * 0.18, y0 + h * 0.36)],
                   fill=WHITE, width=4)
    # the shield where the three meet
    sx, sy = x0 + w * 0.50, y0 + h * 0.55
    c.polygon([(sx - 30, sy - 26), (sx + 30, sy - 26), (sx + 30, sy + 6),
               (sx, sy + 34), (sx - 30, sy + 6)], fill=GOLD)
    c.line([(sx - 16, sy - 2), (sx - 4, sy + 12), (sx + 18, sy - 14)],
           fill=NAVY, width=7)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "ONE FOR ALL", 32, TEAL)


def scene_skater(c, box):
    """A skater mid-spin on the ice. Banner: 114.81."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    gradient(c, box, (214, 232, 242), (168, 200, 224))
    # rink boards and ice
    c.box((x0, y1 - h * 0.30, x1, y1), fill=ICE)
    c.line([(x0, y1 - h * 0.30), (x1, y1 - h * 0.30)], fill=WHITE, width=4)
    # skate trails curving across the ice
    c.line([(x0 + w * 0.10, y1 - h * 0.12), (x0 + w * 0.38, y1 - h * 0.20),
            (x0 + w * 0.60, y1 - h * 0.12)], fill=(140, 175, 200), width=3)
    c.line([(x0 + w * 0.55, y1 - h * 0.08), (x0 + w * 0.80, y1 - h * 0.16),
            (x0 + w * 0.92, y1 - h * 0.10)], fill=(140, 175, 200), width=3)
    # the skater: head, torso leaning, one leg up behind, arms out
    cx, cy = x0 + w * 0.50, y0 + h * 0.42
    c.ellipse((cx - 16, cy - 74, cx + 16, cy - 42), fill=INK)
    c.line([(cx, cy - 42), (cx - 6, cy + 18)], fill=INK, width=12)
    c.line([(cx - 6, cy + 18), (cx - 34, cy + 66)], fill=INK, width=10)
    c.line([(cx - 6, cy + 18), (cx + 30, cy + 30)], fill=INK, width=10)
    c.line([(cx - 2, cy - 30), (cx - 52, cy - 52)], fill=INK, width=8)
    c.line([(cx + 2, cy - 30), (cx + 50, cy - 46)], fill=INK, width=8)
    # spin blur ring around the skater, kept inside the scene
    for r, col in [(44, (255, 255, 255)), (54, (190, 215, 232))]:
        c.d.arc((cx - r, cy - 10 - r, cx + r, cy - 10 + r),
                start=200, end=340, fill=col, width=4)
    # scoreboard corner: a small white card with the mark
    c.box((x0 + w * 0.68, y0 + h * 0.06, x0 + w * 0.94, y0 + h * 0.20),
          fill=WHITE, outline=MIST, width=1, radius=6)
    c.centred(x0 + w * 0.81, y0 + h * 0.09, "WR", font(SANS, 18), RED)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "114.81", 36, TEAL)


# ---------------------------------------------------------------- layout

class Panel:
    """One story: a scene on top, a headline and one line below it."""

    def __init__(self, scene, headline, sub, head_size, sub_size):
        self.scene = scene
        self.headline = headline
        self.sub = sub
        self.head_size = head_size
        self.sub_size = sub_size

    def draw(self, c, box):
        x0, y0, x1, y1 = box
        w = x1 - x0
        c.box(box, fill=CARD, outline=MIST, width=1, radius=10)
        # Measure the text block first, then size the scene to fit:
        # nothing may spill past the card's bottom edge.
        hf = font(SERIF, self.head_size)
        sf = font(SANS_R, self.sub_size)
        head_lines = c.wrap(self.headline, hf, w - 28)
        sub_lines = c.wrap(self.sub, sf, w - 28)
        text_h = (len(head_lines) * (self.head_size + 4)
                  + len(sub_lines) * (self.sub_size + 4) + 14)
        scene_h = (y1 - y0) - text_h - 12
        self.scene(c, (x0 + 6, y0 + 6, x1 - 6, y0 + 6 + scene_h))
        ty = y0 + 6 + scene_h + 10
        for i, ln in enumerate(head_lines):
            c.text((x0 + 14, ty + i * (self.head_size + 4)), ln, hf, INK)
        sy = ty + len(head_lines) * (self.head_size + 4) + 2
        for i, ln in enumerate(sub_lines):
            c.text((x0 + 14, sy + i * (self.sub_size + 4)), ln, sf, GREY)


def masthead(c):
    c.box((EDGE, EDGE, PAGE - EDGE, 118), fill=NAVY, radius=10)
    c.centred(PAGE / 2, 34, "THE WORLD TODAY", font(SERIF, 44), WHITE)
    c.line([(EDGE + 30, 92), (PAGE - EDGE - 30, 92)], fill=GOLD, width=3)
    c.centred(PAGE / 2, 96, "27 NOVEMBER 2026  ·  FRIDAY  ·  6 STORIES",
              font(SANS, 17), PALE)


def footer(c):
    c.centred(PAGE / 2, 984, "ALL EVENTS 27 NOVEMBER 2026  ·  SIX STORIES, ONE DAY",
              font(SANS, 14), GREY)


def build():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    c = Canvas(img)
    masthead(c)
    stories = [
        Panel(scene_norse, "NORSE ATLANTIC FILES FOR BANKRUPTCY",
              "All flights cancelled; 12 Boeing 787s grounded", 34, 16),
        Panel(scene_nz, "NEW ZEALAND DEADLOCKED",
              "Coalition 1 seat short; newcomer holds balance", 26, 15),
        Panel(scene_canary, "14 DEAD OFF CANARY ISLANDS",
              "Migrant boat rescued south of El Hierro", 26, 15),
        Panel(scene_gavel, "EX-GUANGXI CHIEF SENTENCED",
              "Death with two-year reprieve for bribes", 22, 13),
        Panel(scene_pact, "TURKEY SEALS MECCA PACT",
              "Defence deal with Pakistan and Saudi Arabia", 22, 13),
        Panel(scene_skater, "MALININ BREAKS WORLD RECORD",
              "Short-program mark falls at NHK Trophy", 22, 13),
    ]
    # hero across the top, two wides, three narrows
    stories[0].draw(c, (EDGE, 132, PAGE - EDGE, 470))
    stories[1].draw(c, (EDGE, 484, 506, 700))
    stories[2].draw(c, (518, 484, PAGE - EDGE, 700))
    stories[3].draw(c, (EDGE, 714, 342, 970))
    stories[4].draw(c, (354, 714, 670, 970))
    stories[5].draw(c, (682, 714, PAGE - EDGE, 970))
    footer(c)
    return img


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    build().save(out / "entry.png", format="PNG")


if __name__ == "__main__":
    main()

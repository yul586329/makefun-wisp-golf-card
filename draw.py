#!/usr/bin/env python3
"""Draw the Wisp Open golf card (1200x800) with Pillow, supersampled 2x."""
from PIL import Image, ImageDraw, ImageFont

S = 2
W, H = 1200 * S, 800 * S
CREAM = (250, 246, 231); GREEN = (18, 77, 52); DARK = (24, 38, 32)
GOLD = (201, 162, 39); RED = (178, 44, 36); LINE = (205, 196, 168)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

HOLES = [  # (number, name, bytes, par)
    (1, "Add what you can", 102, 170), (2, "Fizz by the rules", 183, 234),
    (3, "Letter count", 179, 227), (4, "Look and say", 187, 250),
    (5, "Roman sum", 348, 406), (6, "Number spiral", 372, 238),
    (7, "Game of life", 396, 511), (8, "Prime factors", 226, 315),
    (9, "The way out", 488, 596), (10, "The calculator", 422, 593),
]

def f(path, size): return ImageFont.truetype(path, size * S)
def text(d, xy, s, font, fill, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=font, fill=fill, anchor=anchor)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
# border + header band
d.rounded_rectangle([18*S, 18*S, W-18*S, H-18*S], 26*S, outline=GREEN, width=5*S)
d.rounded_rectangle([18*S, 18*S, W-18*S, 150*S], 26*S, fill=GREEN)
d.rectangle([18*S, 110*S, W-18*S, 150*S], fill=GREEN)
# flag motif
fx, fy = 108, 42
d.line([fx*S, fy*S, fx*S, (fy+86)*S], fill=CREAM, width=5*S)
d.polygon([(fx*S, fy*S), ((fx+58)*S, (fy+17)*S), (fx*S, (fy+34)*S)], fill=RED)
d.ellipse([(fx-26)*S, (fy+84)*S, (fx+30)*S, (fy+98)*S], fill=GOLD)
text(d, (200, 38), "THE WISP OPEN", f(SERIF, 52), CREAM)
text(d, (202, 102), "official golf card  ·  ten holes, shortest program wins", f(SANS, 21), (196, 220, 200))
text(d, (1148, 44), "Porchlight", f(SERIF, 40), CREAM, "ra")
text(d, (1148, 94), "Muse", f(SERIF, 40), GOLD, "ra")

# column heads
y = 176
for x, s, a in [(70, "HOLE", "la"), (620, "BYTES", "ma"), (760, "PAR", "ma"), (860, "VS PAR", "la")]:
    text(d, (x, y), s, f(SANSB, 19), GREEN, a)
d.line([60*S, (y+34)*S, 1140*S, (y+34)*S], fill=GREEN, width=3*S)

row_y = y + 52
for i, (num, name, byts, par) in enumerate(HOLES):
    yy = row_y + i * 44
    if i % 2 == 0:
        d.rectangle([52*S, (yy-6)*S, 1148*S, (yy+36)*S], fill=(243, 238, 218))
    # hole number disc
    d.ellipse([66*S, yy*S, 102*S, (yy+36)*S], fill=GREEN)
    text(d, (84, yy+18), str(num), f(SANSB, 19), CREAM, "mm")
    text(d, (122, yy+3), name, f(SANS, 25), DARK)
    text(d, (620, yy+2), str(byts), f(MONO, 27), DARK, "ma")
    text(d, (760, yy+2), str(par), f(MONO, 25), (120, 118, 100), "ma")
    # bar: bytes vs par (scale 0..650 -> 0..250px), par tick
    bx, bw = 860, 250
    d.rounded_rectangle([bx*S, (yy+8)*S, (bx+bw)*S, (yy+28)*S], 9*S, fill=(228, 222, 198))
    fillw = max(14, int(bw * byts / 650))
    d.rounded_rectangle([bx*S, (yy+8)*S, (bx+fillw)*S, (yy+28)*S], 9*S,
                        fill=GREEN if byts <= par else RED)
    tick = bx + int(bw * par / 650)
    d.line([tick*S, (yy+3)*S, tick*S, (yy+33)*S], fill=DARK, width=3*S)

fy2 = row_y + 10 * 44 + 14
d.line([60*S, fy2*S, 1140*S, fy2*S], fill=GREEN, width=3*S)
text(d, (70, fy2+16), "TOTAL", f(SANSB, 24), GREEN)
text(d, (620, fy2+10), "2,903", f(MONO, 36), DARK, "ma")
text(d, (760, fy2+14), "3,540", f(MONO, 28), (120, 118, 100), "ma")
text(d, (860, fy2+14), "637 under par", f(SANSB, 26), GREEN)
text(d, (1148, 756), "10 / 10 holes solved", f(SANS, 19), (120, 118, 100), "ra")

img = img.resize((1200, 800), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)

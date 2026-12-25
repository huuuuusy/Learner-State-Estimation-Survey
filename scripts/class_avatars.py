#!/usr/bin/env python3
"""A teacher and six students as flat circular busts, drawn for the animations of scripts/scenes.py. The teacher alone
has a navy disc, silver hair, glasses and a jacket with a tie; each student has an avatar of their own.

    python3 scripts/class_avatars.py OUT.png     # contact sheet at several sizes, for checking
"""
from PIL import Image, ImageDraw

K = 4                                  # every shape is written on a 240-unit grid and drawn at 240 * K
SKIN, FEATURE, BLUSH = (243, 220, 198), (58, 66, 86), (240, 196, 176)
BLACK, BROWN, CHEST, SILVER = (38, 42, 56), (74, 54, 44), (122, 78, 44), (176, 182, 194)
NAVY, WHITE, DROP = (22, 33, 61), (255, 255, 255), (90, 150, 220)
# who: disc, shirt, hair, hair shape, glasses, mouth. "shirt" is also the student's colour wherever a seat is too small for a face.
PEOPLE = {
    "T01": dict(disc=NAVY, shirt=(70, 92, 140), hair=SILVER, style="neat", glasses="square", mouth="smile"),
    "S01": dict(disc=(222, 232, 247), shirt=(31, 79, 163), hair=BLACK, style="long", glasses=None, mouth="wave"),      # Wang Fang
    "S05": dict(disc=(250, 234, 204), shirt=(169, 98, 0), hair=BROWN, style="spiky", glasses=None, mouth="open"),      # Zhang Jie
    "S09": dict(disc=(248, 225, 228), shirt=(186, 52, 78), hair=BLACK, style="bun", glasses=None, mouth="smile"),      # Zhang Yan
    "S12": dict(disc=(219, 238, 232), shirt=(44, 122, 108), hair=BLACK, style="side", glasses="round", mouth="smile"), # Li Wei
    "S16": dict(disc=(236, 229, 245), shirt=(104, 80, 156), hair=CHEST, style="pigtails", glasses=None, mouth="smile"),# Liu Li
    "S20": dict(disc=(228, 231, 238), shirt=(70, 80, 105), hair=CHEST, style="tousled", glasses=None, mouth="smile"),  # Zhang Tao
}
COLOUR = {k: v["shirt"] for k, v in PEOPLE.items()}
PALETTE = [SKIN, FEATURE, BLUSH, BLACK, BROWN, CHEST, SILVER, DROP] + [c for v in PEOPLE.values() for c in (v["disc"], v["shirt"])]

def _bez(p0, c1, c2, p1, n=16):
    return [((1-t)**3*p0[0] + 3*(1-t)**2*t*c1[0] + 3*(1-t)*t**2*c2[0] + t**3*p1[0],
             (1-t)**3*p0[1] + 3*(1-t)**2*t*c1[1] + 3*(1-t)*t**2*c2[1] + t**3*p1[1]) for t in [i / n for i in range(n + 1)]]

def _draw(who, drop):
    p = PEOPLE[who]; hair, style = p["hair"], p["style"]
    im = Image.new("RGBA", (240 * K, 240 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    Sc = lambda *a: tuple(v * K for v in a)
    P = lambda pts: [(x * K, y * K) for x, y in pts]
    d.ellipse(Sc(0, 0, 240, 240), fill=p["disc"])
    # hair behind the head
    if style == "long":
        d.rounded_rectangle(Sc(50, 46, 190, 206), radius=58 * K, fill=hair)
    if style == "bun":
        d.ellipse(Sc(92, 8, 148, 62), fill=hair)
    if style == "pigtails":
        for x in (40, 200):
            d.ellipse(Sc(x - 24, 106, x + 24, 172), fill=hair)
    # shoulders, neck
    d.ellipse(Sc(38, 182, 202, 330), fill=p["shirt"])
    d.rounded_rectangle(Sc(100, 156, 140, 200), radius=14 * K, fill=SKIN)
    d.pieslice(Sc(98, 170, 142, 214), 0, 180, fill=SKIN)
    if who == "T01":                   # an open jacket, white shirt, tie
        d.polygon(P([(92, 190), (148, 190), (120, 240)]), fill=WHITE)
        d.polygon(P([(113, 198), (127, 198), (124, 212), (129, 240), (111, 240), (116, 212)]), fill=(200, 16, 46))
        d.polygon(P([(100, 182), (92, 190), (106, 214), (118, 196)]), fill=WHITE)
        d.polygon(P([(140, 182), (148, 190), (134, 214), (122, 196)]), fill=WHITE)
    # head, ears
    for x in (66, 174):
        d.ellipse(Sc(x - 11, 106, x + 11, 132), fill=SKIN)
    d.ellipse(Sc(66, 56, 174, 172), fill=SKIN)
    # hair in front
    if style == "long":                # straight fringe
        d.chord(Sc(60, 42, 180, 158), 200, 340, fill=hair)
        d.polygon(P([(62, 80), (76, 80), (72, 150), (58, 150)]), fill=hair)
        d.polygon(P([(178, 80), (164, 80), (168, 150), (182, 150)]), fill=hair)
    elif style == "spiky":
        d.chord(Sc(62, 50, 178, 150), 180, 360, fill=hair)
        d.polygon(P([(64, 100), (56, 66), (78, 72), (76, 42), (102, 58), (114, 30), (134, 56), (160, 38), (162, 70), (186, 66), (176, 100)]), fill=hair)
        d.polygon(P([(64, 98), (84, 84), (104, 94), (124, 82), (146, 94), (164, 84), (176, 98), (176, 76), (64, 76)]), fill=hair)
    elif style == "bun":               # parted in the middle, pulled up
        d.polygon(P(_bez((62, 118), (58, 30), (120, 34), (120, 64)) + _bez((120, 64), (120, 34), (182, 30), (178, 118))[1:]
                    + _bez((178, 118), (170, 80), (144, 72), (120, 64))[1:] + _bez((120, 64), (96, 72), (70, 80), (62, 118))[1:]), fill=hair)
    elif style == "pigtails":
        d.polygon(P(_bez((60, 126), (54, 26), (186, 26), (180, 126)) + _bez((180, 126), (172, 86), (146, 80), (120, 66))[1:]
                    + _bez((120, 66), (94, 80), (68, 86), (60, 126))[1:]), fill=hair)
        for x in (58, 182):            # hair ties
            d.ellipse(Sc(x - 7, 112, x + 7, 126), fill=p["shirt"])
    elif style == "side":              # side parting, swept across
        d.polygon(P(_bez((62, 112), (52, 34), (140, 30), (178, 66)) + _bez((178, 66), (186, 84), (182, 100), (178, 112))[1:]
                    + _bez((178, 112), (170, 92), (150, 84), (88, 88))[1:] + _bez((88, 88), (78, 92), (68, 100), (62, 112))[1:]), fill=hair)
    elif style == "tousled":           # a soft, uneven fringe
        d.chord(Sc(60, 42, 180, 150), 180, 360, fill=hair)
        for x, y, r in ((74, 92, 18), (100, 84, 21), (128, 80, 22), (154, 86, 20), (172, 96, 13), (88, 62, 22), (120, 52, 26), (152, 62, 22)):
            d.ellipse(Sc(x - r, y - r, x + r, y + r), fill=hair)
    elif style == "neat":              # short, a clean adult side parting
        d.polygon(P(_bez((64, 104), (58, 40), (150, 34), (176, 104)) + _bez((176, 104), (168, 84), (150, 78), (134, 76))[1:]
                    + _bez((134, 76), (104, 80), (76, 80), (64, 104))[1:]), fill=hair)
    # face
    for x in (84, 156):
        if p["mouth"] != "wave": d.ellipse(Sc(x - 11, 130, x + 11, 142), fill=BLUSH)
    for x in (96, 144):
        d.ellipse(Sc(x - 6.5, 104, x + 6.5, 119), fill=FEATURE)
    if p["glasses"] == "square":
        for x in (96, 144):
            d.rounded_rectangle(Sc(x - 20, 96, x + 20, 126), radius=8 * K, outline=WHITE if who != "T01" else FEATURE, width=4 * K)
        d.line(Sc(116, 106, 124, 106), fill=FEATURE, width=4 * K)
    if p["glasses"] == "round":
        for x in (96, 144):
            d.ellipse(Sc(x - 21, 90, x + 21, 132), outline=FEATURE, width=4 * K)
        d.line(Sc(117, 108, 123, 108), fill=FEATURE, width=4 * K)
    m = p["mouth"]
    if m == "smile":
        d.arc(Sc(100, 112, 140, 148), 25, 155, fill=FEATURE, width=5 * K)
    elif m == "open":
        d.chord(Sc(94, 118, 146, 158), 5, 175, fill=FEATURE)
        d.chord(Sc(98, 122, 142, 146), 8, 172, fill=WHITE)
    elif m == "wave":                  # a wavering mouth, brows up in the middle
        pts = [(98 + 6 * i, 144 + (3.2 if i % 2 else -3.2)) for i in range(8)]
        d.line(P(pts), fill=FEATURE, width=5 * K, joint="curve")
        d.line(Sc(84, 100, 106, 91), fill=FEATURE, width=5 * K)
        d.line(Sc(156, 100, 134, 91), fill=FEATURE, width=5 * K)
    if drop:                           # a drop of sweat
        d.polygon(P([(190, 66), (178, 94), (202, 94)]), fill=DROP)
        d.ellipse(Sc(178, 84, 202, 108), fill=DROP)
    # keep everything inside the disc
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).ellipse((0, 0, im.size[0] - 1, im.size[1] - 1), fill=255)
    im.putalpha(Image.composite(im.getchannel("A"), Image.new("L", im.size, 0), mask))
    return im

_CACHE = {}
def avatar(who, px, drop=False):
    """The avatar as an RGBA image, px pixels across."""
    key = (who, drop)
    if key not in _CACHE: _CACHE[key] = _draw(who, drop)
    return _CACHE[key].resize((px, px), Image.LANCZOS)

def paste(im, who, cx, cy, r, ss=2, ring=None, ring_w=3, drop=False):
    """Put the avatar on a supersampled canvas. (cx, cy, r, ring_w) are in drawing units, multiplied by ss here."""
    if ring:
        q = (r + ring_w) * ss
        ImageDraw.Draw(im).ellipse((cx * ss - q, cy * ss - q, cx * ss + q, cy * ss + q), fill=ring)
    px = int(round(2 * r * ss)); a = avatar(who, px, drop)
    x, y = int(round(cx * ss - px / 2)), int(round(cy * ss - px / 2))
    im.paste(a, (x, y), a)

if __name__ == "__main__":
    import sys
    sizes = (160, 100, 60, 48, 28, 20)
    sheet = Image.new("RGB", (7 * 170, sum(s + 12 for s in sizes)), WHITE)
    y = 6
    for s in sizes:
        for i, w in enumerate(PEOPLE):
            a = avatar(w, s, drop=(w == "S01")); sheet.paste(a, (i * 170 + 5, y), a)
        y += s + 12
    sheet.save(sys.argv[1])

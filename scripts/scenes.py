"""Three short scenes for the repository pages, drawn like the EduVerse animations: the class avatars, flat icons,
navy and amber on a white ground, almost no words. What each scene means is written under it on the page, not inside it.

    python3 scripts/scenes.py            # figures/gif/estimate.gif, loop.gif, hint.gif
    STILL=1 python3 scripts/scenes.py    # a few PNG frames to figures/gif/stills/ for checking

estimate  a learner's state cannot be seen; the system reads answers, makes an estimate, and people read the estimate
loop      what the system does next (pick an item, give a hint, teach) decides what it observes next
hint      a correct answer after a hint and a wrong answer reach a model as the same record (Figure 2c)
Needs Pillow, ffmpeg, and TeX Live's Source Sans 3 and Font Awesome 7. Each GIF opens on its finished frame.
"""
import os, subprocess, sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import class_avatars as av  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/gif"
W, H, SS, FPS = 1200, 600, 2, 15
TEX = Path("/usr/local/texlive/2026/texmf-dist/fonts/opentype")
SANS = str(TEX / "adobe/sourcesans/SourceSans3-{}.otf")
FA = str(TEX / "public/fontawesome7/FontAwesome7Free-Solid-900.otf")
C = dict(ink=(22, 33, 61), ink2=(70, 80, 105), mute=(138, 145, 163), rule=(221, 225, 234), page=(255, 255, 255),
         floor=(247, 247, 250), warm=(251, 247, 238), navy=(22, 33, 61), amber=(169, 98, 0), amber2=(224, 190, 128),
         tint=(240, 244, 250))
ROBOT, CHECK, CROSS, BULB, BOOK, FILTER, QUESTION, EYE = 0xf544, 0xf00c, 0xf00d, 0xf0eb, 0xf518, 0xf0b0, 0xf128, 0xf06e


def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def ramp(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)


def mix(c1, c2, t):
    return tuple(int(round(a + (b - a) * t)) for a, b in zip(c1, c2))


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


class Frame:
    """One supersampled frame; every call takes 1x coordinates and an opacity a against the page."""

    def __init__(self):
        self.im = Image.new("RGBA", (W * SS, H * SS), C["page"] + (255,))
        self.d = ImageDraw.Draw(self.im)

    def c(self, col, a):
        return mix(C["page"], col, a)

    def box(self, x0, y0, x1, y1, fill, a=1.0, edge=None, r=14, w=2):
        if a > 0.01:
            self.d.rounded_rectangle((x0 * SS, y0 * SS, x1 * SS, y1 * SS), r * SS, fill=self.c(fill, a),
                                     outline=self.c(edge, a) if edge else None, width=w * SS)

    def dot(self, x, y, r, fill, a=1.0, edge=None, w=2):
        if a > 0.01:
            self.d.ellipse(((x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS), fill=self.c(fill, a) if fill else None,
                           outline=self.c(edge, a) if edge else None, width=w * SS)

    def line(self, pts, col, a=1.0, w=2, dash=0):
        if a <= 0.01:
            return
        if not dash:
            self.d.line([(x * SS, y * SS) for x, y in pts], fill=self.c(col, a), width=int(w * SS), joint="curve"); return
        (x0, y0), (x1, y1) = pts; n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 / dash))
        for k in range(0, n, 2):
            self.line([lerp((x0, y0), (x1, y1), k / n), lerp((x0, y0), (x1, y1), min(1, (k + 1) / n))], col, a, w)

    def icon(self, x, y, size, code, col, a=1.0):
        if a > 0.01:
            f = ImageFont.truetype(FA, int(size * SS)); ch = chr(code)
            l, t, r, b = self.d.textbbox((0, 0), ch, font=f)
            self.d.text((x * SS - (l + r) / 2, y * SS - (t + b) / 2), ch, fill=self.c(col, a), font=f)

    def text(self, x, y, s, size=20, col=C["mute"], a=1.0, weight="Regular", anchor="mm"):
        if a > 0.01:
            self.d.text((x * SS, y * SS), s, fill=self.c(col, a), font=ImageFont.truetype(SANS.format(weight), int(size * SS)), anchor=anchor)

    def person(self, who, x, y, r, a=1.0):
        if a > 0.01:
            px = int(2 * r * SS); img = av.avatar(who, px)
            if a < 0.999:
                img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * a)))
            self.im.alpha_composite(img, (int(x * SS - px / 2), int(y * SS - px / 2)))

    def card(self, x, y, code, col, a=1.0, s=56, badge=None, edge=None):
        self.box(x - s / 2, y - s / 2, x + s / 2, y + s / 2, C["page"], a, edge or C["rule"], r=12)
        self.icon(x, y, s * .42, code, col, a)
        if badge:
            self.dot(x + s / 2 - 4, y - s / 2 + 4, 13, C["page"], a, C["rule"]); self.icon(x + s / 2 - 4, y - s / 2 + 4, 13, badge, C["amber"], a)

    def done(self):
        return self.im.convert("RGB").resize((W, H), Image.LANCZOS)


PANELS = {"estimate": (24, 96, 1176, 530), "loop": (24, 50, 1176, 590), "hint": (24, 40, 1176, 520)}


def panel(f, name):
    """White ground, no tinted panel; PANELS only sets the crop."""


def encode(name, scene, seconds, still_at=(0.3, 0.6, 0.9)):
    n = int(seconds * FPS)
    x0, y0, x1, y1 = PANELS[name]
    w, h = 1200, int(round(1200 * (y1 - y0) / (x1 - x0))) // 2 * 2
    raw = scene
    scene = lambda t: raw(t).crop((x0, y0, x1, y1)).resize((w, h), Image.LANCZOS)  # noqa: E731
    times = [seconds] * int(1.6 * FPS) + [i / FPS for i in range(n + 1)] + [seconds] * int(2.4 * FPS)  # finished frame first
    if os.environ.get("STILL"):
        (OUT / "stills").mkdir(parents=True, exist_ok=True)
        for f in still_at + (1.0,):
            scene(seconds * f).save(OUT / "stills" / f"{name}-{int(f * 100):03d}.png")
        return
    gif = OUT / f"{name}.gif"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
                          "-r", str(FPS), "-i", "-", "-filter_complex",
                          "split[a][b];[a]palettegen=max_colors=128:stats_mode=full[p];[b][p]paletteuse=dither=none",
                          "-loop", "0", str(gif)], stdin=subprocess.PIPE)
    for t in times:
        p.stdin.write(scene(t).tobytes())
    p.stdin.close(); p.wait()
    print(f"{gif.name}: {gif.stat().st_size / 1e6:.2f} MB")


def thought(f, x, y, dots, a, hidden=True):
    """A thought bubble holding the learner's state as three skill dots; dashed when it cannot be seen."""
    f.dot(x - 70, y + 62, 6, C["page"], a, C["rule"]); f.dot(x - 52, y + 44, 9, C["page"], a, C["rule"])
    f.box(x - 40, y - 34, x + 100, y + 34, C["warm"], a, C["amber2"] if not hidden else C["rule"], r=30)
    for i, fill in enumerate(dots):
        f.dot(x - 10 + i * 40, y, 11, fill, a, None if fill != C["page"] else C["ink2"], 2)


def estimate_scene(t):
    f = Frame()
    panel(f, "estimate")
    a = ramp(t, 0, .5)
    f.person("S16", 150, 330, 74, a)
    thought(f, 250, 170, [C["amber"], C["page"], C["amber"]], ramp(t, .4, 1.0))
    f.text(150, 430, "learner", 20, a=a)
    # answers travel to the system and line up as its record
    answers = [CHECK, CROSS, CHECK, CHECK]
    for i, code in enumerate(answers):
        t0 = 1.0 + i * .55; u = ramp(t, t0, t0 + .7)
        if t >= t0:
            x, y = lerp((250, 330), (440 + i * 66, 470), u)
            f.card(x, y, code, C["amber"] if code == CHECK else C["navy"], min(1, (t - t0) * 4))
    # the system reads the record and makes an estimate
    ra = ramp(t, 3.2, 3.7)
    f.dot(560, 300, 66, C["page"], ra, C["rule"]); f.icon(560, 298, 62, ROBOT, C["navy"], ra)
    f.text(560, 400, "learner model", 20, a=ra)
    for i, level in enumerate((.85, .25, .7)):
        y = 250 + i * 46; fa = ramp(t, 4.0 + i * .2, 4.3 + i * .2)
        f.box(700, y - 9, 900, y + 9, C["page"], fa, C["rule"], r=9)
        u = ramp(t, 4.2 + i * .2, 5.0 + i * .2)
        if u > 0:
            f.box(700, y - 9, 700 + 200 * level * u, y + 9, C["amber"], fa, r=9)
    f.text(800, 400, "estimate", 20, a=ramp(t, 4.0, 4.4))
    f.line([(640, 300), (684, 300)], C["ink2"], ramp(t, 3.8, 4.1), 2)
    # people read the estimate
    pa = ramp(t, 5.4, 6.0)
    f.person("T01", 1060, 250, 56, pa); f.person("S16", 1060, 400, 44, pa)
    for y in (250, 400):
        f.line([(912, 296), (996, y)], C["mute"], pa, 2, dash=8)
    f.icon(1125, 205, 22, EYE, C["ink2"], pa); f.icon(1112, 368, 18, EYE, C["ink2"], pa)
    f.text(1060, 325, "teacher", 20, a=pa); f.text(1060, 462, "learner", 20, a=pa)
    return f.done()


def loop_scene(t):
    f = Frame()
    panel(f, "loop")
    f.dot(220, 250, 70, C["page"], 1.0, C["rule"]); f.icon(220, 248, 64, ROBOT, C["navy"])
    f.person("S20", 960, 260, 74)
    f.line([(300, 250), (870, 250)], C["rule"], 1.0, 2, dash=10)  # the channel between system and learner
    taught = ramp(t, 6.4, 7.0)
    thought(f, 1060, 110, [C["amber"], mix(C["page"], C["amber"], taught), C["navy"]], 1.0)
    # the record of what the system observed, filled one step at a time
    for i in range(3):
        f.box(470 + i * 100, 450, 550 + i * 100, 530, C["page"], 1.0, C["rule"], r=12)
        f.text(510 + i * 100, 560, str(i + 1), 18)
    beats = [(.4, QUESTION, "picks", None), (2.8, BULB, "helps", BULB), (5.2, BOOK, "teaches", None)]
    for i, (t0, code, tag, badge) in enumerate(beats):
        on = ramp(t, t0, t0 + .4)
        f.box(165, 345 + i * 40 - 15, 275, 345 + i * 40 + 15, C["warm"] if on else C["page"], on, C["amber2"], r=15)
        f.text(220, 345 + i * 40, tag, 19, C["amber"], on, "Semibold")
        go = ramp(t, t0 + .3, t0 + 1.2)
        if 0 < go < 1:  # what the system sends travels to the learner
            x, y = lerp((300, 250), (870, 250), go)
            f.card(x, y, code, C["navy"] if code != BULB else C["amber"])
        back = ramp(t, t0 + 1.4, t0 + 2.1)
        if back > 0:  # the answer that comes back, and where it lands in the record
            x, y = lerp((870, 300), (510 + i * 100, 490), back)
            f.card(x, y, CHECK, C["amber"], min(1, back * 3), s=56, badge=badge)
    return f.done()


def hint_scene(t):
    f = Frame()
    panel(f, "hint")
    f.text(560, 70, "release", 20); f.text(990, 70, "pyKT default", 20, a=ramp(t, 3.4, 3.8))
    for x, name, a in [(515, "correct", 1), (613, "help", 1), (945, "correct", ramp(t, 3.4, 3.8)), (1043, "help", ramp(t, 3.4, 3.8))]:
        f.text(x, 128, name, 18, C["mute"], a)
    rows = [("S16", 190, [BULB, CHECK]), ("S20", 420, [CROSS])]
    for k, (who, y, acts) in enumerate(rows):
        f.person(who, 120, y, 62)
        for j, code in enumerate(acts):
            ca = ramp(t, .3 + k * .6 + j * .5, .7 + k * .6 + j * .5)
            x = 230 + j * 90
            f.card(x, y, code, C["amber"] if code != CROSS else C["navy"], ca)
            if j:
                f.line([(x - 70, y), (x - 32, y)], C["ink2"], ca, 2)
        # what the release keeps: correct, and the help field
        ra = ramp(t, 1.8 + k * .3, 2.3 + k * .3)
        f.box(470, y - 32, 560, y + 32, C["page"], ra, C["rule"], r=10); f.text(515, y, "0", 30, C["ink"], ra, "Semibold")
        f.box(568, y - 32, 658, y + 32, C["warm"] if k == 0 else C["page"], ra, C["rule"], r=10)
        f.text(613, y, "1" if k == 0 else "0", 30, C["amber"] if k == 0 else C["mute"], ra, "Semibold")
        # the default keeps only "correct": the help field is gone, and the two rows are alike
        da = ramp(t, 3.4 + k * .2, 4.0 + k * .2)
        f.line([(670, y), (850, y)], C["mute"], da, 2, dash=7)
        f.box(900, y - 32, 990, y + 32, C["page"], da, C["amber"] if t > 4.8 else C["rule"], r=10, w=3 if t > 4.8 else 2)
        f.text(945, y, "0", 30, C["ink"], da, "Semibold")
        f.box(998, y - 32, 1088, y + 32, C["page"], da * .5, C["rule"], r=10); f.text(1043, y, "–", 28, C["rule"], da)
    f.icon(760, 305, 40, FILTER, C["ink2"], ramp(t, 3.2, 3.6))
    eq = ramp(t, 4.8, 5.3)
    f.text(945, 305, "=", 44, C["amber"], eq, "Bold")
    return f.done()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    encode("estimate", estimate_scene, 7.0)
    encode("loop", loop_scene, 8.0)
    encode("hint", hint_scene, 6.0)


if __name__ == "__main__":
    main()

"""'Toy miniature / diorama' look for Bigger Than You Think (2026-11-29 style test, see records/bigger_theme.csv).
Same drawings as the blueprint look, but every outline shape becomes a chunky painted toy block: darker side extrusion,
soft table shadow, pastel colours, cream sky backdrop and a felt base board."""
import random
from PIL import Image, ImageDraw, ImageFilter

PALETTE = dict(BG=(250, 238, 218), BG2=(255, 250, 240), GRID=(238, 218, 190), LINE=(64, 46, 38), DIM=(196, 168, 140),
               CYAN=(0, 146, 156), YEL=(255, 140, 44), RED=(222, 70, 70))
TOYS = [(108, 170, 230), (244, 120, 110), (120, 196, 128), (250, 196, 80), (176, 140, 222), (90, 196, 200), (245, 160, 190)]


def dark(c, k=0.68): return tuple(int(v * k) for v in c[:3])
def light(c, k=0.35): return tuple(int(v + (255 - v) * k) for v in c[:3])


def background(w, h):
    img = Image.new('RGB', (w, h), PALETTE['BG']); px = ImageDraw.Draw(img)
    top, bot = (196, 226, 246), PALETTE['BG']
    for y in range(h):
        t = min(1.0, y / (h * 0.62)); px.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    clouds = Image.new('RGBA', (w, h), (255, 255, 255, 0)); cd = ImageDraw.Draw(clouds); r = random.Random(w * 7 + h)
    for _ in range(6):
        cx, cy, s = r.randint(0, w), r.randint(int(h * 0.04), int(h * 0.42)), r.randint(60, 130)
        for k in range(4): cd.ellipse([cx + k * s * 0.55 - s, cy - s * 0.45 + (k % 2) * s * 0.18, cx + k * s * 0.55, cy + s * 0.35], fill=(255, 255, 255, 150))
    clouds = clouds.filter(ImageFilter.GaussianBlur(10))
    img.paste(clouds, (0, 0), clouds)
    return img


def _shift(xy, dx, dy):
    if isinstance(xy, (list, tuple)) and xy and isinstance(xy[0], (list, tuple)): return [(p[0] + dx, p[1] + dy) for p in xy]
    if isinstance(xy, (list, tuple)) and len(xy) == 4: return [xy[0] + dx, xy[1] + dy, xy[2] + dx, xy[3] + dy]
    return xy


class ToyDraw:
    """Wraps ImageDraw: outline-only primitives become filled toy blocks with an extruded darker side."""
    def __init__(self, d, col, ext):
        self.d, self.col, self.ext = d, col, ext

    def _block(self, fn, xy, **kw):
        kw.pop('outline', None); w = max(3, int(kw.pop('width', 4) * 0.8)); e = self.ext
        try:
            getattr(self.d, fn)(_shift(xy, e, -e * 0.6), fill=dark(self.col, 0.62), **kw)     # side / depth
            getattr(self.d, fn)(_shift(xy, -max(2, e * 0.35), 0), fill=light(self.col, 0.55), **kw)   # lit rim
            getattr(self.d, fn)(xy, fill=self.col, outline=dark(self.col, 0.5), width=w, **kw)
        except (ValueError, TypeError):
            getattr(self.d, fn)(xy, outline=dark(self.col, 0.5), width=w, **kw)

    def polygon(self, xy, **kw): self._block('polygon', xy, **kw)
    def rectangle(self, xy, **kw): self._block('rectangle', xy, **kw)
    def ellipse(self, xy, **kw): self._block('ellipse', xy, **kw)
    def rounded_rectangle(self, xy, **kw): self._block('rounded_rectangle', xy, **kw)

    def line(self, xy, fill=None, width=2, **kw):
        c = self.col if width >= 3 else light(self.col, 0.55)
        self.d.line(xy, fill=dark(c, 0.6), width=max(width + 4, 4), joint='curve')
        self.d.line(xy, fill=c, width=max(width + 1, 2), joint='curve')

    def arc(self, xy, start, end, fill=None, width=2, **kw):
        self.d.arc(_shift(xy, self.ext, -self.ext * 0.6), start, end, fill=dark(self.col, 0.62), width=width + 4)
        self.d.arc(xy, start, end, fill=self.col, width=width + 3)

    def __getattr__(self, k): return getattr(self.d, k)


def colour_for(kind, x, marked, yel):
    if marked: return yel
    return TOYS[(sum(map(ord, kind)) + int(x // 97)) % len(TOYS)]


def table_shadow(d, x, gy, w):
    sw = max(10, w * 0.5 + 8); sh = max(5, min(26, w * 0.09))
    d.ellipse([x - sw, gy - sh * 0.4, x + sw, gy + sh], fill=(214, 190, 160))


def base_board(d, x0, x1, gy):
    d.rounded_rectangle([x0 - 46, gy - 2, x1 + 46, gy + 30], radius=14, fill=(112, 176, 104), outline=(78, 132, 72), width=3)
    d.line([(x0 - 30, gy + 6), (x1 + 30, gy + 6)], fill=(146, 204, 136), width=3)

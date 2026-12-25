# Makes Source/assets/panel.jpg and nodes.png (top row lit, bottom row unlit) from the engraved SpaceWheel drawing of the Umberfield brand set.
#   python3 art/make-panel.py umberfield-engraved/panel-spacewheel.png
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
src = Image.open(sys.argv[1]).convert('RGB')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Source', 'assets')
W, H = 2160, 1600                      # twice the window
INK, LIGHT, YELLOW = np.array([33., 36, 42]), np.array([214., 215, 208]), np.array([245., 193, 82])

# the paper: the drawing's grey, with a fine woven grain
rng = np.random.default_rng(1936)
def noise(w, h, k):
    n = Image.fromarray((rng.random((h // k + 2, w // k + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)
    return np.asarray(n, dtype='float32') / 255 - .5
grain = noise(W, H, 2) * 7 + noise(W, H, 5) * 5 + noise(W, H, 90) * 6 + noise(W // 6 + 1, H, 2).repeat(6, 1)[:H, :W] * 5
base = np.array([187., 192, 191]) + grain[..., None]
panel = Image.fromarray(np.clip(base, 0, 255).astype('uint8'))

def ink_on(crop, pos, scale, lit=False, white=195.):
    """prints a piece of the drawing on the paper: only what is darker than its own paper"""
    c = crop.resize((round(crop.width * scale), round(crop.height * scale)), Image.LANCZOS)
    a = np.asarray(c, dtype='float32').mean(2)
    m = np.clip((white - 18 - a) / (white - 18 - 40), 0, 1)
    panel.paste(Image.fromarray(np.broadcast_to(INK, a.shape + (3,)).astype('uint8').copy()), pos, Image.fromarray((m * 255).astype('uint8')))

# frame, cut in nine: corners with their screws, edges stretched between them
S, C, k = 0.5, 160, 80
def piece(box, size): return src.crop(box).resize(size, Image.LANCZOS)
def frame(img, pos):
    a = np.asarray(img, dtype='float32').mean(2); m = np.clip((172 - a) / 130, 0, 1)
    panel.paste(Image.fromarray(np.broadcast_to(INK, a.shape + (3,)).astype('uint8').copy()), pos, Image.fromarray((m * 255).astype('uint8')))
frame(piece((0, 0, C, C), (k, k)), (0, 0)); frame(piece((2000 - C, 0, 2000, C), (k, k)), (W - k, 0))
frame(piece((0, 1300 - C, C, 1300), (k, k)), (0, H - k)); frame(piece((2000 - C, 1300 - C, 2000, 1300), (k, k)), (W - k, H - k))
frame(piece((C, 0, 2000 - C, 90), (W - 2 * k, 45)), (k, 0)); frame(piece((C, 1210, 2000 - C, 1300), (W - 2 * k, 45)), (k, H - 45))
frame(piece((0, C, 90, 1300 - C), (45, H - 2 * k)), (0, k)); frame(piece((1910, C, 2000, 1300 - C), (45, H - 2 * k)), (W - 45, k))

ink_on(src.crop((1190, 145, 1905, 255)), (108, 48), 0.80)          # SpaceWheel
ink_on(src.crop((1230, 252, 1865, 295)), (706, 90), 0.72)         # five spaces, one wheel

# the five spaces: 'lit' is ink on yellow, 'unlit' is light on ink
nodes = [(661, 353), (951, 565), (841, 908), (480, 908), (368, 565)]
R = 92
yy, xx = np.mgrid[-R:R, -R:R]; rad = np.hypot(xx + .5, yy + .5)
disc = np.clip(R - 1.5 - rad, 0, 1)[..., None]
wheel = np.asarray(src, dtype='float32').copy(); lit = []; unlit = []
for i, (cx, cy) in enumerate(nodes):
    a = wheel[cy - R:cy + R, cx - R:cx + R]
    g = a.mean(2)
    line = np.clip((172 - g) / 110, 0, 1) if i == 0 else np.clip((g - 60) / 110, 0, 1)    # the figure, whichever way it is drawn
    line = (line * (rad < R - 9))[..., None]
    lit.append(np.concatenate([YELLOW * (1 - line) + INK * line, np.clip(R - 5 - rad, 0, 1)[..., None] * 255], 2))
    unlit.append(np.concatenate([INK * (1 - line) + LIGHT * line, np.clip(R - 5 - rad, 0, 1)[..., None] * 255], 2))
    wheel[cy - R:cy + R, cx - R:cx + R] = a * (1 - disc) + (INK * (1 - line) + LIGHT * line) * disc
# the disc with its shadow, printed whole (its metal is lighter than the paper)
box, sc = (185, 140, 1160, 1165), 0.70
c = Image.fromarray(np.clip(wheel, 0, 255).astype('uint8')).crop(box).resize((round((box[2] - box[0]) * sc), round((box[3] - box[1]) * sc)), Image.LANCZOS)
hh, ww = c.height, c.width; yy, xx = np.mgrid[0:hh, 0:ww]
cx, cy = (661 - box[0]) * sc, (655 - box[1]) * sc
inside = np.clip(463 * sc - np.hypot(xx - cx, yy - cy), 0, 1)
g = np.asarray(c, dtype='float32').mean(2); dark = np.clip((165 - g) / 125, 0, 1)
WX, WY = 62, 216
region = np.asarray(panel, dtype='float32')[WY:WY + hh, WX:WX + ww]
col = np.asarray(c, dtype='float32'); m = inside[..., None]; d = (dark * (1 - inside))[..., None]
arr = np.asarray(panel).copy(); arr[WY:WY + hh, WX:WX + ww] = np.clip(col * m + (1 - m) * (region * (1 - d) + INK * d), 0, 255).astype('uint8'); panel = Image.fromarray(arr)
print('wheel centre (window px)', (WX + cx) / 2, (WY + cy) / 2, 'nodes', [((WX + (x - box[0]) * sc) / 2, (WY + (y - box[1]) * sc) / 2) for x, y in nodes], 'node radius', R * sc / 2)
strip = Image.new('RGBA', (5 * 130, 260))
for i, a in enumerate(lit + unlit): strip.paste(Image.fromarray(np.clip(a, 0, 255).astype('uint8'), 'RGBA').resize((130, 130), Image.LANCZOS), (i % 5 * 130, i // 5 * 130))
panel.save(os.path.join(out, 'panel.jpg'), quality=86); strip.save(os.path.join(out, 'nodes.png'))

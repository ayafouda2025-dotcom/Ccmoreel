# python3 -I cut.py -> assets/walker.png, assets/logo.png (cream background of the source design removed)
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src = Image.open('assets/source.png').convert('RGB')
CREAM = np.array([254, 245, 236])
def cut(box, name, tol=20, min_keep=0.02, scale=1, fill=False):
    im = src.crop(box)
    a = np.asarray(im).astype(np.int16)
    d = np.abs(a - CREAM).max(-1)
    bg = d < tol
    lab, n = nd.label(bg)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    # also drop enclosed cream pockets bigger than 150px (gaps between legs etc.)
    sizes = nd.sum(bg, lab, range(1, n + 1))
    kill = np.isin(lab, [i for i in edge] + ([] if fill else [i + 1 for i, s in enumerate(sizes) if s > 150]))
    fg = ~kill
    # keep only big foreground components
    fl, fn = nd.label(fg); fs = nd.sum(fg, fl, range(1, fn + 1))
    fg = np.isin(fl, [i + 1 for i, s in enumerate(fs) if s > min_keep * fs.max()])
    if fill: fg = nd.binary_fill_holes(fg)
    # soft alpha: distance-based feather + partial alpha on near-cream edge pixels
    alpha = fg.astype(np.float32)
    soft = np.clip((d - 6) / (tol - 6), 0, 1)
    edge_band = nd.binary_dilation(fg, iterations=1) & ~nd.binary_erosion(fg, iterations=1)
    alpha = np.where(edge_band, np.maximum(alpha * 0.6, soft) * nd.binary_dilation(fg, iterations=1), alpha)
    rgba = np.dstack([np.asarray(im), (alpha * 255).astype(np.uint8)])
    o = Image.fromarray(rgba, 'RGBA'); o = o.crop(o.getbbox())
    if scale != 1:
        o = o.resize((round(o.width * scale), round(o.height * scale)), Image.LANCZOS)
        o = o.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
    o.save(f'assets/{name}.png'); print(name, o.size)
cut((330, 655, 915, 1395), 'walker', tol=16, min_keep=0.05, scale=2)
cut((350, 22, 590, 238), 'logo', tol=12, min_keep=0.002, scale=3, fill=True)
cut((380, 22, 560, 182), 'mascot', tol=12, min_keep=0.01, scale=3, fill=True)

#!/usr/bin/env python3
"""Prepare product photos for Amazon listings without altering the product.

Layout:
  product-images/raw/<Shade_Folder>/<anything>-front.jpg   (type keyword in the file name)
  product-images/amazon/<Shade_Folder>/<Shade_Folder>_01-front.jpg  (output)

Type keywords and their numbers:
  01-front  02-back  03-side  04-open  05-swatch  06-box  07-model

What is done to each photo (nothing else):
  * EXIF rotation applied, converted to sRGB.
  * Scaled uniformly (aspect ratio kept, never stretched, never cropped into the product).
  * Main image (front): background cut out with a mask only -- the product pixels are
    copied as they are -- and placed on pure white RGB(255,255,255), longest side = 85%.
  * Other images: kept as photographed, fitted inside the square with white padding.
  * 2000x2000 JPG, under 5 MB.

Usage:
  python3 tools/amazon-images/prepare.py [--raw DIR] [--out DIR] [--only front,back]
                                         [--fill 0.85] [--cutout front]
"""
import argparse
import io
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageCms, ImageOps

SIZE = 2000
MAX_BYTES = 5 * 1024 * 1024
TYPES = ["front", "back", "side", "open", "swatch", "box", "model"]
NUM = {t: i + 1 for i, t in enumerate(TYPES)}
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff"}

_session = None


def load(path):
    im = Image.open(path)
    im = ImageOps.exif_transpose(im)
    icc = im.info.get("icc_profile")
    if icc:
        try:
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            dst = ImageCms.createProfile("sRGB")
            mode = "RGBA" if im.mode in ("RGBA", "LA") else "RGB"
            im = ImageCms.profileToProfile(im.convert(mode), src, dst, outputMode=mode)
        except Exception:
            pass
    return im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")


def cutout(im):
    """Return RGBA: original RGB untouched, alpha from the segmentation mask."""
    global _session
    from rembg import new_session, remove
    if _session is None:
        _session = new_session("isnet-general-use")
    rgb = im.convert("RGB")
    mask = remove(rgb, session=_session, only_mask=True, post_process_mask=True)
    out = rgb.copy()
    out.putalpha(mask.convert("L"))
    return out


def bbox_alpha(rgba, thresh=8):
    a = np.asarray(rgba.getchannel("A"))
    ys, xs = np.where(a > thresh)
    if len(xs) == 0:
        return None
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def on_white(rgba):
    white = Image.new("RGB", rgba.size, (255, 255, 255))
    white.paste(rgba, mask=rgba.getchannel("A"))
    return white


def main_image(im, fill):
    rgba = cutout(im) if im.mode != "RGBA" else im
    box = bbox_alpha(rgba)
    if box is None:
        raise RuntimeError("no product found in the mask")
    prod = rgba.crop(box)
    target = round(SIZE * fill)
    s = target / max(prod.size)
    w, h = max(1, round(prod.width * s)), max(1, round(prod.height * s))
    prod = prod.resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGB", (SIZE, SIZE), (255, 255, 255))
    canvas.paste(on_white(prod), ((SIZE - w) // 2, (SIZE - h) // 2))
    return canvas, s


def fitted_image(im):
    if im.mode == "RGBA":
        im = on_white(im)
    s = min(SIZE / im.width, SIZE / im.height)
    w, h = round(im.width * s), round(im.height * s)
    im = im.resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGB", (SIZE, SIZE), (255, 255, 255))
    canvas.paste(im, ((SIZE - w) // 2, (SIZE - h) // 2))
    return canvas, s


def save_jpg(im, path):
    for q in (95, 92, 90, 87, 85, 80):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, subsampling=0 if q >= 90 else 2, optimize=True)
        if buf.tell() < MAX_BYTES:
            path.write_bytes(buf.getvalue())
            return q, buf.tell()
    raise RuntimeError("could not get under 5 MB")


def check_main(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    border = np.concatenate([a[:5].reshape(-1, 3), a[-5:].reshape(-1, 3),
                             a[:, :5].reshape(-1, 3), a[:, -5:].reshape(-1, 3)])
    nonwhite = np.where((a < 250).any(axis=2))
    if len(nonwhite[0]):
        fy = (nonwhite[0].max() - nonwhite[0].min() + 1) / SIZE
        fx = (nonwhite[1].max() - nonwhite[1].min() + 1) / SIZE
    else:
        fx = fy = 0
    return int(border.min()), max(fx, fy)


def kind_of(name):
    low = name.lower()
    for t in TYPES:
        if t in low:
            return t
    return None


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="product-images/raw")
    ap.add_argument("--out", default="product-images/amazon")
    ap.add_argument("--only", default="", help="comma list of types, e.g. front,back")
    ap.add_argument("--fill", type=float, default=0.85)
    ap.add_argument("--cutout", default="front", help="types that get the white-background cutout")
    args = ap.parse_args()

    only = {t for t in args.only.split(",") if t}
    cut_types = {t for t in args.cutout.split(",") if t}
    raw, out = Path(args.raw), Path(args.out)
    shades = sorted(p for p in raw.iterdir() if p.is_dir())
    if not shades:
        sys.exit(f"no shade folders in {raw}")

    problems = 0
    for shade in shades:
        files = sorted(f for f in shade.iterdir() if f.suffix.lower() in EXTS)
        for f in files:
            t = kind_of(f.stem)
            if t is None:
                print(f"  ? {shade.name}/{f.name}: no type keyword in name, skipped")
                continue
            if only and t not in only:
                continue
            im = load(f)
            if t in cut_types:
                res, s = main_image(im, args.fill)
            else:
                res, s = fitted_image(im)
            dst = out / shade.name / f"{shade.name}_{NUM[t]:02d}-{t}.jpg"
            dst.parent.mkdir(parents=True, exist_ok=True)
            q, n = save_jpg(res, dst)
            note = f"q{q} {n/1e6:.2f}MB scale x{s:.2f}"
            if s > 1.0:
                note += " (upscaled: source was small)"
            if t in cut_types:
                bmin, fill = check_main(dst)
                note += f" border-min={bmin} fill={fill:.0%}"
                if bmin < 255:
                    problems += 1
                    note += "  <-- border not pure white"
            print(f"  ok {dst}  {note}")
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    run()

#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "numpy"]
# ///
"""画像の明暗・彩度・線の密度を測り、比較画像を作る。数値は診断用で、合否には使わない。

usage: tools/inspect_images.py IMAGE... [--sheet OUT.webp] [--columns 2]
"""
import argparse
import pathlib

import numpy as np
from PIL import Image


def measure(path):
    image = Image.open(path).convert("RGB")
    image.thumbnail((1280, 1280))
    rgb = np.asarray(image) / 255.0
    luma = rgb @ [0.2126, 0.7152, 0.0722]
    high, low = rgb.max(2), rgb.min(2)
    saturation = np.where(high > 0, (high - low) / np.maximum(high, 1e-6), 0)
    dy, dx = np.gradient(luma)
    return ((luma < 0.15).mean(), (luma > 0.97).mean(), np.median(luma), saturation.mean(),
            (np.hypot(dx, dy) > 0.1).mean())


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("images", type=pathlib.Path, nargs="+")
    parser.add_argument("--sheet", type=pathlib.Path)
    parser.add_argument("--columns", type=int, default=2)
    args = parser.parse_args()

    print("ほぼ黒の面積  ほぼ白の面積  明るさの中央値  平均彩度  境目の密度  画像")
    for path in args.images:
        dark, white, middle, saturation, edges = measure(path)
        print(f"{dark:8.1%}  {white:8.1%}  {middle:8.2f}  {saturation:8.2f}  {edges:8.1%}  {path.name}")
    if args.sheet:
        width, height = 960, 540
        rows = -(-len(args.images) // args.columns)
        sheet = Image.new("RGB", (width * args.columns, height * rows), "white")
        for i, path in enumerate(args.images):
            image = Image.open(path).convert("RGB")
            image.thumbnail((width, height))
            sheet.paste(image, ((i % args.columns) * width, (i // args.columns) * height))
        args.sheet.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(args.sheet)


if __name__ == "__main__":
    main()

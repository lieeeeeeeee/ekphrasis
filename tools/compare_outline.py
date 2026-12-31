#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""目標の輪郭を青、現状の輪郭を赤の曲線で引き、重ねて差を見る。

usage: tools/compare_outline.py OUTLINE.json OUT_DIR

OUTLINE.json (画像のパスは、実行した場所から見る):
  {"target":  {"image": "...", "eyes": [左x, 左y, 右x, 右y], "pupils": [同じ形], "outline": [[[x, y], ...], ...]},
   "current": {同じ形}}

- eyes は目尻、pupils は瞳孔の位置。元の画像の座標で書く。
- outline は輪郭の点。grid-*.png の目盛りの座標で書く。隠れた所は点を置かず、線を分ける。
- outline が空なら grid-*.png だけを作る。

出力: grid-target.png と grid-current.png (点を読む・線のずれを確かめる)、
outline-diff.png (上段が目尻、下段が瞳孔でそろえた比較。左から目標、現状、線だけ)
"""
import json
import math
import pathlib
import sys

from PIL import Image, ImageDraw

BLUE, RED = (0, 90, 255), (230, 0, 30)
WIDTH, HEIGHT = 1000, 800
CENTER = (500, 330)


def frame(points, span):
    """2点を水平にし、間を span にそろえる変換 (原点、倍率、cos、sin) を返す。"""
    lx, ly, rx, ry = points
    distance = math.hypot(rx - lx, ry - ly)
    return (lx + rx) / 2, (ly + ry) / 2, span / distance, (rx - lx) / distance, (ry - ly) / distance


def to_source(point, f):
    mx, my, k, c, s = f
    x, y = (point[0] - CENTER[0]) / k, (point[1] - CENTER[1]) / k
    return mx + x * c - y * s, my + x * s + y * c


def to_tile(point, f):
    mx, my, k, c, s = f
    x, y = point[0] - mx, point[1] - my
    return (x * c + y * s) * k + CENTER[0], (-x * s + y * c) * k + CENTER[1]


def tile(image, f):
    ox, oy = to_source((0, 0), f)
    ax, ay = to_source((1, 0), f)
    bx, by = to_source((0, 1), f)
    matrix = (ax - ox, bx - ox, ox, ay - oy, by - oy, oy)
    return image.transform((WIDTH, HEIGHT), Image.Transform.AFFINE, matrix, Image.Resampling.BICUBIC, fillcolor="white")


def smooth(points, steps=16):
    """点を通る曲線 (Catmull-Rom)。折れ線の角を形と読み違えないために使う。"""
    if len(points) < 3:
        return [tuple(p) for p in points]
    p = [points[0], *points, points[-1]]
    curve = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i / steps
            curve.append(tuple(
                0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t**2
                       + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t**3) for k in (0, 1)))
    return [*curve, tuple(points[-1])]


def draw(image, curves, color, width=3):
    pen = ImageDraw.Draw(image)
    for curve in curves:
        pen.line(curve, fill=color, width=width, joint="curve")


def grid(image, curves, color, scale=2):
    big = image.resize((WIDTH * scale, HEIGHT * scale), Image.Resampling.BICUBIC)
    pen = ImageDraw.Draw(big)
    for v in range(0, WIDTH, 50):
        tone = (90, 170, 120) if v % 100 == 0 else (200, 225, 210)
        pen.line((v * scale, 0, v * scale, HEIGHT * scale), fill=tone)
        pen.text((v * scale + 3, 2), str(v), fill="black")
        if v < HEIGHT:
            pen.line((0, v * scale, WIDTH * scale, v * scale), fill=tone)
            pen.text((3, v * scale + 2), str(v), fill="black")
    draw(big, [[(x * scale, y * scale) for x, y in c] for c in curves], color, 2)
    return big


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    sides = [("target", BLUE), ("current", RED)]
    images = {n: Image.open(data[n]["image"]).convert("RGB") for n, _ in sides}
    eyes = {n: frame(data[n]["eyes"], 640) for n, _ in sides}
    curves = {n: [smooth(line) for line in data[n].get("outline", [])] for n, _ in sides}
    for n, color in sides:
        grid(tile(images[n], eyes[n]), curves[n], color).save(out / f"grid-{n}.png")
    if not all(curves.values()):
        return

    sheet = Image.new("RGB", (WIDTH * 3, HEIGHT * 2), "white")
    for row, (key, span) in enumerate((("eyes", 640), ("pupils", 300))):
        lines = Image.new("RGB", (WIDTH, HEIGHT), "white")
        for column, (n, color) in enumerate(sides):
            f = frame(data[n][key], span)
            moved = [[to_tile(to_source(p, eyes[n]), f) for p in c] for c in curves[n]]
            panel = tile(images[n], f)
            draw(panel, moved, color)
            draw(lines, moved, color)
            sheet.paste(panel, (column * WIDTH, row * HEIGHT))
        sheet.paste(lines, (2 * WIDTH, row * HEIGHT))
    sheet.save(out / "outline-diff.png")


if __name__ == "__main__":
    main()

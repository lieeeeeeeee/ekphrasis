#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""compare_outline.py の JSON から、頬のへこみ・顎の落差・顔幅を測る。数値は診断用で、合否には使わない。

usage: tools/measure_outline.py OUTLINE.json...

目尻の間を100%とする。「左」「右」は画面の左右。
- へこみ: 頬の線の上の2点を結ぶ直線から、線が最も内側へ入る距離。@ の後ろは、その場所の目尻からの深さ
- 落差/長さ: 頬の丸みが終わる所 (傾きが40度より寝る所) から顎先までの高さ ÷ 目尻から顎先までの高さ (画面左)
- 幅20・幅30: 目尻から20%・30%下がった高さの顔幅 (およそ、頬の赤みと口の高さ)
"""
import json
import math
import sys

from compare_outline import CENTER, smooth

SPAN = 640
TOP = CENTER[1]


def cheek(points, chin, left):
    """目の横から顎先までの点と、頬の丸みが終わる点の番号を返す。"""
    side = points[:chin + 1] if left else [(2 * CENTER[0] - x, y) for x, y in points[chin:]][::-1]
    for i in range(len(side) - 4):
        (x1, y1), (x2, y2) = side[i], side[i + 4]
        if y1 > TOP + 150 and y2 - y1 < math.tan(math.radians(40)) * abs(x2 - x1):
            return side, i
    return side, len(side) - 1


def hollow(points):
    depth, height = 0, TOP
    points = points[::3]
    for a, (x1, y1) in enumerate(points):
        for b in range(a + 2, len(points)):
            x2, y2 = points[b]
            length = math.hypot(x2 - x1, y2 - y1)
            for x, y in points[a + 1:b] if length > 20 else []:
                d = ((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) / length
                if d > depth:
                    depth, height = d, y
    return f"{depth / SPAN:.1%}@{(height - TOP) / SPAN:.0%}"


def width(points, y):
    xs = [a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])
          for a, b in zip(points, points[1:]) if (a[1] - y) * (b[1] - y) <= 0 and a[1] != b[1]]
    return f"{(max(xs) - min(xs)) / SPAN:.0%}" if len(xs) > 1 else "-"


def measure(outline):
    points = [p for line in outline for p in smooth(line)]
    chin = max(range(len(points)), key=lambda i: points[i][1])
    (left, i), (right, j) = cheek(points, chin, True), cheek(points, chin, False)
    length = points[chin][1] - TOP
    return [hollow(left[:i + 1]), hollow(right[:j + 1]), f"{(points[chin][1] - left[i][1]) / length:.0%}",
            f"{length / SPAN:.0%}", width(points, TOP + 0.2 * SPAN), width(points, TOP + 0.3 * SPAN)]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print("へこみ左", "へこみ右", "落差/長さ", "長さ", "幅20", "幅30", "対象", sep="\t")
    for n, path in enumerate(sys.argv[1:]):
        data = json.load(open(path, encoding="utf-8"))
        if n == 0:
            print(*measure(data["target"]["outline"]), "目標", sep="\t")
        print(*measure(data["current"]["outline"]), path, sep="\t")


if __name__ == "__main__":
    main()

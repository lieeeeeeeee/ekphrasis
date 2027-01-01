#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""目尻と瞳孔の位置から、compare_outline.py の JSON と目盛り画像を作る。顔が傾いていてもよい。

usage: tools/start_outline.py TARGET.json IMAGE_STEM OUT_DIR < eyes.json

- TARGET.json: target を写す元の JSON
- IMAGE_STEM: 画像のパスから -<番号>.png を除いたもの
- eyes.json: {"1": [左の目尻x, y, 右の目尻x, y, 左の瞳孔x, y, 右の瞳孔x, y], ...} (元の画像の座標)

出力: OUT_DIR/outline-<番号>.json と OUT_DIR/outline-<番号>/grid-current.png
目尻の高さは、棘の位置に左右されないよう、瞳孔を結ぶ線から目尻の間の4%上に置く。
"""
import json
import math
import pathlib
import subprocess
import sys


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    target = json.load(open(sys.argv[1], encoding="utf-8"))["target"]
    stem, out = sys.argv[2], pathlib.Path(sys.argv[3])
    for n, (lx, ly, rx, ry, *pupils) in json.load(sys.stdin).items():
        ax, ay, bx, by = pupils
        angle = math.atan2(by - ay, bx - ax)
        c, s, mx, my = math.cos(angle), math.sin(angle), (ax + bx) / 2, (ay + by) / 2
        left, right = ((x - mx) * c + (y - my) * s for x, y in ((lx, ly), (rx, ry)))
        up = 0.04 * (right - left)
        eyes = [v for d in (left, right) for v in (mx + d * c + up * s, my + d * s - up * c)]
        current = {"image": f"{stem}-{n}.png", "eyes": eyes, "pupils": pupils, "outline": []}
        path = out / f"outline-{n}.json"
        if path.exists():
            sys.exit(f"{path} がすでにある")
        path.write_text(json.dumps({"target": target, "current": current}, ensure_ascii=False, indent=1), encoding="utf-8")
        compare = pathlib.Path(__file__).with_name("compare_outline.py")
        subprocess.run([compare, path, out / f"outline-{n}"], check=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""生成した絵を1枚ずつ、合格条件と照らして判定する。順位は付けない。

usage: tools/judge.py CRITERIA.json IMAGES.json [--out FILE.json]

CRITERIA.json: {"image": 目標画像, "faces": {"名前": [左, 上, 右, 下], ...}, "refs": ["名前", "名前"],
                "probe": "名前", "body": [左, 上, 右, 下], "axes": {"軸の名前": [下限, 上限], ...}}
IMAGES.json:   [{"path": 画像, "face": [左, 上, 右, 下], "body": [左, 上, 右, 下] か null,
                 "cheek": [左, 上, 右, 下] か null, "flip": true か false}, ...]

- 切り出す範囲は、画像の幅と高さを1とした割合で、正方形に近く書く。
- face の頬が隠れているときは、頬の見える別の顔を cheek に書く。頬の2軸だけをその顔で測る。
- 頬の軸は画面左の頬で測る。目標と逆を向いた顔は flip を true にする。
- 軸の範囲の null は、その側に制限がないことを表す。
- --out には、読んだ点と判定の全文も残す。

経緯を知らない Claude に、目盛り付きの顔と全身の点を3回ずつ読ませ、最も近い2回から軸の値を出す。
別に、目標と同じ描き手の絵に見えるかを、1枚ずつ2回答えさせる。
目標の顔も同じ問いにかけ、probe の顔と目標の全身は軸も測る。
目標が1つでも落ちたら、その回の判定を無効として終了コード1を返す。
隠れて読めない軸と、どの2回も TOLERANCE より離れた軸は「未確認」とし、合格にしない。
"""
import argparse
import collections
import json
import math
import pathlib
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageOps

MODEL = "claude-opus-5-6"
SIZE = 1000
CHEEK_END = 0.65  # 頬の角度を測る下端。瞳から顎先までを1とした高さ
VIEW = 600
CHEEK = ("頬の入り角", "頬の折れ角")
TOLERANCE = {"頭身": 0.3, "瞳の間隔": 0.1, "外側の白目": 0.12, "虹彩の縦横比": 0.06,
             "顔の縦横比": 0.05, "口の高さ": 0.04, "頬の入り角": 7, "頬の折れ角": 7}

IRIS = [f"iris_{s}_{k}" for s in "LR" for k in ("left", "right", "top", "bottom")]
FACE_KEYS = [*IRIS, "white_L_outer", "white_R_outer", "mouth", "chin"]
READ_PROMPT = """このディレクトリの png をすべて開いて見る。どれも目盛り付きの絵 (左上が原点、目盛りは0〜1000) で、座標 [x, y] は目盛りで読む。
絵ごとに独立に読み、ほかの絵の値に合わせない。

face.png と cheek.png (ある場合) では、一番大きい顔について次の点を読む。L と R は画面の左右。隠れて見えない点は null にする。
- iris_*: 虹彩の左端・右端・上端・下端。まぶたで隠れた所は、見えている端を取る
- white_*_outer: 白目の、鼻と反対側の端
- mouth: 口の中心、chin: 顎先
- cheek: 画面左の顔の輪郭線を、目尻の横で見え始める所から顎先まで、上から順にほぼ等間隔でたどった10点。
  耳・髪・まつ毛の線ではなく、頬の肌の縁を読む。手や髪で途中が隠れていれば null

body.png (ある場合) では、一番大きい全身の人物について次の点を読む。
crown: 髪や帽子を除いた頭頂の推定位置、chin: 顎先、crotch: 股、knee と ankle: より伸びて見える方の脚の膝と足首"""
BODY_KEYS = ["crown", "chin", "crotch", "knee", "ankle"]
PARTS = ["目", "まつ毛", "線", "髪", "輪郭と比率", "肌と頬", "その他"]
LOOK_PROMPT = """このディレクトリの target.png と X.png を開いて見る。target には、ある描き手が描いた顔が2つ並んでいる。
X が、同じ描き手の同じ絵柄の顔に見えるかを答える。髪型・向き・表情・小物・解像度の違いは数えない。
並べて違和感なく同じ絵の中に置けるときだけ pass を true にする。
differences には、目につく差を大きい順に最大3つ、部位と、見える特徴の短い説明で書く。なければ空にする。"""


def schema(properties):
    return {"type": "object", "additionalProperties": False, "required": list(properties), "properties": properties}


POINT = {"type": "array", "items": {"type": "number"}}


def points_schema(keys, **lines):
    return schema({**{k: {"anyOf": [POINT, {"type": "null"}]} for k in keys}, **lines})


FACE_SCHEMA = points_schema(FACE_KEYS, cheek={"anyOf": [{"type": "array", "items": POINT}, {"type": "null"}]})


LOOK_SCHEMA = schema({
    "differences": {"type": "array", "items": schema({"part": {"enum": PARTS}, "text": {"type": "string"}})},
    "pass": {"type": "boolean"}})


def crop(path, box, flip=False, size=SIZE):
    image = Image.open(path).convert("RGB")
    w, h = image.size
    image = image.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
    return (ImageOps.mirror(image) if flip else image).resize((size, size), Image.Resampling.LANCZOS)


def grid(image):
    pen = ImageDraw.Draw(image)
    for v in range(0, SIZE, 50):
        tone = (60, 150, 100) if v % 100 == 0 else (185, 215, 200)
        pen.line((v, 0, v, SIZE), fill=tone)
        pen.line((0, v, SIZE, v), fill=tone)
        if v % 100 == 0:
            pen.text((v + 2, 1), str(v), fill="black", font_size=18)
            pen.text((1, v + 1), str(v), fill="black", font_size=18)
    return image


def same_detail(image, detail):
    """目標の小さな顔と解像度をそろえ、画質の差で見分けられないようにする。"""
    return image.resize((detail, detail), Image.Resampling.LANCZOS).resize((VIEW, VIEW), Image.Resampling.BICUBIC)


def failure(proc):
    try:
        return json.loads(proc.stdout)["result"]
    except (ValueError, KeyError):
        return proc.stdout[-500:] + proc.stderr[-500:]


def ask(prompt, answer, images):
    with tempfile.TemporaryDirectory() as cwd:
        for name, image in images.items():
            image.save(f"{cwd}/{name}.png")
        proc = subprocess.run(
            ["claude", "-p", prompt, "--model", MODEL, "--tools", "Read", "--allowedTools", "Read",
             "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
             "--output-format", "json", "--json-schema", json.dumps(answer, ensure_ascii=False)],
            capture_output=True, text=True, cwd=cwd, timeout=600, stdin=subprocess.DEVNULL)
    if proc.returncode:
        raise RuntimeError(failure(proc))
    return json.loads(proc.stdout)["structured_output"]


def face_axes(p):
    if any(p[k] is None for k in IRIS):
        return {}
    box = {s: [p[f"iris_{s}_{k}"] for k in ("left", "right", "top", "bottom")] for s in "LR"}
    wide = {s: b[1][0] - b[0][0] for s, b in box.items()}
    tall = {s: b[3][1] - b[2][1] for s, b in box.items()}
    (lx, ly), (rx, ry) = (((b[0][0] + b[1][0]) / 2, (b[2][1] + b[3][1]) / 2) for b in box.values())
    span = math.hypot(rx - lx, ry - ly)
    if min(*wide.values(), *tall.values(), span) <= 0:
        return {}
    c, s, iris = (rx - lx) / span, (ry - ly) / span, sum(wide.values()) / 2

    def level(q):
        """瞳を結ぶ線を水平にした座標。原点は画面左の瞳。"""
        x, y = q[0] - lx, q[1] - ly
        return x * c + y * s, -x * s + y * c

    axes = {"瞳の間隔": span / iris, "虹彩の縦横比": sum(tall[k] / wide[k] for k in "LR") / 2}
    if p["white_L_outer"] and p["white_R_outer"]:
        left, right = level(p["white_L_outer"])[0], level(p["white_R_outer"])[0]
        axes["外側の白目"] = (-left - wide["L"] / 2 + right - span - wide["R"] / 2) / 2 / iris
    if p["chin"]:
        chin = level(p["chin"])[1]
        axes["顔の縦横比"] = chin / span
        if p["mouth"]:
            axes["口の高さ"] = level(p["mouth"])[1] / chin
    if p["cheek"] and p["chin"]:
        axes.update(cheek_axes([level(q) for q in p["cheek"]], level(p["chin"])[1]))
    return axes


def cheek_axes(line, chin):
    """頬の線の、上端と口の少し下を結ぶ直線から最も内側へ入った点で折り、上下の向きを測る。"""
    low = next((i for i, q in enumerate(line) if q[1] >= CHEEK_END * chin), 0)
    if low < 3:
        return {}
    (x1, y1), (x2, y2) = line[low - 1], line[low]
    t = (CHEEK_END * chin - y1) / (y2 - y1)
    top, end = line[0], (x1 + (x2 - x1) * t, CHEEK_END * chin)

    def inward(q):
        return (q[0] - top[0]) * (end[1] - top[1]) - (q[1] - top[1]) * (end[0] - top[0])

    bend = max(line[1:low], key=inward)
    enter, leave = (math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) for a, b in ((top, bend), (bend, end)))
    return {"頬の入り角": enter, "頬の折れ角": leave - enter}


def body_axes(p):
    if not all(p.values()):
        return {}
    joints = [p[k] for k in BODY_KEYS]
    lengths = [math.dist(a, b) for a, b in zip(joints, joints[1:])]
    return {"頭身": sum(lengths) / lengths[0]}


def check(name, readings, low, high):
    """3回の読みのうち、最も近い2つの平均と判定を返す。"""
    values = sorted(r[name] for r in readings if name in r)
    if len(values) < 2:
        return None, "未確認"
    a, b = min(zip(values, values[1:]), key=lambda pair: pair[1] - pair[0])
    mean = (a + b) / 2
    if b - a > TOLERANCE[name]:
        return mean, "未確認"
    return mean, "範囲内" if (low is None or mean >= low) and (high is None or mean <= high) else "外れ"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("criteria", type=pathlib.Path)
    parser.add_argument("images", type=pathlib.Path)
    parser.add_argument("--out", type=pathlib.Path)
    args = parser.parse_args()
    criteria = json.loads(args.criteria.read_text(encoding="utf-8"))
    images = json.loads(args.images.read_text(encoding="utf-8"))
    if unknown := set(criteria["axes"]) - set(TOLERANCE):
        sys.exit(f"知らない軸: {unknown}")

    target, faces = criteria["image"], criteria["faces"]
    width = Image.open(target).size[0]
    detail = int(min(faces[k][2] - faces[k][0] for k in criteria["refs"]) * width)

    def look(image, refs):
        sheet = Image.new("RGB", (VIEW * 2, VIEW))
        for i, k in enumerate(refs):
            sheet.paste(same_detail(crop(target, faces[k]), detail), (i * VIEW, 0))
        return ask(LOOK_PROMPT, LOOK_SCHEMA, {"target": sheet, "X": same_detail(image, detail)})

    def control(name):
        refs = [k for k in [*criteria["refs"], *faces] if k != name]
        return look(crop(target, faces[name]), list(dict.fromkeys(refs))[:2])

    def read(item):
        boxes = {k: item[k] for k in ("face", "cheek", "body") if item.get(k)}
        answer = schema({k: points_schema(BODY_KEYS) if k == "body" else FACE_SCHEMA for k in boxes})
        return ask(READ_PROMPT, answer, {k: grid(crop(item["path"], b, item.get("flip"))) for k, b in boxes.items()})

    def measure(pool, item):
        return [pool.submit(read, item) for _ in "123"]

    def axes_of(reading):
        axes = face_axes(reading["face"])
        if "cheek" in reading:
            other = face_axes(reading["cheek"])
            axes = {k: v for k, v in axes.items() if k not in CHEEK} | {k: other[k] for k in CHEEK if k in other}
        return {**axes, **(body_axes(reading["body"]) if "body" in reading else {})}

    def check_all(readings):
        values = [axes_of(r) for r in readings]
        return {k: check(k, values, *v) for k, v in criteria["axes"].items()}

    probe = {"path": target, "face": faces[criteria["probe"]], "body": criteria["body"]}
    with ThreadPoolExecutor(6) as pool:
        controls = {k: pool.submit(control, k) for k in faces}
        own = measure(pool, probe)
        jobs = [{"looks": [pool.submit(look, crop(i["path"], i["face"], i.get("flip")), criteria["refs"]) for _ in "12"],
                 "readings": measure(pool, i)} for i in images]
        try:
            controls = {k: f.result() for k, f in controls.items()}
            own = [f.result() for f in own]
            results = [{k: [f.result() for f in v] for k, v in job.items()} for job in jobs]
        except RuntimeError as error:
            pool.shutdown(cancel_futures=True)
            sys.exit(f"判定できない: {error}")
    if args.out:
        report = {"controls": controls, "probe": own, "images": [{**i, **r} for i, r in zip(images, results)]}
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    failed = [f"顔 {k}" for k, v in controls.items() if not v["pass"]]
    failed += [f"{k} {'-' if x is None else format(x, '.2f')} ({v})" for k, (x, v) in check_all(own).items() if v != "範囲内"]
    if failed:
        sys.exit(f"無効: 目標自身が落ちた ({', '.join(failed)})。この回の判定は使わない")

    passed, parts = [], collections.Counter()
    for item, result in zip(images, results):
        checks = check_all(result["readings"])
        looks = [v["pass"] for v in result["looks"]]
        print(f"\n{item['path']}\n  同じ描き手に見える: {sum(looks)}/2")
        for name, (value, verdict) in checks.items():
            low, high = criteria["axes"][name]
            shown = "-" if value is None else f"{value:.2f}"
            print(f"  {verdict}\t{name}\t{shown}\t(条件 {'' if low is None else low}〜{'' if high is None else high})")
        for verdict in result["looks"]:
            for d in verdict["differences"]:
                print(f"  差 [{d['part']}] {d['text']}")
            parts.update({d["part"] for d in verdict["differences"]})
        if all(looks) and all(v == "範囲内" for _, v in checks.values()):
            passed.append(item["path"])
    print(f"\n差が挙がった回数 (全{2 * len(images)}回):", ", ".join(f"{k} {n}" for k, n in parts.most_common()))
    print("合格:", ", ".join(passed) if passed else "該当なし")


if __name__ == "__main__":
    main()

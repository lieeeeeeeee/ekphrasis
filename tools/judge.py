#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""生成した絵を1枚ずつ、合格条件と照らして判定する。順位は付けない。

usage: tools/judge.py CRITERIA.json IMAGES.json [--out FILE.json]
       [--baseline BASE.json [--base-variant NAME] --focus 部位 [--screen SCREEN.json]]

CRITERIA.json: {"image": 目標画像, "faces": {"名前": [左, 上, 右, 下], ...}, "refs": ["名前", "名前"],
                "probe": "名前", "body": [左, 上, 右, 下], "axes": {"軸の名前": [下限, 上限], ...}}
IMAGES.json:   [{"path": 画像, "face": [左, 上, 右, 下], "body": [左, 上, 右, 下] か null,
                 "cheek": [左, 上, 右, 下] か null, "flip": true か false}, ...]

- 切り出す範囲は、画像の幅と高さを1とした割合で、正方形に近く書く。
- face の頬が隠れているときは、頬の見える別の顔を cheek に書く。頬の2軸だけをその顔で測る。
- 頬の軸は画面左の頬で測る。目標と逆を向いた顔は flip を true にする。
- 軸の範囲の null は、その側に制限がないことを表す。
- eye_centers は顔ごとの左右の瞳の中心。0〜1000の目盛りで記す。
- require_iris_gap が true のとき、開いた両目で上まぶたと虹彩の間に白目が続くかも調べる。
- preserve に維持する軸・見た目の名前を配列で足せる。
- 単独では測定だけを返す。採否には --out と土台の判定と部位を渡す。
- 4案の初回を --screen で渡すと、追加した案を各3枚で確認する。
- 次の周は --base-variant で採用済みの案を指定する。

経緯を知らない Claude に、目盛り付きの顔と全身の点を3回ずつ読ませ、最も近い2回から軸の値を出す。
別に、目標と同じ描き手の絵に見えるかを、1枚ずつ2回答えさせる。
目標の顔も同じ問いにかけ、probe の顔と目標の全身は軸も測る。
目標が1つでも落ちたら、その回の判定を無効として終了コード1を返す。
隠れて読めない軸と、どの2回も TOLERANCE より離れた軸は「未確認」とし、合格にしない。
"""
import argparse
import hashlib
import json
import math
import pathlib
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageOps

if __package__:
    from . import review
else:
    import review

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
- cheek: 画面左の頬の肌の縁をたどる。
  始点は目尻の横で輪郭が現れる最初の点。
  耳が見える場合、耳と顔の境も頬の縁に含む。
  耳の外周やまつ毛、髪の線は除く。
  始点から顎先までほぼ等間隔に10点を読む。
  手や髪で途中が隠れていれば null

body.png (ある場合) では、一番大きい全身の人物について次の点を読む。
crown: 髪や帽子を除いた頭頂の推定位置、chin: 顎先、crotch: 股、knee と ankle: より伸びて見える方の脚の膝と足首"""
BODY_KEYS = ["crown", "chin", "crotch", "knee", "ankle"]
LOOK_PROMPT = """target.png と X.png を開く。
target は同じ描き手による顔の例。
X の顔を例と照らす。"""
WHOLE_PROMPT = """target.png と X.png を開く。
全身を含む絵全体の描き方を照らす。"""
QUESTIONS = """
同一の描き手が一枚の絵に描く場合を考える。
大写しと小さな挿絵で描き分ける範囲を認める。
細部の省略や精度の違いはその範囲に含める。
固有色は題材に従う。
描き手の造形と筆致を項目ごとに見分ける。
同じ絵柄の範囲なら「一致」。
絵柄を見分けられる違いだけ「差」。
隠れて読めない項目は「未確認」。
その他の差には残る違いを含める。
差と未確認には短く根拠を書く。
一致なら根拠は空文字にする。
題材や構図、向き、表情の違いは除く。
解像度や衣装の違いも除く。
同じ描き手の同じ絵柄に見えるか。
違和感がなければ pass を true にする。"""


def schema(properties):
    return {"type": "object", "additionalProperties": False, "required": list(properties), "properties": properties}


POINT = {"type": "array", "items": {"type": "number"}}


def points_schema(keys, **lines):
    return schema({**{k: {"anyOf": [POINT, {"type": "null"}]} for k in keys}, **lines})


FACE_SCHEMA = points_schema(FACE_KEYS, cheek={"anyOf": [{"type": "array", "items": POINT}, {"type": "null"}]})


def assess(keys, prompt, target, candidate):
    part = schema({"判定": {"enum": ["一致", "差", "未確認"]}, "根拠": {"type": "string"}})
    answer = schema({"parts": schema(dict.fromkeys(keys, part)), "pass": {"type": "boolean"}})
    return ask(prompt + QUESTIONS, answer, {"target": target, "X": candidate})


def look(image, refs):
    detail = min(i.width for i in refs)
    sheet = Image.new("RGB", (VIEW * 2, VIEW))
    for n, ref in enumerate(refs):
        sheet.paste(same_detail(ref, detail), (n * VIEW, 0))
    return assess(review.FACE, LOOK_PROMPT, sheet, same_detail(image, detail))


def whole(target, candidate):
    def preview(path):
        with Image.open(path) as src:
            im = src.convert("RGB")
        im.thumbnail((1000, 1000))
        return im

    return assess(review.WHOLE, WHOLE_PROMPT, preview(target), preview(candidate))


EYE_PROMPT = """target.png と X.png を開く。
target は同じ描き手の目元の例。
X と例は瞳の中心間の距離をそろえた。
両目を一組として虹彩の形の印象を判定する。
各組の左右差と、組どうしの差を見比べる。
顔の向きや視線による見え方の違いは除く。
同じ描き手の同じ絵柄に見えるかを基準にする。
まぶたとの隙間と虹彩の輪郭も見る。
塗りや瞳孔、解像度の違いは除く。
例の範囲で同じ形に見えれば「同じ」。
異なるときは縦横の印象を答える。
根拠は短く書く。"""


GAP_PROMPT = """X.png を開き、左右の目を別々に観察する。
画面左を L、画面右を R とする。
目尻側から虹彩の上縁をたどる。
白目が上まぶたと虹彩を隔てているか。
虹彩の中の白い光は白目から除く。
線や塗りがつながる所があれば「接する」。
隙間が続けば「離れる」。
境界が読めなければ「未確認」。
各目で判断の根拠を短く記す。"""


def iris_gap(strip):
    if strip is None:
        return {side: {"白目": "未確認", "根拠": "瞳の中心が読めない"} for side in "LR"}
    part = schema({"白目": {"enum": ["接する", "離れる", "未確認"]}, "根拠": {"type": "string"}})
    return ask(GAP_PROMPT, schema({"L": part, "R": part}),
               {"X": strip.resize((1160, 380), Image.Resampling.BICUBIC)})


def centers(readings):
    """左右の虹彩の端が両方読めた回だけを使う。"""
    rows = [r["face"] for r in readings if all(r["face"][k] for k in IRIS)]
    if len(rows) < 2:
        return None

    def midpoint(side, start, end, axis):
        return statistics.median((p[f"iris_{side}_{start}"][axis] + p[f"iris_{side}_{end}"][axis]) / 2
                                 for p in rows)
    return [(midpoint(s, "left", "right", 0), midpoint(s, "top", "bottom", 1)) for s in "LR"]


def eye_strip(face, pair):
    """両瞳を (166, 100)、(414, 100) にそろえる。縦横は等倍。"""
    (x, y), (u, v) = pair
    a, b = (u - x) / 248, (v - y) / 248
    inverse = (a, -b, x - 166*a + 100*b, b, a, y - 166*b - 100*a)
    return face.transform((580, 190), Image.Transform.AFFINE, inverse,
                          resample=Image.Resampling.BICUBIC, fillcolor="white")


def eye_shape(refs, candidate):
    if candidate is None:
        return {"shape": "未確認", "why": "瞳の中心が読めない"}
    sheet = Image.new("RGB", (580, len(refs) * 190))
    for n, ref in enumerate(refs):
        sheet.paste(ref, (0, n * 190))
    answer = schema({"shape": {"enum": ["同じ", "縦に長い", "横に広い", "別の形", "未確認"]},
                     "why": {"type": "string"}})
    return ask(EYE_PROMPT, answer, {"target": sheet, "X": candidate})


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


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def identify(items, require_log=False):
    """同じ絵の再提出と、別の文での差し替えを弾く。"""
    groups, seen = {}, set()
    for item in items:
        path = pathlib.Path(item["path"])
        image_id = hashlib.sha256(path.read_bytes()).hexdigest()
        if image_id in seen:
            raise ValueError("同じ画像が重複している")
        seen.add(image_id)
        item["image_id"] = image_id
        name, _, number = path.stem.rpartition("-")
        if not name or number not in ("1", "2", "3"):
            if require_log:
                raise ValueError(f"画像名は <案>-<番号>.png: {path}")
            continue
        if require_log:
            log = path.parent / "generation.jsonl"
            matches = [r for line in log.read_text().splitlines() for r in json.loads(line)["results"]
                       if r["image"] == path.name and r["ok"] and r["verbatim"] and r.get("image_id") == image_id]
            if len(matches) != 1 or not matches[0].get("prompt_id"):
                raise ValueError(f"生成記録と一致しない: {path}")
            item["prompt_id"] = matches[0]["prompt_id"]
        group = groups.setdefault(name, {})
        if number in group:
            raise ValueError(f"案と番号が重複している: {path}")
        group[number] = item
    return groups


def prepare(args, criteria_id, items):
    if not args.baseline:
        if args.focus or args.screen or args.base_variant:
            raise ValueError("採否には --baseline が必要")
        identify(items)
        return None
    if not args.focus or not args.out:
        raise ValueError("採否には --focus と --out が必要")

    def load(path):
        data = json.loads(path.read_text())
        if data.get("valid") is not True or data.get("criteria_id") != criteria_id:
            raise ValueError(f"無効か条件が異なる判定: {path}")
        return data

    source = load(args.baseline)
    base = source["images"]
    if source.get("stage") not in ("measure", "confirm"):
        raise ValueError("土台には測定か確認の判定が必要")
    if source.get("stage") == "confirm":
        if args.base_variant not in source["adopted"]:
            raise ValueError("--base-variant には採用済みの案を指定する")
        base = [i for i in base if pathlib.Path(i["path"]).stem.rpartition("-")[0] == args.base_variant]
    elif args.base_variant:
        raise ValueError("単独の土台に --base-variant は不要")
    if len(base) != 3 or len({i["image_id"] for i in base}) != 3:
        raise ValueError("土台には異なる3枚が必要")
    paths = [pathlib.Path(i["path"]) for i in base]
    names = {p.stem.rpartition("-")[0] for p in paths}
    if (len(names) != 1 or "" in names or len({p.parent for p in paths}) != 1
            or {p.stem.rpartition("-")[2] for p in paths} != {"1", "2", "3"}):
        raise ValueError("土台には同じ案の3枚が必要")

    groups = identify(items, require_log=True)
    if {i["image_id"] for i in items} & {i["image_id"] for i in base}:
        raise ValueError("土台の画像が混ざっている")
    plan = {"baseline_id": digest(base), "focus": args.focus}
    if args.screen:
        screen = load(args.screen)
        if screen["stage"] != "screen" or screen["plan"] != plan:
            raise ValueError("初回と土台または対象が異なる")
        expected = {k for k, g in screen["groups"].items() if g["confirm"]}
        if not expected or set(groups) != expected:
            raise ValueError("初回を通った全案だけを確認する")
        for name, group in groups.items():
            if set(group) != {"1", "2", "3"} or len({i["prompt_id"] for i in group.values()}) != 1:
                raise ValueError(f"{name}: 同じ文の1〜3枚目が必要")
            first = next(i for i in screen["images"] if pathlib.Path(i["path"]).stem == name + "-1")
            if group["1"] != {k: v for k, v in first.items() if k not in RESULT_KEYS}:
                raise ValueError(f"{name}: 初回の画像か切り出し範囲が異なる")
    elif (len(groups) != 4 or any(set(g) != {"1"} for g in groups.values())
          or len({i["prompt_id"] for i in items}) != 4):
        raise ValueError("初回は異なる4案の1枚目が必要")
    return plan, base


RESULT_KEYS = {"eye", "gap", "looks", "whole", "readings", "checks", "states", "passed"}


def score(item, criteria):
    values = []
    for r in item["readings"]:
        axes = face_axes(r["face"])
        if "cheek" in r:
            other = face_axes(r["cheek"])
            axes = {k: v for k, v in axes.items() if k not in CHEEK} | {k: other[k] for k in CHEEK if k in other}
        values.append({**axes, **(body_axes(r["body"]) if "body" in r else {})})
    return {k: check(k, values, *v) for k, v in criteria["axes"].items()}


def evaluate(report, criteria, context, stage):
    failed = [f"目元 {k}" for k in criteria.get("eye_centers", {})
              if report["eye_controls"][k]["shape"] != "同じ"]
    if criteria.get("require_iris_gap"):
        failed.extend(f"{review.GAP} {k}" for k in criteria["eye_centers"]
                      if review.gap_state(report["gap_controls"][k]) != review.MATCH)
    for k, opinions in report["controls"].items():
        for v in opinions:
            if not v["pass"] or any(r["判定"] != review.MATCH for r in v["parts"].values()):
                failed.append(k)
                break
    if not report["whole_control"]["pass"] or any(
            r["判定"] != review.MATCH for r in report["whole_control"]["parts"].values()):
        failed.append("全体")
    failed.extend(k for k, (_, state) in score({"readings": report["probe"]}, criteria).items() if state != "範囲内")
    report.update(valid=not failed, failed=failed, stage=stage, groups={}, adopted=[], passed=[])
    if failed:
        return
    groups = {}
    for i in report["images"]:
        i["checks"] = score(i, criteria)
        i["states"], i["passed"] = review.evidence(i["checks"], i["looks"], i["whole"])
        if criteria.get("require_iris_gap"):
            i["states"][review.GAP] = review.gap_state(i["gap"])
            if i["states"][review.GAP] != review.MATCH:
                i["passed"] = False
        if "eye_centers" in criteria and i["eye"]["shape"] != "同じ":
            i["passed"] = False
            if i["eye"]["shape"] != "未確認":
                i["states"]["虹彩の形"] = review.DIFFERENT
            elif i["states"]["虹彩の形"] == review.MATCH:
                i["states"]["虹彩の形"] = review.UNKNOWN
        if i["passed"]:
            report["passed"].append(i["path"])
        name = pathlib.Path(i["path"]).stem.rpartition("-")[0]
        groups.setdefault(name, []).append(i)
    if context:
        plan, base = context
        report["plan"] = plan
        for name, group in groups.items():
            decision = review.assess_group([i["states"] for i in base], [i["states"] for i in group],
                                           plan["focus"], criteria.get("preserve", []))
            decision["paths"] = [i["path"] for i in group]
            report["groups"][name] = decision
            if decision["adopt"] and stage == "confirm":
                report["adopted"].append(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("criteria", type=pathlib.Path)
    parser.add_argument("images", type=pathlib.Path)
    parser.add_argument("--out", type=pathlib.Path)
    parser.add_argument("--baseline", type=pathlib.Path)
    parser.add_argument("--base-variant")
    parser.add_argument("--focus", choices=review.FOCUS)
    parser.add_argument("--screen", type=pathlib.Path)
    args = parser.parse_args()
    criteria = json.loads(args.criteria.read_text(encoding="utf-8"))
    images = json.loads(args.images.read_text(encoding="utf-8"))
    if args.out in {args.criteria, args.images, args.baseline, args.screen} and args.out is not None:
        sys.exit("入力と判定の出力先を分ける")
    if not images or not criteria["axes"] or any(RESULT_KEYS.intersection(i) for i in images):
        sys.exit("画像の一覧と合格条件を確認する")
    if unknown := set(criteria.get("preserve", [])) - set(criteria["axes"]) - set(review.FACE + review.WHOLE):
        sys.exit(f"知らない維持項目: {unknown}")
    if unknown := set(criteria["axes"]) - set(TOLERANCE):
        sys.exit(f"知らない軸: {unknown}")
    target, faces = criteria["image"], criteria["faces"]
    if "eye_centers" in criteria and criteria["eye_centers"].keys() != faces.keys():
        sys.exit("目元の基準点には目標の全ての顔が必要")
    if args.focus and set(review.FOCUS[args.focus][0]) - criteria["axes"].keys():
        sys.exit("対象の軸の範囲が足りない")
    require_gap = criteria.get("require_iris_gap", False)
    if not isinstance(require_gap, bool):
        sys.exit("require_iris_gap には true か false が必要")
    if (args.focus == "目" or require_gap) and not criteria.get("eye_centers"):
        sys.exit("目の判定には eye_centers が必要")
    criteria_id = digest([criteria, hashlib.sha256(pathlib.Path(target).read_bytes()).hexdigest(),
                          MODEL, READ_PROMPT, EYE_PROMPT, LOOK_PROMPT, WHOLE_PROMPT, QUESTIONS,
                          TOLERANCE, CHEEK_END, review.FOCUS, review.FACE, review.WHOLE,
                          *([GAP_PROMPT, review.GAP] if require_gap else [])])
    try:
        context = prepare(args, criteria_id, images)
    except (ValueError, KeyError, OSError) as error:
        sys.exit(f"判定できない: {error}")
    stage = "confirm" if args.screen else "screen" if context else "measure"
    width = Image.open(target).size[0]
    detail = int(min(faces[k][2] - faces[k][0] for k in criteria["refs"]) * width)
    refs = {k: crop(target, box, size=detail) for k, box in faces.items()}

    eyes = {k: eye_strip(crop(target, faces[k]), pair) for k, pair in criteria.get("eye_centers", {}).items()}

    def control(name):
        others = [k for k in dict.fromkeys([*criteria["refs"], *faces]) if k != name]
        return look(crop(target, faces[name]), [refs[k] for k in others[:2]])

    def read(item):
        boxes = {k: item[k] for k in ("face", "cheek", "body") if item.get(k)}
        answer = schema({k: points_schema(BODY_KEYS) if k == "body" else FACE_SCHEMA for k in boxes})
        return ask(READ_PROMPT, answer, {k: grid(crop(item["path"], b, item.get("flip"))) for k, b in boxes.items()})

    def collect(jobs):
        return [f.result() for f in jobs]

    probe = {"path": target, "face": faces[criteria["probe"]], "body": criteria["body"]}
    with ThreadPoolExecutor(6) as pool:
        controls = {k: [pool.submit(control, k) for _ in range(2)] for k in faces}
        own = [pool.submit(read, probe) for _ in range(3)]
        full = pool.submit(whole, target, target)
        eye_tests = {k: pool.submit(eye_shape, [v for key, v in eyes.items() if k != key], im)
                     for k, im in eyes.items()}
        gap_tests = {k: [pool.submit(iris_gap, im) for _ in range(2)]
                     for k, im in eyes.items() if require_gap}
        try:
            report = {"criteria_id": criteria_id, "controls": {k: collect(v) for k, v in controls.items()},
                      "eye_controls": {k: f.result() for k, f in eye_tests.items()},
                      "whole_control": full.result(), "probe": collect(own), "images": []}
            if require_gap:
                report["gap_controls"] = {k: collect(jobs) for k, jobs in gap_tests.items()}
            evaluate(report, criteria, None, stage)
            if report["valid"]:
                jobs = []
                for item in images:
                    face = crop(item["path"], item["face"], item.get("flip"))
                    views = [pool.submit(look, face, [refs[k] for k in criteria["refs"]]) for _ in range(2)]
                    jobs.append((views, pool.submit(whole, target, item["path"]),
                                 [pool.submit(read, item) for _ in range(3)]))
                for item, (views, full, readings) in zip(images, jobs):
                    report["images"].append({**item, "looks": collect(views), "whole": full.result(),
                                             "readings": collect(readings)})
                if eyes:
                    eye_jobs = []
                    gap_jobs = []
                    for item in report["images"]:
                        pair = centers(item["readings"])
                        face = crop(item["path"], item["face"], item.get("flip"))
                        strip = eye_strip(face, pair) if pair else None
                        eye_jobs.append(pool.submit(eye_shape, list(eyes.values()), strip))
                        if require_gap:
                            gap_jobs.append([pool.submit(iris_gap, strip) for _ in range(2)])
                    for item, result in zip(report["images"], collect(eye_jobs)):
                        item["eye"] = result
                    for item, jobs in zip(report["images"], gap_jobs):
                        item["gap"] = collect(jobs)
                evaluate(report, criteria, context, stage)
        except (RuntimeError, KeyError, ValueError, subprocess.TimeoutExpired) as error:
            pool.shutdown(cancel_futures=True)
            sys.exit(f"判定できない: {error}")
    if args.out:
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    if not report["valid"]:
        sys.exit(f"無効: 目標自身が落ちた ({', '.join(report['failed'])})")
    for item in report["images"]:
        print(item["path"])
        for k, (value, state) in item["checks"].items():
            print(" ", k, state, "-" if value is None else f"{value:.4f}")
        if "eye" in item:
            print("  目元", item["eye"]["shape"], item["eye"]["why"])
        if "gap" in item:
            print(" ", review.GAP, item["states"][review.GAP])
            for row in item["gap"]:
                print("   ", " ".join(f"{side} {row[side]['白目']}" for side in "LR"))
        for verdict in [*item["looks"], item["whole"]]:
            for k, v in verdict["parts"].items():
                if v["判定"] != review.MATCH:
                    print(" ", k, v["判定"], v["根拠"])
    print("全条件を満たした絵:", ", ".join(report["passed"]) or "該当なし")
    for name, decision in report["groups"].items():
        print(name, "条件を満たした枚数", decision["count"], "/", len(decision["reasons"]))
        for path, why in zip(decision["paths"], decision["reasons"]):
            print(" ", path, ", ".join(why) or "一致")
    if stage == "screen":
        print("追加生成:", ", ".join(k for k, v in report["groups"].items() if v["confirm"]) or "該当なし")
    if context:
        print("採用案:", ", ".join(report["adopted"]) or "なし")


if __name__ == "__main__":
    main()

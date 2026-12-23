#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""2案のどちらが目標の絵柄に近いかを、経緯を知らない Claude に両順で判定させる。

usage: tools/judge.py --target T.png --a a-1.png a-2.png --b b-1.png b-2.png [--out FILE]

同じ番号の画像を組にし、組ごとに提示順を入れ替えて2回判定する。
全判定が一致した軸だけを勝ちとし、残りは保留にする。
"""
import argparse
import json
import pathlib
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

MODEL = "claude-opus-5-6"
AXES = ["線", "明暗の幅", "影の形", "光", "描き込みの強弱", "顔の描き方", "質感", "色の傾向", "総合"]
PROMPT = """このディレクトリの target.jpg, X.jpg, Y.jpg を開いて見る。
絵柄だけを比べ、X と Y のどちらが target に近いかを軸ごとに判定する。
題材・構図・衣装・髪型・人物の年齢感の違いは判定から外す。差が見えない軸は「同等」とする。
gaps には、総合で近い方にも残る target との絵柄の差を、大きい順に3つ、見える特徴で書く。
軸: """ + " / ".join(AXES)
VERDICT = {"type": "object", "additionalProperties": False, "required": ["winner", "reason"],
           "properties": {"winner": {"enum": ["X", "Y", "同等"]}, "reason": {"type": "string"}}}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["axes", "gaps"], "properties": {
    "axes": {"type": "object", "additionalProperties": False, "required": AXES,
             "properties": {axis: VERDICT for axis in AXES}},
    "gaps": {"type": "array", "items": {"type": "string"}}}}


def shrink(src, dst):
    image = Image.open(src).convert("RGB")
    image.thumbnail((1600, 1600))
    image.save(dst, quality=92)


def judge(target, x, y, names):
    with tempfile.TemporaryDirectory() as cwd:
        for src, name in ((target, "target"), (x, "X"), (y, "Y")):
            shrink(src, f"{cwd}/{name}.jpg")
        proc = subprocess.run(
            ["claude", "-p", PROMPT, "--model", MODEL, "--tools", "Read", "--allowedTools", "Read",
             "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
             "--output-format", "json", "--json-schema", json.dumps(SCHEMA, ensure_ascii=False)],
            capture_output=True, text=True, cwd=cwd, timeout=600, stdin=subprocess.DEVNULL)
    if proc.returncode:
        raise RuntimeError(proc.stdout[-500:] + proc.stderr[-500:])
    verdict = json.loads(proc.stdout)["structured_output"]
    for axis in verdict["axes"].values():
        axis["winner"] = names.get(axis["winner"], "同等")
    return {"order": names, **verdict}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--target", type=pathlib.Path, required=True)
    parser.add_argument("--a", type=pathlib.Path, nargs="+", required=True)
    parser.add_argument("--b", type=pathlib.Path, nargs="+", required=True)
    parser.add_argument("--out", type=pathlib.Path)
    args = parser.parse_args()
    if len(args.a) != len(args.b):
        parser.error("--a と --b の枚数を揃える")

    jobs = []
    for a, b in zip(args.a, args.b):
        jobs.append((args.target, a, b, {"X": "a", "Y": "b"}))
        jobs.append((args.target, b, a, {"X": "b", "Y": "a"}))
    with ThreadPoolExecutor(4) as pool:
        verdicts = list(pool.map(lambda job: judge(*job), jobs))

    summary = {}
    for axis in AXES:
        votes = [v["axes"][axis]["winner"] for v in verdicts]
        summary[axis] = {"result": votes[0] if len(set(votes)) == 1 else "保留",
                         "votes": {k: votes.count(k) for k in ("a", "b", "同等")}}
    result = {"judge": MODEL, "a": [p.name for p in args.a], "b": [p.name for p in args.b],
              "summary": summary, "verdicts": verdicts}
    text = json.dumps(result, ensure_ascii=False, indent=1)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
    for axis, s in summary.items():
        print(axis, s["result"], s["votes"])
    for v in verdicts:
        print(v["order"], v["gaps"])


if __name__ == "__main__":
    main()

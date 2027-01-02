#!/usr/bin/env python3
"""絵柄の文面と題材を結合し、Codex の画像生成へ渡す。

usage: tools/generate.py runs/<id> --subject subjects/<題材>.txt [--variants a] [-n 1]

runs/<id>/variants/<案>.txt を読み、画像を private/runs/<id>/<題材>/<案>-<番号>.png に置く。
案に {subject} があればその位置へ題材を入れ、なければ題材の後ろに絵柄を続ける。
生成役は空の一時ディレクトリで動き、目標画像も試行の経緯も受け取らない。
実際に渡った文面をセッション記録と照合し、違えば失敗として扱う。
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
CODEX_HOME = pathlib.Path(os.environ.get("CODEX_HOME", "~/.codex")).expanduser()
INSTRUCTION = (
    "組み込みの画像生成ツールを1回だけ呼び、<prompt> 内の文章を一字一句変えずに prompt 引数へ渡して"
    "画像を1枚生成する。補足・翻訳・整形・確認・再生成・ファイル操作は不要。\n<prompt>\n{}\n</prompt>\n"
)


def strings(node):
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for value in node.values():
            yield from strings(value)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value)


def passed_verbatim(thread_id, prompt):
    """画像生成ツールの呼び出しに、文面がそのまま入っているか。"""
    escaped = json.dumps(prompt, ensure_ascii=False)[1:-1]
    for path in glob.glob(str(CODEX_HOME / f"sessions/*/*/*/*{thread_id}.jsonl")):
        for line in open(path, encoding="utf-8"):
            for text in strings(json.loads(line)):
                if "image_gen" in text and "<prompt>" not in text and (prompt in text or escaped in text):
                    return True
    return False


def generate(prompt, out):
    started = time.time()
    with tempfile.TemporaryDirectory() as cwd:
        proc = subprocess.run(
            ["codex", "exec", "--skip-git-repo-check", "-s", "read-only",
             "-c", "model_reasoning_effort=low", "--json", "-"],
            input=INSTRUCTION.format(prompt), capture_output=True, text=True, cwd=cwd, timeout=600,
        )
    thread_id = None
    for line in proc.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "thread.started":
            thread_id = event["thread_id"]
    images = sorted((CODEX_HOME / "generated_images" / str(thread_id)).glob("*")) if thread_id else []
    verbatim = bool(thread_id) and passed_verbatim(thread_id, prompt)
    ok = len(images) == 1 and verbatim
    if ok:
        shutil.copy(images[0], out)
    return {"image": out.name, "ok": ok, "images": len(images), "verbatim": verbatim,
            "prompt_id": hashlib.sha256(prompt.encode()).hexdigest(),
            "image_id": hashlib.sha256(out.read_bytes()).hexdigest() if ok else None,
            "seconds": round(time.time() - started), "error": "" if ok else proc.stderr[-500:]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", type=pathlib.Path)
    parser.add_argument("--subject", type=pathlib.Path, required=True)
    parser.add_argument("--variants", nargs="*", help="省略時は全案")
    parser.add_argument("-n", type=int, default=1, help="1案あたりの枚数")
    parser.add_argument("--start", type=int, default=1, help="出力番号の開始値")
    args = parser.parse_args()
    if args.start < 1 or args.n < 1:
        parser.error("開始番号と枚数は正の整数")

    files = sorted((args.run / "variants").glob("*.txt"))
    if args.variants:
        files = [f for f in files if f.stem in args.variants]
    if not files:
        sys.exit("案がない: " + str(args.run / "variants"))
    out_dir = ROOT / "private/runs" / args.run.resolve().name / args.subject.stem
    out_dir.mkdir(parents=True, exist_ok=True)
    subject = args.subject.read_text(encoding="utf-8").strip()

    jobs = []
    for f in files:
        style = f.read_text(encoding="utf-8").strip()
        prompt = style.replace("{subject}", subject) if "{subject}" in style else subject + "\n\n" + style
        for i in range(args.start, args.start + args.n):
            out = out_dir / f"{f.stem}-{i}.png"
            if out.exists():
                sys.exit(f"既存の出力がある。試行を分ける: {out}")
            jobs.append((prompt, out))
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda job: generate(*job), jobs))

    version = subprocess.run(["codex", "--version"], capture_output=True, text=True).stdout.strip()
    log = {"generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "route": version, "subject": args.subject.stem, "results": results}
    with open(out_dir / "generation.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log, ensure_ascii=False) + "\n")
    print(json.dumps(log, ensure_ascii=False, indent=1))
    sys.exit(0 if all(r["ok"] for r in results) else 1)


if __name__ == "__main__":
    main()

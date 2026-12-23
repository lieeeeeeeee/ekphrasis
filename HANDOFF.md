# 引き継ぎ: backlit-cel

`private/targets/backlit-cel.png` の絵柄と仕上がりに、文章だけのプロンプトで近づけている。構図やキャラの見た目の一致は追わない。

## 現在地

改善の1周目 (`runs/2026-12-23-backlit-cel-3/`) を生成・判定し、ユーザーの選択を待っている。

- ベースの STYLE: `runs/2026-12-23-backlit-cel-3/variants/base.txt`
- 固定する CONTENT: `private/subjects/v8-content.txt`
- 比較画像: `private/runs/2026-12-23-backlit-cel-3/v8-content/compare-*.jpg`
- 見立て: `eye` と `paint` を採用、`line` を見送り。根拠は `runs/2026-12-23-backlit-cel-3/record.md`

## 次にやること

1. ユーザーが選んだ直しだけをベースに取り込み、`record.md` の「採否」に書く。
2. 改善の2周目を `runs/<日付>-backlit-cel-4/` で回す。最初の候補は、髪の縁の白い光を外し、肌と白い布の縁だけを白く飛ばす直し。
3. 線は、`line` と違う書き方で試す。

最大5周。2周続けて良くならなければ、STYLE を英語に組み替えるなど書き方ごと変える。

## 未解決

- `tools/judge.py` は、差が小さいと後に見せた案を選ぶ。1周目は12回中12回がそうだった。
- 完成後の絵柄の名前は、ユーザーが決める。

完成したら、このファイルを消す。

# 引き継ぎ: backlit-cel

`private/targets/backlit-cel.png` の絵柄と仕上がりに、文章だけのプロンプトで近づけている。構図やキャラの見た目の一致は追わない。

## 現在地

改善の10周を終え、ユーザーの最終判定を待っている。

- 完成候補の STYLE: `runs/2026-12-23-backlit-cel-12/variants/base.txt`
- 結果と残る差: `runs/2026-12-23-backlit-cel-12/record.md`
- 出発点との比較: `private/runs/2026-12-23-backlit-cel-12/v8-content/compare-*.jpg`
- 別の題材: `private/runs/2026-12-23-backlit-cel-12/subjects.jpg`

## 次にやること

合格なら、ユーザーが決めた名前で `styles/<絵柄>/style.md` に保存し、状態を「完成」にして、このファイルを消す。

続けるなら、残る差のうち長い髪の影の筋と虹彩から直す。線の揺れは3通りの書き方で動かなかった。

## 未解決

- `tools/judge.py` は、差が小さいと後に見せた案を選ぶ。改善の10周では総合112回中96回がそうだった。判定基準の見直しが要る。
- 題材に髪色の指定がないと、髪と瞳が紫に寄る。

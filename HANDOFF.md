# 引き継ぎ: backlit-cel を、語彙で書いた短い STYLE で仕上げる

ユーザーは50周目を不合格とした。同じ構図でも絵柄が違い、別のキャラは品質が低く、文が長すぎて語彙に圧縮されていない、という評価である。51周目から STYLE と CONTENT を捨てて書き直した。次は56周目の判定を受ける。手順は `docs/loop.md` に従う。

## 今の候補

- STYLE: `runs/2026-12-24-backlit-cel-56/variants/clear-ink.txt`
- 今のキャラの CONTENT: `private/subjects/v54-content.txt`
- 別のキャラ: `subjects/counter.txt`・`subjects/platform.txt`・`subjects/cafe.txt`
- 比較: `private/runs/2026-12-24-backlit-cel-56/compare.jpg` (目標と56周目)、`private/runs/2026-12-24-backlit-cel-56/before-after.jpg` (50周目と56周目)

合格なら、名前を決めて `styles/` に保存する。

## 書き方

- 完成済みの2つの絵柄と同じ形式で、画法の用語を見出しごとに短く並べる。
- 部品の寸法や配置を文で説明しない。差を直すときは、行を足さずに用語を置き換える。
- CONTENT も数文に収め、位置・割合・色番号を書かない。
- 今のキャラの CONTENT は、胸元まで覆う衣装にする。51周目で胸元を強調した絵になったため。

## 残る差

- 今のキャラ: 目標より目が鋭く、髪の色が鮮やか。袖のフリルと蝶結びが大きい。
- 頬の赤みが、目標より薄い。
- 男性の題材で、顎が長め。
- 目標の細かい粒子が出ない。粒子を書くと紙のざらつきになる。
- 肌の色が違うキャラは、まだ試していない。

`backlit-cel` が片付いたら、このファイルを消す。

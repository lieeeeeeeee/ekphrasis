# 引き継ぎ: porcelain-cutout の目の判定を受ける

9周目の合格後、目に絞って11〜15周目を回した。目は14周目が最も目標に近い。ユーザーの判定はまだ受けていない。

## 出発点

- 絵柄: `runs/2026-12-31-porcelain-cutout-14/variants/slim-arc.txt`
- 題材: `private/subjects/post-office-taupe-eyes.txt`
- 目標: `private/targets/porcelain-cutout.png`
- 顔の比較: `private/runs/2026-12-31-porcelain-cutout-15/faces.jpg` (目標、9周目、11〜15周目の順)
- 目の拡大: `private/runs/2026-12-31-porcelain-cutout-14/eyes.jpg` (上から目標、13周目、14周目)

## 14周目に残る差

| 見る所 | 目標 | 14周目 |
| --- | --- | --- |
| 頬 | 杏色 (約 `#FCDFD1`) | 桃色寄り (約 `#FEE2DA`)。15周目の1行で直る見込み |
| まつ毛の先 | 丸い | 尖る |
| 下の赤 | 虹彩の底に接する深紅の小さな三角 | 茶色で四角く崩れる |
| 虹彩の上の影 | 黒に赤が混ざる | 黒茶だけ |
| 赤い点 | 片目に3〜4個。輪だけの点もある | 2〜3個。塗りつぶした点だけ |

## 次にやること

1. ユーザーの判定を受ける。
2. 14周目の文に、15周目の頬の1行 (`Apricot-orange blush, yellower than pink, ...`) だけを移す。15周目のほかの書き換えは採らない。この組み合わせはまだ生成していない。
3. 棘の先を丸くする。13周目の `Each spike a fat little thorn, as wide as it is long, rounded tip` では丸くなった。14周目で足した `taller than the arc is thick` が尖らせたと見ている。
4. 背景を平らな紙面にする。題材 `private/subjects/post-office-stationery.txt` の `no room or scenery` を参考にする。
5. ユーザーの合格を受けてから、別の人物の題材で確かめ、名前を決めて保存する (`docs/loop.md` の「終了」)。

## 目の語で分かっていること

- 虹彩は `perfectly circular` と書く。モデルが少し縦長に描くため、目標 (わずかに縦長) に合う (ユーザーの判定)。
- 赤を強める語 (`saturated crimson red`、`bold wine-red streak`) を入れた15周目では、朱色が目の全体に広がり、底とペンの筋が消えた。
- 量は、太さや幅を他の部品と比べる語で合わせる。`broad` や `clearly warmer` は過剰になった (13周目)。
- 詳しくは `vocabulary.md` の「顔」の、`porcelain-cutout` を根拠に持つ行にある。

## ユーザーの判定

- 9周目でよい。ただし、目のデザインが目標と異なる。
- 全体の雰囲気は、1〜5周目では5周目が最も近い。

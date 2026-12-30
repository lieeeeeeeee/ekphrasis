# 引き継ぎ: porcelain-cutout の顔の形を目標に寄せる

目は14周目でユーザーの合格を受けた。次は顔の形 (輪郭と配置) に絞って直す。16周目から始める。

## 出発点

- 絵柄: `runs/2026-12-31-porcelain-cutout-14/variants/slim-arc.txt`
- 題材: `private/subjects/post-office-taupe-eyes.txt`
- 目標: `private/targets/porcelain-cutout.png`
- 顔の形の比較: `private/runs/2026-12-31-porcelain-cutout-14/face-shape.jpg` (左が目標、右が14周目)

目の文 (`[IRIS RENDERING]` と、`[ANATOMICAL RENDERING]` の白目・まぶた・まつ毛・瞳の行) は14周目のまま保つ。15周目は採らない。

## 顔の形の差

ユーザーは、どこが違うかを指定していない。次は並べて見た目測で、比は両目の目尻の間を1とした値。

| 見る所 | 目標 | 14周目 |
| --- | --- | --- |
| 目から顎先まで | 短い (約0.53) | 長い (約0.59) |
| 口から顎先まで | 短い (約0.19) | 長い (約0.25)。目から口まではほぼ同じ |
| 頬の幅 | 目尻のまつ毛が、頬の輪郭とほぼ同じ位置まで届く | 目尻の外に頬の余白が残る |
| 頬から顎の線 | 頬に丸みがあり、口の横から短く斜めに顎へ向かう | 耳の下から顎まで、長くまっすぐ下りる |
| 顎先 | 小さく、浅い角がある | 底が平らで幅がある |
| 耳 | 髪に半分隠れる | 大きく丸ごと見える |
| 首 | 髪と手に隠れ、短く見える | 長く見える |

今の文で顔の形を決めているのは `Broad cheeks, short softly angled chin, wide blank face.` の1行と、`Oversized eyes set wide apart` である。`wide blank face` が頬の余白を招いていると見ている (未確認)。

## 次にやること

1. 口の下を短くし、頬の幅を目尻に合わせる。`vocabulary.md` の「顔」では、別の絵柄 (`backlit-cel`) で次の語が効いた。
   - `Mouth to chin is shorter than eyes to mouth`: 頬と顎が縦に短くなる。
   - `soft cheeks curving into a small, blunt, rounded chin`: 顎が丸くなり、間延びしない。
   - `narrows steadily from the eyes to the chin` は、長くなりすぎて顎がV字に尖るため避ける。
2. 14周目の文に、15周目の頬の1行 (`Apricot-orange blush, yellower than pink, ...`) だけを移す。この組み合わせはまだ生成していない。
3. 目に残る小さな差を直す。まつ毛の先が尖る (目標は丸い)。下の赤い三角が茶色で四角く崩れる。
4. 背景を平らな紙面にする。題材 `private/subjects/post-office-stationery.txt` の `no room or scenery` を参考にする。
5. ユーザーの合格を受けてから、別の人物の題材で確かめ、名前を決めて保存する (`docs/loop.md` の「終了」)。

## 目の語で分かっていること

- 虹彩は `perfectly circular` と書く。モデルが少し縦長に描くため、目標 (わずかに縦長) に合う (ユーザーの判定)。
- まつ毛の先は、13周目の `as wide as it is long, rounded tip` では丸くなった。14周目で足した `taller than the arc is thick` が尖らせたと見ている。
- 赤を強める語 (`saturated crimson red`、`bold wine-red streak`) を入れた15周目では、朱色が目の全体に広がり、底とペンの筋が消えた。
- 詳しくは `vocabulary.md` の「顔」の、`porcelain-cutout` を根拠に持つ行にある。

## ユーザーの判定

- 9周目でよい。ただし、目のデザインが目標と異なる。
- 目は14周目で合っている。次は顔の形を調整する。
- 全体の雰囲気は、1〜5周目では5周目が最も近い。

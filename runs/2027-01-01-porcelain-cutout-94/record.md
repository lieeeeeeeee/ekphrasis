# 2027-01-01 porcelain-cutout 94周目: 輪郭の3行を冒頭へ移す

出発点は93周目の `doll-head-dip`。

- **方針:** 無地の頭で効いた置き場所 (`runs/2027-01-01-porcelain-cutout-hollow-ablation` の e) を、本番で使う。
- **書き換えた所:**
  - 輪郭の3行を `[ANATOMICAL RENDERING]` から、`[LINEWORK]` の前の `[HEAD SHAPE]` へ移した。
  - `[NEGATIVE]` に `One even arc from eye to chin, straight cheek line, flat cheek line, V-shaped jaw.` を足した。
  - 題材の `visible in one line from the outer lashes to the chin` を `fully visible from the outer lashes to the chin` に替え、`private/subjects/post-office-cheek-line-open.txt` に保存した。
- **枚数:** 3枚。

## 結果

頬の幅は目標に並ぶ。へこみは出ず、顔が縦に短くなりすぎる。

| 見る所 (目尻の間を100%とする) | 目標 | 91周目 | 93周目 | 94周目 |
| --- | --- | --- | --- | --- |
| 同じ文の絵どうしのずれ (平均 / 最大) | - | 1.5% / 1.9% | 4.7% / 6.9% | 2.5% / 3.5% |
| 目標の線とのずれ | - | 2.2〜3.0% | 2.8〜5.1% | 3.6〜7.1% |
| へこみの深さ (画面左) | 2.3% | 0〜0.4% | 0% | 0% |
| 顔幅 (目尻から20%下 / 30%下) | 81% / 70% | 85〜92% / 76〜81% | 83〜93% / 68〜82% | 78〜81% / 57〜67% |
| 目尻から顎先までの高さ | 51% | 48〜49% | 42〜51% | 39〜45% |

- 冒頭に置くと `short lower third, small chin` も強く効き、顔が縮んだと見る。
- 虹彩が大きく、縦長になった。瞳孔も縦長になる。

比較は `private/runs/2027-01-01-porcelain-cutout-94/` の `faces-raw.png` と `outline-diff-all.png` にある。

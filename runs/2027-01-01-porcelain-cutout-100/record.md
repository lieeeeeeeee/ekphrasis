# 2027-01-01 porcelain-cutout 100周目: 頬の折り返しと顎への線を丸くする

土台は99周目の `c-level-slope`。題材は同じ。

- **方針:** 角ばった折り返しと、顎へまっすぐ落ちる線を丸くする。
- **案:** 2案を3枚ずつ。
  - `a-bun`: 2段目の `low-hanging cheek` に `round as a little steamed bun, turning in one full, wide curve` を足した。
  - `b-bowed`: 3段目を `a broad, nearly level underside, bowed softly outward like the underside of a spoon` に替え、`[NEGATIVE]` に `straight slope to the chin, pointed corner at the cheek` を足した。

## 結果

ユーザーの判定: 「100でいいよ」。`b-bowed` を次の土台にする。AIは、へこみと安定を失うため採らないと判断していた。

`a-bun` は目で見ただけで、角ばりが残り、測っていない。`b-bowed` は2枚で顎が丸くなるが、へこみと安定を失う。

| 見る所 (目尻の間を100%とする) | 目標 | 99周目 c | 100周目 b (3枚) |
| --- | --- | --- | --- |
| 同じ文の絵どうしのずれ (平均 / 最大) | - | 2.3% / 3.3% | 3.3% / 4.7% |
| 目標の線とのずれ | - | 1.2%、1.3%、2.3% | 1.1%、1.1%、4.2% |
| へこみの深さ (画面左) | 2.3% | 1.0〜1.2% | 1.6%、0.3%、0.1% |
| 顔幅 (目尻から20%下 / 30%下) | 81% / 70% | 80〜85% / 69〜72% | 78〜89% / 67〜78% |
| 目尻から顎先までの高さ | 51% | 50〜55% | 51〜57% |
| 頬の丸みの終わりから顎先までの落差 | 22% | 29〜31% | 26〜29% |

- 3枚目は顔が長く広い。目の筋と杏色の底も崩れた。

比較は `private/runs/2027-01-01-porcelain-cutout-100/` の `faces-76-100.png` と `outline-diff-all.png` にある。

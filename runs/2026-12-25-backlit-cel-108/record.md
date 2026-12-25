# 2026-12-25 backlit-cel 108周目: 虹彩の色を、瞳の色に合わせて決める

出発点は106周目の `ink-curls`。生成は、同じ題材 (`v95-content`) で2枚、`strawberry-alice` で1枚。

- **方針:** 107周目で見つかった、緑の瞳への桃色の漏れを止める。紫のキャラの虹彩は変えない。
- **書き換えた所:** 色の直接の指定を、瞳の色に対する相対的な指定に替えた。地は `shifted toward its cooler neighbor hue`、光は `in a vivid, paler tint of the same iris color`、十字の光のにじみは `iris-colored glow`。`[NEGATIVE]` は `colors foreign to the iris, scenery or flowers inside the irises, colored pupil` にした。

## 結果

| | 目標 | 70周目 | 1枚目 | 2枚目 |
| --- | --- | --- | --- | --- |
| ほぼ黒の面積 | 3.2% | 4.5% | 3.8% | 3.6% |
| ほぼ白の面積 | 13.8% | 7.8% | 13.6% | 12.2% |
| 明るさの中央値 | 0.74 | 0.65 | 0.77 | 0.74 |
| 平均彩度 | 0.28 | 0.29 | 0.28 | 0.30 |

- 紫のキャラは、2枚とも106周目の虹彩・髪・頬・輪郭を保った。
- 緑の瞳は、緑の濃淡だけで光るようになった。瞳孔は出る。
- 目標と並べて見劣りしない水準と見て、ここで止める。この文面を完成の候補とし、ユーザーの判定を待つ。

残る差は `HANDOFF.md` にまとめた。

比較は `private/runs/2026-12-25-backlit-cel-108/` の `set.jpg` (左上から目標・1枚目・2枚目・金髪のキャラ)、`iris.jpg` (上から目標・106周目・108周目の3枚)、`all-rounds.jpg`。

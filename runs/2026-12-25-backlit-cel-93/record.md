# 2026-12-25 backlit-cel 93周目: 髪の影を青紫へ寄せ、頭の傾く向きを決める

出発点は92周目の `violet-hair-shadows`。生成は1枚。ユーザーの承認を得て、色と姿勢の2か所を一度に直した。

- **方針 (色):** 赤紫に寄った髪を青みのある紫へ戻し、一番奥の重なりだけを締める。
- **方針 (姿勢):** 題材の文が `Tilted head` だけで、向きが決まっていなかった。58〜92周目の38枚は、右への傾きが14枚、左が24枚。向きと程度を書く。
- **書き換えた所:** 髪の影を `in a deep shade shifted toward cool blue-violet ..., sinking to near-black violet only in the deepest overlaps` にし、`[NEGATIVE]` の `Black hair shadows` を外した。題材の `[ACTING]` を `Head tilted slightly toward the right edge of the image, the eye on the right sitting a little lower` にした (`private/subjects/v93-content.txt`)。

## 結果

| | 目標 | 92周目 | 93周目 |
| --- | --- | --- | --- |
| ほぼ黒の面積 | 3.2% | 1.4% | 4.1% |
| ほぼ白の面積 | 13.8% | 14.0% | 5.0% |
| 明るさの中央値 | 0.74 | 0.75 | 0.69 |
| 頭の傾き (両目の線) | 右に約12度 | 左に約8度 | 右に約23度 |

- 髪の影が青紫になり、髪全体も紫に戻った。影の奥の締まりも戻った。
- 白の面積が大きく減り、画面が少し暗くなった。明るい面の文は変えていない。
- 頭は指定どおり右へ傾いたが、`slightly` と書いても目標の倍近く傾いた。
- 虹彩の下側が赤橙に寄り、目標から離れた。髪の右側の青紫の帯は残る。
- 目は小さいまま。顎の先が尖る。

比較は `private/runs/2026-12-25-backlit-cel-93/full-target-92-93.jpg` (左から目標・92周目・93周目)。

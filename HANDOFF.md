# 引き継ぎ: backlit-cel の陰影・線・骨格を直す

構成は、57周目で完成済みの絵柄と同じにそろえた (`docs/loop.md` の「プロンプトの構成」、ADR-007)。次は、ユーザーが挙げた差を `docs/loop.md` の順に直す。

## ユーザーの指摘 (56周目までの出力)

絵柄は不合格で、目標にたどり着く見込みが見えないという評価。

| 指摘 | 妨げになっていそうな STYLE の記述 (未検証) |
| --- | --- |
| 顔が大きい | `[ANATOMICAL RENDERING]` の `moe-style face`、`full smooth cheek contour`。頭と体の比率は書いていない |
| 骨格に緩急がない | 首・肩・関節の描き方を書いていない |
| 陰影がのっぺりしている。目標は緩急がある | `Crisp flat cel shading`、`Flat, nearly shadowless skin rendering`、`Even frontal fill` |
| 目標はコントラスト比の差が激しい | `High-key`、`overexposed airy background` |
| 線に強弱がない | `pronounced thick-to-thin tapering` は既にあるが、足りない |

## backlit-cel の現在地

- STYLE: `runs/2026-12-24-backlit-cel-57/variants/restructured.txt`
- CONTENT: `private/subjects/v57-content.txt`。別のキャラは `subjects/counter.txt`・`subjects/platform.txt`・`subjects/cafe.txt`
- 比較: `private/runs/2026-12-24-backlit-cel-57/compare.jpg` (上段が目標・56周目・57周目、中段が56周目、下段が57周目)

## 分かっていること

- 50周目 (STYLE 約1200語、CONTENT 63行) は不合格。絵柄が目標と違い、別のキャラは品質が低く、文が語彙に圧縮されていないという評価だった。
- 57周目で新しく出た差は、今のキャラの前髪が細く割れたことと、背中側に不自然な丸い肌が出たこと。
- その他の残る差: 今のキャラの目が鋭い。髪が赤みに寄る。頬の赤みが薄い。男性の顎が長め。細かい粒子が出ない (書くと紙のざらつきになる)。
- 胸元を強調した絵になったことがある (51周目)。今のキャラの衣装は、胸元まで覆う形で書く。
- 肌の色が違うキャラは、まだ試していない。

`backlit-cel` が片付いたら、このファイルを消す。

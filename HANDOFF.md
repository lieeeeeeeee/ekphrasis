# 引き継ぎ: backlit-cel の STYLE を大胆に変えて絵柄に近づける

## 次のセッションの進め方 (ユーザーの指示)

- CONTENT は `private/subjects/v58-content.txt` に固定する。`docs/loop.md` の「STYLE と CONTENT の両方を書き換える」より、この指示を優先する。
- STYLE は、どれだけ大きく変えてもよい。今の文を守らず、大胆に変えて、少しでも目標の絵柄に近づける。見出しの構成 (ADR-007) は保つ。
- 絵柄だけを見て比べる。顔の大きさと骨格は、画面内の位置ではなく、頭・目・肩・首の比率と形の描き方で見る。
- `v58-content.txt` は、57周目の CONTENT から絵柄の指定を除いたもの (まだ生成していない)。除いたのは、顔への均一な光、腕・肩・フリルの白飛び、狭い肩と細い腕、背景のぼかし。必要な描き方は STYLE に書く。
- 57周目の STYLE には、題材の指定が混ざっている。`Tonal ombre ... deep crown to dusty pale ends` は今のキャラの髪色、`long, shallow windswept arcs` の `long` は髪の長さに当たる。書き直すときに除く。

次は、下の指摘を `docs/loop.md` の順に直す。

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
- CONTENT: `private/subjects/v58-content.txt`
- 題材: 合格するまでは、今のキャラだけで回す。別のキャラの画像と題材の文は、出来が悪く手本にならないため、ユーザーの判断で消した。
- 比較: `private/runs/2026-12-24-backlit-cel-57/compare.jpg` (左から目標・56周目・57周目)

## 分かっていること

- 50周目 (STYLE 約1200語、CONTENT 63行) は不合格。絵柄が目標と違い、別のキャラは品質が低く、文が語彙に圧縮されていないという評価だった。
- 57周目で新しく出た差は、前髪が細く割れたことと、背中側に不自然な丸い肌が出たこと。
- その他の残る差: 今のキャラの目が鋭い。髪が赤みに寄る。頬の赤みが薄い。細かい粒子が出ない (書くと紙のざらつきになる)。
- 胸元を強調した絵になったことがある (51周目)。今のキャラの衣装は、胸元まで覆う形で書く。
- 肌の色が違うキャラは、まだ試していない。

`backlit-cel` が片付いたら、このファイルを消す。

# 語彙

表現を書くと何が起きるかの記録。画像生成は ChatGPT 系のモデルで確かめている。

根拠の「引き継ぎ」は、Claude Web 版で進めた第1〜8版の記録を指す。第1〜7版は画像が残っておらず、再確認できない。

## 確度

| 確度 | 意味 |
| --- | --- |
| 候補 | 1つの題材でだけ見えた、または元の画像で再確認できない |
| 確認済み | 別の題材か絵柄でも同じ効果が出た |
| 撤回 | 再現しなかった。同じ試行を避けるために残す |

## 書き方

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| 英語のカンマ区切り | 同じ内容の日本語の文より、9軸中8軸で目標に近い | 1つの内容での比較 | 候補 | `runs/2026-12-23-backlit-cel-1` |
| 強い形容を単独で使う | 絵全体がその方向へ振れる | 目標が極端な絵柄なら有効 | 候補 | 引き継ぎ |
| 位置・個数・16進数を足し続ける | 個々のズレは減る | 絵としての品質は上がらない | 候補 | 引き継ぎ |

## 線

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| 濃い<色>の輪郭線 | 線に色が付く | 髪までその色に寄る | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `broken lines`, `uneven line weight` | 線がかすれて途切れる | 滑らかな絵柄から離れる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `ink pooling only at ... mouth corners` | 口角に黒い点が溜まる | 口角の点が目立ちやすい | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| くっきりした線画 | 線が太く均一になる | 塗りも平坦になる | 候補 | 引き継ぎ |

## 塗り・質感

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `visible opaque brushstrokes`, `hand-painted finish` | 画面全体に乾いた筆跡が出る | 不透明水彩に寄る。拡大で見える程度の筆跡には強すぎる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `flat bright skin with almost no shading` | 肌が明るく平らになる | 画面全体の暗部が浅い出力と同時に出た | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| セル塗りを土台に、グラデーションと光を重ねる | 塗りが極端に振れない | 鼻に菱形のツヤが出やすい | 候補 | 引き継ぎ、`runs/2026-12-23-backlit-cel-1` |
| `hard-edged blocking`, `gradient-free flat planes` | 影が角ばった平らな面になる | 長い文面の中の一部で、単独では試していない | 確認済み | `runs/2026-12-23-bleached-webtoon-1` |
| 高精細、ゲームのイベントCG | 厚塗りに寄る | 細い毛と装飾が増えすぎる | 候補 | 引き継ぎ |

## 光・色

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `hair darker at the roots and lighter at the tips` | 毛先へ明るく色が移る | 題材の髪色も2色になる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `backlit, blown-out white rims on skin and white cloth` | 縁が白く飛ぶ | 光がにじみ、輪郭が溶けやすい | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `overexposed backlighting`, `bleached light facets` | 光が角ばった白い面として落ちる | 長い文面の中の一部で、単独では試していない | 確認済み | `runs/2026-12-23-bleached-webtoon-1` |
| `subtle warm ochre-ecru accents`, `desaturated analogous harmony` | 全体が低彩度の黄土色・生成り色に寄る | 花など題材の色も寄る | 確認済み | `runs/2026-12-23-bleached-webtoon-1` |
| <色>の光がにじむ | もやがかかる | 画面全体がその色に染まる | 候補 | 引き継ぎ |

## 顔

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `tiny dot nose` | 鼻が小さな点だけになる | なし | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `irregular color blotches inside the irises` | 虹彩が色の面に割れる | 多角形の宝石風になる。日本語の文では虹色になる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `wide soft blush` | 頬が広く赤くなる | 斜線が付く | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `lineless white-specular nose` | 鼻が線のない白い光だけになる | 顔の大きい構図では菱形に目立つ | 確認済み | `runs/2026-12-23-bleached-webtoon-1` |
| `minimal micro-blush ticks` | 頬に短い線が数本だけ入る | なし | 確認済み | `runs/2026-12-23-bleached-webtoon-1` |
| `No solid fills or tonal blocking in the eyes` | 瞳の塗りが薄くなる | 瞳の色を書かないと灰色に抜ける | 候補 | `runs/2026-12-23-bleached-webtoon-1` |
| `unoutlined micro-dot mouth` | 口が小さくなる | 笑顔では線で描かれる | 候補 | `runs/2026-12-23-bleached-webtoon-1` |
| 星形・十字のきらめき | 五角の星、大きな十字が描かれる | 位置・大きさ・数まで書く | 候補 | 引き継ぎ |

## 未検証の問い

- 16進数の色指定は、言葉だけの指定よりどこまで効くか。
- 絵柄の文は、題材の前と後ろのどちらに置くと効くか。
- 絵柄の語句を何個まで足すと、互いに弱め合うか。

# bleached-webtoon

- 状態: ユーザーの判定待ち (手持ちのプロンプトの原文)
- 生成: 2026-12-23、Codex CLI 0.179.0 の画像生成

## プロンプト

`{subject}` を題材の文に置き換える。人物を描くときは、題材に瞳の色を書く。

```text
Generate an illustration using the following STYLE and CONTENT specifications together.
Apply STYLE as a reusable visual language and CONTENT as the exclusive source of subject identity, physical attributes, objects, setting, and composition.
Preserve all specified visual characteristics and their intended application targets.

[STYLE]

Korean webtoon illustration.
Editorial illustration, planar style.
Matte finish.

[LINEWORK]
Fine tapered calligraphic linework with subtle weight modulation, crevice occlusion pooling.
Freehand micro-wobble, occasional overlapping double-strokes, lost-and-found open contours.
Organic gesture curves with localized stepped graphic lines.
Very sparse primary-fold interior lines subordinate to outer contours.
Adaptive multi-zone color tracing.
Simplified hand and prop linework with minimal internal detail.

[RENDERING]
Unoutlined tonal plane boundaries, hard-edged blocking.
Multi-tiered tonal patchwork, gradient-free flat planes, bleached light facets.
Hair rendered as broad unified graphic masses with minimal strand-level detail.
Loose freehand sketch treatment where specified.
Illegible pseudo-glyph stroke-scribbles where text is depicted.

[LIGHTING]
Overexposed backlighting, clipped white highlights, contour-dissolving halation.
Compressed high-key ambient values.

[COLOR]
Subtle warm ochre-ecru accents, desaturated analogous harmony.

[ANATOMICAL RENDERING]
Soft-cornered angular knuckle rendering.
Uncleaned first-pass eye contours, loosely retraced eyelids, unfilled lash strokes.
No solid fills or tonal blocking in the eyes.
Reddish orbital flush, lineless white-specular nose, unoutlined micro-dot mouth.
Flat skin rendering, minimal micro-blush ticks.

[IRIS RENDERING]
Broken freehand rim, irregular flat tonal facets, uneven inked pupil, angular white catchlight.

[NEGATIVE]
Photorealism, 3D rendering.
Logos, watermarks, extraneous text, unrelated symbols, legible text, legible numerals.
Unnecessary props, excessive ornamentation, decorative clutter.
Almond-shaped eyes, extended eyeliner.
Visual noise, jagged outlines.
Malformed anatomy.

[END STYLE]


[CONTENT]

{subject}

[END CONTENT]
```

## 作例

| ベランダ | カフェ |
| --- | --- |
| ![ベランダで水をやる女性](examples/balcony.webp) | ![カフェの女性](examples/cafe.webp) |

| 机 | 港町 |
| --- | --- |
| ![机の上の静物](examples/desk.webp) | ![坂の上から見た港町](examples/harbor.webp) |

ベランダの題材は `examples/balcony.txt`、ほかの3つは `subjects/` にある。

## 特徴

| 軸 | 特徴 |
| --- | --- |
| 線 | 細く揺れる線。まぶたや器の縁に二重の線が残る。塗りに合わせて線の色が変わる |
| 明暗の幅 | 黒に近い所がなく、全体が明るい側に寄る。濃い服だけが重しになる |
| 影の形 | 境目の硬い、角ばった平らな面。ぼかしがない |
| 光 | 白く飛ぶ逆光。光が角ばった白い面として肌・布・床に落ちる |
| 描き込みの強弱 | 髪は大きな面でまとめ、背景ほど色と線が薄くなる |
| 顔の描き方 | 白い光だけの鼻、小さな口、目の周りの赤み、頬の短い線 |
| 質感 | つやのない平らな塗り |
| 色の傾向 | 低彩度で、黄土色と生成り色に寄る |

## 残る差

気に入っている出力2枚と比べた差。

1. ベランダの髪が銀灰色ではなく、全体に薄紫へ寄る。
2. 線の色がやや薄く、輪郭の締まりが弱い。
3. 瞳の色を書かない題材では、瞳が灰色に抜け、鼻の白い光が大きく出る。

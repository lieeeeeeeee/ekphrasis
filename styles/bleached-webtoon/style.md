# bleached-webtoon

- 状態: 完成

## プロンプト

`{subject}` を題材の文に置き換える。題材の例は `examples/balcony.txt` にある。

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

| ベランダ | 玄関 |
| --- | --- |
| ![ベランダで鉢植えに水をやる女性](examples/balcony.webp) | ![玄関で靴を履く女性](examples/entrance.webp) |

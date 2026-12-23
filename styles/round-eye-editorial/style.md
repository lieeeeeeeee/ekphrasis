# round-eye-editorial

- 状態: 完成

## プロンプト

`{subject}` を題材の文に置き換える。題材の例は `examples/silver-portrait.txt` にある。

```text
Generate an illustration using the following STYLE and CONTENT specifications together.
Apply STYLE as a reusable visual language and CONTENT as the exclusive source of subject identity, physical attributes, objects, setting, and composition.
Preserve all specified visual characteristics and their intended application targets.

[STYLE]

Cute, stylized anime editorial illustration.
Curvilinear shape language, soft shape stylization, selective detail.
Matte finish.
Soft tonal masses with crisp accents.

[LINEWORK]
Fine sketchy lineart with subtle pressure variation.
Fluid tapered strokes.
Sweeping macro hair silhouettes, minimal internal segmentation.
Localized stepped graphic lines.
Fine interior detailing for garment seams, lace edges, and hardware.
High-contrast chromatic linework.

[RENDERING]
Contour-defined forms, cel shading.
Simplified flat tonal masses, visible brushstrokes.
Unified planar hair masses with low-frequency subdivision.
Large connected hair shapes, strand detail suppressed.
Illegible pseudo-glyph stroke-scribbles where text is depicted.

[LIGHTING]
Diffused lighting, localized specular highlights, restrained halation.
Expanded tonal range, hard-edged cast shadows, deep contact shadows.

[COLOR]
Subtle warm ochre-ecru accents, desaturated analogous harmony.

[ANATOMICAL RENDERING]
Soft-cornered angular knuckle rendering.
Oversized round anime eyes.
Bold upper eyelid contours, interrupted lower eyelid contours.
Dense fine upper lashes, lower lash cluster below iris.
Reddish orbital flush, tiny arched line mouth.
Round flat peach nose blush, dot nostril.
Flat skin rendering, wide soft blush with fine hatch lines.

[IRIS RENDERING]
Large round irises.
Sketchy dark limbal ring, large round pupil.
High-contrast asymmetric flat tonal patches.
Pinpoint top catchlight, tiny pointed glint at iris base.

[NEGATIVE]
Photorealism, 3D rendering.
Logos, watermarks, extraneous text, unrelated symbols, legible text, legible numerals.
Unnecessary props, excessive ornamentation, decorative clutter.
Almond-shaped eyes, extended eyeliner, pointed eye corners.
Visual noise, jagged outlines.
Malformed anatomy.
Strand-by-strand hair rendering, excessive lock subdivision, filamented hair breakup.

[END STYLE]

[CONTENT]

{subject}

[END CONTENT]
```

## 類似形: 控えめな頬

頬の赤みを、広いぼかしと斜線から、数本の短い線に変える。違いは `[ANATOMICAL RENDERING]` の最後の1行だけ。

置き換え前:

```text
Flat skin rendering, wide soft blush with fine hatch lines.
```

置き換え後:

```text
Flat skin rendering, minimal micro-blush ticks.
```

## 類似形: 寒色と細い毛束

色を寒色に寄せて肌を白に近づけ、髪の大きな面を細いリボン状の束に分け、耳に赤みを足す。違いは次の5か所。`-` の行を `+` の行に置き換え、`-` のない `+` の行は直前の行の後ろに足す。

```diff
 [STYLE]
-Cute, stylized anime editorial illustration.
+Cute, stylized 2D hand-drawn anime editorial illustration.

 [LINEWORK]
-Sweeping macro hair silhouettes, minimal internal segmentation.
+Sweeping macro hair silhouettes.

 [RENDERING]
-Unified planar hair masses with low-frequency subdivision.
+Unified planar hair masses split into thin ribbon locks.

 [COLOR]
-Subtle warm ochre-ecru accents, desaturated analogous harmony.
+Muted cool palette, near-white skin tone.

 [ANATOMICAL RENDERING]
 Flat skin rendering, wide soft blush with fine hatch lines.
+Simplified coral-flushed ears.
```

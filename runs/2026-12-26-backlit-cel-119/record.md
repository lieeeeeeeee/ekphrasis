# 2026-12-26 backlit-cel 119周目: 露出の用語で白を戻す

出発点は118周目の `lexicon`。生成は `v115-content` で4枚、`strawberry-alice` で2枚。

- **方針:** 圧縮で失われた白飛びと、肌の明るさを戻す。
- **書き換えた所:** 光・色・肌・被写界深度の8行を、同じ長さの用語に入れ替えた。主な語は `High-key backlight`、`Broad blown-out white planes`、`overexposed melted background`、`Shadowless ivory-cream skin`。

## 結果

- ほぼ白は14.5〜18.0%になり、目標の13.8%に並んだ。肌の茶色みも消えた。
- 彩度が0.20〜0.22に落ちた (目標0.28)。ほぼ黒も0.8〜1.5%に減った (目標3.2%)。金髪の題材では、背景と髪が淡く抜けた。`High-key` と `overexposed` が強いとみる。
- 頭は4枚とも右へ傾いた。
- 目は切れ長のまま。瞳の割れた光も戻らない。

比較は `private/runs/2026-12-26-backlit-cel-119/` の `set.jpg` (左上から右へ、目標・118周目の2枚目・119周目の4枚) と `alice.jpg` (上段が118周目、下段が119周目)。

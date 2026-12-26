# 2026-12-27 backlit-cel 189周目: 太くなった輪郭線を細く戻す

出発点は187周目の `lineless-bokeh`。

- **方針:** ユーザーの指摘は「184以降線画が太くなっている」。`v186-content` の顎の線は、187周目で太い黒になっていた。
- **書き換えた所:** `Ink on the figure and foreground only, background entirely lineless` を `Background entirely lineless` に、`Solid black ink wedges behind the neck, at the hair roots, under cloth` を `Small solid black ink accents only in the deepest hair hollows and under cloth` に、`Smooth jawline` を `Smooth jawline, hair-thin sepia-brown contour, fading out in places` に替えた。
- **枚数:** 題材ごとに1枚ずつ生成した。

## 結果

`v186-content` の顎の線は、183周目より細い焦げ茶に戻った。金髪の顎と髪の線も、黒から茶へ変わった。パン屋の顎の線は黒いまま。どの題材でも、線は途切れない。3行を同時に変えたため、どれが効いたかは分けていない。

副作用として、ほぼ黒が減った (`v186-content` は2.0%から1.3%、金髪は1.7%から0.9%、目標3.2%)。`v186-content` の毛先は、187周目より束が目立つ。背景の文字のぼけも少し弱い。1枚ずつなので、揺れとは分けていない。

線は目標に近づいたため、次の周の出発点にする。

比較は `private/runs/2026-12-27-backlit-cel-189/` の `set.jpg` (各段の左から、目標・187周目・189周目) と `jaw.jpg` (上段の左から、目標・183・187・189周目の顎。下段の左から、金髪の187・189周目、パン屋の187・189周目)。

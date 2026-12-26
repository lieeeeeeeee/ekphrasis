# 2026-12-27 backlit-cel 191周目: 線の細さを顎の行から外し、輪郭全体の行に書く

出発点は189周目の `sepia-jaw`。パン屋の題材は `bakery-no-linework`。

- **きっかけ:** ユーザーの判定。189周目は「顔の形が変化している」。
- **方針:** 線の指定を顎の行から外して顔の形を戻し、輪郭の細さをどの題材にも効かせる。
- **書き換えた所:** 顎の行を `Smooth jawline` に戻した。`Contour color one shade deeper than the surface it borders, sepia on any skin tone` と `Outer contours hair-thin, as thin as interior lines, on figure, clothing and props alike, broken here and there` を書き、`[NEGATIVE]` に `heavy silhouette contours` を足した。
- **枚数:** 題材ごとに1枚ずつ生成した。

## 結果

`v186-content` の顔は、189周目の短く横に広い形から、187周目に近い縦の長さと顎の細さに戻った。パン屋の顎・腕・服の輪郭は、細い焦げ茶になった。副作用として、`v186-content` のほぼ黒が1.3%から0.1%へ減り、髪の奥とまつ毛の締まりが消えた。線も均一に淡い。

比較は `private/runs/2026-12-27-backlit-cel-191/` の `set.jpg` (上2段は左から、目標・189周目・191周目。下段は左から、189・190・191周目) と `crops.jpg` (上段は左から、目標・187・189・191周目。下段は左から、161周目と、パン屋の189・190・191周目)。

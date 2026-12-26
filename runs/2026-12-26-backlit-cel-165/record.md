# 2026-12-26 backlit-cel 165周目: 小物を平らに単純にし、背景をぼかす

出発点は164周目の `thin-contours`。生成は `subjects/strawberry-alice.txt` で1枚。

- **方針:** 小物・布・背景の描き込みを減らし、161周目の平らな面と、ぼけた背景にそろえる。
- **書き換えた所:** 冒頭の `selective detail` を `sparse detail` に替えた。`[RENDERING]` に `Flat, untextured cel color on every surface, one shadow tone` と `Props and ornaments simplified to a few plain shapes` を足し、背景の行を `Large-aperture blur behind the figure: big, soft, bright color patches, no readable outlines` に替えた。`[NEGATIVE]` に `Material texture, intricate ornament, busy patterns, crowded detail` と `detailed background` を足した。

## 結果

- 背景がぼけ、葉と花が大きな色の面になった。苺と葉は、物と分かる形が残る。
- 食器・菓子・布が平らな面になり、柄の数も減った。境目の密度は17.3%から11.5%へ下がり、161周目 (12.0%) に並んだ。
- 虹彩が暗い地と下の光に寄り、十字の光も出た。
- 髪の筋と、一本ずつほどける毛先が減った。
- ほぼ白が4.5%、ほぼ黒が0.8%で、161周目 (10.8%、2.2%) より少ない。腕の白飛びがない。

比較は `private/runs/2026-12-26-backlit-cel-165/set.jpg` (161周目・164周目・165周目)。

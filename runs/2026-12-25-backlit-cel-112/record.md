# 2026-12-25 backlit-cel 112周目: 小さい顔の指定を外し、頭を大きめに書く

出発点は111周目の `face-width-shoulders`。生成は `v95-content` で2枚、`strawberry-alice` で2枚。

- **方針:** 顔が目標より小さいために肩が広く見えるので、頭と顔を大きくする。
- **書き換えた所:** 輪郭の行から `Petite` を外し、前に `Generously sized head on a small, slender body, the head with its hair nearly as wide as the whole shoulder line` を足した。`[NEGATIVE]` に `Small head on a wide body, realistic head-to-body ratio` を足した。

## 結果

両目の端から端までを1とした肩幅。111・112周目は、目の端の取り方を白目の外端にそろえて測り直した。金髪は袖の外側までで、目標とは比べられない。

| | 目標 | 108周目 | 111周目 | 112周目 |
| --- | --- | --- | --- | --- |
| 紫のキャラ | 1.8 | 2.3 / 2.2 | 2.1 / 2.1 | 2.2 / 2.1 |
| 金髪のキャラ (袖を含む) | - | 3.7 | 3.1 / 3.7 | 3.4 / 3.0 |

- 金髪のキャラは、頭が大きく肩が細く見えるようになった。
- 紫のキャラは111周目からほぼ変わらない。108周目よりは狭いが、目標には届かない。
- 目つき、頬、髪の色は保たれた。

比較は `private/runs/2026-12-25-backlit-cel-112/set.jpg` (左上から右へ、目標・112周目の2枚・108周目の金髪・112周目の金髪2枚)。

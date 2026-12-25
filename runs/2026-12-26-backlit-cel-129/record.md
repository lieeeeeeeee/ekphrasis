# 2026-12-26 backlit-cel 129周目: 圧縮した肩の文に、残りの指定を足す

出発点は121周目の `soft-tareme`。生成は `v115-content` で4枚、`strawberry-alice` で2枚。STYLE は314語。

- **方針:** 126周目との差を埋めるため、圧縮で落とした指定を短く足す。
- **書き換えた所:** 体の行を `Large face and hair, visibly smaller, narrower body`、`Head nearly as wide as the whole shoulder line`、`Narrow, gently sloping shoulders, clothes included`、`Slender neck, thin arms and wrists, slight flat torso` にし、`[NEGATIVE]` の `Broad shoulders` を `Small head on a wide body, realistic body proportions` にした。

## 結果

両腕の外側の間を、両目の白目の外端の間で割った値の平均。手で読んだ値。

| 目標 | 121 | 122 | 123 | 124 | 125 | 126 | 127 | 128 | 129 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.8 | 2.5 | 2.4 | 2.5 | 2.3 | 2.3 | 2.0 | 2.2 | 2.2 | 2.3 |

- 語を足しても、127周目より狭くならなかった。採らない。
- 候補は、短い書き方で4枚の差が一番小さい127周目にする。

比較は `private/runs/2026-12-26-backlit-cel-129/` の `set.jpg` (左上から右へ、目標・121周目の2枚目・129周目の4枚) と `alice.jpg` (上段が121周目、下段が129周目)。

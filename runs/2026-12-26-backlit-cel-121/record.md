# 2026-12-26 backlit-cel 121周目: 圧縮した文面で、顔を用語で戻す

出発点は120周目の `rich-local`。生成は `v115-content` で4枚、`strawberry-alice` で2枚。

- **方針:** 圧縮で崩れた顔を、ユーザーが採用した108周目の顔に近づける。
- **書き換えた所:** 輪郭・目・上まぶた・虹彩の5行を入れ替えた (`Small tareme eyes, low soft leaf shape, warm gaze`、`Thick brush-stroke upper lids, short frayed lash ends`、`Ragged glowing water-light patches, dark ink curls` など)。`[NEGATIVE]` に `long lashes, pupils`、`smooth iris gradient, sharp gaze` を足した。

## 結果

- 目尻のくさび形は消えない。瞳孔はほぼ全部に、鼻の白いつやは4枚とも出て、120周目より増えた。
- 瞳の割れた光は戻らない。
- 4枚目は、背景が灰色がかり、ほぼ白が2.9%に落ちた。
- 採らない。圧縮した文面の候補は120周目のままにする。

比較は `private/runs/2026-12-26-backlit-cel-121/` の `faces.jpg` (1段目が目標と108周目。2段目から、左が120周目、右が121周目)、`set.jpg` (左上から右へ、目標・117周目の1枚目・121周目の4枚)、`alice.jpg` (上段が120周目、下段が121周目)。

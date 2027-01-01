# 2027-01-01 porcelain-cutout: 頭の型の名称の調査と実測

- **きっかけ:** ユーザーの「出力が不安定すぎるので完成とは言えない。表現が抽象的すぎるのが原因だと思う。もっと意味の濃い語彙化単語を利用する必要がある。こういう頭のキャラクターがどう言った名称かを調査する必要がある」。
- **目標の頭の特徴:** 頭頂と前髪が大きく、目・鼻・口が顔の下半分に集まる。目は顔の端まで離れ、鼻から下が短い。目の高さが最も広く、顎は浅く小さい。

## 調べた名称

目標の頭と輪郭をまとめて指す、定まった1語は見つからなかった。近い名称は次のとおり。2027-01-01確認。

| 名称 | 意味 | 出典 |
| --- | --- | --- |
| `wide face` (へちょ絵) | 普通の比率より横に広く誇張した顔 | https://huggingface.co/datasets/isek-ai/danbooru-wiki-2024 の `wide_face` |
| `big head`、`deformed`、`chibi` | 体に比べて大きい頭。体の比率を保つものが `deformed`、頭と体がほぼ同じ大きさのものが `chibi` | 同上 |
| `puffy cheeks` | 膨らんだ頬。幼く見せるデザインの要素も含む | 同上 |
| baby schema (Kindchenschema) | 大きな頭、高く張った額、大きな目、ふくよかな頬、小さな鼻と口 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3260535/ |
| ogee curve | 眼窩の縁から頬の頂点へ張り出し、その下で内へ戻る、斜めの顔のS字の輪郭。正面では平らに見える | https://www.exploreplasticsurgery.com/63919-2/ |
| 大頭のファッションドール (Blythe、Pullip) | 体に比べて大きな頭と大きな目を持つ人形 | https://en.wikipedia.org/wiki/Pullip 、https://en.wikipedia.org/wiki/Blythe_(doll) |
| 下膨れ | 頬から下が膨らんだ顔。作画講座では定義を確かめられなかった | - |

## 実測

無地の背景の頭だけの題材 (`private/subjects/head-probe.txt`) で、名称だけを替え、1語につき1枚 (正面と斜めの2つの頭) を生成した。

| 案 | 出た形 |
| --- | --- |
| 0 名称なし | 普通の細い顔。顎がとがる |
| 1 `wide face, hecho-e (へちょ絵)` | 最も大きく変わる。横に広く、底が平らになる。目標より丸く広い |
| 2 `shimobukure (下膨れ)` | 名称なしより少し丸い |
| 3 `big-head fashion doll, Blythe and Pullip type head sculpt` | 目標に最も近い。目の高さが最も広く、目が低く離れ、鼻から下が短く、顎が浅く小さい。唇が付く |
| 4 `Kewpie doll head` | 頬と顎が一続きに丸く大きい。目が黒く塗られる |
| 5 `big head, deformed, puffy cheeks` | 頬が口の横へ丸く張る |
| 6 `baby schema` と、額・目・顎の説明 | 頭が大きく、目が低い。輪郭は普通に近い |
| 7 `ogee curve` と解剖の用語 | 名称なしに近い |
| 8 88周目の輪郭の文 (12行) | 頬が袋のように膨らみ、顎から垂れる。比喩が文字どおりに描かれる |

- 88周目の輪郭の文は、単独では崩れた形を指す。本番で崩れないのは、他の文が打ち消しているためと見る。打ち消し合いが、絵ごとの揺れの原因と見る (91・92周目で確かめる)。
- 名称の正しさと、モデルへの効き方は一致しない。`ogee curve` は形を正しく指すが、絵は変わらない。

比較は `private/runs/2027-01-01-porcelain-cutout-head-terms/sheet.png` にある。

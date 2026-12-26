# 2026-12-27 backlit-cel 193周目: 黄色い色かぶりを抜く

出発点は192周目の `pooled-ink`。パン屋の題材は `bakery-no-linework`。

- **方針:** パン屋の AI っぽさのうち、全体を覆う黄色い色かぶりを抜く。
- **書き換えた所:** `Cool, clear daylight white balance in every scene, even indoors or in morning sun`、`Warm colors kept clean and distinct from one another: lemon-leaning yellows, pale rosy browns, neutral whites` と、`[NEGATIVE]` の `yellow-orange color cast, golden glow, sepia tint` を書いた。
- **枚数:** 題材ごとに1枚ずつ生成した。

## 結果

ほとんど効かない。明るい面の b* (正が黄) は、パン屋で8.3から7.6、金髪で6.1から4.2へ下がっただけ。橙の面積は、パン屋で42%から40%。`v186-content` は全体の b* が-11.6から-10.3へ動き、目標 (-14.0) から離れた。1枚ずつなので、揺れとは分けていない。採らず、192周目に戻す。

比較は `private/runs/2026-12-27-backlit-cel-193/set.jpg` (各段の左から、目標・192周目・193周目)。

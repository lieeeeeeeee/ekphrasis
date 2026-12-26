# 2026-12-27 backlit-cel 190周目: パン屋の題材から、絵柄の語を外す

STYLE は189周目の `sepia-jaw` のまま。

- **きっかけ:** ユーザーの判定。189周目の線は「いい感じの細さ」。ただし、パン屋は太いままで、「今までずっと AI っぽさが残っている」。
- **方針:** パン屋の CONTENT に残る絵柄の語が原因かを見る。
- **書き換えた所:** `subjects/bakery-morning.txt` から `[LINEWORK APPLICATION]` (`Fine interior detailing for bread crusts, basket weave and apron stitching` と `Deep umber skin lines, blue-black hair lines, warm gray lines on white fabric`) を丸ごと外し、`private/subjects/bakery-no-linework.txt` に置いた。元の題材の `v186-content` には、この見出しがない。
- **枚数:** パン屋で1枚。

## 結果

籠の編み目、エプロンの縫い目、パンの粉と焼き目の質感が消え、平らな面になった。境目の密度は7.0%から4.2%へ下がった。写実的な質感の主な原因は、CONTENT のこの見出し。顎と服の輪郭は、まだ黒く太い。以後のパン屋は `bakery-no-linework` を使う。

比較は `private/runs/2026-12-27-backlit-cel-191/set.jpg` の下段 (左から、189・190・191周目)。

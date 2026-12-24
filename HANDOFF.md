# 引き継ぎ: CONTENT に載せる情報とフォーマットを確定させる

次のセッションでは、生成を始める前に、CONTENT に載せる情報と形式をユーザーと決める (ユーザーの依頼)。`backlit-cel` の改善は、決めた形式で CONTENT を書き直してから再開する。

## 出発点: 完成済みの題材の文

`styles/bleached-webtoon/examples/balcony.txt` と `styles/round-eye-editorial/examples/silver-portrait.txt` は、どちらも英語の用語で書かれ、同じ見出しを持つ。先頭には、絵の種類を1行で置く。

| 見出し | 書いてあること |
| --- | --- |
| `[LINEWORK APPLICATION]` | STYLE の線を使う場所、部位ごとの線の色 |
| `[LIGHTING]` | この場面の光の向きと、光が当たる場所 |
| `[COLOR]` | この絵の配色、差し色 |
| `[ANATOMY]` | 体格、顎、肌の色。`silver-portrait` は目・鼻・口の大きさも含む |
| `[CHARACTER]` | 年齢、髪型、髪の色、瞳の色 |
| `[FASHION]` | 衣装と小物 |
| `[ACTING]` | 姿勢、視線、表情 |
| `[COMPOSITION]` | 画角、切り取り方、比率 |
| `[BACKGROUND]` | 場所と、背景の物 |

`backlit-cel` の CONTENT は、この形式を使っていない。`private/subjects/v41-content.txt` は日本語の63行で、位置・割合・色番号が中心。`private/subjects/v54-content.txt` は日本語の1段落。

## 決めること

1. 上の見出しを共通の形式にするか。必須と任意をどう分けるか。
2. 絵柄と題材の境目。`CLAUDE.md` は顔の造形と比率を STYLE に置くが、完成済みの2つは顎・体格を CONTENT に、`silver-portrait` は目・鼻・口の大きさも CONTENT に書いている。光・配色・部位ごとの線の色も、STYLE と CONTENT の両方に出てくる。
3. 言語と粒度。英語の用語か、日本語の文か。色番号をどこまで許すか。
4. CONTENT に書かれていない項目を、STYLE の既定に任せるか、必須にするか。56周目では、髪と瞳の色の既定を STYLE に書いて紫の漏れが止まった。

決めたら、形式を `docs/loop.md` に、境目の変更を `CLAUDE.md` に書く。ADR-001 の決定と変わる場合は、新しい ADR を書く。

## 分かっていること

- 50周目 (STYLE 約1200語、CONTENT 63行) は不合格。絵柄が目標と違い、別のキャラは品質が低く、文が語彙に圧縮されていないという評価だった。
- 51〜56周目で STYLE を約300語の用語へ、CONTENT を1段落へ書き直した。AI の目視では質が上がったが、56周目のユーザーの評価は「微妙」。どこが微妙かは聞いていない。
- STYLE と CONTENT を同時に縮めたため、どちらが効いたかは分けていない。
- CONTENT を1段落に縮めると、今のキャラの袖のフリルと蝶結びが目標より大きくなった。衣装の細部を書かなくなった影響とみるが、確かめていない。
- 51周目は、縮めた CONTENT で胸元を強調した絵になった。今のキャラの衣装は、胸元まで覆う形で書く。

## backlit-cel の現在地

- STYLE: `runs/2026-12-24-backlit-cel-56/variants/clear-ink.txt`
- 比較: `private/runs/2026-12-24-backlit-cel-56/before-after.jpg` (左上が目標、右3枚が50周目、下が56周目)
- 別のキャラの題材: `subjects/counter.txt`・`subjects/platform.txt`・`subjects/cafe.txt`
- 残る差: 今のキャラの目が鋭い。髪の色が鮮やかすぎる。頬の赤みが薄い。男性の顎が長め。細かい粒子が出ない (書くと紙のざらつきになる)。
- 肌の色が違うキャラは、まだ試していない。

`backlit-cel` が片付いたら、このファイルを消す。

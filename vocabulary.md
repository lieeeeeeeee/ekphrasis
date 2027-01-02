# 語彙

表現を書くと何が起きるかの記録。画像生成は ChatGPT 系のモデルで確かめている。

根拠の「引き継ぎ」は、Claude Web 版で進めた第1〜8版の記録を指す。第1〜7版は画像が残っておらず、再確認できない。

## 確度

| 確度 | 意味 |
| --- | --- |
| 候補 | 1つの題材でだけ見えた、または元の画像で再確認できない |
| 確認済み | 別の題材か絵柄でも同じ効果が出た |
| 撤回 | 再現しなかった。同じ試行を避けるために残す |

## 書き方

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| 英語のカンマ区切り | 同じ内容の日本語の文と差が見えない | 1周目は9軸中8軸で勝ったが、7周目では再現しなかった | 撤回 | `runs/2026-12-23-backlit-cel-1`、`runs/2026-12-23-backlit-cel-7` |
| 絵柄の指定を約半分に減らす | 暗部が浅くなり、髪の縁のにじみが戻る | 消した指定が支えていた特徴だけが崩れる | 候補 | `runs/2026-12-23-backlit-cel-10` |
| STYLE を CONTENT の後ろに置く | 前に置いた場合と差が見えない | 見出しで区切った文での比較 | 候補 | `runs/2026-12-23-backlit-cel-10` |
| 冒頭を「イラストレーターがデジタルで描いた一枚絵」にする | 「商業アニメ調イラスト」と差が見えない | 塗りと線の指定が同じ場合 | 候補 | `runs/2026-12-23-backlit-cel-10` |
| 強い形容を単独で使う | 絵全体がその方向へ振れる | 目標が極端な絵柄なら有効 | 候補 | 引き継ぎ |
| 位置・個数・16進数を足し続ける | 個々のズレは減る | 絵としての品質は上がらない | 候補 | 引き継ぎ |
| 明るさの段 (黒・とても暗い・中間・明るい・真っ白) ごとに、置く場所を割り当てる | 暗部、髪の抜け、広い白飛びが同時にそろう | 真っ白の段に「肌」と書くと、鼻に白いつやが出る。腕と肩に限ると消える | 確認済み | `runs/2026-12-24-backlit-cel-18`、`runs/2026-12-24-backlit-cel-19`、`runs/2026-12-24-backlit-cel-23` |
| 部位ごとに、対になる特徴を並べる (太い外側と細い内側など) | 黒を保ったまま、手描きらしさと色の混ざりが出る | なし | 候補 | `runs/2026-12-24-backlit-cel-15` |
| 「透ける」「水彩」「エアブラシ」「薄い」を質感の説明に使う | 手描きの質感が出る | 画面全体の黒が消え、もやがかかる | 候補 | `runs/2026-12-24-backlit-cel-13` |
| 最後にトーンカーブで強く締める | 黒が戻る | 黒が目標の5倍まで広がり、ベタ塗りに見える | 候補 | `runs/2026-12-24-backlit-cel-14` |
| 部品の寸法と配置を文で説明し、指摘のたびに足す (134行・約1200語) | 個々のズレは動くが、仕上がりの質が低いままになる。別のキャラで特に崩れる | なし | 確認済み | `runs/2026-12-24-backlit-cel-50` |
| 画法の用語を、`[LINEWORK]` などの見出しごとに短く並べる (約200〜300語) | 仕上がりの質が大きく上がり、別のキャラでも崩れない | 題材の文も、位置・割合・色番号を外して数文に縮めた場合 | 確認済み | `runs/2026-12-24-backlit-cel-51`、`runs/2026-12-24-backlit-cel-56` |
| 日本語の1段落の題材を、英語の9見出し (`[FASHION]`・`[COMPOSITION]` など) に書き直す | 衣装の部品の大きさと構図が目標に近づく。絵柄は変わらない | 驚いた顔の題材で、漫画の記号が1つ出た | 候補 | `runs/2026-12-24-backlit-cel-57` |
| 858語まで増えた STYLE を、1行60字以内の画法の用語へ圧縮する (約270語) | 髪の束の重なりと動きが良くなり、同じ文面の画像どうしがそろう | 圧縮で消えた特徴 (白飛び・彩度・瞳の割れた光) は消える。明暗と色は用語の入れ替えで戻る | 確認済み | `runs/2026-12-26-backlit-cel-118`、`runs/2026-12-26-backlit-cel-120` |
| 体の一部の輪郭を、線の動き (平らに伸びる、曲がる、まっすぐ落ちる) で説明する | 用語では動かない形が動く | 衣装の形や体のつながりまで変わり、不自然になる | 候補 | `runs/2026-12-26-backlit-cel-133`、`runs/2026-12-26-backlit-cel-146` |
| `Large quiet masses against small sharp ink accents, selective detail` | 描き込みの均一さが減り、髪と肌の面が広く残る | 均一なセル塗りと顔の指定を消し、STYLE を丸ごと書き直した周での結果 | 候補 | `runs/2026-12-24-backlit-cel-58` |
| 題材の `[COLOR]` を淡い2色と暗い1色に絞り、`[ACTING]` に身を乗り出す姿勢、`[COMPOSITION]` に見下ろす画角・頭頂の切れ・端へ流れる布、`[BACKGROUND]` に大きな縞の壁と物1つを書く | 絵柄の文を変えずに、画面の流れと広い面が出て、合格した画像に近づく | 籠とパンの質感は残る | 候補 | `runs/2026-12-26-backlit-cel-169` |
| 題材の `[LINEWORK APPLICATION]` と `[FASHION]` で、質感のある素材 (パンの皮、籠、ニット) を、平らな模様 (フリル、ギンガム、縞) に替える | 服の質感が消え、面が平らになる | これだけでは、背景と構図の印象は変わらない | 候補 | `runs/2026-12-26-backlit-cel-169` |
| 題材から `[LINEWORK APPLICATION]` (`Fine interior detailing for bread crusts, basket weave and apron stitching` と部位ごとの線の色) を丸ごと外す | 籠の編み目、縫い目、パンの皮の質感が平らになる | 輪郭の太さは変わらない | 候補 | `runs/2026-12-27-backlit-cel-190` |
| 上の行に加えて、題材の配色を淡くし、身を乗り出す姿勢、見下ろす画角、端へ流れる布、縞の壁と棚1つを書く | 黄色い色かぶりと説明的な背景が消え、元の題材の明るさと彩度に並ぶ | どの見出しが効いたかは分けていない | 候補 | `runs/2026-12-27-backlit-cel-195` |

## 線

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| 濃い<色>の輪郭線 | 線に色が付く | 髪までその色に寄る | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `broken lines`, `uneven line weight` | 線がかすれて途切れる | 滑らかな絵柄から離れる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `ink pooling only at ... mouth corners` | 口角に黒い点が溜まる | 口角の点が目立ちやすい | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| くっきりした線画 | 線が太く均一になる | 塗りも平坦になる | 候補 | 引き継ぎ |
| 太さが揺れ、入りと抜きは鋭い。線が交わる所と重なりの奥にだけ、黒が太く溜まる | 線に見える変化が出ない | 日本語の文で他の指定と併用した場合 | 候補 | `runs/2026-12-23-backlit-cel-3` |
| 漫画のGペンで引いたような、黒に近い主線。太い所と、髪の毛ほど細い所の差が大きい | 肌と布の輪郭が黒く締まる | 太さの差は弱い | 候補 | `runs/2026-12-23-backlit-cel-4` |
| 髪は細い束が不規則に枝分かれし、毛先は鋭く跳ねる。束の内側に細い毛流れの線を密に入れる | 髪の束が細かくなり、毛先に動きが出る | 前髪の毛先まで割れる | 確認済み | `runs/2026-12-23-backlit-cel-5`、`runs/2026-12-23-backlit-cel-12` |
| 前髪は割らずに広い面でまとめる | 細い束の指定と併用しても、前髪の面が残る | なし | 候補 | `runs/2026-12-23-backlit-cel-8` |
| 清書しきらない手描きの、わずかに揺れて重なる主線 | 線の揺れも重なりも出ない | 日本語の文で他の指定と併用した場合 | 候補 | `runs/2026-12-23-backlit-cel-8` |
| 肌に接する所だけ、線が赤茶に変わる | 2枚に1枚しか出ない | なし | 候補 | `runs/2026-12-23-backlit-cel-11` |
| `streams in loose, shallow S-curves, wide flat locks beside whisker-thin ones, parting and rejoining` | 髪が横へ流れ、太さの違う束の間から背景がのぞく。線の判定が4-0になった | なし | 候補 | `runs/2026-12-24-backlit-cel-20` |
| `strands of mixed widths curling apart so the background shows between them` | 束の間から背景がのぞく | 毛束が輪のように巻く | 候補 | `runs/2026-12-24-backlit-cel-16`、`runs/2026-12-24-backlit-cel-20` |
| `outer contours and overlaps thick and black` | 外側の線が太く黒くなる | 太さが均一になり、切り抜きのように見える | 候補 | `runs/2026-12-24-backlit-cel-16` |
| `Lines take the color of what they touch` | 肌の線が赤茶、布の線が灰色になる | `dark wine red` では赤が鮮やかすぎる。`blackish brown` で収まる | 候補 | `runs/2026-12-24-backlit-cel-21`、`runs/2026-12-24-backlit-cel-22` |
| `Hair is built from a few big ribbon locks, wide and flat` と `Locks fan apart, with large gaps of background between them` | 髪が大きな束に分かれ、間に背景が抜ける | 束が一枚のリボンのように単純になり、毛流れの線が消える | 候補 | `runs/2026-12-24-backlit-cel-27` |
| `Every lock has a crisp dark outline, even the palest ones` | 淡い毛先にも輪郭線が残る | 線の太さは均一 | 候補 | `runs/2026-12-24-backlit-cel-27` |
| `Each mass splits into many locks, some wide, some thread-thin`、`Fine strand lines run along each lock, in uneven clusters`、`Ink pools into thick black wedges where locks split` | 髪の密度と黒が目標の水準まで戻る | 束の間の抜けは減る | 候補 | `runs/2026-12-24-backlit-cel-28` |
| `Bangs, cut like thick paper, not like a comb`、`Only five or six broad slabs, each as wide as an eye`、`a stepped hemline` | 前髪が太い束に分かれ、先が不揃いになる | `hangs lowest, between the eyes` を足すと、中央の束が鼻の近くまで伸びる | 候補 | `runs/2026-12-24-backlit-cel-33` |
| `Long hair sweeps out sideways` など、長さを決める動きの指定 | 耳が出る長さの短髪がボブまで伸び、毛先が外へなびく | なし | 候補 | `runs/2026-12-24-backlit-cel-40` |
| `Hair keeps exactly the length and cut given in the scene` と `Hair of any length falls in shallow arcs` | 題材どおりの長さに収まり、弧の流れは残る | なし | 確認済み | `runs/2026-12-24-backlit-cel-41`、`runs/2026-12-24-backlit-cel-42` |
| `Ink is true black and brushy`、`Each line swells into a thick stroke, then thins and breaks off`、`Black blots pool behind the ears, under hair, in deep folds` | 線に太い所と細い所が出て、ほぼ黒の面積が3題材とも2倍以上に増える | 目つきが鋭くなり、鼻のつやと頬の網目が出た。線を触れた物の色にする指定は消した場合 | 確認済み | `runs/2026-12-24-backlit-cel-43` |
| 前髪の束の数を `Only five or six` から `A few` に弱める | 前髪が細い束に割れる | `Only four or five` と `chopped blunt, with a ragged, nicked edge` で広い束に戻る | 候補 | `runs/2026-12-24-backlit-cel-41`、`runs/2026-12-24-backlit-cel-43` |
| `Each line swells into a thick stroke` を絵柄全体に書く | 顎・首・服の輪郭まで太くなる | 別のキャラで目立つ | 確認済み | `runs/2026-12-24-backlit-cel-43`、`runs/2026-12-24-backlit-cel-46` |
| `Lines are thin everywhere` と `a dark shade of the hair color` の輪郭 | 線が細くなる | 影の奥の黒まで消え、画面が淡くなる | 確認済み | `runs/2026-12-24-backlit-cel-49` |
| `Lines are thin but crisp and near black` と `Weight comes from black shadow shapes, not from thick outlines` | 線の細さを保ったまま、影の奥に黒が戻る | なし | 確認済み | `runs/2026-12-24-backlit-cel-50` |
| `Sketchy G-pen lineart, uneven pressure, pronounced thick-to-thin tapering` | 線に手描きの荒さと強弱が出る | なし | 確認済み | `runs/2026-12-24-backlit-cel-55`、`runs/2026-12-24-backlit-cel-56` |
| `Sleek hair in long, shallow windswept arcs, overlapping ribbon locks with stray flyaways` | 髪がまっすぐ長く流れ、細い毛が混ざる | `broad flowing ribbon locks` だけでは毛先が巻く | 確認済み | `runs/2026-12-24-backlit-cel-54`、`runs/2026-12-24-backlit-cel-55`、`runs/2026-12-24-backlit-cel-56` |
| `Broad connected hair masses, blunt slab bangs, few large locks` | 前髪が広い面に戻る | 後ろ髪の細い束も減る | 候補 | `runs/2026-12-24-backlit-cel-58`、`runs/2026-12-24-backlit-cel-59` |
| 圧縮した文面に `Sleek, lightweight hair, slab bangs`、`Slim flat locks fanning apart, background showing between`、`Slim hair silhouette, flat at crown and sides` と、`[NEGATIVE]` の `Thick bushy hair` を書く | 背中に広がる髪の束が細くなり、間から背景がのぞく。頭まわりの膨らみも減る。前髪は面のまま残る。肩幅は広がらない | ほぼ黒の面積が3分の1以下に減り、毛先に白い縁が付いてかすむ | 候補 | `runs/2026-12-26-backlit-cel-153` |
| 前の行の文に `few flyaways`、`Black ink wedges at lock roots, solid clear-edged tips` と、`[NEGATIVE]` の `white-rimmed hair` を足す | 束の細さを保ったまま、ほぼ黒の面積が目標に並び、毛先が締まる | 細い毛の白い縁は、まれに残る | 候補 | `runs/2026-12-26-backlit-cel-154` |
| `Long hair drawn in fine strands, long parallel strand lines`、`Hair shadows as thin streaks following the flow`、`Ends thinning into single, separate, hair-colored strands`、`Loose strands crossing the open gaps of background` と書き、刃物形の影を布だけに限る | 平塗りのリボンに見える束が消え、毛流れの筋と、一本ずつに分かれた毛先が出る | 浮いた毛が針金のように大きく弧を描く。前髪にも筋が増える | 候補 | `runs/2026-12-26-backlit-cel-158` |
| `Long back hair in smooth sheets, sparse parallel strand lines`、`A few loose strands running close beside the sheets`、`broad flat slab bangs` | 浮いた毛が減って束に沿い、前髪が広い面に戻る | 背中の髪が一枚の面に寄り、間の抜けと黒が減る | 候補 | `runs/2026-12-26-backlit-cel-159` |
| `Sheets splitting open, long slits of background between them` と `Ends dividing again and again into slender, wispy points` | 束の間に背景の抜けが戻る | 毛先が花びら形に尖って重なり、毛束感が戻る | 候補 | `runs/2026-12-26-backlit-cel-160` |
| 上の行の毛先を `Ends raveling like silk thread into single fine hairs` に替え、`long shallow windswept arcs` と `Fine strand lines running the full length of each sheet` を足す | 広い面の中に長い筋が通り、毛先が一本ずつほどける。抜けと前髪の面も残る | 浮いた細い毛がやや多く、毛先で淡い桃色になる | 候補 | `runs/2026-12-26-backlit-cel-161` |
| 上の行の毛先を `a few single hairs apart`、`Loose hairs few, darker than the sheets` に弱め、筋と影の行を1行にまとめる | 浮いた毛が減り、髪に近い色になる | 幅の広い尖った束に戻る | 候補 | `runs/2026-12-26-backlit-cel-162` |
| 161周目の文面を、別の人物・静物・風景の題材に使う | 色と逆光は共通して出る | 外側の輪郭が均一に太い黒になり、小物と背景に写実的な質感と細かい描き込みが付く。瞳の描き方もそろわない | 候補 | `runs/2026-12-26-backlit-cel-163` |
| 太さの強弱を `Sketchy brush-ink hair lines` と髪に限り、ほかを `Thin, crisp sepia skin lines` と `Thin, crisp contours on cloth and props` にする | 髪の墨とメリハリを保ったまま、肌・布・小物の太い輪郭が消える | 絵柄全体に筆の線を書くと、長い髪のない題材で輪郭が太くなる | 確認済み | `runs/2026-12-26-backlit-cel-171`、`runs/2026-12-26-backlit-cel-173`、`runs/2026-12-26-backlit-cel-176` |
| `Dense, fine ink strand lines running the full length of each sheet` と `near-black where sheets overlap` | 髪の長い筋と、重なりの奥の墨が戻る | なし | 確認済み | `runs/2026-12-26-backlit-cel-175`、`runs/2026-12-26-backlit-cel-176` |
| `Hair in broad, smooth, overlapping sheets` と `Airbrushed color drift inside every sheet`、`Slim blade-shaped hair shadows`。`[NEGATIVE]` の `ribbon-like hair locks` を外し、`Strand-by-strand hair` を書く | 髪が、中で色の移る広い帯になる。細い筋で埋まらない | `broad, flat` と書くと塗りが硬くなる。毛先を `long, slender, curved points` と書いた183周目では、毛束感が強く出た | 確認済み | `runs/2026-12-26-backlit-cel-178`、`runs/2026-12-26-backlit-cel-179`、`runs/2026-12-26-backlit-cel-180`、`runs/2026-12-26-backlit-cel-181` |
| 上の行の影と毛先を `Hair shadows few and quiet, one step deeper than the sheet, long soft-edged streaks along the flow` と `Ends raveling like silk thread into single fine hairs, at uneven lengths` に替え、`[NEGATIVE]` を `Ribbon-like hair locks, petal-shaped hair tips, evenly repeated hair clumps` にする | 面を切る濃い影と、並ぶ尖った先が減る。金髪は毛先まで細くほどける | 紫の長い髪では、幅のそろった束が残り、毛先に淡いもやがかかる | 確認済み | `runs/2026-12-27-backlit-cel-184` |
| 上の行に `Long hair as one smooth, continuous veil`、`Tied hair sleek from the knot, one slim tapering stream` を書き、墨の場所から `between hair sheets` を外す | 長い髪が一枚の面につながり、毛束感と結び目の膨らみが減る。短髪も崩れない | ほぼ黒の面積が少し減る。`saturated and clear-edged to the last hair` と書いても、毛先の淡いもやは少し残る | 候補 | `runs/2026-12-27-backlit-cel-185` |
| 上の行の影を `Hair shadows in tight clusters of crisp, slender, deep streaks where sheets overlap, long untouched stretches between clusters` に、つやを `crisp, ragged gloss patches on the crown and the outer curves` に替え、冒頭に `Strong visual rhythm: dense, dark, crisp detail packed at eyes, hair overlaps and fold roots, wide bare planes everywhere else` を書く | のっぺりした面に、影のまとまりとつやが戻る。3題材で、ほぼ黒が3.2〜3.9%になり、目標 (3.2%) に並ぶ | `few and quiet`・`one smooth, continuous veil`・`as thin as interior lines` を重ねた192周目は、のっぺりして緩急がないと不採用になった | 確認済み | `runs/2026-12-27-backlit-cel-196` |
| `Airbrushed color drift` を外し、`the ends drawn as firmly as the roots: same dark lines, same deep streak shadows, a few gloss patches` と書く | 毛先のもやと明るい桃色が消え、先まで細い影と線が通る。毛束は太く戻らない | ほぼ黒が減り、金髪では髪の筋が増える | 候補 | `runs/2026-12-27-backlit-cel-197` |
| `Hair contours in dark, brushy ink from root to tip, swelling on the shaded edge, darkest line at the ends`、`Few stray hairs, darker than the sheets, running close beside them` と、`[NEGATIVE]` の `pale hair outlines, looping flyaways` | 浮いた毛は減るが、毛先の輪郭線は濃くならない | 毛先が幅のある束に戻る。162周目でも、浮いた毛を減らす語で同じ戻り方をした | 候補 | `runs/2026-12-27-backlit-cel-188` |
| `Thin, crisp, near-black pen lineart, delicate sketchy taper`、`Outer contours as thin as interior lines, on figure and objects alike`、`Weight from black shadow shapes, not from outlines` と、`[NEGATIVE]` の `Thick outlines, bold silhouette contours` | 別の題材に出ていた太い黒の輪郭と、布の斜線が消える | ほぼ黒とほぼ白の面積が減る。`extreme thick-to-thin tapering` と `Brushy dark contour` を消した場合 | 確認済み | `runs/2026-12-26-backlit-cel-164`、`runs/2026-12-26-backlit-cel-168` |
| `Bold expressive ink drawing, rough brush-pen strokes` と `Solid black ink pooled in overlaps` | ほぼ黒の面積が3倍に増え、髪の奥に黒が入る | 肌の輪郭まで均一に濃くなり、白飛びが減る | 候補 | `runs/2026-12-24-backlit-cel-60` |
| 線は細い下描き風とし、墨を `lashes, mouth, jaw corner, ears` に限る | 口が、太さの揺れる筆の輪郭になる | もやの出た周での結果。もやを消した62周目では弱まる | 候補 | `runs/2026-12-24-backlit-cel-61`、`runs/2026-12-24-backlit-cel-62` |
| `Angular, faceted turns` を絵柄全体に書く | 輪郭が角ばる | 顎まで尖る。`in hair and cloth only` と限ると、顎が丸くなる | 候補 | `runs/2026-12-25-backlit-cel-63`、`runs/2026-12-25-backlit-cel-65` |

## 塗り・質感

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `visible opaque brushstrokes`, `hand-painted finish` | 画面全体に乾いた筆跡が出る | 不透明水彩に寄る。拡大で見える程度の筆跡には強すぎる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `flat bright skin with almost no shading` | 肌が明るく平らになる | 画面全体の暗部が浅い出力と同時に出た | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| セル塗りを土台に、グラデーションと光を重ねる | 塗りが極端に振れない | 鼻に菱形のツヤが出やすい | 候補 | 引き継ぎ、`runs/2026-12-23-backlit-cel-1` |
| 高精細、ゲームのイベントCG | 厚塗りに寄る | 細い毛と装飾が増えすぎる | 候補 | 引き継ぎ |
| 平らなセル塗り。影は境目の硬い細長い形で置き、暗い所は黒に近い濃さまで落とす。つやは小さく控えめ | 髪と布の影の境目が硬くなり、暗部が深くなる | 首と鎖骨の影も硬くなり、髪のつやが減る | 確認済み | `runs/2026-12-23-backlit-cel-3`、`runs/2026-12-23-backlit-cel-12` |
| 肌は明るく平ら。影は淡くぼかして、首の下にだけ少し置く。鼻につやを置かない | 肌の硬い影と鼻のつやが消える | 顎の下の影は残る | 候補 | `runs/2026-12-23-backlit-cel-5` |
| 黒に近い濃さは、髪の重なりの奥と濃い色の布だけに絞る | ほぼ黒の面積が減る | 見た目の印象はほとんど変わらない | 候補 | `runs/2026-12-23-backlit-cel-6` |
| 画面全体に、細かいフィルム粒子をごく薄く重ねる | 拡大で粒子がわずかに見える | 肌が日焼けした色に濁る | 候補 | `runs/2026-12-23-backlit-cel-8` |
| `visible film grain over the hair and dark cloth` | 髪と布に粒子が出る | 紙のざらつきに見え、艶と彩度が落ちる | 候補 | `runs/2026-12-24-backlit-cel-21`、`runs/2026-12-24-backlit-cel-22`、`runs/2026-12-24-backlit-cel-23` |
| `smooth, glossy digital paint in clear color; the hue drifts softly from cool to warm, with a few short broken gleams in a cooler tint` | 面の中で色が移り、途切れたつやが入る | なし | 確認済み | `runs/2026-12-24-backlit-cel-23` |
| `airbrushed gradient overlays, hand-painted finish` と `peach undertones` | 塗りが暖色で厚くなり、肌に影が増える | 平らなセル塗りの絵柄からは離れる | 確認済み | `runs/2026-12-24-backlit-cel-51` |
| `Crisp flat cel shading` と `Two-tone cel shadows, crisp tapered crescents` | 髪と布の影が、縁の硬い三日月形にまとまる | なし | 確認済み | `runs/2026-12-24-backlit-cel-52`、`runs/2026-12-24-backlit-cel-56` |
| `Visible fine film grain, hand-inked analog imperfection` | 紙のようなざらつきが出る | 透明感と瞳の光が弱まる | 確認済み | `runs/2026-12-24-backlit-cel-55` |
| `Luminous, translucent digital color with a glossy finish` | 透明感のある色になる | 粒子は消える | 確認済み | `runs/2026-12-24-backlit-cel-56` |
| `translucent watercolor shadows`、`airy and pale toward the ends`、`Dazzling overexposed backlight` | 階調が柔らかくなる | 白いもやがかかり、黒と彩度が落ちる | 候補 | `runs/2026-12-24-backlit-cel-61` |
| `Background dissolved into a few large, clear color fields` と `Every background object a blurred smudge, no outlines` | 物の多い背景でも、輪郭のない大きなぼけになる | 人物のいない遠景では効かない | 確認済み | `runs/2026-12-26-backlit-cel-174`、`runs/2026-12-26-backlit-cel-176` |
| `Heavy lens blur on the whole background, wide feathered edges, soft bokeh` と `Background lettering and small objects blurred beyond recognition` | 人物の背景が写真のようにぼけ、文字もにじむ | 人物のいない遠景では効かない | 確認済み | `runs/2026-12-26-backlit-cel-179`、`runs/2026-12-26-backlit-cel-180`、`runs/2026-12-26-backlit-cel-181` |
| `Ink on the figure and foreground only, background entirely lineless` と `Background as an out-of-focus 85mm f/1.2 photograph, focus locked on the face`、`Every background edge smeared into a wide gradient, shapes reduced to glowing color patches`、`Background lettering reduced to faint, pale smudges` | 上の行より背景のぼけが強まり、文字が淡いにじみになる。人物の線は保たれる | `Ink on the figure` を含む187周目で、紫の髪の題材の顎の線が太い黒になった。明るい庭の背景で、ほぼ白の面積が減った。1枚ずつなので揺れとは分けていない | 確認済み | `runs/2026-12-27-backlit-cel-187` |
| 上の行の `Ink on the figure and foreground only` を外し、`Small solid black ink accents only in the deepest hair hollows and under cloth` と `Smooth jawline, hair-thin sepia-brown contour, fading out in places` を書く | 太い黒だった顎の線が、細い焦げ茶に戻る。金髪の線も茶になる | ほぼ黒の面積が減る。褐色の肌では顎の線が黒いまま。`fading out in places` と書いても途切れない。3行を同時に変えた | 候補 | `runs/2026-12-27-backlit-cel-189` |
| 上の行の細い線の指定を顎の行から外し、`Outer contours hair-thin, as thin as interior lines, on figure, clothing and props alike, broken here and there` と `Contour color one shade deeper than the surface it borders, sepia on any skin tone` を書く | 短く横に広がった顔の形が戻る。褐色の肌の題材でも輪郭が細い焦げ茶になる | 髪の奥とまつ毛の黒が消え、ほぼ黒が0.1%まで減る | 候補 | `runs/2026-12-27-backlit-cel-191` |
| 上の行に `Black as filled shadow shapes, never as outlines: solid ink pooled where hair falls behind the neck and ears, in the roots of tied or parted hair, in the deepest cloth folds`、`Black upper lashes` を書き、線の色を `in a very dark shade of the surface they border` にする | 輪郭は細いまま、髪の奥とまつ毛の黒が戻る。3題材で同じ | - | 確認済み | `runs/2026-12-27-backlit-cel-192` |
| `Cool, clear daylight white balance in every scene` と、`[NEGATIVE]` の `yellow-orange color cast, golden glow, sepia tint` | ほとんど効かない。茶と黄の多い題材の色かぶりが残る | - | 候補 | `runs/2026-12-27-backlit-cel-193` |
| `Background pared down to three or four large, flat, pale color masses` と `Repeated background objects fused into one pale, blurred shape, far lighter than the figure` | 題材に棚・窓・ランプとある背景は減らない | 背景の白が灰青に濁る | 候補 | `runs/2026-12-27-backlit-cel-194` |
| `Flat, untextured cel color on every surface, one shadow tone`、`Props and ornaments simplified to a few plain shapes`、`Large-aperture blur behind the figure: big, soft, bright color patches, no readable outlines` と、`[NEGATIVE]` の `Material texture, intricate ornament, busy patterns, crowded detail` | 小物の質感と柄が減り、背景が大きなぼけになる。境目の密度が17.3%から11.5%へ下がる | 髪にも効き、筋とほどける毛先が消えて平塗りのリボンになる。白飛びと黒が減る | 確認済み | `runs/2026-12-26-backlit-cel-165`、`runs/2026-12-26-backlit-cel-168` |
| `Every plane of skin, cloth and props drifting in hue like the hair: light-bleached tint at one end, full local color, then a neighboring hue at the other end`、`Wide, soft overexposed patches on shoulders, upper arms and cloth crests`、影の色相を暖色は珊瑚とワイン、寒色は藍、白は藤色と桃色へ転ばせる指定 | 1色で塗られた布・肌・短い髪に色の移りと白飛びが出て、褐色の頬にも赤みが見える | 小物まで含めると、パンの照りと焼き色が写実的になる。鼻に白いつやが出ることがある。黄色い布の影には茶が残る | 確認済み | `runs/2026-12-27-backlit-cel-206` |
| `Props and food as quick, simplified anime shorthand: one pale matte fill, one flat shadow shape, a few loose thin ink marks, large areas left blank, far less detail than the face` と、`[NEGATIVE]` の `realistic food, glossy or browned crusts` | パンの照り・粉・焼き色が消える。人物の色の移りは残る | 苺と食器の柄は細かいまま | 候補 | `runs/2026-12-27-backlit-cel-207` |
| `only two or three big, long shadow shapes per garment, crisp on one edge, melting into the lit plane on the other, wide unbroken cloth between them` と、影の色の名指し (`yellow into apricot and coral, red into wine, green into teal, blue into indigo, white into pale lilac and pink`) | 細かく割れた布の影が大きくまとまり、黄色い布の焦げ茶の影が黄土色へ澄む | 杏色や珊瑚色までは転ばない | 候補 | `runs/2026-12-27-backlit-cel-208` |
| 上の行に、`broad solid ink masses where hair falls behind the neck, ears and shoulders, tapering ink wedges between overlapping hair sheets` と `Hair shadows sinking to near black under every overlap, tinted by the hair color` を足す | 紫の髪で影の形が締まる | ほぼ黒の面積は増えない。紺の短い髪は灰色に寄り、色の移りが消える | 候補 | `runs/2026-12-27-backlit-cel-209` |
| 206・208周目の行の指定を絵柄全体にかけず、`Bare skin and plain, unpatterned cloth drifting in hue`、`Plain garments gathered into a few big, long shadow shapes`、`Frills and pleats full and springy, each gather sharply shaded at its root`、`Long, deep streak shadows running through every sheet down to the tips` と部位を分ける | 長い髪の奥の黒と毛先までの影、フリルの立体感が戻る。無地の布の色の移りも残る | 全体にかけると、毛先が明るい桃色の平塗りになり、フリルとプリーツが均される | 候補 | `runs/2026-12-27-backlit-cel-210` |
| `Airbrushed overexposure ... melting gradually into near white, no edge between them` と、`[NEGATIVE]` の `hard-edged white highlight shapes on cloth or skin` | 腕の白飛びが柔らかくなる | 黄色い服の白飛びが消え、平塗りに戻る | 候補 | `runs/2026-12-27-backlit-cel-211` |
| 髪の色相を `drifting warmer to the ends` から `drifting to a smoky, still cool tint at the ends` に替える | 紫の髪の毛先が桃色から藤色へ移る | ほぼ黒が減ることがある。金髪の毛先の桃色は変わらない | 候補 | `runs/2026-12-27-backlit-cel-211`、`runs/2026-12-27-backlit-cel-212` |
| `unglazed white bisque`、題材の `paper collage`・`paper white`、`Fine parallel contour hatching on cloth folds` | 全面に紙のざらつきが付き、布と髪の影が斜線になる | `[NEGATIVE]` に `paper grain` があっても出る | 候補 | `runs/2026-12-31-porcelain-cutout-3` |
| 上の行の語を消し、`Smooth, clean digital flats, screen-sharp and grain-free`、`Cloth shadows as a few big, irregular, hard-edged patches, slightly deeper and more saturated`、`Wide smooth hair planes in two pale tones, darker taupe undersides as solid shapes` と、`[NEGATIVE]` の `Hatched or cross-hatched shadows, engraving lines` を書く | ざらつきと斜線が消え、髪が広い面と濃い裏側に分かれる | 境目の密度が下がる。頬の斜線は残る | 候補 | `runs/2026-12-31-porcelain-cutout-4` |
| `Hair nearly as light as the skin, wide smooth planes in two very pale tones`、`Hair undersides as solid dusty-taupe shapes, seen between locks`、`Slender ribbon locks overlapping and fanning apart, a few white stray strands`。題材の髪色も `Silvery white-greige` にする | 髪が白い細い束に分かれて重なり、間から濃い裏側がのぞく | なし | 候補 | `runs/2026-12-31-porcelain-cutout-9` |
| `Cloth shadows as clusters of leaf-shaped, hard-edged patches at gathers` | 布の影の数が増え、形に動きが出る | 同時に書いた `Loose, thin rib lines following the cloth` は効かない | 候補 | `runs/2026-12-31-porcelain-cutout-9` |

## 光・色

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `hair darker at the roots and lighter at the tips` | 毛先へ明るく色が移る | 題材の髪色も2色になる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `backlit, blown-out white rims on skin and white cloth` | 縁が白く飛ぶ | 光がにじみ、輪郭が溶けやすい | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| <色>の光がにじむ | もやがかかる | 画面全体がその色に染まる | 候補 | 引き継ぎ |
| 肌と白い布は、光の当たる側が硬い境目で白く飛ぶ。髪の縁は光らず、暗い輪郭線のまま残る | 腕の外側が面で白く飛び、髪の縁のにじみが消える | 鼻に白い菱形のつやが出る | 候補 | `runs/2026-12-23-backlit-cel-4` |
| 髪のつやは、縁がギザギザの淡い帯を上側に1本だけ | 前髪の上側に帯状のつやが出る | なし | 確認済み | `runs/2026-12-23-backlit-cel-4`、`runs/2026-12-23-backlit-cel-12` |
| 面の中で色相が寒色から暖色へなめらかに移る淡いグラデーション | 髪の根元から毛先へ色が移り、暗部も軽くなる | 髪の縁に白い光が戻ることがある | 候補 | `runs/2026-12-23-backlit-cel-7` |
| 影は、青紫に寄せた澄んだ色で置く | 白い布と髪の影が青紫になる。肌の影は変わらない | 題材に色の指定がないと、髪と瞳まで紫に寄る | 確認済み | `runs/2026-12-23-backlit-cel-9`、`runs/2026-12-23-backlit-cel-12` |
| 明るい面を広く淡く残し、濃い影は細い筋に絞る | 2枚に1枚しか出ない | なし | 候補 | `runs/2026-12-23-backlit-cel-11` |
| 画面全体が明るく澄む | 安定した変化が出ない | なし | 候補 | `runs/2026-12-23-backlit-cel-9` |
| 肌を `flat cream` と書き、題材で `#FFEEE6` を指定する | 指定した色にならず、`#FEE4E3`〜`#FEE7E5` の桃色で顔から腕までそろう | 影の桃色 `#FFDEDC` と珊瑚色の頬も一緒に指定した場合 | 候補 | `runs/2026-12-24-backlit-cel-32`、`runs/2026-12-24-backlit-cel-34` |
| `porcelain ivory, painted under a cool white balance` と、部位ごとの色の一覧 (`The lower face and chin are the purest ivory, free of pink`、`Arms and chest shift slightly to pale peach`) | 顔が象牙色、腕が淡い桃色に分かれる。一色の桃色が消える | 題材の肌も部位ごとに色を分けた場合。顔は `#FFF3E4` の指定で `#FEEDE3` になり、少し黄色い | 候補 | `runs/2026-12-24-backlit-cel-35` |
| `The lit edge of each arm and shoulder is plain paper white` | 腕と肩の光側が、硬い境目のある純白の面になる | 題材で光側を `#FFFFFF` とした場合 | 候補 | `runs/2026-12-24-backlit-cel-35` |
| `Shade under the jaw: one clear reddish-brown shape, hard-edged` | 顎の下に濃い影が付く | 珊瑚色の影が胸元まで広がる | 候補 | `runs/2026-12-24-backlit-cel-35` |
| `one thin reddish-brown sliver under the chin`、`no shade falls below it`、`Collarbones: two or three thin beige pen strokes, no shading` | 首と胸元の影が消え、鎖骨が細い線だけになる | 顎の下の影もほぼ消える | 候補 | `runs/2026-12-24-backlit-cel-36` |
| 肌に `peach-pink`、題材に「淡い桃色」と書く | 肌全体が桃色に戻り、黄みが消える | `#FFE6DF` を指定しても `#FDD7DA` になる | 候補 | `runs/2026-12-24-backlit-cel-36` |
| 肌に `apricot cream`、題材に「淡い杏色 `#FFE8DB`」と書く | 腕と胸元が黄みを保った淡い色 `#FEE4DB` になる。`porcelain ivory` の顔と並べても桃色に寄らない | `peach-pink` を消した場合 | 候補 | `runs/2026-12-24-backlit-cel-37` |
| `Every color is clear and saturated, free of gray haze` と `Dark hair is a rich, warm version of its color, like red wine` | 髪の濁りが消える | 紫の髪が赤紫まで行き、鮮やかすぎる。題材の髪色にも赤紫を多く書いた場合 | 候補 | `runs/2026-12-24-backlit-cel-37` |
| `Hair color is subdued and elegant, like dyed silk, never neon` と `Dark hair is a deep, dusky version of its base color` | 鮮やかすぎる髪が落ち着き、色相が指定した色に近づく | 題材の髪色も「紫が主役、赤みは毛先だけ」とした場合 | 候補 | `runs/2026-12-24-backlit-cel-38` |
| `Hair never keeps one hue; it travels a third of the color wheel` と、頭頂部を青へ・毛先を赤へ寄せる指定 | 髪が青紫から赤紫へ移る | 題材の髪色も同じ幅に広げた場合。暗い所は青へ行きすぎる | 候補 | `runs/2026-12-24-backlit-cel-34` |
| `The background color is saturated and mid-dark, never pastel` | 背景の色が濃くなる | 題材の背景色も濃くすると、画面全体が暗くなり逆光の明るさが消える | 候補 | `runs/2026-12-24-backlit-cel-34` |
| `burns out to pure white across a third of the form` | 腕の白飛びが、面の3分の1ほどに広がる | なし | 候補 | `runs/2026-12-24-backlit-cel-17` |
| `Hair does not glow` | 効かない。髪の縁に白い帯が出る | 光を先に詳しく書いた文での結果 | 候補 | `runs/2026-12-24-backlit-cel-17` |
| `the shaded side of white cloth, pale lilac mixed with pink` | 布の影に藤色と桃色が混ざる | 白い布全体が藤色に寄ることがある | 確認済み | `runs/2026-12-24-backlit-cel-16`、`runs/2026-12-24-backlit-cel-23` |
| `a soft veil of cool blue light` を髪の片側に置く | 髪の縁が水色に光る | 髪から浮いて見える | 候補 | `runs/2026-12-24-backlit-cel-19` |
| `The head is a dark mass, its front in shade` と `The long hair fades from that dark to very pale at the ends` | 前髪が暗い面に沈み、毛先が背景の明るさまで抜ける | 髪の移りがエアブラシのようになり、淡い所の線と影が消える。題材の髪色も暗い色と淡い色に広げた場合 | 候補 | `runs/2026-12-24-backlit-cel-26` |
| `Dark hair is a deep, dusky version` と `Very dark: bangs, crown` を、明るい髪色の題材に使う | 金髪がくすんだオリーブ色に沈む | 紫と黒の髪では問題が出ない | 候補 | `runs/2026-12-24-backlit-cel-40` |
| `Every hair color travels: rich at the bangs, milky at the tips`、`never gray or olive`、`blond deepens to honey and apricot` | 金髪の濁りが消え、紫と黒の髪も崩れない | 筆の線と併用すると、金髪が橙に寄る | 確認済み | `runs/2026-12-24-backlit-cel-42`、`runs/2026-12-24-backlit-cel-43`、`runs/2026-12-24-backlit-cel-44` |
| `No object behind the figure keeps a readable outline` と `melted by a large aperture into big soft patches` | 人物の背景が大きなぼけになり、画面が明るくなる | 人物のいない遠景では効かない | 確認済み | `runs/2026-12-24-backlit-cel-42`、`runs/2026-12-24-backlit-cel-44` |
| `overexposed background` と `a third burns to white` | 背景が白く飛び、髪・頬・服に白い縁が付く | 目標より逆光が強く見える | 確認済み | `runs/2026-12-24-backlit-cel-46` |
| `Soft, even light fills the whole figure from the front` と `No glowing rim or halo runs around the figure` | 白い縁と白飛びが消える | 背景の白が目標より減り、少しくすむ | 確認済み | `runs/2026-12-24-backlit-cel-48`、`runs/2026-12-24-backlit-cel-50` |
| `Unspecified hair and eyes default to natural brown` | 髪色を書かない題材で、髪と瞳が紫に寄る漏れが止まる | なし | 候補 | `runs/2026-12-24-backlit-cel-56` |
| `High-key backlight` と `overexposed melted background` | 白飛びと肌の明るさが出る | 彩度が0.28から0.21へ、ほぼ黒が1%前後へ落ちる。`Bright backlight` と `bright melted background` に替えると、白を保って色が戻る | 確認済み | `runs/2026-12-26-backlit-cel-119`、`runs/2026-12-26-backlit-cel-120` |
| `Punchy contrast, clipped whites, solid inky blacks` と `Rich, saturated local color` | 短い文面で、黒・白・彩度が目標に並ぶ | 2つを同時に試した | 確認済み | `runs/2026-12-26-backlit-cel-120` |
| `Strong backlight, exposure set for the shaded side` | 腕と肩に広い白飛びが出る | 肌と髪が灰色に濁る | 候補 | `runs/2026-12-24-backlit-cel-58` |
| `Bright airy backlight, strong bounce light filling the face and skin` と `Skin stays the palest, cleanest tone after white` | 腕の白飛びを残したまま、肌が明るく澄む | 墨を増やす指定と併用すると、白飛びが硬い板になる | 候補 | `runs/2026-12-24-backlit-cel-59`、`runs/2026-12-24-backlit-cel-60` |
| `Cool periwinkle light spill over one side of the hair` | 髪の片側が青紫に移る | `tint` と書くと、境目のある別の色に見える。金髪の題材にも青紫が入る | 確認済み | `runs/2026-12-24-backlit-cel-59`、`runs/2026-12-24-backlit-cel-62`、`runs/2026-12-25-backlit-cel-63` |
| `Hair stays fully dark and crisp against the bright background` | 毛先まで輪郭と黒が残る | 画面全体が暗くなる | 候補 | `runs/2026-12-24-backlit-cel-62` |
| `cool lilac color grade`、`Hue-shifted blue-violet shadows`、`Cool violet ambient light on the crown` | 紫の髪では目立たない | 黒髪が紫に濁り、金髪の頭頂部に藤色の塊が出る。`The figure's own hues clear, never tinted by another color` と `Shadows shifted cooler within the same local color` に替えると消えるが、替えた176周目は「普通に綺麗なだけの絵柄」と不合格になった | 確認済み | `runs/2026-12-26-backlit-cel-168`、`runs/2026-12-26-backlit-cel-171`、`runs/2026-12-26-backlit-cel-176` |
| `Deep, softly muted main color against broad pure whites` と `dusty and rich to the tips, never neon or gray` | 髪色を変えずに、派手さが抜ける。白の面積も残る | `dusky main color` では金髪が灰色に寄る。`small pure whites` では白飛びが消える。`milky toward the tips` では毛先が淡くなる。元の紫の髪は赤茶に寄る | 確認済み | `runs/2026-12-26-backlit-cel-173`、`runs/2026-12-26-backlit-cel-174`、`runs/2026-12-26-backlit-cel-175`、`runs/2026-12-26-backlit-cel-176` |
| `Luminous color, silky gradients`、`Clear, jewel-toned color`、`highlights melting to white` | 色のある影と柔らかい階調が出る | ほぼ黒が0.0%になり、髪が発光した赤紫になる | 確認済み | `runs/2026-12-26-backlit-cel-177` |
| `Soft, even frontal light on the whole figure` と `Hair, arms and cloth free of rim light` | 題材に「後ろからの光」とあっても、人物の縁の光と白飛びが消え、髪の色と墨が戻る | 白が灰色に、肌が暗くなる | 確認済み | `runs/2026-12-27-backlit-cel-182` |
| `High-key, bright frontal light on the whole figure`、`One side of the crown lit from behind: pale, cool, airbrushed glow fading into the hair`、`white cloth at pure paper white`、`Overexposed background, its white areas clipped to pure white` | 逆光が頭の片側だけに残り、白と肌の明るさが戻る | - | 候補 | `runs/2026-12-27-backlit-cel-183` |
| `Lit side of arms, shoulders and sleeves burnt to pure white across a third of the form, hard-edged` | 腕は白く飛ばず、袖の筋と髪の片側に白い縁が付く | `Near-black hair hollows, the darkest shapes in the picture` と同時に試し、背景が暗く沈んだ | 候補 | `runs/2026-12-26-backlit-cel-166` |
| `Solid ink wedges deep between hair sheets, behind the neck, under cloth` | 首の後ろと髪の奥に、黒い面が戻る | 前の行の文と同時に試した | 候補 | `runs/2026-12-26-backlit-cel-166` |
| `Bright, airy backlight`、`Background lit brighter than the figure, half of it near white`、`Pure, cool paper whites, skin the cleanest, palest tone after white` | 物の多い庭の背景でも、明るい大きな面になる。ほぼ白が4.5%から10.0%へ増える | ほぼ黒が0.4%まで減り、髪の奥とまつ毛が淡くなる | 候補 | `runs/2026-12-26-backlit-cel-167` |
| `near-black shadows` と `Hair stays fully dark` を外し、`Slim blade-shaped hair shadows in a deep, saturated shade of the hair color, one step darker than the lock` と、`[NEGATIVE]` の `Black hair shadows` を書く | 髪の黒い影が消え、明るさと白の面積が目標に並ぶ | 黒が目標の半分以下に減り、紫の髪が赤紫に寄る | 候補 | `runs/2026-12-25-backlit-cel-92` |
| 髪の影を `in a deep shade shifted toward cool blue-violet`、`sinking to near-black violet only in the deepest overlaps` と書く | 赤紫に寄った髪が紫に戻り、奥の締まりも戻る | 同じ周で白の面積が減り、虹彩が赤橙に寄った。揺れとは分けていない | 候補 | `runs/2026-12-25-backlit-cel-93` |
| `Cool lilac color grade: wine tones turn violet, pinks turn lilac, in mid-tones and lights alike` と、`[NEGATIVE]` の `Wine-red or hot-pink hair` | 題材の髪色を変えずに、紫の髪の中間の色相が309度から298度へ動き、目標 (296度) に並ぶ。金髪・葉・海の色は変わらない | 白まで藤色に染まる。`Whites stay outside the grade: pure, blown-out paper white` を足すと戻る。人物のいない題材では影が藤色に寄る | 確認済み | `runs/2026-12-25-backlit-cel-103`、`runs/2026-12-25-backlit-cel-104`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-107` |
| `Full contrast on the figure, no veil of light over it, hair ends solid and clear-edged` と、髪の束の間・首の後ろ・布の下の墨のくさび | 毛先を溶かすもやが消え、髪の束がはっきりする | 毛先が少し霞む出力が、まれに残る | 候補 | `runs/2026-12-25-backlit-cel-99`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-106` |
| `Cool periwinkle tint over one side of the hair` を `Cool indigo-violet light soaking gradually into the crown and outer hair, no visible border` に替える | 髪の片側に出ていた、境目のある青紫の帯が消える | なし | 候補 | `runs/2026-12-25-backlit-cel-99`、`runs/2026-12-25-backlit-cel-100`、`runs/2026-12-25-backlit-cel-101`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-108` |
| `Cool daylight white balance, reds shifted toward blue-violet` と `dusty luminous mid-tones between inky darks and crisp whites` | 暗い頭から淡い毛先へなめらかに移る | コントラストが下がり、ユーザーの期待から外れる。頭の髪が茶に濁る。逆光の行も同時に変えた | 候補 | `runs/2026-12-25-backlit-cel-67` |
| `Cool periwinkle ambient light melting gradually into the outer hair` | 髪の片側の、境目のある青紫の帯が消える | 青紫そのものも弱まる | 候補 | `runs/2026-12-25-backlit-cel-67` |
| `Icy gray-white skin with a faint lavender cast, like unglazed white bisque` と `Warm color on skin only in blush, ears, fingertips and knees`。題材の肌・髪・配色も寒色に書き換える | 桃色に染まった肌が青みのある白になり、橙の差し色だけが浮く | 肌が少し紫に寄る。`Cool porcelain-white skin` と `Skin as the coolest, cleanest pale tone` では動かなかった | 候補 | `runs/2026-12-31-porcelain-cutout-1`、`runs/2026-12-31-porcelain-cutout-3` |

## 顔

| 表現 | 出た効果 | 副作用・条件 | 確度 | 根拠 |
| --- | --- | --- | --- | --- |
| `tiny dot nose` | 鼻が小さな点だけになる | なし | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `irregular color blotches inside the irises` | 虹彩が色の面に割れる | 多角形の宝石風になる。日本語の文では虹色になる | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| `wide soft blush` | 頬が広く赤くなる | 斜線が付く | 確認済み | `runs/2026-12-23-backlit-cel-1` |
| 頬から目の下まで広くぼかした、濃いめの赤み。その中に、細く短い縦線をごく薄く並べる | 赤みが広く濃くなり、線が縦に近づく | 線はやや目立つ | 候補 | `runs/2026-12-23-backlit-cel-6` |
| 赤みの中の縦線は、赤みに溶けてほとんど見えない | 頬の線が薄くなる | 細い斜線がわずかに残ることがある | 候補 | `runs/2026-12-23-backlit-cel-11` |
| 星形・十字のきらめき | 五角の星、大きな十字が描かれる | 位置・大きさ・数まで書く | 候補 | 引き継ぎ |
| 小さな星形のきらめきが1つ | 五角の星になりやすい | まれに四方向の光になる | 候補 | `runs/2026-12-23-backlit-cel-3` |
| 細く小さな四方向の光が1つ | 瞳に細い十字の光が入る | なし | 確認済み | `runs/2026-12-23-backlit-cel-3`、`runs/2026-12-23-backlit-cel-12` |
| 虹彩は暗い地に、明るい光の溜まりがいくつか不規則に灯る | 丸いつやが複数入る | 十字の光が消えるか埋もれる | 候補 | `runs/2026-12-23-backlit-cel-5` |
| 二重の細い線。上まぶたは黒く太い塊で、目尻にだけ数本のまつ毛が鋭く伸びる | まつ毛が黒い塊にまとまる | 塊が太くなりすぎることがある | 確認済み | `runs/2026-12-23-backlit-cel-7`、`runs/2026-12-23-backlit-cel-12` |
| 上まぶたは黒く締まった細めの塊 | 「太い塊」との差が安定しない | なし | 候補 | `runs/2026-12-23-backlit-cel-9` |
| `one unbroken flat cream tone with a single black dot for the nose` | 鼻のつやが消え、点だけになる | なし | 確認済み | `runs/2026-12-24-backlit-cel-19`、`runs/2026-12-24-backlit-cel-23` |
| `irises painted like dark water catching light: small broken glints ... dark gaps left between them` | 虹彩の光が不揃いになり、暗い隙間が残る | なし | 候補 | `runs/2026-12-24-backlit-cel-20` |
| `irregular glowing blots ... running together` | 光が虹彩の下半分に集まる | 雲のように連なる | 候補 | `runs/2026-12-24-backlit-cel-17`、`runs/2026-12-24-backlit-cel-19` |
| `dark red strokes in the black lashes` | まつ毛が束に分かれ、赤茶が混じる | 長く伸び、赤が目立つことがある | 確認済み | `runs/2026-12-24-backlit-cel-14`、`runs/2026-12-24-backlit-cel-23` |
| `coral blush laid on like airbrushed powder` | 赤みが広く濃くなる | 頬の斜線は薄くなるが消えない | 候補 | `runs/2026-12-24-backlit-cel-21` |
| `cheeks are flat and lean: ... one clean, nearly straight line ... narrowing steadily into a V and ending in a small, fine, softly pointed chin` | 頬のふくらみが消え、顔が細くなる | 顎先がV字に尖りすぎる。題材の文から逆の輪郭の指定を消し、画角を引いた場合 | 候補 | `runs/2026-12-24-backlit-cel-24` |
| `Low on the face the jaw turns in one smooth wide curve` / `The chin tip is round and blunt, like the end of an egg` | V字の顎が広がる。頬のまっすぐな線は残る | 先端の角は消えきらない | 候補 | `runs/2026-12-24-backlit-cel-25` |
| 両目の目尻から目尻までの幅を、画面の横幅に対する割合で書く | 効かない。`4分の1` で3割前後になり、`5分の1` に下げても変わらない | 題材の文に書いた場合 | 候補 | `runs/2026-12-24-backlit-cel-25`、`runs/2026-12-24-backlit-cel-29` |
| 題材に `Head gently tilted toward the right edge of the image, the eye on the right slightly lower` と書く | 頭が画面の右へ15〜20度傾く | 目の高さの文を外して角度 (`about ten degrees`) だけにすると、左へ傾いた。109〜113周目では、10枚中8枚が左へ傾いた | 候補 | `runs/2026-12-25-backlit-cel-95`、`runs/2026-12-25-backlit-cel-97`、`runs/2026-12-25-backlit-cel-98`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-108` |
| 題材に `Head nearly upright, tipped just a touch clockwise as seen in the image: crown a little to the right, chin a little to the left, the eye on the right lower than the eye on the left by only one eye height` と書く | 頭が画面の右へ約8〜14度傾く。4枚とも右 | - | 候補 | `runs/2026-12-25-backlit-cel-115` |
| 題材に `crown leaning toward the upper right corner, chin pointing to the lower left, eye line sloping gently down from left to right` と書く | 4枚とも右へ傾く | 約18〜26度まで傾く | 候補 | `runs/2026-12-25-backlit-cel-114` |
| 題材に `Tilted head` とだけ書く | 頭の傾く向きが1枚ごとに変わる。38枚中、右が14枚、左が24枚 | なし | 候補 | `runs/2026-12-25-backlit-cel-93` |
| 題材に `Head tilted slightly toward the right edge of the image, the eye on the right sitting a little lower` と書く | 頭が画面の右へ傾く | `slightly` でも約23度まで傾く。1枚だけの確認 | 候補 | `runs/2026-12-25-backlit-cel-93` |
| 題材の構図を `High-angle close framing, upper body filling the frame` から `High-angle medium framing from two steps back, background visible on both sides of the figure` に替える。`Crown cropped by the top edge` は残す | 髪を含む頭の幅が画面の38%から32%に、肩幅が50%から46%に縮む | 39周目のような引きすぎは起きない | 候補 | `runs/2026-12-25-backlit-cel-91` |
| 題材の構図に「カメラから2歩離れた中景」と、顔の左右に見える髪と背景を書く。絵柄に `The head is small for an anime figure` と `The face alone is much narrower than the shoulders` を足す | 顔が画面の中で大きく縮む。目尻から目尻までが約26%から約17%になる | 目標より小さくなりすぎる。顎の先が尖る。どちらの文が効いたかは分けていない | 候補 | `runs/2026-12-24-backlit-cel-39` |
| `Hot coral blush fills each cheek from the lower lid down` | 赤みが目の下から広く濃く入る | 頬の斜線は残る | 候補 | `runs/2026-12-24-backlit-cel-29` |
| `Eyes heavy-lidded but soft, the lower lid a gentle round curve` と `Large irises, cut by the upper lid, touching the lower lid` | 細長く鋭い目が柔らかくなる | 目が縦に開きすぎる | 候補 | `runs/2026-12-24-backlit-cel-29` |
| 顔の配置を部位どうしの位置関係で書く (`The nose sits right under the eyes, level with the lower lids`、`The mouth is halfway between the eyes and the chin tip`、`Ears set low: their tops start below the eyes, at nose level`) | 鼻・口が上がり、耳が下がって髪に半分隠れる | 鼻は指定ほど上がらない | 候補 | `runs/2026-12-24-backlit-cel-30` |
| `The lower face is a wide shallow bowl` と `The jaw is one continuous U-shaped arc from ear to ear` | 顎が広い弧になり、先の角がほぼ消える | 顔が画面の中で大きくなることがある | 候補 | `runs/2026-12-24-backlit-cel-31` |
| `A small slanted lozenge with all its corners rounded off` と `Both ends are blunt and round, never tapering to a point` | 笑った口の両端が丸くなり、縦に開く | 線の太さは均一。八重歯を輪郭の切り欠きにする指定は効かない | 候補 | `runs/2026-12-24-backlit-cel-31` |
| `Eyes small for an anime face, relaxed and warm` と `a low, soft leaf shape, drooping at the outer end` | 目が小さく柔らかくなり、挑発的な鋭さが消える。鼻と口の高さも目標に並んだ | なし | 候補 | `runs/2026-12-24-backlit-cel-32` |
| `sketched with a few loose pen strokes, no eyeliner wing` と `four loose single hairs, spread apart like a fan` | まつ毛が1本ずつ離れ、前髪にかかる | 目尻の毛は赤く長くなりやすい | 候補 | `runs/2026-12-24-backlit-cel-32` |
| `a dark murky ground with no smooth gradient` と `Bright wavy ripples break across it, like light in a pool` | 虹彩の光が割れ、暗い地が残る | 瞳孔がはっきり描かれる | 候補 | `runs/2026-12-24-backlit-cel-32` |
| `No pupil is drawn; the dark ground simply runs through` | 瞳孔が消える | なし | 候補 | `runs/2026-12-24-backlit-cel-33` |
| `half-closed` を絵柄に書く | 目を開けた指定でも、驚いた顔でも半目になる | なし | 確認済み | `runs/2026-12-24-backlit-cel-40` |
| `The scene's expression decides how far the eyes open` | 題材の表情に応じて目が開く | 開き方を書かない題材では半目になる | 候補 | `runs/2026-12-24-backlit-cel-41`、`runs/2026-12-24-backlit-cel-44` |
| 口を表情で分けず、`Teeth, when they show, are one plain white shape, undivided` と線の描き方だけを書く | 笑み・閉じた口・小さく開いた口のどれも崩れず、歯の区切り線が消える | なし | 候補 | `runs/2026-12-24-backlit-cel-41` |
| `dark wine red` のまつ毛 | 目尻に赤いアイラインが付く | `short ragged black clumps at the outer corner only` で消える | 候補 | `runs/2026-12-24-backlit-cel-40`、`runs/2026-12-24-backlit-cel-43`、`runs/2026-12-24-backlit-cel-44` |
| `Iris, lower half: soft round blobs of glowing light, pooled` | 瞳の下半分が明るくなる | なめらかな移りになり、光の塊は出ない | 候補 | `runs/2026-12-24-backlit-cel-44` |
| `The lower face is a wide shallow bowl, broad at the ears` | 顔が短く横に広くなり、別のキャラで太って見える | 髪が頬を隠さない髪型で目立つ | 確認済み | `runs/2026-12-24-backlit-cel-44` |
| `slim and slightly long` と `narrows steadily from the eyes to the chin` | 顔が細くなる | 長くなりすぎ、顎がV字に尖る | 確認済み | `runs/2026-12-24-backlit-cel-45` |
| `Below the mouth, the jaw turns in one smooth, soft curve` と `like the narrow end of an egg` | 細さを保ったまま、顎の尖りが取れる | 短髪の題材では顔が長めに残る | 確認済み | `runs/2026-12-24-backlit-cel-46` |
| `Body, slim and fine-boned for any gender` の節 (細い首、狭いなで肩、細い腕) | 厚い服や長袖でも、首・肩・腕が細く見える | なし | 確認済み | `runs/2026-12-24-backlit-cel-45`、`runs/2026-12-24-backlit-cel-46` |
| `a tall empty area of plain skin` を口の下に書く | 頬と顎が縦に長くなる | なし | 確認済み | `runs/2026-12-24-backlit-cel-46` |
| `The mouth sits close below the nose, high on the face` と `Mouth to chin is shorter than eyes to mouth` | 頬と顎が縦に短くなり、細さは保たれる | 短髪と男性の題材では、まだ長め | 確認済み | `runs/2026-12-24-backlit-cel-47`、`runs/2026-12-24-backlit-cel-50` |
| `Short lower face, softly rounded blunt chin, full smooth cheek contour` と、`[NEGATIVE]` の `Pointed chin, long face, sultry expression` | 顎が短く丸くなり、色気のある大人びた顔が消える | 男性の題材では顎が長めに残る | 確認済み | `runs/2026-12-24-backlit-cel-54`、`runs/2026-12-24-backlit-cel-56` |
| `Small, compact face framed by voluminous hair, slender neck` と `Narrow sloping shoulders` | 顔が小さくなり、首と肩に骨格が出る | `Short lower face, blunt small chin` だけでは顎が尖る | 候補 | `runs/2026-12-24-backlit-cel-58` |
| `Small, narrow, wide-set eyes, drooping outer corners` | 目が細くなり、目尻が垂れる | 上まぶたが平らになり、意地悪な目つきになる | 候補 | `runs/2026-12-24-backlit-cel-58`、`runs/2026-12-24-backlit-cel-59` |
| `softly arched upper lids` と `Thick, messy black upper lash strokes with dark red undertones, uneven spiky outer clumps` | 目つきが和らぎ、まつ毛が荒い束に分かれる | 赤いまつ毛が外へ長く跳ねる | 候補 | `runs/2026-12-24-backlit-cel-60`、`runs/2026-12-24-backlit-cel-61` |
| `Modest-sized eyes reaching the face edges, softly arched upper lids` を消し、`Eyes small for an anime face, relaxed and warm, each a low, soft leaf shape` を書く | 縦の開きが下がり、目の間が空く。目つきは柔らかい | 片目の横幅は動かない。虹彩が赤く平らになったが、揺れとは分けていない | 候補 | `runs/2026-12-25-backlit-cel-89` |
| 輪郭の行に `Small, compact head, hair lying close to the skull` を、`[NEGATIVE]` に `Oversized head, puffy hair volume` を足す | 効かない。頭も顔も小さくならない | 肩幅が広がったが、揺れとは分けていない | 候補 | `runs/2026-12-25-backlit-cel-90` |
| `Upper lid as one thick, solid, tapering black brush stroke` と、`fraying into three or four separate, thin, uneven hairs` | 細い線の重なりだった上まぶたが、黒い塊とばらけた毛になる。目つきが柔らかくなる | 毛のほぐれを書かないと、目尻がくさび形に伸びる。`maroon` を添えると、赤いアイラインが付くことがある | 候補 | `runs/2026-12-25-backlit-cel-95`、`runs/2026-12-25-backlit-cel-96`、`runs/2026-12-25-backlit-cel-104`、`runs/2026-12-25-backlit-cel-105` |
| `soft cheeks curving into a small, blunt, rounded chin` と、`Angular, faceted turns in hair and cloth only, one smooth continuous curve along the jaw` | V字に尖る顎が丸くなり、間延びもしない | なし | 確認済み | `runs/2026-12-25-backlit-cel-96`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-107` |
| `hot coral-pink flush filling each whole cheek from the lower lid down to mouth level, clearly visible at thumbnail size` | 頬の赤みが、目標と同じ広さと濃さになる | `dense, warm rosy-coral blush ... broadly over both cheeks` では動かなかった | 確認済み | `runs/2026-12-25-backlit-cel-97`、`runs/2026-12-25-backlit-cel-98`、`runs/2026-12-25-backlit-cel-105`、`runs/2026-12-25-backlit-cel-107` |
| 虹彩の光を `Light broken on rippling dark water, low in each iris: a ragged, wavy cluster of brilliant, self-lit patches, a few large, many tiny, broken apart by thick, dark, hand-inked curls` と書く | 暗い地に、縁の硬い割れた光が集まる。左右の縁が暗い帯になり、瞳孔が消える | 渦は目標より単純で、ぎざぎざした面になる。緑の瞳では瞳孔が出る | 候補 | `runs/2026-12-25-backlit-cel-101`、`runs/2026-12-25-backlit-cel-102`、`runs/2026-12-25-backlit-cel-106`、`runs/2026-12-25-backlit-cel-108` |
| `small hard-edged puddles ..., irregular like spilled paint` と `Flat-painted irises` | 虹彩が、上下2色のベタ塗りになる | なし | 候補 | `runs/2026-12-25-backlit-cel-100` |
| `Luminous iris-colored spill bleeding past both lower corners onto the eye white` | 目尻の下に、桃色の宝石のような印が付くことがある | `Soft iris-colored glow at the lower rim corners` で消える | 候補 | `runs/2026-12-25-backlit-cel-97`、`runs/2026-12-25-backlit-cel-98` |
| 虹彩の光に `violet-pink` や `pink glow` と色を直接書く | 紫の瞳では目標の色になる | 緑の瞳に、桃色の粒と赤い瞳孔が出る。`a vivid, paler tint of the same iris color` と `its cooler neighbor hue` に替えると漏れが止まり、紫の瞳の質も落ちない | 候補 | `runs/2026-12-25-backlit-cel-94`、`runs/2026-12-25-backlit-cel-107`、`runs/2026-12-25-backlit-cel-108` |
| `shoulder line only slightly wider than the head, sloping steeply down from the neck, small shoulder caps`、または `head slightly large for the body, narrow sloping shoulders tucked in close beneath it` | 効かない。肩幅は顔の2.0〜2.15倍のまま (目標は1.8倍) | 題材に `both arms straight down` とある場合。比率の文では、目が少し大きく開いた | 候補 | `runs/2026-12-25-backlit-cel-109`、`runs/2026-12-25-backlit-cel-110` |
| `Narrow, gently sloping shoulders, well under two face widths across, clothes included` と、光の行から `shoulders` を外す変更 | 画面に占める肩幅が目標に並ぶ。顔も小さいため、顔と比べた肩幅は少ししか縮まない | 2つを同時に変えたため、どちらが効いたかは不明 | 候補 | `runs/2026-12-25-backlit-cel-111` |
| `Generously sized head on a small, slender body` (`Petite` は外す) | 金髪のキャラは頭が大きく肩が細く見える。紫のキャラはほぼ変わらない | - | 候補 | `runs/2026-12-25-backlit-cel-112` |
| `Strong perspective foreshortening on the figure: face and hair large and nearest to the viewer, shoulders, arms and torso set back behind them, visibly smaller and narrower` | 顔が大きくなり、顔と比べた肩幅が2.4倍から2.0倍へ縮む (目標は1.8倍)。2つの題材で効いた | 111・112周目の文と併用。画面に占める肩幅は縮まない。紫のキャラは2枚とも頭が左へ傾き、1枚に瞳孔が出た。`v115-content` では、髪が平たくなり、毛先が白くかすんだ | 候補 | `runs/2026-12-25-backlit-cel-113` |
| `Face and hair large, shoulders, arms and torso visibly smaller and narrower than the head calls for` と `Whole figure in one sharp focal plane, hair, arms and cloth inked and detailed as crisply as the face` | 肩の狭さをほぼ保ったまま、髪の細い毛と毛束の間の影が戻り、毛先のかすみが消える | 光の行を `Broad pure-white clipped planes` に戻す変更と同時に試した。どちらが効いたかは不明 | 候補 | `runs/2026-12-25-backlit-cel-117` |
| 圧縮した文面に `Large face and hair, undersized shoulders, arms, torso`、`Hair silhouette as wide as the shoulder line`、`Slender neck, thin arms and wrists, slight flat torso` と、`[NEGATIVE]` の `Small head on a wide body` を書く | 顔と比べた肩幅が2.5倍から2.2倍へ縮み、胴が薄くなる (目標は1.8倍) | 袖の膨らんだ金髪の題材では、縮んだとは言えない。遠近の用語を足しても変わらない | 候補 | `runs/2026-12-26-backlit-cel-127`、`runs/2026-12-26-backlit-cel-128` |
| 圧縮した文面に、117周目の頭・首・肩・腕の説明文5行をそのまま戻す | 顔と比べた肩幅が2.5倍から2.0倍へ縮む | 約55語増える。1.9〜2.2倍と、1枚ごとの差が大きい | 候補 | `runs/2026-12-26-backlit-cel-126` |
| 圧縮した文面に `Shoulder contour breaks at one sharp corner, then drops in a straight line down the arm` と、`[NEGATIVE]` の `Ball-shaped shoulders, domed deltoids, bulging upper arms` を書く | 4枚とも肩先が角で折れ、腕がまっすぐ細く落ちる。肩幅は広がらない | ユーザーは「カクカクすぎる」と不採用。禁止の行を外すと、はっきりした角は4枚中2枚に減る | 候補 | `runs/2026-12-26-backlit-cel-133`、`runs/2026-12-26-backlit-cel-136` |
| 圧縮した文面に `Compact, softly turned shoulders, slim arms` と、`[NEGATIVE]` の `Bulky shoulders, thick upper arms` を書く | 肩が小さくまとまり、角が立たない。膨らんだ袖も自然な形になる | ユーザーは「体の構造が変になった」と不採用。肩先に丸みは残る | 候補 | `runs/2026-12-26-backlit-cel-150`、`runs/2026-12-26-backlit-cel-152` |
| 同じ `[NEGATIVE]` と `Willowy frame, dainty shoulders, slim arms` か `Lithe, fine-boned build, neat slim shoulders` を書く | 角は立たないが、肩の丸みが150周目より大きい | - | 候補 | `runs/2026-12-26-backlit-cel-149`、`runs/2026-12-26-backlit-cel-151` |
| `sharp ink accents` と `Pure paper whites, luminous pale skin` を戻す | ほぼ黒が平均1.5%から3.3%へ、ほぼ白が平均12.0%から14.6%へ戻る (目標は3.2%と13.8%) | - | 候補 | `runs/2026-12-26-backlit-cel-152` |
| 同じ `[NEGATIVE]` と `Shoulder top runs nearly flat out to the tip, turns down in one tight rounded bend, then drops in a straight line down the arm` を書く | 肩の上が平らに伸び、先端で小さく曲がり、腕がまっすぐ落ちる。角は立たない。ユーザーが選んだ肩に、8枚中6枚がそろう | ユーザーは「少し角ばっている」「服をきたら衣装が変」と不採用。残りは少し丸い。`Near-flat shoulder tops, one tight rounded bend at the tip, straight drop down the arm` へ短くすると、丸みが戻る。`[LINEWORK]` に置いても効かない | 候補 | `runs/2026-12-26-backlit-cel-143`、`runs/2026-12-26-backlit-cel-145`〜`148` |
| 同じ `[NEGATIVE]` と `Shoulder contour turns at the tip in one tight rounded bend, then drops in a straight line down the arm` を書く | 角を立てずに、肩先の曲がりが少し小さくなり、腕がまっすぐ落ちる | 効果は控えめ。左肩は丸みが残りやすい | 候補 | `runs/2026-12-26-backlit-cel-140` |
| 同じ `[NEGATIVE]` と、`one small soft curve`、`softly rounded corner`、`slope softly`、上腕の太さをそろえる文、腕の直線だけの文のどれかを書く | 効かない。`soft` を入れると丸い肩に戻る | - | 候補 | `runs/2026-12-26-backlit-cel-137`、`runs/2026-12-26-backlit-cel-138`、`runs/2026-12-26-backlit-cel-139`、`runs/2026-12-26-backlit-cel-141`、`runs/2026-12-26-backlit-cel-142` |
| 圧縮した文面に、同じ `[NEGATIVE]` と `Boxy planar shoulders, squared-off tips, flat sides` か `Bony pointed shoulders, flat deltoids, skinny upper arms` を書く | 効かない。肩先は丸いまま | - | 候補 | `runs/2026-12-26-backlit-cel-134`、`runs/2026-12-26-backlit-cel-135` |
| 圧縮した文面に `sharp acromion points`、`Straight thin arms` と、`[NEGATIVE]` の `rounded deltoids` を書く | 4枚中3枚で、片方か両方の肩先に弱い角が出る | 残りは丸いまま。`crisp angular corner at each shoulder tip` に替えると、4枚とも丸い | 候補 | `runs/2026-12-26-backlit-cel-130`、`runs/2026-12-26-backlit-cel-131` |
| 題材側で、細いフリルを、肩先にかぶさる大きなフリルに替える | 肩先の丸みが隠れて角ばり、腕が細くまっすぐ見える | 広がりを抑えないと、フリルが肩の外へ張り出す。4枚中1枚は、フリルが腕へ落ちて丸い肩が出る | 候補 | `runs/2026-12-26-backlit-cel-132` |
| 圧縮した文面で、`slim narrow-shouldered build`、`Narrow nadegata sloping shoulders`、`Six-heads-tall proportions`、`Shoulders under two face-widths across` と書く | 効かない。肩幅は2.3〜2.5倍のまま | - | 候補 | `runs/2026-12-26-backlit-cel-122`、`runs/2026-12-26-backlit-cel-123` |
| `Petite inverted-egg face` の1行だけで輪郭を書き、`Short, wide lower face`・`wide-set eyes`・`broad empty cheeks` を消す | 横に広い顔が一度で細くなる | 角ばった線の指定と併用すると、顎がV字に尖る | 候補 | `runs/2026-12-25-backlit-cel-63` |
| 輪郭の1行に `round chin tip, nose and mouth gathered high beneath the eyes` を足す | 効かない | 顔がまた横に広がり、目が横に長くなる | 候補 | `runs/2026-12-25-backlit-cel-64` |
| `Petite, soft egg-shaped face` と `Small, gentle tareme eyes` | 細さを保ったまま顎先が丸くなり、目つきが柔らかくなる | 鼻と口が低く、間延びする | 候補 | `runs/2026-12-25-backlit-cel-65` |
| `with a short midface` | 鼻と口の高さは、目測の誤差を超えて動かない | なし | 候補 | `runs/2026-12-25-backlit-cel-66` |
| `Dusky, smoky dark irises` と `Hard-edged, scalloped cloud-shaped light patches floating low, split left and right by dark gaps`。`[NEGATIVE]` に `Smooth iris gradient, round pupil, concentric iris rings` | 暗い地が残り、縁の硬い光が左右に分かれる | 光が雲の絵そのものになり、地が灰色で平らになる | 候補 | `runs/2026-12-25-backlit-cel-68` |
| `White four-point glint with a colored halo` | 十字の光の縁に、瞳の色がにじむ | 十字が大きくなる | 候補 | `runs/2026-12-25-backlit-cel-68` |
| `mottled jewel-dark local hue` と `Melted, marbled puddles of bright iris-colored light` | 地の灰色が消え、濃い紫になる | 光が宝石風の面に割れ、下半分が埋まる | 候補 | `runs/2026-12-25-backlit-cel-69` |
| `Two pale, hard-edged paint blobs of glowing light floating low, lumpy and lopsided, dark swirls cutting into them` | 縁の硬い不定形の光が浮き、暗い渦が食い込む。暗い地も残る | 塊が大きく、細かい切れ込みは出ない。同じ文面の3枚のうち1枚でしか出なかった。75周目でもなめらかな山になった | 候補 | `runs/2026-12-25-backlit-cel-70`、`runs/2026-12-25-backlit-cel-75`、`runs/2026-12-25-backlit-cel-83` |
| `the upper half shifted toward cool blue-violet shadow` | 虹彩の地が、青みのある暗い紫になる | 72周目では、光が橙色の芯を持つなめらかな楕円に戻った。瞳が紫以外の題材では未確認 | 候補 | `runs/2026-12-25-backlit-cel-71`、`runs/2026-12-25-backlit-cel-72` |
| `broken into splashes by dark swirls` と `Vivid iris-colored light smears spilling past both lower corners` | 光が花の形になり、目尻に桃色のアイラインが付く | どちらの文が花にしたかは分けていない | 候補 | `runs/2026-12-25-backlit-cel-71` |
| `Perfectly circular irises, as wide as they are tall, top and bottom hidden behind the lids` | 虹彩が横に広く丸くなる | 丸い瞳孔となめらかな光が出たが、この文がなくても出るため、副作用とは言えない | 候補 | `runs/2026-12-25-backlit-cel-73`、`runs/2026-12-25-backlit-cel-83` |
| `Wide, shallow eye openings` と `Large round irises, much bigger than the eye opening, cropped by both lids to a broad horizontal band` | 縦長に見えた虹彩が、まぶたに切られた正円に見える。暗い地と光の塊は残る | 虹彩の幅が目標より広くなる | 候補 | `runs/2026-12-25-backlit-cel-74` |
| 虹彩の文に `perfectly circular` の1語を差し込む | 効かない。縦長のまま | 大きな瞳孔が出る | 候補 | `runs/2026-12-25-backlit-cel-78` |
| `Wide, squat, disc-shaped irises, slightly broader than tall` | 虹彩の幅が広がる | 縁の弧は縦長のまま | 候補 | `runs/2026-12-25-backlit-cel-79` |
| `heavy low upper lids in a soft curve` と `Round irises, as wide as they are tall, the low upper lid covering the top half` | まぶたに切られた丸に見え、左右に太い弧が出る | 目尻に赤いアイラインが付いたが、この文がなくても出るため、副作用とは言えない | 候補 | `runs/2026-12-25-backlit-cel-80`、`runs/2026-12-25-backlit-cel-83` |
| `heavy low upper lids` に `Perfectly circular irises, as wide as they are tall` と `No pupil, the dark ground running straight through the center` を合わせる | 丸いまま、見えている帯がさらに低くなる。瞳孔は出ない | 光が橙色の雲になり、地に細い線が一面に入る | 候補 | `runs/2026-12-25-backlit-cel-81` |
| `Two hard-edged paint blobs in a pale, glowing tint of the iris color floating low` | 光が虹彩の色のまま、ぎざぎざした不定形で下に広がる | 十字の光のにじみが消えたが、この文がなくても消えることがある | 候補 | `runs/2026-12-25-backlit-cel-82`、`runs/2026-12-25-backlit-cel-83` |
| `Thick black brush bars on the left and right rims only` を `Thick black brush arcs on the left and right rims only, both curving along one perfect circle` に、上まぶたを `low, softly curved upper lids` に変える | 左右の縁が太い弧になり、下へ向かって内側に回り込む。7枚中7枚 | 見えている帯は低くならない。縦横の比は、測り方で結果が割れる | 候補 | `runs/2026-12-25-backlit-cel-84`、`runs/2026-12-25-backlit-cel-85`、`runs/2026-12-25-backlit-cel-86`、`runs/2026-12-25-backlit-cel-87`、`runs/2026-12-25-backlit-cel-88` |
| `Dusky, pupil-less irises` と、`[NEGATIVE]` の `any pupil` | 瞳孔がほぼ消える。同じ文面の3枚すべてで消えた | 光が、なめらかな半円・雲・ハートの形になる | 候補 | `runs/2026-12-25-backlit-cel-86`、`runs/2026-12-25-backlit-cel-87` |
| `Modest round irises, upper and lower thirds hidden behind the lids, only a short, wide middle band showing between near-vertical side rims` | 虹彩の幅が目標に近づく | 目の開きの高さは変わらず、縁の弧は縦長のまま | 候補 | `runs/2026-12-25-backlit-cel-75` |
| `One low, wide splash of pale glowing light` と `dark curling notches biting deep into it from above` | 切れ込みが縦長の瞳孔になり、猫の目に見える | 光はなめらかなグラデーションになる | 候補 | `runs/2026-12-25-backlit-cel-76` |
| `paint blobs of light floating low, scalloped, lumpy and lopsided, split left and right by dark swirls` | 光が左右に分かれ、中央がくぼむ | 丸を積んだ雲の形になり、地に渦の線が一面に入る | 候補 | `runs/2026-12-25-backlit-cel-77` |
| `Water-caustic light pooled low`、または `Ragged glowing water-light patches, dark ink curls` | 効かない。割れた光が出ず、なめらかな2色の虹彩になる | - | 候補 | `runs/2026-12-26-backlit-cel-118`、`runs/2026-12-26-backlit-cel-121` |
| `[NEGATIVE]` に `pupils` と書く | 瞳孔は消えず、かえって4枚中3枚以上に出た | 虹彩とまつ毛の文も同時に変えた | 候補 | `runs/2026-12-26-backlit-cel-121` |
| 圧縮した文面に `Thick brush-stroke upper lids, dry-brush tips splitting into loose hairs` と書き、`[NEGATIVE]` の `winged eyeliner, long lashes` などの顔の禁止語を外す | 目尻のくさび形が、細い毛の束にほどける | 4枚中1枚は尖りが残る | 候補 | `runs/2026-12-26-backlit-cel-156`、`runs/2026-12-26-backlit-cel-157` |
| `Soft-arched brush-stroke upper lids, ending at the eye corner`、`Three loose, hair-thin lashes fanning past the corner` と、`[NEGATIVE]` の `solid wedge-shaped eye corners` を書く | 効かない。くさび形が残る | 上まぶたの線が細くなる | 候補 | `runs/2026-12-26-backlit-cel-155` |
| `pupil-less` を外し、`one continuous dark ground` で代える | 瞳孔が出る。`pupil-less` を戻すと、紫の瞳の4枚すべてで消えた | 緑の瞳では、`pupil-less` があっても出る | 候補 | `runs/2026-12-26-backlit-cel-156`、`runs/2026-12-26-backlit-cel-157` |
| `White four-point star at the iris center in place of a pupil` と `Dusky, pupil-less irises, near-black upper half` | 緑・琥珀・赤紫の3つの瞳すべてで瞳孔が消え、十字の光が出る | 虹彩の下の光と、十字の光のにじみが弱まる | 確認済み | `runs/2026-12-26-backlit-cel-168` |
| `Large four-point glint at the iris center in place of a pupil, iris-colored bloom` と `Relaxed upper lids resting low over the irises` | 赤紫・緑・琥珀の瞳で瞳孔が消え、にじむ十字の光が出る | なし | 確認済み | `runs/2026-12-26-backlit-cel-174`、`runs/2026-12-26-backlit-cel-175`、`runs/2026-12-26-backlit-cel-176` |
| `Tiny white catchlight touching the upper lashes, faintly star-shaped` と `Vivid glowing, pupil-less irises` | 光が小さくなり、上まぶたの際に収まる | 五角の星マークになり、にじみが消える。緑と琥珀では縦長の菱形になる。赤紫と緑で瞳孔が戻る | 候補 | `runs/2026-12-27-backlit-cel-198` |
| `a tiny four-point glint in place of a pupil` と `Glint high under the lashes, a white dot with short soft tips` | 光が虹彩の見えている高さの半分ほどに縮み、上まぶたの際に収まる。赤紫では瞳孔も出ない | 緑と琥珀では、光の下に瞳孔が薄くのぞく。縁のにじみは出ない | 候補 | `runs/2026-12-27-backlit-cel-199` |
| `a tiny four-point glint in place of a pupil` に、`Upper lid cutting the iris at its center, hiding the top half`、`Glint right at that lid edge, a white dot with short soft tips`、`Unbroken iris color below the glint` を合わせる | 小さな光の上の先が上まぶたに重なり、縁に瞳の色がにじむ。琥珀の瞳孔が消え、赤紫と緑でも薄い影だけになる | 緑では光が縦長で、にじまない。虹彩の左右の白い切れ込みは残る。203周目では、同じ文でも緑と琥珀の光が丸い点になり、瞳孔が戻った | 候補 | `runs/2026-12-27-backlit-cel-200`、`runs/2026-12-27-backlit-cel-203` |
| `Heavy, unbroken black side rims, iris-colored glow at their feet` と `One round white dot, centered on the lower lid line` | 効かない。虹彩の左右の白い切れ込みが残り、下まぶたの粒も出ない | 赤紫の光が縦の細い筋に伸び、緑と琥珀で瞳孔が戻る | 候補 | `runs/2026-12-27-backlit-cel-201` |
| `Round white dot on the lower lid line` を `Glint as the only white mark in the eye color` に替える | 赤紫と琥珀では、虹彩の左右に白い切れ込みがない | 緑では切れ込みが残り、丸い瞳孔が戻る。赤紫の光の先が細長くなる | 候補 | `runs/2026-12-27-backlit-cel-202` |
| `Glint right at that lid edge, a white dot with short soft tips` の `a white dot with short soft tips` を `a white sparkle, four short tips` に替える | 丸い点の光が出ない | 琥珀の星が虹彩の上から下まで届く。緑の瞳孔は残る | 候補 | `runs/2026-12-27-backlit-cel-204` |
| `Short, wide-cheeked egg face, full soft cheeks, small round blunt chin` と `Rich airbrushed coral blush flooding both cheeks` | 顔が丸くなり、頬の赤みが広がる | - | 確認済み | `runs/2026-12-26-backlit-cel-180`、`runs/2026-12-26-backlit-cel-181` |
| 上の行の輪郭を `Short, slim egg face, lean flat cheeks, small round blunt chin` に替え、`[NEGATIVE]` に `puffy cheeks` を足す | 頬のふくらみが取れ、耳から顎までがまっすぐ細くなる。顔は長くならない | 顎の先が少し尖る | 確認済み | `runs/2026-12-27-backlit-cel-203`、`runs/2026-12-27-backlit-cel-204` |
| `Heavy black upper lash band, the boldest stroke in the picture` | まつ毛の黒が戻る | 硬く太いくさびになり、細い毛に割れない。目つきが鋭くなる | 確認済み | `runs/2026-12-26-backlit-cel-168` |
| `Glowing puddles low in the iris, split by dark ink swirls` と `Four-point glint high in the iris, iris-colored bloom` | 十字の光が4枚とも入る。光は下に溜まる半円になり、渦では割れない | - | 候補 | `runs/2026-12-26-backlit-cel-157` |
| `Round white dot on the lower lid line` | 効かない。下まぶたの白い粒は出ない | - | 候補 | `runs/2026-12-26-backlit-cel-157` |
| `Bright liquid ripples filling the lower half` を `Iris glowing brightest directly below the glint, one soft pool of light filling the lower half` に替える | 虹彩の同心円の輪と瞳孔が消え、小さな星が上まぶたの際に乗る | 琥珀では、光が丸みを帯びる | 候補 | `runs/2026-12-27-backlit-cel-213` |
| `Nose reduced to one tiny dark dot` | 鼻の菱形のつやが消える | なし | 候補 | `runs/2026-12-25-backlit-cel-66`、`runs/2026-12-25-backlit-cel-67` |
| `Perfectly circular irises, as wide as they are tall, floating in the whites` と `Flat muted fill, thin broken dark rim, tiny pinpoint pupil` | 白目の中に浮く正円の瞳になり、暗いグラデーションが消える | 虹彩が大きく、コンパスで描いたように見える | 候補 | `runs/2026-12-31-porcelain-cutout-1` |
| `Round flat apricot blush patches, each crossed by a few curved horizontal hatch lines` | 頬に杏色の円と線が出る | 縁の硬い、判子のような円になる | 候補 | `runs/2026-12-31-porcelain-cutout-1` |
| `Small, slightly tall rounded irises, floating in wide open whites`、`sketchy broken wine-red rim`、`Serrated crimson lash ticks where the iris base meets the lower lid` | 瞳が小さく少し縦長になり、縁が手描きになる。虹彩の下に赤いぎざぎざが出る | なし | 候補 | `runs/2026-12-31-porcelain-cutout-2` |
| `Loosely sketched upper lashes, dusty brown, filled with visible pen strokes` と `Lashes breaking into three plump, curled, petal-like tufts at the outer corner` | 黒い扇のまつ毛が、ペンの筋の見える茶色の束になる | 束の数は3つより多く、長く伸びる | 候補 | `runs/2026-12-31-porcelain-cutout-2` |
| `Pale apricot blush directly under each eye, feathered airbrushed edge` と `Faint, wavering horizontal pen hatches over the blush` | 頬の硬い縁が消える | 赤みが薄まり、線は横でなく斜めに入る | 候補 | `runs/2026-12-31-porcelain-cutout-2` |
| `opened into full round circles, startled doll stare`、`Upper lid mostly a thin, broken line` と、`[NEGATIVE]` の `long fanned lashes, mascara, heavy lash band` と `Half-lidded, sleepy or glamorous eyes` | 目が丸く見開き、まつ毛の帯が消える | なし | 候補 | `runs/2026-12-31-porcelain-cutout-5` |
| `Only three short, stubby, curled lash tufts per eye, spaced apart` と `Each tuft plump as a petal` | 束が3つに分かれる | まぶたから浮いた花びらに見える | 候補 | `runs/2026-12-31-porcelain-cutout-5` |
| `Peach-orange blush pooled under each eye, clearly visible at thumbnail size, feathered edge` と `Blush crossed by level, side-to-side pen lines, gently bowed like ripples` | 縁のぼけた杏色の頬に、横向きの弧の線が入る | `horizontal pen hatches` では線が斜めのまま | 候補 | `runs/2026-12-31-porcelain-cutout-3`、`runs/2026-12-31-porcelain-cutout-5` |
| `Upper lid line thin at the inner corner, swelling into a sketchy dusty-brown wedge at the outer corner` と `Three short, thick lash tufts growing out of that wedge, wide at the root, curling up to a point` | まつ毛がまぶたの線から生え、浮いた花びらが消える | 束の先が鋭くなる | 候補 | `runs/2026-12-31-porcelain-cutout-6` |
| 正円の虹彩に `half the width of the eye` を足す | 虹彩が上まぶたから離れ、上下に白目が出る | 睨むような目になり、杏色の底も消える | 候補 | `runs/2026-12-31-porcelain-cutout-6` |
| `tops tucked under the upper lid`、`Pale, milky, low-contrast fill`、`luminous peach pool filling the bottom third` と `soft, dreamy doll gaze` | 睨むような目が柔らかくなる | `Small` を外すと虹彩が大きくなる。階調がつき、ガラス玉に見える | 候補 | `runs/2026-12-31-porcelain-cutout-7` |
| `Small, perfectly circular irises, as wide as they are tall, tops touching the upper lid`、`Wide empty whites left and right of each iris`、`One flat, matte fill`、`small hard-edged peach patch at the base` と、`[NEGATIVE]` の `Gradient irises, glassy irises, oversized irises` | 小さく平らな丸い虹彩が、上まぶたに接して収まる。左右の白目が広く残り、目つきは柔らかい | 虹彩の上端がまぶたの帯に隠れる。まぶたから離れて浮く虹彩の絵柄には合わない | 候補 | `runs/2026-12-31-porcelain-cutout-8`、`runs/2026-12-31-porcelain-cutout-9` |
| `Apricot-orange blush, yellower than pink, pooled under each eye` と、肌の暖色を `leaning apricot` とする指定 | 桃色に寄る頬が杏色になる | 肌全体が桃色に戻り、輪郭線が太くなった。題材の背景も同時に変えたため、原因は分けていない | 候補 | `runs/2026-12-31-porcelain-cutout-10` |
| `Eye whites left open and unoutlined, the same flat white as the skin, melting straight into the face`、`Upper lid drawn only over the outer half of the eye`、`the whole circle visible, floating free in blank white`、`a clear band of white between them` と、`[NEGATIVE]` の `Almond-shaped eyes, closed eye outlines, lids covering the iris` | 白目の輪郭が消えて肌に溶け、虹彩がまぶたから離れて浮く。`soft, dreamy doll gaze` と併せると睨まない | なし | 候補 | `runs/2026-12-31-porcelain-cutout-11` |
| `Round white catchlight breaking through the top rim, spilling into the white above` | ハイライトが虹彩の縁を割り、白目へつながる | なし | 候補 | `runs/2026-12-31-porcelain-cutout-11` |
| 虹彩を浮かせる指定に `its base resting on the blush` を足し、`small hard-edged peach patch at the base` を残す | 杏色の底が虹彩からはみ出し、虹彩を載せる台に見える | 底を虹彩の中に収めたいときは使わない | 候補 | `runs/2026-12-31-porcelain-cutout-11` |
| `Iris filled with one flat, opaque, pale grayish-taupe, dull and warm, like matte paint`、`Iris rim as a single hair-thin sketchy line ... fading out along the lower edge` と、`[NEGATIVE]` の `reflections inside the iris, double iris rings, mauve or pink irises`。題材の瞳も `Pale grayish-taupe` にする | 藤色のガラス玉が、筋も映り込みもない灰茶の平らな面になる。縁は下側で消える | 縁の途切れと黒・赤の混ざりは出ない | 候補 | `runs/2026-12-31-porcelain-cutout-12` |
| `Lowest quarter of the iris a flat, very pale peach half-disc without outline, contained inside the circle` | 底の半円が虹彩の中に収まる | `very pale` では灰茶に沈み、杏色に見えない | 候補 | `runs/2026-12-31-porcelain-cutout-12` |
| `Pupil as a tiny, faint, hollow reddish circle with two or three scribbled strokes inside` | 瞳孔が小さな線画になる | 円にならず、波形の落書きになる | 候補 | `runs/2026-12-31-porcelain-cutout-12` |
| `Exactly three stubby lash spikes per eye, spread wide apart ...: one near the top, one at the side, one at the outer corner`、`Each spike a fat little thorn, as wide as it is long, rounded tip, fused into the band`、`filled with visible parallel pen lines` | 鋭いまつ毛が、先の丸い太い棘3つになる。中に平行な筋が入る | `broad, rough brush-pen band` と書くと、まぶたの帯が太く黒くなり虹彩にかかる | 候補 | `runs/2026-12-31-porcelain-cutout-13` |
| `Slim crescent of near-black ink scribbles streaked with wine red, hugging only the top rim` | 虹彩の上に筆跡の見える黒い影が付き、縁の線も黒茶に途切れる | 赤は混ざらない | 候補 | `runs/2026-12-31-porcelain-cutout-13` |
| 虹彩の底に `light apricot-peach half-disc`、`clearly warmer than the taupe` | 杏色がはっきり出る | 虹彩の下半分を覆い、半円の形が崩れる | 候補 | `runs/2026-12-31-porcelain-cutout-13` |
| `Three or four tiny, uneven dark-crimson dots, some hollow, strung wide apart along the lower curve of the eye` | 固まっていた赤い点が、目の丸みに沿って間を空けて並ぶ | 輪だけの点は出ない。虹彩の真下まで並ぶ | 候補 | `runs/2026-12-31-porcelain-cutout-13` |
| `Lid arc slim, only three or four pen strokes thick, slightly wider at the outer corner`、`soft, mid-tone mauve-brown, a few darker pen lines running lengthwise inside` | まぶたの弧が細くなり、長さに沿った筋が見える | 棘を `taller than the arc is thick` と書くと、先が尖る | 候補 | `runs/2026-12-31-porcelain-cutout-14` |
| `One small, smooth-edged pale peach dome rising from the bottom rim, half the iris width and a quarter of its height, taupe on both sides of it` | 虹彩の底に、小さな杏色の半円が収まる | なし | 候補 | `runs/2026-12-31-porcelain-cutout-14` |
| `Pupil as one tiny, faint, hair-thin dusty-red circle, filled with two or three short straight hatch strokes` | 斜線の入った小さな円の瞳孔になる | 色は赤より茶に寄る | 候補 | `runs/2026-12-31-porcelain-cutout-14` |
| `Apricot-orange blush, yellower than pink, pooled under each eye` の1行だけを替える | 頬が目標と同じ杏色になる | 肌の桃色化と太い輪郭線は出ない | 候補 | `runs/2026-12-31-porcelain-cutout-15`、`runs/2026-12-31-porcelain-cutout-40`、`runs/2026-12-31-porcelain-cutout-41` |
| 肌を `Cool, pale gray-white skin, barely blue, not a trace of pink` と書く | 効かない。`Icy, neutral snow-white skin, barely blue` と色みが変わらず、わずかに明るくなる | なし | 候補 | `runs/2026-12-31-porcelain-cutout-40` |
| `Bottom rim under that dome turning saturated crimson red`、`one bold wine-red streak along its outer side` | 虹彩の下に赤がはっきり出る | 朱色のリボンや牙に見える。瞳孔も赤く塗られ、杏色の底とペンの筋が消える | 候補 | `runs/2026-12-31-porcelain-cutout-15` |
| `Oversized eyes set wide apart` の `set wide apart` を消し、`Irises sitting on the inner side of each eye, close to the nose, less than two iris widths between them`、`Blank white nearly as wide as an iris on the outer side of each iris, before the lashes`、`Nose high, just below the level of the iris bottoms, the mouth well below it` を書く | 虹彩が鼻側へ寄り、鼻が上がる。目・鼻・口・顎先の配置が目標に並ぶ | 同じ文の3枚で、瞳孔の間は目尻の間の約0.45〜0.55と揺れた (目標は約0.47) | 候補 | `runs/2026-12-31-porcelain-cutout-34`、`runs/2026-12-31-porcelain-cutout-35`、`runs/2026-12-31-porcelain-cutout-36` |
| 白目を `each eye white as tall as it is wide, its outer and inner sides smoothly rounded` から `Each eye white tapering below: its lower outer side runs on a diagonal from the outer lash tip down to the bottom of the iris` に替え、涙袋の点を `strung wide apart down that diagonal` と書く | 白目の外側の下が斜めに空き、涙袋の点が斜めに並ぶ。88周目では3枚中3枚 | 頬の線がまっすぐのままで、へこみは深くならない | 候補 | `runs/2026-12-31-porcelain-cutout-54`、`runs/2026-12-31-porcelain-cutout-55`、`runs/2027-01-01-porcelain-cutout-88` |
| 絵柄の文を変えず、題材の大写しを `head tilted gently toward her shoulder and turned just slightly to one side` にする | 傾きが目標に近づき、画面全体の印象が近づく | 目の下はへこまず、頬が左右とも外へ丸く張る | 候補 | `runs/2026-12-31-porcelain-cutout-59` |
| 題材の大写しを `slight three-quarter view, the nose pointing a little toward the right side of the image` と `the crown a little toward the left edge, the eye on the right slightly higher` にする | 3枚とも、画面の右を向き、左へ傾く。顔の印象が目標に近づく | `slight` でも、3枚中2枚は向きが付きすぎ、画面左の頬の線が耳に隠れる | 候補 | `runs/2027-01-01-porcelain-cutout-89` |
| 題材の大写しを `almost frontal, turned only a touch toward the right side of the image` とし、`Both ears of the close-up in view, each set outside the face, the outline of each cheek drawn in front of the ear` と、頭の傾きの文を書く | 3枚とも、傾いたまま両耳と両頬の線が見える | 顔の向きはほぼ正面になる | 候補 | `runs/2027-01-01-porcelain-cutout-90` |
| 虹彩の間隔・白目の幅・口の高さを、虹彩の個数でなく `the pair gathered toward the middle of the face`、`Broad blank white outside each iris`、`midway between the iris bottoms and the chin` と書く | 数値で書いた53周目の配置を保つ | なし | 候補 | `runs/2026-12-31-porcelain-cutout-61` |
| `Oversized, wide-open round eyes, each eye white as tall as it is wide, its outer and inner sides smoothly rounded`、`Upper lid as one short, slim arc over the outer half of the eye, ending above the middle of the iris, bare skin from there to the nose`、`A clear band of white between that arc and the top of the iris` と、`[NEGATIVE]` の `pointed eye ends, lid line running toward the nose` を書く | アーモンド形の白目が丸く開き、虹彩がまぶたから離れて浮く | まぶたの線は目頭側まで残る。2枚中1枚では虹彩の上端がまぶたに接した | 候補 | `runs/2026-12-31-porcelain-cutout-38`、`runs/2026-12-31-porcelain-cutout-39` |
| 題材の `hand on cheek` を、`fingertips lightly touching the side of the cheek near the ear, palm and wrist held outside the face` と `Entire jawline of the close-up in plain view from ear to ear` に替える | 頬杖が消え、顎の線が見える | 手前の切り抜きが顔に重なることがある。`Bird, envelope and every cutout kept clear of that face` を足した1枚では重ならなかった | 候補 | `runs/2026-12-31-porcelain-cutout-29`、`runs/2026-12-31-porcelain-cutout-30` |
| 目の部品 (まぶた・棘・瞳孔・虹彩の底・下の三角) を、1つずつ別の行で細かく書く | 1枚ではそろうことがある | 同じ文でも、瞳孔・底・三角の形が1枚ごとに変わる | 候補 | `runs/2026-12-31-porcelain-cutout-14`、`runs/2026-12-31-porcelain-cutout-16`、`runs/2026-12-31-porcelain-cutout-18`、`runs/2026-12-31-porcelain-cutout-19`、`runs/2026-12-31-porcelain-cutout-20` |
| 目の説明を約半分に絞り、まぶたと棘を `built from rough ballpoint hatching: bundled parallel mauve-brown pen strokes, pale slivers showing between them` と書く | まぶたと棘に、ペンの筋がはっきり入る | 1枚は塗りに見え、もう1枚は地の透けた線の束になった。絞らずに筋の指定だけを足した24周目では、筋が出ず目が崩れた | 候補 | `runs/2026-12-31-porcelain-cutout-24`、`runs/2026-12-31-porcelain-cutout-25`、`runs/2026-12-31-porcelain-cutout-26` |
| まぶたと棘を `one continuous mauve-brown painted shape with a dark outline, packed inside with fine, parallel, darker-brown pen hatching` と書く | 塗りの中に細かい筋が入る | 筋が弧を横切るはしご状になる。次の1枚では筋がほぼ消えた | 候補 | `runs/2026-12-31-porcelain-cutout-27`、`runs/2026-12-31-porcelain-cutout-28` |
| 虹彩を `floating in the white, a clear white gap between iris and lid arc`、`Only a thin sliver along the top rim inked in near-black and wine-red hatching, the rest of the iris bare flat taupe`、`tiny, hollow, hair-thin dusty-red ring with two or three diagonal strokes inside` と書く | 平らな虹彩がまぶたから離れ、細い三日月の影と、斜線入りの小さな瞳孔が出る | 3枚中1枚でそろった。残り2枚は虹彩がまぶたに接し、瞳孔の斜線が消えた。`Top rim shaded with the same ballpoint hatching` と書くと、筋が虹彩の上3分の1を覆う | 候補 | `runs/2026-12-31-porcelain-cutout-25`、`runs/2026-12-31-porcelain-cutout-26`、`runs/2026-12-31-porcelain-cutout-27`、`runs/2026-12-31-porcelain-cutout-28` |
| `large irises gathered toward the nose` と `Large, tall oval irises, upright egg shape` 。小さな正円と離れた目の指定を外す | 3枚中3枚で縦横比が1.15以上。杏色の底と平塗りも3枚に残る | 瞳の間隔が範囲に入ったのは3枚中1枚 | 候補 | `runs/2027-01-01-porcelain-cutout-109` a |
| 冒頭で `two enormous tall irises sitting low and near the nose` と指定し、目の説明を縮める | 3枚中2枚で瞳の間隔と虹彩の縦横比が範囲に入る | 3枚とも顔の縦横比が下限未満。虹彩の上半分が暗く、まつ毛が長くなる | 候補 | `runs/2027-01-01-porcelain-cutout-109` d |
| `Large, full oval irises, slightly taller than wide` と `broad rounded sides, slim white margins` | 3枚中3枚で瞳の間隔と虹彩の縦横比が範囲に入る | 3枚とも目が顔に対して大きく見える。2枚で瞳孔がハート形やひし形になる | 候補 | `runs/2027-01-02-porcelain-cutout-110` a |
| `irises on the inner side of each eye` と `the pair gathered toward the middle of the face` を短い目の説明に入れる | 3枚中2枚で瞳の間隔が範囲に入る | まつ毛の説明も絞った。3枚とも細い毛が弧に沿って並ぶ | 候補 | `runs/2027-01-02-porcelain-cutout-110` d |
| `White crescents at the outer corners of the eyes` から上縁の白へつなぐ | b の初回1枚は両目で白が続いた | 瞳の間隔2.84、縦横比1.12。底の杏色も消えた。追加なし | 候補 | `runs/2027-01-02-porcelain-cutout-111` b |
| `Separate ink contours for upper lid and iris` を線の段落に置く | c の初回1枚は両目でまぶたと虹彩が接した | 縦横比1.30でも側面が立ち、縦長に見える。追加なし | 候補 | `runs/2027-01-02-porcelain-cutout-111` c |
| `Pupils aligned under the inner ends of the brows` | b の初回1枚で瞳の間隔3.75。上限2.8を超えた | 両目ともまぶたに接し、底の赤みも消えた。文全体も縮めた。追加なし | 候補 | `runs/2027-01-02-porcelain-cutout-112` b |
| `Short interpupillary distance` と `slight upper scleral show in both eyes` | c の初回1枚で間隔2.83。両目ともまぶたに接した | 文を374語に縮めた。瞳孔が縦長になり、底の桃色が消えた。追加なし | 候補 | `runs/2027-01-02-porcelain-cutout-112` c |

## 顔の輪郭

`porcelain-cutout` で試した、輪郭の文の語彙。1つの題材でしか確かめていないため、確度はどの行も「候補」である。この節の効果は、左下の小さな顔1つとの線のずれで読んだもので、合格条件では確かめていない。採る前に `tools/judge.py` で確かめる。根拠の強さは次の3つに分ける。

| 強さ | 意味 |
| --- | --- |
| 繰り返し | 同じ文か同じ語を含む複数の絵で、同じ形が出た |
| 1枚 | 前の周と1枚ずつ比べただけで、生成の揺れと分けていない |
| 未分離 | 他の文と同時に替えたため、どの文の効果か分けていない |

割合は、目尻の間を100%とする。84周目の文の5枚 (84周目と `runs/2027-01-01-porcelain-cutout-84-repeat`) でも、次の幅で揺れた。1枚どうしの差がこの幅に収まるときは、文の効果と見ない。

- 画面左のへこみの深さ: 0.3〜1.0% (髪に隠れない4枚)
- 頬の赤みの高さの顔幅: 72〜84%
- 顎の落差 (頬の丸みが終わる所から顎先まで) ÷ 顔の長さ (目尻から顎先まで): 18〜26%

目尻の読み取りが左右6pxずつずれるだけでも、顔幅は3〜5%、顔の高さは約2%動く。この幅に収まる差も、文の効果と見ない。

### 頭の型の名称

型の名称1行は揺れを減らすが、目の下のへこみは出ない。へこみには、76周目の3段の文が要る (`runs/2027-01-01-porcelain-cutout-98-screen`)。3段の文は、冒頭に置くと3枚ともへこむが、頬も広がる (104周目)。名称の一覧と出典は `runs/2027-01-01-porcelain-cutout-head-terms/record.md` にある。

| 文面 | 出る形 | 副作用・条件 | 強さ | 根拠 |
| --- | --- | --- | --- | --- |
| `big-head fashion doll head sculpt` と `Wide face, short lower third, small chin` | 目の高さが最も広く、目が低く離れ、鼻から下が短く、顎が浅い。同じ文の絵どうしのずれが平均1.0%に減る (同じ題材で輪郭を12行で書いた90周目は2.6%)。目の部品も3枚ともそろう | 頬と顎が目標より広い。目の下はへこまない | 繰り返し (3枚中3枚) | 92 |
| `big-head fashion doll head sculpt, Blythe and Pullip type` と `Wide face, short lower third, small chin` | 顔が短く、頬が狭くなり、目標に近づく。絵どうしのずれは平均1.5% | 商品名を含む。無地の題材では唇が付いたが、`[NEGATIVE]` の `doll joints, glossy lips` を併せた本番では出ない | 繰り返し (3枚中3枚) | 91、名称の実測 |
| `wide face, hecho-e (へちょ絵) style` | 横に広く、底が平らな丸い顔になる。試した名称の中で最も大きく変わる | 目標より広い | 1枚 | 名称の実測 |
| `big head, deformed (デフォルメ) proportions, puffy cheeks` | 頬が口の横へ丸く張る | - | 1枚 | 名称の実測 |
| `baby schema (Kindchenschema) proportions` と、額・目・顎の説明 | 頭が大きく、目が低くなる | 輪郭は普通に近い | 1枚 | 名称の実測 |
| `Kewpie doll head` | 頬と顎が一続きに丸く大きくなる | 目が黒く塗られる | 1枚 | 名称の実測 |
| `shimobukure (下膨れ) face`、`pronounced ogee curve, concave at the infraorbital hollow, convex at low buccal fat pads` | ほぼ変わらない | 形を正しく指す名称でも、モデルには効かない | 1枚 | 名称の実測 |
| `Below each eye the cheek line dips steeply inward, stays narrow past the mouth, then rounds out just slightly above the chin.` を型の名称の次に足す | 無地の頭では3枚とも頬が狭まり、2枚で目の下がへこむ | 本番の文に足すと、3枚ともへこみ0%。絵どうしのずれが1.5%から4.7%に増える | 繰り返し | 93、`runs/2027-01-01-porcelain-cutout-hollow-terms` |
| `Sunken cheeks.` を型の名称の次に足す | 顎が狭まる | 頬に影が付く | 1枚 | `runs/2027-01-01-porcelain-cutout-hollow-terms` |
| `Hourglass cheeks`、`Slim cheeks, small low jowls`、`Upside-down bottle gourd (hyotan) face outline`、`cyma reversa profile` を型の名称の次に足す | 目の下はへこまない | - | 1枚 | `runs/2027-01-01-porcelain-cutout-hollow-terms` |
| 輪郭の文を `[ANATOMICAL RENDERING]` から、`[LINEWORK]` の前の独立した見出し `[HEAD SHAPE]` へ移す | 輪郭の文の効きが強まる。絵柄の全文と無地の頭で、2枚ともへこむ (移す前は0枚)。本番では頬の幅が目標に並ぶ | 本番ではへこみ0%。`short lower third, small chin` も強く効き、顔の高さが39〜45%に縮む (目標51%) | 繰り返し | 94、`runs/2027-01-01-porcelain-cutout-hollow-ablation` |
| 冒頭の `Below each eye the cheek line dips deeply inward in a clear notch, then bulges out again below the mouth into a small low cheek.` | 頬の線が丸い弧から直線に変わり、本番で0.1〜0.3%へこむ | 無地の頭では口の横が張りすぎる。顔の高さが37〜43%に縮む | 繰り返し (3枚中3枚) | 95、`runs/2027-01-01-porcelain-cutout-hollow-ablation` |
| 上の文に `The face keeps its full height from eyes to chin.` を足す | 絵どうしのずれが平均0.7%に減る | 高さは42%のまま。虹彩の部品が3枚とも崩れた | 繰り返し (3枚中3枚) | 96 |
| `Wide face` を外し、`The face keeps its full height from eyes to chin, a small chin set well below the mouth.` と書く。`[NEGATIVE]` の `Long face` を `Squashed face, chin right under the mouth` に替える | 顔の高さが44〜47%に戻り、斜めの頬、低い折り返し、浅い顎の3段が出る | へこみは0〜0.2%。虹彩の杏色の底が薄い | 繰り返し (3枚中3枚) | 97 |
| 型の名称に、76周目の `Cheeks scooped deeply hollow` から `Third beat` までの4行を足す | 3枚とも目の下がへこみ、口の下で低く膨らむ | 2枚は顎先がこぶのように出っぱる。4行を短く詰めると、ほぼへこまない | 繰り返し (3枚中3枚) | `runs/2027-01-01-porcelain-cutout-98-screen` |
| 型の名称に3段の文を足し、3段目を `from under that low cheek the line turns, round, into a broad, nearly level underside, bowed softly outward like the underside of a spoon, all the way in to a small, soft chin.` と書く | 顎先のこぶが消え、顎が浅く丸くなる。電球のたとえと併せた100周目より、絵どうしのずれが3.3%から1.9%に減る。杏色の底と三角も3枚ともそろう | 口の横が目標より広い。へこみは3枚中1枚 | 繰り返し (3枚中3枚) | 102 |
| 上の文の2段目の `at mouth level the line turns almost straight down and keeps dropping well past the mouth` を `the line keeps slanting inward all the way to the mouth, the face already slim at mouth level` に替える | 絵どうしのずれが1.9%から1.3%に減る | 口の高さの顔幅は78〜80%で、狭まらない | 繰り返し (3枚中3枚) | 106 |
| 上の文の3段目の `a broad, nearly level underside` を `a short, nearly level underside` に替える | 幅は狭まらない (口の高さで75〜83%) | へこみが0〜0.7%に減り、絵どうしのずれが1.3%から2.3%に増える | 繰り返し (3枚中3枚) | 107 |
| 2段目を `slanting inward all the way to the mouth` にした3段の文の前に、`Slim, narrow cheeks, drawn in well inside the outer lashes.` だけを足す | 口の高さの顔幅が78〜80%から70〜78%に狭まり、3枚とも0.5〜1.0%へこむ | 顔の高さが46〜52%と揺れ、絵どうしのずれが1.3%から3.2%に増える | 繰り返し (3枚中3枚) | 108 |
| スプーンの3段目を含む3段の文の前に、`Face at its very widest level with the eyes, the outer lashes reaching the edge of the face.` と `Slim, narrow cheeks, drawn in well inside the outer lashes.` を足す | 頬が細くなる (口の高さの顔幅が74〜82%から61〜73%) | 絵どうしのずれが1.9%から3.2%に増え、顔が短くなる。1枚は口の横で線が折れた | 繰り返し (3枚中3枚) | 103 |
| 型の名称と、スプーンの3段目を含む3段の文を、`[LINEWORK]` の前の見出し `[HEAD SHAPE]` へ移す | 3枚とも目の下が1.4〜2.6%へこむ (目標2.3%、移す前は0〜1.3%) | ふくらみの語も強く効き、口の高さの顔幅が85〜86%に広がる (目標70%)。肌が桃色に寄る | 繰り返し (3枚中3枚) | 104 |
| 上の `[HEAD SHAPE]` の文で、ふくらみを `what little fullness they have`、`swells ever so slightly into a small, soft, low-hanging cheek` に弱め、2段目を `the line keeps leaning inward, slim past the mouth` にする | 口の高さの顔幅が66〜79%に狭まる | へこみが0.1〜1.2%に減り、3枚の形がばらつく | 繰り返し (3枚中3枚) | 105 |
| 型の名称に、`The cheek line hugs the underside of each eye`、`Ears tucked right beneath the outer lashes`、`The outer third of each eye overhangs the cheek` のどれかを足す | へこまない | 型の名称を外しても同じ (張り出しの文は未確認) | 繰り返し (各2枚) | `runs/2027-01-01-porcelain-cutout-98-screen` |

### 84周目の輪郭の文

この文は使わない。無地の題材で単独に試すと、頬が袋のように膨らんで顎から垂れ、比喩が文字どおりに描かれた (88周目の版で確認)。以下の節は、同じ試行を避けるために残す。


`runs/2027-01-01-porcelain-cutout-84/variants/sagging-hammock.txt` の文を、書かれた順に並べる。繰り返し出た効果は、短い顎、細い頬、ふくらみの句が支えるへこみの3つである。

| 文面 | 出る形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `Every face, close-up and tiny cutouts alike, silhouetted like a light bulb hanging tip down: a broad round globe across the eyes, a long concave neck at the cheeks, a small rounded base below the mouth.` | 目の高さが広く、頬でくぼみ、口の下に小さな丸みが付く。洋梨のたとえより、くぼみと丸みがはっきり出る | へこみの深さは決めない。きのこのたとえに替えても0.9〜1.0%へこんだ | 1枚 | 45、46、73、74 |
| `Face at its very widest level with the eyes, the outer lashes reaching the edge of the face.` | 頬の赤みの高さが最も広い、下ぶくれの顔が消える | 後半を `a little bare skin showing outside the outer lashes` に替えると、顔が長くなった | 未分離 | 37、50 |
| `Slim, narrow cheeks, drawn in well inside the outer lashes.` | 頬が細くなる。足した3回とも、頬の赤みの高さの顔幅が狭まった (81→75%、81→72%、80→75%) | 毎回は細くならない。84周目の文の1枚は84%まで広がった | 繰り返し | 62、63、76、84 |
| `Cheeks scooped deeply hollow right under the outer half of each eye, all their plumpness sunk low beside the chin, the side of the face an S-curve in three beats, the same on left and right.` | 目尻から顎先までが一続きの弧にならず、切れ込み、口の下の張り、顎先へのしぼみの3段に分かれる | `scooped deeply hollow` だけではへこまない。口の下のふくらみを消した文に足しても0%だった | 未分離 | 42、52、53、69 |
| `First beat: from the outer lash tips the line dives inward at once, like a big, deep, round scoop taken out of the face just below the outer lashes, deepest just under the crimson dots, reaching in almost beneath the outer rim of the iris, then flows on smoothly past the blush to mouth level.` | 線が目の下で寝て入り、頬の赤みの横で立つ | へこみの底は、書いた位置 (涙袋の点のすぐ下) より低く、頬の赤みの横から耳たぶの高さに出る。この文だけではへこまない | 1枚 | 52、53、69、72、76、84 |
| `Second beat: at mouth level the line turns almost straight down and keeps dropping well past the mouth,` | 口の高さにあった張りが、口より下へ下がる | なし | 1枚 | 48、53 |
| `then swells into a small, plump, low-hanging cheek,` | へこみを支える。この句か、弱めた `swells ever so slightly into a small, soft, low-hanging cheek` がある絵は、へこみを測れた24枚中16枚が0.5%以上へこんだ。外すか `the faintest soft fullness` まで弱めた66〜70周目は、5枚中0枚 | あっても、顎を `single flowing curve` か `very short, flat run` と書いた周や、直線の頬を防ぐ禁止語を消した周では、0.2%以下になった | 繰り返し | 53、62〜86 |
| `sagging heavy and low,` | 未確認。足した84周目はへこみが0.3%から1.0%へ戻ったが、同じ文の追加3枚は0.3〜0.4%だった | 蒸しパンのたとえと併せると、頬が垂れて顎と分かれる | 1枚 | 83、84 |
| `its fullest curve far below the mouth,` | 張りの一番丸い所が顎先へ近づく | 目標より高い位置に残る | 1枚 | 53 |
| 2段目の終わりの `its underside resting close to the level of the chin tip.` と、`Third beat: the undersides of both cheeks and the chin run together as one wide, gently sagging curve, slack as a hammock, the chin only its lowest point, dipping a touch below the cheeks.` | 顎が短くなり、頬の下から顎先までが浅い弧になる。顎の落差は8枚とも17〜26%で、この文のない76・82周目 (28%と29%) より小さい | 顔の長さは46〜54%と揺れる。84周目の文の5枚中1枚は、顎がV字に寄った | 繰り返し | 76、82〜86 |
| `On a turned head the far cheek keeps the same three beats: in beside the blush, out below the mouth, in to the chin.` | 横を向いた小さな顔にも、頬の切れ込みと口の下の張りが出る | 毎回は出ない。前面の小さな顔は、頬がまっすぐ落ちることが多い (65・71・72・79周目) | 1枚 | 47、48、65、71、72、79 |
| `Face slim beside the mouth, the jaw below it still broad, like the bottom of a shallow bowl.` | 口の横が細く、その下の顎は広いまま残る | V字の顎を防ぎきらない (78周目、84周目の文の5枚中1枚) | 未分離 | 63、69、76、78、84 |
| `One tiny, softly rounded chin tip at the middle of that curve, barely peeking out.` | 小さく丸い顎先が、浅い弧の真ん中に付く | 前の文の `chin nub` と `the line curving slightly inward between swell and chin` は、広く浅い顎の文と重なると、顎先をこぶのように突き出す | 未分離 | 53、63、83 |
| `Mouth set low, midway between the iris bottoms and the chin.` | 口の高さを、虹彩の個数で書いた文 (`a full iris height below the irises`) と同じ位置に保つ | なし | 1枚 | 46、61 |

### `[NEGATIVE]` の輪郭の語

| 語 | 結果 | 扱い | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `angular jaw, jaw corners, straight-cut cheeks, V-shaped jaw, straight slanted cheeks, flat cheek line` | まとめて消すと、へこみが1.4%から0.1%になり、頬が目の横から口の下まで直線になった | 残す | 1枚 | 72、75 |
| `Wide cheeks` | 頬が細くなる。`Slim, narrow cheeks` と同時に足した | 残す | 未分離 | 62、63、76 |
| `one even arc from eye to chin` | 一続きの弧が3段に分かれる。3段の文と同時に足した | 残す | 未分離 | 42 |
| `face widest at the blush` | 頬の下ぶくれが消える。最大幅を目の高さに置く文と同時に足した | 残す | 未分離 | 37 |
| `cheeks fullest at mouth level, protruding chin` | 張りが下がり、顎先の突き出しが消える。2・3段目の文と同時に足した | 残す | 未分離 | 53 |
| `full cheeks under the eyes, sharp pointed chin, wide U-shaped jaw, egg-shaped face, long lower face, big chin` | 単独の効果は試していない | 残す | 未分離 | 84 |
| `straight slope to the chin, pointed corner at the cheek` | 消しても、へこみは戻らなかった。頬は3枚とも86〜88%に広がった | 残す | 繰り返し (3枚中3枚) | 100、101 |
| `bump beside the eye, dent under the eye, kinked cheek line, cheeks bulging beside the blush` | 49周目で前の3語を足すと、目の横の膨らみと一緒に目の下のへこみも消えた。72周目で `dent under the eye` 以外の3語を消すと、へこみが0.7%から1.4%へ深くなった。ただし、残っていた65周目も1.6%へこんだ | 入れない | 1枚 | 49、65、72 |
| `Plump cheeks, puffy jowls, cheeks swelling below the mouth` | 入れた5枚とも、へこみが0.2%以下になった。ふくらみの句を外すか弱める変更と同時に足した | 入れない | 未分離 | 66〜70 |
| `knobby chin, wavy jawline` | 顎先のこぶと一緒に、へこみと口の下の張りも消えた。`single flowing curve` と同時に足した | 入れない | 未分離 | 64 |
| `long chin` | 顎は短くならず、V字に落ちた。`very short, flat run` と同時に足した | 入れない | 未分離 | 78 |

### 形を崩す書き方

| 書き方 | 崩れ方 | 強さ | 根拠の周 |
| --- | --- | --- | --- |
| `round as a little steamed bun, turning in one full, wide curve,` と `sagging heavy and low,` を2段目に併せる | 頬が垂れて顎と横に並び、顎の底が3つの張りに分かれる。へこみは2.0〜2.9%と深い。`the cheeks filling its lower end` も書いた85周目では、分かれない代わりに頬が広がった | 繰り返し (3枚中2枚) | 80、85、86 |
| `The face keeps its full height from eyes to chin, the cheeks filling its lower end, only the chin itself small.` | 頬の赤みの高さの顔幅が83〜84%に広がる。`The face keeps its full height from eyes to chin.` だけにすると78%に収まり、顔の高さは保たれた | 繰り返し (2枚中2枚) | 82、85、86 |
| 曲がりをならす語 (`a single flowing curve, all bends gentle`、`one soft turn`) を顎に使う | 3段の曲がりが消え、頬から顎先まで1本の丸い弧になる。64周目では、ふくらみの句を残してもへこみが消えた | 繰り返し (2枚中2枚) | 64、66 |
| 線の向きを場所ごとに指定する (`it bends smoothly and stands almost vertical, falling past the blush and the mouth`、`then it bends and drops steeply past the blush`) | 線の向きが急に変わる。55周目は輪郭が歪になり、77周目は口の下がやや角ばった | 繰り返し (2枚中2枚) | 55、77 |
| 顎の短さを直接書く (`the line turns in almost level, a very short, flat run to the chin`、`Short chin, tucked up close beneath the mouth`) | 顎は短くならない。頬が直線になり、顎へV字に落ちる | 1枚 | 78 |
| 逆台形、角、直線で書く (`inverted trapezoid`、`Two distinct jaw corners`、`one clean, straight diagonal`) | 頬が直線になり、口の下で角を付けて折れる。ユーザーは「目標は角ばっていない」と不採用 | 繰り返し | 21〜23、30 |
| 細長い語をくびれに使う (`a long, slender, hollow waist`、`falls long and slim past the blush`) | くびれだけでなく口の下まで細くなり、顎先のとがったV字になる | 1枚 | 57 |

### 替えて試した文

84周目の文に残らなかった書き方。同じ試行を避けるために残す。

#### 顔全体のたとえ

| 文面 | 出た形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| 洋梨: `Squat, compact face shaped like a soft upside-down pear: broad at eye level, tapering quickly below the eyes, curves everywhere`、`Face ending right under the mouth in a shallow, gently curved bottom`、`One tiny, rounded chin nub at the middle of that bottom`、`Mouth to chin barely longer than nose to mouth` | 角のない曲線のまま、短い顔に小さな顎が付く | `Squat, compact` と `ending right under the mouth` がないと、下半分が長い卵形になる | 1枚 | 31、32、33 |
| 逆さのハンドベル: `like a small handbell held upside down: the flared lip across the eyes, the slim hollow waist at the blush, the plump rounded shoulders low beside the chin, the tiny crown as the chin tip` と `one relaxed, unbroken pen stroke, a long lazy S` | 目尻から顎先までが、歪みのないなめらかな1本の線になる。口の下の張りも低い | へこみは浅く、顔が短い。ユーザーは不採用 | 1枚 | 56 |
| 太いハンドベル: `a squat, plump handbell` と `broad, full, rounded shoulders low beside the chin, as broad as the waist above them` | 口の下の張りが目標の高さまで下がる | 顔全体が丸く短くなり、へこまない。肌が桃色に寄り、虹彩がグラデーションになる | 1枚 | 58 |
| ハンドベルに、えぐりの文 `a big, round, smooth scoop taken out of the face just below the outer lashes, deepest at the level of the iris bottoms` を足す | 顔の長さが少し戻る | へこまない。口の下が細くなる | 1枚 | 60 |
| トランペットの口: `like a trumpet bell opening upward from a small rounded cup` | 頬の線はほぼまっすぐのまま | まつ毛がハッチングのない塗りになる | 1枚 | 51 |
| きのこ: `like a stubby mushroom: a broad round cap across the eyes, its rim curling sharply in right under the outer lashes, a slim, hollow-sided stem at the cheeks, the foot of the stem swelling just slightly below the mouth` | 頬の赤みの下がはっきりくびれる | 口の下が四角く張り、顔が短くなる。根元を `only a touch fuller, rounding off below the mouth into a shallow, pointed base` に替えると、張りは消える | 1枚 | 73、74 |

#### 頬の線 (1段目)

| 文面 | 出た形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `From the outer end of each eye the outline already glides inward, one slim, smooth curve hugging the underside of the blush, well inside the lashes by nose level` | 頬の下ぶくれが消え、角のない一続きの弧になる | 口の下のふくらみまで消える。ユーザーは「全然違う」と不採用 | 繰り返し | 37〜41 |
| `the line swoops steeply inward down to mouth level, scooped slightly hollow beside the blush` | 斜めの切れ込みが出る | 切れ込みはまっすぐで、えぐれない | 1枚 | 42 |
| `curves concave, like a scoop taken out of the cheek beside the blush` と `Cheeks pinched in as if squeezed between two fingers` | 頬の赤みの横がえぐれる | 目の横が膨らみ、頬が急にへこむ | 1枚 | 45、48 |
| `the line slants steeply inward right away in one unbroken, barely concave sweep, smooth past the ear and the blush all the way to mouth level` | 目の横の膨らみが消え、目尻から口までがなめらかな1本の線になる | 目の下のへこみも消え、頬がまっすぐになる | 1枚 | 49 |
| `cuts inward at a low slant and tucks in under the eye, hollowed right below the outer lashes` | へこまない | 顔が長くなる | 1枚 | 50 |
| `Cheeks pinched deeply hollow right under the eyes, as if squeezed between two fingers at the level of the iris bottoms` | 頬の線が寝てから立ち、浅くへこむ | 輪郭が歪になる。ユーザーは不採用 | 1枚 | 55 |
| `the line slants diagonally inward at once, a broad, shallow hollow like the inside of a spoon` | へこまず、頬が目の横から顎先まで外へ丸く張る | 口の下の張りも弱まる | 1枚 | 61 |
| `from the ear top the line cuts deeply inward, one big, round, smooth scoop right under the outer eye` と `Face narrow beside the mouth, its sides right below the outer rims of the irises` | 頬の幅が目標に並ぶ。ユーザーは、頬の幅だけを「62周目でいい」と判定 | へこみは0.3%。口の下から顎先までがV字に寄る | 1枚 | 62 |
| `all the way in before the blush begins, then it bends and drops steeply past the blush to mouth level` | 画面左1.6%、画面右1.4%へこむ | へこみの位置は上がらない。口の下が少し角ばる | 1枚 | 77 |
| 線が立つ所を目のすぐ下へ上げる: `a long concave neck starting right under the eyes`、`the face already at its slimmest there, the blush running right up to the cheek line`、`from that high hollow the line rounds softly and runs down past the blush and well past the mouth, the face holding that same slim width` | へこみは3枚で0.7〜1.4% (84周目の文は0.3〜1.0%)。頬の赤みが3枚とも輪郭まで届く | へこみの位置は上がらない。3枚中2枚で、顎先がこぶのように出っぱる。白目の下を細くする文を併せた88・90周目では、こぶは6枚中1枚にわずかに残るだけだが、へこみは0.3〜1.0%に戻る | 繰り返し | 87、88、90 |
| `Ears set high, ear tops level with the outer lash tips` と `Front edge of each ear lying right along the cheek line` | 正面の顔で、耳の上端が目尻のまつ毛の高さまで上がる | 頬の線は立ったままで、へこまない。横を向いた小さな顔の耳は低いまま | 1枚 | 61 |

#### 口の下の張り (2段目)

| 文面 | 出た形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `swells back out into a small, soft, round jowl, plump like the bulb of a pear` | 口のすぐ下が丸く張る | 目標より位置が高い | 1枚 | 42、43 |
| `a full, soft, round jowl, its lowest curve almost level` | 頬の丸い、長めの顔になる | 目も小さくなる。大写しの頭の傾きも同時に替えた | 未分離 | 44 |
| `a small, plump, round jowl, like a cheek with a candy tucked low inside` | 張りが口と同じ高さまで上がり、その下が痩せる | 顔が短くなる | 1枚 | 47 |
| `rounds into a small, plump jowl, its fullest curve halfway between mouth and chin` | 張りが口と顎先の真ん中まで下がる。ユーザーは輪郭を「いいね」と判定 | ユーザーは次に「ほっぺは、もっと下」と指摘した | 1枚 | 48、52 |
| `swells ever so slightly into a small, soft, low-hanging cheek` | へこみ (0.7%) を保ったまま頬が細くなり、口の下のふくらみがわずかになる | 口の下から顎先までがやや細い。ユーザーは不採用 | 1枚 | 71 |
| `eases outward by just a hair, the faintest soft fullness` | ふくらみと一緒にへこみも消え、頬がまっすぐになる | 口の下が角ばる | 1枚 | 70 |
| ふくらみの句を消し、`one hollow curve, then one clear turn`、`one tight, rounded bend, the line swinging from upright to nearly level at once`、`a long, shallow slope runs in to the chin` と書く | 頬がふくらまず、口の下の低い所で向きが変わる。輪郭のずれの平均は0.9〜1.0%と小さい | へこみは0〜0.2%で、頬がまっすぐに近い。ユーザーは53周目より遠いと判定 | 1枚 | 67、69 |
| `round as a little steamed bun, turning in one full, wide curve,` | 頬が丸くなる。目を閉じた小さな顔にも出る | 顔全体が短く細くなる。顎の落差の割合は変わらない | 1枚 | 79 |
| 蒸しパンのたとえに、`swells ever so slightly into a small, soft, low-hanging cheek` と `its underside only a little above the chin tip` を併せる | 顔幅と顔の長さが目標とほぼ同じになる | 頬の張りとへこみが弱く、顎が長めに戻る | 1枚 | 81 |

#### 顎 (3段目と顎先)

| 文面 | 出た形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `Mouth low on the face, close above the chin`、`Soft cheeks rounding inward at mouth level, then one short slant into a small, blunt, faintly angled chin` | 口の下が短くなり、頬の幅が目尻に並ぶ | ユーザーは顔の形が違うと不採用。`Short, compact face` などの1行に縮めると、さらに弱まり、顎がV字に寄る | 繰り返し | 16〜20 |
| `soft S-curve ... a shallow hollow beside the chin ... like the blunt tip of a lemon` | 顎の手前のくぼみは、ほぼ出ない | 顎が長く尖る | 1枚 | 35 |
| `the jaw line lifts up close beneath the mouth and runs soft and almost level ... it sags into one tiny, blunt chin` | 顎の手前のくぼみは、ほぼ出ない | 線がまっすぐになる | 1枚 | 36 |
| `from under the jowl a short curve gathers in to the chin, the chin tip only slightly lower than the jowls` | 顎先の手前がくぼむ | 顎先寄りが目標より細い | 1枚 | 48 |
| `from under that low cheek a short, shallow curve gathers in to the chin, the chin tip barely lower than the cheeks` | 顎先の突き出しが消える | 顎の落差が長く残る (76周目で28%、目標は20%) | 繰り返し | 53、65、76 |
| `from under that low cheek the line turns, round, into a broad, gentle, nearly level slope toward the chin` | 口の下で低くふくらみ、浅い顎へ続く。小さな顔にも出る | 大写しの顎先が、こぶのように出っぱる | 1枚 | 63 |
| `the round of the cheek does not stop there, it keeps rolling on underneath in the same soft curve, carried down nearly as far as the chin` | 顎の落差は縮まない (29%) | 頬が広く、顔が長くなる。顔の高さを保つ文も同時に足した | 未分離 | 82 |
| 76周目の文から顎先のこぶの行を消し、3段目を `from under that low cheek the line turns, round, into a broad, gentle, nearly level slope in to a small, soft chin.` に替える | へこみ (1.0〜1.2%) を保ったまま、目標の線とのずれが1.2〜2.3%に縮む | 頬の折り返しが角ばり、顎先までまっすぐ落ちる。落差は29〜31% | 繰り返し (3枚中3枚) | 99 |
| 上の3段目を `a broad, nearly level underside, bowed softly outward like the underside of a spoon` に替え、`[NEGATIVE]` に `straight slope to the chin, pointed corner at the cheek` を足す | 落差が26〜29%に縮み、2枚で顎が丸くなる | 3枚中2枚でへこみが0.1〜0.3%に消え、絵どうしのずれが3.3%に増える | 繰り返し (3枚中2枚) | 100 |

#### 口の横の幅

| 文面 | 出た形 | 副作用・条件 | 強さ | 根拠の周 |
| --- | --- | --- | --- | --- |
| `At mouth height the whole face is only as wide as the span between the outer edges of the two irises` | 口の横が狭まる | 顎先が上がり、顔が縦に潰れる | 1枚 | 28 |

## 未検証の問い

- 16進数の色指定は、言葉だけの指定よりどこまで効くか。
- 絵柄の語句を何個まで足すと、互いに弱め合うか。

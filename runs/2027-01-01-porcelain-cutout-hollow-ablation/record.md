# 2027-01-01 porcelain-cutout: へこみの1文が本番で消える原因の切り分け

- **目的:** 無地の頭で効いた1文 (`runs/2027-01-01-porcelain-cutout-hollow-terms` の13) が、93周目で効かなかった原因を分ける。
- **枚数:** 各2枚。d だけ本番の題材、他は `private/subjects/head-probe.txt`。

| 案 | 条件 | 正面 (d は大写し) の顔の形 |
| --- | --- | --- |
| a | 93周目の絵柄の全文 | へこまない |
| b | a から、白目の下の斜めの文と、点の文を消す | へこまない |
| c | a から、`[NEGATIVE]` の輪郭の語を消す | へこまない |
| d | 最小の絵柄と、本番の題材 | へこまない |
| e | a の輪郭の3行を、冒頭の見出し `[HEAD SHAPE]` に移す | 2枚中1枚がはっきり、1枚がわずかにへこむ |
| f | a の1文を `dips deeply inward in a clear notch, then bulges out again below the mouth into a small low cheek` に強める | へこまない |
| g | a の `[NEGATIVE]` に `One even arc from eye to chin, straight cheek line, flat cheek line, V-shaped jaw.` を足す | 頬が狭まる。へこまない |
| h | e・f・g を全部 | 2枚ともへこむ。口の横の張りが大きすぎる |

- 打ち消す特定の文は見つからない。絵柄の残りの文でも題材の文でも消えるため、文が増えるほど1文の効きが薄まると見る。
- 文を強めるより、冒頭に置くほうが効く。
- `[HEAD SHAPE]` は `docs/loop.md` の見出しにない。試作でだけ使い、採るなら見出しの追加をユーザーに確かめる。

比較は `private/runs/2027-01-01-porcelain-cutout-hollow-ablation/` の `sheet.png`、`sheet-d.png`、`sheet-2.png` にある。

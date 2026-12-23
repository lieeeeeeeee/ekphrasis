# backlit-cel

- 状態: 試作中 (1周目の最良版)
- 生成: 2026-12-23、Codex CLI 0.179.0 の画像生成

## プロンプト

```text
modern Japanese anime illustration, hand-painted finish, visible opaque brushstrokes, brush-pen lineart, uneven line weight, broken lines, ink pooling only at line junctions and mouth corners, flat bright skin with almost no shading, wide soft blush, layered opaque hair shapes, hair darker at the roots and lighter at the tips, a few flyaway strands, irises dark above and glowing vivid below, irregular color blotches inside the irises, tiny dot nose, backlit, blown-out white rims on skin and white cloth, fine film grain
```

![カフェの女性の作例](examples/cafe.webp)

## 目標の特徴

| 軸 | 特徴 |
| --- | --- |
| 線 | 細く滑らかにつながる。入り抜きが鋭く、線の接点だけに黒が太く溜まる |
| 明暗の幅 | 前髪や濃い布が深く沈み、肌と白い布は白に近い。対比が強い |
| 影の形 | 髪と布は境目が硬く細長い影。肌は影がごく少ない |
| 光 | 逆光。肩や腕の縁が帯状に白く飛び、髪の輪郭は暗い線で残る |
| 描き込みの強弱 | 髪に細い筋が密集し、肌と背景は省く |
| 顔の描き方 | 点だけの鼻、広くぼけた頬、暗い地に光が灯る瞳 |
| 質感 | 等倍では滑らか。拡大すると塗り跡と細かい粒子がわずかに見える |
| 色の傾向 | 毛先まで彩度を保ったまま、根元から明るい色へ移る |

## 残る差

1. 筆跡と粒子が強すぎて、不透明水彩に見える。
2. 暗部が浅く、全体が白っぽい。
3. 毛先の彩度が抜け、光のにじみで髪の輪郭が溶ける。

# ekphrasis

イラストの絵柄を言葉にし、文章だけで画像生成AIに再現させるためのプロンプト集です。

名前は、絵を言葉で描写する修辞を指す英単語から取りました。

## 構成

| 場所 | 内容 |
| --- | --- |
| [styles/](styles/) | 絵柄。題材の文に続けて貼るプロンプトと作例 |
| [vocabulary.md](vocabulary.md) | 表現ごとの効果と副作用 |
| [runs/](runs/) | 試行の文面・予測・判定 |
| [docs/loop.md](docs/loop.md) | 任意のイラストから絵柄を抽出する手順 |
| [docs/adr/](docs/adr/) | 方式の判断と、採用しなかった案 |

## 使う

`styles/<絵柄>/style.md` のプロンプトにある `{subject}` を、描きたい題材の文に置き換えます。`{subject}` がなければ、題材の文の後ろにプロンプトを貼ります。

## 抽出する

[Codex CLI](https://github.com/openai/codex) (ChatGPT でログイン)、[Claude Code](https://code.claude.com/docs)、[uv](https://docs.astral.sh/uv/)、Python 3 が必要です。

このディレクトリで Claude Code を起動し、目標のイラストを渡して「この絵柄を抽出して」と頼みます。

## ライセンス

[MIT](LICENSE)

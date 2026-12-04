# Angura Web Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**あの頃のアングラWebを、もう一度。**

1990年代末〜2000年代前半の日本の個人サイト・アングラサイト風のデザイン、文章、回遊構造、探索ギミックを再現するための AI Agent Skill です。実在サイトの複製ではなく、創作・文化的オマージュ・謎解きゲーム向けの架空サイトを生成します。

## できること

- 黒背景、アクセスカウンター、入口ページ、更新履歴、BBS、相互リンクなどの時代感を設計する。
- 隠しリンク、HTMLコメント、架空ファイルの拡張子偽装、パスワード推理などの探索ギミックを組み合わせる。
- 静的HTMLサイト、またはゲームエンジンが読み込むステージ用JSONを生成する。
- スマホ・タブレットでも同等の探索ができるよう、仮想ブラウザのツールとヒントを設計する。

## 使い方

Agent Skills に対応したエージェントでは、本リポジトリを取得し、利用するエージェントのスキル配置方法に従って `SKILL.md` と `references/` を同じスキルディレクトリに配置してください。非対応環境では、SKILL.md と必要な参照資料をコンテキストとして渡す方法もあります。

~~~sh
git clone https://github.com/tanzyyy-dev/angura-web-skill.git
~~~

プロンプト例：

> 2002年頃の架空のアングラ個人サイトを制作して。廃墟写真の倉庫がテーマ。HTMLコメントと掲示板の過去ログから隠された資料を見つける中級ステージにして。スマホで探索できる設計で、静的HTMLと攻略手順も出力して。

## 構成

| ファイル | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | スキル本体・生成手順 |
| [references/design.md](references/design.md) | デザイン・時代感・サイト構造 |
| [references/techniques.md](references/techniques.md) | 探索ギミックのカタログ |
| [references/terminology.md](references/terminology.md) | 用語と文章表現 |
| [references/stage-format.md](references/stage-format.md) | ゲーム連携用の暫定データ仕様 |
| [examples/](examples/) | サンプルサイト・ステージ・解答 |
| [tests/check_stage.py](tests/check_stage.py) | サンプルの整合性チェック |

## サンプルの確認

- [GitHub Pages サンプル一覧](https://tanzyyy-dev.github.io/angura-web-skill/)
- [夜間資料庫（2002）を探索する](https://tanzyyy-dev.github.io/angura-web-skill/examples/archive-2002/)

GitHub Pages の公開後はブラウザから直接アクセスできます。

### ローカルで確認する場合

~~~sh
python -m http.server 8000
~~~

ブラウザで http://localhost:8000/examples/archive-2002/ を開いてください。Python 3 の標準ライブラリだけでステージデータの検査もできます。

~~~sh
python tests/check_stage.py
~~~

## 関連プロジェクト（構想中）

**Angura Search Test** — このスキルで作った架空アングラサイトを巡り、目的のアイテムを集めるブラウザゲーム。ゲーム本体は別リポジトリで管理予定です。本リポジトリのステージ形式は初期提案であり、ゲーム側との互換性は実装後に検証します。

## 対象範囲

当時の雰囲気と探索の面白さを再現します。実在の違法コンテンツ、認証回避、マルウェア、個人情報収集、外部サイトへの侵入は扱いません。サンプルのファイル・人物・サイトは架空です。

## ライセンス

本リポジトリは [MIT License](LICENSE) のもとで公開しています。著作権表示とライセンス文を維持することで、商用・非商用を問わず利用、改変、再配布できます。詳細は LICENSE を参照してください。

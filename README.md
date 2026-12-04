# Angura Web Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**あの頃のアングラWebを、もう一度。**

1990年代末〜2000年代前半を中心とする日本のアングラサイト・個人サイト文化を、架空のWebサイトとして再現するAI Agent Skillです。外観だけでなく、運営者の人格、文章、更新履歴、配布物、掲示板、相互リンク、裏ページを作り込みます。

## サンプル展示室

**[GitHub Pagesで実物を見る](https://tanzyyy-dev.github.io/angura-web-skill/)**

| サイト | 類型 |
|---|---|
| [零時の部屋](https://tanzyyy-dev.github.io/angura-web-skill/examples/zero-room/) | 2001年風・裏系個人サイト |
| [夜間資料庫](https://tanzyyy-dev.github.io/angura-web-skill/examples/archive-2002/) | 2002年風・資料倉庫 |
| [夜更けBBS](https://tanzyyy-dev.github.io/angura-web-skill/examples/bbs-2003/) | 2003年風・匿名掲示板 |
| [路地裏案内](https://tanzyyy-dev.github.io/angura-web-skill/examples/link-1999/) | 1999年開設風・リンク集 |

サイト同士がリンクでつながっています。ゲームのミッション・採点・解析ツールは置いていません。サイト自体の再現を楽しむ展示です。人物・コンテンツ・カウンターは創作です。

## サンプルに仕込んだギミック

まずは展示室から自由に巡回してみてください。サイト内には攻略案内や達成判定を設けていません。

<details>
<summary>仕込み一覧・正解ファイル（ネタバレ注意）</summary>

| サイト | 仕込み | 発見先・報酬 |
|---|---|---|
| 零時の部屋 | 同色の小さな隠しリンク、HTMLコメント、表と裏の使い分け | 別館の未公開文章と、再利用できるレトロ個人サイト用HTMLテンプレート |
| 夜間資料庫 | HTMLコメント、通常メニューにない旧目録、拡張子偽装 | 旧目録に保存されたオリジナル夜景SVG（.datで配布） |
| 夜更けBBS・路地裏案内 | 過去ログ、相互リンク、閉鎖告知 | 世界観を補完する資料。独立した隠し報酬はなし |

**[正解ファイル（ANSWERS.md）](ANSWERS.md)** — 発見手順、正解ページ、報酬の直接リンク、偽装解除方法を掲載しています。

</details>

報酬の素材は本プロジェクト用のオリジナル作品です。第三者の画像・キャラクター・音源は使用せず、リポジトリのMITライセンスで利用・改変・再配布できます。テンプレートとSVGにはライセンス本文を同梱しています。

## 使い方

Agent Skills対応エージェントでは、利用環境のスキル配置方法に従い、SKILL.mdとreferences/を同じディレクトリに配置してください。非対応環境でもSKILL.mdと必要な資料をコンテキストとして渡せます。

~~~sh
git clone https://github.com/tanzyyy-dev/angura-web-skill.git
~~~

プロンプト例：

> 2001年頃に開設された架空のアングラ個人サイトを作って。管理人は夜の街を記録する人。入口、更新履歴、雑記、裏ページ、相互リンクを用意し、実在した個人サイトのように作り込んで。ゲームや技法説明にはしないで。

## 構成

| ファイル | 内容 |
|---|---|
| [SKILL.md](SKILL.md) | スキル本体・制作手順 |
| [references/design.md](references/design.md) | 時代感・サイト類型・生活感 |
| [references/techniques.md](references/techniques.md) | アングラ技法カタログ |
| [references/terminology.md](references/terminology.md) | 用語・文体 |
| [examples/](examples/) | 完成サンプル4サイト |
| [references/stage-format.md](references/stage-format.md) | 任意のゲーム連携メモ |

## ローカルで確認

~~~sh
python -m http.server 8000
~~~

http://localhost:8000/ を開く。リンク検査は Python 3 の標準ライブラリのみで実行できます。

~~~sh
python tests/check_examples.py
~~~

## 関連プロジェクト

Angura Search Test（構想中）はこのSkillを利用する別のブラウザゲーム。ゲーム用の目標・採点・解析ツールは再現サイトと分離します。データ形式は暫定であり、互換性は未検証です。

## ライセンス

[MIT License](LICENSE)。著作権表示とライセンス文を維持して利用・改変・再配布できます。

# サイト再現サンプルの仕込み・確認手順

**ネタバレ注意。** ここは制作・検証用の答え合わせです。ゲームとしてのクリア判定や採点はありません。以下の2経路が現在の独立した隠しコンテンツの全てです。これ以上の多重ギミックはありません。

[展示室へ戻る](https://tanzyyy-dev.github.io/angura-web-skill/) ｜ [README](README.md)

技法そのものを単体で確認したい場合は [ギミック実演集](https://tanzyyy-dev.github.io/angura-web-skill/demos/) へ。実演集にはこのファイルとは別に確認手順があります。

## 1. 零時の部屋 — 別館

**技法：T01・T02（同色・小さなリンク）、T04（HTMLコメント）、T16（表と裏）**

1. [入口](https://tanzyyy-dev.github.io/angura-web-skill/examples/zero-room/)から本館へ。
2. 更新履歴の「別館の古い文章を整理」に注目。
3. [本館のソース](examples/zero-room/main.html)でフッターの `class="hidden"` と `href="annex.html"` を確認するか、フッターの隠し記号を探す。キーボードのTabでもフォーカスできる。
4. [正解ページ：別館](https://tanzyyy-dev.github.io/angura-web-skill/examples/zero-room/annex.html)へ。

### 確認用コンテンツ

- 管理人「零」のオリジナル掌編3編（別館内）。
- [HTMLテンプレートの実物](https://tanzyyy-dev.github.io/angura-web-skill/examples/zero-room/zero-template.html) ／ [ソースファイル](examples/zero-room/zero-template.html)。CSS内蔵の1ファイル。別館の「HTMLを持ち帰る」から保存し、タイトル・色・本文を書き換えて自分の個人サイトとして利用可能。外部ライブラリ・通信・JS不要。

## 2. 夜間資料庫 — 旧目録と夜の便箋

**技法：T04（HTMLコメント）、T11（別ディレクトリ）、T08（拡張子偽装）、T05・T06（更新履歴・BBS）**

1. [トップ](https://tanzyyy-dev.github.io/angura-web-skill/examples/archive-2002/)の9月18日の整理記録と過去ログを読む。
2. [トップのソース](examples/archive-2002/index.html)のHTMLコメントに `old/catalog.html` がある。
3. [正解ページ：旧目録](https://tanzyyy-dev.github.io/angura-web-skill/examples/archive-2002/old/catalog.html)を開く。
4. [night-letter.dat を取得](https://tanzyyy-dev.github.io/angura-web-skill/examples/archive-2002/night-letter.dat)（[リポジトリ上の原本](examples/archive-2002/night-letter.dat)）。
5. テキストエディタで開くとXML宣言とSVGの要素が確認できる。拡張子を `.svg` に変更し、`night-letter.svg` をブラウザや対応画像ビューアで開く。OSによっては拡張子を表示する設定が必要。スマホでは対応するファイル管理アプリで名称変更するか、PCに移して確認する。

### 確認用コンテンツ

「夜の便箋 — 終電後の駅」：オリジナルのピクセル風SVG夜景。960×540（16:9）のベクター画像で、拡大・編集・Web素材としての利用が可能。外部リソース・スクリプト・実行コードは含まない。現行の書庫には直接の配布リンクを置いていない。

## 3. 回遊・世界観の仕込み

| 場所 | 内容 |
|---|---|
| 零時の部屋の雑記 | 資料を預ける話、別館の由来 |
| 夜間資料庫の更新履歴・ログ | 記録の移動、旧版の存在、配布物の形式 |
| 夜更けBBS | 常連同士の会話と相互リンク |
| 路地裏案内 | 88×31風バナー、閉鎖告知、更新の痕跡 |

これらは世界観と発見経路を支える要素であり、別の隠しコンテンツや追加の正解は設定していない。

## 権利・利用条件

作品・文章・テンプレート・SVGは本プロジェクト用のオリジナル。第三者の版権素材、実在人物の情報、違法配布物は使用していない。[MIT License](LICENSE) の著作権表示・許諾文を維持して利用・改変・再配布できる。配布テンプレートとSVGにはライセンス全文が含まれる。架空サイト内の日付・作者名は物語上の設定であり、制作物の実際の著作権表示はライセンス文に従う。

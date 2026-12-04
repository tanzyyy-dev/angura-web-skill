# ゲーム連携データ仕様 v0.1

Angura Search Test向けの暫定インターフェース。ゲーム実装を拘束するものではなく、互換性は未確認。UTF-8 JSON。ファイルは [stage.json](../examples/archive-2002/stage.json) と [solution.json](../examples/archive-2002/solution.json) を参照。

## stage.json

| キー | 型 | 意味 |
| --- | --- | --- |
| schemaVersion | string | "0.1" |
| id, title, era, difficulty | string | ステージ識別・表示用情報 |
| entryPage | string | 初期ページID |
| objective | object | itemId, description |
| tools | string[] | link-highlight, view-source, file-inspect, rename-extension, archive-open, address-bar, memo から選択 |
| pages | object[] | id, title, path, links |
| items | object[] | id, name, pageId, kind |

pages[].links[] は to（ページID）、label（表示名）、kind（normal, hidden, source, virtual のいずれか）。hiddenはlink-highlight、sourceはview-source、virtualはaddress-barで発見可能とする。必要ツールを必ずtoolsに含める。pathはステージ内相対パスであり、外部URLは禁止。

items[].kind は text, image, archive, virtual-file のいずれか。items[].pageId は入手場所。v0.1ではファイル解析、拡張子変更、パスワード判定、複数アイテムを前提とするロックはゲーム実装側の拡張が必要。対応がない場合は無条件で入手できるアイテムとリンク遷移だけを用いる。

## solution.json（制作者用）

stageId、route（entryPageから目標ページまでのID配列）、steps（pageId, techniqueId, clue, action, result, mobileAction, hints の配列）。hints は方向・操作・具体の3段階。正解を含むためゲームの通常UIに表示しない。

GitHub Pagesで公開されるJSONやHTMLには真の秘匿性がない。競技の公平性をサーバーで保証する方式は本仕様の対象外。データ形式と採点は独立させる。

## 検証

tests/check_stage.py は同梱サンプルのID、リンク、パス、ツール、正解経路を静的に検査する。全ギミックの実ブラウザ動作や難易度を保証するものではない。

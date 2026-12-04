# ゲーム連携（オプション・暫定 v0.1）

Angura Search Test 用の設計メモ。通常の再現サイトの制作には不要。ゲーム側の実装は未確定であり、互換性は未検証。

再現サイトのHTML/CSS/自作ファイルを変更せず、ゲーム側でメタデータを付与する。

- stage.json: schemaVersion ("0.1"), id, title, era, difficulty, entryPage, objective (itemId, description), tools, pages, items
- pages[]: id, title, path, links[] (to, label, kind: normal/hidden/source/virtual)
- items[]: id, name, pageId, kind (text/image/archive/virtual-file)
- solution.json: stageId, route (ページID配列), steps[] (pageId, techniqueId, clue, action, result, mobileAction, hints[3])

ツール候補：link-highlight, view-source, file-inspect, rename-extension, archive-open, address-bar, memo。ゲーム内の仮想操作のみを対象とする。採点・取得判定・ヒントUIはゲーム側で実装する。

公開クライアントのデータに秘匿性はない。公開競技の不正防止は別途設計する。サンプル展示室は純粋な再現例であり、ステージデータや解答を同梱しない。

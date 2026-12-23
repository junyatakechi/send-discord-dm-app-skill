---
sources:
  S1:
    name: "Discord Developer Documentation（discord/discord-api-docs）"
    version: "5d4d5365b96f83c5b823072cf134e69d06429170"
    url: "https://github.com/discord/discord-api-docs"
    checked: "2026-12-23"
---

# 設定の不足の理由

[判断ファイル](../references/dm-missing-setup.md)

## 答え方の理由

### 0. 判断全体

なし

### 1. `DiscordSetupError` は、ユーザーID が無いか、ID でないものを書いている

1. （知見）`DISCORD_NOTIFICATION_USER_ID` の無い `.env` があるフォルダと、値に名前を書いた `.env` があるフォルダで `send_notification.py` を動かすと、何も送らずに、それぞれのメッセージで失敗した。（実測：2026-12-23〜2026-12-23・2件）

### 2. コード 10013 と 50033 は、`.env` のユーザーID が違う

1. （知見）10013 は `Unknown user`、50033 は `Invalid Recipient(s)`。「Opcodes and Status Codes」の「JSON」。（出典：S1）
2. （知見）手元に立てた模擬のサーバーで、DM を開く呼び出しにコード 50033 を返すと、`send_notification.py` は、`DiscordAPIError` の終わりに「（コード 50033）」を付けて失敗した。（実測：2026-12-23〜2026-12-23・1件）

### 3. `ModuleNotFoundError` は、依存するスキルが並んでいない

1. （知見）このスキルのフォルダだけを別のフォルダに写して `send_notification.py` を起動すると、このメッセージを出して、終了コード1で終わった。（実測：2026-12-23〜2026-12-23・1件）

### 4. 設定は補わない

記録なし

## 判断定数の理由

なし

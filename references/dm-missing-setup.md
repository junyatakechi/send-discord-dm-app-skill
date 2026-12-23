# 設定の不足

## 扱うこと

`send_notification.py` が失敗したとき、このスキルのどの設定の不足によるものか

## 答え方

### 0. 判断全体

Bot のトークン・Bot を入れたサーバー・DM を受け取る設定の不足は、この判断では答えない（`G1` のスキルの、設定の不足の判断が答える）。

### 1. `DiscordSetupError` は、ユーザーID が無いか、ID でないものを書いている

`DiscordSetupError`（`DISCORD_NOTIFICATION_USER_ID が設定されていません。`）は、起動フォルダの `.env` にそのキーが無いか、値が空。プロジェクトのフォルダの外で起動したときも、こうなる。`DISCORD_NOTIFICATION_USER_ID が数字ではありません。` は、名前やメンションなど、ID でないものを書いている。どちらも、README の「通知を受け取るユーザーID を書く」を案内する。

### 2. コード 10013 と 50033 は、`.env` のユーザーID が違う

`DiscordAPIError` の終わりが「（コード 10013）」か「（コード 50033）」なら、`.env` に書いたIDの利用者が見つからない。README の「通知を受け取るユーザーID を書く」を案内し、コピーし直してもらう。

### 3. `ModuleNotFoundError` は、依存するスキルが並んでいない

`ModuleNotFoundError`（`discord-api-generic-logic-skill が、このスキルと同じ skills フォルダにありません。`）は、依存するスキルが、このスキルの隣に無い。README の「依存するスキルを置く」を案内する。

### 4. 設定は補わない

設定は補わない。ユーザーID を探して書き込まず、指示者に `.env` へ書いてもらう。

## 判断定数

なし

## 未決

なし

## 求める材料

| 材料 | 種類 | 必須 | 形 | 無いとき |
|---|---|---|---|---|
| `send_notification.py` が標準エラーに出した失敗 | 対象の値 | ○ | `{"例外": "DiscordSetupError", "メッセージ": "DISCORD_NOTIFICATION_USER_ID が設定されていません。"}` | 判断できない |

## 計算

なし

## 道具

- 答え方1〜3：`scripts/send_notification.py` は、標準エラーに「<例外の名前>: <メッセージ>」を出し、Discord のエラーコードがあれば、終わりに「（コード <番号>）」を付ける。

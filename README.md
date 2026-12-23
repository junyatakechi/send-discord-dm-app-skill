# send-discord-notification-app-skill

AIエージェントからの通知を、Discord の DM で送るアプリケーションスキル。
いつ通知するかと、何を載せるかは決めず、頼まれた文をそのまま送る。Claude Code と Codex のどちらでも使える。

## 必要なもの

- Claude Code か Codex（[Claude Code](https://docs.claude.com/en/docs/claude-code/overview)・[Codex](https://developers.openai.com/codex)）
- `SKILL.md` の frontmatter の `metadata.dependencies` に書いてある依存するスキル

## インストール

プロジェクトのフォルダで、Claude Code では `.claude/skills/` に、Codex では `.agents/skills/` にクローンする。

```bash
git clone https://github.com/junyatakechi/send-discord-notification-app-skill.git .claude/skills/send-discord-notification-app-skill
```

## セットアップ

### 依存するスキルを置く

依存するスキルを、このスキルと同じ `skills/` フォルダに並べて置く。依存するスキルの README にある「セットアップ」も済ませる。Bot は、通知を受け取る自分がいるサーバーに入れる。

### 通知を受け取るユーザーID を書く

1. Discord の「ユーザー設定」の「詳細設定」で、「開発者モード」をオンにする。
2. サーバーのメンバーの一覧などで、自分を右クリックし、「ユーザーIDをコピー」を押す。モバイルでは、自分をタップし、右上の三点リーダーから「ユーザーIDをコピー」を押す。
3. `.env.example` のキーを、プロジェクトのフォルダ直下（AIエージェントを起動するフォルダ）の `.env` に足し、コピーしたIDを書く。キーの中身は `.env.example` のコメントにある。

画面の文言は、Discord の [ユーザー/サーバー/メッセージIDはどこで見つけられる？](https://support.discord.com/hc/ja/articles/206346498) による。

## 使い方

スキル名を指名し、通知の文を渡す。指名しないと、このスキルは読み込まれない。Codex では、`/` を `$` に替えて指名する。

```
/send-discord-notification-app-skill 「確認をお願いします」と通知して
```

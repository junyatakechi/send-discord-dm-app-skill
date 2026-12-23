#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""通知の文を、Discord の Bot から DM で送る。

Usage:
  uv run send_notification.py <通知の文のファイル>

ファイルは UTF-8 のテキスト。宛先は、`DISCORD_NOTIFICATION_USER_ID` の利用者1人で、引数では受け取らない。
環境変数、無ければ起動フォルダの `.env` から読む。
通信・Bot のトークン・1通の上限を超える文の分け方は、discord-api-generic-logic-skill の道具が受け持つ。

成功したら {"sent": <送った数>, "message_ids": [...]} を標準出力に出す。
失敗したら、標準エラーに「<例外の名前>: <理由>」を出し、終了コード1で終わる。Discord のエラーコードがあれば、
終わりに「（コード <番号>）」を付ける。途中まで送れていたら、その数も出す。
使い方の誤りは、終了コード2。標準ライブラリだけで動く。
"""
import json
import os
import re
import sys

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8")

DEPENDENCY = "discord-api-generic-logic-skill"
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", DEPENDENCY, "scripts")))
try:
    from discord_client import DiscordError, load_env, send_dm  # noqa: E402
    from discord_messages import split_content  # noqa: E402
except ModuleNotFoundError:
    sys.stderr.write("ModuleNotFoundError: %s が、このスキルと同じ skills フォルダにありません。\n" % DEPENDENCY)
    sys.exit(1)

USER_ID_KEY = "DISCORD_NOTIFICATION_USER_ID"


class DiscordSetupError(DiscordError):
    """通知を受け取る利用者のIDが、設定されていない、または形が違う。"""


def load_user_id():
    """通知を受け取る利用者のIDを、環境変数、無ければ起動フォルダの `.env` から読む。"""
    user_id = load_env().get(USER_ID_KEY, "").strip()
    if not user_id:
        raise DiscordSetupError("%s が設定されていません。" % USER_ID_KEY)
    if not re.fullmatch(r"[0-9]+", user_id):
        raise DiscordSetupError("%s が数字ではありません。" % USER_ID_KEY)
    return user_id


def main(argv):
    if len(argv) != 2:
        sys.stderr.write("Usage: uv run send_notification.py <通知の文のファイル>\n")
        return 2
    try:
        with open(argv[1], "r", encoding="utf-8-sig") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write("%s: %s\n" % (type(e).__name__, e))
        return 2

    total = len(split_content(text))
    if not total:
        sys.stderr.write("ValueError: 通知の文が空です。\n")
        return 2

    ids = []
    try:
        send_dm(load_user_id(), text, ids)
    except DiscordError as e:
        code = getattr(e, "code", None)
        sys.stderr.write("%s: %s%s\n" % (type(e).__name__, e, "（コード %s）" % code if code is not None else ""))
        if ids:
            sys.stderr.write("%d通のうち、%d通を送ったあとで失敗しました。\n" % (total, len(ids)))
        return 1

    print(json.dumps({"sent": len(ids), "message_ids": ids}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

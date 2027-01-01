"""Claude API 応答の共通処理。"""

# 要約・翻訳など定型処理向け。思考を控えめにして費用と時間を抑える。
LOW_EFFORT = {"effort": "low"}


def response_text(resp, default=None) -> str:
    """応答から本文だけを取り出す。

    Claude Haiku 5.5 は本文の前に thinking ブロックを返すことがあるため、
    content[0] ではなく type で選ぶ。本文が無い場合は default を返し、
    default 未指定なら例外にする（空のページで上書きしないため）。
    """
    if resp.stop_reason in ("max_tokens", "refusal"):
        print(f"  [WARN] Claude 応答が途中終了: {resp.stop_reason}")
    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    if text:
        return text
    if default is not None:
        return default
    raise RuntimeError(f"Claude の応答に本文がありません (stop_reason={resp.stop_reason})")

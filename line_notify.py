"""Send notifications via the LINE Messaging API.

Usage (as a module):
    from line_notify import send_line_message
    send_line_message("Hello from devine")

Usage (CLI):
    python line_notify.py "Hello from devine"
    echo "Hello" | python line_notify.py
    python line_notify.py --to Uxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx "Hi"
"""

from __future__ import annotations

import argparse
import os
import sys
from typing import Any, Optional

import requests
from dotenv import load_dotenv

LINE_PUSH_ENDPOINT = "https://api.line.me/v2/bot/message/push"
LINE_BROADCAST_ENDPOINT = "https://api.line.me/v2/bot/message/broadcast"


class LineNotifierError(RuntimeError):
    """Raised when the LINE API returns an error or the config is invalid."""


def send_line_message(
    message: str,
    *,
    to: Optional[str] = None,
    access_token: Optional[str] = None,
    timeout: float = 10.0,
) -> dict[str, Any]:
    """Send a text message via the LINE Messaging API.

    Args:
        message: The text to send (max 5000 characters per LINE's limits).
        to: Destination user/group/room ID. If None, falls back to the
            ``LINE_TO`` environment variable. If still unset, the message is
            broadcast to all friends of the bot.
        access_token: Channel access token. Falls back to
            ``LINE_CHANNEL_ACCESS_TOKEN`` environment variable.
        timeout: HTTP request timeout in seconds.

    Returns:
        The decoded JSON response from the LINE API (may be empty dict).

    Raises:
        LineNotifierError: If credentials are missing or the API call fails.
    """
    token = access_token or os.environ.get("LINE_CHANNEL_ACCESS_TOKEN")
    if not token:
        raise LineNotifierError(
            "LINE_CHANNEL_ACCESS_TOKEN is not set. "
            "Define it in your environment or .env file."
        )

    if not message:
        raise LineNotifierError("message must be a non-empty string")

    destination = to if to is not None else os.environ.get("LINE_TO")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
    }
    payload: dict[str, Any] = {
        "messages": [{"type": "text", "text": message}],
    }

    if destination:
        payload["to"] = destination
        endpoint = LINE_PUSH_ENDPOINT
    else:
        endpoint = LINE_BROADCAST_ENDPOINT

    response = requests.post(endpoint, headers=headers, json=payload, timeout=timeout)

    if response.status_code >= 300:
        raise LineNotifierError(
            f"LINE API error {response.status_code}: {response.text}"
        )

    try:
        return response.json()
    except ValueError:
        return {}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Send a notification via the LINE Messaging API.",
    )
    parser.add_argument(
        "message",
        nargs="?",
        help="Message text. If omitted, reads from stdin.",
    )
    parser.add_argument(
        "--to",
        help=(
            "Destination user/group/room ID. "
            "Defaults to the LINE_TO environment variable. "
            "If neither is set, the message is broadcast."
        ),
    )
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    load_dotenv()
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.message is None:
        if sys.stdin.isatty():
            parser.error("No message provided (pass as argument or pipe via stdin).")
        message = sys.stdin.read().strip()
    else:
        message = args.message

    if not message:
        parser.error("Empty message.")

    try:
        send_line_message(message, to=args.to)
    except LineNotifierError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print("Sent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: requires_approval ---
@helper("Returns whether the refund requires teamchat approval based on limit.")
def requires_approval(refund_cents: int, limit_cents: int) -> bool:
    return refund_cents > limit_cents


# --- stage: format_reply_message ---
@helper("Returns the plain and short reply message telling the customer about the refund.")
def format_reply_message(refund_cents: int, sign_off: str) -> str:
    dollars = refund_cents / 100
    return f"Refunded ${dollars:.2f}. {sign_off}"


# --- stage: is_valid_ticket ---
@helper("Returns true if both ticket and order identifiers are non-empty.")
def is_valid_ticket(ticket_id: str, order_id: str) -> bool:
    return bool(ticket_id and order_id)

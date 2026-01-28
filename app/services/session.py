from __future__ import annotations

import time
from typing import Dict, List

from app.core.config import settings
from app.schemas import Message


_sessions: Dict[str, Dict[str, object]] = {}


def _is_expired(updated_at: float) -> bool:
    return (time.time() - updated_at) > settings.session_ttl_seconds


def get_history(session_id: str) -> List[Message]:
    if not settings.session_enabled:
        return []

    entry = _sessions.get(session_id)
    if not entry:
        return []

    updated_at = entry.get("updated_at", 0.0)
    if _is_expired(updated_at):
        _sessions.pop(session_id, None)
        return []

    return entry.get("messages", [])


def update_history(session_id: str, messages: List[Message]) -> None:
    if not settings.session_enabled:
        return

    _sessions[session_id] = {
        "messages": messages,
        "updated_at": time.time(),
    }

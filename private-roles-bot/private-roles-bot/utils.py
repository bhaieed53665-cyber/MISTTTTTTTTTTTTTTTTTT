import re
from datetime import datetime, timezone

import config

_TASHKEEL = re.compile(r"[\u064B-\u065F\u0670\u0640]")
_NON_WORD = re.compile(r"[\W_]+", re.UNICODE)


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def duration_label(days: int) -> str:
    for label, value in config.DURATIONS:
        if value == days:
            return f"{label} ({days} يوم)"
    return f"{days} يوم"


def _normalize(text: str) -> str:
    text = _TASHKEEL.sub("", text.lower())
    for src in "أإآٱ":
        text = text.replace(src, "ا")
    text = text.replace("ى", "ي").replace("ة", "ه")
    return _NON_WORD.sub("", text)


_BANNED = [_normalize(w) for w in config.BANNED_WORDS]


def contains_banned(text: str) -> bool:
    cleaned = _normalize(text)
    return any(word and word in cleaned for word in _BANNED)

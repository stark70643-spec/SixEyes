"""Conservative News deduplication helpers.

Architecture-stage implementation.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import hashlib
import re


SPACE_RE = re.compile(r"\s+")
NON_WORD_RE = re.compile(r"[^\w\s]")


@dataclass(frozen=True)
class NewsFingerprint:
    normalized_title: str
    title_hash: str
    time_bucket: str


def normalize_title(title: str) -> str:
    lowered = title.lower().strip()
    no_punctuation = NON_WORD_RE.sub(" ", lowered)
    return SPACE_RE.sub(" ", no_punctuation).strip()


def fingerprint(
    *,
    title: str,
    publication_time: datetime,
    bucket_minutes: int = 15,
) -> NewsFingerprint:
    if bucket_minutes <= 0:
        raise ValueError("bucket_minutes must be positive")
    normalized = normalize_title(title)
    digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    minute = publication_time.minute - (publication_time.minute % bucket_minutes)
    bucket = publication_time.replace(
        minute=minute,
        second=0,
        microsecond=0,
    ).isoformat()
    return NewsFingerprint(
        normalized_title=normalized,
        title_hash=digest,
        time_bucket=bucket,
    )


def exact_source_duplicate(
    *,
    source_id_a: str,
    native_id_a: str,
    source_id_b: str,
    native_id_b: str,
) -> bool:
    return source_id_a == source_id_b and native_id_a == native_id_b


def conservative_same_event(
    *,
    title_hash_a: str,
    title_hash_b: str,
    category_a: str,
    category_b: str,
    time_bucket_a: str,
    time_bucket_b: str,
    shared_original_source: bool,
) -> bool:
    if category_a != category_b:
        return False
    if title_hash_a != title_hash_b:
        return False
    if time_bucket_a != time_bucket_b:
        return False
    return shared_original_source

"""Structured fail-fast errors for the ODKN knowledge package generator."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any


@dataclass
class FailFastError(RuntimeError):
    """Raised on any contract, schema, encoding, hash, or domain violation.

    Never catch and downgrade this error to a default or warning.
    """

    code: str
    file: str
    expected: str
    observed: Any
    sha256: str | None = None
    message: str = ""

    def to_dict(self) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "error": self.code,
            "file": self.file,
            "expected": self.expected,
            "observed": self.observed,
        }
        if self.sha256 is not None:
            payload["sha256"] = self.sha256
        if self.message:
            payload["message"] = self.message
        return payload

    def __str__(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True)

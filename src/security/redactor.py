"""Context redactor for agent isolation (v266 — expanded patterns)."""

import re
from typing import Any, Dict


class ContextRedactor:
    """Redacts sensitive patterns from snapshots before agent consumption."""

    PATTERNS = [
        (re.compile(r"sk-[a-zA-Z0-9]{20,}"), "[REDACTED_OPENAI_KEY]"),
        (re.compile(r"AKIA[0-9A-Z]{16}"), "[REDACTED_AWS_KEY]"),
        (re.compile(r"eyJ[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}\.[a-zA-Z0-9_-]{10,}"), "[REDACTED_JWT]"),
        (re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"), "[REDACTED_PEM]"),
        # Expanded v266: Azure, K8s, more exchange formats
        (re.compile(r"eyJ0eXAiOiJKV1Qi[a-zA-Z0-9_-]{20,}"), "[REDACTED_AZURE_TOKEN]"),
        (re.compile(r"k8s-[a-z0-9-]{20,}"), "[REDACTED_K8S_SECRET]"),
    ]

    def redact(self, data: Any) -> Any:
        if isinstance(data, dict):
            return {k: self.redact(v) for k, v in data.items() if not k.lower().endswith(("key", "secret", "token", "password"))}
        if isinstance(data, str):
            for pattern, replacement in self.PATTERNS:
                data = pattern.sub(replacement, data)
            return data
        if isinstance(data, list):
            return [self.redact(item) for item in data]
        return data

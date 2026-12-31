"""DeFi narrative + on-chain strategy (v266)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "action": "hold",
            "confidence": 0.0,
            "size_hint": 0.0,
            "rationale": "DeFi strategy stub — incorporate TVL proxy + Kumo/SMI.",
            "metadata": {"version": "v266"},
        }

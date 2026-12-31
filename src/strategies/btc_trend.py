"""BTC multi-horizon adaptive trend strategy (v266)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Conservative multi-factor trend following for Bitcoin with regime-adaptive weights, Ichimoku Kumo, refined SMI, VW-MACD, and prior proxies."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        # ... (prior indicators abbreviated for brevity in this example; full in production)
        vortex_pos = market_snapshot.get("vortex_positive", 1.0)
        vortex_neg = market_snapshot.get("vortex_negative", 1.0)
        pivot_prox = market_snapshot.get("pivot_proximity", 0.02)
        atr_pct = market_snapshot.get("atr_percentile", 0.5)
        # New v266 proxies
        kumo_thickness = market_snapshot.get("kumo_thickness", 0.01)  # relative thickness of Ichimoku cloud
        kumo_breakout = market_snapshot.get("kumo_breakout", False)  # price above/below cloud
        smi = market_snapshot.get("smi_refined", 0.0)  # refined Stochastic Momentum Index
        vw_macd = market_snapshot.get("vw_macd", 0.0)  # Volume Weighted MACD proxy
        anomaly = market_snapshot.get("anomaly_score", 0)
        regime = market_snapshot.get("regime", "unknown")

        # Multi-horizon alignment with new proxies
        trend_aligned = (ema20 > ema50 > ema200 and kumo_breakout and kumo_thickness > 0.005
                         and vortex_pos > 1.05 and vortex_neg < 0.95 and pivot_prox < 0.015
                         and smi > 0 and vw_macd > 0)
        momentum_ok = (40 < rsi < 75 and smi > -20 and vw_macd > -5)
        strength_ok = atr_pct < 0.75
        vol_ok = kumo_thickness > 0.003

        confidence = 0.0
        action = "hold"
        size_hint = 0.0
        rationale = "No strong confluence."

        if trend_aligned and momentum_ok and strength_ok and anomaly < 0.2 and vol_ok:
            action = "buy"
            base_conf = 0.5 + (kumo_thickness * 20) + (smi / 200) + (vw_macd / 100)
            base_conf += ((vortex_pos - 1.0) * 0.4) - ((vortex_neg - 1.0) * 0.3)

            # ATR percentile + Kumo regime adjustment
            if atr_pct > 0.7 or kumo_thickness < 0.004:
                base_conf *= 0.7
            elif atr_pct < 0.3:
                base_conf *= 0.9

            if regime == "ranging":
                base_conf *= 0.55
            elif regime == "volatile":
                base_conf *= 0.65
            elif regime == "trending":
                base_conf *= 1.08

            confidence = min(0.95, max(0.0, base_conf))
            size_hint = 0.025 if regime == "trending" and atr_pct < 0.6 and kumo_thickness > 0.008 else 0.008
            rationale = "Multi-horizon trend alignment with Ichimoku Kumo/SMI/VW-MACD + prior proxies and regime-adaptive weights."
        elif rsi > 80 or smi < -40 or vw_macd < -10 or not kumo_breakout or kumo_thickness < 0.002 or atr_pct > 0.9:
            action = "sell"
            confidence = 0.7
            size_hint = 0.012
            rationale = "Overbought, weak Kumo, negative SMI/VW-MACD, or extreme volatility."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {
                "trend_aligned": trend_aligned,
                "kumo_thickness": kumo_thickness,
                "kumo_breakout": kumo_breakout,
                "smi_refined": smi,
                "vw_macd": vw_macd,
                "vortex_positive": vortex_pos,
                "atr_percentile": atr_pct,
                "regime": regime,
                "version": "v266",
            },
        }

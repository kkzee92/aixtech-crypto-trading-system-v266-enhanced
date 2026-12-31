"""Paper-mode entry point for the v266 trading information system."""

import argparse
from src.strategies.btc_trend import BTCTrendStrategy
from src.strategies.eth_trend import ETHTrendStrategy
from src.strategies.alts_momentum import AltsMomentumStrategy
from src.strategies.defi_narrative import DeFiNarrativeStrategy
from src.risk.gate import RiskGate
from src.security.audit import AuditLogger
from src.security.redactor import ContextRedactor


STRATEGIES = {
    "btc_trend": BTCTrendStrategy,
    "eth_trend": ETHTrendStrategy,
    "alts_momentum": AltsMomentumStrategy,
    "defi_narrative": DeFiNarrativeStrategy,
}


def main():
    parser = argparse.ArgumentParser(description="v266 Paper Crypto Trading Info System")
    parser.add_argument("--mode", default="paper", choices=["paper"])
    parser.add_argument("--strategy", default="btc_trend", choices=list(STRATEGIES.keys()))
    args = parser.parse_args()

    print(f"Starting paper mode with strategy: {args.strategy}")
    print("This is an educational/research framework only. No live trading.")

    strategy_cls = STRATEGIES[args.strategy]
    strategy = strategy_cls()
    risk_gate = RiskGate()
    audit = AuditLogger()
    redactor = ContextRedactor()

    # Example simulated snapshot with v266 fields
    sample_snapshot = {
        "close": 96000,
        "ema20": 95500,
        "ema50": 94000,
        "ema200": 86000,
        "rsi": 61,
        "vortex_positive": 1.15,
        "vortex_negative": 0.85,
        "pivot_proximity": 0.007,
        "atr_percentile": 0.38,
        "kumo_thickness": 0.012,
        "kumo_breakout": True,
        "smi_refined": 15.0,
        "vw_macd": 8.5,
        "anomaly_score": 0.11,
        "regime": "trending",
        "liquidity_usd": 2_500_000,
    }

    redacted = redactor.redact(sample_snapshot)
    print(f"Redacted snapshot keys: {list(redacted.keys())}")

    signal = strategy.generate_signal(sample_snapshot)
    print(f"Signal: {signal}")

    portfolio_state = {"current_heat": 0.04, "daily_pnl_pct": -0.002}
    market_context = {
        "anomaly_score": sample_snapshot["anomaly_score"],
        "atr_percentile": sample_snapshot["atr_percentile"],
        "kumo_thickness": sample_snapshot["kumo_thickness"],
        "smi_refined": sample_snapshot["smi_refined"],
        "liquidity_usd": sample_snapshot["liquidity_usd"],
    }

    approved, reasons = risk_gate.evaluate(signal, portfolio_state, market_context)
    print(f"Risk Gate Approved: {approved}")
    if reasons:
        print(f"Reasons: {reasons}")

    audit_entry = audit.log_event("signal_evaluated", {"signal": signal, "approved": approved, "reasons": reasons, "correlation_id": "demo-v266"})
    print(f"Audit entry hash: {audit_entry['hash'][:16]}...")

    print("Paper simulation complete. Review docs/ for full architecture and security guidance.")


if __name__ == "__main__":
    main()

# aixtech-crypto-trading-system-v266-enhanced

**v266 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, **regime-adaptive dynamic weights**, adaptive confluence scoring (prior proxies + **Ichimoku Cloud full + Kumo breakout proxy, refined Stochastic Momentum Index (SMI), Volume Weighted MACD (VW-MACD) proxy**), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, expanded context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v266

- **Adaptive multi-factor strategies**: Regime-aware dynamic weighted confluence scoring (trending vs ranging vs volatile adjustments using ATR percentile + Kumo thickness), volatility-adjusted thresholds and size scaling, refined multi-horizon (all prior + **Ichimoku Kumo breakout/thickness proxy, refined SMI, VW-MACD**), momentum and volume filters.
- **New indicators/proxies**: Full Ichimoku Cloud with Kumo (Senkou Span A/B) breakout and thickness proxy for trend confirmation and support/resistance; refined Stochastic Momentum Index (SMI) for momentum quality; Volume Weighted MACD (VW-MACD) proxy for volume-confirmed momentum.
- **Improved asset-class specialization**: Distinct adaptive parameters and weight profiles for BTC (conservative, high Kumo/SMI/VW-MACD preference), ETH (funding + relative + Kumo + SMI), Alts (liquidity-ranked + Kumo + VW-MACD), DeFi (higher controls + on-chain + Kumo + SMI + VW-MACD).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds driven by ATR percentile and Kumo thickness; SMI + VW-MACD + prior indicators for trend strength; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts (additional patterns for Azure AD tokens, Kubernetes secrets, more exchange API formats, hardware wallet seeds stubs, refined JWT patterns); no raw keys; deterministic risk gates with tighter Kumo/SMI/VW-MACD checks; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92 (anything-llm / paperclip / ARTEX inspired); structured signal validation; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (Azure + K8s + expanded exchange + JWT), stronger audit chaining, Ichimoku Kumo/SMI/VW-MACD integration stubs, improved signal schema validation.
- **Builds on**: v265, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + prior + Ichimoku Kumo + SMI + VW-MACD)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + regime-adaptive weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + Kumo + SMI + VW-MACD + prior filters + liquidity + ...)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v266)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + Kumo/SMI/VW-MACD | All prior + Ichimoku Kumo, refined SMI, VW-MACD | Lower        |
| ETH                  | Trend + funding + relative strength    | All prior + Kumo, SMI, VW-MACD              | Medium       |
| Major Alts           | Momentum + relative strength ranking   | All prior + Kumo, VW-MACD, SMI              | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| All prior + Kumo, ATR percentile, SMI       | Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                    | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy + Kumo + SMI + VW-MACD            | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] Kumo/SMI/VW-MACD/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] Order-flow, CVD, Kumo, SMI, and VW-MACD divergence monitoring for anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).

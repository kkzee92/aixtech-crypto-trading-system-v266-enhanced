# Cyber & Data Security Architecture (v266)

## Zero-Trust Principles
- No implicit trust for any agent, feed, or component.
- All inputs validated and sanitized.
- Credentials never exposed to analysis layers; use ContextRedactor.
- Immutable HMAC-chained audit logs with correlation IDs.

## AI-Agent Harness Isolation (inspired by zeekiankok92 patterns)
- Agents receive only fully redacted snapshots.
- Structured output validation before risk gate.
- Isolation boundaries between data ingestion, analysis, and execution.
- Expanded redaction for Azure AD tokens, Kubernetes secrets, additional JWT/exchange formats, hardware seed stubs.

## Key Components
- **ContextRedactor**: Pattern-based redaction of secrets, keys, tokens.
- **AuditLogger**: HMAC chaining for tamper-evident logs.
- **RiskGate**: Deterministic hard rules including Kumo thickness, SMI extremes, VW-MACD divergence, ATR percentile, anomaly score, liquidity.
- Multi-layer kill switches (strategy, account, platform).
- Rate-limit and circuit-breaker stubs on external feeds.

## Recommendations
- Use secrets manager (not .env in prod).
- Trade-only API scopes.
- Regular secret scanning in CI.
- Dependency pinning and vulnerability scans.
- Encryption at rest for any state.

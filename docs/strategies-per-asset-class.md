# Strategies per Asset Class (v266)

All strategies use adaptive multi-factor confluence with regime awareness (ATR percentile + Kumo thickness).

## BTC
Conservative trend-following. High weight on Ichimoku Kumo breakout/thickness, refined SMI, VW-MACD, multi-horizon EMAs, Supertrend, prior proxies. Lower size hints.

## ETH
Trend + funding rate + relative strength to BTC. Incorporates Kumo, SMI, VW-MACD.

## Major Alts
Momentum + relative strength ranking. Liquidity filters + Kumo/VW-MACD confirmation.

## Mid/Small Caps
Higher volatility breakouts with strict liquidity and anomaly gates. Kumo + SMI filters.

## Stablecoins
Peg deviation monitoring only. Minimal risk.

## DeFi
Technical + on-chain proxies (TVL change) + Kumo/SMI/VW-MACD. Higher controls.

See src/strategies/ for implementations. All paper-mode only.

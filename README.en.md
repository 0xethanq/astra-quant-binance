<div align="center">

# AstraQuant · Binance Edition

**Self-Hosted 24/7 Binance USDⓈ-M Perpetual AI Quant Workstation**

[English](README.en.md) · [简体中文](README.md) · [Live Demo](https://bn.astraquant.top/) · [Fee Rebate](https://accounts.binance.com/register?ref=1142479220) · [TradeSkill CLI](https://tradeskill.si/en/exchanges/binance.html)

</div>

---

## Overview

**AstraQuant Binance Edition** is the dedicated single-venue distribution built specifically for **Binance USDⓈ-M Perpetual Futures** (`BTCUSDT`, `ETHUSDT`, `SOLUSDT`, ...):

- **Native Binance Futures REST & `/futures/data/*` Analytics**: HMAC-SHA256 request signing with base-asset decimal sizing (`ctVal = 1.0`), Demo (`demo-fapi.binance.com`), Legacy Testnet (`testnet.binancefuture.com`), and Live (`fapi.binance.com`), plus `/futures/data/*` open-interest, top-trader ratio, and taker-flow factors.
- **2025+ Algo Order Service Conditional Protection**: Synthetic OCO SL/TP lifecycle routed over `/fapi/v1/algoOrder` & `/fapi/v1/openAlgoOrders` (`STOP_MARKET` / `TAKE_PROFIT_MARKET` / `closePosition`), keeping protective orders compliant after Binance's `-4120` conditional-order migration.
- **Zero Cross-Venue Leakage**: Clean standalone codebase with 2-key setup (`API Key + Secret Key`, no passphrase) and optional `ASTRA_STRICT_PROMO_MODE=1` clean mode.

## Quick Start

Use the `tag` and `commit` from the [stable manifest](https://astraquant.top/updates/v1/binance/stable.json).

```bash
TAG=vX.Y.Z
COMMIT=full_commit_from_manifest
git clone --branch "$TAG" --single-branch https://github.com/0xethanq/astra-quant-binance.git &&
  cd astra-quant-binance && test "$(git rev-parse HEAD)" = "$COMMIT" || exit 1
cp backend/env.example backend/.env
# Set a unique ASTRA_ADMIN_TOKEN before startup.
# Configure Binance Futures API Key/Secret (2-key auth, no passphrase needed) + LLM key in backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build
```

Prepare later upgrades on the host. [Stable release guide](backend/docs/STABLE_RELEASES.md)

## Official Binance Invitation & Compliance Attribution

- **Official Binance Fee Rebate**: Register via [accounts.binance.com/register?ref=1142479220](https://accounts.binance.com/register?ref=1142479220) (Referral ID `1142479220`)
- **Opt-In Broker Prefix**: Client order IDs carry `x-{code}-...` (`<= 36` chars) **only** when explicitly enabled by the operator and `ASTRA_BINANCE_BROKER_ID` is configured.

## Sister Project: TradeSkill CLI & Illustrated Setup Guide

- **Binance CLI & Research Skills**: [TradeSkill Binance Hub](https://tradeskill.si/en/exchanges/binance.html) ([`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)) — Official keyless market signals, rankings & token audit skills for Claude Code, Cursor, and Codex.
- **Step-by-Step Setup & Rebate Walkthrough**: [24/7 Binance USDⓈ-M Bot Guide](https://tradeskill.si/en/guides/astraquant-247-binance-ai-trading-bot.html) · [Rebate Calculator](https://tradeskill.si/en/rebates.html?venue=binance)

<div align="center">

# AstraQuant · Binance Edition

**Self-hosted 24/7 Binance USDⓈ-M perpetuals AI quant terminal (`v1.5.1`)**

[![Version-v1.5.1](https://img.shields.io/badge/Version-v1.5.1_GA-FF5E2B?style=flat-square)](https://bn.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Binance_USDⓈ--M-F0B90B?style=flat-square)](https://accounts.binance.com/register?ref=1142479220)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[Decisions](https://bn.astraquant.top/decisions) · [Ledger](https://bn.astraquant.top/ledger) · [Docs](https://bn.astraquant.top/docs) · [简体中文](README.md)

</div>

---

## Follow a trade

Start with a contract in the read-only decisions view, then check fills and fees in the ledger. On your own instance, open Strategy Plaza to inspect [VWAP reclaim](backend/docs/STRATEGY_STARTERS.md). AI reviews the 15m setup. A stale quote can block entry even after approval. Imported presets stay inactive.

## Overview

**AstraQuant Binance Edition** is a single-venue, self-hosted trading and operations terminal engineered natively for **Binance USDⓈ-M Perpetual Futures** (`BTCUSDT`, `ETHUSDT`, `SOLUSDT`, ...).

- **Native Binance Futures REST & `/futures/data/*` Analytics**: HMAC-SHA256 signing with base-asset decimal sizing (`ctVal = 1.0`), Demo (`demo-fapi.binance.com`), Legacy Testnet (`testnet.binancefuture.com`), and Live (`fapi.binance.com`), plus open-interest, top-trader ratio, and taker-flow factors.
- **V3 Multi-Playbook & 62 Fail-Closed Risk Guardrails**: Defaults to quant-first V3 multi-playbook routing (Zero-Token Idle + AI risk veto) and deterministic `quant_pure`, backed by an 8-tab Strategy Config (Workbench, Factor Library, Strategy Plaza, Risk & Orders, Model Council, Prompts, Memory & Review, Windows & Jobs), conversational AI Assistant with Diff rollback, and 62 physical risk checks.
- **Algo Order Service Protection**: Synthetic OCO SL/TP lifecycle routed over `/fapi/v1/algoOrder` & `/fapi/v1/openAlgoOrders` (`STOP_MARKET` / `TAKE_PROFIT_MARKET` / `closePosition`), fully aligned with Binance's `-4120` conditional-order migration.
- **2-Key Single-Venue Isolation**: Uses `API Key + Secret Key` only (no passphrase) with optional `ASTRA_STRICT_PROMO_MODE=1` clean mode.

---

## Quick Start

Fetch the pinned `tag` and `commit` from the [Binance stable manifest](https://astraquant.top/updates/v1/binance/stable.json):

```bash
TAG='tag_from_manifest'
COMMIT='full_commit_from_manifest'
git clone --branch "$TAG" --single-branch https://github.com/0xethanq/astra-quant-binance.git &&
  cd astra-quant-binance && test "$(git rev-parse HEAD)" = "$COMMIT" || exit 1

cp backend/env.example backend/.env
chmod 600 backend/.env
# Set a unique ASTRA_ADMIN_TOKEN, LLM key, and Binance Futures API Key + Secret in backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build
```

[1.5.1 · Features and upgrade notes](backend/docs/INSIGHTS.md)

For host-side pinned upgrades, see [Stable release guide](backend/docs/STABLE_RELEASES.md).

---

## Binance Invitation & Opt-In Attribution

- **Optional referral**: The project owner may receive a share of fees. Check current terms before registering via [accounts.binance.com/register?ref=1142479220](https://accounts.binance.com/register?ref=1142479220) (Referral ID `1142479220`). Existing accounts work unchanged.
- **Opt-In Broker Prefix**: Client order IDs carry `x-{code}-...` (`<= 36` chars) **only** when explicitly enabled by the operator and `ASTRA_BINANCE_BROKER_ID` is configured.

---

## Sister Project: TradeSkill

- **Binance CLI & Research Skills**: [TradeSkill Binance Hub](https://tradeskill.si/en/exchanges/binance.html) ([`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)) — Official keyless market signals, rankings & token audit skills for Claude Code, Cursor, and Codex.
- **Deployment & Rebate Guide**: [Binance Edition Guide](https://tradeskill.si/en/guides/astraquant-247-binance-ai-trading-bot.html) · [Fee Rebate Calculator](https://tradeskill.si/en/rebates.html?venue=binance)

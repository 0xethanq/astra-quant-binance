<div align="center">

# AstraQuant · Binance Edition

<a href="https://github.com/0xethanq"><img src="https://raw.githubusercontent.com/0xethanq/0xethanq/main/assets/fay.png" width="36" height="36" align="absmiddle" alt="" /> Maintained by 小菲鹅 FAY</a>

**Self-hosted 24/7 Binance USDⓈ-M perpetuals AI quant terminal (`v2.0.0`)**

[![Version-v2.0.0](https://img.shields.io/badge/Version-v2.0.0_GA-FF5E2B?style=flat-square)](https://bn.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Binance_USDⓈ--M-F0B90B?style=flat-square)](https://accounts.binance.com/register?ref=1142479220)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[Decisions](https://bn.astraquant.top/decisions) · [Ledger](https://bn.astraquant.top/ledger) · [Docs](https://bn.astraquant.top/docs) · [简体中文](README.md)

</div>

---

## Investigate a missing fill

Open the read-only Decisions and Ledger pages to compare plans with fills and fees. On your own instance, ask the [admin Agent](backend/docs/AGENT_GUIDE.md#english-guide) in Analyze mode to show the original action, rejection code and order status. Chat cannot place trades directly.

In the [Strategy Center](backend/docs/STRATEGY_STARTERS.md#english-guide), import an inactive suite, clone a candidate and compare replay costs and fills. Check shadow results and position handoff before publishing. Verify the version loaded on the next cycle.

## Overview

**AstraQuant Binance Edition** is a single-venue, self-hosted trading terminal for **Binance USDⓈ-M Perpetual Futures** (`BTCUSDT`, `ETHUSDT`, `SOLUSDT`, ...).

- **Binance Futures REST & `/futures/data/*` Data**: HMAC-SHA256 signing with base-asset decimal sizing (`ctVal = 1.0`), Demo (`demo-fapi.binance.com`), Legacy Testnet (`testnet.binancefuture.com`), and Live (`fapi.binance.com`), plus open interest, top-trader ratio, and taker-flow factors.
- **Portfolio decisions** — A model or optional council proposes entries and exits. Execution checks price ordering, account limits and quotes before submission.
- **Algo Order Service Protection**: Synthetic OCO SL/TP lifecycle routed over `/fapi/v1/algoOrder` & `/fapi/v1/openAlgoOrders` (`STOP_MARKET` / `TAKE_PROFIT_MARKET` / `closePosition`), aligned with Binance's `-4120` conditional-order migration.
- **Single-Venue Credentials**: Uses `API Key + Secret Key` only (no passphrase) with optional `ASTRA_STRICT_PROMO_MODE=1`.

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
# Set ASTRA_ADMIN_TOKEN (12–128 characters with letters and digits). Keep trading paused.
${EDITOR:-vi} backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build --wait
curl -fsS http://127.0.0.1:8082/api/v1/health
```

Sign in as `admin` at http://127.0.0.1:8082/admin/login. Verify the account, model and gateway before enabling entries. Edit `backend/config/.env` after first boot. See [recovery](RECOVERY_GUIDE.md).

[2.0.0 · Features and upgrade notes](backend/docs/INSIGHTS.md)

For host-side pinned upgrades, see [Stable release guide](backend/docs/STABLE_RELEASES.md).

---

## Binance Invitation & Opt-In Attribution

- **Optional referral**: The project owner may receive a share of fees. Check current terms before registering via [accounts.binance.com/register?ref=1142479220](https://accounts.binance.com/register?ref=1142479220) (Referral ID `1142479220`). Existing accounts work unchanged.
- **Opt-In Broker Prefix**: Client order IDs carry `x-{code}-...` (`<= 36` chars) **only** when explicitly enabled by the operator and `ASTRA_BINANCE_BROKER_ID` is configured.

---

## Sister Project: TradeSkill

- **Binance CLI & Research Skills**: [TradeSkill Binance Hub](https://tradeskill.si/en/exchanges/binance.html) ([`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)) — Official keyless market signals, rankings & token audit skills for Claude Code, Cursor, and Codex.
- **Deployment & Rebate Guide**: [Binance Edition Guide](https://tradeskill.si/en/guides/astraquant-247-binance-ai-trading-bot.html) · [Fee Rebate Calculator](https://tradeskill.si/en/rebates.html?venue=binance)

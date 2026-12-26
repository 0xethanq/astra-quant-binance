<div align="center">

# AstraQuant · 币安专版

**面向 Binance USDⓈ-M 永续合约的自托管 AI 量化决策与执行终端（`v1.5.1`）**

[![Version-v1.5.1](https://img.shields.io/badge/Version-v1.5.1_GA-FF5E2B?style=flat-square)](https://bn.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Binance_USDⓈ--M-F0B90B?style=flat-square)](https://www.bsmkweb.net/register?ref=1142479220)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[AI 决策](https://bn.astraquant.top/decisions) · [交易台账](https://bn.astraquant.top/ledger) · [使用文档](https://bn.astraquant.top/docs) · [English](README.en.md)

</div>

---

## 从信号到成交

在只读看板选一条 AI 决策，到交易台账核对成交和费用。自托管后，可在策略广场查看[顺势回踩](backend/docs/STRATEGY_STARTERS.md)的因子和提示词。即使 AI 放行，信号过期也会拦截开仓。导入预设不会自动启用。

## 核心特性

**AstraQuant 币安专版** 为 **Binance USDⓈ-M 永续合约**（`BTCUSDT`、`ETHUSDT`、`SOLUSDT` 等）独立打包，单所隔离零状态混淆：

- **币安原生签名与 `/futures/data/*` 分析链路**：HMAC-SHA256 请求直签与基础币数量模型（`ctVal = 1.0`），原生区分模拟盘（`demo-fapi.binance.com`）、旧测试网（`testnet.binancefuture.com`）与实盘（`fapi.binance.com`），接入持仓量、大户多空比与主动吃单因子。
- **V3 多 Playbook 与 62 项 Fail-Closed 物理风控**：默认启用 V3 多 Playbook 量化优先（Zero-Token Idle + AI 风险否决）与确定性 `quant_pure`，配套 8 标签策略中心（策略工作台/回测/影子沙箱、因子库、策略广场、风控与委托、模型委员会、提示词、复盘记忆、时段任务）与 AI 助手 Diff 审批回滚。
- **Algo Order Service 条件触发保护（Synthetic OCO）**：基于 `/fapi/v1/algoOrder` 与 `/fapi/v1/openAlgoOrders` 管理 `STOP_MARKET` / `TAKE_PROFIT_MARKET` 止盈止损双腿，适配币安 `-4120` 条件单迁移规范，平仓自动清孤儿算法挂单。
- **双钥极简接入与合规纯净模式**：仅需 `API Key + Secret Key`（无需 Passphrase）；支持 `ASTRA_STRICT_PROMO_MODE=1` 一键隐藏推广区块。

---

## 快速启动

从 [Binance 稳定版清单](https://astraquant.top/updates/v1/binance/stable.json) 获取锁定 `tag` 与 `commit`：

```bash
TAG='清单中的标签'
COMMIT='清单中的完整提交SHA'
git clone --branch "$TAG" --single-branch https://github.com/0xethanq/astra-quant-binance.git &&
  cd astra-quant-binance && test "$(git rev-parse HEAD)" = "$COMMIT" || exit 1

cp backend/env.example backend/.env
chmod 600 backend/.env
# 首次启动前设置唯一的 ASTRA_ADMIN_TOKEN、LLM Key 与币安合约双钥（无需 Passphrase）
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build
```

[1.5.1 正式版功能与升级说明](backend/docs/INSIGHTS.md)

宿主机升级流程见 [稳定版发布与宿主机升级](backend/docs/STABLE_RELEASES.md)。

---

## 币安官方返佣与自愿经纪商归因

- **可选邀请链接**：项目方可能获得手续费分成，具体规则以交易所页面为准。[bsmkweb.net/register?ref=1142479220](https://www.bsmkweb.net/register?ref=1142479220) · [国际站](https://accounts.binance.com/register?ref=1142479220)（推荐码 `1142479220`），老账号可直接使用。
- **自愿经纪商编码**：仅当管理员显式开启且配置 `ASTRA_BINANCE_BROKER_ID` 时，下单 `clientOrderId` 才生成 `x-{code}-...` 前缀。

---

## 姊妹项目：TradeSkill

- **币安免密投研与 CLI 技能**：[TradeSkill Binance 专区](https://tradeskill.si/exchanges/binance.html)（[`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)）—— 在 Claude Code、Cursor 与 Codex 内按需调用行情信号与代币安全审计。
- **专版部署与返佣文档**：[Binance 专版部署指南](https://tradeskill.si/guides/astraquant-247-binance-ai-trading-bot.html) · [手续费返佣计算器](https://tradeskill.si/rebates.html?venue=binance)

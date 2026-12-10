<div align="center">

# AstraQuant · 币安专版

**自托管 7×24 币安 USDⓈ-M 永续合约 AI 量化决策与控制终端**

**简体中文** · [English](README.en.md) · [在线演示](https://bn.astraquant.top/) · [币安官方返佣注册](https://www.bsmkweb.net/register?ref=1142479220) · [TradeSkill 技能库](https://tradeskill.si/exchanges/binance.html)

</div>

---

## 核心特性

**AstraQuant 币安专版** 为 **Binance USDⓈ-M 永续合约**（`BTCUSDT`、`ETHUSDT`、`SOLUSDT` 等）独立打造，单所单一状态机零交叉污染：

- **币安原生签名与 `/futures/data/*` 合约分析链路**：HMAC-SHA256 请求直签与基础币数量模型（`ctVal = 1.0`），原生区分模拟盘（`demo-fapi.binance.com`）、旧测试网（`testnet.binancefuture.com`）与实盘（`fapi.binance.com`），并接入持仓量序列、大户多空比与主动吃单量化因子。
- **Algo Order Service 条件触发保护（Synthetic OCO）**：基于 `/fapi/v1/algoOrder` 与 `/fapi/v1/openAlgoOrders` 管理 `STOP_MARKET` / `TAKE_PROFIT_MARKET` 止盈止损保护腿，完全适配币安 `-4120` 条件单迁移规范，支持平仓自动清孤儿算法挂单。
- **双钥极简接入与合规严格模式**：币安仅需 `API Key + Secret Key`（无需 Passphrase）；支持 `ASTRA_STRICT_PROMO_MODE=1` 一键隐藏全部推广链接便于纯净截图演示。

## 快速启动

从 [稳定版清单](https://astraquant.top/updates/v1/binance/stable.json) 获取 `tag` 和 `commit`。

```bash
TAG=vX.Y.Z
COMMIT=清单中的完整提交SHA
git clone --branch "$TAG" --single-branch https://github.com/0xethanq/astra-quant-binance.git &&
  cd astra-quant-binance && test "$(git rev-parse HEAD)" = "$COMMIT" || exit 1
cp backend/env.example backend/.env
# 首次启动前设置唯一的 ASTRA_ADMIN_TOKEN。
# 编辑 backend/.env 填入币安模拟盘/实盘 API Key & Secret 与大模型配置
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build
```

后续升级在宿主机准备。 [稳定版发布与宿主机升级](backend/docs/STABLE_RELEASES.md)

## 币安官方邀请与自愿经纪商归因说明

- **币安新户手续费返佣**：[www.bsmkweb.net/register?ref=1142479220](https://www.bsmkweb.net/register?ref=1142479220) · [国际站备用](https://accounts.binance.com/register?ref=1142479220)（推荐码 `1142479220`）
- **自愿经纪商编码**：仅当管理员显式开启渠道归因且配置 `ASTRA_BINANCE_BROKER_ID` 时，下单 `clientOrderId` 才生成 `x-{code}-...` 归因前缀。

## 姊妹开源技能库：TradeSkill（AI IDE 技能 & 图解教程）

- **币安免密投研与 CLI 技能**：[TradeSkill Binance 专区](https://tradeskill.si/exchanges/binance.html)（[`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)），支持在 Claude Code / Cursor / Codex 一键调用行情信号与代币安全审计。
- **专版部署与 20% 返佣指南**：[Binance 专版 7×24 量化指南](https://tradeskill.si/guides/astraquant-247-binance-ai-trading-bot.html) · [费率返佣计算器](https://tradeskill.si/rebates.html?venue=binance)

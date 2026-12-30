<div align="center">

# AstraQuant · 币安专版

<a href="https://github.com/0xethanq"><img src="https://raw.githubusercontent.com/0xethanq/0xethanq/main/assets/fay.png" width="36" height="36" align="absmiddle" alt="" /> 维护者 小菲鹅 FAY</a>

**面向 Binance USDⓈ-M 永续合约的自托管 AI 量化决策与执行终端（`v2.0.0`）**

[![Version-v2.0.0](https://img.shields.io/badge/Version-v2.0.0_GA-FF5E2B?style=flat-square)](https://bn.astraquant.top/)
[![Exchange](https://img.shields.io/badge/Exchange-Binance_USDⓈ--M-F0B90B?style=flat-square)](https://www.bsmkweb.net/register?ref=1142479220)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Vue 3](https://img.shields.io/badge/Vue-3.5_+_Vite_8-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)](https://vuejs.org)

[AI 决策](https://bn.astraquant.top/decisions) · [交易台账](https://bn.astraquant.top/ledger) · [使用文档](https://bn.astraquant.top/docs) · [English](README.en.md)

</div>

---

## 用 Agent 排查未成交计划

先在只读看板对照决策与台账。自托管后，在[后台 Agent](backend/docs/AGENT_GUIDE.md)的「分析」模式询问原始动作、拒绝原因与订单状态。助手不能直接开平仓。

在[策略中心](backend/docs/STRATEGY_STARTERS.md)导入默认停用的套件，复制候选版本，再对照回放成本和成交。发布前检查影子结果和旧仓交接，发布后核对下一周期实际加载的版本。

## 主要特性

**AstraQuant 币安专版** 面向 **Binance USDⓈ-M 永续合约**（`BTCUSDT`、`ETHUSDT`、`SOLUSDT` 等）独立打包：

- **币安签名与 `/futures/data/*` 数据链路**：HMAC-SHA256 请求直签与基础币数量模型（`ctVal = 1.0`），区分模拟盘（`demo-fapi.binance.com`）、旧测试网（`testnet.binancefuture.com`）与实盘（`fapi.binance.com`），接入持仓量、大户多空比与主动吃单因子。
- **组合决策**由单模型或可选委员会生成开平仓计划。执行层在发单前核对价格关系、账户限制和实时报价。
- **Algo Order Service 条件触发保护（Synthetic OCO）**：基于 `/fapi/v1/algoOrder` 与 `/fapi/v1/openAlgoOrders` 管理 `STOP_MARKET` / `TAKE_PROFIT_MARKET` 止盈止损双腿，适配币安 `-4120` 条件单规范，平仓自动清理残留算法挂单。
- **双密钥接入**：仅需 `API Key + Secret Key`（无需 Passphrase）；支持 `ASTRA_STRICT_PROMO_MODE=1` 隐藏推广区块。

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
# 设置 ASTRA_ADMIN_TOKEN（12–128 位，包含字母和数字），保持暂停开仓。
${EDITOR:-vi} backend/.env
ASTRA_BUILD_REVISION="$(git rev-parse HEAD)" docker compose up -d --build --wait
curl -fsS http://127.0.0.1:8082/api/v1/health
```

在 http://127.0.0.1:8082/admin/login 使用 admin 登录，核实账户、模型和网关后再开启交易。首次启动后编辑 `backend/config/.env`，详见[恢复手册](RECOVERY_GUIDE.md)。

[2.0.0 正式版功能与升级说明](backend/docs/INSIGHTS.md)

宿主机升级流程见 [稳定版发布与宿主机升级](backend/docs/STABLE_RELEASES.md)。

---

## 币安官方返佣与自愿经纪商归因

- **可选邀请链接**：项目方可能获得手续费分成，具体规则以交易所页面为准。[bsmkweb.net/register?ref=1142479220](https://www.bsmkweb.net/register?ref=1142479220) · [国际站](https://accounts.binance.com/register?ref=1142479220)（推荐码 `1142479220`），老账号可直接使用。
- **自愿经纪商编码**：仅当管理员显式开启且配置 `ASTRA_BINANCE_BROKER_ID` 时，下单 `clientOrderId` 才生成 `x-{code}-...` 前缀。

---

## 姊妹项目：TradeSkill

- **币安免密投研与 CLI 技能**：[TradeSkill Binance 专区](https://tradeskill.si/exchanges/binance.html)（[`0xethanq/crypto-trading-skills`](https://github.com/0xethanq/crypto-trading-skills)）—— 在 Claude Code、Cursor 与 Codex 内按需调用行情信号与代币安全审计。
- **专版部署与返佣文档**：[Binance 专版部署指南](https://tradeskill.si/guides/astraquant-247-binance-ai-trading-bot.html) · [手续费返佣计算器](https://tradeskill.si/rebates.html?venue=binance)

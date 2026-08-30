# 安装与迁移

```bash
git clone <本仓地址> ~/.claude/skills/industry-chain-deepdive
```

## 触发

`/industry-chain-deepdive`，或：产业链透视 / 产业链分析 / 介绍一下XX产业链 / 看懂XX产业 / 产业链科普 / 卡脖子 / value chain / 供应链

输入可以是一个产业、一个细分环节，或一家公司。

## 结构

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 主流程（链型路由 → 逐环节科普 → 需求侧 → 演变 → 关键判断 → 圆桌） |
| `quant-engine.md` | 费米量化引擎（数据三原则 / 单位经济拆解 / 双向交叉验证 / 蒙特卡洛） |
| `tech-lineage.md` | 技术路线代际谱系（Graphviz SVG） |
| `search-protocol.md` | 联网检索协议（分层配额 / 双语分工 / 穷尽判据 / URL 防幻觉） |
| `html-spec.md` | HTML 报告规格（单文件自包含、响应式 + 打印） |
| `investment-view.md` | 可选下游：投资/卡位视角 |
| `roundtable.md` | 5 专家产业圆桌机制 |
| `data-sources.md` · `cases.md` · `examples-optical.md` · `localization-cn.md` | 数据源 / 案例 / 范例 / 本地化 |
| `samples/` | 示例产出（光模块产业链介绍 HTML）与 `generate_techmap.py` |

## 依赖

无必需环境变量。联网检索走 WebSearch/WebFetch。

`samples/generate_techmap.py` 引用了本机 Graphviz 安装路径（`C:\Program Files\...`），仅示例脚本用，主流程不依赖。

## 换机必改

`README.md` 第 76 行安装路径示例含 `C:\Users\<用户名>\`，已是占位符形式，按需替换。除此之外无硬编码本机路径。

## 来源声明

方法论框架整理自公开信息图《基本面分析方法 — Serenity (@aleabitoreddit)》（编者：陈同辉/宏观策略）。

嵌入组件（均按本 Skill 场景改写后完整嵌入本目录，非外部调用，方法版权归原作者）：
- 量化测算引擎 ← AlphaMao `market-sizing`
- 技术路线谱系 ← AlphaMao `technology-mapping`
- 产业圆桌机制 ← 李继刚「圆桌讨论」框架

**仅为方法论框架，不构成任何投资建议。**

# AI Filmmaking Researcher V2.0

面向 AI 视频生成领域的研究采集、知识库沉淀与 **Agent Skills 蒸馏工坊**，基于 `uv` + Python 3.12 构建，原生兼容 Codex、Claude Code、Gemini CLI、Cursor 等通用 Agent 技能规范。

[知识库索引](library/index.md) · [近七日周报](library/weekly.md) · [方法孵化库](research/methods.md) · [技能台账](skills/registry.json)

---

## 一、核心架构：主技能 vs 产出技能

```text
library/ (原始案例与提示词库)
   │  分析 & 研读 (analysis.md)
   ▼
research/ (跨案例方法论孵化区，如 methods.md)
   │  成熟方法蒸馏封装
   ▼
skills/<name>/ (产出技能库，如 skills/kling-4-5-animation-studio/，一级目录兼容通用分发)
   ▲
   │  全程由主技能驱动
.agents/skills/ai-filmmaking-researcher/ (项目主技能，打开仓库即被通用 Agent 自动加载)
```

| 维度 | 主技能 (`.agents/skills/`) | 产出技能 (`skills/<name>/`) |
| :--- | :--- | :--- |
| **定位** | 研究引擎（Meta-Skill） | 领域创作技能（Output / Production Skills） |
| **通用 Agent 行为** | 打开本仓库自动发现并激活 | 不污染研究会话路由；支持一级目录分发与 `skills install` 按需安装 |
| **当前成员** | `ai-filmmaking-researcher` | `kling-4-5-animation-studio`（未来扩展 Seedance / Vidu / VFX 等） |
| **溯源要求** | 登记在 `skills/registry.json` (`role: core`) | 登记在 `skills/registry.json` (`role: distilled`)，**强制声明 `target_models` 与 `provenance`** |

---

## 二、目录结构

```text
AI-Filmmaking-Researcher/
├── .agents/
│   └── skills/
│       └── ai-filmmaking-researcher/   # 主技能（项目级研究引擎，通用 Agent 自动加载）
├── skills/                             # 产出技能库（一级目录标准，可对外分发）
│   ├── registry.json                   # 技能台账（机器可校验，统一登记主技能与产出技能）
│   └── kling-4-5-animation-studio/
├── src/researcher/                     # 引擎代码层（标准 src-layout Python 包）
│   ├── config.py                       # 统一路径配置与原子读写
│   ├── cli.py                          # 统一 CLI 入口（映射为 ai-research 命令）
│   ├── skills_manager.py               # 技能台账展示、一致性校验与一键安装
│   ├── sources/                        # 信息源适配层（browser 懒加载 + higgsfield 适配器）
│   ├── storage/                        # SQLite 版本化归档 + 提示词/时间轴解析
│   ├── reporting/                      # 知识库索引、单篇 notes.md 与周报生成
│   └── ops/                            # 运维工具集（backfill / audit / recover / verify）
├── research/                           # 方法孵化区（原始资料 -> 产出技能的中间层）
│   └── methods.md
├── library/                            # 原始资料库（SQLite + 150+ 篇版本化归档）
├── data/seeds/                         # 静态种子与基线数据（baseline / sample / reviews）
├── scripts/                            # 跨平台启动封装（run.ps1 / run.sh，内部调用 uv run）
├── tests/                              # 单元测试
├── .python-version                     # 锁定 Python 3.12（供 uv 自动管理）
└── pyproject.toml                      # 唯一依赖与打包真源
```

---

## 三、环境初始化与运行（`uv`）

首次拉取或在换机后初始化环境：

```bash
uv sync
uv run playwright install chromium
```

日常统一通过 `uv run ai-research <subcommand>` 执行（Windows 也可继续用 `./scripts/run.ps1 <subcommand>`）：

```bash
# 离线检索、报告与技能台账
uv run ai-research search 'The Dojo Duel'
uv run ai-research report
uv run ai-research audit
uv run ai-research verify

# 技能台账与安装到本机/其他项目
uv run ai-research skills list
uv run ai-research skills validate
uv run ai-research skills install kling-4-5-animation-studio
uv run ai-research skills install --all --target ~/.agents/skills

# 在线采集与维护（需要 Chromium）
uv run ai-research fetch 'https://higgsfield.ai/@higgsfield.studio/blogs/kling-4-5-for-animation'
uv run ai-research scan --pages 5
uv run ai-research daily --pages 5 --limit 4
uv run ai-research backfill --workers 4
uv run ai-research recover-media --workers 3
```

运行测试：

```bash
uv run python -m unittest discover -s tests -v
```

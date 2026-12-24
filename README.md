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
│   ├── sources/                        # 信息源适配层（browser 懒加载 + higgsfield/civitai 适配器）
│   ├── providers/                      # 回答供应商层（注册表 + perplexity 适配器，OpenAI 兼容）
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
uv sync --locked --python 3.12
# Linux/macOS：和后续 scripts/run.sh 使用同一浏览器目录
PLAYWRIGHT_BROWSERS_PATH="$PWD/.deps/playwright" uv run --locked playwright install chromium
# Windows PowerShell：$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path $PWD '.deps/playwright'
# uv run --locked playwright install chromium
```

日常统一通过 `uv run ai-research <subcommand>` 执行（Windows 也可继续用 `./scripts/run.ps1 <subcommand>`）：

```bash
# 离线检索、报告与技能台账
uv run ai-research search 'The Dojo Duel'
uv run ai-research report
uv run ai-research audit
uv run ai-research verify

# 回答供应商（检索型问答，需在环境中配置对应 API 密钥）
uv run ai-research providers
uv run ai-research ask '可灵 4.5 与 Seedance 2.6 在镜头调度上的差异'
uv run ai-research ask '问题' --provider perplexity.ai --model openai/gpt-6.2-sol --json

# 技能台账与安装到本机/其他项目
uv run ai-research skills list
uv run ai-research skills validate
uv run --locked ai-research skills install kling-4-5-animation-studio --dry-run
uv run --locked ai-research skills install --all --target ~/.agents/skills --dry-run

# 在线采集与维护（需要 Chromium）
uv run ai-research fetch 'https://higgsfield.ai/@higgsfield.studio/blogs/kling-4-5-for-animation'
uv run ai-research scan --pages 5
uv run ai-research daily --pages 5 --limit 4
uv run ai-research backfill --workers 4
uv run ai-research recover-media --workers 3
```

### 回答供应商层（perplexity）

- 与 `sources/` 分层：`sources` 把公开页面归档为可复核证据，`providers` 向检索型模型提问并取回其自带来源，两者不互相替代。
- 密钥只从环境变量读取（`PERPLEXITY_API_KEY`），缺失时立即报错且不发出请求，不会把空密钥送到远端。
- 来源只取自响应自带的 `search_results` 输出项与 message `annotations`；供应商未返回就留空，不在本地补造链接。
- 供应商回答视为研究线索。入库或写入研究卡前，仍需按 `AGENTS.md` 核对原文、版本与证据等级。
- 走 Agent API（`POST https://api.perplexity.ai/v1/agent`），请求体为 Responses 格式：问题在 `input`、系统提示词在 `instructions`、来源靠 `tools: [{"type": "web_search"}]` 开启。
- 默认模型 `perplexity/sonar`，可用 `--model openai/gpt-6.2-sol` 等 Agent API 模型覆盖；Sonar 的 chat completions 已属 legacy，Agent API 不接受裸 `sonar` 模型名。

运行测试：

```bash
uv run python -m unittest discover -s tests -v
```

## 四、V2.1 P0 安全与可靠性（开发分支）

### 环境自检

- 使用 `uv sync --locked --python 3.12`，锁文件随代码版本管理。
- `bash scripts/run.sh doctor` 或 `./scripts/run.ps1 doctor` 检查数据库、依赖与实际 Chromium 启动。在线采集前添加 `--require-browser`，缺少浏览器则返回非零。
- 若安装浏览器失败，离线检索和技能管理仍可运行；不将下载失败误报为采集成功。脚本默认使用仓库内 `.uv-cache/` 和 `.deps/playwright/`；Linux 初始化用 `UV_CACHE_DIR="$PWD/.uv-cache" PLAYWRIGHT_BROWSERS_PATH="$PWD/.deps/playwright" uv run --locked playwright install chromium`，Windows 可先在 PowerShell 设置 `$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path $PWD '.deps/playwright'`。

### 技能升级（默认保留用户修改）

```bash
uv run --locked ai-research skills install kling-4-5-animation-studio --dry-run
uv run --locked ai-research skills install kling-4-5-animation-studio
# 仅当确认差异需要替换后：
uv run --locked ai-research skills install kling-4-5-animation-studio --replace
```

相同文件跳过，有差异默认拒绝覆盖；明确替换时在目标的 `.skill-backups/<run-id>/` 留存原目录，失败自动恢复。回滚时将当前版本另行备份后，把指定备份目录移动回原名；不删除用户资料。禁止源和目标重叠，不自动安装主技能。

### 全库质检与采集可靠性

- `audit` 动态包含历史清单、feed 与 latest 全部记录；旧版本解析器按原规则验证，新归档记录 `parser.json`。新版识别中文镜号、秒单位与常用区间符号，旧资料仅提示差异，不覆盖 `source.json` 或历史 `cases.json`。
- `daily` 限制任务数，优先新文章和异常；仅暂时性网络错误做有限指数退避，权限或内容审查问题不反复请求。异常分类保存在 feed，未归档条目下次仍可回填。
- 写入命令由 `library/monitor/.writer.lock` 防止多进程重叠，运行状态记录到 `runs.jsonl`（本地忽略）。异常退出残留锁只在确认原进程已结束后手动清理。
- `recover-media` 从最新归档动态发现缺口，只在文字、参数、块结构完全对应时补充媒体，不按块序号盲目合并。尚未解决的缺口返回非零。
- 公共仓库仅归档有合法公开/再分发依据的内容；私有原片、访问凭证、授权受限素材及生成记录不得提交公共仓库。

当前 P0 的在线浏览器验收仍受运行环境限制，不能宣称采集已实测通过。CI 仅运行离线检查；不会自动推送资料或收费生成视频。

## 五、P1 · 精选研究与实验（纸面准备）

详见 [P1 研究入口](research/p1/README.md)：20 张研究卡、历史模型参数台账、3 项原创 A/B 实验。只提炼研究假设，未生成新视频、未升级产出技能。

```bash
uv run --locked ai-research research validate
```

# AI Filmmaking Researcher 协作约定

- 本项目负责公开资料研究、证据归档、方法孵化及可分发技能；zhimeng-studio 负责具体作品生产与实测反馈。不得把未经实测的示范提示词当成可靠模型能力。
- 修改前确认 Git 工作区及远端版本；保留用户本地改动。代码、数据与技能在明确的验收节点再提交或同步，不为每次研究步骤推送 Git 或搬运网盘素材。
- `uv sync --locked --python 3.12`；平台脚本 `scripts/run.sh` / `scripts/run.ps1`。联网采集前 `doctor --require-browser`，失败则如实记录并只开展离线工作。
- 原文与结构化归档需保留来源和版本，历史 `source.json`、`cases.json` 不做静默覆盖。对媒体缺口、时间轴冲突、无法识别的参数和模型保持未知或待复核。
- 优先只读检索；写入命令使用单一写入锁及可追踪运行记录。不得绕过网站访问限制或自动上传私人数据。
- 技能安装默认禁止覆盖，先 `--dry-run`，用户确认后 `--replace` 保留备份；不擅自改用户级其他技能。
- 提交前运行 `uv run --locked python -m unittest discover -s tests -v`、`uv run --locked ai-research skills validate`、`uv run --locked ai-research verify`。全库 `audit` 会写报告，代码测试应在独立资料副本运行；不得借测试改用户真实归档。
- 仓库公开：不提交密钥、私有制作素材或未经许可的可再分发资源。引用作者、原文与证据等级，明确区分作者陈述、提示词意图、亲自审片与推断。

- P1 研究成果入口 `research/p1/README.md`。新增研究卡须绑定确切来源版本、块号和证据等级；实验优先独立原创提示词，不把原视频或原片截图送进生成。保存真实生成记录后才可升级结论。

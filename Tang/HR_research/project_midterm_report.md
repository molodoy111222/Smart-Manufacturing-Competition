# 项目中期说明

说明依据：`README.md`、`pyproject.toml`、`requirements.txt`、`.env.example`、`configs/default_agent.yaml`、`src/hr_research` 主要源码模块、`projects/` 下两个示例项目产物，以及根目录阶段周报文档。

## 1. 项目简介

根据 `README.md` 与 `src/hr_research` 目录，`HR_research` 是一个面向科研流程的命令行研究助手框架，定位是把“较粗略的研究想法”逐步沉淀为可追踪、可复用的研究资料，而不是直接完成论文终稿或最终实现代码。  
其主要输出链路包括：研究 brief 整理、检索计划生成、IEEE 文献下载、MinerU 论文解析、论文卡片与阅读摘要、基于文献的路线评估、代码蓝图，以及最终的写作交接包。

## 2. 项目目标与应用场景

项目目标是为研究选题和中前期方案收敛提供一条结构化工作流，减少仅依赖聊天记录推进研究时常见的资料分散、判断不可复核、写作与实现脱节等问题。

适用场景主要包括：

- 工程类研究的文献调研与选题收敛。
- 面向 AI、控制、故障诊断、机器人等方向的研究路线梳理。
- 论文写作前的证据整理、方法冻结和实验计划准备。
- 多轮人机协同研究过程的项目化留痕与阶段交接。

从仓库现有示例看，该框架已被用于“跨域故障诊断/风格迁移”和“机械臂强化学习控制”两个研究主题，说明其更像一个通用研究流程框架，而非绑定单一算法任务的仓库。

## 3. 系统总体架构

系统采用“阶段化研究流程 + 项目目录沉淀”的总体设计。每个研究主题在 `projects/<project_slug>/` 下形成独立项目目录，按阶段保存 brief、检索计划、PDF、解析文本、阅读卡片、评估结论、代码蓝图和写作交接材料。

文字版架构图如下：

`研究 brief / 已有项目`  
→ `交互式范围界定`  
→ `检索计划生成`  
→ `IEEE 文献下载桥接`  
→ `PDF 论文库`  
→ `MinerU 解析为 Markdown`  
→ `论文卡片与阅读摘要`  
→ `基于文献的方案评估与路线收敛`  
→ `代码蓝图固化`  
→ `writing packet 写作交接包`  
→ `project_manifest / session_log / session_state 持久化`

从系统分层看，可概括为：

- 输入与配置层：`brief`、`.env`、YAML 配置、已有项目目录。
- 流程编排层：CLI 与交互式会话，负责阶段推进与命令控制。
- 文献获取层：生成检索计划并桥接外部 IEEE 下载脚本。
- 文献处理层：MinerU 解析、论文卡片、阅读摘要、文献评估。
- 方案沉淀层：研究路线、代码蓝图、写作交接包。
- 状态留痕层：项目清单、阶段状态、会话日志、运行产物。

## 4. 主要功能模块

### 4.1 项目初始化与输入整理

系统支持从研究 brief 创建新项目，也支持从已有项目继续推进。初始化时会建立分阶段目录、生成规范化 brief、检索计划种子、交互契约和项目清单。  
依据：`src/hr_research/cli.py`、`src/hr_research/project.py`、`src/hr_research/workflow.py`。

### 4.2 文献检索与外部工具桥接

系统会把研究 brief 转换为主题词、任务词、方法词和排除词，并据此生成检索计划。实际可运行的外部桥接当前主要是 IEEE 下载桥和 MinerU 解析桥；`arXiv`、`Semantic Scholar`、`Crossref` 在仓库中仍以“规划性来源”出现，未发现可运行抓取桥。  
依据：`README.md`、`src/hr_research/query_builder.py`、`src/hr_research/integrations/external_tools.py`、`projects/fault-style-transfer-research/project_manifest.yaml`。

### 4.3 论文解析与阅读整理

下载得到的 PDF 会进入解析阶段，MinerU 输出 Markdown 正文后，系统进一步生成论文卡片与阅读摘要，并统计阅读进度。该模块承担“把原始论文转化为可供后续判断和写作使用的中间知识资产”的作用。  
依据：`src/hr_research/papers.py`、`projects/*/03_papers/`、`projects/*/04_reading/`。

### 4.4 研究评估与方案收敛

在阅读资料基础上，系统会生成文献支撑评估，帮助判断哪些研究路线更可行、哪些方向应收紧或后置。仓库中还存在面向 `synthesis / ideation / code` 阶段的改进记录，说明项目不仅在整理文献，也在持续优化“如何从文献过渡到研究方案”的流程。  
依据：`src/hr_research/papers.py`、`projects/*/05_synthesis/`、`projects/*/06_ideation/`、`BRAINSTORMING_STAGE_IMPROVEMENTS.md`。

### 4.5 代码蓝图与写作交接

系统的后续阶段不是直接生成完整可运行研究代码，而是先冻结 `07_code/code_blueprint.md`，再基于蓝图、评估和阅读资产生成 `08_writing/writing_packet.md`。代码中明确要求 writing packet 以代码蓝图就绪为前置条件。  
依据：`src/hr_research/codegen.py`、`src/hr_research/writing.py`、`src/hr_research/interactive.py`。

### 4.6 交互控制与状态管理

系统通过交互式命令行会话推进阶段，支持 `/status`、`/run_ieee`、`/run_mineru`、`/summarize`、`/codegen`、`/write`、`/next`、`/exit` 等命令，并把会话日志和状态写入项目目录。  
依据：`src/hr_research/interactive.py`。  
需要注意的是，`README.md` 的命令说明没有完整覆盖 `/codegen`，文档与代码存在一定不同步。

## 5. 构建与运行方式

### 5.1 环境依赖

- Python 版本要求为 `>=3.10`。依据：`pyproject.toml`。
- 仓库自身显式声明的最小 Python 依赖为 `PyYAML>=6.0`。依据：`requirements.txt`、`pyproject.toml`。
- 运行时需要 LLM 配置，如 `HR_LLM_API_KEY`、`HR_LLM_BASE_URL`、`HR_LLM_MODEL`。依据：`.env.example`、`src/hr_research/llm_client.py`。
- 默认依赖外部 IEEE 下载脚本与 MinerU 转换脚本，且当前配置使用的是 Windows 绝对路径。依据：`configs/default_agent.yaml`、`README.md`。
- README 以 Windows `PowerShell/cmd` 为主给出运行示例，并建议设置 UTF-8 相关环境变量。依据：`README.md`。
- IEEE 下载流程需要浏览器登录与网络访问；LLM 调用同样需要网络。依据：`README.md`、生成的 `run_ieee_pipeline.py`。
- 未在仓库中找到对 CUDA、ROS、Node.js、CMake、特定硬件设备的明确要求。

### 5.2 安装与配置

README 主要给出了“激活已有环境并直接运行”的方式，未单独给出完整安装步骤。根据 `requirements.txt` 和 `pyproject.toml`，可按标准 Python 项目进行依赖安装；这是基于依赖文件的合理推断，不是 README 中的原文步骤。

可整理为以下准备流程：

```powershell
conda activate llm_rag
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
```

如需按依赖文件安装，可参考：

```powershell
pip install -r requirements.txt
# 或根据 pyproject.toml 作为可编辑包安装
pip install -e .
```

随后需要完成两类配置：

- 在 `.env` 或终端环境变量中填写 LLM 参数。
- 在 `configs/default_agent.yaml` 中确认 `ieee_pipeline.py`、`config_ieee.py`、`mineru_convert.py` 的实际路径可用。

### 5.3 编译或构建

该项目没有传统意义上的编译过程，本质上是 Python CLI 工具。  
其“构建”更接近“项目脚手架生成”：执行 `init-project` 或 `interactive --brief ... --fresh` 后，会自动创建阶段目录，并生成 `02_search/runtime/` 与 `03_papers/runtime/` 下的运行桥接文件。  
依据：`src/hr_research/project.py`、`src/hr_research/integrations/external_tools.py`。

需要特别说明：

- `project.py` 会尝试从 `templates/` 复制模板文件。
- 但当前仓库根目录未发现 `templates/` 目录，因此该模板机制在当前仓库内并不完整。  
依据：`src/hr_research/project.py` 与根目录扫描结果。

### 5.4 运行方式

主要入口有 3 类：

1. 新建并进入完整交互流程  
   依据：`README.md`、`src/hr_research/cli.py`

```powershell
python -m hr_research.cli interactive --brief <brief.md> --root . --fresh
```

2. 继续已有项目  
   依据：`README.md`、`src/hr_research/cli.py`

```powershell
python -m hr_research.cli interactive --project .\projects\<project_slug> --root .
```

3. 仅初始化项目，不进入交互  
   依据：`src/hr_research/cli.py`

```powershell
python -m hr_research.cli init-project --brief <brief.md> --root .
```

4. 仅生成写作交接包  
   依据：`README.md`、`src/hr_research/cli.py`

```powershell
python -m hr_research.cli prepare-writing --project .\projects\<project_slug>
```

补充说明：

- `pyproject.toml` 中还定义了命令行脚本入口 `hr-research`，说明项目支持安装后直接以脚本名运行。
- README 中多次使用 `examples\fault_style_transfer_brief_zh.md` 作为示例输入，但当前仓库未发现该文件，且 `examples/` 目录为空，因此该命令示例不能直接照搬执行，实际使用时需要自备 brief 文件。

### 5.5 测试与验证方式

仓库中未发现明确的自动化测试目录或测试框架配置，也未检索到 `pytest`、`unittest`、`def test_` 等测试入口。  
因此当前验证方式更接近“流程与产物验证”，主要包括：

- 通过交互命令 `/status` 查看阶段与产物状态。
- 检查 `projects/` 下是否生成 PDF、解析文本、论文卡片、评估文档、代码蓝图和 writing packet。
- 利用示例项目作为端到端验证样例。

从现有样例产物看：

- `fault-style-transfer-research` 下可见 40 份 PDF 和 40 张论文卡片。
- `rl_in_roboarm_research` 下可见 59 份 PDF 和 38 张论文卡片，且已生成代码蓝图和 writing packet。

## 6. 关键目录与文件说明

| 路径 | 作用 | 是否关键 |
|---|---|---|
| `README.md` | 项目定位、目录说明、环境变量、CLI 启动方式和阶段流程说明。 | 是 |
| `pyproject.toml` | 定义 Python 包信息、版本要求和命令行入口。 | 是 |
| `requirements.txt` | 声明仓库自身的最小 Python 依赖。 | 是 |
| `.env.example` | 提供 LLM 访问参数示例。 | 是 |
| `configs/default_agent.yaml` | 配置默认检索范围、来源和外部 IEEE/MinerU 工具路径。 | 是 |
| `src/hr_research/cli.py` | 统一定义 `init-project`、`interactive`、`prepare-writing` 三个入口。 | 是 |
| `src/hr_research/project.py` | 负责项目脚手架、阶段目录和运行桥接文件初始化。 | 是 |
| `src/hr_research/interactive.py` | 负责交互式会话、阶段推进、命令处理和状态留痕。 | 是 |
| `src/hr_research/query_builder.py` | 负责从 brief 生成检索计划和来源查询。 | 是 |
| `src/hr_research/papers.py` | 负责论文卡片、阅读摘要与文献支撑评估生成。 | 是 |
| `src/hr_research/codegen.py` | 负责结构化代码蓝图生成与续写。 | 是 |
| `src/hr_research/writing.py` | 负责 writing packet 的依赖检查与内容生成。 | 是 |
| `src/hr_research/integrations/` | 存放 IEEE 与 MinerU 的桥接逻辑。 | 是 |
| `projects/fault-style-transfer-research/` | 故障诊断方向示例项目，保留了较完整的检索、阅读和设计中间产物。 | 是 |
| `projects/rl_in_roboarm_research/` | 机械臂控制方向示例项目，已推进到代码蓝图和写作交接阶段。 | 是 |

## 7. 典型运行流程

1. 准备 Python 环境，设置 `PYTHONPATH=src` 与 UTF-8 相关环境变量。
2. 配置 `.env` 中的 LLM 参数，并检查 `configs/default_agent.yaml` 中外部脚本路径。
3. 使用 `init-project` 或 `interactive --brief ... --fresh` 创建研究项目。
4. 在交互会话中完成研究范围收紧与检索计划修正。
5. 通过 `/run_ieee` 或阶段提示启动 IEEE 下载流程，完成浏览器登录并获取 PDF。
6. 通过 `/run_mineru` 触发 PDF 到 Markdown 的解析。
7. 使用 `/summarize` 生成论文卡片和 `reading_digest.md`。
8. 基于阅读结果生成 `paper_grounded_assessment.md`，继续进入 ideation/code 阶段。
9. 在代码阶段通过 `/codegen` 冻结 `07_code/code_blueprint.md`。
10. 在蓝图就绪后，通过 `/write` 或 `prepare-writing` 生成 `08_writing/writing_packet.md`。
11. 通过 `project_manifest`、`session_log.md` 和 `/status` 回看当前阶段与产物情况。

## 8. 当前完成情况

| 内容 | 状态 | 依据 |
|---|---|---|
| Python CLI 包装与三类运行入口 | 已完成 | `pyproject.toml` 已定义脚本入口，`src/hr_research/cli.py` 已实现 `init-project`、`interactive`、`prepare-writing`。 |
| 分阶段项目脚手架与清单管理 | 已完成 | `src/hr_research/project.py` 已定义 `00_intake` 到 `09_session` 的目录结构，并生成 `project_manifest`。 |
| 检索计划生成与阶段化交互流程 | 已完成 | `src/hr_research/query_builder.py`、`workflow.py`、`interactive.py` 已具备计划生成和多阶段推进逻辑。 |
| IEEE 下载桥接 | 已完成 | `README.md`、`configs/default_agent.yaml`、`src/hr_research/integrations/external_tools.py` 和项目内 `02_search/runtime/` 均表明该桥接可执行。 |
| MinerU 解析桥接 | 已完成 | `README.md`、`src/hr_research/integrations/mineru_bridge.py`、项目内 `03_papers/runtime/mineru_job.yaml` 与 `run_mineru_pipeline.py` 已存在。 |
| 论文卡片、阅读摘要与文献评估 | 已完成 | `src/hr_research/papers.py` 已实现相关流程，两个示例项目均存在 `04_reading/` 与 `05_synthesis/` 产物。 |
| 代码蓝图固化能力 | 部分完成 | `interactive.py` 已实现 `/codegen`；`rl_in_roboarm_research` 已有 `07_code/code_blueprint.md`，但 `fault-style-transfer-research` 尚未发现最终蓝图文件。 |
| writing packet 生成能力 | 部分完成 | `src/hr_research/writing.py` 已实现，且代码规定以蓝图就绪为前提；`rl_in_roboarm_research` 已有 `08_writing/writing_packet.md`，`fault-style-transfer-research` 仍缺失。 |
| 多来源检索扩展到 `arXiv` / `Semantic Scholar` / `Crossref` | 待完善 | `query_builder.py` 和 `fault-style-transfer` 的 manifest 均将这些来源标注为 planning-only，未发现可运行桥接。 |
| 示例输入与模板资源完整性 | 待完善 | `README.md` 引用了 `examples/fault_style_transfer_brief_zh.md` 和 `templates/`，但当前仓库中 `examples/` 为空，`templates/` 目录缺失。 |
| 自动化测试与 CI | 待完善 | 未发现 `tests/` 目录，也未检索到 `pytest`、`unittest` 或显式测试脚本。 |
| 文档与状态同步性 | 待完善 | `README.md` 链接了 `fault-style-transfer-research` 中当前不存在的 `code_blueprint.md` / `writing_packet.md`，且部分 `project_manifest` 阶段状态与实际产物不完全一致。 |

## 9. 技术特点与工程特点

- 项目采用“阶段化研究流程建模”思路，把研究准备过程拆为可追踪的目录和文档资产，而不是只依赖聊天记录。
- 系统强调“人机协同”而非完全自动化，用户负责范围判断与路线选择，系统负责检索组织、资料沉淀和结构化输出。
- 外部能力通过桥接方式接入，IEEE 下载和 MinerU 解析并未硬编码进主流程，而是为每个项目生成独立运行配置与调用脚本，便于替换或复用现有工具。
- 研究产物采用 Markdown、YAML、JSON 为主，便于后续人工阅读、版本管理和写作引用。
- 系统对 LLM 有明显依赖，但 `query_builder.py`、`papers.py`、`writing.py` 中都保留了 fallback 路径，说明其在设计上考虑了“LLM 不可用时的基本退化运行能力”。
- 从 `interactive.py` 与 `writing.py` 可见，系统明确把“代码蓝图”和“写作交接包”作为后期阶段的冻结成果，体现出较强的证据约束和阶段门控意识。

## 10. 存在问题与后续计划

- 文档与仓库实物存在不同步现象。README 中的示例 brief、模板目录、部分示例输出文件在当前仓库中并不完整，后续需要统一更新。
- 外部依赖封装不足。完整流程实际依赖本地 IEEE 下载脚本、MinerU 脚本、浏览器登录和 LLM 服务，但仓库仅声明了极少量 Python 依赖，安装与迁移成本偏高。
- 平台可移植性有待提升。默认配置直接写入 Windows 绝对路径，跨机器或跨系统复用时需要手工改动。
- 自动化验证不足。当前主要依赖示例项目产物进行流程级验证，尚缺统一测试脚本和持续集成手段。
- 多源检索能力尚未完全落地。`arXiv`、`Semantic Scholar`、`Crossref` 目前更多是规划层描述，尚未形成完整可执行采集链路。
- 后续工作建议优先聚焦四点：补齐示例与模板、完善安装说明、同步 README 与实际命令、增加流程级自动化验证。

## 11. 可直接写入报告的精简版总结

本项目构建了一个面向工程科研流程的阶段化研究助手框架 `HR_research`，其核心目标不是直接替代论文写作或最终算法实现，而是将初始研究想法系统化沉淀为可复用的研究资产。系统以研究 brief 为输入，通过交互式范围收敛、检索计划生成、IEEE 文献下载、MinerU 论文解析、论文卡片与阅读摘要整理、文献支撑评估、代码蓝图冻结以及 writing packet 输出，形成较完整的研究前期准备链路。仓库目前已经具备命令行入口、项目脚手架、外部工具桥接、文献处理与写作交接等核心能力，并在故障诊断和机械臂控制两个示例项目中沉淀了较多阶段性产物，说明该流程具有可运行、可追踪、可复用的特点。与此同时，项目仍存在示例输入缺失、模板目录未随仓库完整提供、非 IEEE 数据源桥接未落地、自动化测试不足以及文档与实际产物不同步等问题，后续应围绕依赖封装、文档补全、流程验证和可移植性继续完善。

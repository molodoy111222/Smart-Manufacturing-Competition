# HR_research 项目说明

## 1. 项目定位

`HR_research` 是一个面向科研选题推进的终端式研究助手框架。它不直接替代论文写作，而是把一个比较粗糙的研究想法，逐步推进成可以支撑后续论文写作与原型实现的本地材料体系。

当前版本的核心目标是：

- 把 `brief` 形式的研究想法整理成结构化项目
- 生成更可执行的检索词和检索计划
- 通过本地 arXiv / Springer 检索下载桥接与 MinerU 解析桥接完成文献获取
- 基于本地论文正文生成论文卡片、阅读摘要和文献判断
- 收敛成代码蓝图
- 在代码蓝图完成后，自动生成“论文写作支撑材料包”

当前版本一个很重要的规则是：

- `08_writing/writing_packet.md` 不再被视为论文草稿
- 它是下游写作系统的证据包与支撑包
- 只有当 `07_code/code_blueprint.md` 达到最小完成条件后，才允许生成或刷新支撑材料

## 2. 项目能做什么

### 2.1 从研究想法到项目目录

项目可以从一个 `brief` 启动，自动创建标准化目录，例如：

- `00_intake`: 规范化后的研究输入
- `01_scoping`: 范围收敛、交互契约、轮次规划
- `02_search`: 检索词、检索计划、运行时桥接脚本
- `03_papers`: PDF、元数据、解析文本
- `04_reading`: 论文卡片与阅读摘要
- `05_synthesis`: 基于论文证据的整体判断
- `06_ideation`: 路线收敛
- `07_code`: 代码蓝图、决策日志、模块规格与实现规划
- `08_writing`: 写作支撑材料
- `09_session`: 会话日志与状态

### 2.2 研究流程推进

交互式流程按阶段推进：

- `scope`
- `search`
- `acquisition`
- `reading`
- `assessment`
- `ideation`
- `code`
- `writing`

其中：

- `acquisition` 阶段当前真正可执行的是 arXiv / Springer 检索下载桥接
- `reading` 阶段可调用 MinerU 解析 PDF
- `papers.py` 负责把解析文本转成论文卡片、阅读摘要、文献判断
- `codegen.py` 负责把路线判断转成代码蓝图
- `writing.py` 负责把前面阶段的核心材料冻结成支撑包

### 2.3 当前版本的“记忆”方式

这个项目不是单纯依赖聊天上下文，而是以“文档轨迹”为主：

- `project_manifest.json` 记录项目级结构化状态
- `09_session/session_state.json` 记录会话状态
- `09_session/session_log.md` 记录完整会话日志
- 各阶段 `live_*_dialogue.md` 记录阶段内交互
- `04_reading/cards`、`reading_digest.md`、`paper_grounded_assessment.md`、`route_refinement.md`、`code_blueprint.md` 等文档作为主要证据源

在真正调用大模型回答前，系统会把这些本地材料打包成上下文，而不是只传最近一轮聊天。

## 3. 当前版本的使用方法

## 3.1 环境准备

建议在项目根目录下运行：

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
```

如果通过模块方式运行 CLI，一般还需要：

```powershell
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
```

如果已经执行过：

```powershell
pip install -e .
```

则也可以直接使用：

```powershell
hr-research
```

## 3.2 模型配置

配置来源有两层：

- `configs/default_agent.yaml`
- `.env` 或外部环境变量

默认配置文件在：

- `configs/default_agent.yaml`

默认会读取这些模型相关字段：

- `HR_LLM_API_KEY`
- `HR_LLM_BASE_URL`
- `HR_LLM_MODEL`

也兼容这些常见字段：

- `SILICONFLOW_API_KEY`
- `BASE_URL`
- `MODEL`
- `OPENAI_API_KEY`

如果设置了：

```text
HR_LLM_DISABLE=1
```

则项目会退回到无模型或弱依赖模型的保底逻辑。

## 3.3 外部桥接脚本

当前代码里真正接通的外部执行链主要是：

- arXiv / Springer 检索下载桥接
- MinerU 解析桥接

默认路径来自 `configs/default_agent.yaml`，例如：

- `default_sources`
- `SPRINGER_API_KEY`（可选，用于提升 Springer 元数据覆盖）
- `external_tools.mineru_convert`

当前代码层面对 `arXiv` 与 `Springer` 已接通执行桥接；`Semantic Scholar`、`Crossref` 仍然只作为规划层来源保留。

## 3.4 常用命令

### 新建项目

```powershell
$env:PYTHONPATH="src"
python -m hr_research.cli init-project --brief .\examples\fault_style_transfer_brief_zh.md --root .
```

作用：

- 解析 `brief`
- 生成搜索计划
- 初始化项目目录
- 写入模板、清单和运行时桥接文件

### 启动交互式研究流程

从 `brief` 新开会话：

```powershell
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --brief .\examples\fault_style_transfer_brief_zh.md --root . --fresh
```

继续已有项目：

```powershell
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --project .\projects\fault-style-transfer-research --root .
```

### 单独生成写作支撑材料

```powershell
$env:PYTHONPATH="src"
python -m hr_research.cli prepare-writing --project .\projects\fault-style-transfer-research
```

注意：

- 这条命令现在受代码蓝图门控
- 如果 `07_code/code_blueprint.md` 缺少关键章节，会直接报错退出

## 3.5 交互式会话中的常用命令

进入 `interactive` 后可以使用：

- `/help`: 查看帮助
- `/status`: 查看当前阶段和关键本地产物状态
- `/run_retrieve`: 启动 arXiv / Springer 检索下载桥接
- `/run_ieee`: 兼容别名，等价于 `/run_retrieve`
- `/run_mineru`: 启动 MinerU 解析桥接
- `/summarize`: 生成论文卡片、阅读摘要和文献判断
- `/assess`: 重新生成文献判断
- `/codegen`: 重新生成代码蓝图
- `/write`: 在代码蓝图已完成后刷新写作支撑包
- `/next`: 手动推进到下一阶段
- `/exit`: 退出当前会话

## 4. 推荐使用流程

一个比较稳妥的使用节奏如下：

1. 先准备一个 `brief`，把问题背景、目标、方法线索、排除方向写清楚
2. 用 `interactive --brief ... --fresh` 启动项目
3. 在 `scope` 和 `search` 阶段通过少量人机交互把搜索边界收紧
4. 进入 `acquisition` 后执行 arXiv / Springer 文献获取
5. 进入 `reading` 后执行 MinerU 解析
6. 用 `/summarize` 生成论文卡片与阅读摘要
7. 在 `assessment` 和 `ideation` 阶段收敛出可信路线
8. 在 `code` 阶段生成并补全 `code_blueprint.md`
9. 只有当代码蓝图齐全后，才进入 `writing` 阶段生成 `writing_packet.md`

## 5. 代码的大致思路

## 5.1 总体设计思路

这个项目的核心思路不是“让模型一次性生成全部内容”，而是：

- 先把研究过程拆成明确阶段
- 每个阶段都落到本地文件
- 用本地文件而不是纯聊天记录，作为后续阶段的证据
- 把最终写作前的材料沉淀成可复用的支撑包

也就是说，它更像一个“研究流程编排器”，而不是单次问答机器人。

## 5.2 主入口链路

主入口在：

- `src/hr_research/cli.py`

它提供三个子命令：

- `init-project`
- `interactive`
- `prepare-writing`

整体调用链可以概括为：

1. `cli.py` 解析命令参数
2. `config.py` 读取默认配置
3. `llm_client.py` 组装兼容 OpenAI 风格的聊天客户端
4. `project.py` 初始化项目目录和种子文件
5. `interactive.py` 驱动研究阶段循环
6. `papers.py` / `codegen.py` / `writing.py` 分别生成不同阶段的产物

## 5.3 项目初始化

`project.py` 的职责是：

- 创建标准化目录结构
- 写入 `normalized_brief`
- 写入搜索计划与交互契约
- 拷贝模板文件
- 生成 `project_manifest`
- 写入外部工具运行时文件

所以项目一旦初始化，后续每一阶段都有固定落盘位置，不需要靠人工再去整理目录。

## 5.4 搜索计划生成

`query_builder.py` 的职责是：

- 清洗关键词
- 约束成适合 arXiv / Springer 检索的 term 集合
- 组合出 `TOPIC AND (TASK AND METHOD)` 风格的查询
- 在有模型时让模型给出更合理的词项
- 在无模型或失败时使用保底规则构造搜索计划

这里的设计重点是：

- 并不是把用户原话直接塞进搜索引擎
- 而是先做 term 规范化、来源区分和排除词控制

## 5.5 交互流程与“记忆”

`interactive.py` 是整个系统最核心的调度器，负责：

- 阶段推进
- 会话状态读写
- 会话日志与阶段日志追加
- 触发 `/run_retrieve`、`/run_mineru`、`/summarize`、`/codegen`、`/write`
- 在回答前组装上下文

当前版本的上下文构造思路是：

- 读取项目基础信息
- 读取搜索计划、阅读摘要、文献判断、路线收敛、代码蓝图等关键文件 excerpt
- 读取 `session_log.md` 的多窗口片段
- 读取各阶段 `live_*_dialogue.md` 的近期内容
- 读取全部论文卡片目录
- 再基于当前问题做分层论文卡片召回

这意味着系统的“记忆”主要来自本地文档，而不是只来自最近一轮聊天。

## 5.6 论文阅读与证据抽取

`papers.py` 负责把 `03_papers/parsed_markdown` 中的解析文本转成更稳定的研究证据，主要包括：

- 单篇论文卡片
- `reading_digest.md`
- `paper_grounded_assessment.md`

它的关键思路是：

- 尽量提取正文主体，弱化附录、参考文献等噪声
- 长论文先分块，再汇总成卡片
- 卡片不仅给摘要，还保留标题、来源、年份、证据性描述
- 在问答和支撑包生成前，先做一轮“按问题召回最相关卡片”

当前版本已经支持“分层卡片召回”：

- 一层是重点卡片
- 一层是补充卡片

这样做的原因是让模型既能看到最相关证据，也不会完全丢掉长尾背景。

## 5.7 代码蓝图生成

`codegen.py` 负责生成 `07_code/code_blueprint.md`，并同步生成 `07_code/decision_log.md`、`07_code/module_specs/*.md` 与 `07_code/blueprint_sync_checklist.md`。

当前版本把代码蓝图是否“完成”定义得比较明确，至少要包含这些章节：

- `## Module Graph`
- `## Prototype File Tree`
- `## Training Workflow`
- `## Evaluation Script Checklist`

如果这些章节缺失或只有 `todo/pending` 之类的空内容，就视为未完成。

这套门控的意义是：

- 不让研究路线还没落成时就急着进入写作支撑阶段
- 先把“准备做什么、怎么做、怎么验证”讲清楚

## 5.8 写作支撑材料生成

`writing.py` 的职责已经不是“写论文”，而是生成 `08_writing/writing_packet.md`，也就是论文写作支撑包。

这个支撑包会综合：

- 项目快照
- 检索词与搜索桶
- 核心会话轨迹
- 阅读摘要
- 全量卡片目录
- 聚焦卡片证据
- 文献判断
- 路线收敛
- 代码蓝图
- 当前仍缺失的证据

当前版本的关键规则是：

- 如果代码蓝图未完成，`build_writing_packet()` 会直接拒绝生成
- `writing_packet_status()` 会把这种状态标为 `blocked_by_blueprint`
- `interactive.py` 在这种情况下也不会自动刷新或把旧的 `writing_packet.md` 当成有效证据继续喂给模型

这保证了“支撑材料”一定建立在已经成形的实现蓝图之上。

## 6. 关键文件速查

项目使用时最常看的文件通常有：

- `src/hr_research/cli.py`: CLI 入口
- `src/hr_research/interactive.py`: 交互式流程主调度器
- `src/hr_research/query_builder.py`: 搜索计划生成
- `src/hr_research/papers.py`: 论文卡片、阅读摘要、文献判断
- `src/hr_research/codegen.py`: 代码蓝图
- `src/hr_research/writing.py`: 写作支撑材料
- `configs/default_agent.yaml`: 默认配置
- `projects/<项目名>/project_manifest.json`: 项目主清单
- `projects/<项目名>/09_session/session_log.md`: 完整会话日志

## 7. 当前版本最值得注意的点

- 当前真正可执行的获取链是 arXiv / Springer + MinerU
- 系统的主记忆来自本地文档轨迹，而不是纯聊天
- `writing` 阶段的目标是“生成支撑材料”，不是“直接写论文”
- `prepare-writing` 与 `/write` 都受代码蓝图完成度门控
- 如果你要让下游写作系统拿到更强证据，重点应放在补齐论文卡片质量、文献判断质量和代码蓝图完整度

## 8. 一句话理解

可以把 `HR_research` 理解成一个“把模糊研究想法变成结构化研究证据与实现蓝图”的本地工作流框架，而不是单纯的聊天式论文助手。

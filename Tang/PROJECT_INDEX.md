# PROJECT_INDEX

## 扫描范围

- 扫描目录：`Tang/`
- 当前总文件数：约 270
- 主体项目：`Tang/LLM_RAG_ESSAY/`
- 辅助文件：`Tang/structure.txt`

## 一句话概览

`LLM_RAG_ESSAY` 是一个“检索增强生成 + 大模型写作 + LaTeX 组装”的论文生成项目：先把证据材料、风格样例和实验材料切块建索引，再按提示词生成章节骨架、LaTeX 正文，最后合并进论文模板并输出 PDF。

## Tang 根目录结构

- `Tang/LLM_RAG_ESSAY/`
  - 实际运行项目，包含源码、配置、数据、索引、提示词、输出产物。
- `Tang/structure.txt`
  - 单独的论文结构稿，主题为“异构多无人艇协同任务分配与路径规划”。
  - 这份文件当前不在 `LLM_RAG_ESSAY` 的直接运行链路里。
- `Tang/.gitkeep`
  - 占位文件。

## 主项目结构

### 1. 入口与配置

- `LLM_RAG_ESSAY/src/main.py`
  - 项目主入口。
  - 先执行 `build_index_pipeline()`，再执行 `generate_report_pipeline()`。
- `LLM_RAG_ESSAY/src/settings.py`
  - 统一加载 `configs/config.yaml` 与 `.env`。
  - 强依赖环境变量 `SILICONFLOW_API_KEY`。
  - 决定路径、分块参数、检索参数、模型地址、Embedding 配置和 LLM 参数。
- `LLM_RAG_ESSAY/configs/config.yaml`
  - 关键配置中心。
  - 当前 `skeleton.mode` 为 `from_raw`。
  - Embedding 模型路径写死为本机 HuggingFace 缓存绝对路径，默认 `device: cuda`。
- `LLM_RAG_ESSAY/.env`
  - 本地敏感配置文件。
  - 推测至少包含 `SILICONFLOW_API_KEY`，并可覆盖 `BASE_URL`、`MODEL`。
- `LLM_RAG_ESSAY/requirements.txt`
  - 当前列出 `requests`、`PyYAML`、`python-dotenv`、`tqdm`、`sentence-transformers`、`numpy`。

### 2. 源码目录 `src/`

- `LLM_RAG_ESSAY/src/ingest/load_texts.py`
  - 从原始目录递归读取 `.md` / `.txt`。
- `LLM_RAG_ESSAY/src/ingest/clean.py`
  - 负责基础清洗、裁剪参考文献段。
- `LLM_RAG_ESSAY/src/ingest/chunk.py`
  - 按标题和滑窗切块，产出 `Chunk` 数据结构。
- `LLM_RAG_ESSAY/src/rag/embed.py`
  - 加载 `SentenceTransformer`，做设备选择、FP16、模型缓存。
- `LLM_RAG_ESSAY/src/rag/build_index.py`
  - 为切块文本构建 FAISS 向量索引，并写出 `meta.jsonl`。
- `LLM_RAG_ESSAY/src/rag/retrieve.py`
  - 对已有索引做向量检索。
  - 设计成“索引缺失时直接返回空列表”，便于降级运行。
- `LLM_RAG_ESSAY/src/rag/format_context.py`
  - 把检索结果格式化成可喂给提示词的上下文块。
- `LLM_RAG_ESSAY/src/llm/client.py`
  - SiliconFlow Chat API 客户端，带超时、重试。
- `LLM_RAG_ESSAY/src/llm/generate_report.py`
  - 核心编排文件。
  - 负责数学推导文档生成、章节骨架生成、章节正文生成、术语去重、摘要续写、断点续跑。
- `LLM_RAG_ESSAY/src/__pycache__/`
  - 已存在编译缓存，不是源码。

### 3. 提示词目录 `prompts/`

共 10 个提示词文件，职责分工比较清晰：

- `outline_prompt.txt`
  - 从原始材料生成章节大纲。
- `math_derivation_prompt.txt`
  - 生成数学推导说明文档。
- `skeleton_section_prompt.txt`
  - 生成章节骨架。
- `skeleton_summary_prompt.txt`
  - 生成骨架摘要。
- `skeleton_definition_extract_prompt.txt`
  - 从骨架里提取术语/符号/规则。
- `skeleton_repeat_check_prompt.txt`
  - 对骨架做重复检查。
- `section_prompt.txt`
  - 生成正式 LaTeX 章节正文。
- `summary_prompt.txt`
  - 汇总上一节内容，为后文续写提供上下文。
- `definition_extract_prompt.txt`
  - 从正式章节抽取已定义概念。
- `repeat_check_prompt.txt`
  - 对正式章节做重复检查。

### 4. 数据目录 `data/`

当前共有 178 个文件，主要分三类输入和三类中间产物：

- `data/raw/`
  - 1 个原始证据文件。
  - 当前文件：`raw_extracted_from_mobile_robot_rl_paper.md`
- `data/example/`
  - 7 个风格参考 Markdown。
- `data/experiments/`
  - 1 个实验/建模支撑文件。
- `data/cleaned/`、`data/example_cleaned/`、`data/experiments_cleaned/`
  - 清洗后的中间文本。
- `data/chunks/`、`data/example_chunks/`、`data/experiments_chunks/`
  - 切块后的中间文本。
  - 其中 `example_chunks/` 最多，当前约 152 个文件。

### 5. 索引目录

- `LLM_RAG_ESSAY/index/`
  - 主证据库索引：`faiss.index` + `meta.jsonl`
- `LLM_RAG_ESSAY/style_index/`
  - 风格参考索引。
- `LLM_RAG_ESSAY/experiment_index/`
  - 实验/建模材料索引。

这三套索引共同支撑正文生成时的“事实材料、写作风格、公式/实验信息”三路检索。

### 6. 输出目录 `outputs/`

当前共有 37 个输出文件：

- `outputs/derivations/`
  - 数学推导说明文档。
  - 当前文件：`math_derivation.md`
- `outputs/skeleton_sections/`
  - 章节骨架及摘要。
  - 当前已有 6 个章节 `.md`、6 个摘要 `.txt`、`outline.txt`、`definitions.json`、`writing_skeleton.md`
- `outputs/latex_sections/`
  - 章节级 LaTeX 正文及摘要。
  - 当前已有 6 个 `.tex` 章节、6 个摘要、`definitions.json`、`body.tex`
- `outputs/latex/`
  - 最终合并产物与编译结果。
  - 当前已有 `final_essay_full.tex`、`.pdf`、`.log`、`.aux`、`.out`、`.toc`、`.synctex.gz`

当前已生成的正式章节标题：

1. 研究背景与问题描述
2. 任务场景与问题形式化
3. 基于强化学习的整体方法框架
4. 导航与对抗策略设计
5. 仿真与实体实验分析
6. 结论

### 7. 模板与辅助脚本

- `LLM_RAG_ESSAY/templates/report_template.tex`
  - LaTeX 模板，使用 `$body$` 作为正文占位符。
- `LLM_RAG_ESSAY/scripts/merge_body_into_template.py`
  - 把 `outputs/latex_sections/body.tex` 填进模板，生成 `outputs/latex/final_essay_full.tex`。
  - 该脚本使用了绝对路径，便携性一般。
- `LLM_RAG_ESSAY/.vscode/settings.json`
  - VS Code Python 环境默认走 Conda。

## 实际工作流

### 阶段 A：建索引

`src/main.py` 调 `build_index_pipeline()`：

1. 读取 `data/raw/`，清洗、裁参考文献、切块，建主证据索引。
2. 读取 `data/example/`，切块，建风格索引。
3. 读取 `data/experiments/`，切块，建实验索引。

### 阶段 B：生成数学推导文档

`src/llm/generate_report.py` 会先基于实验材料和补充原始材料生成：

- `outputs/derivations/math_derivation.md`

### 阶段 C：生成章节骨架

根据 `config.yaml` 当前设置：

- 默认模式：`from_raw`
- 若 `data/raw/` 有内容，则从原始材料生成大纲与骨架章节。
- 若 `data/raw/` 为空，则退回 `direct` 逻辑，读取已有结构文件。

骨架阶段产出：

- `outputs/skeleton_sections/outline.txt`
- `outputs/skeleton_sections/sections/*.md`
- `outputs/skeleton_sections/summaries/*.txt`
- `outputs/skeleton_sections/definitions.json`
- `writing_skeleton.md`

### 阶段 D：生成正式 LaTeX 章节

正文生成时每一节会综合使用：

- 主证据索引
- 风格索引
- 实验索引
- 数学推导文档
- 前文摘要
- 已定义术语/符号表

然后输出到：

- `outputs/latex_sections/sections/*.tex`
- `outputs/latex_sections/summaries/*.txt`
- `outputs/latex_sections/definitions.json`
- `outputs/latex_sections/body.tex`

### 阶段 E：模板合并与成稿

- `scripts/merge_body_into_template.py` 把 `body.tex` 合并到 `report_template.tex`
- 最终得到 `outputs/latex/final_essay_full.tex`
- 当前目录里已经有编译后的 `final_essay_full.pdf`

## 关键文件摘要

| 路径 | 作用 | 备注 |
| --- | --- | --- |
| `Tang/structure.txt` | 外部结构稿 | 主题与当前主项目不一致 |
| `LLM_RAG_ESSAY/writing_skeleton.md` | 当前项目骨架快照 | 主题与现有输出一致 |
| `LLM_RAG_ESSAY/configs/config.yaml` | 全局配置 | 当前最关键配置文件 |
| `LLM_RAG_ESSAY/src/main.py` | 项目入口 | 建索引 + 生成正文 |
| `LLM_RAG_ESSAY/src/settings.py` | 配置加载器 | 依赖 `.env` |
| `LLM_RAG_ESSAY/src/llm/generate_report.py` | 核心编排器 | 项目最重要逻辑文件 |
| `LLM_RAG_ESSAY/templates/report_template.tex` | 论文模板 | `$body$` 占位 |
| `LLM_RAG_ESSAY/scripts/merge_body_into_template.py` | 合并脚本 | 含硬编码绝对路径 |
| `LLM_RAG_ESSAY/outputs/latex/final_essay_full.pdf` | 最终 PDF | 已存在 |

## 当前观察到的维护要点

### 1. 主题存在分叉

- `Tang/structure.txt` 的主题是“异构多无人艇协同任务分配与路径规划”。
- `LLM_RAG_ESSAY` 内的原始材料、骨架、章节输出则明显围绕“无地图复杂动态环境中的移动机器人导航与对抗 / 强化学习”。
- 说明 `Tang/structure.txt` 更像外部草稿或另一条写作方向，不是当前主项目的现行骨架。

### 2. 部分中文字符串有编码错位

- 多个 Python 文件中的中文注释、报错信息、打印信息出现乱码。
- 逻辑代码本身可读，但控制台提示和维护体验会受影响。

### 3. 合并脚本存在硬编码路径

- `scripts/merge_body_into_template.py` 写死了 `D:\Smart Manufacturing Competition\Tang\LLM_RAG_ESSAY`
- 这会限制项目迁移到别的机器或路径。

### 4. 依赖声明可能不完整

- 代码直接使用了 `faiss`，但 `requirements.txt` 里没有显式列出 `faiss-cpu` 或 `faiss-gpu`。
- 代码也直接依赖本机已有模型缓存与 CUDA 环境。

### 5. 仓库中包含生成缓存

- `src/__pycache__/` 和 `.pyc` 文件已存在于目录中。
- 这些属于运行缓存，不是核心源码。

### 6. 具备断点续跑能力

- `generate_full_report()` 会优先复用已存在的章节 `.tex` 与摘要文件。
- 对长文生成来说，这个设计很实用。

## 建议把它当知识库时优先看的文件

如果后续要快速接管这个项目，建议优先阅读顺序：

1. `LLM_RAG_ESSAY/configs/config.yaml`
2. `LLM_RAG_ESSAY/src/main.py`
3. `LLM_RAG_ESSAY/src/settings.py`
4. `LLM_RAG_ESSAY/src/llm/generate_report.py`
5. `LLM_RAG_ESSAY/src/rag/build_index.py`
6. `LLM_RAG_ESSAY/src/rag/retrieve.py`
7. `LLM_RAG_ESSAY/writing_skeleton.md`
8. `LLM_RAG_ESSAY/outputs/latex_sections/sections/`
9. `LLM_RAG_ESSAY/templates/report_template.tex`

## 结论

`Tang/` 目录目前更像“一个主项目 + 一个外部结构草稿”。

真正可运行、可继续维护的主体是 `Tang/LLM_RAG_ESSAY/`；它已经具备从材料建库、生成骨架、生成 LaTeX 正文到导出最终论文 PDF 的完整链路，并且目录中已经留有一套现成输出结果可供继续迭代。

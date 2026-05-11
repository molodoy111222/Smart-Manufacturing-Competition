# HR_research

`HR_research` 是一个面向研究选题推进的本地研究工作台。它把一个比较模糊的研究想法，逐步推进成：

- 检索计划
- arXiv / Springer 文献获取结果
- PDF 解析文本
- 论文卡片与阅读摘要
- 基于本地文献的证据判断
- 代码蓝图
- 写作交接包

当前目录中的网页界面使用 Streamlit，研究主逻辑保存在 `src/hr_research/`，项目数据落在 `projects/`。

## 1. 当前版本能做什么

- 通过 Streamlit 页面管理项目、阅读论文、查看蓝图和写作材料
- 通过 CLI 初始化项目和运行交互式研究流程
- 从 arXiv 检索并下载开放 PDF
- 从 Springer 检索元数据，并在可用时获取 PDF 链接
- 调用 MinerU 把 PDF 解析为 markdown
- 基于解析文本生成论文卡片、阅读摘要、文献判断、代码蓝图和写作包

## 2. 目录说明

- `configs/`
  默认配置
- `streamlit_ui/`
  Streamlit 页面入口和页面逻辑
- `src/hr_research/`
  CLI、交互式流程、检索、阅读、蓝图、写作逻辑
- `projects/<project_slug>/`
  每个研究项目的实际工作目录

单个项目目录的核心结构如下：

- `00_intake/`
  规范化后的研究简报
- `01_scoping/`
  范围收敛和交互约束
- `02_search/`
  检索计划和运行脚本
- `03_papers/pdfs/`
  下载得到的 PDF
- `03_papers/metadata/`
  文献元数据、批次记录、下载注册表
- `03_papers/parsed_markdown/`
  MinerU 解析文本
- `04_reading/cards/`
  论文卡片
- `04_reading/reading_digest.md`
  阅读摘要
- `05_synthesis/paper_grounded_assessment.md`
  基于本地文献的证据判断
- `07_code/code_blueprint.md`
  代码蓝图
- `07_code/module_specs/`
  Tang 新版分层蓝图的模块级规格页
- `08_writing/writing_packet.md`
  写作交接包
- `09_session/`
  会话状态和日志

## 3. 环境准备

在项目根目录运行：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
```

如果你已经有自己的环境，安装依赖即可：

```powershell
pip install -r requirements.txt
pip install -e .
```

当前最小依赖是：

- `PyYAML`
- `streamlit`

## 4. 在线模式配置

网页和 CLI 都会优先读取项目根目录下的 `.env`。

如果你使用 DeepSeek 官方兼容接口，推荐这样配置：

```env
HR_LLM_API_KEY=你的真实密钥
HR_LLM_BASE_URL=https://api.deepseek.com
HR_LLM_MODEL=deepseek-chat
HR_LLM_TIMEOUT_S=60
HR_LLM_MAX_RETRIES=3
HR_LLM_RETRY_BACKOFF_S=1.5
```

如果你想使用更强推理模型，可以把模型名改成：

```env
HR_LLM_MODEL=deepseek-reasoner
```

页面顶部会显示当前模式：

- `回答模式：在线`
- `回答模式：离线`

如果你希望 Springer 检索命中更稳定，建议额外设置：

```env
SPRINGER_API_KEY=你的Springer密钥
```

## 5. 网页启动方式

推荐直接启动新的 Streamlit 入口：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
streamlit run .\streamlit_ui\app.py
```

兼容入口也可以继续使用：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
streamlit run .\streamlit_app.py
```

如果系统找不到 `streamlit`，可以改成：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
python -m streamlit run .\streamlit_ui\app.py
```

默认访问地址：

```text
http://localhost:8501
```

Streamlit 默认使用当前 `Miao\HR_research` 作为后端；如果需要临时查看 Tang 版本，可以设置 `HR_STREAMLIT_BACKEND_ROOT` 指向对应目录。

## 6. CLI 启动方式

### 6.1 初始化项目

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
$env:PYTHONPATH="src"
python -m hr_research.cli init-project --brief .\your_brief.md --root .
```

### 6.2 启动交互式研究流程

从新的 brief 启动：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --brief .\your_brief.md --root . --fresh
```

继续已有项目：

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --project .\projects\your-project --root .
```

### 6.3 单独生成写作包

```powershell
cd "C:\Code\Smart-Manufacturing-Competition\Miao\HR_research"
$env:PYTHONPATH="src"
python -m hr_research.cli prepare-writing --project .\projects\your-project --root .
```

## 7. 整条运行链路

这是当前版本最推荐的完整使用顺序。

### 第一步：准备 brief

最少建议写清这些内容：

- `Project Name`
- `Domain`
- `Problem Statement`
- `Initial Idea`
- `Writing Goal`
- 正向关键词
- 候选方法

### 第二步：创建项目

网页方式：

- 打开 `研究工作台`
- 在左侧新建项目区域上传或粘贴研究简报
- 点击“根据研究简报创建项目”

CLI 方式：

```powershell
python -m hr_research.cli init-project --brief .\your_brief.md --root .
```

创建后会生成：

- `project_manifest.json`
- `02_search/search_queries.md`
- `02_search/runtime/run_literature_pipeline.py`
- `03_papers/runtime/run_mineru_pipeline.py`

### 第三步：运行文献获取

网页中点击检索按钮，或在交互式 CLI 里运行：

```text
/run_retrieve
```

兼容旧命令：

```text
/run_ieee
```

当前版本真实执行的是：

- arXiv 检索与 PDF 下载
- Springer 检索与元数据汇总

检索完成后会产出：

- `03_papers/metadata/literature_metadata.csv`
- `03_papers/metadata/latest_literature_batch.json`
- `03_papers/metadata/paper_download_registry.json`
- `03_papers/pdfs/`

### 第四步：运行 PDF 解析

如果已经有 PDF，下一步是运行 MinerU：

```text
/run_mineru
```

解析后文本会落到：

- `03_papers/parsed_markdown/`

### 第五步：生成论文卡片与阅读摘要

```text
/summarize
```

这一步会：

- 扫描 `parsed_markdown/`
- 生成或补齐 `04_reading/cards/*.md`
- 生成 `04_reading/reading_digest.md`

### 第六步：生成基于本地文献的判断

```text
/assess
```

会生成：

- `05_synthesis/paper_grounded_assessment.md`

### 第七步：冻结代码蓝图

```text
/codegen
```

会生成：

- `07_code/code_blueprint.md`
- `07_code/decision_log.md`
- `07_code/module_specs/*.md`
- `07_code/blueprint_sync_checklist.md`

只有蓝图足够完整时，写作包才允许继续生成。

### 第八步：生成写作交接包

```text
/write
```

会生成：

- `08_writing/writing_packet.md`

## 8. 交互式命令清单

进入交互式会话后，常用命令如下：

- `/help`
  查看帮助
- `/status`
  查看当前阶段与本地产物状态
- `/run_retrieve`
  运行 arXiv / Springer 检索桥接
- `/run_ieee`
  与 `/run_retrieve` 等价的兼容别名
- `/run_mineru`
  运行 PDF 解析桥接
- `/summarize`
  生成论文卡片和阅读摘要
- `/assess`
  重建文献证据判断
- `/codegen`
  重建结构化代码蓝图
- `/write`
  在蓝图就绪后刷新写作交接包
- `/next`
  手动推进下一阶段
- `/exit`
  退出交互会话

## 9. 页面使用建议

Streamlit 页面建议按下面顺序使用：

1. `对话工作台`
   新建项目、推进阶段、触发关键动作
2. `论文阅读台`
   左侧选择论文卡片，右侧查看摘要、卡片全文和解析文本
3. `蓝图总览`
   查看评估、路线、代码蓝图与写作包
4. `项目管理`
   查看配置、目录状态和项目元数据

## 10. 我这边实际跑通过的链路

这套 README 对应的链路已经做过一次完整 smoke test，结果如下：

- 新项目创建成功
- 默认检索源确认是 `arxiv + springer`
- `run_literature_pipeline.py` 成功运行
- 实际生成了 `literature_metadata.csv` 与 `latest_literature_batch.json`
- 实际下载到了 arXiv PDF
- 在样例项目副本上成功跑通：
  - `summarize_parsed_papers`
  - `build_paper_grounded_assessment`
  - `build_code_blueprint`
  - `build_writing_packet`
- Streamlit 页面启动成功

## 11. 常见问题

### 11.1 为什么是离线模式

通常是 `.env` 没有生效，或者缺少下面 3 个字段：

- `HR_LLM_API_KEY`
- `HR_LLM_BASE_URL`
- `HR_LLM_MODEL`

### 11.2 为什么 Springer 没有抓到结果

当前实现优先保证结果质量，HTML fallback 默认关闭。如果想提升 Springer 命中率，建议配置：

```env
SPRINGER_API_KEY=你的Springer密钥
```

### 11.3 为什么 `/write` 报错

因为写作包受代码蓝图门控。先确认：

- `07_code/code_blueprint.md` 已生成
- 关键章节完整

如果蓝图不完整，先运行：

```text
/codegen
```

### 11.4 为什么有 PDF 但没有解析文本

说明你已经完成检索下载，但还没跑 MinerU。执行：

```text
/run_mineru
```

### 11.5 为什么有解析文本但没有卡片

执行：

```text
/summarize
```

## 12. 一句话理解

可以把 `HR_research` 理解成一个“把研究想法沉淀为检索、证据、蓝图和写作输入材料”的本地研究工作台，而不是单纯的聊天机器人。

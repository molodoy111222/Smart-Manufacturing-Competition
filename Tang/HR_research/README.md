# HR_research

`HR_research` 是一个独立于 `LLM_RAG_ESSAY` 的研究助手框架，用来把“一个很粗的研究想法”逐步推进到：

- 检索关键词
- IEEE 论文下载
- MinerU 解析
- 论文卡片与阅读总结
- 基于本地论文的方案判断
- 代码蓝图
- 写作交接包

它不会直接改你的论文写作流水线，而是为后续写作准备更扎实的上游研究材料。

## 1. 目录作用

当前框架的核心目录如下：

- `configs/`: 默认配置和外部脚本路径
- `examples/`: 可直接测试的 `brief`
- `templates/`: 研究输入模板
- `src/hr_research/`: CLI、交互逻辑、论文阅读与桥接代码
- `projects/<project_slug>/`: 每个研究项目的实际工作目录

项目目录下常见子目录：

- `01_scoping/`: 研究边界和范围收敛
- `02_search/`: 搜索计划、查询语句、IEEE 运行配置
- `03_papers/pdfs/`: 下载下来的 PDF
- `03_papers/parsed_markdown/`: MinerU 解析出的正文文本
- `04_reading/cards/`: 逐篇论文卡片
- `04_reading/reading_digest.md`: 阅读摘要
- `05_synthesis/paper_grounded_assessment.md`: 基于本地论文的判断
- `07_code/code_blueprint.md`: 初步代码蓝图
- `08_writing/writing_packet.md`: 写作交接包
- `09_session/session_log.md`: 终端多轮交互日志

## 2. 前置准备

### 2.1 Python 环境

先进入 `HR_research` 目录，并激活你现有的环境：

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
```

如果你用的是 `cmd`：

```cmd
cd /d "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
```

### 2.2 LLM 配置

框架会按下面顺序找模型配置：

1. `HR_research\.env`
2. `Tang\LLM_RAG_ESSAY\.env`
3. 当前终端环境变量

兼容的关键字段：

- `HR_LLM_API_KEY`
- `HR_LLM_BASE_URL`
- `HR_LLM_MODEL`

也兼容你现有的 SiliconFlow 变量：

- `SILICONFLOW_API_KEY`
- `BASE_URL`
- `MODEL`

`.env.example` 在：

- [`.env.example`](d:\Smart Manufacturing Competition\Tang\HR_research\.env.example)

### 2.3 外部脚本

当前可实际运行的桥接只有两段：

- `IEEE` 下载桥接
- `MinerU` 解析桥接

默认指向这些外部脚本：

- `D:\Smart Manufacturing Competition\Yu\DownloadPDF\ieee_pipeline.py`
- `D:\Smart Manufacturing Competition\Yu\DownloadPDF\config_ieee.py`
- `D:\Smart Manufacturing Competition\Yu\DownloadPDF\mineru_convert.py`

配置文件在：

- [`configs/default_agent.yaml`](d:\Smart Manufacturing Competition\Tang\HR_research\configs\default_agent.yaml)

## 3. 最常用启动方式

### 3.1 从已有 `brief` 新开一个项目

这是最推荐的启动方式。

PowerShell：

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --brief .\examples\fault_style_transfer_brief_zh.md --root . --fresh
```

`cmd`：

```cmd
chcp 65001
cd /d "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
set PYTHONPATH=src
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set HR_INTERACTIVE_MAX_TOKENS=8000
set HR_INTERACTIVE_CONTINUE_MAX_TOKENS=12000
python -m hr_research.cli interactive --brief .\examples\fault_style_transfer_brief_zh.md --root . --fresh
```

说明：

- `--brief`：从一个研究输入文件创建或初始化项目
- `--fresh`：从头重新开始会话阶段
- 如果 `project_name` 与旧项目相同，会继续写到同一个项目目录里，但会重置会话阶段和搜索计划

### 3.2 继续已有项目

PowerShell：

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --project .\projects\fault-style-transfer-research --root .
```

`cmd`：

```cmd
chcp 65001
cd /d "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
set PYTHONPATH=src
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set HR_INTERACTIVE_MAX_TOKENS=8000
set HR_INTERACTIVE_CONTINUE_MAX_TOKENS=12000
python -m hr_research.cli interactive --project .\projects\fault-style-transfer-research --root .
```
python -m hr_research.cli interactive --project .\projects\rl_in_roboarm_research --root .

如果你想在同一个项目目录里从头重走流程，就加上 `--fresh`。

## 4. 启动后会发生什么

推荐的完整流程是：

1. 你提供初始研究方向或 `brief`
2. 模型先生成更适合 IEEE 的检索词
3. 终端里继续问你几轮问题，用来收紧搜索边界
4. 进入 IEEE 下载子流程
5. 下载的 PDF 落到 `03_papers/pdfs/`
6. 进入 MinerU 解析
7. 解析文本落到 `03_papers/parsed_markdown/`
8. 进入论文阅读总结
9. 生成 `04_reading/cards/`、`reading_digest.md`
10. 生成 `paper_grounded_assessment.md`
11. 再继续推进到 `code_blueprint.md` 和 `writing_packet.md`

现在的阅读阶段已经不是只读摘要了，而是：

- 优先读取 `Abstract -> Conclusion` 的正文主体
- 自动剔除 `Acknowledgments / References / Appendix`
- 短论文直接全文主体送给模型
- 长论文自动分块，再汇总成最终卡片

## 5. 终端里常用命令

进入交互后，你可以直接回答问题，也可以用这些命令：

- `/help`: 查看命令
- `/status`: 查看当前阶段、PDF 数、解析文件数、卡片数
- `/run_ieee`: 手动启动 IEEE 下载桥接
- `/run_mineru`: 手动启动 MinerU 解析桥接
- `/summarize`: 对 MinerU 解析结果生成论文卡片与阅读摘要
- `/write`: 生成写作交接包
- `/next`: 强制进入下一阶段
- `/exit`: 退出交互

## 6. 推荐使用节奏

### 6.1 第一次启动

1. 用 `--brief ... --fresh` 启动
2. 先回答 2 到 3 轮问题，把研究范围和检索方向收紧
3. 当终端提示是否开始 IEEE 下载时，输入 `yes`
4. 浏览器弹出后，先完成 IEEE 登录
5. 回到终端，按一次 `Enter`
6. IEEE 下载结束后，如果进入阅读阶段并提示存在 PDF 但还没有解析文本，输入 `yes`
7. 这会触发 MinerU；MinerU 成功后，如果检测到解析文本，系统会自动继续阅读总结

### 6.2 如果已经有 PDF 但还没解析

进入项目后：

```text
/status
/run_mineru
```

### 6.3 如果已经有解析文本，想重新生成卡片

进入项目后：

```text
/summarize
```

`/summarize` 现在会先清掉旧卡片，再用最新阅读逻辑重建。

## 7. 重要文件怎么看

### 7.1 PDF 下载位置

- [`03_papers/pdfs`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\03_papers\pdfs)

### 7.2 MinerU 解析文本位置

- [`03_papers/parsed_markdown`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\03_papers\parsed_markdown)

### 7.3 阅读卡片位置

- [`04_reading/cards`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\04_reading\cards)

### 7.4 阅读摘要

- [`04_reading/reading_digest.md`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\04_reading\reading_digest.md)

### 7.5 基于论文的整体判断

- [`05_synthesis/paper_grounded_assessment.md`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\05_synthesis\paper_grounded_assessment.md)

### 7.6 代码蓝图

- [`07_code/code_blueprint.md`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\07_code\code_blueprint.md)

### 7.7 写作交接包

- [`08_writing/writing_packet.md`](d:\Smart Manufacturing Competition\Tang\HR_research\projects\fault-style-transfer-research\08_writing\writing_packet.md)

## 8. 你现在最常用的两条命令

### 8.1 继续当前项目

PowerShell：

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
$env:PYTHONPATH="src"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
python -m hr_research.cli interactive --project .\projects\fault-style-transfer-research --root .
```

### 8.2 重新生成论文卡片

启动进入后输入：

```text
/summarize
```

## 9. 常见问题

### 9.1 为什么终端乱码或报编码错误

如果你在 `cmd` 中运行，先执行：

```cmd
chcp 65001
```

并设置：

```cmd
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
```

### 9.2 为什么登录 IEEE 后没反应

现在 IEEE 子流程会在浏览器打开后等你手动完成登录。登录成功后，要回到终端按一次 `Enter`，它才继续检索。

### 9.3 为什么说已经有 PDF，但没有解析文本

说明 `03_papers/pdfs/` 里已有文件，但 `03_papers/parsed_markdown/` 里还没有 MinerU 输出。这时进入交互后输入：

```text
/run_mineru
```

或者在阅读阶段直接回复：

```text
yes
```

### 9.4 为什么卡片内容还是不够强

卡片质量依赖两件事：

1. PDF 本身是否真的和你的研究方向相关
2. 当前项目的 `brief` 和搜索计划是否足够准确

如果项目是从早期旧状态恢复出来的，`project_manifest.json` 里的 `brief` 可能仍然偏泛，建议重新用更准确的 `brief` 启动一轮。

## 10. 其他 CLI 命令

### 10.1 只初始化项目，不进入交互

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
$env:PYTHONPATH="src"
python -m hr_research.cli init-project --brief .\examples\fault_style_transfer_brief_zh.md --root .
```

### 10.2 只生成写作交接包

```powershell
cd "d:\Smart Manufacturing Competition\Tang\HR_research"
conda activate llm_rag
$env:PYTHONPATH="src"
python -m hr_research.cli prepare-writing --project .\projects\fault-style-transfer-research
```

## 11. 边界说明

`HR_research` 负责的是：

- 研究想法探索
- 文献检索与阅读
- 方案收敛
- 代码蓝图
- 写作前置材料

`LLM_RAG_ESSAY` 仍然是你后续论文写作的下游流程。

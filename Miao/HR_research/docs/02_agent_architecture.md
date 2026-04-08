# HR_research 智能体架构

## 1. 目标

目标不是做一个只会回答问题的聊天机器人，而是做一个"研究推进器"：

- 从极初步想法出发
- 自动生成检索计划
- 准备论文下载与解析工位
- 把论文压缩为结构化卡片
- 通过几轮人机协作收敛出代码思路
- 最后生成面向写作流程的交接包

## 2. 状态机而不是单轮问答

建议的状态如下：

1. `intake`
2. `scope_locked`
3. `search_planned`
4. `papers_acquired`
5. `papers_parsed`
6. `reading_cards_ready`
7. `idea_refined`
8. `code_blueprint_ready`
9. `writing_packet_ready`

每个状态都应该对应文件产物，而不是只存在聊天上下文中。

## 3. 建议的多代理分工

即使后面不拆成多个子代理，也应该按这些职责设计：

### A. Orchestrator

负责：

- 维护项目状态
- 判断当前缺什么材料
- 决定进入哪个阶段

### B. Search Planner

负责：

- 从 `research brief` 提炼关键词桶
- 生成 IEEE / arXiv / Semantic Scholar 检索式
- 设定年份范围和初筛规则

### C. Acquisition Agent

负责：

- 下载论文元数据
- 下载 PDF
- 调用 PDF 解析工具

这里可以参考：

- `ieee_pipeline.py`
- `config_ieee.py`
- `mineru_convert.py`

### D. Reading Agent

负责：

- 生成 paper note card
- 提炼问题、方法、实验、缺点
- 标记"对我们有什么用"

### E. Synthesis Agent

负责：

- 做方法谱系
- 做 gap map
- 做争议点整理
- 把很多论文压缩成 2 到 3 条可行方向

### F. Code Architect

负责：

- 将方向转成 MVP 代码方案
- 拆模块
- 给出训练、评测和实验路径

### G. Writing Handoff Agent

负责：

- 输出可直接交给写作流水线的材料包
- 明确论文主线、贡献点和实验支撑

## 4. 人在回路中的三个关键决策点

不需要人一直盯着，但需要在人机协作中保留三个关键确认点：

1. 搜索方向是否正确
2. 哪条研究路线值得继续
3. 代码蓝图是否接受

除此之外，智能体都应该尽量自动推进。

## 5. 文档驱动的项目目录

每个研究项目建议至少有这些目录：

- `00_intake/`
- `01_scoping/`
- `02_search/`
- `03_papers/`
- `04_reading/`
- `05_synthesis/`
- `06_ideation/`
- `07_code/`
- `08_writing/`

每层都应该有固定文件格式，便于下一层直接复用。

## 6. 与 LLM_RAG_ESSAY 的关系

`LLM_RAG_ESSAY` 更适合"已经有较清楚写作材料之后"的论文生成。

`HR_research` 负责的是前面的研究探索链路：

- 想法收集
- 文献检索
- 论文阅读
- 观点整理
- 方案收敛
- 代码蓝图

二者的衔接点应该是 `writing packet`，而不是直接共享整条流水线。


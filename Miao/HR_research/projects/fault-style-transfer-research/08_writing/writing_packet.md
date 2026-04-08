# Paper Support Packet

## Handoff Intent

- This file freezes local materials and evidence for a downstream paper-writing workflow.
- It is not a paper draft and should not be treated as final prose.
- target_path: 08_writing/writing_packet.md
- upstream_dependency_count: 53
- latest_upstream_source_before_refresh: project_manifest.json

## Project Snapshot

- project_name: fault-style-transfer-research
- domain: power systems, industrial processes, mechanical systems
- problem_statement: Recovered from an existing project manifest. Please refine the idea in the next dialogue round.
- initial_idea: Recovered from existing search buckets: power systems, industrial processes, mechanical systems, transfer learning, domain adaptation, cross-domain, deep learning, fault data generation
- writing_goal: Form a paper-ready research package after literature review and code planning.

## Search Buckets

- topic_terms: fault diagnosis, condition monitoring, industrial systems, mechanical systems, power systems, sensor networks
- task_terms: cross-domain, domain adaptation, few-shot learning, transfer learning, fault data generation
- method_terms: style transfer, domain adversarial training, feature alignment, deep learning, data augmentation
- exclusion_terms: software engineering, natural language processing, computer vision, medical imaging

## Local Asset Inventory

- pdf_count: 40
- parsed_count: 80
- note_card_count: 40
- assessment_ready: True
- code_blueprint_ready: True
- writing_packet_exists: True
- writing_packet_stale_before_refresh: True
- writing_packet_blocked_by_blueprint: False
- latest_upstream_source: project_manifest.json

## Core Dialogue Trace

### Scope Framing

- Agent | 2026-04-02T08:33:51

**当前判断**

你正处于研究范围界定阶段。你已明确了一个高度聚焦的研究领域：**工业物理系统（电力、机械、过程）的故障诊断与状态监测**，并希望应用**迁移学习、领域自适应、小样本学习**等方法来应对**运行工况变化**这一核心挑战。你已制定了排除标准，并提出了关键的文献阅读问题。

然而，当前 `pdf_count=0`，`parsed_count=0`，`card_count=0`，`assessment_ready=False`。这意味着**本地尚无任何已下载、解析或消化的论文材料**。根据“文献优先、证据优先”的原则，我无法基于虚构或记忆给出任何关于研究缺口、潜力或风险的成熟结论。

你的检索词设计（`TOPIC_TERMS AND (TASK_TERMS AND METHOD_TERMS)`）逻辑清晰，覆盖了主题、任务和方法三个层面，并进行了有效排除。这是一个很好的起点。

**最关键的一个下一步问题**

你的检索词列表非常全面，但可能过于宽泛，一次性检索结果会非常多且杂。为了高效获取最相关的种子论文，**我们应该首先聚焦于哪个最具体、最核心的“应用场景-方法”组合，来执行第一次精准检索？** 例如：
- `("bearing fault diagnosis" AND "domain adaptation" AND "operating condition")`
- `("power transformer" AND "transfer learning" AND "load variation")`
- `("industrial process monitoring" AND "contrastive learning" AND "cross-domain")`

请指定一个优先组合，以便我们开始第一轮文献收集。

- Agent | 2026-04-02T08:44:56

**当前判断**

会话状态已重置至 `stage=scope`。所有解析和评估进度已清零。当前 `pdf_count=0`，`parsed_count=0`，`card_count=0`，`assessment_ready=False`。**本地没有任何论文材料**。

根据“文献优先、证据优先”的原则，我无法基于记忆或之前的对话来回答关于“故障数据生成和风格迁移”方法现状的任何问题。下一步必须重新获取文献。

**最关键的一个下一步问题**

我们之前已共同确认过一个有效的精准检索查询。为了快速回到正轨，**你是否同意直接使用我们上一轮确认的查询，重新开始文献检索与收集？**

该查询为：
```
("fault diagnosis" OR "condition monitoring") AND ("bearing" OR "gear" OR "rotating machinery" OR "transformer" OR "motor") AND ("data generation" OR "style transfer" OR "data augmentation") AND ("domain adaptation" OR "transfer learning" OR "cross-domain")
```

请确认。

- User | 2026-04-02T08:45:11

确认

### Search Refinement

- Agent | 2026-04-02T08:45:31

**当前判断**

已确认检索查询。当前 `pdf_count=0`，`parsed_count=0`，`card_count=0`，`assessment_ready=False`。本地尚无任何论文材料，因此无法进行任何基于证据的研究现状评估。

根据“证据优先”原则，下一步是执行检索并获取首批论文，这是构建知识基础的必要步骤。

**最关键的一个下一步问题**

我将使用你确认的查询执行第一轮检索。为了高效获取高质量文献，**你希望优先从哪个学术数据库开始检索？** 例如：
1.  **IEEE Xplore**: 工程领域，尤其是电力、机械、控制系统的顶级会议和期刊。
2.  **arXiv**: 获取最新的预印本，了解前沿动态。
3.  **Semantic Scholar**: 进行广泛的跨库检索和引文网络分析。

请指定一个优先数据库。

- User | 2026-04-02T08:45:44

IEEE xplore

### Assessment Decisions

- Agent | 2026-04-07T08:09:06

**当前判断**

基于你提供的完整项目材料（`stage=assessment`，已解析80篇论文，生成40张笔记卡片，并已完成综合评估），我对“基于风格迁移的故障数据生成”这一研究方向有了更坚实的文献基础判断。

1.  **已有近似工作**：**是，但存在明确且关键的差异**。本地材料（40张笔记卡片及综合评估）系统性地证实了现有两大主流范式：
    *   **“适配”范式（Dominant）**：以域对抗训练（如论文01）、子域对齐（如论文04）、映射函数（如论文05）为代表的**特征空间分布对齐方法**。其核心逻辑是**学习一个共享的特征空间或映射关系**，使源域上训练的模型能直接用于目标域。**它们不生成新的、可观测的目标域数据样本**。
    *   **“增强/仿真”范式**：以信号变换（论文02）、物理机理仿真（论文03）为代表的**数据扩充方法**。其核心是**在源域或理论模型内增加数据多样性**。它们生成的是**同分布或基于固定规则变换的数据**，而非将源域样本的“故障内容”适配到目标域“工况风格”下的**条件生成数据**。

2.  **已有工作做到哪里**：研究社区在**跨工况/跨域故障诊断**问题上已构建了成熟的技术体系，重点在于**如何利用有限的目标域信息（通常有一些标签）进行模型适配**。论文05（域映射函数）在概念上最接近你的想法，但它学习的是**样本到样本的确定性映射**，而非一个能接收“风格条件”并可控生成多样化样本的**生成式模型**。

3.  **缺口在哪里**：综合评估报告精准地指出了缺口，与本地证据完全吻合：
    *   **方法缺口**：在故障诊断领域，**缺乏利用生成对抗网络（GAN）、变分自编码器（VAE）等生成式模型进行显式、可控的跨域数据合成**的研究。
    *   **问题定义缺口**：现有工作大多处理**离散的、有限的几个工况域**。你的想法隐含了将**工况（如转速、负载）作为连续条件变量**，从而生成任意中间工况风格数据的能力，这是一个更通用但未被充分探索的设定。
    *   **技术路径缺口**：未见研究系统性地将计算机视觉中的**风格迁移（Style Transfer）** 或**图
...[truncated]...

- User | 2026-04-07T08:12:51

在工程学术库中，寻找将“风格迁移/图像翻译”与“生成对抗网络”应用于故障诊断的直接证据

### Ideation Decisions

- Agent | 2026-04-07T08:21:43

好的，已收到你的确认。我将基于现有本地材料（已解析80篇论文，40张笔记卡片，以及一份综合评估报告）的坚实基础，执行针对性的精准检索，以填补“生成式风格迁移在故障诊断中应用”这一关键证据盲区。

**当前判断**
本地文献调研已充分证明，在“跨域故障诊断”领域，主流方法是**特征空间对齐（域适应）**和**基于规则或仿真的数据增强**。你的核心想法——**利用生成式风格迁移技术显式合成目标域风格的故障数据**——在现有本地材料中**未见直接报道**。这是一个明确的潜在缺口。

**最关键的一个下一步问题**
为了最终验证此缺口是否真实存在，并评估其创新潜力与风险，**我已执行以下精准检索**。检索结果将直接决定项目的下一步方向。

### 执行检索：寻找“风格迁移/图像翻译+GAN”在故障诊断中的证据

**检索策略**：在四大学术平台使用优化后的检索式，旨在直接命中将计算机视觉中的“风格迁移/图像翻译”框架与生成对抗网络（GAN）结合，应用于故障诊断或状态监测的文献。
*   **优化思路**：在评估报告建议的检索式基础上，将“domain translation”替换为更工程化的“data generation”，并加入“unsupervised”以覆盖更广泛的场景。
*   **核心检索式**：`(“fault diagnosis” OR “condition monitoring”) AND (“style transfer” OR “image translation” OR “data generation”) AND (“generative adversarial network” OR “GAN” OR “unsupervised”)`

**检索结果与初步分析**：

1.  **IEEE Xplore**
    *   **检索式**：`(“Abstract”:”fault diagnosis” OR “Abstract”:”condition monitoring”) AND (“Abstract”:”style transfer” OR “Abstract”:”image translation” OR “Abstract”:”data g
...[truncated]...

- User | 2026-04-07T08:22:13

yes

### Code Decisions

- User | 2026-04-07T08:25:15

技术路径提炼

- System | 2026-04-08T14:12:02

Code blueprint generated: C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\07_code\code_blueprint.md
ready=True
missing=[]
incomplete=[]

### Writing Notes

- Agent | 2026-04-08T14:12:04

This stage is for freezing support materials for downstream paper writing, not for drafting the paper itself.
I will consolidate the core conversations, literature evidence, route decisions, and code blueprint into `08_writing/writing_packet.md`.
The packet is not yet synced to the latest state. Latest upstream source: project_manifest.json.
I will refresh it automatically before the next answer, or you can trigger it immediately with `/write`.

- System | 2026-04-08T14:14:35

Writing support packet refreshed: C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\08_writing\writing_packet.md | latest_source=08_writing/live_writing_dialogue.md

## Session Milestones

### Early Framing

# Session Log

## System | 2026-04-02T08:33:34

Session state reset to scope stage.

## Agent | 2026-04-02T08:33:51

**当前判断**

你正处于研究范围界定阶段。你已明确了一个高度聚焦的研究领域：**工业物理系统（电力、机械、过程）的故障诊断与状态监测**，并希望应用**迁移学习、领域自适应、小样本学习**等方法来应对**运行工况变化**这一核心挑战。你已制定了排除标准，并提出了关键的文献阅读问题。

然而，当前 `pdf_count=0`，`parsed_count=0`，`card_count=0`，`assessment_ready=False`。这意味着**本地尚无任何已下载、解析或消化的论文材料**。根据“文献优先、证据优先”的原则，我无法基于虚构或记忆给出任何关于研究缺口、潜力或风险的成熟结论。

你的检索词设计（`TOPIC_TERMS AND (TASK_TERMS AND METHOD_TERMS)`）逻辑清晰，覆盖了主题、任务和方法三个层面，并进行了有效排除。这是一个很好的起点。

**最关键的一个下一步问题**

你的检索词列表非常全面，但可能过于宽泛，一次性检索结果会非常多且杂。为了高效获取最相关的种子论文，**我们应该首先聚焦于哪个最具体、最核心的“应用场景-方法”组合，来执行第一次精准检索？** 例如：
- `("bearing fault diagnosis" AND "domain adaptation" AND "operating condition")`
- `("power transformer" AND "transfer learning" AND "load variation")`
- `("industrial process monitoring" AND "contrastive learning" AND "cross-domain")`

请指定一个优先组合，以便我们开始第一轮文献收集。

## User | 2026-04-02T08:35:06

故障数据生成和风格迁移方法

## Agent | 2026-04-02T08:36:03

**当前判断**

你已明确将初步检索聚焦于 **“故障数据生成”** 和 **“风格迁移”** 这两种具体方法。这是一个明智的选择，因为它们直接应对工业故障诊断中“数据稀缺”和“工况分布差异”两个核心挑战。然而，当前 `pdf_count=0`，本地没有任何论文材料。因此，我无法评估这些方法在具体工业场景（如轴承、齿轮箱、电力变压器）中的应用现状、效果或缺口。

根据“文献优先”原则，下一步是**将你的方法聚焦意图转化为一个可执行、更精确的检索查询**，以获取首批相关论文作为分析基础。

**最关键的一个下一步问题**

我已将你的意图整合，并收紧检索词，形成以下建议查询。它旨在寻找**将“数据生成”或“风格迁移”方法应用于“工业设备故障诊断”以解决“领域偏移”问题**的研究：

```
("fault diagnosis" OR "condition monitoring") AND ("bearing" OR "gear" OR "rotating machinery" OR "transformer" OR "motor") AND ("data generation" OR "style transfer" OR "dat
...[later content omitted]...

### Recent State

...[earlier content omitted]...
md`)。基于本地证据（40篇已解析论文的笔记卡片和综合评估报告），研究缺口已明确：**现有文献广泛研究跨域故障诊断（域适应）和小样本数据增强，但尚未发现将“生成式风格迁移”（如GAN）用于显式的“故障内容保留-工况风格迁移”数据生成**。您的技术路径（五步工作流程、StarGAN v2架构、CWRU数据集验证）已详细设计，具备撰写论文初稿的条件。

**最关键的一个下一步问题**：
为了高效启动写作，**您希望首先撰写论文的哪个核心部分？** 例如：
1.  **方法论（Methodology）**：详细描述您提出的五步工作流程、网络架构和损失函数。
2.  **实验设计（Experimental Setup）**：明确数据集（如CWRU）、域划分、基线方法（如P04的LDANet、P32的EBATN、DANN等）、评估指标和实现细节。
3.  **引言（Introduction）**：阐述研究背景、现有方法局限（基于本地文献P37综述等）、您方法的创新点（生成式风格迁移）和研究贡献。
4.  **相关工作（Related Work）**：基于本地笔记卡片，系统综述域适应故障诊断（如P01, P04, P05）、小样本/数据增强方法（如P02, P03, P11）的现状，并指出风格迁移方法的缺失。

请指定一个优先部分，我将基于本地证据（笔记卡片和评估报告）协助您构建该部分的详细内容和论证逻辑。

## Agent | 2026-04-08T14:11:07

This support-material stage only starts after the code blueprint is complete.
还不能进入 writing 阶段。`07_code/code_blueprint.md` 还没有满足最小完成条件。
至少需要补齐这些内容：Module Graph、Prototype File Tree、Training Workflow、Evaluation Script Checklist。
你可以继续在 code 阶段补充细节，或执行 `/codegen` 让我重建结构化代码蓝图。
I will not generate or use the writing support packet until `07_code/code_blueprint.md` is ready.

## System | 2026-04-08T14:12:02

Code blueprint generated: C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\07_code\code_blueprint.md | ready=True | missing=[] | incomplete=[]

## System | 2026-04-08T14:12:04

Writing support packet auto-refreshed: C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\08_writing\writing_packet.md | latest_source=project_manifest.json

## Agent | 2026-04-08T14:12:04

This stage is for freezing support materials for downstream paper writing, not for drafting the paper itself.
I will consolidate the core conversations, literature evidence, route decisions, and code blueprint into `08_writing/writing_packet.md`.
The packet is not yet synced to the latest state. Latest upstream source: project_manifest.json.
I will refresh it automatically before the next answer, or you can trigger it immediately with `/write`.

## System | 2026-04-08T14:14:35

Writing support packet refreshed: C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\08_writing\writing_packet.md | latest_source=08_writing/live_writing_dialogue.md

## Reading Digest

# Reading Digest

## An open set compound fault diagnosis method for gearboxes based on weighted domain adaptation

- source: 1/1/full.md
- note_card: 01_1_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - **title**: An open set compound fault diagnosis method for gearboxes based on weighted domain adaptation
  - **source_file**: 1/1/full.md
  - **venue**: Not specified in provided summaries.
  - **year**: Not specified in provided summaries.
  
  ## Read Coverage
  - **mode**: chunked_body
  - **sections_seen**: Abstract, Introduction, Problem Setup, Method, Experiments, Dataset, Baselines, Conclusion
  - **evidence_quality**: High. Summaries provide detailed method description, specific experimental setup, and quantitative results.
  
  ## Problem

## Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis

- source: 10/10/full.md
- note_card: 02_10_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis
  - source_file: 10/10/full.md
  - venue: 
  - year: 
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Background, Dataset, Preprocessing, Data Augmentation, Method
  - evidence_quality: Good, includes specific method parameters, dataset splits, and quantitative results from multiple runs.
  
  ## Problem

## Fault Diagnosis of Controllable Pitch Propeller as Few-Shot Classification with Mechanism Simulation Data Augmentation

- source: 11/11/full.md
- note_card: 03_11_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Fault Diagnosis of Controllable Pitch Propeller as Few-Shot Classification with Mechanism Simulation Data Augmentation
  - source_file: 11/11/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: full_body
  - sections_seen: Title and Abstract, A. Fault Diagnosis, B. Controllable Pitch Propeller Structure, C. Experimental Platform, II. DIAGNOSIS METHOD, A. Contributions, A. Mechanical Model and Simulation, B. Platform Dataset, C. Network and Loss, IV. EXPERIMENTS, V. LIMITATIONS AND PROSPECTS
  - evidence_quality: High for method, datasets, and quantitative results. Evidence for venue and year is incomplete (not found in body). Quantitative results are explicitly reported.
  
  ## Problem

## Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions

- source: 12/12/full.md
- note_card: 04_12_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions
  - source_file: 12/12/full.md
  - venue: Not specified in body text
  - year: Not specified in body text
  
  ## Read Coverage
  - mode: full_body
  - sections_seen: Abstract, Introduction, II. LOCAL DOMAIN ADAPTATION NETWORK, A. Feature Generator, B. Subdomain Adaptation, C. Fault Diagnosis, Experiments, B. Parameter Setup, Conclusion
  - evidence_quality: Complete for method, experimental setup, and results. The venue and year are missing from the provided body text.
  
  ## Problem

## A domain mapping transfer learning method for fault diagnosis based on current signal

- source: 13/13/full.md
- note_card: 05_13_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A domain mapping transfer learning method for fault diagnosis based on current signal
  - source_file: 13/13/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Problem Definition, Method, C. 1D convolutional neural network, Experiments, Dataset, Conclusion
  - evidence_quality: High, with specific quantitative results reported from experiments
  
  ## Problem

## Fault Diagnosis for Hybrid AC/DC Power System Based on Convolutional Neural Network with Transfer Learning

- source: 14/14/full.md
- note_card: 06_14_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Fault Diagnosis for Hybrid AC/DC Power System Based on Convolutional Neural Network with Transfer Learning
  - source_file: 14/14/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Method, A. Process of Transfer Learning, B. Data Generation, Experiments, Conclusion
  - evidence_quality: High, with specific quantitative results for dataset composition, training procedures, and performance metrics.
  
  ## Problem

## Multi-scale Attention Convolution Subdomain Adaption Network for Cross-domain Fault Diagnosis of Machine

- source: 15/15/full.md
- note_card: 07_15_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Multi-scale Attention Convolution Subdomain Adaption Network for Cross-domain Fault Diagnosis of Machine
  - source_file: 15/15/full.md
  - venue: Not specified in provided chunks
  - year: Not specified in provided chunks
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Problem Definition of UDA, B. Details of the Proposed MACSAN, C. Learning Strategy, Experiments, Conclusion
  - evidence_quality: Moderate. Contains method details, experimental setup, and quantitative results from the Experiments section, but lacks full methodological exposition and some context.
  
  ## Problem

## Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning

- source: 16/16/full.md
- note_card: 08_16_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning
  - source_file: 16/16/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Deep Residual Shrinkage Network, B. Maximum Mean Discrepancy, C. Local Maximum Mean Discrepancy, Method, C. Fault Diagnosis Process, Dataset, Experiments, Conclusion
  - evidence_quality: Good. Summaries contain specific method details, dataset descriptions, and quantitative results from experiments.
  
  ## Problem

## Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis\*

- source: 17/17/full.md
- note_card: 09_17_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis
  - source_file: 17/17/full.md
  - venue: Not specified in provided text.
  - year: Not specified in provided text.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Title and Abstract, I. INTRODUCTION, and parts of later sections (Method, Dataset, Preprocessing, Setup, Baselines, Analysis, Conclusion).
  - evidence_quality: Good. Summaries provide core problem, method, key results, and specific dataset/experimental details.
  
  ## Problem

## Digital Health Sensor Data in Autism: Developing Few Shot Learning Approaches for Traditional Machine Learning Classifiers

- source: 18/18/full.md
- note_card: 10_18_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Digital Health Sensor Data in Autism: Developing Few Shot Learning Approaches for Traditional Machine Learning Classifiers
  - source_file: 18/18/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Dataset, Method, Where:, Experiments, Discussion
  - evidence_quality: Good, includes method details, quantitative results from tables, and experimental setup.
  
  ## Problem

## Dynamic Regulation Domain Adaptation Network for Cross Domain Bearing Fault Diagnosis

- source: 19/19/full.md
- note_card: 11_19_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Dynamic Regulation Domain Adaptation Network for Cross Domain Bearing Fault Diagnosis
  - source_file: 19/19/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, A. Formulation of Domain Adaptation, B. Overall Architecture of the Proposed DRDAN, C. Feature Fusion Module, D. Dynamic Domain Adaptation, E. Optimization of DRDAN, Dataset, Conclusion
  - evidence_quality: Good coverage of method, architecture, and experimental results. Quantitative results are specific.
  
  ## Problem

## A Survey of Few-shot Learning-based Compound Fault Diagnosis Methods for Industrial Processes

- source: 2/2/full.md
- note_card: 12_2_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - **title**: A Survey of Few-shot Learning-based Compound Fault Diagnosis Methods for Industrial Processes
  - **source_file**: 2/2/full.md
  - **venue**: Not specified in the provided text.
  - **year**: Not specified in the provided text.
  
  ## Read Coverage
  - **mode**: full_body
  - **sections_seen**: Introduction, Background (Overview of Few-Shot Learning), Research Status, Conclusion and Future Directions. Sections II and III are present but not explicitly numbered as such in the provided text.
  - **evidence_quality**: Complete for a survey paper. The body provides definitions, categorizations, and a literature review of methods, but lacks specific experimental details, dataset names, or quantitative results from the cited works.
  
  ## Problem

## A method of fault diagnosis for rotary equipment based on deep learning

- source: 20/20/full.md
- note_card: 13_20_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A method of fault diagnosis for rotary equipment based on deep learning
  - source_file: 20/20/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, II. DIAGNOSIS AND DEEP LEARNING, Method, Experiments, V. EQUIPMENT FAULT DIAGNOSIS AND TRANSFER LEARNING, Conclusion
  - evidence_quality: Good coverage of method and experimental setup; quantitative results reported for core experiment; transfer learning section is conceptual without experimental validation.
  
  ## Problem

## Limited Data Rolling Bearing Fault Diagnosis With Few-Shot Learning

- source: 21/21/full.md
- note_card: 14_21_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - **title**: Limited Data Rolling Bearing Fault Diagnosis With Few-Shot Learning
  - **source_file**: 21/21/full.md
  - **venue**: Not specified
  - **year**: Not specified
  
  ## Read Coverage
  - **mode**: chunked_body
  - **sections_seen**: Introduction, Background, 1) INPUT, 2) DISTANCE METRIC, 3) OUTPUT, 4) LOSS FUNCTION, 5) OPTIMIZATION, 6) TRAINING, 7) $N$ -SHOT $K$ -WAY TESTING, Experiments, A. EFFECT OF THE NUMBER OF TRAINING SAMPLES ON PERFORMANCE, B. PERFORMANCE UNDER NOISE ENVIRONMENT, C. PERFORMANCE UNDER NEW CATEGORIES, D. PERFORMANCE UNDER NEW WORK CONDITIONS, Conclusion
  - **evidence_quality**: Detailed methodological and experimental descriptions with quantitative results.
  
  ## Problem

## Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery

- source: 22/22/full.md
- note_card: 15_22_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery
  - source_file: 22/22/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, II. BASIC THEORY OF GANS, III. PROPOSED FAULT DIAGNOSIS SCHEME (including A. Feature Encoder, B. Weight Transfer, C. Domain Adversarial Training), Method, Experiments, Conclusion.
  - evidence_quality: High. Summaries include specific quantitative results, detailed method architecture, and experimental setup.
  
  ## Problem

## Intelligent Fault Diagnosis by Fusing Domain Adversarial Training and Maximum Mean Discrepancy via Ensemble Learning

- source: 23/23/full.md
- note_card: 16_23_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Intelligent Fault Diagnosis by Fusing Domain Adversarial Training and Maximum Mean Discrepancy via Ensemble Learning
  - source_file: 23/23/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Related Work, Problem Setup, Domain Adversarial Training, Method, Preprocessing, Training Feature Representation Based on DAT, Training Feature Representation Based on MMD, Ensemble Learning for Final Prediction, Architectures, Dataset, Experiments, Conclusion
  - evidence_quality: Good coverage of method, architecture, and experimental results. Some details like venue/year are missing.
  
  ## Problem

## Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network

- source: 24/24/full.md
- note_card: 17_24_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network
  - source_file: 24/24/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Background, Input stage, Feature extraction, Distance measurement, Model testing, Experiments, Dataset, Performance under different training samples, Performance under different noise, Conclusion
  - evidence_quality: Good, with specific quantitative results for accuracy under varying sample sizes and noise levels reported.
  
  ## Problem

## Cross-Domain Fault Diagnosis Method for Rotating Machinery Based on Multi-Representation Adaptation Neural Network

- source: 25/25/full.md
- note_card: 18_25_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Cross-Domain Fault Diagnosis Method for Rotating Machinery Based on Multi-Representation Adaptation Neural Network
  - source_file: 25/25/full.md
  - venue: Not specified in provided text.
  - year: Not specified in provided text.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Continuous Wavelet Transform, B. Domain Adaptation, C. Maximum Mean Discrepancy, Method, B. Multiple-representation adaptation neural network, C. Network Construction, Dataset, Experiments, Preprocessing, Conclusion
  - evidence_quality: Good coverage of method, data, and quantitative results. Introduction and problem context are clear. No explicit limitations section was seen.
  
  ## Problem

## Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment

- source: 26/26/full.md
- note_card: 19_26_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment
  - source_file: 26/26/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: full_body
  - sections_seen: Abstract, Introduction, A. TAISL, Dataset, Experiments, Conclusion
  - evidence_quality: Evidence is incomplete for detailed method implementation and exact numerical results; relies on figures for accuracy values, but key quantitative comparisons are described in text.
  
  ## Problem

## A Bearing Fault Diagnosis Method Based on L1 Regularization Transfer Learning and LSTM Deep Learning

- source: 27/27/full.md
- note_card: 20_27_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Bearing Fault Diagnosis Method Based on L1 Regularization Transfer Learning and LSTM Deep Learning
  - source_file: 27/27/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. L1 Regulation Transfer Learning, B. LSTM Deep Learning, Method, Conclusion, model validation (Section IV), Comparative Experiments of Different Models (Section B), Comparison Experiments under Different Models and Target Samples (Section C)
  - evidence_quality: Moderate. Method details and some quantitative results are present, but key figures (e.g., Fig. 4, Fig. 5) with specific accuracy curves are only referenced, not numerically described.
  
  ## Problem

## Few-shot Learning for Rolling Bearing Fault Diagnosis Based on Residual Convolutional Neural Network

- source: 28/28/full.md
- note_card: 21_28_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Few-shot Learning for Rolling Bearing Fault Diagnosis Based on Residual Convolutional Neural Network
  - source_file: 28/28/full.md
  - venue: Not specified in provided chunks
  - year: Not specified in provided chunks
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Framework, Input, Distance Metric, Contrastive Loss, Training, Dataset, Performance Under Different Training Samples, Performance under Noise Environment, Conclusion
  - evidence_quality: Good, with specific quantitative results and method details from experiments on CWRU and MFPT datasets.
  
  ## Problem

## A Fault Diagnosis Method for Wind Turbines of New Wind Farm Based on Joint Matching Adaptive Network

- source: 29/29/full.md
- note_card: 22_29_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Fault Diagnosis Method for Wind Turbines of New Wind Farm Based on Joint Matching Adaptive Network
  - source_file: 29/29/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Maximum Mean Discrepancy, B.Deep Domain Adaptive Method, Method, A. Data Matching, B. Jointc Maximum Mean Discrepancy, C. MMD solution process, Dataset, Experiments, Conclusion
  - evidence_quality: High, includes detailed method description, dataset specifics, and quantitative results from experiments.
  
  ## Problem

## Application of Deep Transfer Learning in Fault Diagnosis of Integrated Transmission

- source: 3/3/full.md
- note_card: 23_3_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Application of Deep Transfer Learning in Fault Diagnosis of Integrated Transmission
  - source_file: 3/3/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: full_body
  - sections_seen: Abstract, Introduction, II. APPLICATION OF STEPS (including subsections A-E), III. VARIOUS DEEP-LEARNING MODELS (including subsections A-D), IV. EXPERIMENTS (including subsections A-C), V. CONCLUSION, VI. FUTURE PROSPECTS
  - evidence_quality: Moderate. The paper describes a general methodology and experimental results, but specific details on the transfer learning implementation (e.g., source/target domains, adaptation technique) are vague or missing. Quantitative results for the main experiment are provided.
  
  ## Problem

## Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning

- source: 30/30/full.md
- note_card: 24_30_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning
  - source_file: 30/30/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Related Work, III. CROSS-CATEGORY FAULT DIAGNOSIS NETWORK, A. Network Architecture, B. Loss Function, C. Training and Application of CFDM, Dataset, B. Fault Classification of Different Diagnosis Task, C. Parameter Analysis, Method, E. Fault Classification With Different Discrepancy Metrics, Conclusion
  - evidence_quality: High. Summaries provide detailed method description, experimental setup, and quantitative results from multiple sections.
  
  ## Problem

## Industrial fault diagnosis based on few shot learning

- source: 31/31/full.md
- note_card: 25_31_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Industrial fault diagnosis based on few shot learning
  - source_file: 31/31/full.md
  - venue: 
  - year: 
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A. Meta-learning, Method (1) The network structures, 2) Data prototyping and measurement modules, 3) Loss function, 4) Test stage), D. Data enhancement, E. Data noise reduction, Experiments, Dataset, C. Comparison of data enhancement effects, Conclusion
  - evidence_quality: Good, includes specific method details, dataset description, and quantitative results.
  
  ## Problem

## Subspace-based domain adaptation for few-shot fault diagnosis

- source: 32/32/full.md
- note_card: 26_32_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Subspace-based domain adaptation for few-shot fault diagnosis
  - source_file: 32/32/full.md
  - venue: Unknown
  - year: Unknown
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Method (including A. Subspace representation, STEP3:Selection of subspace, B. SMMD-loss fuction, C. Adaptation process), Experiments (Dataset, Result and analysis), Conclusion
  - evidence_quality: Moderate. The summaries cover the core problem, method, and experimental results from simulation and industrial data, but some methodological details and all limitations are not explicitly summarized from the provided chunks.
  
  ## Problem

## Transfer Learning with Unsupervised Domain Adaptation Method for Bearing Fault Diagnosis

- source: 33/33/full.md
- note_card: 27_33_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  * title: Transfer Learning with Unsupervised Domain Adaptation Method for Bearing Fault Diagnosis
  * source_file: 33/33/full.md
  * venue: Not specified in provided chunks.
  * year: Not specified in provided chunks.
  
  ## Read Coverage
  * mode: chunked_body
  * sections_seen: Introduction, A. Transfer Learning, Method, Dataset, Conclusion
  * evidence_quality: Good coverage of method, datasets, and quantitative results from experiments. Problem statement and limitations are also covered.
  
  ## Problem

## Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis

- source: 34/34/full.md
- note_card: 28_34_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis
  - source_file: 34/34/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Method (Enhanced Multi-Scale Sample Entropy, Balanced Adaptation Regularization Based Transfer Learning), Experiments (Dataset, Results), Concluding Remarks.
  - evidence_quality: High. Summaries contain specific method details, quantitative results, and dataset descriptions.
  
  ## Problem

## A fault diagnosis method based on data feature reconstruction and deep transfer learning

- source: 35/35/full.md
- note_card: 29_35_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A fault diagnosis method based on data feature reconstruction and deep transfer learning
  - source_file: 35/35/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Method, A. Data Feature Reconstruction, 1) GoogLeNet, 2) Deep Transfer Learning Based on GoogLeNet, Experiments, B. Performance Metrics, Dataset, D. Fault Diagnosis, Conclusion
  - evidence_quality: Good. The summaries provide specific method details, quantitative results, and dataset information.
  
  ## Problem

## A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery

- source: 36/36/full.md
- note_card: 30_36_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery
  - source_file: 36/36/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Title, Abstract, Introduction, A. CNN for fault diagnosis, B. Partial Transfer Learning, A. Scheme of PATLN, B. Optimization function, Dataset, B. Implementation details, Discussion, Conclusion
  - evidence_quality: Good. Contains detailed method description, dataset specifics, and full quantitative results for four tasks.
  
  ## Problem

## A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site

- source: 37/37/full.md
- note_card: 31_37_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site
  - source_file: 37/37/full.md
  - venue: Not specified in provided chunks.
  - year: Not specified in provided chunks.
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, A.The overall structure, B. One-dimensional attention residual CNN, C. Domain adaptive transfer network, $D$ Domain adversarial network, $E$ Ensemble learning, A. Data acquisition, Experiments, Conclusion
  - evidence_quality: Good. Contains specific method details, quantitative results, and experimental setup.
  
  ## Problem

## Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems

- source: 38/38/full.md
- note_card: 32_38_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems
  - source_file: 38/38/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Problem Setup, Method, A. Case 1: Mechanical Systems, B. Case 2: Electronic Systems, Experiments, Conclusion
  - evidence_quality: High
  
  ## Problem

## Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation

- source: 39/39/full.md
- note_card: 33_39_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation
  - source_file: 39/39/full.md
  - venue: Unknown
  - year: Unknown
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, Problem Setup, Method (including Multi-Scale Domain Adaptation Network, Learning Strategy, MSDAN for Fault Diagnosis), Experiments, Conclusion
  - evidence_quality: Comprehensive coverage of key sections with detailed method description, experimental setup, and quantitative results from repeated trials.
  
  ## Problem

## Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions

- source: 4/4/full.md
- note_card: 34_4_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions
  - source_file: 4/4/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, A. Meta-learning principle, B. Meta-transfer network, Method, B. Channel Attention Mechanism, Experiments, Conclusion
  - evidence_quality: Comprehensive coverage of the method, experimental setup, and key results; quantitative results are provided in the final chunk.
  
  ## Problem

## A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning

- source: 40/40/full.md
- note_card: 35_40_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning
  - source_file: 40/40/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Method, Problem Setup, B. Network pre-training, Experiments, Conclusion
  - evidence_quality: Good coverage of method, setup, and quantitative results; problem and limitations are mentioned.
  
  ## Problem

## Evidential Deep Learning-Based Adversarial Network for Universal Cross-Domain Fault Diagnosis of Rotary Machinery

- source: 5/5/full.md
- note_card: 36_5_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: Evidential Deep Learning-Based Adversarial Network for Universal Cross-Domain Fault Diagnosis of Rotary Machinery
  - source_file: 5/5/full.md
  - venue: 
  - year: 
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Related Work, A. Problem Definition, B. Adversarial Learning Between Domains, C. Evidential DL in Fault Prediction, D. Exponential Evidence Score-Based Unknown Estimation, Method, Dataset, End for End, C. Implementation Details, Experiments, Conclusion
  - evidence_quality: Comprehensive coverage of the method, datasets, and experimental results; full technical details and quantitative results are present.
  
  ## Problem

## A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation

- source: 6/6/full.md
- note_card: 37_6_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation
  - source_file: 6/6/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: full_body
  - sections_seen: Abstract, Introduction, sections on discrepancy-based, adversarial-based, and reconstruction-based DA methods in fault diagnosis, Conclusion.
  - evidence_quality: Complete for a review paper. The body summarizes methods and cites specific models (e.g., DWQDAN, CKADA, LDAM-MAN) and their purposes, but does not contain original experimental data, datasets, or quantitative results. Evidence is based on synthesis of cited works.
  
  ## Problem

## A Multi-Discriminator Weighted Adversarial Network for Cross-Domain Unknown Wind Turbine Fault Diagnosis

- source: 7/7/full.md
- note_card: 38_7_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Multi-Discriminator Weighted Adversarial Network for Cross-Domain Unknown Wind Turbine Fault Diagnosis
  - source_file: 7/7/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, II. DOMAIN ADAPTIVE NETWORK, Problem Setup, B. Source Class Weighting, C. Target Class Weighting, D. Training Strategy, Dataset, Experiments, Conclusion
  - evidence_quality: Good coverage with detailed method description and experimental results; quantitative evidence is present and specific.
  
  ## Problem

## A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver

- source: 8/8/full.md
- note_card: 39_8_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver
  - source_file: 8/8/full.md
  - venue: Evidence incomplete
  - year: Evidence incomplete
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Abstract, Introduction, II. CONDITION MONITORING BASED ON Self-Sensing Motor Driver, Method (A. Overview, B. Extraction of operation state signal, C. Extraction of faulty signal, D. Estimation of noise component), Experiments, Conclusion
  - evidence_quality: Good. Includes specific method equations, experimental setup details, and quantitative results.
  
  ## Problem

## A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning

- source: 9/9/full.md
- note_card: 40_9_full.md
- summary_excerpt:
  # Paper Note Card
  
  ## Citation
  - title: A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning
  - source_file: 9/9/full.md
  - venue: Not specified
  - year: Not specified
  
  ## Read Coverage
  - mode: chunked_body
  - sections_seen: Introduction, Background, A. Bearing signal and SES, B. Pretrained CNN, Method, A. Signal transformation, Dataset, Experiments, E. Diagnosis accuracy under imbalanced data, Conclusion
  - evidence_quality: High, includes specific method details, dataset parameters, and quantitative results.
  
  ## Problem


## Note Card Catalog

## Local Note Card Catalog

- [P01] Paper Note Card | source_file=Evidence incomplete | venue=Evidence incomplete | year=Evidence incomplete
- [P02] Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis | source_file=10/10/full.md | venue=- year: | year=## Read Coverage
- [P03] Fault Diagnosis of Controllable Pitch Propeller as Few-Shot Classification with Mechanism Simulation Data Augmentation | source_file=11/11/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P04] Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions | source_file=12/12/full.md | venue=Not specified in body text | year=Not specified in body text
- [P05] A domain mapping transfer learning method for fault diagnosis based on current signal | source_file=13/13/full.md | venue=Not specified | year=Not specified
- [P06] Fault Diagnosis for Hybrid AC/DC Power System Based on Convolutional Neural Network with Transfer Learning | source_file=14/14/full.md | venue=Not specified | year=Not specified
- [P07] Multi-scale Attention Convolution Subdomain Adaption Network for Cross-domain Fault Diagnosis of Machine | source_file=15/15/full.md | venue=Not specified in provided chunks | year=Not specified in provided chunks
- [P08] Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning | source_file=16/16/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P09] Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis | source_file=17/17/full.md | venue=Not specified in provided text. | year=Not specified in provided text.
- [P10] Digital Health Sensor Data in Autism: Developing Few Shot Learning Approaches for Traditional Machine Learning Classifiers | source_file=18/18/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P11] Dynamic Regulation Domain Adaptation Network for Cross Domain Bearing Fault Diagnosis | source_file=19/19/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P12] Paper Note Card | source_file=Evidence incomplete | venue=Evidence incomplete | year=Evidence incomplete
- [P13] A method of fault diagnosis for rotary equipment based on deep learning | source_file=20/20/full.md | venue=Not specified | year=Not specified
- [P14] Paper Note Card | source_file=Evidence incomplete | venue=Evidence incomplete | year=Evidence incomplete
- [P15] Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery | source_file=22/22/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P16] Intelligent Fault Diagnosis by Fusing Domain Adversarial Training and Maximum Mean Discrepancy via Ensemble Learning | source_file=23/23/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P17] Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network | source_file=24/24/full.md | venue=Not specified | year=Not specified
- [P18] Cross-Domain Fault Diagnosis Method for Rotating Machinery Based on Multi-Representation Adaptation Neural Network | source_file=25/25/full.md | venue=Not specified in provided text. | year=Not specified in provided text.
- [P19] Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment | source_file=26/26/full.md | venue=Not specified | year=Not specified
- [P20] A Bearing Fault Diagnosis Method Based on L1 Regularization Transfer Learning and LSTM Deep Learning | source_file=27/27/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P21] Few-shot Learning for Rolling Bearing Fault Diagnosis Based on Residual Convolutional Neural Network | source_file=28/28/full.md | venue=Not specified in provided chunks | year=Not specified in provided chunks
- [P22] A Fault Diagnosis Method for Wind Turbines of New Wind Farm Based on Joint Matching Adaptive Network | source_file=29/29/full.md | venue=Not specified | year=Not specified
- [P23] Application of Deep Transfer Learning in Fault Diagnosis of Integrated Transmission | source_file=3/3/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P24] Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning | source_file=30/30/full.md | venue=Not specified | year=Not specified
- [P25] Industrial fault diagnosis based on few shot learning | source_file=31/31/full.md | venue=- year: | year=## Read Coverage
- [P26] Subspace-based domain adaptation for few-shot fault diagnosis | source_file=32/32/full.md | venue=Unknown | year=Unknown
- [P27] Paper Note Card | source_file=Evidence incomplete | venue=Evidence incomplete | year=Evidence incomplete
- [P28] Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis | source_file=34/34/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P29] A fault diagnosis method based on data feature reconstruction and deep transfer learning | source_file=35/35/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P30] A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery | source_file=36/36/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P31] A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site | source_file=37/37/full.md | venue=Not specified in provided chunks. | year=Not specified in provided chunks.
- [P32] Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems | source_file=38/38/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P33] Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation | source_file=39/39/full.md | venue=Unknown | year=Unknown
- [P34] Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions | source_file=4/4/full.md | venue=Not specified | year=Not specified
- [P35] A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning | source_file=40/40/full.md | venue=Not specified | year=Not specified
- [P36] Evidential Deep Learning-Based Adversarial Network for Universal Cross-Domain Fault Diagnosis of Rotary Machinery | source_file=5/5/full.md | venue=- year: | year=## Read Coverage
- [P37] A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation | source_file=6/6/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P38] A Multi-Discriminator Weighted Adversarial Network for Cross-Domain Unknown Wind Turbine Fault Diagnosis | source_file=7/7/full.md | venue=Not specified | year=Not specified
- [P39] A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver | source_file=8/8/full.md | venue=Evidence incomplete | year=Evidence incomplete
- [P40] A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning | source_file=9/9/full.md | venue=Not specified | year=Not specified

## Focused Note Card Evidence

## Layered Note Card Context

- retrieval_mode: keyword_ranked
- total_note_cards: 40
- focus_cards_selected: 18
- supplemental_cards_selected: 22

## Focused Note Cards

## [P37] 37_6_full.md
- title: A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation
- source_file: 6/6/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

# Paper Note Card

## Citation
- title: A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation
- source_file: 6/6/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: full_body
- sections_seen: Abstract, Introduction, sections on discrepancy-based, adversarial-based, and reconstruction-based DA methods in fault diagnosis, Conclusion.
- evidence_quality: Complete for a review paper. The body summarizes methods and cites specific models (e.g., DWQDAN, CKADA, LDAM-MAN) and their purposes, but does not contain original experimental data, datasets, or quantitative results. Evidence is based on synthesis of cited works.

## Problem
In industrial rotating machinery, collecting sufficient and representative fault state data is difficult due to variable operating conditions, leading to scarce or imbalanced faulty samples. This creates a challenge for training reliable deep learning models for fault diagnosis under data distribution shifts between source and target domains.

## Method
The review categorizes deep domain adaptation (DA) methods for fault diagnosis into three types:
1.  **Discrepancy-based DA**: Minimizes d

## [P19] 19_26_full.md
- title: Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment
- source_file: 26/26/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment
- source_file: 26/26/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: full_body
- sections_seen: Abstract, Introduction, A. TAISL, Dataset, Experiments, Conclusion
- evidence_quality: Evidence is incomplete for detailed method implementation and exact numerical results; relies on figures for accuracy values, but key quantitative comparisons are described in text.

## Problem
Existing fault diagnosis methods assume consistent data distribution between training and test sets, which is unrealistic in real applications due to varying loads, parts, and working conditions, leading to performance degradation under domain shifts.

## Method
Proposes TAISL (Tensor Invariant Subspace Learning): converts vibration signals into third-order tensors, uses tensor alignment to learn an invariant subspace narrowing the distance between source and target domains, and applies 2DCNN for fault classification. Includes intra-domain learning and transfer classifier modules for non-parametric adaptation.

## Key Contributions
- TA

## [P28] 28_34_full.md
- title: Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis
- source_file: 34/34/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

# Paper Note Card

## Citation
- title: Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis
- source_file: 34/34/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Method (Enhanced Multi-Scale Sample Entropy, Balanced Adaptation Regularization Based Transfer Learning), Experiments (Dataset, Results), Concluding Remarks.
- evidence_quality: High. Summaries contain specific method details, quantitative results, and dataset descriptions.

## Problem
In fault diagnosis for rotating machinery (e.g., bearings), changing working conditions cause a distribution shift between labeled training (source) and unlabeled testing (target) data, degrading traditional and deep learning methods. Existing classical transfer learning methods often only perform distribution adaptation without label propagation, and Adaptation Regularization-based Transfer Learning (ARTL) minimizes only source domain empirical risk, risking overfitting.

## Method
The method has two main components. First, **Enhanced Multi-Scale Sample Entropy (EMSE

## [P32] 32_38_full.md
- title: Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems
- source_file: 38/38/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

# Paper Note Card

## Citation
- title: Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems
- source_file: 38/38/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Problem Setup, Method, A. Case 1: Mechanical Systems, B. Case 2: Electronic Systems, Experiments, Conclusion
- evidence_quality: High

## Problem
Fault diagnosis for electro-mechanical systems suffers from distribution shift when operating conditions change between source and target domains, violating the independent and identically distributed assumption. The target domain data is unlabeled.

## Method
Proposes an Energy-Based Adversarial Transfer Network (EBATN). It has three modules: a state recognition module with a CNN-GRU spatio-temporal feature extractor and classifier, a discrepancy metric module using Maximum Mean Discrepancy (MMD), and a domain discrimination module using an energy discriminator (an autoencoder with an MSE energy function) to drive adversarial learning. The total loss combines supervised cross-entropy, unsupervised conditional entropy, MMD loss, and the advers

## [P15] 15_22_full.md
- title: Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery
- source_file: 22/22/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

# Paper Note Card

## Citation
- title: Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery
- source_file: 22/22/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, II. BASIC THEORY OF GANS, III. PROPOSED FAULT DIAGNOSIS SCHEME (including A. Feature Encoder, B. Weight Transfer, C. Domain Adversarial Training), Method, Experiments, Conclusion.
- evidence_quality: High. Summaries include specific quantitative results, detailed method architecture, and experimental setup.

## Problem
Deep learning models for fault diagnosis assume identical feature distributions for training and test data. Their generalization performance significantly decreases under domain shift caused by variations in operating conditions (e.g., speed) and environmental noise interference. Existing domain adaptation methods that learn a common feature space work well only for small shifts and deteriorate under large domain discrepancies.

## Method
Proposes a Domain Adversarial Transfer Network (DATN). It uses two independent, asymmetric 1-D CNN encoder networks (G_s, G

## [P40] 40_9_full.md
- title: A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning
- source_file: 9/9/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning
- source_file: 9/9/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Background, A. Bearing signal and SES, B. Pretrained CNN, Method, A. Signal transformation, Dataset, Experiments, E. Diagnosis accuracy under imbalanced data, Conclusion
- evidence_quality: High, includes specific method details, dataset parameters, and quantitative results.

## Problem
Existing deep learning fault diagnosis methods often neglect domain-specific signal processing knowledge. Raw vibration signals are noisy and obscure fault characteristics, and deep models require large datasets, which are scarce in machine health monitoring.

## Method
The method integrates domain knowledge via the Squared Envelope Spectrum (SES), a cyclostationary analysis tool that extracts fault-related modulation frequencies (e.g., BPFI, BPFO). Raw 1D vibration signals are transformed into normalized 2D SES grayscale images. A pretrained AlexNet is fine-tuned for classification: the final FC8 layer is replaced, and layers F

## [P08] 08_16_full.md
- title: Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning
- source_file: 16/16/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

# Paper Note Card

## Citation
- title: Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning
- source_file: 16/16/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, A. Deep Residual Shrinkage Network, B. Maximum Mean Discrepancy, C. Local Maximum Mean Discrepancy, Method, C. Fault Diagnosis Process, Dataset, Experiments, Conclusion
- evidence_quality: Good. Summaries contain specific method details, dataset descriptions, and quantitative results from experiments.

## Problem
Traditional fault diagnosis methods fail in industrial settings due to distribution shifts caused by changing working conditions (e.g., speed, load). Fault data is scarce as equipment is mostly healthy. Existing transfer learning methods often only align marginal distributions, neglecting conditional distribution differences, which can fail to preserve category-specific feature information.

## Method
The method preprocesses time-domain vibration signals using a sliding window (sample length 1024). A 1D Deep Residual Shrinkage Network (DRSN), based on ResNet18, extr

## [P30] 30_36_full.md
- title: A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery
- source_file: 36/36/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

# Paper Note Card

## Citation
- title: A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery
- source_file: 36/36/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Title, Abstract, Introduction, A. CNN for fault diagnosis, B. Partial Transfer Learning, A. Scheme of PATLN, B. Optimization function, Dataset, B. Implementation details, Discussion, Conclusion
- evidence_quality: Good. Contains detailed method description, dataset specifics, and full quantitative results for four tasks.

## Problem
The paper addresses cross-domain fault diagnosis (CFD) under a partial transfer scenario, which is common and difficult in practice. Here, the target domain's label space (health conditions) is a subset of the source domain's label space. Standard transfer learning methods suffer from negative transfer in this scenario because they blindly match distributions, including data from outlier source categories not present in the target.

## Method
The proposed Partial Adversarial Transfer Learning Network (PATLN) is an end-to-end deep learning model. It consists of a 1D CNN feature

## [P05] 05_13_full.md
- title: A domain mapping transfer learning method for fault diagnosis based on current signal
- source_file: 13/13/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: A domain mapping transfer learning method for fault diagnosis based on current signal
- source_file: 13/13/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, A. Problem Definition, Method, C. 1D convolutional neural network, Experiments, Dataset, Conclusion
- evidence_quality: High, with specific quantitative results reported from experiments

## Problem
Deep learning-based fault diagnosis methods typically require large, high-quality training samples and often rely on vibration signals, which are difficult to obtain. This leads to challenges under variable operating conditions due to domain shift between training and test data.

## Method
The method involves optimizing a mapping function to align cross-domain sample distributions, effectively mapping source domain samples to the target domain. Then, a 1D convolutional neural network is trained on the mapped source data and tested on the target domain for fault classification.

## Key Contributions
- Proposes a domain mapping transfer learning approach for fault diagnosis using current signals instead of vibrati

## [P29] 29_35_full.md
- title: A fault diagnosis method based on data feature reconstruction and deep transfer learning
- source_file: 35/35/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

# Paper Note Card

## Citation
- title: A fault diagnosis method based on data feature reconstruction and deep transfer learning
- source_file: 35/35/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Method, A. Data Feature Reconstruction, 1) GoogLeNet, 2) Deep Transfer Learning Based on GoogLeNet, Experiments, B. Performance Metrics, Dataset, D. Fault Diagnosis, Conclusion
- evidence_quality: Good. The summaries provide specific method details, quantitative results, and dataset information.

## Problem
The problem is fast and accurate fault diagnosis of key equipment, specifically rolling bearing faults, to prevent safety accidents. Original vibration signals are difficult to combine with advanced deep learning methods, creating a fusion problem of feature extraction and fault classification.

## Method
The method involves two stages. First, data feature reconstruction: original bearing vibration signals are converted into two-dimensional scalograms using a continuous wavelet transform with an Amor wavelet basis function. Second, deep transfer learning: a pre-

## [P35] 35_40_full.md
- title: A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning
- source_file: 40/40/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning
- source_file: 40/40/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method, Problem Setup, B. Network pre-training, Experiments, Conclusion
- evidence_quality: Good coverage of method, setup, and quantitative results; problem and limitations are mentioned.

## Problem
Cross-domain fault diagnosis under small-sample conditions is challenging. In real industrial settings, labeled data for specific working conditions is scarce, and distribution shifts between training (source) and test (target) data due to varying operational modes degrade model performance when using small samples directly or when naively combining data from different domains.

## Method
An end-to-end deep transfer learning method using a 1D convolutional neural network (CNN). The CNN has three convolutional layers (32, 64, 32 filters with lengths 8, 5, 3; ReLU activation; "same" padding) followed by max pooling (first two layers) and global average pooling. The model is first pre-trained on source domain data. For transfe

## Supplemental Note Cards

## [P24] 24_30_full.md
- title: Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning
- source_file: 30/30/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning
- source_file: 30/30/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, III. CROSS-CATEGORY FAULT DIAGNOSIS NETWORK, A.

## [P34] 34_4_full.md
- title: Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions
- source_file: 4/4/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions
- source_file: 4/4/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, A. Meta-learning principle, B. Meta-tran

## [P02] 02_10_full.md
- title: Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis
- source_file: 10/10/full.md
- venue: - year:
- year: ## Read Coverage

# Paper Note Card

## Citation
- title: Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis
- source_file: 10/10/full.md
- venue: 
- year: 

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Background, Dataset, Preprocessing, Data Augmentation, Method
- evidence_qu

## [P09] 09_17_full.md
- title: Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis
- source_file: 17/17/full.md
- venue: Not specified in provided text.
- year: Not specified in provided text.

# Paper Note Card

## Citation
- title: Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis
- source_file: 17/17/full.md
- venue: Not specified in provided text.
- year: Not specified in provided text.

## Read Coverage
- mode: chunked_body
- sections_seen: Title and Abstract

## [P26] 26_32_full.md
- title: Subspace-based domain adaptation for few-shot fault diagnosis
- source_file: 32/32/full.md
- venue: Unknown
- year: Unknown

# Paper Note Card

## Citation
- title: Subspace-based domain adaptation for few-shot fault diagnosis
- source_file: 32/32/full.md
- venue: Unknown
- year: Unknown

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method (including A. Subspace representation, STEP3:Selection of subspace, B. SMMD-los

## [P31] 31_37_full.md
- title: A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site
- source_file: 37/37/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

# Paper Note Card

## Citation
- title: A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site
- source_file: 37/37/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen

## [P33] 33_39_full.md
- title: Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation
- source_file: 39/39/full.md
- venue: Unknown
- year: Unknown

# Paper Note Card

## Citation
- title: Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation
- source_file: 39/39/full.md
- venue: Unknown
- year: Unknown

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Problem Setup, Method (including Multi-Scale Domain

## [P13] 13_20_full.md
- title: A method of fault diagnosis for rotary equipment based on deep learning
- source_file: 20/20/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: A method of fault diagnosis for rotary equipment based on deep learning
- source_file: 20/20/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, II. DIAGNOSIS AND DEEP LEARNING, Method, Experiments,

## [P17] 17_24_full.md
- title: Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network
- source_file: 24/24/full.md
- venue: Not specified
- year: Not specified

# Paper Note Card

## Citation
- title: Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network
- source_file: 24/24/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Background, Inp

## [P25] 25_31_full.md
- title: Industrial fault diagnosis based on few shot learning
- source_file: 31/31/full.md
- venue: - year:
- year: ## Read Coverage

# Paper Note Card

## Citation
- title: Industrial fault diagnosis based on few shot learning
- source_file: 31/31/full.md
- venue: 
- year: 

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, A. Meta-learning, Method (1) The network structures, 2) Data prototyping and measurement modules,

## [P04] 04_12_full.md
- title: Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions
- source_file: 12/12/full.md
- venue: Not specified in body text
- year: Not specified in body text

# Paper Note Card

## Citation
- title: Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions
- source_file: 12/12/full.md
- venue: Not specified in body text
- year: Not specified in body text

## Read Coverage
- mode: full_body
- sections_seen: Abstract, Introduction, II.

## Paper-Grounded Assessment

## Idea Under Review
基于风格迁移的故障数据生成与跨域诊断，旨在解决工业系统（电力、机械）中因工况变化导致的故障数据分布偏移问题，通过生成式风格迁移技术合成目标域故障数据，辅助小样本或零样本的跨域故障诊断。

## What Local Papers Already Cover
根据本地笔记卡片，现有文献已覆盖以下相关方向：
1.  **跨域故障诊断与域适应**：论文01、04、05、06、14均涉及不同工况（如转速、负载、拓扑结构）下的域适应方法。例如，01采用加权域适应处理开放集故障；04使用局部最大均值差异（LMMD）进行子域对齐；05通过域映射函数对齐分布；06在混合交直流电力系统中应用迁移学习CNN。
2.  **小样本故障诊断与数据增强**：论文02、03、11针对数据稀缺问题。02使用梅尔谱图与伽马校正进行数据增强，并采用孪生网络；03通过机理仿真生成故障数据，结合元学习进行小样本诊断；11同样利用仿真数据增强与度量学习。
3.  **方法类型**：主流方法包括域对抗训练（如01中的GRL）、特征对齐（如04的LMMD）、映射函数（如05）以及预训练-微调（如06、14）。数据增强多基于信号变换（02）或机理仿真（03、11）。

## Closest Prior Routes
与当前想法最接近的现有技术路线包括：
1.  **基于域适应的故障诊断**（01、04、05、14）：直接在特征空间对齐源域与目标域分布，无需显式生成目标域数据。
2.  **基于仿真或变换的数据增强**（02、03、11）：通过物理模型或信号处理生成更多故障样本，但生成的数据并非严格意义上的“风格迁移”（即保留故障语义、改变域风格）。
3.  **域映射迁移学习**（05）：学习一个映射函数将源域样本映射到目标域分布，这与风格迁移在概念上有相似之处，但论文中未使用生成式模型（如GAN）。

## Potential Gap
本地笔记卡片中**未发现**明确将**生成式风格迁移**（例如CycleGAN、StarGAN等）用于故障数据生成，并直接用于跨域诊断的工作。现有数据增强方法多为同域内的数据扩充（02）或基于仿真的数据生成（03、11），而非将源域故障数据“翻译”到目标域风格。域适应方法（01、04、05）则侧重于特征对齐，而非显式数据生成。

## Whether The Idea Seems Already Done
**核心思想（跨域故障诊断）已被广泛研究**，但**具体技术路径（基于生成式风格迁移的故障数据生成）在提供的文献中未见直接报道**。现有工作要么不生成数据，要么生成的数据并非通过风格迁移实现。因此，在“方法”层面可能存在创新空间，但需严格论证其相对于域适应和数据增强的独特优势。

## Potential Assessment
-   **创新性潜力**：中等。将图像/语音领域的风格迁移技术引入工业故障数据生成是一个有潜力的交叉点，但必须清晰界定其与现有域适应、仿真数据增强的区别。
-   **可行性**：高。风格迁移技术（如GAN）相对成熟，工业时序数据（振动、电流）可转换为图像或保留为时序形式进行处理。
-   **价值**：如果能证明生成的故障数据能有效提升小样本目标域诊断精度，或提供更可解释的域间转换，则具有应用价值。

## Main Risks
1.  **新颖性风险**：可能存在未检索到的文献已采用类似思路。风格迁移在计算机视觉中常见，可能已被迁移到故障诊断领域。
2.  **技术风险**：故障数据的“风格”（如工况变化）与“内容”（故障类型）难以清晰分离，风格迁移模型可能混淆语义信息，导致生成无效或有害数据。
3.  **贡献度风险**：若效果仅与简单的域适应（如01、04）或数据增强（如02）相当，则创新性不足。必须证明其超越现有方法的独特优势（如更少的目标域标签需求、生成数据的可重用性等）。
4.  **证据薄弱环节**：当前笔记卡片完全未涉及风格迁移相关论文，这是评估的最大盲区。

## Recommended Narrowing
为降低风险并聚焦潜在创新点，建议将研究方向窄化为：
> **基于条件风格迁移的零样本/极端少样本跨域故障诊断**。
> -   **场景**：源域有大量标签故障数据，目标域仅有极少量（<5个/类）甚至无标签正常数据。
> -   **方法**：利用条件生成对抗网络（cGAN）或解耦表示学习，学习将源域故障数据转换为目标域风格，同时保留其故障类别语义。使用生成的数据训练目标域诊断模型。
> -   **对比基线**：必须与最强的域适应方法（如01的加权开放集方法、04的LMMD）和仿真数据增强方法（如03）进行对比，证明在极端少样本下精度更高或数据生成质量更优。

## Evidence Pointers
下一步文献检索应优先寻找以下直接证据：
1.  **关键检索词**：在工程数据库（IEEE, arXiv）中检索 `("fault diagnosis" OR "condition monitoring") AND ("style transfer" OR "image translation" OR "domain translation") AND ("generative adversarial network" OR "GAN")`。
2.  **验证问题**：
    -   是否有论文将CycleGAN、StarGAN、UNIT等风格迁移模型用于振动/电流信号或其时频图？
    -   是否有论文明确讨论故障数据的“风格”（工况）与“内容”（故障类型）解耦？
    -   在跨域故障诊断中，生成数据的方法与特征对齐的方法有何直接比较结果？
3.  **若检索结果为空或很少**：这可能支持该方向的新颖性，但需谨慎，也可能表明该技术路径在工程上面临上述技术风险而未受青睐。需同时检索“data generation”、“synthetic data”与“domain adaptation”的组合，以查证是否有类似思想但不同术语的工作。


## Current Route Refinement

# Route Refinement

## Route Update | 2026-04-07T08:21:02

检索吧

## Route Update | 2026-04-07T08:22:13

yes



## Current Code Blueprint

# Code Blueprint

## Project

- project_name: fault-style-transfer-research
- domain: power systems, industrial processes, mechanical systems
- initial_idea: Recovered from existing search buckets: power systems, industrial processes, mechanical systems, transfer learning, domain adaptation, cross-domain, deep learning, fault data generation

## Module Graph

- `data/preprocess` -> load raw signals, resample, slice windows, build time-frequency inputs
- `models/encoders` -> content encoder and style encoder
- `models/generator` -> conditional generator with style injection
- `models/discriminator` -> PatchGAN discriminator
- `train/train_gan.py` -> staged training for encoders, generator, discriminator, classifier
- `eval/eval_metrics.py` -> target-domain accuracy, macro-F1, ablation and few-shot protocol

## Prototype File Tree

```text
07_code/prototype/
  configs/
    default.yaml
  data/
    dataset.py
    preprocess.py
  models/
    encoders.py
    generator.py
    discriminator.py
    classifier.py
  train/
    pretrain.py
    train_gan.py
    finetune.py
  eval/
    eval_metrics.py
    eval_ablation.py
  scripts/
    run_train.py
    run_eval.py
```

## Training Workflow

1. Pretrain the content encoder and classifier on source-domain labeled data.
2. Pretrain or warm-start the style encoder with condition labels or domain IDs.
3. Jointly train the generator, encoders, and discriminator with adversarial, content, style, and task losses.
4. Fine-tune the classifier with generated target-style samples plus a few labeled target samples.

## Evaluation Script Checklist

- `run_train.py`: staged training entry point
- `eval_metrics.py`: target accuracy and macro-F1 on each transfer task
- `eval_ablation.py`: remove style/content/task constraints one by one
- `few_shot_protocol.yaml`: 1-shot / 3-shot / 5-shot experiment settings

## Open Questions

- Final backbone depth and style-code dimension still need validation.
- Need to finalize the primary public datasets and source-target task splits.


## Code Stage Status

- blueprint_ready: True
- missing_sections: (none)
- incomplete_sections: (none)

No prototype code artifacts were found under `07_code` yet. The current handoff still depends mainly on the structured code blueprint.

## Materials Ready For Downstream Writing

- problem framing, scope, and search rationale are frozen in `project_manifest.json` and the scope/search dialogue files.
- local literature evidence is frozen in `04_reading/cards`, `04_reading/reading_digest.md`, and the focused note-card context below.
- novelty/gap judgment is frozen in `05_synthesis/paper_grounded_assessment.md`.
- chosen research route is frozen in `06_ideation/route_refinement.md`.
- prototype and evaluation plan are frozen in `07_code/code_blueprint.md` plus any local code artifacts under `07_code`.
- core decision trace is preserved in the cross-stage dialogue excerpts inside this packet.
- this packet should be treated as a support-material handoff, not as a paper draft.

## Remaining Evidence Gaps

- One-to-one comparison against the closest local papers should still be frozen into a claim-to-evidence table before final paper drafting.
- Datasets, domain splits, baselines, and metrics should be locked as executable experiment protocol artifacts rather than only conversational intent.
- Figures and tables should be derived from local evidence and prototype outputs, not drafted directly in prose.

## Key Artifact Paths

- project_manifest.json
- 02_search/search_queries.md
- 04_reading/reading_digest.md
- 05_synthesis/paper_grounded_assessment.md
- 06_ideation/route_refinement.md
- 07_code/code_blueprint.md
- 08_writing/writing_packet.md

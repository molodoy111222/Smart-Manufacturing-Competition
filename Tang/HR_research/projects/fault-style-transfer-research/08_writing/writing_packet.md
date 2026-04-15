# Paper Writing Input Packet

## Use This Packet

- 这份材料包是下游论文写作的主输入，不是论文草稿；应先按这里冻结的问题定义、方法路线、实验合同和证据边界写，再回看源文件补细节。
- 当前已经可以直接写的问题包括：研究背景、现有路线、方法缺口、拟议技术路线、实验设计合同与不能过度声称的边界。
- 当前仍需回看源文件确认的内容包括：最终 few-shot 协议、首批 benchmark 组合、具体网络/损失配置、以及尚未补齐的风格迁移相关检索盲区。
- 在没有本地可执行结果前，不能把任何计划中的实验、性能提升或新颖性结论写成既成事实。
- packet_meta: target=08_writing/writing_packet.md; dependencies=51; latest_upstream_source=project_manifest.json
- project_meta: project=fault-style-transfer-research; domain=power systems, industrial processes, mechanical systems; writing_goal=Form a paper-ready research package after literature review and code planning.
- search_meta: topic_terms=power systems, industrial processes, mechanical systems, fault diagnosis, condition monitoring; task_terms=transfer learning, domain adaptation, cross-domain, few-shot learning; method_terms=deep learning, fault data generation, style transfer, domain adversarial training, feature alignment

## Frozen Research Decisions

- decision: 论文问题设置收口为工况变化下的跨域故障诊断，不扩写成所有工业异常检测或所有生成式诊断任务。
  status: frozen
  basis: Scope Framing + project_manifest.json + paper_grounded_assessment.md
  why_this_matters_for_paper: 下游写作应围绕“跨域故障诊断”展开问题、数据和实验，不要再扩域。
- decision: 当前保留的核心技术路线是“先生成目标域风格的故障样本，再训练目标域诊断器”，而不是仅做特征对齐。
  status: frozen
  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md
  why_this_matters_for_paper: 方法章节要写成 generation-plus-diagnosis pipeline，而不是通用迁移学习框架。
- decision: 文献对比必须至少覆盖域适应基线 [P30], [P32], [P40], [P19]、生成/增强路线 [P39]，以及少样本设定锚点 [P24]。
  status: frozen
  basis: Assessment Decisions + paper_grounded_assessment.md + code_blueprint.md
  why_this_matters_for_paper: 相关工作与实验比较都要围绕这三类路线组织，而不是只挑一类基线。
- decision: 目标域数据假设仍按“零样本或极端少样本”来写，但 zero-shot 与 1/3/5-shot 的最终版本还未锁死。
  status: working_hypothesis
  basis: Assessment Decisions + Writing Notes + paper_grounded_assessment.md + [P24]
  why_this_matters_for_paper: 引言、方法、实验都可以先按极端少样本写，但必须保留最终协议待定的边界。
- decision: 输入表征当前按“原始信号 -> 切片/归一化 -> STFT/CWT 时频图”冻结，后续风格迁移和分类都围绕这一表示。
  status: frozen
  basis: Code Decisions + code_blueprint.md + [P30], [P32], [P40], [P19]
  why_this_matters_for_paper: 方法实现、图示和实验输入说明要保持同一口径。
- decision: 当前允许写入论文主线的方法收口是：为降低风险、聚焦贡献，建议将研究范围收窄： 1. 聚焦具体场景：选择一种明确的“风格”定义，例如不同负载下的振动信号频谱特征[P04, P05]。将问题具体化为“跨负载的故障振动信号风格迁移生成”。 2. 明确对比基线：将生成的风格化数据用于训练诊断模型，与以下基线严格对比：(a) 直接使用源域数据训练的模型（无迁移），(b) 主流特征对齐方法（如基于MMD[P33]或对抗训练[P30]的UDA），(c) 其他数据增强方法（如SMOTE[P25]）。 3. 设计可解释性验证：不仅报告准确率，还需提供证据表明生成数据确实捕获了目标域的“风格”（如通过频谱分析、特征分布可视化），并与真实目标域数据对比。 4....
  status: frozen
  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md
  why_this_matters_for_paper: 下游写作应继承这条收口路线，不要重新发散到多条备选方案。
- decision: 训练与评估流程以代码蓝图为唯一实现锚点，当前最直接的执行抓手是：1. 数据预处理阶段 输入：原始振动信号文件（如CWRU数据集）。 处理：运行 scripts/01_preprocess_data.py。 关键操作： 按 configs/data_config.yaml 配置，对信号进行滑动窗口分段（默认长度1024，重叠率50%）[参考P08]。 对每个信号片段，依据[P40]方法计算SES：希尔伯特变换取包络 → FFT → 取幅值平方 → 裁剪有效频率范围。...
  status: frozen
  basis: Code Decisions + code_blueprint.md
  why_this_matters_for_paper: 方法与实验部分都必须与代码蓝图一致，避免写出脱离实现计划的描述。

## One-Page Storyline

- local_evidence_scope: pdf_count=40, parsed_count=80, note_card_count=40, assessment_ready=True
- research_target: 研究构想旨在探索“故障风格迁移”，即可能通过风格迁移（Style Transfer）技术，将源域中已知的故障特征（“内容”）与目标域的工况特征（“风格”）相结合，生成目标域的故障数据，以解决跨域故障诊断中目标域故障样本稀缺、分布不一致的问题。
- literature_status: 基于当前阅读的本地证据，该想法的核心——“使用数据驱动的风格迁移技术生成目标域故障数据”——尚未被现有文献覆盖。 现有工作主要解决“如何对齐”或“如何用非风格迁移方法生成”，而非“如何通过风格迁移来生成”。因此，该方向在概念上具有新颖性潜力[P39]。然而，必须注意，特征对齐方法[P19, P30]在目标上与风格迁移有相似之处（学习不变表示），需在方法层面进行清晰区分。
- gap_to_claim: 基于现有证据，一个潜在的缺口是：缺乏明确以数据驱动方式，在信号层面实现“故障内容”与“工况风格”解耦并重组，从而生成目标域故障数据的研究。 现有数据生成方法要么依赖物理模型[P39]，要么是通用的数据增强[P02, P25]，并未显式建模和迁移“风格”。 现有域适应方法专注于特征对齐以提升分类器[P07, P33]，其学习到的中间表示可能隐含了风格信息，但并未将其外化为可生成的新数据样本。 在所有40篇笔记中，未发现任何一篇明确使用“风格迁移”（Style Transfer）术语或直接引用CycleGAN、AdaIN等典型风格迁移网络进行故障数据生成的工作。
- proposed_route: 为降低风险、聚焦贡献，建议将研究范围收窄： 1. 聚焦具体场景：选择一种明确的“风格”定义，例如不同负载下的振动信号频谱特征[P04, P05]。将问题具体化为“跨负载的故障振动信号风格迁移生成”。 2. 明确对比基线：将生成的风格化数据用于训练诊断模型，与以下基线严格对比：(a) 直接使用源域数据训练的模型（无迁移），(b) 主流特征对齐方法（如基于MMD[P33]或对抗训练[P30]的UDA），(c) 其他数据增强方法（如SMOTE[P25]）。 3. 设计可解释性验证：不仅报告准确率，还需提供证据表明生成数据确实捕获了目标域的“风格”（如通过频谱分析、特征分布可视化），并与真实目标域数据对比。 4. 选择可行技术起点：MVP可考虑基于CycleGAN架构，将源域与目标域的健康或故障信号作为两个域，尝试迁移风格。输入可采用时频图[P29, P40]以利用图像风格迁移的成熟技术。
- value_if_validated: 潜力与风险并存。 潜力：若能明确定义故障信号的“风格”（如特定负载下的频谱特征），并成功将图像领域的风格迁移技术适配于工业时序数据，该方法可能提供一种新的、数据驱动的故障数据生成范式，补充现有基于模型或特征对齐的方法[P39]。 风险：其价值高度依赖于一个尚未被验证的前提：生成的“风格化”故障数据能有效提升下游诊断模型的性能，且其效果优于直接进行特征对齐[P33]或使用其他数据增强方法[P02]。此外，工业信号的“风格”比图像纹理更抽象，定义和分离难度大。
- primary_evidence_labels: [P37], [P30], [P32], [P40], [P39]

### Contribution Candidates

- Reframe cross-domain fault diagnosis from pure feature alignment toward explicit target-domain fault sample generation under working-condition shift.
- Present a writeable method story that links style-transfer-based sample generation to downstream target-domain diagnosis rather than treating generation and diagnosis as separate ideas.
- Benchmark the route against domain adaptation, data augmentation, and few-shot baselines under limited target-domain data rather than only reporting one family of baselines.

## Claim-Evidence Map For Downstream Writing

- downstream_claim: 本研究提出了一种数据驱动的故障风格迁移方法，通过解耦故障内容与工况风格来生成目标域故障数据，以解决跨工况故障诊断中目标域故障样本稀缺的问题。
  use_in_sections: Introduction, Method
  basis: Assessment Anchors (Potential Gap, Whether The Idea Seems Already Done), Ideation Decisions (当前收敛状态)
  do_not_overclaim: 不声称是首个使用GAN或数据增强的工作，而是首个在故障诊断中明确采用“风格迁移”范式进行数据生成的研究。不处理开放集或部分迁移场景。
- downstream_claim: 我们将“风格”形式化为目标域SES（平方包络谱）图像的全局统计原型（均值与标准差），实现了轻量化的领域知识融入，避免了复杂的风格编码器网络。
  use_in_sections: Method
  basis: Ideation Decisions (跨论文组合思路，风格描述子), Evidence Used ([P28]), Route Refinement Excerpt (不采用复杂风格编码器)
  do_not_overclaim: 不声称该风格定义是唯一或最优的，也不将其推广到所有类型的工况变化。风格向量是简单的统计量，而非学习到的高维语义表示。
- downstream_claim: 我们设计了故障语义保持损失（L_cls）和频谱一致性损失（L_spec）来约束生成数据的故障内容保真度，替代了图像风格迁移中常用的循环一致性约束。
  use_in_sections: Method
  basis: Ideation Decisions (内容保持：故障语义与频谱一致性), Evidence Used ([P40]), Route Refinement Excerpt (不将循环一致性作为核心)
  do_not_overclaim: 不声称完全解耦了内容与风格，也不声称这些损失能完美保留所有故障特征。这是基于SES物理特性的近似约束。
- downstream_claim: 与主流特征对齐方法（如基于对抗训练或MMD的域适应）不同，我们的方法显式生成目标风格故障数据用于扩充训练集，提供了一种可解释的数据级解决方案。
  use_in_sections: Related Work, Experiments
  basis: Key Prior Records (对[P30],[P32],[P40]等的difference描述), Assessment Anchors (主流技术路径，Potential Gap)
  do_not_overclaim: 不贬低特征对齐方法的有效性，而是在对比实验中将其作为重要基线。不声称生成方法在所有场景下都优于特征对齐。
- downstream_claim: 我们采用“生成-扩充-诊断”的评估范式，以目标域诊断准确率为核心指标验证生成数据的有效性，并与多种基线进行严格对比。
  use_in_sections: Experiments
  basis: Blueprint Summary (evaluation_anchor), Ideation Decisions (评估核心：生成-扩充-诊断流程), Assessment Anchors (Recommended Narrowing)
  do_not_overclaim: 不依赖FID等通用生成指标作为主要评价标准。实验对比限于封闭集跨工况迁移，不包含更复杂的迁移场景。

## Section-by-Section Writing Inputs

### Introduction

- write: 先把工况变化导致的跨域故障诊断难题写清楚，再明确目标域标签极少时传统监督诊断难以直接迁移。
  basis: paper_grounded_assessment.md + [P37], [P30], [P32], [P40], [P39], [P19]
  boundary: 不要把问题泛化成所有工业异常检测，也不要提前引入未锁定的数据集细节。
- write: 用本地文献梳理现有两条主路线，指出它们分别是“特征对齐的域适应”和“规则/仿真式增强”，并由此引出本地语料中的方法缺口。
  basis: paper_grounded_assessment.md + [P37], [P30], [P32], [P40] + [P39]
  boundary: 只能写成“当前本地语料未直接看到”，不能写成全球首次或绝对空白。
- write: 用一小段话收口到我们的研究主张，即通过生成式风格迁移显式合成目标域风格故障数据，以服务极端少样本跨域诊断。
  basis: route_refinement.md + paper_grounded_assessment.md + code_blueprint.md
  boundary: 不要把贡献写成新的通用理论，重点写成方法路线和场景价值。

### Related Work

- write: 单列一段综述域适应路线，强调其主要在特征空间对齐源域与目标域，而不显式生成目标域故障样本。
  basis: [P37], [P30], [P32], [P40]
  boundary: 不要把域映射或对抗迁移误写成数据生成方法。
- write: 单列一段综述数据增强/仿真路线，说明其能增加样本但通常不等于“保留故障内容、改变目标域风格”的跨域翻译。
  basis: [P39]
  boundary: 不能忽略这类方法的价值，应写成与我们路线不同而不是更低级。
- write: 用少样本文献作为场景锚点，说明目标域标签稀缺是合理设定，但它们并未自动填补显式生成路线的缺口。
  basis: [P24] + paper_grounded_assessment.md
  boundary: 不要把 few-shot 文献直接写成我们方法的先行工作。

### Method

- write: 先用一段总览把方法写成“时频表征 -> 风格迁移生成 -> 目标域诊断器训练”的整体管道。
  basis: code_blueprint.md + 为降低风险、聚焦贡献，建议将研究范围收窄： 1. 聚焦具体场景：选择一种明确的“风格”定义，例如不同负载下的振动信号频谱特征[P04, P05]。将问题具体化为“跨负载的故障振动信号风格迁移生成”。 2. 明确对比基线：将生成的风格化数据用于训练诊断模型，与以下基线严格对比：(a) 直接使用源域数据训练的模型（无迁移），(b) 主流特征对齐方法（如基于MMD[P33]或对抗训练[P30]的UDA），(c)...
  boundary: 不要写成泛化的迁移学习框架，要突出显式生成目标域故障样本。
- write: 解释为什么先把一维振动/电流信号变成 STFT/CWT 等时频图，再进行图像式风格迁移与分类。
  basis: code_blueprint.md + [P30], [P32], [P40]
  boundary: 不要把输入表示写成已经最终锁死的唯一版本，除非代码蓝图已明确。
- write: 把损失函数和训练约束写成“为保持故障语义、实现风格迁移、服务下游诊断”三层目标，并解释分类器如何使用生成样本。

  basis: code_blueprint.md + paper_grounded_assessment.md
  boundary: 未在代码蓝图或重要会话中出现的模块、损失项、架构细节不要自行补写。
- writing_anchor:
  数据预处理阶段
  输入：原始振动信号文件（如CWRU数据集）。
  处理：运行 scripts/01_preprocess_data.py。
  关键操作：

### Experiments

- write: 先把实验场景写成跨工况的极端少样本诊断协议，明确源域标签充足、目标域标签极少，并写清 source-target task 的组织方式。
  basis: code_blueprint.md + paper_grounded_assessment.md + [P24]
  boundary: zero-shot 与 1/3/5-shot 的最终协议若未锁死，应写成当前计划而非最终定稿。
- write: 明确比较三类基线：域适应、数据增强/仿真、few-shot/少样本路线，并补一个 source-only 无适配基线。
  basis: [P30], [P32], [P40], [P19] + [P39] + [P24]
  boundary: 不要只写对自己有利的对比对象，也不要虚构本地未出现的强基线。
- write: 把指标、消融、可视化和 few-shot 敏感性分析写成必须完成的实验合同，而不是已经得到的结果描述。
  basis: code_blueprint.md + paper_grounded_assessment.md
  boundary: 在本地没有可执行实验结果前，不要写任何最终性能结论。
- writing_anchor:
  run_train.py: staged training entry point
  eval_metrics.py: target accuracy and macro-F1 on each transfer task
  eval_ablation.py: remove style/content/task constraints one by one
  few_shot_protocol.yaml: 1-shot / 3-shot / 5-shot experiment settings

## Closest Prior Routes To Cite

- route_summary: 与本研究构想最接近的现有路径有： 1. 基于物理模型的数据生成[P03, P39]：例如，[P39]从电流信号中解耦出运行状态、故障和噪声分量，然后重组以生成新数据。这与“风格迁移”在概念上（解耦与重组）有相通之处，但其生成过程依赖于确定的物理模型，而非数据驱动的风格学习[P39]。 2. 特征解耦的域适应方法：对抗训练[P27, P30]和子空间学习[P19]的目标是使特征表示对域变化不敏感，这隐含了学习“内容”（故障类型）与“风格”（域特性）解耦表示的思想。然而，其最终目的是直接优化分类器，而非生成数据。 3. 信号到图像的转换作为风格化预处理：将一维振动信号转换为二维时频图（如尺度图）作为网络输入[P29, P40]，可视为一种手工的、固定的“风格化”过程，以增强特征可辨性。
- [P30] A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery
  overlap_with_our_problem: Partial Transfer Learning Formulation: Highly relevant. Our context (power/industrial systems) often involves diagnosing a subset of known faults in a new domain (e.g., a new...
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P32] Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems
  overlap_with_our_problem: Energy-based adversarial learning using an autoencoder energy discriminator to stabilize training.
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P40] A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning
  overlap_with_our_problem: SES for noise-robust feature extraction: The use of SES as a preprocessing step is highly relevant. It directly addresses the project's focus on fault diagnosis in noisy...
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P19] Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment
  overlap_with_our_problem: Tensor-based domain adaptation is relevant for handling high-dimensional sensor data in power systems and mechanical systems, as it preserves structural information. TAISL's low...
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P39] A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver
  overlap_with_our_problem: Physics-based signal decomposition for augmentation (Relevant): The method of decomposing a sensor signal into operational, fault, and noise components is a structured...
  why_it_is_not_the_same_route: 它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。
  use_position: 用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。
- [P24] Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning
  overlap_with_our_problem: Siamese Network for Few-Shot Cross-Domain Fault Diagnosis: Highly relevant. Our context involves fault diagnosis across different systems (power, industrial, mechanical) where...
  why_it_is_not_the_same_route: 它说明少标签场景成立，但没有通过生成器先补齐目标域风格故障数据。
  use_position: 用于实验设定里说明目标域标签极少的合理性，并作为少样本对比路线。

## Evidence Shortlist

### Field Framing

- [P37] A Review of Rotation Mechanical Fault Diagnosis Research Based on Deep Domain Adaptation
  supports: 用于引言/相关工作里的领域全景与方法分类，不作为直接创新性证据。
  carry_over_detail: Provides a structured review of deep DA methods specifically for rotating machinery fault diagnosis, categorizing them into three main strands. | - The paper is a review; it does not conduct original experiments or specify a primary dataset. - It references applications on rotating machinery fault diagnosis...
  not_the_same_as_our_route: 它给出的是领域方法分类，不提供可直接复现的生成式方案，也不能证明我们的方法已经被做过。

### Strong Adaptation Baselines

- [P30] A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: Proposes PATLN for partial cross-domain fault diagnosis, where the target label space is a subset of the source. | Tasks: Four partial CFD tasks (T1-T4) constructed with different working loads (0, 1, 2, 3 hp) as domains and different subsets of fault categories.
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
- [P32] Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: Introduces an energy-based discrimination strategy into adversarial transfer learning for fault diagnosis. | Tasks: 12 cross-domain tasks per mechanical dataset. 4 tasks for the electronic system.
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
- [P40] A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: Integrates SES, a domain-knowledge tool from cyclostationary analysis, into a deep learning pipeline to highlight fault features. | Most important reported quantitative results: The proposed method achieved an average classification accuracy of 99.2% ± 0.20 on balanced data. Under an imbalanced data...
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
- [P19] Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: TAISL operates without parameter tuning or model selection, simplifying practical deployment. | Most important reported quantitative results: KNN accuracy was 79.44% in one case; TAISL achieved the highest classification accuracy across all experiments...
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
- [P28] Balanced Adaptation Regularization Based Transfer Learning for Unsupervised Cross-Domain Fault Diagnosis
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: Proposes EMSE, a hand-crafted feature extraction method using multiple statistics to enhance fault feature discriminability and cross-condition similarity. | Setup: For JNU: 600, 800, 1000 RPM; fault patterns NC, IF, OF, RF. For PoliTO: 6000, 12000, 18000 RPM; fault patterns NC, IF, RF. Six transfer tasks defined per...
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。

### Generation / Augmentation Route

- [P39] A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver
  supports: 用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。
  carry_over_detail: Proposes a physics-informed, model-based data augmentation method that generates fault data for new operating conditions (speeds) by decomposing and recombining signals... | Key Quantitative Result: Using the augmented dataset (400 rpm) for training/validation, testing accuracy on real 400 rpm data was 94.67%. Training on real data from 300...
  not_the_same_as_our_route: 它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。

### Few-Shot Setting Anchor

- [P24] Cross-Category Mechanical Fault Diagnosis Based on Deep Few-Shot Learning
  supports: 用于实验设定里说明目标域标签极少的合理性，并作为少样本对比路线。
  carry_over_detail: Formulates and addresses the cross-category fault diagnosis problem where source and target components have disjoint fault categories. | Setup: For each task, experiments vary training set size (90 to 6600 sample pairs from source) and shot strategy (one-shot or five-shot support set on target). Each...
  not_the_same_as_our_route: 它说明少标签场景成立，但没有通过生成器先补齐目标域风格故障数据。

## Writing-Ready Experiment Contract

- target_setting: 按当前评估收口到“零样本/极端少样本跨域故障诊断”，默认假设是源域标签充足，目标域只有极少量故障标签，甚至只有正常数据。
- first_benchmark_to_write: 代码蓝图当前把首个基准写成 `CWRU 0hp -> 1hp` 一类的跨工况任务；论文里可以先把它写成起始验证场景，而不是最终唯一数据集承诺。
- baseline_families_to_lock: 域适应基线=[P30], [P32], [P40], [P19]；生成/增强基线=[P39]；少样本基线=[P24]；另外保留 source-only 无适配基线。
- input_representation_to_lock: 先把一维振动/电流信号切片、归一化，再转成 STFT/CWT 时频图；这是当前代码蓝图与 [P29] 共同支持的写法。
- reporting_contract: 每个 transfer task 都报告 target-domain Accuracy 和 macro-F1，不只报单一平均值；few-shot 协议按 1-shot / 3-shot / 5-shot 分开写。
- ablation_contract: 至少要写“无生成器”“去掉 cycle consistency / content-preserving 约束 / task 约束”的消融，并交代生成样本可视化或特征分布图的用途。
- scope_boundary: 为降低风险、聚焦贡献，建议将研究范围收窄： 1. 聚焦具体场景：选择一种明确的“风格”定义，例如不同负载下的振动信号频谱特征[P04, P05]。将问题具体化为“跨负载的故障振动信号风格迁移生成”。 2. 明确对比基线：将生成的风格化数据用于训练诊断模型，与以下基线严格对比：(a) 直接使用源域数据训练的模型（无迁移），(b) 主流特征对齐方法（如基于MMD[P33]或对抗训练[P30]的UDA），(c) 其他数据增强方法（如SMOTE[P25]）。 3....

## Method And Experiment Snapshot

- source_of_truth: `07_code/code_blueprint.md` 是当前方法与实验实现层面的唯一准绳；论文写作时方法描述应尽量跟它对齐。

### Training Workflow

- workflow_core: 当前蓝图把流程拆成“数据预处理 -> 风格迁移训练 -> 目标域故障数据生成 -> 目标域分类器训练”。
- anchor: 数据预处理阶段
- anchor: 输入：原始振动信号文件（如CWRU数据集）。
- anchor: 处理：运行 scripts/01_preprocess_data.py。
- anchor: 关键操作：

### Evaluation Checklist

- evaluation_core: 论文实验部分至少要对应训练入口、核心指标、消融脚本和 few-shot 协议四类工件。
- anchor: run_train.py: staged training entry point
- anchor: eval_metrics.py: target accuracy and macro-F1 on each transfer task
- anchor: eval_ablation.py: remove style/content/task constraints one by one
- anchor: few_shot_protocol.yaml: 1-shot / 3-shot / 5-shot experiment settings

## Open Blanks Before Final Draft

- 目标域设定还要最后锁死：是完全 zero-shot，还是允许每类 1/3/5 个故障样本；这会直接改变方法定位和实验表述。
- 第一批 benchmark 还要最后锁死：当前蓝图用 CWRU 跨负载只是起始场景，是否扩到 JNU / PoliTO 还没决定。
- 生成器与约束项的最终组合还没锁死：CycleGAN 式双向结构、identity/content-preserving 约束、分类约束各写到什么程度，必须以后续实现为准。
- 在本地可执行实验结果出现前，不能写任何最终性能提升、显著优于基线或确定性新颖性结论。
- keep_visible_risk: 概念定义风险：“故障风格”在现有文献中无明确定义[P03, P40]。如何形式化、量化并分离时序信号中的“内容”（故障类型）与“风格”（工况）是根本挑战。
- keep_visible_risk: 技术迁移风险：风格迁移技术（如CycleGAN）在计算机视觉中成熟，但直接应用于一维振动/电流信号或二维时频图的有效性未经证实。时序数据的结构性、周期性可能与图像的局部纹理特性有本质不同。
- keep_visible_risk: 价值验证风险：生成数据的最终目标是提升诊断性能。存在风险：精心设计的特征对齐方法[P31, P33]可能比生成数据再训练更简单、更有效。必须设计对比实验证明其附加价值。
- keep_visible_risk: 评估深度风险：现有研究多在标准轴承数据集（如CWRU）上验证[P33, P35, P36]，领域泛化能力存疑。新方法需在更复杂系统（如电力系统[P06, P31]）上测试。

## Source Artifact Paths

- project_manifest.json
- 02_search/search_queries.md
- 04_reading/reading_digest.md
- 05_synthesis/paper_grounded_assessment.md
- 06_ideation/route_refinement.md
- 07_code/code_blueprint.md

### Important Conversation Records

- 05_synthesis/live_assessment_dialogue.md
- 06_ideation/live_ideation_dialogue.md
- 07_code/live_code_dialogue.md
- 09_session/session_log.md

### Evidence Cards Referenced

- [P37] 04_reading/cards/37_6_full.md
- [P30] 04_reading/cards/30_36_full.md
- [P32] 04_reading/cards/32_38_full.md
- [P40] 04_reading/cards/40_9_full.md
- [P39] 04_reading/cards/39_8_full.md
- [P24] 04_reading/cards/24_30_full.md
- [P19] 04_reading/cards/19_26_full.md
- [P28] 04_reading/cards/28_34_full.md

# Paper Writing Input Packet

## Use This Packet

- 这份材料包是下游论文写作的主输入，不是论文草稿；应先按这里冻结的问题定义、方法路线、实验合同和证据边界写，再回看源文件补细节。
- 当前已经可以直接写的问题包括：研究背景、现有路线、方法缺口、拟议技术路线、实验设计合同与不能过度声称的边界。
- 当前仍需回看源文件确认的内容包括：最终 few-shot 协议、首批 benchmark 组合、具体网络/损失配置、以及尚未补齐的风格迁移相关检索盲区。
- 在没有本地可执行结果前，不能把任何计划中的实验、性能提升或新颖性结论写成既成事实。
- packet_meta: target=08_writing/writing_packet.md; dependencies=52; latest_upstream_source=02_search/search_queries.md
- project_meta: project=rl_in_roboarm_research; domain=Recovered research domain; writing_goal=Form a paper-ready research package after literature review and code planning.
- search_meta: topic_terms=robotic arm control, low-dimensional manipulators, PID control, reinforcement learning, trajectory tracking, adaptive control; task_terms=disturbance rejection, trajectory tracking, 2-DOF planar manipulator, single-task learning, joint-space control; method_terms=TD3 algorithm, gain scheduling, hybrid PID-DRL, bounded parameter adaptation, error history encoding

## Frozen Research Decisions

- decision: 论文问题设置收口为工况变化下的跨域故障诊断，不扩写成所有工业异常检测或所有生成式诊断任务。
  status: frozen
  basis: Scope Framing + project_manifest.json + paper_grounded_assessment.md
  why_this_matters_for_paper: 下游写作应围绕“跨域故障诊断”展开问题、数据和实验，不要再扩域。
- decision: 当前保留的核心技术路线是“先生成目标域风格的故障样本，再训练目标域诊断器”，而不是仅做特征对齐。
  status: frozen
  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md
  why_this_matters_for_paper: 方法章节要写成 generation-plus-diagnosis pipeline，而不是通用迁移学习框架。
- decision: 文献对比必须至少覆盖域适应基线 [P12], [P15]、生成/增强路线 [P27], [P17]，以及少样本设定锚点 [P07]。
  status: frozen
  basis: Assessment Decisions + paper_grounded_assessment.md + code_blueprint.md
  why_this_matters_for_paper: 相关工作与实验比较都要围绕这三类路线组织，而不是只挑一类基线。
- decision: 目标域数据假设仍按“零样本或极端少样本”来写，但 zero-shot 与 1/3/5-shot 的最终版本还未锁死。
  status: working_hypothesis
  basis: Assessment Decisions + Writing Notes + paper_grounded_assessment.md + [P07]
  why_this_matters_for_paper: 引言、方法、实验都可以先按极端少样本写，但必须保留最终协议待定的边界。
- decision: 输入表征当前按“原始信号 -> 切片/归一化 -> STFT/CWT 时频图”冻结，后续风格迁移和分类都围绕这一表示。
  status: frozen
  basis: Code Decisions + code_blueprint.md + [P12], [P15]
  why_this_matters_for_paper: 方法实现、图示和实验输入说明要保持同一口径。
- decision: 当前允许写入论文主线的方法收口是：为降低风险并提升潜在贡献，建议将研究方向收窄至一个具体任务、具体挑战与具体技术路径的结合点。例如： - 任务聚焦：选择“精密轴孔装配”或“柔性线缆插接”作为核心任务，而非泛泛的“抓取放置”。 - 挑战聚焦：明确主要攻克“存在尺寸公差和摩擦不确定性的零样本sim-to-real迁移”或“从少量人类演示中快速学习新装配技能”。 - 技术聚焦：基于本地证据，设计一个结合多模态感知（视觉+力觉）[P29]、人在回路校正[P27]与课程学习[P02]的分层DRL框架，并系统评估其相对于单纯域随机化[P19]或纯仿真训练策略的性能优势。
  status: frozen
  basis: Ideation Decisions + route_refinement.md + paper_grounded_assessment.md
  why_this_matters_for_paper: 下游写作应继承这条收口路线，不要重新发散到多条备选方案。
- decision: 训练与评估流程以代码蓝图为唯一实现锚点，当前最直接的执行抓手是：### Training Stages - 初始化阶段：train.py 加载 env.yaml、train.yaml、eval.yaml，分别独立构造训练环境与评估环境；二者不能共享同一个 dynamics 或 pid 实例，以避免隐藏状态串扰。 - 环境阶段：训练环境使用保守的 6 维增益调节动作空间，环境内部负责归一化动作到物理增益的映射、正值约束、anti-windup、奖励计算与异常终止保护。 - 交互阶段：当 t <...
  status: frozen
  basis: Code Decisions + code_blueprint.md
  why_this_matters_for_paper: 方法与实验部分都必须与代码蓝图一致，避免写出脱离实现计划的描述。

## One-Page Storyline

- local_evidence_scope: pdf_count=59, parsed_count=76, note_card_count=38, assessment_ready=True
- research_target: 根据项目简报中“已恢复”的领域和初始想法，并结合本地文献中反复出现的主题，待评估的核心想法可推断为：应用深度强化学习（DRL）解决机械臂的运动控制（如轨迹跟踪）或操作任务（如抓取放置、装配），并处理仿真到现实迁移、环境扰动或多任务学习等挑战。这是一个宽泛的研究方向，而非一个具体、新颖的算法或问题定义。
- literature_status: 宽泛的“用DRL控制机械臂”这一想法已被大量探索，本地证据也证实了这一点。然而，针对上述“潜在缺口”中任何一个具体、定义清晰的问题（例如：“开发一个能处理多种轴孔装配变体的多模态DRL框架，并在真实工业机械臂上验证其零样本迁移能力”），本地证据并未表明已有完全成熟或性能优越的解决方案。现有研究在任务复杂性、系统性验证或泛化能力方面通常存在局限[P27][P29][P33]。因此，该方向仍有深入研究的空间，但必须将想法显著具体化和聚焦。
- gap_to_claim: 基于本地证据，潜在的研究缺口可能存在于： 1. 面向工业级复杂操作任务的系统性DRL解决方案：现有直接证据多针对相对基础的轨迹跟踪或简单抓放[P04][P18][P30]，缺乏对高精度、接触丰富的典型工业任务（如轴孔装配、线束插接）的深入探索。尽管[P27]和[P29]涉及装配，但其系统复杂性和泛化能力的证据尚不充分[P27][P29]。 2. 可泛化的多任务与技能组合框架：虽然有多任务学习的相关研究[P18][P34][P36]，但缺乏一个在机械臂操控领域被验证的、能够有效学习并组合多种基本技能（如拧、插、压）以完成复杂作业的通用框架。 3. 在不确定性下的鲁棒与自适应策略：尽管多篇文献提及扰动[P04]和环境变化[P09][P10]，但针对机械臂在非结构化环境中（存在物体位置、形状、摩擦系数等不确定性）的零样本或小样本自适应能力，本地证据提供的成功案例有限。 4. 仿真到现实迁移在精密操作中的有效验证：[P31]综述指出通用仿真器对专业机器人可能不准确[P31]。对于依赖精确接触力控制的装配任务，现有sim-to-real方法（如域随机化）的有效性在本地证据中缺乏强有力的实证支持。
- proposed_route: 为降低风险并提升潜在贡献，建议将研究方向收窄至一个具体任务、具体挑战与具体技术路径的结合点。例如： - 任务聚焦：选择“精密轴孔装配”或“柔性线缆插接”作为核心任务，而非泛泛的“抓取放置”。 - 挑战聚焦：明确主要攻克“存在尺寸公差和摩擦不确定性的零样本sim-to-real迁移”或“从少量人类演示中快速学习新装配技能”。 - 技术聚焦：基于本地证据，设计一个结合多模态感知（视觉+力觉）[P29]、人在回路校正[P27]与课程学习[P02]的分层DRL框架，并系统评估其相对于单纯域随机化[P19]或纯仿真训练策略的性能优势。
- value_if_validated: 基于现有本地证据，对该研究方向做出谨慎乐观的评估。乐观之处在于，DRL已被证明是解决机械臂控制问题的一种可行工具，且在sim-to-real迁移、混合架构等方面积累了可借鉴的技术路径[P04][P27][P31]。谨慎之处在于，该领域已不是蓝海，简单的“应用DRL”缺乏新颖性。研究的价值将高度依赖于所解决任务的具体性、复杂性，以及所提方法在样本效率、鲁棒性、泛化能力或部署简易性上相对于现有局部基线（如[P04], [P27], [P29]）的明确提升。
- primary_evidence_labels: [P31], [P12], [P15], [P27], [P17]

### Contribution Candidates

- Reframe cross-domain fault diagnosis from pure feature alignment toward explicit target-domain fault sample generation under working-condition shift.
- Present a writeable method story that links style-transfer-based sample generation to downstream target-domain diagnosis rather than treating generation and diagnosis as separate ideas.
- Benchmark the route against domain adaptation, data augmentation, and few-shot baselines under limited target-domain data rather than only reporting one family of baselines.

## Claim-Evidence Map For Downstream Writing

- downstream_claim: 本研究收敛于一个具体的研究路线：面向2-DOF平面机械臂的扰动轨迹跟踪任务，采用有界增益自适应的PID-TD3混合控制方法。
  use_in_sections: Introduction, Method
  basis: Ideation Decisions（用户正式采纳该路线），Session Milestones（研究路线已最终确定并冻结）
  do_not_overclaim: 仅声明这是一个具体化的研究方案，不声称其新颖性或优越性；不涉及多任务、复杂训练技巧或仿真到现实迁移。
- downstream_claim: 本工作的核心方法是设计一个混合控制架构，其中底层为PID控制器提供基础稳定性，上层TD3策略在线、有界地调节各关节的PID增益以应对扰动。
  use_in_sections: Method
  basis: Ideation Decisions（采纳“传统控制器保底+强化学习自适应增强”层级框架），[P25]（提供了“DRL调节PID增益”混合架构的核心思想与关节独立调节概念）
  do_not_overclaim: 方法是[P25]思想的实例化与简化（限定于2-DOF、有界动作）；不声称发明了混合架构，仅说明在本任务上的具体设计与实现。
- downstream_claim: 策略的状态空间设计融合了当前关节状态、跟踪误差、误差积分以及短时误差历史，旨在为策略提供更丰富的系统动态信息。
  use_in_sections: Method
  basis: Ideation Decisions（状态包含误差历史），[P04]（在机械臂轨迹跟踪中使用误差状态设计），[P10]（提供了在状态中使用历史信息以提升性能的思路）
  do_not_overclaim: 状态设计是现有思路（误差状态、历史信息）的组合应用，并非创新组件；不涉及多模态感知或复杂特征提取。
- downstream_claim: 实验将系统比较固定PID控制器、纯TD3力矩输出控制以及本工作提出的PID-TD3增益调节混合方法在多种扰动下的性能。
  use_in_sections: Experiments
  basis: Route Refinement（实验层次划分：先比较三条主基线），Code Decisions（蓝图中的`scripts/run_baselines.py`用于比较三条主基线）
  do_not_overclaim: 实验对比范围明确限定于上述三条基线；不承诺与文献[P27]、[P31]等中的复杂方法（如HER、BC、域随机化）进行对比。
- downstream_claim: 本工作的贡献边界明确排除对仿真到现实迁移、多任务学习、以及复杂样本效率技巧（如HER、BC）的探索，以保持原型聚焦与简洁。
  use_in_sections: Introduction, Conclusion
  basis: Route Refinement（明确排除多任务学习、sim-to-real迁移、HER、BC等复杂模块），Assessment Decisions（用户建议优先建立混合架构主框架，其他作为后续增强模块）
  do_not_overclaim: 清晰界定本工作的局限与范围，承认未解决sim-to-real等更广泛挑战；不泛化声称方法适用于迁移或多任务场景。

## Section-by-Section Writing Inputs

### Introduction

- write: 先把工况变化导致的跨域故障诊断难题写清楚，再明确目标域标签极少时传统监督诊断难以直接迁移。
  basis: paper_grounded_assessment.md + [P31], [P12], [P15], [P27], [P17]
  boundary: 不要把问题泛化成所有工业异常检测，也不要提前引入未锁定的数据集细节。
- write: 用本地文献梳理现有两条主路线，指出它们分别是“特征对齐的域适应”和“规则/仿真式增强”，并由此引出本地语料中的方法缺口。
  basis: paper_grounded_assessment.md + [P31], [P12], [P15] + [P27], [P17]
  boundary: 只能写成“当前本地语料未直接看到”，不能写成全球首次或绝对空白。
- write: 用一小段话收口到我们的研究主张，即通过生成式风格迁移显式合成目标域风格故障数据，以服务极端少样本跨域诊断。
  basis: route_refinement.md + paper_grounded_assessment.md + code_blueprint.md
  boundary: 不要把贡献写成新的通用理论，重点写成方法路线和场景价值。

### Related Work

- write: 单列一段综述域适应路线，强调其主要在特征空间对齐源域与目标域，而不显式生成目标域故障样本。
  basis: [P31], [P12], [P15]
  boundary: 不要把域映射或对抗迁移误写成数据生成方法。
- write: 单列一段综述数据增强/仿真路线，说明其能增加样本但通常不等于“保留故障内容、改变目标域风格”的跨域翻译。
  basis: [P27], [P17]
  boundary: 不能忽略这类方法的价值，应写成与我们路线不同而不是更低级。
- write: 用少样本文献作为场景锚点，说明目标域标签稀缺是合理设定，但它们并未自动填补显式生成路线的缺口。
  basis: [P07] + paper_grounded_assessment.md
  boundary: 不要把 few-shot 文献直接写成我们方法的先行工作。

### Method

- write: 先用一段总览把方法写成“时频表征 -> 风格迁移生成 -> 目标域诊断器训练”的整体管道。
  basis: code_blueprint.md + 为降低风险并提升潜在贡献，建议将研究方向收窄至一个具体任务、具体挑战与具体技术路径的结合点。例如： - 任务聚焦：选择“精密轴孔装配”或“柔性线缆插接”作为核心任务，而非泛泛的“抓取放置”。 - 挑战聚焦：明确主要攻克“存在尺寸公差和摩擦不确定性的零样本sim-to-real迁移”或“从少量人类演示中快速学习新装配技能”。 -...
  boundary: 不要写成泛化的迁移学习框架，要突出显式生成目标域故障样本。
- write: 解释为什么先把一维振动/电流信号变成 STFT/CWT 等时频图，再进行图像式风格迁移与分类。
  basis: code_blueprint.md + [P12], [P15], [P25]
  boundary: 不要把输入表示写成已经最终锁死的唯一版本，除非代码蓝图已明确。
- write: 把损失函数和训练约束写成“为保持故障语义、实现风格迁移、服务下游诊断”三层目标，并解释分类器如何使用生成样本。

  basis: code_blueprint.md + paper_grounded_assessment.md
  boundary: 未在代码蓝图或重要会话中出现的模块、损失项、架构细节不要自行补写。
- writing_anchor:
  初始化阶段：train.py 加载 env.yaml、train.yaml、eval.yaml，分别独立构造训练环境与评估环境；二者不能共享同一个 dynamics 或 pid 实例，以避免隐藏状态串扰。
  环境阶段：训练环境使用保守的 6 维增益调节动作空间，环境内部负责归一化动作到物理增益的映射、正值约束、anti-windup、奖励计算与异常终止保护。
  交互阶段：当 t < start_steps 时使用随机动作填充缓冲区；之后切换为带高斯噪声的 TD3 策略动作。默认将 update_after 设为 start_steps，以便训练逻辑更直观；如需更早学习，可在配置中单独覆盖。
  更新阶段：仅当 t >= update_after、len(buffer) >= batch_size 且 t % update_every == 0 时触发梯度更新；每次更新循环执行 gradient_steps 次 agent.update(batch)，避免把 gradient_steps 再重复传入 update() 接口。

### Experiments

- write: 先把实验场景写成跨工况的极端少样本诊断协议，明确源域标签充足、目标域标签极少，并写清 source-target task 的组织方式。
  basis: code_blueprint.md + paper_grounded_assessment.md + [P07]
  boundary: zero-shot 与 1/3/5-shot 的最终协议若未锁死，应写成当前计划而非最终定稿。
- write: 明确比较三类基线：域适应、数据增强/仿真、few-shot/少样本路线，并补一个 source-only 无适配基线。
  basis: [P12], [P15] + [P27], [P17] + [P07]
  boundary: 不要只写对自己有利的对比对象，也不要虚构本地未出现的强基线。
- write: 把指标、消融、可视化和 few-shot 敏感性分析写成必须完成的实验合同，而不是已经得到的结果描述。
  basis: code_blueprint.md + paper_grounded_assessment.md
  boundary: 在本地没有可执行实验结果前，不要写任何最终性能结论。
- writing_anchor:
  scripts/evaluate.py：评估主入口，负责加载 env.yaml、eval.yaml 与指定检查点，实例化独立 PIDTD3TwoDOFEnv，并运行无噪声策略。
  src/utils/metrics_evaluator.py：统一指标计算模块，负责逐步累计、单回合收口与跨回合汇总，并支持 N/A 指标处理。
  scripts/run_baselines.py：复用统一评估入口比较固定 PID、纯 TD3 力矩输出和 PID+TD3 增益调节三条主基线。
  scripts/run_ablation_study.py：围绕主方法复用统一评估流程，运行关键消融并输出与主实验同口径的结果文件。
  跟踪性能：按关节优先报告 RMSE、MAE、最大超调量、调整时间和稳态误差；其中超调量、调整时间和稳态误差必须由 steady_state_error_band 与 steady_state_window 参数化。

## Closest Prior Routes To Cite

- route_summary: 在本地证据中，与上述想法最接近的现有技术路径包括： 1. 顺序训练DDPG用于抗扰轨迹跟踪：[P04]提出使用顺序训练策略的DDPG来增强机械臂3D轨迹跟踪的扰动抑制能力[P04]。 2. 人在回路的仿真到现实迁移策略：[P27]针对机器人装配任务，提出一种通过人类遥操作收集校正数据，从而将仿真训练的策略适配到真实机器人的框架[P27]。 3. 多模态融合的装配框架：[P29]设计了一个分层框架，融合视觉和力觉信息，并使用DRL进行装配策略学习[P29]。 4. DRL-PID混合优化：[P25]结合粒子群优化（PSO）和DRL对机械臂轨迹跟踪的PID控制器进行离线和在线优化[P25]。
- [P12] Human-Guided Reinforcement Learning With Sim-to-Real Transfer for Autonomous Navigation
  overlap_with_our_problem: Human-in-the-loop RL for Sim-to-Real and Fine-Tuning: Highly relevant. The framework provides a structured way to inject human expertise during simulation training and...
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P15] Deep Reinforcement Learning For A Four Degree Of Freedom Robot Arm Accelerated By Human Demonstration
  overlap_with_our_problem: Human Demonstrations for Sample Efficiency: Directly relevant. Shows a clear path to accelerate RL training for robotic manipulation tasks like pick-and-place, reducing the...
  why_it_is_not_the_same_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
  use_position: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
- [P27] Human-in-the-loop sim-to-real transfer policy for robotic assembly via reinforcement learning
  overlap_with_our_problem: Combining HER and BC for sparse-reward manipulation.
  why_it_is_not_the_same_route: 它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。
  use_position: 用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。
- [P07] The Power of Input: Benchmarking Zero-Shot Sim-to-Real Transfer of Reinforcement Learning Control Policies for Quadrotor Control
  overlap_with_our_problem: Relevance of Input Configuration Benchmarking: Highly relevant. The finding that redundant or poorly chosen observations harm policy learning and transfer directly applies to...
  why_it_is_not_the_same_route: 它说明少标签场景成立，但没有通过生成器先补齐目标域风格故障数据。
  use_position: 用于实验设定里说明目标域标签极少的合理性，并作为少样本对比路线。

## Evidence Shortlist

### Field Framing

- [P31] A Survey of Sim-to-Real Transfer Techniques Applied to Reinforcement Learning for Bioinspired Robots
  supports: 用于引言/相关工作里的领域全景与方法分类，不作为直接创新性证据。
  carry_over_detail: A structured framework categorizing sim-to-real transfer techniques for RL in bioinspired robotics. | Reported quantitative results: Balancing an inverted pendulum on Apollo robot required 7 iterations; a 4-DoF arm point-reaching took <10 iterations; a six-legged...
  not_the_same_as_our_route: 它给出的是领域方法分类，不提供可直接复现的生成式方案，也不能证明我们的方法已经被做过。

### Strong Adaptation Baselines

- [P12] Human-Guided Reinforcement Learning With Sim-to-Real Transfer for Autonomous Navigation
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: A comprehensive human-guided RL framework (Multi-Hug RL) that amalgamates human-in-the-loop exploration, reward shaping, experience replay, and learning objectives. | In simulation, the proposed method achieved 98% success rate and 9.4±2.9s reaching time, outperforming all baselines.
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。
- [P15] Deep Reinforcement Learning For A Four Degree Of Freedom Robot Arm Accelerated By Human Demonstration
  supports: 用于相关工作中的强域适应基线，也用于实验对比里的“只做特征对齐”路线。
  carry_over_detail: Demonstrates accelerated DRL training for a 4-DOF robot arm by integrating human demonstration data. | - Robots: PhantomX Reactor (ArbotiX) and Dobot Magician (for transfer tests). - Task: Reaching to randomly generated target positions. - Training: 5,000 episodes in...
  not_the_same_as_our_route: 它通过特征对齐或迁移训练解决跨域诊断，不显式生成 target-style fault samples。

### Generation / Augmentation Route

- [P27] Human-in-the-loop sim-to-real transfer policy for robotic assembly via reinforcement learning
  supports: 用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。
  carry_over_detail: A combined DDPG+HER+BC algorithm for efficient learning in sparse-reward assembly tasks. | Simulation: MuJoCo environment with a 6-DOF UR5 arm and two-finger gripper. Task: gear assembly onto a shaft.
  not_the_same_as_our_route: 它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。
- [P17] Sim-to-Real Transfer of Deep Reinforcement Learning Agents for Online Coverage Path Planning
  supports: 用于相关工作里的数据生成/增强路线，并作为“生成但非风格迁移”对比。
  carry_over_detail: A continuous deep RL formulation for online CPP with a multi-scale frontier map observation space and a TV-based reward. | Simulation Training: Soft Actor-Critic (SAC) with 2-8M iterations, batch size 256, replay buffer 5e5, learning rate 2e-5. Three task settings: omnidirectional...
  not_the_same_as_our_route: 它依赖物理/规则驱动的数据增强，而不是学习式的内容-风格解耦与跨域翻译。

### Few-Shot Setting Anchor

- [P07] The Power of Input: Benchmarking Zero-Shot Sim-to-Real Transfer of Reinforcement Learning Control Policies for Quadrotor Control
  supports: 用于实验设定里说明目标域标签极少的合理性，并作为少样本对比路线。
  carry_over_detail: Empirically demonstrates that providing redundant information (like full attitude R and angular velocity ω together) can degrade the sim-to-real transfer performance of... | From Table I: Tracking errors varied by configuration. For example, in Hovering, {e_W,R,ω,u} had errors (Px=5.0, Py=6.9, Pz=2.1, Pc=4.6 cm) while a PID baseline...
  not_the_same_as_our_route: 它说明少标签场景成立，但没有通过生成器先补齐目标域风格故障数据。

### Other Relevant Evidence

- [P25] Optimization of PID Controller for Robotic Arm Tracking Using Particle Swarm Optimization and Deep Reinforcement Learning
  supports: 用于补充说明当前路线与已有工作的边界。
  carry_over_detail: Proposes a hybrid controller combining PSO for global offline optimization and DRL for online adaptation. Demonstrates the approach on a 5-DOF arm model, showing it... | Key Quantitative Results: The hybrid PID-PSO-DRL method achieved RMSE improvements over fixed PID ranging from 41.02% to 48.32% across all joints. Specific RMSE values...
  not_the_same_as_our_route: 它与当前路线相邻，但还不是“生成式风格迁移 + 目标域故障样本合成”的同一路径。
- [P35] Multi-Task Deep Reinforcement Learning for Terahertz NOMA Resource Allocation With Hybrid Discrete and Continuous Actions
  supports: 用于补充说明当前路线与已有工作的边界。
  carry_over_detail: A multi-task DRL framework designed for hybrid discrete-continuous action spaces in resource allocation. | With 10 beams, DISCO achieved 1.47 Tbps throughput, outperforming the greedy algorithm (1.31 Tbps) by 12.7% and the proportional fairness method (1.34 Tbps) by 9.7%.
  not_the_same_as_our_route: 它与当前路线相邻，但还不是“生成式风格迁移 + 目标域故障样本合成”的同一路径。

## Writing-Ready Experiment Contract

- target_setting: 按当前评估收口到“零样本/极端少样本跨域故障诊断”，默认假设是源域标签充足，目标域只有极少量故障标签，甚至只有正常数据。
- first_benchmark_to_write: 代码蓝图当前把首个基准写成 `CWRU 0hp -> 1hp` 一类的跨工况任务；论文里可以先把它写成起始验证场景，而不是最终唯一数据集承诺。
- baseline_families_to_lock: 域适应基线=[P12], [P15]；生成/增强基线=[P27], [P17]；少样本基线=[P07]；另外保留 source-only 无适配基线。
- input_representation_to_lock: 先把一维振动/电流信号切片、归一化，再转成 STFT/CWT 时频图；这是当前代码蓝图与 [P29] 共同支持的写法。
- reporting_contract: 每个 transfer task 都报告 target-domain Accuracy 和 macro-F1，不只报单一平均值；few-shot 协议按 1-shot / 3-shot / 5-shot 分开写。
- ablation_contract: 至少要写“无生成器”“去掉 cycle consistency / content-preserving 约束 / task 约束”的消融，并交代生成样本可视化或特征分布图的用途。
- scope_boundary: 为降低风险并提升潜在贡献，建议将研究方向收窄至一个具体任务、具体挑战与具体技术路径的结合点。例如： - 任务聚焦：选择“精密轴孔装配”或“柔性线缆插接”作为核心任务，而非泛泛的“抓取放置”。 - 挑战聚焦：明确主要攻克“存在尺寸公差和摩擦不确定性的零样本sim-to-real迁移”或“从少量人类演示中快速学习新装配技能”。 -...

## Method And Experiment Snapshot

- source_of_truth: `07_code/code_blueprint.md` 是当前方法与实验实现层面的唯一准绳；论文写作时方法描述应尽量跟它对齐。
- prototype_scope_excerpt: ### Prototype Tree ### File Responsibilities - configs/env.yaml 聚合机械臂动力学、PID 初值、参考轨迹、扰动类型、关节/速度/力矩约束，以及 k、control_dt、sim_dt、i_max 等环境核心参数。 - configs/train.yaml 聚合训练器、智能体和缓冲区参数，至少包括 start_steps、update_after、update_every、gradient_steps、batch_size、actor_lr、critic_lr、eval_freq、save_freq。 - configs/eval.yaml...

### Training Workflow

- workflow_core: 当前蓝图把流程拆成“数据预处理 -> 风格迁移训练 -> 目标域故障数据生成 -> 目标域分类器训练”。
- anchor: 初始化阶段：train.py 加载 env.yaml、train.yaml、eval.yaml，分别独立构造训练环境与评估环境；二者不能共享同一个 dynamics 或 pid 实例，以避免隐藏状态串扰。
- anchor: 环境阶段：训练环境使用保守的 6 维增益调节动作空间，环境内部负责归一化动作到物理增益的映射、正值约束、anti-windup、奖励计算与异常终止保护。
- anchor: 交互阶段：当 t < start_steps 时使用随机动作填充缓冲区；之后切换为带高斯噪声的 TD3 策略动作。默认将 update_after 设为 start_steps，以便训练逻辑更直观；如需更早学习，可在配置中单独覆盖。
- anchor: 更新阶段：仅当 t >= update_after、len(buffer) >= batch_size 且 t % update_every == 0 时触发梯度更新；每次更新循环执行 gradient_steps 次 agent.update(batch)，避免把 gradient_steps 再重复传入 update() 接口。

### Evaluation Checklist

- evaluation_core: 论文实验部分至少要对应训练入口、核心指标、消融脚本和 few-shot 协议四类工件。
- anchor: scripts/evaluate.py：评估主入口，负责加载 env.yaml、eval.yaml 与指定检查点，实例化独立 PIDTD3TwoDOFEnv，并运行无噪声策略。
- anchor: src/utils/metrics_evaluator.py：统一指标计算模块，负责逐步累计、单回合收口与跨回合汇总，并支持 N/A 指标处理。
- anchor: scripts/run_baselines.py：复用统一评估入口比较固定 PID、纯 TD3 力矩输出和 PID+TD3 增益调节三条主基线。
- anchor: scripts/run_ablation_study.py：围绕主方法复用统一评估流程，运行关键消融并输出与主实验同口径的结果文件。
- anchor: 跟踪性能：按关节优先报告 RMSE、MAE、最大超调量、调整时间和稳态误差；其中超调量、调整时间和稳态误差必须由 steady_state_error_band 与 steady_state_window 参数化。

## Open Blanks Before Final Draft

- 目标域设定还要最后锁死：是完全 zero-shot，还是允许每类 1/3/5 个故障样本；这会直接改变方法定位和实验表述。
- 第一批 benchmark 还要最后锁死：当前蓝图用 CWRU 跨负载只是起始场景，是否扩到 JNU / PoliTO 还没决定。
- 生成器与约束项的最终组合还没锁死：CycleGAN 式双向结构、identity/content-preserving 约束、分类约束各写到什么程度，必须以后续实现为准。
- 在本地可执行实验结果出现前，不能写任何最终性能提升、显著优于基线或确定性新颖性结论。
- keep_visible_risk: 领域直接证据薄弱风险：本地文献中与机械臂直接相关的高质量研究占比较低，大量证据来自其他运动平台，其方法迁移存在不确定性[P07][P09][P22]。
- keep_visible_risk: 创新性风险：若不能明确界定一个现有局部证据未充分解决的具体问题，工作极易被视为对已知方法（如DDPG、PPO、域随机化）在另一个类似任务上的简单应用，缺乏贡献。
- keep_visible_risk: 仿真到现实鸿沟风险：这是本地证据公认的挑战[P06][P31]。对于精密操作任务，仿真建模误差可能极大，导致训练策略无法直接部署，而实物训练成本高昂且不安全。
- keep_visible_risk: 实验复现与对比风险：多篇本地文献的笔记卡片显示其缺乏详细的实验设置、基线对比或可复现代码[P13][P30]，这增加了后续工作对其进行公平比较和实质性超越的难度。

## Source Artifact Paths

- project_manifest.json
- 02_search/search_queries.md
- 04_reading/reading_digest.md
- 05_synthesis/paper_grounded_assessment.md
- 06_ideation/route_refinement.md
- 07_code/code_blueprint.md
- 08_writing/writing_packet.md

### Important Conversation Records

- 01_scoping/live_scope_dialogue.md
- 02_search/live_search_refinement.md
- 05_synthesis/live_assessment_dialogue.md
- 06_ideation/live_ideation_dialogue.md
- 07_code/live_code_dialogue.md
- 08_writing/live_writing_dialogue.md
- 09_session/session_log.md

### Evidence Cards Referenced

- [P31] 04_reading/cards/31_a-survey-of-sim-to-real-transfer-techniques-applied-to-reinforcement.md
- [P12] 04_reading/cards/12_human-guided-reinforcement-learning-with-sim-to-real-transfer-for.md
- [P15] 04_reading/cards/15_deep-reinforcement-learning-for-a-four-degree-of-freedom-robot-arm.md
- [P27] 04_reading/cards/27_human-in-the-loop-sim-to-real-transfer-policy-for-robotic-assembly-via.md
- [P07] 04_reading/cards/07_the-power-of-input-benchmarking-zero-shot-sim-to-real-transfer-of.md
- [P25] 04_reading/cards/25_optimization-of-pid-controller-for-robotic-arm-tracking-using-particle.md
- [P35] 04_reading/cards/35_multi-task-deep-reinforcement-learning-for-terahertz-noma-resource.md
- [P17] 04_reading/cards/17_sim-to-real-transfer-of-deep-reinforcement-learning-agents-for-online.md

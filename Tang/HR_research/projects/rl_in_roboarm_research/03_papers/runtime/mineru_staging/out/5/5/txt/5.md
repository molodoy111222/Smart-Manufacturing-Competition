# Advanced Multi-task Reinforcement Learning Utilising Task-Adaptive Episodic Memory with Hypernetwork Integration

Prasanna Kumar R   
Computer Science and Engineering   
Amrita Vishwa Vidyapeetham   
School of Computing, Chennai   
kumarprasanna.r $@$ gmail.com Prasanna Kumar B G   
Computer Science and Engineering Amrita Vishwa Vidyapeetham School of Computing, Chennai.   
bgprasannakuma $2 3 1 @$ gmail.com   
Sri Ramakrishna Prabhu A   
Computer Science and Engineering   
Amrita Vishwa Vidyapeetham   
School of Computing, Chennai.   
krishna.ad1 $7 2 9 @$ gmail.com

Yash Upadhyay Computer Science and Engineering Amrita Vishwa Vidyapeetham School of Computing, Chennai. yash1532002@gmail.com

Nunna Vishnu Teja   
Computer Science and Engineering   
Amrita Vishwa Vidyapeetham   
School of Computing, Chennai.   
nunna.teja7 $@$ gmail.com

Penta Aravinda Swamy Computer Science and Engineering Amrita Vishwa Vidyapeetham School of Computing, Chennai. aravindswamy $_ { 0 4 5 @ }$ gmail.com

Abstract—In deep reinforcement learning, sampling inefficiency is addressed by mimicking human learning which leverages past experiences stored in the hippocampus. Integrating this idea, the proposed approach utilizes a task-conditioned hypernetwork retrieval network with MobileNet for feature extraction from past experiences. Furthermore, BERT was integrated for advanced natural language understanding, enabling our DRL agents to better interpret and act upon language-based tasks. This approach ensures dynamic adaptability and fosters a more efficient collaboration between retrieval and decisionmaking processes. Evaluation in MiniGrid demonstrates that the proposed method outperforms strong baselines, showing significant advancements in deep reinforcement learning with natural language processing capabilities. This advancement not only marks progress in sampling efficiency but also opens new avenues for multi-task learning, paving the way for more intelligent, autonomous AI systems.

Index Terms—Deep Reinforcement Learning, Episodic Memory, Hypernetwork, Multi-task Learning, Bidirectional Encoder Representations from Transformers

# I. INTRODUCTION

Deep reinforcement learning has performed excellently in various applications, from gaming to robotic control and manipulation. The tremendous data inefficiency of such systems, which necessitates millions of contacts with the environment, is a significant disadvantage in contrast to human skill learning. Humans rely on their hippocampus to remember past events and inform current decisions [1]. The hippocampus links the brain’s decision-making system and long-term memory to tailor retrieval methods to specific activities. An adaptive memory retrieval module inspired by the hippocampus may alleviate the data inefficiency in reinforcement learning.

Research on episodic memory has recently focused on distilling past experiences into parametric models or modifying existing models to combine episodic control’s rapid convergence with reinforcement learning’s powerful generalization abilities. However, in contrast to the human hippocampus, current approaches fail to enable retrieval processes that adapt to the job as mentioned in [2]. To perform various tasks, agents must be able to modify their retrieval processes. In the study, the integration of a memory retrieval module into reinforcement learning was investigated, focusing on two key challenges: first, giving the agent a retrieval network capable of retrieving task-relevant past experiences, and second, increasing the effectiveness of the decision and retrieval networks by collaborating more effectively [3]. An innovative strategy that adapts the retrieval network based on the task being performed was put forth to overcome these problems.

Using an adaptive hypernetwork for modifying retrieval network parameters following a particular task’s demands, the first difficulty was addressed by taking inspiration from multi-task learning. To successfully synchronize recovery and choice systems, the proposed system employs a dynamic modification technique to address the second barrier. To further enhance the natural language comprehension of the proposed method, add BERT that enhances the understanding of the agent with the environment as used in [4]. The studies demonstrate appreciable performance gains by using the Actor-Critic algorithm PPO as the framework and adding the hypernetwork-based retrieval module. Notably, the suggested approach can be adapted for integration into various deepreinforcement learning methods [5]. The purpose of this paper is to propose a task-conditioned retrieval network based on hypernetworks. The dynamic modification techniques were provided to improve collaboration and integrate BERT to strengthen natural language understanding in the decision network.

The subsequent is an overview of the noteworthy contributions of this paper:

• The research proposed a novel framework integrating task-conditioned hypernetwork, MobileNet for efficient feature extraction, and BERT for enhanced natural language understanding in a Deep Reinforcement Learning approach.   
• The system outperforms baselines in the MiniGrid environment, showcasing superior sampling efficiency and decision-making in tasks.   
• The outlined approach has transformative potential for AI and autonomous systems, signaling adaptability and setting a promising direction for future research in multi-task learning and agent cognitive capabilities.

This paper is organized as follows: Section II discusses existing related works that use hypernetwork and episodic memory. Section III covered the system’s suggested approach and architecture. The findings and analysis of the proposed approach are covered in detail in Section IV of the paper, while the overall conclusion, the scope of the research, and any improvements that might be made in the future are covered in Section V.

# II. RELATED WORKS

The recent advancements in multi-task reinforcement learning, focusing on hypernetworks gave importance to improving agents’ performance in obtaining the optimal result. Hypernetworks have shown promise in improving generalization, especially in multi-tasking with a limited understanding of task-specific activities. The introduction of imitating human memory retrieval procedures by Jin et al. [6] offers a novel approach to enhance deep reinforcement learning (RL) with hypernetwork to address data inefficiency challenges. The paper done by Beck et. al [7] details how hyper networks highlight the necessity of proper initialization in multi-task RL, substantially enhancing the performance of state-of-the-art approaches. Furthermore, hypernetworks have demonstrated exceptional capabilities in zero-shot generalization, as shown in the study by Rezaei-Shoshtari et. al. [8] which leverages hypernetworks to generate weights for a policy network, allowing the agent to adapt to new tasks. Dubey et. al. [9] propose a framework for modeling time-to-event data using hyper-network-based point processes, effectively addressing challenges associated with zero-shot learning but it has limited adaptability.

Moreover, Hemati et. al. [10] introduce task-conditioned hypernetworks to solve the forgetting problems encountered during sequential training of artificial neural networks (ANNs). In a distinct avenue, Üstün et. al. [11] present an innovative approach for multi-task multilingual transfer learning utilizing hyper networks. Addressing a critical challenge in recommendation systems, Liu et. al. [12] resolve the harmful transfer problem in multi-task learning through a Deep Task-specific Bottom Representation Network (DTRN). Through this flexible approach, the bottom representation of tasks can be refined, which results in better multi-task learning within the recommendation system. Expanding the scope, Hoang et. al. [13] discuss hypernetworks in the context of multi-objective optimization problems. They propose a Pareto Front Learning framework, facilitating situationspecific decision-making by considering solution connections but having less scalability in high-dimensional problems. Yang et. al. [14] introduces a novel model that combines Deep Reinforcement Learning (DRL) with episodic memory, effectively enhancing data efficiency in decision-making tasks.

Continuing in episodic memory, Yang et. al. [15] implement a Continuous Episodic Algorithm that leverages nearest neighbor search and Gaussian noise injection for action selection in continuous spaces. This algorithm surpasses baseline models, offering a fast and computationally efficient solution but struggles with precision in highly stochastic environments. Li et. al. [16] address the pressing issue of sample inefficiency in Deep Reinforcement Learning, employing Neural Episodic Control with State Abstraction. This approach shows promise in improving sample efficiency and overcomes the limitations of previous control methods. Moreover, Humphreys et. al. [17] focus on enhancing RL agents’ performance and generalization by accessing contextual data directly from databases, thereby eliminating the need for frequent retraining. To address the challenge of minimizing regret in RL, Nguyen et. al. [18] introduce a method for finding optimal policies for each unknown task from a set of infinite horizon MDP models. Kang et. al. [19] introduce a framework for multi-objective curricula learning, which enhances the effectiveness of the learning process for challenging robotic manipulation tasks, providing a practical solution to improve RL efficiency.

PPO is a commonly used reinforcement learning method discussed in Rithani et. al. [20], gathers data iteratively and updates the policy while ensuring stability by limiting significant policy changes. This method uses a proximal objective function to constrain policy updates that ensure the training of agents for complex tasks. To improve sample efficiency, Chen et. al.[21] integrated the one-step off-policy method with Parametric Episodic Memory (PEM) using neural networks, outperforming model-free and episodic memory-based RL methods on MuJoCo continuous control tasks but has constraints in parameter updation. The proposed retrieval-augmented RL method mentioned in Goyal et. al. [22], conditioning on the entire dataset, accelerates learning and enhances performance over baseline agents in multi-task and Atari environments. In the extension of MAML, Przewiezlikowski et. al. [23] uses a trainable

Hypernetwork to manage the update process, allowing for more significant weight changes without the restriction of fixed gradient steps. Soft Actor-Critic Agent effectively understands and generalizes text-based instructions across Dravidian Languages in Paleti et. al. [24] by converting instructions to numerical representations. Hu et. al. [25] introduce Generalizable Episodic Memory (GEM) which supports implicit planning on memorized trajectories by organizing state-action values in a generalizable manner. These existing works show the importance of hypernetworks and episodic memory in DRL with challenges related to task-specific generalization and effective decision-making. This set of challenges has to be focused more on developing an advanced multi-task learning network with task-specific results.

# III. METHODOLOGY

The Hypernetwork-Enhanced Multi-task Actor-Critic (HEMAAC) method in Fig 1, which uses episodic memory and a dynamic Hypernetwork for altering the recovery system’s properties according to the assignment, promotes agent’s performance to obtain optimal result in taskspecific activities. The retrieval and decision networks are also dynamically modified to ensure they work together. Episodic Memory stores triplets: <value, state, task> or $< \ v _ { i } ^ { \mathrm { m e m } } , s _ { i } ^ { \mathrm { m e m } } , t _ { i } ^ { \mathrm { m e m } } >$ , where each component represents Monte Carlo returns, environmental states, and tasks. The main element of the method is Contextual Retrieval via Hypernetwork, which analyses $V _ { \mathrm { m e m } }$ (Episodic Memory), and Task-Responsive Parameter Adaptation (TPA) with BERT, which describes how $V _ { \mathrm { m e m } }$ Improves the agent’s learning while being trained and BERT to enhance the understanding and interpretation of natural language instructions during the training phase.

![](images/770d513cb43e2f35a8006bc49d784e70a9fe265b27f071725e355a2bf52e5645.jpg)  
Fig. 1. The Architecture of the proposed model.

# A. Contextual Retrieval via Hypernetwork

Within the architecture, the Decision Module employs MobileNet for state feature extraction, enabling the Actor

Network to predict actions and the Critic Network to estimate action values. The system uses hypernetwork to enhance the retrieval network’s adaptability across tasks which dynamically adapts parameters based on tasks and also serves as the agent’s cognitive center. Task representations include one-hot encoding and natural language descriptions that distinguish between various tasks, and provide information on task similarities. With predicted actions, the agent interacts with the environment and observes optimal reward. These results will later used in BERT-associated module to retrieve pertinent memories. By using the following equations, the produced parameters are obtained:

$$
w _ { R } , B _ { r } , w _ { d } , B _ { d } = r e s h a p e ( h y p e r n e t ( T ) )
$$

$$
\mathrm { L i n } _ { r } \cdot \mathrm { L i n } _ { d } = w _ { R } , B _ { r } , w _ { d } , B _ { d }
$$

$$
R e t = _ { r }  R E L U
$$

$$
\mathrm { D e c } = L i n _ { d }  R E L U
$$

Here $w _ { R }$ and $w _ { d }$ stand for the mass vectors for the recovery and choice systems, respectively, in the two-layer neural network known as hypernet. The biases connected to the retrieval and decision networks are represented, respectively, by $B _ { r }$ and $B _ { d }$ . Both retrieval and decision networks contain linear layers, which are referred to as $\operatorname { L i n } _ { r }$ and $\operatorname { L i n } _ { d }$ , respectively. The Retrieval network uses an attention mechanism optimized endto-end during training. Several characteristics relating to a person’s current state and episodic memory states are extracted with the aid of MobileNet. The retrieval network generates the query and keys to compute attention scores with following equations:

$$
S _ { t } ^ { e n v } = M o b i l e N e t ( S _ { t } ^ { e n v } )
$$

$$
S _ { i } ^ { m e m } = M o b i l e N e t ( S _ { i } ^ { m e m } ) , f o r i = 1 , . . . , n
$$

$$
q , k _ { 1 } , \ldots , k _ { n } = R e t ( S _ { t } ^ { e n v } , S _ { 1 , \ldots , n } ^ { m e m } )
$$

$$
a t t n = S o f t m a x ( s )
$$

$$
V _ { m e m } = a t t n ^ { T } v ^ { m e m }
$$

The terms $S _ { t } ^ { e n v }$ and $S _ { i } ^ { m e m }$ in this context can refer to two different aspects of a state: the state currently provided by the environment and the state recorded in episodic memory, respectively. $V _ { m e m }$ and $v ^ { m e m }$ are values calculated at conclusion of an episode using Monte Carlo (MC) in the sequential recall, and the MC results are stored in that memory. The taskconditioned retrieval network dynamically adjusts recovery and choice systems in response to the current task. To compute $V _ { m e m }$ , the recovery system then uses the sequential recall. The addition of $V _ { m e m }$ Modifies the depletion of the value system, which is made possible by a dynamic adjustment process. Thus, gradients are computed, sent, and used to alter the system’s variables.

![](images/30133c6c2a38cbe9b38c945b351662973a7d3ea0bea22a92cda80052fcdc3a57.jpg)  
Fig. 2. Different Model and HEMAAC (Proposed) training curves.

![](images/97dd4f9f23817031af7910764fa037b984e90e92538ba3781c48fe39167bb507.jpg)  
Fig. 3. PPO, SEMPPO, and TPA with BERT training curves.

# B. Task-Responsive Parameter Adaptation with BERT

The factor $V _ { m e m }$ of the retrieval network is used only during training. As a result of the actor-network, decisions are made during the inference process. Simultaneously, this module utilizes a BERT encoder to encode task descriptions, feeding the Task-Conditioned Hypernetwork to generate retrieval network parameters. These parameters enable the Retrieval Network to access task-relevant memories from Episodic Memory [26]. The aim is to utilize $V _ { m e m }$ The unique proposed approach considers the dynamic parameter influenced by attention scores as an auxiliary estimate. This can lead to faster network convergence. The system uses Generalized Advantage Estimation (GAE) for policy gradient computation. According to this module, the loss function is as follows.

$$
L ( V ) = ( 1 - \alpha ) \delta _ { t } ^ { 2 } + \alpha ( V _ { t } - V _ { m e m } )
$$

Here $\alpha$ and $V _ { t }$ refer to dynamic parameters determined from scores assigned to episodic memories and values computed in the current state. This sophisticated framework operates within an Interaction Cycle, initiating with the observation of the current state and task. Subsequently, the Decision Module predicts actions, interacts with the environment, and observes subsequent states and rewards. This process triggers the Hippocampus Module to retrieve pertinent memories while the Decision Module updates parameters based on these retrieved experiences, stored within the Episodic Memory for continual learning and adaptation.

TABLE I AGGREGATE AWARD FOR PAST 10K PERIODS ACROSS SIXTEEN SEASONS OF THE STATE-OF-ART MODELS.   

<table><tr><td rowspan=1 colspan=1>Task Numbers</td><td rowspan=1 colspan=1>PPO</td><td rowspan=1 colspan=1>PPO Hypernet</td><td rowspan=1 colspan=1>EMPPO-para</td><td rowspan=1 colspan=1>EMPPO random</td><td rowspan=1 colspan=1>EMPPO-more</td><td rowspan=1 colspan=1>Proposed Model</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>0.41 ±0.23</td><td rowspan=1 colspan=1>0.47 ±0.18</td><td rowspan=1 colspan=1>0.39±0.23</td><td rowspan=1 colspan=1>0.42±0.23</td><td rowspan=1 colspan=1>0.51±0.22</td><td rowspan=1 colspan=1>0.53±0.0.24</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>0.12 ±0.13</td><td rowspan=1 colspan=1>0.45 ±0.21</td><td rowspan=1 colspan=1>0.38±0.20</td><td rowspan=1 colspan=1>0.32±0.21</td><td rowspan=1 colspan=1>0.51±0.23</td><td rowspan=1 colspan=1>0.63±0.0.21</td></tr><tr><td rowspan=1 colspan=1>7</td><td rowspan=1 colspan=1>0.06 ±0.08</td><td rowspan=1 colspan=1>0.17 ±0.16</td><td rowspan=1 colspan=1>0.19±0.16</td><td rowspan=1 colspan=1>0.03±0.05</td><td rowspan=1 colspan=1>0.27±0.18</td><td rowspan=1 colspan=1>0.61±0.0.19</td></tr></table>

# IV. RESULTS AND DISCUSSION

The performance of different existing models was evaluated with standard DRL evaluation metrics such as sample efficiency and success rate using NVIDIA RTX 3090 with CUDA 10.1 version in 12th Gen Intel Core i7 laptop. In addition, the model was developed with python3 and Tensorflow 2.3. The MiniGrid environment [27], noted for its natural language instructions that improve work comprehension, was used in the suggested methodology. The range of tasks available in this setting promotes the sharing of information. All the studies were executed while maintaining constant network architectures. Environments run for 200,000 frames, with assessments occurring every 2,000 frames and 16 episodes containing random seeds. The objective is to examine aggregate award during past $1 0 \mathrm { k }$ periods to track convergence trends using training curves.

# A. Qualitative and Quantitative analysis

The approach was developed using three, five, and seven simultaneous activities in multi-tasking settings, with an episodic memory that retained information from all tasks. Four baseline algorithms were used for comparison, including PPO, PPOHypernet[7], EMPPO-para[30], and EMPPO-moe [28]. From Fig. 2, HEMAAC demonstrated significantly improved sampling efficiency and PPO performance, achieving higher episode rewards and faster convergence compared to the baselines. These benefits also grew stronger when a certain amount of work rose. HEMAAC employed a Contextual Retrieval system that enhance the variable flexibility in the retrieval network throughout various workloads, outperforming EMPPO-para and EMPPO-random.

Table 1 affirms the value of retriever updates and emphasizes the hypernetwork’s role in focusing on task-specific aspects. This makes the proposed approach promising for multi-task learning, delivering superior performance and adaptability across multiple tasks.

TABLE II AGGREGATE AWARD FOR PAST 10K PERIODS ACROSS SIXTEEN SEASONS OF THE STATE-OF-ART MODELS.   

<table><tr><td rowspan=1 colspan=1>Work</td><td rowspan=1 colspan=1>PPO</td><td rowspan=1 colspan=1>SEM-P [alpg-0.)</td><td rowspan=1 colspan=1>SEM-P [alph-0.2)</td><td rowspan=1 colspan=1>TPA with BERT</td></tr><tr><td rowspan=1 colspan=1>DoorKey</td><td rowspan=1 colspan=1>0.71 ± 0.10</td><td rowspan=1 colspan=1>0.91 ± 0.02</td><td rowspan=1 colspan=1>0.92 ± 0.01</td><td rowspan=1 colspan=1>0.95 ± 0.03</td></tr><tr><td rowspan=1 colspan=1>LavaGap</td><td rowspan=1 colspan=1>0.86± 0.06</td><td rowspan=1 colspan=1>0.80 ± 0.12</td><td rowspan=1 colspan=1>0.78 ± 0.14</td><td rowspan=1 colspan=1>0.93 ± 0.07</td></tr><tr><td rowspan=1 colspan=1>Distshift</td><td rowspan=1 colspan=1>0.91±0.02</td><td rowspan=1 colspan=1>0.91 ± 0.02</td><td rowspan=1 colspan=1>0.91 ± 0.02</td><td rowspan=1 colspan=1>0.92 ± 0.03</td></tr><tr><td rowspan=1 colspan=1>Memory</td><td rowspan=1 colspan=1>0.48± 0.24</td><td rowspan=1 colspan=1>0.50 ± 0.24</td><td rowspan=1 colspan=1>0.49 ± 0.24</td><td rowspan=1 colspan=1>0.52 ± 0.25</td></tr><tr><td rowspan=1 colspan=1>RedBlueDoor0.06±0.08</td><td rowspan=1 colspan=1>RedBlueDoor0.06±0.08</td><td rowspan=1 colspan=1>0.14 ± 0.13</td><td rowspan=1 colspan=1>0.23 ± 0.16</td><td rowspan=1 colspan=1>0.35 ± 0.19</td></tr><tr><td rowspan=1 colspan=1>Unlock</td><td rowspan=1 colspan=1>0.36± 0.15</td><td rowspan=1 colspan=1>0.92 ± 0.02</td><td rowspan=1 colspan=1>0.88 ± 0.04</td><td rowspan=1 colspan=1>0.94 ± 0.04</td></tr></table>

In Task-Responsive Parameter Adaptation (TPA) with BERT, dynamic parameter is introduced into the critical network’s loss function. In contrast with previous approaches, the proposed approach allows it to adjust dynamically based on how relevant the current state is compared to the states stored in episodic memory [29]. Numerous studies using the MiniGrid environment were carried out to assess the effectiveness of the Task-Responsive Parameter Adaptation (TPA) using BERT. In addition to SEMPPO, two variants were incorporated based on BERT, a dynamic variable . Table 2 and Fig 3 show the results of averaging the rewards for the most recent 10k periods with learning curves for Proximal Policy Optimization, SEM-PPO [30], and TPA with BERT.

The Task-Responsive Parameter Adaptation (TPA) with BERT enhances episodic memory integration in reinforcement learning. It streamlines network coordination, reduces hyperparameter fine-tuning, and boosts model efficiency and adaptability. All other models show a consistent difference in training effectiveness and the ability to adapt to new tasks compared to the proposed approach. The outcomes highlight the significant performance improvements made possible by the technique, solidifying its position as the best option for multi-task learning scenarios.

This improvement happens with the Task-Conditioned Hypernetwork that dynamically adjusts retrieval network parameters to optimize memory access for subsequent interactions, allowing efficient recall of relevant experiences. The integration of MobileNet and BERT encoding within this architecture enables a comprehensive understanding of both the current state and task, facilitating adaptive decision-making and efficient memory retrieval.

# V. CONCLUSION

The HEMAAC approach incorporates a hippocampus-like module to enhance agent decision-making, which contains Contextual Retrieval via Hypernetwork for dynamically adapting the retrieval network for task-relevant information and Task-Responsive Parameter Adaptation with BERT for active inter-retrieval and decision-making collaboration. The outcomes of the experiments clearly show that integrating this system with BERT and MobileNet considerably improves agent performance and reliability. The proposed approach was trained for highly specialized tasks which may limit its generalizability. Future research endeavors will prioritize enhancing the system’s robustness in dynamically changing environments prevalent in real-world scenarios. Comprehensive ablations validate the component efficacy, confirming a significant step forward in reinforcement learning for multi-task scenarios, improving decision-making skills, and indicating excellence across various tasks in the context of AI and autonomous systems.

# REFERENCES

[1] Wu, Guanlin, et al. "Dyna-PPO reinforcement learning with Gaussian process for the continuous action decision-making in autonomous driving." Applied Intelligence 53.13 (2023): 16893- 16907.   
[2] Beohar, Shivansh, and Andrew Melnik. "Planning with rl and episodic-memory behavioral priors." arXiv preprint arXiv:2207.01845 (2022).   
[3] Von Oswald, Johannes, et al. "Continual learning with hypernetworks." arXiv preprint arXiv:1906.00695 (2019).   
[4] Wang, Qi, Kenneth H. Lai, and Chunlei Tang. "Solving combinatorial optimization problems over graphs with BERT-Based Deep Reinforcement Learning." Information Sciences 619 (2023): 930-946.   
[5] Gurusamy, Bharathi Mohan, Prasanna Kumar Rengarajan, and Parthasarathy Srinivasan. "A hybrid approach for text summarization using semantic latent Dirichlet allocation and sentence concept mapping with transformer." International Journal of Electrical and Computer Engineering (IJECE) 13.6 (2023): 6663-6672.   
[6] Jin, Yonggang, et al. "Deep Reinforcement Learning with Multitask Episodic Memory Based on Task-Conditioned Hypernetwork." arXiv preprint arXiv:2306.10698 (2023).   
[7] Beck, Jacob, et al. "Hypernetworks in meta-reinforcement learning." Conference on Robot Learning. PMLR, 2023.   
[8] Rezaei-Shoshtari, Sahand, et al. "Hypernetworks for zero-shot transfer in reinforcement learning." Proceedings of the AAAI Conference on Artificial Intelligence. Vol. 37. No. 8. 2023.   
[9] Dubey, Manisha, P. K. Srijith, and Maunendra Sankar Desarkar. "Time-to-Event Modeling with Hypernetwork based Hawkes Process." Proceedings of the 29th ACM SIGKDD Conference on Knowledge Discovery and Data Mining. 2023.   
[10] Hemati, Hamed, et al. "Partial Hypernetworks for Continual Learning." arXiv preprint arXiv:2306.10724 (2023).   
[11] Üstün, Ahmet, et al. "Hyper-X: A unified hypernetwork for multi-task multilingual transfer." arXiv preprint arXiv:2205.12148 (2022).   
[12] Liu, Qi, et al. "Deep Task-specific Bottom Representation Network for Multi-Task Recommendation." Proceedings of the 32nd ACM International Conference on Information and Knowledge Management. 2023.   
[13] Hoang, Long P., et al. "Improving pareto front learning via multi-sample hypernetworks." Proceedings of the AAAI Conference on Artificial Intelligence. Vol. 37. No. 7. 2023.   
[14] Yang, Zhao, et al. "Two-Memory Reinforcement Learning." arXiv preprint arXiv:2304.10098 (2023).   
[15] Yang, Zhao, et al. "Continuous Episodic Control." arXiv preprint arXiv:2211.15183 (2022).   
[16] Li, Zhuo, et al. "Neural Episodic Control with State Abstraction." arXiv preprint arXiv:2301.11490 (2023).   
[17] Humphreys, Peter, et al. "Large-scale retrieval for reinforcement learning." Advances in Neural Information Processing Systems 35 (2022): 20092-20104.   
[18] Nguyen, Quan, and Nishant Mehta. "Adversarial Online Multi-Task Reinforcement Learning." International Conference on Algorithmic Learning Theory. PMLR, 2023.   
[19] Kang, Jikun, et al. "Learning Multi-Objective Curricula for Robotic Policy Learning." Conference on Robot Learning. PMLR, 2023.   
[20] Rithani, M., R. Prasanna Kumar, and Srinath Doss. "A review on big data based on deep neural network approaches." Artificial Intelligence Review (2023): 1-37.   
[21] Chen, Kangkang, et al. "Deep Reinforcement Learning with Parametric Episodic Memory." 2022 International Joint Conference on Neural Networks (IJCNN). IEEE, 2022.   
[22] Goyal, A., Friesen, A., Banino, A., Weber, T., Ke, N. R., Badia, A. P., Guez, A., Mirza, M., Humphreys, P. C.,Konyushova, K., et al. (2022). Retrieval-augmented reinforcement learning. In International Conference on Machine Learning, pages 7740–7765. PMLR.   
[23] Przewi˛e´zlikowski, Marcin, et al. "Hypermaml: Few-shot adaptation of deep models with hypernetworks." arXiv preprint arXiv:2205.15745 (2022).   
[24] Paleti, Nikhil Chowdary, et al. "Improving Reinforcement Learning Agent Training using Text-based Guidance: A Study using Commands in Dravidian Languages."   
[25] Hu, Hao, et al. "Generalizable episodic memory for deep reinforcement learning." arXiv preprint arXiv:2103.06469 (2021).   
[26] Bharathi Mohan, G., et al. "Text Summarization for Big Data Analytics: A Comprehensive Review of GPT 2 and BERT Approaches." Data Analytics for Internet of Things Infrastructure (2023): 247-264.   
[27] Chevalier-Boisvert, Maxime, Lucas Willems, and Suman Pal. "Minimalistic gridworld environment for openai gym." (2018): 13-20.   
[28] Fedus, William, Jeff Dean, and Barret Zoph. "A review of sparse expert models in deep learning." arXiv preprint arXiv:2209.01667 (2022).   
[29] Lin, Zichuan, et al. "Episodic memory deep q-networks." arXiv preprint arXiv:1805.07603 (2018).   
[30] Kuznetsov, Igor, and Andrey Filchenkov. "Solving continuous control with episodic memory." arXiv preprint arXiv:2106.08832 (2021).
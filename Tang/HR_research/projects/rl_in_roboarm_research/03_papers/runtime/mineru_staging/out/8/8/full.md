# Optimizing Hybrid Multi-Task Deep Reinforcement Learning: Diverse Perspectives

Hsu Zarni Maung   
FCS   
University of Computer Studies   
Kalay, Myanmar   
hsuzarnimaung@gmail.com   
Myo Khaing   
FCS   
University of Computer Studies   
Mandalay, Myanmar   
myokhaing@ucsm.edu.mm

Abstract— This study explores Deep Reinforcement Learning (DRL) by integrating Reinforcement Learning (RL) into a lightweight framework using Deep Learning (DL). Despite DRL's high performance, challenges include data hunger, extensive computation, and prolonged training times. To address these, this paper proposes a multi-task learning approach for optimizing DRL agents. The focus is on the Hybrid Multi-Task Asynchronous Advantage Actor-Critic (A3C) algorithm, demonstrating its stabilizing effect on training across diverse video games. The implementation uses Convolutional Neural Networks (CNNs) and Long Short-Term Memory (LSTM) in Actor and Critic networks, showcasing significant enhancements in specific game environments. In spite of training in two environments concurrently, the average time required is still comparable to the A3C training in a single environment.

Keywords— Machine Learning, Deep Reinforcement Learning, Neural Networks, Transfer learning, Actor Mimic, Multi-agent Systems

# I. INTRODUCTION

Modern Artificial Intelligence (AI), characterized by its ability to handle new and challenging situations, continues to advance across diverse fields[1]. Deep Reinforcement Learning (DRL) stands out for its capacity to learn from raw data inputs, expanding its applications in areas like games, healthcare, education, transportation, business management, robotics, computer vision, Natural Language Processing (NLP), and more[2]. Reinforcement Learning (RL) agents, guided by trial-and-error search and delayed rewards, interact with their environments to achieve explicit goals. OpenAI Gym serves as a platform for the development and evaluation of learning agents. While it is primarily designed for reinforcement learning agents, it remains flexible, allowing for experimentation with alternative approaches, including hard-coded game solvers and various deep learning techniques[3]. Traditional DRL approaches face challenges when training multiple tasks concurrently, leading to interference and suboptimal policies. Task heterogeneity, varying in complexity and reward structures, requires a system capable of efficient handling for overall strong performance. As the number of tasks grows, scalability becomes crucial, necessitating a solution that accommodates expansion without sacrificing efficiency. In multi-task learning, the delicate balance between exploration and exploitation becomes more intricate, demanding an effective system that leverages knowledge transfer between tasks for improved performance. The proposed solution should adapt to task heterogeneity, scale efficiently with task increments, and facilitate transfer learning to enhance agent performance across related tasks. We introduce parallel reinforcement learning through the Asynchronous Advantage Actor-Critic (A3C) framework, where individual agents simultaneously learn a set of closely related tasks in parallel[4]. A3C employs multiple independent agents with unique networks and weights, sharing global parameters to enhance collective learning. The paper emphasizes the integration of multi-task learning and DRL within the A3C framework, resulting in a hybrid algorithm. Utilizing Convolutional Neural Networks (CNNs) and Long Short-Term Memory (LSTM) layers for Actor and Critic networks, respectively, enhances the agent's spatial and temporal understanding, improving decisionmaking in complex environments. The motivation behind this hybrid approach is to boost the learning capabilities of reinforcement agents, enabling them to handle and learn multiple related tasks concurrently.

# II. RELATED WORK

A2C, or Advantage Actor-Critic, is a reinforcement learning algorithm that combines the strengths of policy gradient and value-based methods to enhance training stability and efficiency[5]. A2C can be parallelized, allowing multiple agents to interact with different instances of the environment simultaneously. This can lead to faster training times and better exploration. While A2C has a good balance between exploration and exploitation, it still struggle in environments that require more sophisticated exploration strategies, such as those with deceptive rewards or complex state spaces. A key innovation is the introduction of the advantage function, quantifying the impact of an action on performance.

Proximal Policy Optimization (PPO) is an algorithm introduced by OpenAI that builds on the lessons learned from A3C[6]. PPO aims to improve stability and sample efficiency in policy optimization. It has become popular due to its simplicity and effectiveness. It employs a clipped surrogate objective function, which helps prevent large policy updates, leading to smoother and more reliable training. PPO can be computationally expensive, especially in scenarios where a large number of samples is required for training. This could be a drawback in resource-constrained environments.

Deep Deterministic Policy Gradients (DDPG) is an offpolicy actor-critic algorithm designed for continuous action spaces[7]. DDPG utilizes experience replay, where past experiences are stored in a replay buffer and randomly sampled during training. This helps break the temporal correlation in the data and improves the stability of the learning process. DDPG is designed for continuous action spaces and is not directly applicable to problems with discrete action spaces. Handling discrete actions require modifications to the algorithm or the use of alternative methods.

Trust Region Policy Optimization (TRPO) is another policy optimization algorithm that, like PPO, addresses some of the instability issues associated with A3C[8]. TRPO comes with theoretical guarantees related to monotonic improvement in the policy. It ensures that each policy update results in a policy that is at least as good as the previous one. TRPO can be computationally expensive. The optimization process involves solving a constrained optimization problem, and this can be resource-intensive, especially in deep reinforcement learning scenarios. It places constraints on the size of policy updates to ensure stability.

Soft Actor-Critic (SAC) is an off-policy actor-critic algorithm that incorporates entropy regularization[9]. It aims to strike a balance between exploration and exploitation by penalizing overly deterministic policies. SAC uses a soft value function, which includes an entropy regularization term. This encourages the policy to be stochastic, leading to more stable and robust learning. It helps prevent premature convergence to suboptimal policies. SAC performance can be sensitive to hyperparameter choices. Tuning hyperparameters, such as the temperature parameter and learning rates, might be necessary to achieve optimal performance in different environments.

Meta-Reinforcement Learning involves training agents to learn how to learn[10]. This area has gained attention for its potential to enable agents to generalize across different environments. Meta-RL allows agents to quickly adapt to new tasks with minimal data. The model is trained to learn a meta-policy that can efficiently generalize knowledge from previously encountered tasks to novel tasks. Meta-RL facilitates transfer learning, allowing knowledge gained from solving one task to be transferred to related tasks. This can be beneficial in applications where tasks share common features or structures. Constructing a meta-model that can effectively capture the underlying structure of various tasks is a nontrivial task. Developing a suitable architecture that balances complexity and generalization is challenging.

Hierarchical Reinforcement Learning involves learning hierarchical representations of tasks, allowing agents to solve complex tasks by decomposing them into simpler subtasks[11]. HRL can simplify exploration and planning by breaking down complex tasks into a hierarchy of simpler subtasks. The agent can focus on exploring and learning subpolicies for individual sub-tasks, reducing the overall complexity of learning in the environment. In environments where the hierarchical structure is not well-suited or the optimal policy is relatively flat, HRL might not provide significant benefits. In such cases, the additional complexity introduced by the hierarchy leads to inefficiency.

# III.THEORY BACKGROUND

This passage initiates an exploration into the foundational principles of agent and reinforcement learning, along with an introduction to deep learning. Diverse environments give rise to distinct sets of rewards, actions, and decisions. The resolution to the challenge of making sequential decisions within the context of uncertainty is elucidated through the integration of decision-making and sequential decision under uncertainty. The Markov Decision Process (MDP) serves as a solution framework for modelling sequential decision problems in uncertain environments, encapsulating essential elements such as the current state of the agent, decision (or action), reward, and their collective influence on the dynamic progression of the process[12].

# A. Actor

The actor is responsible for learning and improving the policy, which defines the agent's behavior in the environment. The policy is essentially a strategy that the agent follows to select actions in different states. The actor network takes the current state as input and outputs the probability distribution over the possible actions. The goal of the actor is to maximize the expected cumulative reward by learning a policy that leads to good actions in different states.

# B. Critic

The critic evaluates the actions chosen by the actor. It provides feedback to the actor by estimating the value or the expected cumulative reward associated with a given state or state-action pair. The critic helps the actor in learning which actions are favorable and which are not. It provides a baseline for the actor to assess the quality of its chosen actions. The critic network takes a state or state-action pair as input and outputs the estimated value.

# C. Advantage Function

The Advantage function is a crucial component in the A3C (Asynchronous Advantage Actor-Critic) algorithm, which is a reinforcement learning algorithm designed for training artificial agents in environments with sequential decision-making processes. The Advantage function (often denoted as A(s, a) represents the advantage of taking a specific action (a) in a given state (s) compared to the average expected value of taking actions in that state. It is defined as the difference between the actual observed reward and the expected value estimated by the critic (value function). Combining the actor and critic allows for more stable and efficient learning. The critic provides a baseline for the actor, making the learning process less sensitive to high variance in the environment. It enables the agent to learn a policy and value function simultaneously, which can lead to faster convergence.

# D. Actor-Critic Methodology

A3C, Actor-Critic transcends purely policy-based or value-based RL by simultaneously learning both optimal action probabilities (policy) and state values V(s). Unlike Qlearning's value iteration, policy-based agents directly learn action maps from states $\pi ( \mathrm { s } )$ , offering clear action recommendations. Value-based methods, like policy gradient, choose actions based on expected future rewards, prioritizing long-term optimality. Within the algorithm, the "actor" network picks actions, while the "critic" network evaluates state quality, guiding the agent towards maximizing future returns. The advantage function, utilizing Temporal Difference (TD) learning, estimates prediction errors, allowing the agent to adapt based on future reward feedback. TD learning mirrors how brains learn by anticipating outcomes and correcting prediction errors, making Actor-Critic's approach intriguing. The agent doesn't just predict - it actively seeks good states and avoids bad ones, thanks to the critic network's state evaluations guiding the actor's choices.

# E. Asynchronous Advantage Actor-Critic (A3C)

A3C stands for Asynchronous Advantage Actor-Critic, which is a type of reinforcement learning algorithm used in machine learning. It is designed to train artificial intelligence agents to make sequential decisions in environments where actions influence future states. A3C is an extension of the actor-critic architecture, which combines elements of both value-based and policy-based methods in reinforcement learning. A3C is asynchronous and operates with multiple concurrent actor-critic threads, each having its dedicated environment, these threads synchronize local parameters with global parameters every local steps or upon reaching a terminal state, navigating their environments using individual local networks while consistently updating a shared global network with a uniform architecture[13].

The agent enhances its learning process by evaluating the disparity between expected and actual rewards through the concept of Advantage, quantifying how much greater the rewards were than initially anticipated and gaining a heightened understanding of the environment. Instead of directly optimizing for rewards, the A3C algorithm focuses on maximizing the "advantage" (equation (1) and (2)), which is the difference between the actual reward received and the critic's estimated value for that state-action pair. This helps the agent prioritize learning from actions that were better than expected, leading to faster and more efficient learning.

$$
A d v a n t a g e \colon A = Q ( s , a ) - V ( s )
$$

Here, $Q$ represents the $Q$ value determined by the critic module following an actor's policy-based decision and action, considering both the actual reward and temporal difference (TD) error. To account for future rewards accumulated up to time t_max or the terminal state, discounting is applied using the advantage function $A ( S _ { t } , a _ { t } ; \theta , \theta _ { t } )$ .

$$
A ( S _ { t } , a _ { t } ; \theta , \theta _ { t } ) = \sum _ { j = 0 } ^ { m - 1 } \gamma ^ { j } r _ { t + 1 } + \gamma ^ { m } V ( s _ { t + m } ; \theta _ { v } ) - V ( s _ { t } ; \theta _ { v } )
$$

The subsequent equations, derived by summing up all states from the preceding $t$ local executions of each worker agent thread, respectively represent gradients linked to both policy and value networks.

$$
\begin{array} { c } { { \nabla _ { \theta ^ { \prime } } l o g \pi ( a _ { t } | s _ { t } ; \theta ) A ( s _ { t } , a _ { t } ; \theta , \theta _ { v } ) } } \\ { { { } } } \\ { { d \theta = d \theta + \partial \big ( R - V ( s _ { t } ; \theta _ { v } ) \big ) ^ { 2 } / \partial \theta ^ { \prime } } } \\ { { { } } } \\ { { { \cal V } _ { \theta ^ { \prime } } l o g \pi ( a _ { t } | s _ { t } ; \theta ^ { \prime } ) ( R - V ( s _ { t } ; \theta _ { v } ) ) + \beta V _ { \theta ^ { \prime } } H ( \pi ( s _ { t } ; \theta ^ { \prime } ) ) } } \end{array}
$$

Where, $\theta$ represents the parameters of the actor network, $a _ { t }$ is the action taken, $s _ { t }$ is the state, $H$ is entropy regularization that is often included to encourage exploration, $\beta$ is a hyperparameter that controls the strength of entropy regularization. The gradients for both the policy and value networks are represented by equations (3) and (4) respectively. These equations are computed by summing over all states in the previous local iterations of each worker agent thread's execution. Our implementation commonly employs a convolutional neural network featuring a softmax output or convolutional neural network and long short-term memory featuring a softmax for the policy $\pi ( \mathsf { a } _ { \mathrm { t } } | \mathbf { s } _ { \mathrm { t } } ; \theta )$ and a linear output for the value function $\mathrm { V } ( \mathrm { s } _ { \mathrm { t } } ; \ \boldsymbol { \theta } _ { \mathrm { v } } )$ , with all non-output layers being shared.

# IV.HYBRID A3C

The hybrid A3C model employs asynchronous multithreaded versions of the advantage actor-critic method. The primary objective of this model is to develop a mechanism for training deep neural network policies reliably and resource-efficiently. Enhancing the performance of a DRL agent involves overcoming obstacles such as partial observability, required training time, data sample volumes, and efficient exploration, often serving as bottlenecks[14]. The suggested hybrid A3C model extends the fundamental actor-critic model to two distinct settings with a high degree of semantic similarity to effectively address these challenges.

![](images/25c66eb36c808940e2ecbe63748a49b953a69549c66df7d81f1954b8c9624310.jpg)  
Figure 1. Design of a Multi-Task Model with Hybrid Parallel Architecture

Figure 1 illustrates a dependency on the A3C algorithm's multi-threaded capability in the hybrid approach, particularly emphasizing its reliance on applying this capability to semantically related tasks operating in distinct environments. A key feature of the A3C method is its ability to concurrently learn numerous instances of a single target task and enhance model performance by sharing knowledge across these instances. The hybrid approach heavily relies on the multithreaded capability of the A3C algorithm across semantically related tasks running in two different environments. The primary focus of the hybrid approach is to enhance the RL agent's performance through joint learning via a multi-task learning approach in the realm of deep reinforcement learning. To maximize diversity, various exploration rules can be implemented at the level of a single actor-learner module. The aggregate changes made to global network parameters by distinct actor-learners performing asynchronous updates in parallel are likely to be less correlated, as they use different exploration policies in different threads of the actor-learner module.

Table 1. Parameters for Neural Networks Derived from Experimentation   

<table><tr><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Amount</td></tr><tr><td rowspan=1 colspan=1>Global Norm</td><td rowspan=1 colspan=1>40</td></tr><tr><td rowspan=1 colspan=1>Clip by Value</td><td rowspan=1 colspan=1>Min=1e-20,Max=1</td></tr><tr><td rowspan=1 colspan=1>Entropy Probability</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>Discount Factor</td><td rowspan=1 colspan=1>0.99</td></tr><tr><td rowspan=1 colspan=1>Learning Rate</td><td rowspan=1 colspan=1>0.00025</td></tr><tr><td rowspan=1 colspan=1>Decay</td><td rowspan=1 colspan=1>0.99</td></tr><tr><td rowspan=1 colspan=1>Momentum</td><td rowspan=1 colspan=1>0.0</td></tr><tr><td rowspan=1 colspan=1>Epsilon</td><td rowspan=1 colspan=1>1e-6</td></tr></table>

In Table 1, the Global Norm serves as normalization for the global network, allowing gradient descent to perform reasonably well even in the presence of an irregular loss terrain due to gradient clipping. Without clipping, parameters may rapidly leave the "excellent" region, but with clipping, they stay within the "good" zone, constraining the descent step size. $\mathrm { P = } 0 . 0 1$ introduces exploration for the agent to acquire new knowledge, while (1-P) exploits the present estimated worth. When $\gamma { = } 0$ , the agent is fully myopic, only learning about acts that yield immediate rewards, while $\gamma { = } 1$ means the agent considers the aggregate value of all potential rewards. Choosing $\gamma { = } 0 . 9 9$ in an experiment means the agent evaluates decisions based on $9 9 \%$ of the sum of all future rewards. The hyper-parameter $\scriptstyle \mathtt { q } = 0 . 0 0 0 2 5$ controls the learning rate, influencing how quickly an algorithm updates parameter estimates in the neural network with respect to the loss gradient. In the RMSProp variation of gradient descent, the step size for each parameter is adjusted using a declining average of partial gradients[15], focusing on the most recent partial gradients through a decaying moving average (Decay=0.99, often the best choice for most neural networks). The neural network momentum, a straightforward method, enhances both training speed and precision, but the inclusion of a small epsilon (ε) in the denominator prevents gradients from blowing up[16].

A. Procedures of A3C Algorithm   
1. Initialize Neural Networks   
2. Initialize Global Parameters   
3. Initialize Environment Instances   
4. Repeat for Each Parallel Instance a. Reset Environment b. Repeat Until Episode Ends i. Choose Action ii. Take Action iii. Observe Reward and Next Step iv. Compute Advantage v. Store Experience vi. Update State c. Calculate Gradients d. Update Global Parameters

5. Repeat Until Convergence   
6. End

# V.EXPERIMENTS AND EVALUATION RESULTS

The Hybrid Multi-Task Deep Reinforcement Learning System, meticulously optimized from various angles, marks a significant breakthrough in the realm of deep reinforcement learning. Through the integration of diverse architectural designs and algorithmic components, the system demonstrates outstanding capabilities in enhancing training efficiency, achieving superior average rewards, accelerating convergence rates, and showcasing robust generalization abilities. The evaluation of this thesis involves assessing performance in games such as Breakout - v4, Pong - v4, Demon Attack - v4, Space Invaders - v4, Adventure - v4, and River Raid - v4. From a perspective standpoint, this environment is recognized as a challenging domain for a DRL agent due to the countless state-action spaces that need consideration.

![](images/e58908e186e25d396e3b8fc0e4aa0941b946d1ae2b134c2a7820911e3dda212d.jpg)  
Figure 2. Left: The network structure of LSTM and CNN layers Right: The network structure of CNN layers

![](images/3e597e7b538f894b6a46c2768dfce6d46cbb826dcca46806b99062cadbe59c1b.jpg)  
Figure 3. Breakout-v4 Test Results with 8 Workers

![](images/24f6802f0f1fc16177641026d1391e88060f90602a7bb87f70a9c0b59657177b.jpg)  
Figure 4. Breakout-v4 Test Results with 4 Workers

Exploring the influence of worker count on CNN training efficiency, we conducted experiments on Breakout games. Utilizing an 8-worker architecture, we achieved 5 million global steps within 5:30 hours (Figure 3). Conversely, a 4- worker configuration (Figure 4) took 6:45 hours for the same milestone. These findings underline the potential of multiworker setups for accelerating CNN training, with diminishing returns observed as worker count increases. Further investigation into optimal worker allocation strategies, particularly for large-scale training, is warranted.

![](images/e214c56b8e206aa54c018ab77c79a6f67b7632d0faa956797825ac499968f34b.jpg)  
Figure 5. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in Breakout- $\cdot \nu 4$ Game

![](images/4ad4ac7afe2d79805e4a4cf6d4fae0568c0846f3249f5de59e1af50888c484ad.jpg)  
Figure 6. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in Pong-v4 Game

![](images/f4217f103ec6d8950021b980fad571c5b77974ea892205686b8cac3cfbf07b9d.jpg)  
Figure 7. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in SpaceInvaders-v4 Game

![](images/33e3704659052acd084bbf8dcb4d5d6562081727dc7eeac37c82145ce6938f92.jpg)  
Figure 8. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in DemonAttack- $\cdot \nu 4$ Game

![](images/eade1c0a418f9bc231446961d789b22e570b4dee33ad6db3a03b2d6fdc25289e.jpg)  
Figure 9. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in RiverRaid-v4 Game

![](images/56a4c8f41c8d9eb68a65b678ebcc88e250fedfa117b12d9a4fb26e71d4c89284.jpg)  
Figure 10. Comparative Analysis of Data Efficiency Among Two Network Structures of A3C in Adventure-v4 Game

This experiment employs OpenAI-supported Atari 2600 games, utilizing two neural networks with 4 workers for each game and deep learning techniques. Ideally, the number of training steps necessary to achieve a specific score for a given task and algorithm should remain constant, even when employing varying numbers of workers concurrently to update a shared model. The system's advantage lies in its capacity to process a greater volume of data within the same timeframe, potentially facilitating increased exploration.

Test results indicate that individual game scores were significantly influenced by either negative information transfer or shared gradients between worker training threads possessing different semantic properties. Positive knowledge transfer notably enhanced the performance of each game. Notably, a larger batch size and the inclusion of LSTM yielded superior results compared to using only CNN layers, despite both networks having equivalent training times. For all six games, the developed intelligence led to Advantage functions approaching zero, indicating accurate predictions of state values post-training.

![](images/55d8f1b2d21882cdc07a1e3e6466f6f37a5237206e8afd309a6992a30e678d31.jpg)  
Figure 11. Comparison of Training Hours for Two Models Across Different Games

![](images/56b64d942d0b2e4346b0d3258eeb657b5d5eedac75626894009b4313187e70f5.jpg)  
Figure 12. Analyzing Training Time Disparities Across Various Parameters, with a Focus on Entropy, Discount Factor, and Batch Size

![](images/fbe15e45f3660d89ca82a83860cd12982d7bce45b375a15dff90c5281cb41351.jpg)  
Figure 13: Comparing Rewards Across Varied Hyperparameter Values

Figure 13 depicts the convergence of a greedy approach in the breakout game, with parameters including batch size $( B )$ , maximum time step $( t \_ m a x )$ , entropy $( E )$ , and discount factor $( D )$ . After one million steps, the optimal configuration features a batch size of 20, entropy set to 0, and a discount factor of 0.99.

In conclusion, these discoveries underscore the influence of varying entropy, discount factor, and batch size values on the breakout game training process, offering valuable insights for optimizing training time and attaining significant performance improvements.

# VI.CONCLUSIONS

In conclusion, the hybrid multi-task A3C algorithm stands out as a powerful tool for learning directly from raw pixel inputs, demonstrating its suitability for domains with complex sensory inputs by eliminating the need for manually engineered features. In real-world environments, the agent is unfamiliar due to noisy and inaccurate sensors or missing parts of the state from sensor data. The hybrid multitask A3C with LSTM aims to enhance agent generalization and transfer learning abilities by training on multiple tasks simultaneously, extracting common features and knowledge beneficial across tasks. Firstly, it focuses on exploring and exploiting the problem space comprehensively, especially in scenarios with partial observation. By effectively utilizing available information, the system aims to improve its understanding and performance in complex environments. Secondly, the system aims to acquire complex decisionmaking skills through trial and error, iteratively refining its approach to enhance adaptability in semantically related scenarios. The introduction of asynchronous parallelism in the A3C algorithm not only overcomes traditional reinforcement learning limitations but also enables multiple agents to independently explore environments concurrently, leading to accelerated training and improved sample efficiency. The incorporation of Convolutional Neural Networks (CNNs) and Long Short-Term Memory (LSTM) layers in the hybrid A3C framework consistently outperforms using only CNN layers, as evidenced by higher average rewards across multiple Atari 2600 games. The evaluation of the hybrid multi-task model in Atari 2600 games, such as Breakout, Pong, Demon Attack, Space Invaders, Adventure, and River Raid, reveals its potential for navigating diverse state-action spaces, demonstrating its applicability to challenging environments. The Hybrid Multi-Task Deep Reinforcement Learning System, optimized from various perspectives, marks a significant advancement by excelling in training time, average rewards, convergence rates, and generalization abilities, showcasing its robust capabilities.

# ACKNOWLEDGMENT

I extend my gratitude to everyone who contributed directly or indirectly to the successful completion of this paper.

# REFERENCES

[1] S. J. Russell, P. Norvig, and J. F. Canny, Artificial intelligence: a modern approach, 2. ed., Eastern econonmy ed., Indian reprint. in The intelligent Agent book. New Delhi: Prentice-Hall of India, 2008.   
[2] A. Plaat, Deep Reinforcement Learning, a textbook. 2022. doi: 10.1007/978-981-19-0638-1.   
[3] G. Brockman et al., “OpenAI Gym.” arXiv, Jun. 05, 2016. Accessed: Jan. 15, 2023. [Online]. Available: http://arxiv.org/abs/1606.01540   
[4] R. Glatt and A. Costa, “Improving Deep Reinforcement Learning with Knowledge Transfer,” Proc. AAAI Conf. Artif. Intell., vol. 31, no. 1, Feb. 2017, doi: 10.1609/aaai.v31i1.10529.   
[5] G. Paczolay and I. Harmati, “A New Advantage Actor-Critic Algorithm For Multi-Agent Environments,” in 2020 23rd International Symposium on Measurement and Control in Robotics (ISMCR), Budapest, Hungary: IEEE, Oct. 2020, pp. 1–6. doi: 10.1109/ISMCR51255.2020.9263738.   
[6] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, “Proximal Policy Optimization Algorithms.” arXiv, Aug. 28, 2017. Accessed: Dec. 10, 2023. [Online]. Available: http://arxiv.org/abs/1707.06347   
[7] B. Zhang and N. Van Huynh, “Deep Deterministic Policy Gradient for End-to-End Communication Systems without Prior Channel Knowledge.” arXiv, Aug. 07, 2023. Accessed: Dec. 15, 2023. [Online]. Available: http://arxiv.org/abs/2305.07448   
[8] M. Sun, B. Ellis, A. Mahajan, S. Devlin, K. Hofmann, and S. Whiteson, “Trust-Region-Free Policy Optimization for Stochastic Policies.” arXiv, Feb. 15, 2023. Accessed: Dec. 10, 2023. [Online]. Available: http://arxiv.org/abs/2302.07985   
[9] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor.” arXiv, Aug. 08, 2018. Accessed: Dec. 10, 2023. [Online]. Available: http://arxiv.org/abs/1801.01290   
[10] J. Beck et al., “A Survey of Meta-Reinforcement Learning.” arXiv, Jan. 19, 2023. Accessed: Dec. 10, 2023. [Online]. Available: http://arxiv.org/abs/2301.08028   
[11] L. Steccanella, S. Totaro, D. Allonsius, and A. Jonsson, “Hierarchical reinforcement learning for efficient exploration and transfer.” arXiv, Nov. 12, 2020. Accessed: Dec. 15, 2023. [Online]. Available: http://arxiv.org/abs/2011.06335   
[12] O. Sigaud, Ed., Markov decision processes in artificial intelligence: MDPs, beyond MDPs and applications. London: ISTE, 2010.   
[13] V. Mnih et al., “Asynchronous Methods for Deep Reinforcement Learning.” arXiv, Jun. 16, 2016. Accessed: Jan. 14, 2023. [Online]. Available: http://arxiv.org/abs/1602.01783   
[14] N. V. Varghese and Q. H. Mahmoud, “A Hybrid Multi-Task Learning Approach for Optimizing Deep Reinforcement Learning Agents,” IEEE Access, vol. 9, pp. 44681–44703, 2021, doi: 10.1109/ACCESS.2021.3065710.   
[15] S. Ruder, “An overview of gradient descent optimization algorithms.” arXiv, Jun. 15, 2017. Accessed: Dec. 15, 2023. [Online]. Available: http://arxiv.org/abs/1609.04747   
[16] C. Dann, Y. Mansour, M. Mohri, A. Sekhari, and K. Sridharan, “Guarantees for Epsilon-Greedy Reinforcement Learning with Function Approximation.” arXiv, Jun. 19, 2022. Accessed: Jan. 14, 2023. [Online]. Available: http://arxiv.org/abs/2206.09421
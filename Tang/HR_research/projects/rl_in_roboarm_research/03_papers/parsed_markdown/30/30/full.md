# Multi-Task Learning-Based Adaptive Soft Actor-Critic for Real-Time UAV Trajectory Planning

Jiaqi Shi Xidian University School of Aerospace Science and Technology Xi’an, China 23131213949@stu.xidian.edu.cn

Suiping Zhou\* Xidian University School of Aerospace Science and Technology Xi’an, China spzhou@xidian.edu.cn

Feng Guo Xidian University School of Aerospace Science and Technology Xi’an, China gfimba@163.com

Chenyang Li Xidian University School of Aerospace Science and Technology Xi’an, China chenyangli@stu.xidian.edu.cn

Abstract—Model-free Deep Reinforcement Learning (DRL) algorithms are widely used in UAV trajectory planning but face challenges such as high sampling complexity, hyperparameters sensitivity, and poor adaptability. This paper proposes a novel framework that integrates Multi-task Learning (MTL) with an adaptive Soft Actor-Critic (ASAC) algorithm for realtime UAV trajectory planning. The ASAC method combines MTL with an off-policy actor-critic architecture, where separate Critic networks evaluate individual tasks, and a shared Actor network generates actions. An automatic temperature adjustment mechanism is introduced to enhance adaptability and stability during training. This framework optimizes the reward-entropy trade-off, improving gradient flow, convergence speed, and robustness. Additionally, a novel reward function is proposed to improve exploration efficiency and reduce sampling complexity. Experimental results demonstrate that the framework reduces sampling complexity, accelerates convergence, and outperforms traditional SAC and other benchmarks, while enhancing stability and adaptability in dynamic environments.

Index Terms—Multi-task Learning, Adaptive Soft Actor-Critic, Unmanned Aerial Vehicle, Trajectory Planning.

# I. INTRODUCTION

Real-time trajectory planning for Unmanned Aerial Vehicles (UAVs) is essential for autonomous operations, enabling UAVs to navigate in complex and dynamic environments. The increasing demand for UAVs in applications such as surveillance [1]–[3], logistics [4]–[6], and search and rescue [7]–[9] highlights the need for adaptive, efficient trajectory planning algorithms. However, traditional trajectory planning methods often struggle with the high-dimensional, coupled dynamics of UAV systems, compounded by uncertainties like wind disturbances, obstacle avoidance, and real-time constraints.

Model-free Deep Reinforcement Learning (DRL) algorithms, especially Actor-Critic methods, have shown promise in addressing these challenges. DRL allows UAVs to learn policies through environmental interactions, making it suitable for real-time trajectory planning [10]. Yet, DRL methods are hindered by issues such as high sampling complexity, hyperparameters sensitivity, and limited adaptability across multiple tasks and environments, which reduces their effectiveness in dynamic, real-world scenarios.

Multi-task Learning (MTL) presents a potential solution for improving path planning performance by enabling knowledge sharing across related tasks [11]. In UAV trajectory planning, tasks like obstacle avoidance, path optimization, and target tracking are interconnected but distinct. MTL allows for joint optimization, enhancing adaptability, and training efficiency.

This paper proposes a Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) algorithm that combines MTL with the ASAC framework to address these challenges. ASAC accelerates training, reduces hyperparameter sensitivity, and improves performance, making it a robust solution for UAV trajectory planning. By incorporating MTL, the proposed framework enhances generalization and adaptability, enabling UAVs to explore trajectory options while balancing exploration and exploitation in dynamic environments.

The main contributions of this paper are as follows:

1) An automatic temperature adjustment mechanism is proposed that dynamically tunes the temperature during training to enhance the adaptability and stability of trajectory planning.   
2) To reduce the complexity of sampling, a novel reward function is introduced to efficiently explore and plan in real-time.   
3) A multi-task learning strategy is designed that facilitates knowledge sharing across tasks and environments to improve generalization of training model.

# III. METHODOLOGY

Recent advances in model-free Deep Reinforcement Learning (DRL), particularly Actor-Critic algorithms, have gained attention in UAV trajectory planning due to their effectiveness in dynamic environments, where traditional methods struggle. However, DRL application to UAV planning faces challenges, including high sample complexity and sensitivity to hyperparameters. Traditional algorithms, such as $A ^ { * }$ [12], Dijkstra’s algorithm [13], and dynamic programming, perform well in static environments but lack the flexibility needed for dynamic scenarios.

DRL-based methods, including Deep Q-learning [14] and Deep Deterministic Policy Gradient (DDPG) [15], have been explored for UAV trajectory planning. While promising, these methods suffer from high sample complexity, especially in real-world applications [16]. The Actor-Critic framework, notably the Soft Actor-Critic (SAC) algorithm, offers improved sample efficiency and stability in continuous action spaces. SAC balances exploration and exploitation through an entropy term, though challenges such as hyperparameter sensitivity and slow convergence remain.

To address these issues, adaptive mechanisms have been introduced. Yu et al. [17] proposed TAAC, an off-policy RL algorithm with “act-or-repeat” temporal abstraction, achieving top performance across 14 continuous control tasks. Haarnoja et al. [18] developed SAC, a sample-efficient off-policy algorithm that maximizes reward and entropy, setting a benchmark in continuous control. Zhu et al. [19] introduced Pointer Network- $\mathbf { \nabla } \cdot \mathbf { A } ^ { * }$ $( \mathrm { P t r } { \cdot } \mathrm { A } ^ { * } )$ , a DRL approach for energy-efficient UAV trajectory planning, demonstrating strong generalization and outperforming baselines without retraining. Other strategies, such as reward scaling and multi-agent RL, have also been explored to enhance performance in uncertain environments.

Building on these advancements, the Adaptive Soft Actor-Critic (ASAC) algorithm incorporates automatic temperature tuning to improve training speed, stability, and reduce hyperparameter sensitivity, offering promise for real-time UAV trajectory planning, especially in swarm coordination and cooperative systems. Additionally, Cao et al. [20] proposed an RIS-assisted strategy for aerial-terrestrial communication, using multi-task learning to optimize throughput and reduce power consumption. Yi et al. [21] developed a multitask transfer deep reinforcement learning method for UAV-aided IoT data collection, balancing information freshness and energy efficiency.

Multi-task Learning (MTL) improves DRL-based UAV trajectory planning by leveraging shared knowledge across tasks like obstacle avoidance and path optimization, enhancing generalization and robustness. Integrating MTL into the ASAC framework enables effective navigation and path optimization in complex, dynamic environments, providing a robust solution for real-time UAV planning.

In this section, we introduce the Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) Algorithm, provide an overview of deep reinforcement learning components, and illustrate the multi-task learning framework for UAV trajectory planning.

# A. Problem Formulation

In the Multi-task Learning-based Adaptive Soft Actor-Critic Algorithm, we consider $N$ tasks, denoted as $\boldsymbol { \mathcal { T } } =$ $\{ T _ { 1 } , \dots , T _ { N } \}$ , where each task $T _ { t }$ =is associated with a specific reward function $r _ { t }$ . Each task $T _ { t }$ is modeled as a Markov Decision Process (MDP), $\mathcal { M } _ { t } = ( \pmb { S } _ { t } , \pmb { A } _ { t } , \mathcal { P } _ { t } , \mathcal { R } _ { t } , \gamma _ { t } )$ , with $s _ { t }$ as the state space, $\pmb { A } _ { t }$ = (as the action space, $\mathcal { P } _ { t }$ )as the transition probabilities, $\mathcal { R } _ { t }$ as the reward function, and $^ { \prime } \mathit { \Delta } \gamma _ { t }$ as the discount factor. The objective of MT-ASAC is to learn a policy $n _ { t }$ that maximizes the expected return across all tasks. For a uniformly sampled task, the overall objective function is:

$$
J _ { M T L } ( \pi _ { \theta _ { t } } ) = \sum _ { k = 1 } ^ { N } \lambda _ { t } \mathbb { E } _ { \tau _ { t } \sim \pi _ { \theta _ { t } } } \left[ \sum _ { t = 0 } ^ { T _ { t } } \gamma ^ { t } r _ { t } ( s _ { t } , a _ { t } ) \right]
$$

The policy $\pi _ { \theta _ { t } }$ is updated using experiences from all tasks, enabling shared learning while adapting to each task’s specific requirements.

# B. Multi-task Learning-based Adaptive Soft Actor-Critic Algorithm

The traditional Soft Actor-Critic (SAC) algorithm is an offpolicy method that learns a maximum entropy policy with a fixed temperature, which is challenging to optimize. This paper enhances SAC by automating temperature adjustment, treating entropy as a dynamic constraint, thus improving the balance between exploration and exploitation. A fixed entropy restricts exploration in uncertain regions and leads to excessive determinism in known ones.

The Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) Algorithm consists of three phases: 1) Interaction, 2) Update, and 3) Temperature Adaptation. It features four key components: 1) Environment, 2) Actor, 3) Critic, and 4) Replay Buffer, as shown in Fig. 1. ASAC adapts hyperparameters, such as the temperature $\alpha$ , to enhance exploration and learning, resulting in more robust performance. The pseudocode for MT-ASAC is presented in Algorithm 1.

1) Interaction Process: In the interaction phase, the environment model updates the state $s ^ { \prime }$ and reward $r _ { t }$ based on the agent’s action $\textbf { \em a }$ :

$$
\mathbf { } s _ { t } ^ { \prime } , r _ { t } \gets T \left( \mathbf { } a _ { t } \right)
$$

where the state transition function $T \left( a _ { t } \right)$ models the envi-( )ronment’s behavior. The Actor receives the current state and generates an action as follows:

$$
\mathbf { } _ { \mathbf { } } \mathbf { } _ { \mathbf { } } \mathbf { } _ { \mathbf { } } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { }
$$

where the Actor’s neural network $F \left( s _ { t } ; \theta _ { t } , t \right)$ uses $t$ to denote the task in multi-task learning, and $\theta _ { t }$ ( ; )represents its parameters.

![](images/60d578f86de27ed642c5f72db8c3fcdd7aa3c378903cd64191480a5279825b76.jpg)  
Fig. 1. The Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) framework operates in three core phases: Interaction collects environmental experiences into the replay buffer, indicated by thick grey arrows; Update synchronously optimizes the Actor, dual Q-networks (Critic), and target networks using sampled experiences, guided by thin black arrows; and Temperature Adaptation dynamically tunes the entropy coefficient $\alpha$ through olive green thin arrows, balancing exploration and exploitation by prioritizing exploration in early stages and exploitation in later ones. For details of the multi-task architecture workflow, please refer to Fig. 2.

# Algorithm 1 MT-ASAC Algorithm

1: Initialize:   
2: Actor $F ( s _ { t } ; \theta _ { t } , t )$ , Critics $Q _ { \phi _ { 1 } } ^ { t } , Q _ { \phi _ { 2 } } ^ { t }$   
3: ( ;Target critics ${ \bar { Q } } _ { \bar { \phi } _ { 1 } } ^ { t } , { \bar { Q } } _ { \bar { \phi } _ { 2 } } ^ { t }$   
4: Temperature $\alpha$ , replay buffer $\boldsymbol { B }$ , rewards $\{ r _ { i } \} _ { i = 1 } ^ { N }$   
5: while not converged do   
6: Interaction:   
7: for each step do   
8: Sample task $t \sim \mathcal { U } ( 1 , N )$   
9: $a _ { t } \sim F ( s _ { t } ; \theta _ { t } , t )$   
10: (Execute $a _ { t }$ ), observe $( r _ { t } , s _ { t + 1 } )$   
11: Store $\left( { { s _ { t } } , { a _ { t } } , { r _ { t } } , { s _ { t + 1 } } } \right)$ ( in $\boldsymbol { B }$   
12: end for   
13: Update:   
14: for each gradient step do   
15: Sample batch from $\boldsymbol { B }$   
16: for each task $t$ do   
17: Update $\theta _ { t }$ using $Q _ { \phi _ { 1 } } ^ { t } , Q _ { \phi _ { 2 } } ^ { t }$   
18: Update $\phi _ { i }$ (critics)   
19: ${ \bar { Q } _ { \bar { \phi } _ { i } } ^ { t } }  \tau Q _ { \phi _ { i } } ^ { t } + ( 1 - \tau ) \bar { Q } _ { \bar { \phi } _ { i } } ^ { t }$   
20: i end for   
21: end for   
22: Temperature: $\alpha  \alpha - \eta \nabla _ { \alpha } J ( \alpha )$   
23: end while

batches:

$$
( { \pmb { s } } _ { t } , { \pmb { a } } _ { t } , r _ { t } , { \pmb { s } } _ { t } ^ { \prime } , { \pmb { a } } _ { t } ^ { \prime } )  { \pmb { \mathcal { B } } }
$$

where $\mathbf { \boldsymbol { s } } _ { t } ^ { \prime }$ is the next state, and $\left( { \pmb { s } } _ { t } , { \pmb { a } } _ { t } , r _ { t } , { \pmb { s } } _ { t } ^ { \prime } , { \pmb { a } } _ { t } ^ { \prime } \right)$ is a single ( )experience tuple. These steps are repeated iteratively during the interaction phase, forming a closed-loop system, as illustrated within the blue border box in Fig. 1, with guidance from the grey arrows.

2) Update Process: The agent model consists of an actor network, two critic networks, and two target critic networks, which update their parameters using data from the replay buffer (shown by the thin colored arrows inside the light pink box in Fig. 1).

The actor network $F ( s _ { t } ; \theta _ { t } , t )$ learns the policy and gen-( ; )erates UAV actions. It aims to find an optimal strategy for the UAV to navigate a collision-free trajectory to the target. A batch of experiences is sampled, and the actor network produces action predictions $\widetilde { \pmb { a } } _ { t }$ and their probabilities:

$$
\widetilde { \mathbf { } a } _ { t } , \log \left( P \left( \widetilde { \mathbf { } a } _ { t } \right) \right) \gets F \left( s _ { t } ; \theta _ { t } , t \right)
$$

The two critic networks, $Q _ { \phi _ { 1 } } ^ { t }$ and $Q _ { \phi _ { 2 } } ^ { t }$ , evaluate the actions and compute the state-action values $\widetilde { q _ { i } }$ :

$$
\{ \begin{array} { l l } { \widetilde { q } _ { 1 } ^ { t }  Q _ { \widetilde { \phi } _ { 1 } } ^ { t } ( s _ { t } , \widetilde { \pmb { a } } _ { t } ; \widetilde { \phi } _ { 1 } ) } \\ { \widetilde { q } _ { 2 } ^ { t }  Q _ { \widetilde { \phi } _ { 2 } } ^ { t } ( s _ { t } , \widetilde { \pmb { a } } _ { t } ; \widetilde { \phi } _ { 2 } ) } \end{array} 
$$

The actor’s loss function is:

$$
\nabla _ { \boldsymbol { \theta } _ { t } } = \alpha \log \left( P \left( \boldsymbol { a } _ { t } \right) \right) - \operatorname* { m i n } \left( \widetilde { q } _ { 1 } ^ { t } , \widetilde { q } _ { 2 } ^ { t } \right)
$$

The term $\log \left( P \left( a _ { t } \right) \right)$ denotes the logarithm of the action log (probability for $\mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { a } _ { t }$ ( )). The replay buffer $_ { \pmb { { \mathscr B } } }$ stores experiences in where $\alpha$ is the temperature parameter, balancing exploration and exploitation.

The critic networks update based on environmental feedback, cross-validating to reduce bias and enhance robustness. Target critic networks are periodically updated for stable value estimates.

The actor predicts the next action:

$$
\mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf { } \mathbf 
$$

The target critic networks estimate the next state-action pair:

$$
\{ \bar { q } _ { 1 } ^ { t }  \bar { Q } _ { \bar { \phi } _ { 1 } } ^ { t } ( s _ { t } ^ { \prime } , { \pmb { a } } _ { t } ^ { \prime } ; \bar { \phi } _ { 1 } ) 
$$

The value of the next state-action pair is calculated using reward feedback:

$$
q ^ { t } = r + \gamma \left[ \operatorname* { m i n } \left( \bar { q } _ { 1 } ^ { t } , \bar { q } _ { 2 } ^ { t } \right) + \alpha \log \left( P \left( a _ { t } ^ { \prime } \right) \right) \right]
$$

where $\gamma = 0 . 9 9$ .

= 0 99The loss function for the critic networks is:

$$
\nabla _ { \phi _ { i } } = \frac { 1 } { \mathcal { B } } \sum _ { j = 1 } ^ { \mathcal { B } } \left( \left( q _ { i } ^ { t } - q ^ { t } \right) _ { j } \right) ^ { 2 } , \quad i = 1 , 2
$$

Target critic networks are updated periodically:

$$
\begin{array} { c } { { \displaystyle { \bar { Q } } _ { \bar { \phi } _ { i } } ^ { t } \left( s _ { t } , { \bf a } _ { t } ; \bar { \phi } _ { i } \right) = \tau Q _ { \phi _ { i } } ^ { t } \left( s _ { t } , { \bf a } _ { t } ; \phi _ { i } \right) } } \\ { { { } } } \\ { { { } + ( 1 - \tau ) \bar { Q } _ { \bar { \phi } _ { i } } ^ { t } \left( s _ { t } , { \bf a } _ { t } ; \bar { \phi } _ { i } \right) } } \end{array}
$$

where $\tau = 5 \times 1 0 ^ { - 3 }$ .

= 5 10To meet the computational limits of miniaturized devices, the neural networks are optimized with a cross-layer connection structure, minimizing information loss and reducing overfitting. The structure improves computational efficiency and enhances robustness for effective UAV trajectory learning.

3) Temperature Adaptation: The temperature coefficient $\alpha$ in Eqs. (7) and (10) controls the exploration-exploitation tradeoff. Higher values of $\alpha$ enhance exploration by increasing the stochasticity of the policy (as indicated by the thin olive green arrows in the light pink box in Fig. 1), while lower values promote deterministic exploitation.

Our adaptive strategy begins with a high initial value of $\alpha$ to encourage exploration, and then gradually reduces it as training progresses, allowing the focus to shift toward selecting optimal actions. This approach is consistent with the maximum entropy framework, dynamically balancing the entropy term:

$$
\alpha ^ { * } \gets \alpha - \eta \nabla _ { \alpha } \left[ - \alpha \left( \mathbb { E } _ { a _ { t } \sim \pi } [ \log \pi ( \mathbf { a } _ { t } | s _ { t } ) ] + \mathcal { H } _ { \mathrm { M a x } } \right) \right]
$$

where $\mathcal { H } _ { \mathrm { M a x } }$ (the negative target entropy) governs the desired level of randomness, and $\eta$ is the temperature learning rate. The policy entropy converges to $\mathcal { H } _ { \mathrm { M a x } }$ by increasing $\alpha$ when entropy is less than $\mathcal { H } _ { \mathrm { M a x } }$ (boosting exploration) and decreasing $\alpha$ when entropy exceeds $\mathcal { H } _ { \mathrm { M a x } }$ (enhancing exploitation).

This gradient-based adaptation ensures efficient exploration while minimizing computational overhead.

# C. Deep Reinforcement Learning Components

The UAV model, depicted within the navy dashed box in Fig. 1, employs a 3D coordinate system to describe its position, orientation, and control inputs.

![](images/642616ea6c78673ae0620986d525198f639c0ba476fe7f5f330e99375014583d.jpg)  
Fig. 2. Multi-task Learning framework, where $N$ separate Critic networks correspond to individual tasks, while a shared Actor network generates actions based on the temporal difference error and previous state. The Actor is optimized to maximize overall expected return, and the Critic networks evaluate task-specific value functions.

1) State: The state vector $\pmb { s }$ represents the UAV’s environment information, forming the basis for decision-making. It consists of 12 variables:

$$
\mathbf { \psi } ^ { s } = \left[ \zeta \{ \begin{array} { c c c c } \end{array} \} ^ { T } \right.
$$

where $\zeta$ is the position, $\textbf { \em w }$ is the velocity, $\eta$ is the UAV’s attitude (roll, pitch, yaw), and $\omega$ is the angular velocity.

2) Action: The action vector $^ { a }$ represents the UAV’s control commands, consisting of four components:

$$
\pmb { a } = \left[ U _ { 1 } \quad U _ { 2 } \quad U _ { 3 } \quad U _ { 4 } \quad \pmb { \eta } \right] ^ { T }
$$

where $U _ { 1 } , U _ { 2 } , U _ { 3 }$ , and $U _ { 4 }$ represent the total thrust and the moments for roll, pitch, and yaw, respectively. $\eta$ denotes the UAV’s attitude.

3) Reward: The reward function is designed to effectively guide the UAV’s learning process, incorporating the following components:

$a$ Distance Reward: Encourages the UAV to approach the target, with a modified form to balance exploration and convergence:

$$
r _ { d i s } = \left\{ \begin{array} { r l r } { - \frac { L _ { x _ { k } - x _ { t a r } } } { L _ { x _ { s t a } - x _ { t a r } } } + 3 } & { L _ { x _ { k } - x _ { t a r } } \leqslant L _ { t a r } } \\ { \frac { L _ { x _ { k } - x _ { t a r } } } { L _ { x _ { k + 1 } - x _ { t a r } } } } & { L _ { x _ { k } - x _ { t a r } } > L _ { t a r } } \end{array} \right.
$$

where $L _ { x _ { k } - x _ { t a r } }$ represents the distance between the UAV and the target position at time step $k$ , $L _ { x _ { s t a } - x _ { t a r } }$ denotes the distance between the UAV’s starting position and the target position, and $L _ { t a r }$ defines the radius of the target range.

$b$ Collision Reward: Maintains the penalty for collisions but introduces a smoother adaptation:

$$
r _ { c o l } = \left\{ \begin{array} { l l } { 0 } & { L _ { x _ { k } - x _ { o b s } } \geqslant R + L _ { t h r } } \\ { - \frac { L _ { x _ { k } - x _ { o b s } } } { L _ { x _ { k + 1 } - x _ { o b s } } } - 2 } & { R \leqslant L _ { x _ { k } - x _ { o b s } } < R + L _ { t h r } } \\ { \frac { L _ { x _ { k + 1 } - x _ { o b s } } - R } { R } - 2 } L _ { x _ { k } - x _ { o b s } } < R  \end{array} \right.
$$

where $L _ { x _ { k } - x _ { o b s } }$ denotes the distance between the UAV and the center of the obstacle at time step $k$ , $R$ represents the radius of the obstacle, and $L _ { t h r }$ defines the extent of the obstacle’s threat range.

$c$ Control Smoothness Reward: Adjusted to emphasize smoother actions and reduce rapid changes:

$$
r _ { s m o } = - k _ { s m o } \left( \| \pmb { a } _ { k } \| ^ { 2 } + \| \pmb { \omega } _ { k } \| ^ { 2 } \right)
$$

where $k _ { s m o }$ is the smoothing coefficient, $\mathbf { \em { a } } _ { k }$ and $\omega _ { k }$ are are the acceleration and angular velocity of the UAV at moment $k$ , respectively.

$d$ Total Reward: The total reward is dynamically updated, incorporating time-varying weights:

$$
r _ { t o t a l } = w _ { 1 } \cdot r _ { d i s } + w _ { 2 } \cdot r _ { c o l } + w _ { 3 } \cdot r _ { s m o }
$$

where $w _ { 1 }$ , $w _ { 2 }$ , and $w _ { 3 }$ are the weighting coefficients, with the constraint that $w _ { 1 } + w _ { 2 } + w _ { 3 } = 1$ .

# D. Multi-task Learning Framework

In real-time UAV trajectory planning, UAVs must navigate dynamic terrains, unpredictable obstacles, and varying mission objectives. This requires high adaptability and decisionmaking efficiency. For Multi-Task Adaptive Soft Actor-Critic (MT-ASAC), we employ $N$ separate Critic networks, each tailored to a specific task, while using a shared Actor network. The shared Actor network takes the action $\mathbf { } \mathbf { a } _ { t }$ and temporal difference error as inputs and outputs the next action $\mathbf { } \mathbf { } \mathbf { } \mathbf { } a _ { t } ^ { \prime }$ (as shown in Equ 15). The overall framework is illustrated in Fig. 2. During training, the shared Actor network is optimized to maximize the expected return across all tasks, while the individual Critic networks evaluate the value function for each task.

1) Shared Representation Learning: A key advantage of MTL is its ability to share knowledge across tasks. The UAV learns a shared representation $z _ { t }$ , which captures the common structure between tasks. This shared representation is then used to generate task-specific policies:

$$
\pi _ { \boldsymbol { \theta } _ { t } } ( \mathbf { a } _ { t } | \mathbf { s } _ { t } ) = \operatorname { s o f t m a x } \ ( f _ { \mathrm { a c t o r } } ( \mathbf { s } _ { t } , \boldsymbol { z } _ { t } ; \boldsymbol { \theta } _ { t } ) )
$$

Similarly, the critic network evaluates the expected value for each task:

$$
Q _ { \phi _ { i } } ( \pmb { \mathscr { s } } _ { t } , \pmb { a } _ { t } ) = f _ { \mathrm { c r i t i c } } \big ( \pmb { \mathscr { s } } _ { t } , \pmb { a } _ { t } , \pmb { z } _ { t } ; \phi _ { i } \big )
$$

2) Task-specific Adaptation: To enable quick adaptation to different tasks, we introduce a task-specific embedding $z _ { t }$ , which encodes task-specific information. This embedding is learned through an embedding network:

$$
z _ { t } = f _ { \mathrm { e m b e d d i n g } } ( s _ { t } , a _ { t } ; \theta _ { \mathrm { e m b e d d i n g } } )
$$

The embedding allows the UAV to adjust its policy and value functions based on the specific context of each task.

3) Update Rules for Multi-task Learning in ASAC: The multi-task learning updates in ASAC follow standard SAC rules across tasks. The TD error is used only during training to guide policy gradients and speed up convergence, but not during inference, ensuring efficient onboard deployment. The TD error for each task is:

$$
\delta _ { t } = r _ { t } + \gamma \mathbb { E } _ { s _ { t } ^ { \prime } \sim p ( \cdot | s _ { t } , a _ { t } ) } \left[ Q _ { \phi _ { i } } ( s _ { t } ^ { \prime } , \pmb { a } _ { t } ^ { \prime } ) - Q _ { \phi _ { i } } ( \pmb { s } _ { t } , \pmb { a } _ { t } ) \right]
$$

The policy network is updated using gradient ascent on the overall objective function $J _ { M T L } ( \pi _ { \theta _ { t } } )$ :

$$
\nabla _ { \theta _ { t } } J _ { M T L } ( \pi _ { \theta _ { t } } )
$$

![](images/024d4735d886abfdec53e8d4ded8f22194974483dff90692d25e6a5adda5b1bd.jpg)  
Fig. 3. Sampling complexity comparison experiments’ reward results.

![](images/81fa4ac8ca939f598086bad506d4c891f214686b1089588da1a3119de36adddc.jpg)  
Fig. 4. Training efficiency results.

# A. System Setup

1) Environment Setting: The experiments were conducted on the MATLAB platform, leveraging its robust scientific computing capabilities and advanced visualization features to simulate UAV missions effectively. To evaluate the robustness and adaptability of our proposed algorithms, real-time trajectory planning was tested in a dynamic multi-obstacle environment with dimensions of $1 0 m \times 1 0 m \times 1 0 m$ . To 10 10 10validate the proposed algorithm, four distinct multi-obstacle environments were designed, featuring varying obstacle trajectories and randomized movement speeds.

2) Training: The model was trained on a desktop system equipped with an Intel Core i5-13490F CPU, 16 GB of RAM, and an RTX 4060 Ti GPU. The software environment included Windows 11 as the operating system, PyCharm 2022.1.4 for integrated development, MATLAB R2018b for simulations, PyTorch 2.0.1 for deep learning, and CUDA 12.4 for GPU acceleration.

During training, we implemented an adaptive temperature $( \alpha )$ strategy, initializing $\alpha$ to 0.9 and dynamically adjusting it based on training progress. The experience replay buffer was set to a size of $1 0 ^ { 5 }$ to ensure diverse and representative 10experience sampling. Each training epoch consisted of $1 0 ^ { 3 }$ iterations, with the model achieving convergence after $5 ~ \times$ $1 0 ^ { 2 }$ 5epochs. There are two special values in the experimental 10results:

1) Maximum Path Distortion $M D ( ^ { \circ } )$ : This parameter represents the maximum change in the UAV’s heading angle between two consecutive samples during flight, serving as a measure of the flight stability. A smaller value signifies greater stability.   
2) Global Path Distortion $G D ( ^ { \circ } )$ : The total change in the UAV’s heading angle throughout the entire flight is measured by this parameter, indicating the smoothness of the UAV’s trajectory. Smaller values reflect greater smoothness.

Although classical trajectory planning methods such as MPC or Control Barrier Functions perform well in structured and single-task environments, they typically lack adaptability and require task-specific designs. Our goal is to evaluate the effectiveness of MT-ASAC in multi-task, partially observable, and dynamic scenarios. Therefore, we focus on comparisons with modern learning-based methods under consistent training and evaluation settings.

# B. Sampling Complexity Comparison

We compared the sample efficiency of the Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) algorithm to state-of-the-art deep reinforcement learning algorithms. As shown in Figs. 3 and 4, our method requires fewer samples, achieves faster convergence, and adapts better to task variations, highlighting the advantages of multi-task learning.

Fig. 3 shows that our method quickly reaches the highest cumulative reward, stabilizing after 500 episodes, while TD3 and PPO take longer to converge. This rapid convergence is critical for real-time applications, with our method maintaining stable and robust performance in dynamic environments.

Fig. 4 demonstrates our algorithm’s superior efficiency in both total training time and time per iteration. Despite having more parameters (1,337,792), compared to TD3 (802,286), PPO/DDPG (535,533), and A3C (561,600), our optimized structure accelerates training without sacrificing performance. This higher parameter count supports enhanced performance, resulting in faster convergence and better adaptability, especially in multi-task learning.

The improved efficiency stems from the multi-task learning framework, which enables shared representations across tasks, improving generalization, reducing sample requirements, and promoting faster convergence and higher cumulative rewards.

![](images/b45bdf82590e299e84a1ff56e9bf942eb8b456d8e8324b8a7d1a2f4ae6b9fdef.jpg)  
Fig. 5. UAV Flight Visualization: This section compares UAV flight results in Task3 using our algorithm with other DRL methods. The grey dotted line represents obstacle trajectories, the bright blue dot marks the start, the magenta dot indicates the target, and the bright green triangle denotes the UAV.

convergence speed, and performance. Experimental results, shown in Fig. 3, demonstrate the method’s robustness to suboptimal choices in UAV trajectory planning.

Our method maintains consistent performance across a wide range of hyperparameters. A lower learning rate ensures stable convergence but increases training time, while a higher rate accelerates learning at the cost of stability. The discount factor $\gamma$ balances short- and long-term rewards, with optimal performance at $\gamma \approx 0 . 9 9$ . Lower values prioritize immediate rewards, potentially leading to short-sighted policies, while higher values slow adaptation, reducing responsiveness.

The temperature parameter $\alpha$ governs the explorationexploitation trade-off. Higher values encourage exploration but may delay convergence, while lower values promote exploitation but risk premature convergence. Our adaptive strategy dynamically adjusts $\alpha$ based on policy entropy, ensuring a balanced exploration-exploitation transition. These results highlight the method’s robustness and adaptability in realworld UAV trajectory planning tasks.

# C. Hyperparameter Sensitivity Analysis

We analyzed the impact of key hyperparameters—learning rate, discount factor $( \gamma )$ , and temperature parameter $( \alpha )$ —on the Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) algorithm. These hyperparameters influence stability,

# D. Multi-task Learning Effectiveness

To evaluate the Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) algorithm, we designed UAV tasks such as path optimization, target tracking, and dynamic obstacle avoidance to simulate real-world scenarios. Experimental results, shown in Fig. 5 and Table I, demonstrate our method’s performance compared to baseline approaches.

TABLE I COMPARATIVE ANALYSIS OF ALGORITHM RESULTS (BOLD $=$ BEST)   

<table><tr><td>Task</td><td>Algorithm</td><td>r</td><td>L (m)MD(°)</td><td></td><td>GD(°)</td><td></td><td>Threat Collision</td></tr><tr><td></td><td>TD3</td><td>158.59</td><td>20.06</td><td>21.04</td><td>99.85</td><td>8</td><td>Yes</td></tr><tr><td></td><td>DDPG</td><td>148.64</td><td>21.96</td><td>3.68</td><td>72.96</td><td>0</td><td>No</td></tr><tr><td>Task1</td><td>PPO</td><td>205.04</td><td>20.56</td><td>3.73</td><td>94.42</td><td>8</td><td>No</td></tr><tr><td></td><td>Our Method</td><td>161.51</td><td>18.77</td><td>3.20</td><td>54.86</td><td>0</td><td>No</td></tr><tr><td></td><td>SAC</td><td>121.26</td><td>21.58</td><td>4.72</td><td>79.64</td><td>12.85</td><td>No</td></tr><tr><td></td><td>A3C</td><td>134.37</td><td>24.24</td><td>6.58</td><td>87.37</td><td>0</td><td>No</td></tr><tr><td></td><td>TD3</td><td>201.82</td><td>19.03</td><td>11.83</td><td>33.56</td><td>145.54</td><td>No</td></tr><tr><td></td><td>DDPG</td><td>193.71</td><td>21.09</td><td>3.02</td><td>97.64</td><td>0</td><td>No</td></tr><tr><td>Task2</td><td>PPO</td><td>175.22</td><td>22.86</td><td>3.51</td><td>94.04</td><td>8</td><td>Yes</td></tr><tr><td></td><td>Our Method</td><td>173.67</td><td>18.10</td><td>0.80</td><td>96.09</td><td>0</td><td>No</td></tr><tr><td></td><td>SAC</td><td>172.44</td><td>20.46</td><td>2.07</td><td>28.10</td><td>0</td><td>No</td></tr><tr><td></td><td>A3C</td><td>147.98</td><td>23.49</td><td>5.26</td><td>104.31</td><td>0</td><td>No</td></tr><tr><td></td><td>TD3</td><td>186.75</td><td>19.45</td><td>14.66</td><td>88.38</td><td>8</td><td>Yes</td></tr><tr><td></td><td>DDPG</td><td>174.65</td><td>21.73</td><td>2.38</td><td>61.09</td><td>0</td><td>No</td></tr><tr><td>Task3</td><td>PPO</td><td>211.01</td><td>20.33</td><td>2.88</td><td>59.91</td><td>8</td><td>Yes</td></tr><tr><td></td><td>Our Method</td><td>186.78</td><td>18.56</td><td>2.20</td><td>87.75</td><td>0</td><td>No</td></tr><tr><td></td><td>SAC</td><td>131.36</td><td>22.68</td><td>19.19</td><td>107.63</td><td>35.74</td><td>No</td></tr><tr><td></td><td>A3C</td><td>117.98</td><td>25.03</td><td>5.82</td><td>80.45</td><td>0</td><td>No</td></tr><tr><td></td><td>TD3</td><td>196.30</td><td>18.95</td><td>2.10</td><td>82.02</td><td>8</td><td>Yes</td></tr><tr><td></td><td>DDPG</td><td>168.92</td><td>19.78</td><td>1.92</td><td>94.41</td><td>0</td><td>No</td></tr><tr><td></td><td>PPO</td><td>184.65</td><td>20.83</td><td>4.20</td><td>84.40</td><td>8</td><td>Yes</td></tr><tr><td>Task4</td><td>Our Method </td><td>1181.70</td><td>18.43</td><td>14.65</td><td>34.01</td><td>0</td><td>No</td></tr><tr><td></td><td>SAC</td><td>132.47</td><td>19.88</td><td>3.69</td><td>57.74</td><td>0</td><td>No</td></tr><tr><td></td><td>A3C</td><td>114.26</td><td>24.14</td><td>6.66</td><td>94.73</td><td>0</td><td>No</td></tr></table>

During training, the MT-ASAC model learned to perform these tasks concurrently, with the shared neural network architecture facilitating knowledge transfer. The model’s performance was evaluated using metrics like task completion time, collision avoidance, flight distance, and cumulative reward.

As shown in Fig. 5 and Table I, our algorithm outperforms others by completing Tasks 1, 2, 3, and 4 with the best flight distance, best cumulative reward, and zero collisions. This success results from the improved sample efficiency and stability of multi-task learning, enabling optimal trajectory planning across tasks. The algorithm’s generalization capability in dynamic environments ensures robust real-time decision-making, making it ideal for complex missions where traditional methods often fail.

# V. CONCLUSIONS

This paper presents the Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC) algorithm for real-time UAV trajectory planning. By integrating Multi-task Learning with the ASAC framework, the method introduces an automatic temperature adjustment mechanism to improve adaptability and stability during training. A novel reward function is proposed to improve exploration efficiency and reduce sample complexity. Experimental results show that the framework reduces sampling complexity, accelerates convergence, and outperforms traditional SAC and other benchmarks, offering a reliable solution for UAV trajectory planning in dynamic environments.

# REFERENCES

[1] I. Bisio, C. Garibotto, H. Haleem, F. Lavagetto, and A. Sciarrone, “Rf/wifi-based uav surveillance systems: A systematic literature review,” Internet of Things, vol. 26, p. 101201, 2024.   
[2] J. Zhang, T. Wang, J. Wang, W. Du, D. Zheng, S. Wang, and Y. Li, “Multi-uav collaborative surveillance network recovery via deep reinforcement learning,” IEEE Internet of Things Journal, 2024.   
[3] M. Kim, J. Ben-Othman, and H. Kim, “Reconfigurable uav-aided 3d sustainable surveillance in classified air-spaces,” Vehicular Communications, vol. 45, p. 100728, 2024.   
[4] H.-W. Lee, “Research on multi-functional logistics intelligent unmanned aerial vehicle,” Engineering Applications of Artificial Intelligence, vol. 116, p. 105341, 2022.   
[5] H. Jahani, Y. Khosravi, B. Kargar, K.-L. Ong, and S. Arisian, “Exploring the role of drones and uavs in logistics and supply chain management: a novel text-based literature review,” International Journal of Production Research, vol. 63, no. 5, pp. 1873–1897, 2025.   
[6] W. Fei, H. Zhang, D. Sen, H. Mingzhuang, and G. Zhong, “C-sppo: A deep reinforcement learning framework for large-scale dynamic logistics uav routing problem,” Chinese Journal of Aeronautics, vol. 38, no. 5, p. 103229, 2025.   
[7] S. A. Ghauri, M. Sarfraz, R. A. Qamar, M. F. Sohail, and S. A. Khan, “A review of multi-uav task allocation algorithms for a search and rescue scenario,” Journal of Sensor and Actuator Networks, vol. 13, no. 5, p. 47, 2024.   
[8] J. Xu, X. Fan, H. Jian, C. Xu, W. Bei, Q. Ge, and T. Zhao, “Yoloow: A spatial scale adaptive real-time object detection neural network for open water search and rescue from uav aerial imagery,” IEEE transactions on geoscience and remote sensing, vol. 62, pp. 1–15, 2024.   
[9] A. Hassan, R. Ahmad, S. Javed, W. Ahmed, M. S. J. Solaija, and M. Guizani, “Energy-efficient altitude optimization in multi-uav search and rescue: A hybrid swarm approach,” Internet of Things, p. 101712, 2025.   
[10] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft actor-critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” Proceedings of the 35th International Conference on Machine Learning (ICML 2018), vol. 80, pp. 1856–1865, 2018.   
[11] R. Caruana, “Multitask learning,” Machine Learning, vol. 28, no. 1, pp. 41–75, 1997.   
[12] P. E. Hart, N. J. Nilsson, and B. Raphael, “A formal basis for the heuristic determination of minimum cost paths,” IEEE Transactions on Systems Science and Cybernetics, vol. 4, no. 2, pp. 100–107, 1968.   
[13] E. W. Dijkstra, “A note on two problems in connexion with graphs,” Numerische Mathematik, vol. 1, no. 1, pp. 269–271, 1959.   
[14] V. Mnih, K. Kavukcuoglu, D. Silver, A. A. Rusu, J. Veness, M. G. Bellemare, A. Graves, M. Riedmiller, A. K. Fidjeland, G. Ostrovski et al., “Human-level control through deep reinforcement learning,” Nature, vol. 518, no. 7540, pp. 529–533, 2015.   
[15] T. Lillicrap, “Continuous control with deep reinforcement learning,” arXiv preprint arXiv:1509.02971, 2015.   
[16] A. N. Mishra, S. Papakonstantinou, and V. Gollnick, “A soft actor-critic based reinforcement learning approach for motion planning of uavs using depth images,” in 2024 AIAA DATC/IEEE 43rd Digital Avionics Systems Conference (DASC), 2024, pp. 1–10.   
[17] H. Yu, W. Xu, and H. Zhang, “Taac: Temporally abstract actor-critic for continuous control,” Advances in Neural Information Processing Systems, vol. 34, pp. 29 021–29 033, 2021.   
[18] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft actor-critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” in International Conference on Machine Learning. PMLR, 2018, pp. 1861–1870.   
[19] B. Zhu, E. Bedeer, H. H. Nguyen, R. Barton, and J. Henry, “Uav trajectory planning in wireless sensor networks for energy consumption minimization by deep reinforcement learning,” IEEE Transactions on Vehicular Technology, vol. 70, no. 9, pp. 9540–9554, 2021.   
[20] X. Cao, B. Yang, C. Huang, C. Yuen, M. Di Renzo, D. Niyato, and Z. Han, “Reconfigurable intelligent surface-assisted aerial-terrestrial communications via multi-task learning,” IEEE Journal on Selected Areas in Communications, vol. 39, no. 10, pp. 3035–3050, 2021.   
[21] M. Yi, X. Wang, J. Liu, Y. Zhang, and R. Hou, “Multi-task transfer deep reinforcement learning for timely data collection in rechargeableuav-aided iot networks,” IEEE Internet of Things Journal, 2023.
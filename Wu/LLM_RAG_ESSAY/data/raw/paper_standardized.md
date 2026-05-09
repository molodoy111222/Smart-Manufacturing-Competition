# Optimizing TD3 for 7-DOF Robotic Arm Grasping: Overcoming Suboptimality with Exploration-

- Source PDF: `2408.14009v1.pdf`
- Extracted with `pypdf` on 2026-04-23
- Note: This is an automatically extracted Markdown transcription; formulas, figures, and layout may be simplified.

## Page 1

Optimizing TD3 for 7-DOF Robotic Arm Grasping:
Overcoming Suboptimality with Exploration-
Enhanced Contrastive Learning

Wen-Han Hsieh
Department of Power Mechanical Engineering
National Tsing Hua University
Hsinchu, Taiwan
hense54321@gmail.com
Jen-Yuan Chang
Department of Power Mechanical Engineering
National Tsing Hua University
Hsinchu, Taiwan
jychang@pme.nthu.edu.tw
Abstract—In actor -critic-based reinforcement learning
algorithms such as Twin D elayed Deep Deterministic policy
gradient (TD3), insufficient exploration of the spatial space can
result in suboptimal policies when controlling 7 -DOF robotic
arms. To address this issue, we propose a novel Exploration -
Enhanced Contrastive Learning (EECL) module that improves
exploration by providing additional rewards for encountering
novel states. Our module stores previously explored states in a
buffer and identifies new states by comparing them with
historical data using Euclidean distance within a K-dimensional
tree (KDTree) framework. When the agent explores new states,
exploration rewards are assigned. These rewards are then
integrated into the TD3 algorithm, ensuring that the Q-learning
process incorporates these signals, promoting more effective
strategy optimization. We evaluate our method on the robosuite
panda lift task, demonstrating that it significantly outperforms
the baseline TD3 in terms of both efficiency an d convergence
speed in the tested environment.
Keywords—Reinforcement learning, TD3 , EECL, KDTree,
Robotic arm grasping
I. INTRODUCTION
TD3 is a robust model -free reinforcement learning (RL)
algorithm that mitigates overestimation bias [1] through twin
Q-networks and delayed policy updates [2]. Unlike other RL
algorithms, such as A2C, A3C, DDPG, SAC, and PPO, TD3
provides a balanced trade-off between convergence speed and
sample efficiency, making it ideal for controlling robotic
arms. TD3's robustness and stability make it particularly
effective in reducing training time and improving
performance in dynamic environments.
Traditional control methods often require extensive and
complex computations that are impractical in dynamic
settings [3]. RL algorithms like TD3 offer an alternative by
dynamically adapting to the environment and continuous ly
optimizing strategies. However, TD3 still faces challenges in
effectively exploring new strategies, resulting in suboptimal
policies where the agent settles for locally optimal solutions
and adaptability issues that prevent it from quickly adjusting
to changes in dynamic environments [4].
Our approach introduces a contrastive learning module
that distinguishes explored and unexplored states, providing
additional rewards for discovering new regions. This targeted
incentive accelerates exploration, improvin g TD3's
adaptability and allowing robotic arms to better navigate
dynamic tasks like precise object sorting or assembly. This
module significantly enhances exploration efficiency and
accelerates policy discovery, leading to quicker adaptation
and reliable, high-precision control.
While previous intrinsic reward strategies often resulted in
unstable policies or overgeneralization, our contrastive
learning module directly balances exploration and
exploitation through a structured reward system. Despite the
potential challenges of tuning the reward scale, our solution
greatly improves TD3's learning process, yielding superior
policy optimization and control strategies for industrial
robotic arms.
II. R
ELATED WORK
A. TD3 in Robotic arm grasping
TD3 is a popular algorithm for controlling 7-DOF robotic
arms. TD3 addresses overestimation bias in Q -learning
algorithms by employing twin Q-networks and delayed policy
updates, improving stability and performance in continuous
control tasks.
TD3's application in robotic arm grasping has shown
promising results, enabling precise movements for grasping
and lifting objects [5]. Its ability to handle high -dimensional
action spaces and maintain sample efficiency makes it suitable
for complex manipulation tasks. However, TD3 faces
challenges in exploration, often resulting in suboptimal
policies due to insufficient exploration.
Enhancements to TD3, such as integrating intrinsic
motivation mechanisms and combining it with other RL
algorithms, have been explored to encourage more diverse
state exploration. These methods aim to overcome the
exploration challenges and improve performance in robotic
arm control tasks. Our proposed EECL module addresses this
by providing additional rewards for novel state discovery,
promoting more effective exploration and improved TD3
performance.
B. Exploration Methods in RL
Exploration is a critical challenge in RL, where the agent
must balance exploiting known inform ation to maximize
rewards and exploring new actions to discover better
strategies. Count -based exploration methods [6] provide
exploration bonuses for revisiting under-explored state-action
pairs [7]. Leshem Choshen extended these ideas by
constructing an additional MDP for exploration -value
estimation [8].
Curiosity-driven methods, such as those by Deepak Pathak
[9] and Yuri Burda [10], design intrinsic rewards to encourage
exploration in continuous state tasks. These rewards are based
on prediction errors or state novelty, promoting self-motivated
exploration. Optimistic initialization techniques, such as those
by Ian Osband [11], assign higher initial Q -values to rarely
visited state-action pairs, naturally encouraging exploration.

## Page 2

In robotic arm control, effective exploration is crucial for
discovering optimal policies. Our EECL module integrates
these principles by providing exploration rewards within the
TD3 framework, enhancing the agent's ability to explore novel
states and improve performance.
C. Contrastive Learning in DRL
Contrastive learning is effective for unsupervised and self-
supervised learning tasks, involving training models to
distinguish between similar and dissimilar data points. In
DRL, contrastive learning can enhance exploration by
identifying and rewarding novel states.
Applications of contrastive learning in DRL, such as those
by Aaron van den Oord [12] and Michael Laskin [13], have
improved representation learning and sample efficiency.
These methods train auxiliary networks to predict future states
or rewards, using contrastive losses to encourage diverse state
exploration.
Our EECL module builds on these ideas by incorporating
contrastive learning into TD3. By storing explored states in a
buffer and using a KDTree to identify novel states, the EECL
module provides additional exploration rewards, accelerating
exploration and leading to more effective strategy
optimization in robotic arm control tasks.
III. E
XPLORATION-ENHANCED CONTRASTIVE LEARNING
(EECL) MODULE
A. Objective
The goal of the Exploration -Enhanced Contrastive
Learning (EECL) module is to enhance the exploration
efficiency of the TD3 algorithm in controlling 7-DOF robotic
arms. The module achieves this by providing additional
rewards for encountering novel states, encouraging the agent
to explore more comprehensively and avoid suboptimal
policies.
Formally, let the state trajectory be denoted as 𝑇𝑇=
(𝑠𝑠
1, 𝑠𝑠2, … , 𝑠𝑠𝑇𝑇), where each state 𝑠𝑠𝑖𝑖 is encountered during the
learning process. The EECL module aims to maximize the
exploration reward by identifying and rewarding novel states.
To model the exploration process, we define the probability
𝑝𝑝(𝑠𝑠) of encountering a state 𝑠𝑠 as:

𝑝𝑝(𝑠𝑠) = � 𝑝𝑝(𝑠𝑠𝑖𝑖|, 𝑠𝑠𝑖𝑖−1, … , 𝑠𝑠1)
𝑇𝑇
𝑖𝑖=1
(1)
The exploration reward 𝑟𝑟𝑒𝑒 is computed for each novel state
identified during the trajectory, and the total exploration
reward is the sum of rewards for all novel states:

𝑅𝑅𝑒𝑒= � 𝑟𝑟𝑒𝑒(𝑡𝑡)
𝑡𝑡𝑡𝑡𝑇𝑇
(2)
The EECL module is trained to maximize this exploration
reward, thereby improving the agent's ability to discover new
strategies and optimize its policy effectively.
By promoting extensive exploration, the EECL module
helps the agent to avoid local optima and enhances its
adaptability to dynamic environments.
B. State Storage and Management
The EECL module employs a state buffer to store
previously encountered states and a KDTree for efficient state
management. This approach ensures that the module can
quickly and accurately identify whether a new state is novel.
• State Buffer : Stores the states encountered during
training. If the buffer reaches its maximum capacity,
the oldest states are removed to accommodate new
ones.
• KDTree Construction : Organizes the stor ed states
into a KDTree data structure, which facilitates efficient
nearest neighbor searches and comparisons.
The buffer and KDTree are updated as follows:
𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝑟𝑟← 𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝑟𝑟∪ {𝑠𝑠} (3)
𝐾𝐾𝐾𝐾𝑇𝑇𝑟𝑟𝐵𝐵𝐵𝐵← 𝐾𝐾𝐾𝐾𝑇𝑇𝑟𝑟𝐵𝐵𝐵𝐵(𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝐵𝑟𝑟) (4)
C. Novel State Identification
To identify novel states, the EECL module compares each
new state with the states stored in the KDTree using Euclidean
distance. A state is considered novel if its distance to the
nearest neighbor in the KDTree exceeds a predefined
threshold 𝜖𝜖.
Let 𝑠𝑠 be a new state and 𝑠𝑠′ be the nearest neighbor in the
KDTree. The state
𝑠𝑠 is novel if:
||𝑠𝑠− 𝑠𝑠′||2 ≥ 𝜖𝜖 (5)
If a state is determined to be novel, it is added to the state
buffer and the KDTree is updated accordingly.
D. Reward Assignment
Once a novel state is identified, the EECL module assigns
an exploration reward to the agent. This reward is initially set
to a maximum value and decays over time, balancing
exploration and exploitation.
The exploration reward can be formulated as:
𝑟𝑟𝑒𝑒= 𝑟𝑟𝑚𝑚𝑚𝑚𝑚𝑚× 𝛾𝛾𝑛𝑛 (6)
where:
• 𝑟𝑟𝑚𝑚𝑚𝑚𝑚𝑚 is the initial maximum exploration reward.
• 𝛾𝛾 is the reward decay factor.
• 𝑛𝑛 is the number of novel states discovered.
This decay mechanism ensures early exploration is heavily
rewarded while the incentive gradually reduces as more of the
state space is explored. By dynamically adjusting the reward
based on state novelty, the EECL module guides the agent
through a diverse state space, balancing exploration and
exploitation to achieve optimal policy. This strategy improves
the robustness and efficiency of the learned policy.
E. Module Architecture
The EECL module enhances TD3's exploration by storing
states, identifying novel states, and assigning rewards. Using
a KDTree for efficient nearest neighbor search, it quickly
identifies novel states. The exploration reward mechanism
dynamically adjusts based on state novelty, promoting
balanced exploration and exploitation.
Algorithm provides a pseudocode overview of the integration
of the EECL module with TD3.
Algorithm: TD3 with EECL:
Initialize critic networks
𝑄𝑄1, 𝑄𝑄2, and actor network π with
random parameters 𝜃𝜃1, 𝜃𝜃2, φ

## Page 3

Initialize target networks 𝜃𝜃1
′← 𝜃𝜃1, 𝜃𝜃2
′ ← 𝜃𝜃2, φ' ← φ
Initialize replay buffer 𝐵𝐵
Initialize state buffer 𝑆𝑆 and 𝐾𝐾𝐾𝐾𝑇𝑇𝑟𝑟𝐵𝐵𝐵𝐵
for 𝑡𝑡 = 1 to 𝑇𝑇 do
Select action with exploration noise 𝑎𝑎 ~ 𝜋𝜋𝜑𝜑(𝑠𝑠) + 𝜖𝜖 ,
𝜖𝜖 ~ 𝑁𝑁(0, 𝜎𝜎) and observe reward 𝑟𝑟 and new state 𝑠𝑠′
Store transition tuple (𝑠𝑠, 𝑎𝑎, 𝑟𝑟, 𝑠𝑠′) in 𝐵𝐵

if Novelty (𝑠𝑠′, 𝑆𝑆, 𝐾𝐾𝐾𝐾𝑇𝑇𝑟𝑟𝐵𝐵𝐵𝐵) then
𝑟𝑟𝑒𝑒 ← Compute exploration reward
Store state 𝑠𝑠′ in 𝑆𝑆 and update 𝐾𝐾𝐾𝐾𝑇𝑇𝑟𝑟𝐵𝐵𝐵𝐵
end if

Sample mini-batch of 𝑁𝑁 transitions (𝑠𝑠, 𝑎𝑎, 𝑟𝑟, 𝑠𝑠′) from 𝐵𝐵
𝑎𝑎′ ← 𝜋𝜋𝜑𝜑′(𝑠𝑠′) + 𝜖𝜖, 𝜖𝜖 ~ 𝑐𝑐𝑐𝑐𝑐𝑐𝑝𝑝(𝑁𝑁(0, 𝜎𝜎′), −𝑐𝑐, 𝑐𝑐)
𝑦𝑦 ← 𝑟𝑟 + 𝛾𝛾 𝑚𝑚𝑐𝑐𝑛𝑛𝑖𝑖=1,2 𝑄𝑄𝜃𝜃𝑖𝑖
′ (𝑠𝑠′, 𝑎𝑎′)
Update critics 𝜃𝜃𝑖𝑖 ← 𝑎𝑎𝑟𝑟𝑎𝑎𝑚𝑚𝑐𝑐𝑛𝑛𝜃𝜃𝑖𝑖𝑁𝑁−1 ∑(𝑦𝑦− 𝑄𝑄𝜃𝜃𝑖𝑖(𝑠𝑠, 𝑎𝑎))2
if 𝑡𝑡 mod 𝑑𝑑 == 0 then
Update 𝜑𝜑 by the deterministic policy gradient:
∇𝜑𝜑 𝐽𝐽(𝜑𝜑) = 𝑁𝑁−1∇𝑚𝑚𝑄𝑄𝜃𝜃1(𝑠𝑠, 𝑎𝑎)|𝑚𝑚=𝜋𝜋𝜑𝜑(𝑠𝑠)∇𝜑𝜑 𝜋𝜋𝜑𝜑(𝑠𝑠)
Update target networks:
𝜃𝜃𝑖𝑖
′← 𝜏𝜏𝜃𝜃𝑖𝑖+ (1 − 𝜏𝜏)𝜃𝜃𝑖𝑖
′
𝜑𝜑′← 𝜏𝜏𝜑𝜑+ (1 − 𝜏𝜏)𝜑𝜑′
end if
end for
IV. EXPERIMENTS
In this section, we evaluate the performance of the TD3
algorithm with the integrated EECL module. We describe our
experimental setup, present the results, and discuss the ir
implications.
A. Environment
We conducted our experiments in the Robosuite Panda
Lift task environment, a simulated ro botic manipulation task
where a 7 -DOF robotic arm is trained to lift a cube from a
table, as illustrated in Fig. 1.

Fig. 1. Robosuite Panda Block Lifting environment.
B. Results
Visual inspection of the agent's behavior as shown in Fig.
2. shows that the EECL-enhanced TD3 algorithm enables the
robotic arm to explore a wider range of strategies for lifting
the cube, leading to more robust and adaptable policies. The
baseline TD3, in contrast, tends to converge to suboptimal
strategies that do not generalize well to variations in the task.

Fig. 2. Learning curves comparsion of TD3 with EECL versus TD3 for
Robosuite Panda Block Lifting task. The shaded area indicates half of the
standard deviation of the average evaluation across 5 trials. The curves are
uniformly smoothed for better visual clarity.
The experimental results clearly demonstrate the
advantages of incorporating the EECL module into the TD3
algorithm. These benefits are evident in several key
performance metrics:
• Average Cumulative Reward: The EECL-enhanced
TD3 algorithm significantly outperforms the baseline
TD3 in terms of average cumulative reward. The
improvement is consistently observed across different
random seeds, indicating the robustness of our
approach.
• Convergence Speed: The EECL -enhanced TD3
demonstrates a faster convergence speed compared to
the baseline. The agent with the EECL module reaches
stable performance levels in fewer episodes,
highlighting the effectiveness of the enhanced
exploration strategy.
• Exploration Efficiency: The EECL module
significantly improves the exploration efficiency. The
rate of novel state discovery is higher in the EECL -
enhanced TD3, leading to more diverse experiences
and better policy optimization.
C. Evaluation
To assess our algo rithm, we evaluate its performance on
the robosuite Panda Lift task, utilizing the GymWrapper for
interfacing. The environment settings are kept unchanged to
ensure a fair comparison.
Our TD3 implementation employs a two -layer
feedforward neural network with 400 and 300 hidden nodes
respectively for the critic network, and 400 and 300 hidden
nodes for the actor network, both using rectified linear units
(ReLU) between each layer. The critic network receives both
state and action as input to the first laye r. We update the
network parameters using the Adam optimizer with a learning
rate of 0.001 for the actor and the AdamW optimizer with a
learning rate of 0.001 for the critic, along with a weight decay
of 0.005. After each time step, the networks are trained using
a mini -batch of 128 transitions sampled uniformly from a
replay buffer with a maximum size of 1,000,000 transitions.

## Page 4

The exploration -enhanced contrastive learning (EECL)
module is integrated into the TD3 framework. The EECL
module includes sever al parameters: state dimension
(state_dim), distance threshold for novel state identification
(threshold set to 0.1), initial maximum exploration reward
(max_exploration_reward set to 0.75), reward decay factor
(reward_decay set to 0.997), and maximum stat es stored
(max_states set to 1000). The KDTree mechanism is utilized
to manage the exploration states, where new states are added
and old states are pruned to maintain the maximum state limit.
Novel states are identified based on Euclidean distance
compared to historical data, ensuring efficient exploration.
Target policy smoothing is achieved by adding Gaussian
noise (mean = 0, standard deviation = 0.2) to the actions
chosen by the target actor network, which is clipped to the
range [-0.5, 0.5]. Delayed policy updates are used, where the
actor and target critic networks are updated every two
iterations. Target networks are updated with a soft update
parameter, τ, set to 0.005.
To mitigate the dependency on the initial policy
parameters, we employ a purely exploratory policy for the first
1000 time steps. Following this, an off -policy exploration
strategy is adopted by adding Gaussian noise with a standard
deviation of 0.1 to each action.
Each task is executed for 5000 time steps . During
evaluations, the ave rage reward over 10 episodes without
exploration noise is reported. Our results are averaged over 5
random seeds to ensure robustness.
We compare our algorithm against the baseline TD3 to
evaluate the impact of the EECL module on exploration
efficiency, co nvergence speed, and average cumulative
reward. The results show that the EECL -enhanced TD3
surpasses the baseline in all metrics, demonstrating significant
improvements in both efficiency and stability. Specifically,
the EECL module effectively accelerates the learning process,
allowing the agent to reach optimal performance more
quickly. This enhancement not only validates the module's
utility in complex control tasks but also highlights its potential
for broader applications in reinforcement learning.
V. C
ONCLUSION
In this paper, we addressed the issue of suboptimality in
Twin Delayed Deep Deterministic Policy Gradient (TD3)
when applied to the control of 7-DOF robotic arms. To tackle
the challenge of insufficient exploration, which often leads to
suboptimal policies, we proposed a novel Exploration -
Enhanced Contrastive Learning (EECL) module. This module
enhances exploration by providing additional rewards for
encountering novel states. It effectively stores previously
explored states in a buffer, identifies new states by comparing
them with historical data using a KDTree framework, and
assigns exploration rewards based on the novelty of the states
encountered.
Our results demonstrate that integrating the EECL module
into the TD3 algorithm significantly impro ves both
performance and stability. The EECL -enhanced TD3
algorithm shows a marked increase in average cumulative
reward, faster convergence speed, and greater exploration
efficiency compared to the baseline TD3. These
improvements are consistently observe d across different
random seeds, indicating the robustness and reliability of our
approach. The enhanced exploration strategy not only
accelerates the learning process but also leads to more diverse
experiences and better policy optimization, highlighting the
effectiveness of our method in overcoming the exploration
challenges inherent in reinforcement learning for robotic
control tasks.
Our findings suggest that the EECL module is a valuable
addition to other reinforcement learning algorithms,
enhancing exploration effectively. Future work will apply the
EECL module in various environments, including complex
tasks, to validate its versatility. Additionally, we plan to
integrate EECL with other RL algorithms like PPO and SAC
to evaluate its broader applica bility. This research aims to
refine the EECL module, contributing to more efficient
reinforcement learning strategies for complex robotic control
and beyond.
A
CKNOWLEDGMENT
The work desc ribed herein was conducted in the
Vibrations Robotics Mechatronics Lab of Department of
Power Mechanical Engineering at National Tsing Hua
University. Lab members ’ invaluable support and guidance
are much appreciated.
REFERENCES
[1] S. Thrun and A. Schwartz, "Issues in using function approximation for
reinforcement learning," in Proceedings of the 1993 connectionist
models summer school, 2014: Psychology Press, pp. 255-263.
[2] S. Fujimoto, H. Hoof, and D. Meger, "Addressing function
approximation error in actor -critic methods," in International
conference on machine learning, 2018: PMLR, pp. 1587-1596.
[3] A. A. Hayat, R. O. Sadanand, and S. K. Saha, "Robot manipulation
through inverse kinematics," in Proceedings of the 2015 conference on
advances in robotics, 2015, pp. 1-6.
[4] J. Wu, Q. J. Wu, S. Chen, F. Pourpanah, and D. Huang, "A -TD3: An
adaptive asynchronous twin delayed deep deterministic for continuous
action spaces," IEEE Access, vol. 10, pp. 128077-128089, 2022.
[5] F. Zhang, J. Xiong, S. Yuan, and K. Wen, "Research of Improved TD3
Robotic Arm Path Planning using E volutionary Algorithm," in 2023
WRC Symposium on Advanced Robotics and Automation (WRC
SARA), 2023: IEEE, pp. 269-275.
[6] M. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul, D. Saxton, and
R. Munos, "Unifying count -based exploration and intrinsic
motivation," Advances in neural information processing systems, vol.
29, 2016.
[7] G. Ostrovski, M. G. Bellemare, A. Oord, and R. Munos, "Count-based
exploration with neural density models," in International conference on
machine learning, 2017: PMLR, pp. 2721-2730.
[8] L. Choshen, L. Fox, and Y. Loewenstein, "Dora the explorer: Directed
outreaching reinforcement action -selection. arXiv 2018," arXiv
preprint arXiv:1804.04012.
[9] D. Pathak, P. Agrawal, A. A. Efros, and T. Darrell, "Curiosity -driven
exploration by self-supervised prediction," in International conference
on machine learning, 2017: PMLR, pp. 2778-2787.
[10] Y. Burda, H. Edwards, D. Pathak, A. Storkey, T. Darrell, and A. A.
Efros, "Large-scale study of curiosity-driven learning," arXiv preprint
arXiv:1808.04355, 2018.
[11] I. Osband, C. Blundell, A. Pritzel, and B. Van Roy, "Deep exploration
via bootstrapped DQN," Advances in neural information processing
systems, vol. 29, 2016.
[12] A. v. d. Oord, Y. Li, and O. Vinyals, "Representation learning with
contrastive predictive coding," arXiv preprint arXiv:1807.03748, 2018.
[13] M. Laskin, K. Lee, A. Stooke, L. Pinto, P. Abbeel, and A. Srinivas,
"Reinforcement learning with augmented data," Advances in neural
information processing systems, vol. 33, pp. 19884-19895, 202

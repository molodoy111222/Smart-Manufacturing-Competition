# Deep Reinforcement Learning-based Multi-task Optimization Algorithm for Industrial Robots

1st Xianshuang Zong\* School of Electrical Engineering Anhui Technical College Of Mechanical and Electrical Engineering Wuhu, 241002, Anhui, China zongxianshuang@163.com

2nd Shengxia Tan School of Computer and Information Technology Anhui Vocational and Technical College Hefei 230031, Anhui, China tansx@uta.edu.cn

Abstract—With the advancement of intelligent technologies, robots are increasingly integrated into various aspects of human production and daily life. As a result, the acquisition of operational skills by robots has emerged as a prominent research focus. However, due to the growing complexity of tasks, conventional machine learning methods are no longer sufficient to address the learning demands of robotic manipulation. Deep reinforcement learning (DRL) realizes autonomous learning and decision making of robot operation skills by controlling the policy network to interact with the environment. However, in practice, the high cost of robot interaction and the low efficiency of reinforcement learning samples have become bottlenecks restricting the wide application of DRL. In order to improve the robot's decisionmaking ability for complex tasks, this paper adopts a Dense2Sparse by network resetting (Dense2Sparse) to solve the problem of the difficulty in designing traditional dense reward functions. At the same time, a pruning mechanism is introduced to address the issue of slow convergence in multitask deep reinforcement learning models. The proposed approach is validated through a series of robotic arm grasping tasks.

Keywords-Deep reinforcement learning; Industrial robotics; Multi-task optimization; Dense2Sparse; Pruning strategy

# I. INTRODUCTION

In the contemporary world, the swift progress in smart technologies has fostered a novel paradigm of coexistence between humans and robots. Robots are becoming more and more capable and are increasingly used in various fields of human production and daily life[1]. At the same time, the widespread use of robots has aroused great interest in the research community, especially in the learning of robot operating skills. As tasks become more complex and diverse, traditional machine learning methods have been exposed as inadequate in enabling robots to acquire the sophisticated skills needed to handle complex tasks.

In view of the above problems, deep reinforcement learning (DRL) has garnered widespread scholarly focus in recent years. It provides a novel model in which a robot learns by interacting with its environment through a network of control strategies[2]. This interaction enables robots to acquire operational skills and make decisions autonomously. Although DRL holds significant promise for enabling robots to acquire skills, its practical deployment still encounters several challenges[3]. First, the sample efficiency of reinforcement learning is usually low. Robots may need a large number of samples to learn efficiently[4]. Second, the high cost of robot-environment interaction leads to a very time-drinking energyconsuming learning process, which further exacerbates the use of trajectories in multi-task for industrial robots[5].

To address these challenges and improve the decisionmaking ability of robots in complex tasks, this paper adopts an efficient switching-based reward function design method called Dense2Sparse by network resetting (Dense2Sparse). To tackle these issues and enhance robotic decision-making in complex scenarios, this work proposes adopts an efficient switching-based reward function design method, i.e., the dense reward function design method by network resetting (Dense2Sparse by network resetting, Dense2Sparse). This approach solves the problem of traditional dense reward function design. In addition, this paper also adopts the pruning technique to address the inefficiency in convergence speed of DRL models across multiple tasks.

A set of robotic arms grasping experiments is conducted to empirically verify the performance of the proposed algorithm. These experiments not only validate the improvement in learning efficiency and decisionmaking performance, but also highlight the potential of the proposed method in advancing the application of DRL in robot manipulation skill learning.

# II. RELATED WORK

Now, DRL is widely used in various robot multi-task optimization algorithms. Sartoretti et al.[6] proposed a collaborative path-planning model that leverages DRL's rapid decision-making capabilities, achieving faster and more stable performance than conventional multi-agent solutions. Kalashnikov et al.[7] introduced a decision reconstruction framework that enables adaptive information flow across different network layers by modifying and reorganizing the hierarchical structure in real time. The model was also embedded into the soft actor-critic (SAC) architecture to address optimization challenges arising from shared parameters in multi-task learning scenarios involving DRL agents. Rramuk et al.[8] developed a federated deep reinforcement learning (FDRL)-based network to tackle the issues in multi-robot systems (MRS), utilizing the double - delayed deep deterministic policy gradient (TD3) algorithm. Meanwhile, Wang et al.[9] proposed a planning module that blends hybrid bidirectional RRT techniques with DRL enhancements, enabling more efficient path exploration in complex robotic tasks. This method tackles the inherent issues of stochasticity in path planning and the inefficiency in convergence speed commonly associated with traditional rapidly-exploring random tree (RRT) algorithms. Yao et al.[10] developed a path planner using an artificial potential field method that combines an enhanced black hole potential field and deep reinforcement learning (DRL) to overcome the local stable point problem in complex task environments. Although the above methods have achieved great success, they still face challenges in highly dynamic environments and complex task interactions.

# III. THE PROPOSED METHODOLOGY

# A. Problem description

In automated industrial settings, robotic manipulators are frequently deployed for object picking and placement operations. A typical assembly line may involve hundreds of parts that need to be picked up and placed in specific locations. In a shop floor equipped with multiple robotic arms, the pickup process needs to satisfy the following conditions: (1) each part to be picked up can only be grasped by a single robotic arm so that the subset of tasks assigned to any one of the robotic arms does not overlap, and the sum of the subset of tasks for all the robotic arms constitutes the complete set of tasks; (2) the set of parts assigned to each robotic arm should be spatially dispersed as much as possible to minimize the occurrence of probability of collision; (3) the maximum working time and the working time difference of the robotic arms at each pickup station should be minimized.

The experiments in this paper use the ShadowHand family of continuous control benchmark environments for robotics Gym[11], open-sourced by OpenAI, which provides a set of complex and challenging continuous control tasks as shown in Figure 1.

![](images/c61188d587a058c1042902095240ce589410a8d498d9db1363becf2a76797ca6.jpg)  
Figure 1. Robotic simulation environment: HandReach-v0, HandManipulateBlock-v0, HandManipulateEgg-v0 and HandManipulatePen-v0.

# B. TD3

Within the domain of deep reinforcement learning, the TD3[12] method enhances the Deep Deterministic Policy Gradient (DDPG)[13] method, which primarily addresses the Q-value overestimation issue and the training instability found in DDPG. The TD3 algorithm effectively mitigates the bias of overestimating Q-values and enhances both the training stability and the algorithm's resilience by introducing technologies such as employs techniques like twin Q-networks, lagged policy updates, and smoothed target policies. In robot control tasks, the TD3 is applied to refine the robot’s motion control approach, enabling the robot to complete various operation tasks more efficiently and stably. In this paper, TD3 serves as the baseline model in this study, with its framework illustrated in Figure 2.

![](images/f9e843405fffa7721cf7525a0b8cd0cfdefacb956c6f4febc8ead78dda724939.jpg)  
Figure 2. TD3 Framework Diagram

# C. D2SR

The D2SR reward function[14] designs three additional dense reward functions based on the HER reward function[15] While traditional dense rewards continuously guide agents and facilitate efficient learning, they are often difficult to design and susceptible to noise. Furthermore, sparse reward functions are robust and taskaligned but suffer from inefficient exploration in early stages. To address this challenge, D2SR adaptively transforms dense signals into sparse rewards via a network reset strategy, effectively merging the learning efficiency of dense feedback with the resilience of sparse rewards. The default dense reward function $R _ { d i s } ^ { 1 }$ in HER can be expressed as:

$$
R _ { d i s } ^ { 1 } ( s _ { t } , a _ { t } ) = - d i s _ { 2 }
$$

where $d i s _ { 2 }$ denotes the Euclidean metric measuring the distance between the object and its target location, expressed in meters.

D2SR further develops three additional dense reward schemes, particularly considering the gap between the gripper and the object to enhance the agent's learning performance under dense reward guidance. The first one is $\bar { R } _ { d i s } ^ { 2 }$ , and it is formulated as:

$$
R _ { d i s } ^ { 2 } ( s _ { t } , a _ { t } ) = - d i s _ { 1 } - d i s _ { 2 }
$$

where $d i s _ { 1 }$ measures the Euclidean gap from the gripper to the object in meters. The second function, $R _ { d i s } ^ { 3 }$ , rescales these distances to the normalized range $( 0 , 1 )$ .

$$
R _ { d i s } ^ { 3 } ( s _ { t } , a _ { t } ) = 1 - t a n h ( d i s _ { 1 } ) + 1 - t a n h ( d i s _ { 2 } )
$$

In reinforcement learning, reward shifting has a significant impact on algorithm performance. Therefore, to amplify the magnitude of the reward signal shifting on performance, the third dense reward function $R _ { d i s } ^ { 4 }$ is developed by adding a bias of 1 to $R _ { d i s } ^ { 2 }$ to increase the absolute value of the reward, representing an improperly

set dense reward function.

$$
R _ { d i s } ^ { 4 } ( s _ { t } , a _ { t } ) = 1 - d i s _ { 1 } - d i s _ { 2 }
$$

Regarding the design of sparse reward functions, this study defaults to using the sparse reward mechanism originally proposed in HER, denoted as $R _ { s }$ , for the later performance optimization of D2SR. This sparse reward function is formally defined as:

$$
R _ { S } ( s _ { t } , a _ { t } ) = - \mathbb { I } [ d i s _ { 2 } < 0 . 0 5 ] - 1
$$

where $\mathbb { I } [ \cdot ]$ is a refers to an indicator function, yielding 1 when the condition is satisfied, and 0 otherwise. The agent receives a reward of -1 for incomplete tasks and a value of 0 upon successful task execution. The condition for task completion is that the distance $d i s _ { 2 }$ between the object and the target is less than 0.05 meters.

By integrating these reward functions, D2SR reduces the dependency on manually designed dense rewards and enhances the agent's ability to handle noisy environments. This design not only improves the agent's learning efficiency but also ensures robustness in complex tasks, making it particularly suitable for multi-task optimization in industrial robotics.

# D. Pruning Algorithm

This paper adopts the parameter gradient proposed in the literature[16] for measurement and evaluation, and combines it with the reinforcement learning[17] algorithm for pruning. In order to facilitate the processing of action values, the pruning strategy model is based on the TD3, which is shown in Figure 3. The output value of the policy network before pruning is $V ( \omega )$ , and the output value after pruning is $A ( \omega \square )$ , where $\omega$ represents the model parameters. In order to minimize the output difference before and after pruning, its loss function can be defined as:

$$
\begin{array} { r } { L o s s = \frac { 1 } { 2 n } { \sum _ { i } } \| V ( \omega ) - A ( \omega * ) \| _ { 2 } ^ { 2 } } \end{array}
$$

![](images/536197d5f71ab462f00533da632f05e554b205de698720cb7009c6581eb554c3.jpg)  
Figure 3. Pruning strategy process

# IV. EXPERIMENTAL RESULTS AND ANALYSIS

# A. Parameter settings

In this experiment, the Future sampling approach from HER is utilized, with the number of future goals set to $\mathrm { K } =$ 4, which means that 4 samples are taken from each state, and the original desired goal is replaced by the realized goal in the future time step of the trajectory. To maintain experimental consistency, four predetermined random seeds are consistently applied in all experiments, and the average test success rate is used as the evaluation criterion. In HandReach-v0 (Reach), HandManipulateBlock-v0 (Block), HandManipulateEgg-v0 (Egg) and HandManipulatePen-v0 (Pen) environments, the agent uses a single CPU core, the number of training epochs is 500, and each round is 50 episodes. In addition the experiments are conducted with actor and critic learning rates are configured as $1 \times 1 0 ^ { - 4 }$ and $2 \times 1 0 ^ { - 4 }$ , respectively.

# B. Comparison with other methods

According to the data presented in Table 1, the model we propose achieves a higher average success rate in grasping tasks combining the TD3 algorithm, the D2SR reward function and the pruning algorithm outperforms that of the other robot multitasking learning training models. The proposed model is able to effectively learn and perform tasks in HandReach-v0, HandManipulateBlock-v0, HandManipulateEgg-v0, and HandManipulatePen-v0 environments, demonstrating its superior performance and application potential in robot multitask learning.

TABLE 1. THE AVERAGE GRASPING SUCCESS RATE OF THE METHOD PROPOSED IN THIS PAPER AND OTHER MAINSTREAM METHODS ON DIFFERENT TASKS.   

<table><tr><td rowspan=1 colspan=1>Methods</td><td rowspan=1 colspan=1>Reach</td><td rowspan=1 colspan=1>Block</td><td rowspan=1 colspan=1>Egg</td><td rowspan=1 colspan=1>Pen</td></tr><tr><td rowspan=1 colspan=1>DQN[18]</td><td rowspan=1 colspan=1>63.12%</td><td rowspan=1 colspan=1>60.54%</td><td rowspan=1 colspan=1>65.41%</td><td rowspan=1 colspan=1>50.24%</td></tr><tr><td rowspan=1 colspan=1>DDPG[13]</td><td rowspan=1 colspan=1>72.86%</td><td rowspan=1 colspan=1>74.95%</td><td rowspan=1 colspan=1>78.55%</td><td rowspan=1 colspan=1>62.18%</td></tr><tr><td rowspan=1 colspan=1>SAC[19]</td><td rowspan=1 colspan=1>80.00%</td><td rowspan=1 colspan=1>75.31%</td><td rowspan=1 colspan=1>83.73%</td><td rowspan=1 colspan=1>70.95%</td></tr><tr><td rowspan=1 colspan=1>Ours</td><td rowspan=1 colspan=1>85.32%</td><td rowspan=1 colspan=1>81.74%</td><td rowspan=1 colspan=1>90.90%</td><td rowspan=1 colspan=1>75.00%</td></tr></table>

# C. Ablation Studies

As can be seen from Table 2, the introduction of the D2SR incentive function improves the accuracy of grasping on all four tasks. Based on $\mathrm { T D } 3 { + } \mathrm { D } 2 \mathrm { S R }$ , we compare the performance before and after introducing the pruning method in Table 3.

TABLE 2. COMPARISON OF GRASPING ACCURACY BEFORE AND AFTER THE INTRODUCTION OF D2SR IN ROBOT MULTITASK LEARNING MODELS.   

<table><tr><td rowspan=1 colspan=1>Methods</td><td rowspan=1 colspan=1>Reach</td><td rowspan=1 colspan=1>Block</td><td rowspan=1 colspan=1>Egg</td><td rowspan=1 colspan=1>Pen</td></tr><tr><td rowspan=1 colspan=1>TD3</td><td rowspan=1 colspan=1>81.25%</td><td rowspan=1 colspan=1>77.86%</td><td rowspan=1 colspan=1>84.00%</td><td rowspan=1 colspan=1>72.04%</td></tr><tr><td rowspan=1 colspan=1>TD3+D2SR</td><td rowspan=1 colspan=1>88.39%</td><td rowspan=1 colspan=1>84.17%</td><td rowspan=1 colspan=1>93.98%</td><td rowspan=1 colspan=1>80.75%</td></tr></table>

D2SR reduces the reliance on the design of dense reward functions and the design difficulty by dynamically transferring reward functions, combining the fast guidance of dense rewards and the robustness of sparse rewards. As shown in Table 2, compared with using only TD3, after introducing D2SR, the grasping accuracy of task 1 increased from $8 1 . 2 5 \%$ to $8 8 . 3 9 \%$ , task 2 increased from $7 7 . 8 6 \%$ to $8 4 . 1 7 \%$ , task 3 increased from $8 4 . 0 0 \%$ to $9 3 . 9 8 \%$ , and task 4 increased from $7 2 . 0 4 \%$ to $8 0 . 7 5 \%$ indicating that D2SR can use samples more efficiently, expedites learning progression, and facilitates faster convergence toward optimal strategies.

TABLE 3. PERFORMANCE COMPARISON OF ROBOT MULTITASK LEARNING MODELS BEFORE AND AFTER PRUNING   

<table><tr><td rowspan=1 colspan=1>Methods</td><td rowspan=1 colspan=1>Reach</td><td rowspan=1 colspan=1>Block</td><td rowspan=1 colspan=1>Egg</td><td rowspan=1 colspan=1>Pen</td></tr><tr><td rowspan=1 colspan=1>Accuracy beforepruning</td><td rowspan=1 colspan=1>88.39%</td><td rowspan=1 colspan=1>84.17%</td><td rowspan=1 colspan=1>93.98%</td><td rowspan=1 colspan=1>80.75%</td></tr><tr><td rowspan=1 colspan=1>Accuracy afterpruning</td><td rowspan=1 colspan=1>85.32%</td><td rowspan=1 colspan=1>81.74%</td><td rowspan=1 colspan=1>90.90%</td><td rowspan=1 colspan=1>75.00%</td></tr><tr><td rowspan=1 colspan=1>Loss of precision</td><td rowspan=1 colspan=1>3.07%</td><td rowspan=1 colspan=1>2.43%</td><td rowspan=1 colspan=1>3.08%</td><td rowspan=1 colspan=1>5.75%</td></tr><tr><td rowspan=1 colspan=1>The remainingparameters</td><td rowspan=1 colspan=1>43.56%</td><td rowspan=1 colspan=1>51.00%</td><td rowspan=1 colspan=1>46.77%</td><td rowspan=1 colspan=1>37.63%</td></tr><tr><td rowspan=1 colspan=1>FLOPS</td><td rowspan=1 colspan=1>53.03</td><td rowspan=1 colspan=1>57.25</td><td rowspan=1 colspan=1>74.13</td><td rowspan=1 colspan=1>40.46</td></tr></table>

As shown in Table 3, among the four robotics tasks, Task 1 loses $3 . 0 7 \%$ accuracy with $4 3 . 5 6 \%$ parameters remaining, Task 2 loses $2 . 4 3 \%$ accuracy with $5 1 . 0 0 \%$ parameters remaining, Task 3 loses $3 . 0 8 \%$ accuracy with $4 6 . 7 7 \%$ parameters remaining, and Task 4 loses $5 . 7 5 \%$ accuracy with only $3 7 . 6 3 \%$ parameters remaining. These results highlight the effectiveness of the presented framework in handling multi-task learning scenarios and then pruning and compressing the model can still maintain high accuracy under half of the compression.

# V. CONCLUSION

In this paper, a DRL framework for industrial robots to handle multi- task problems is proposed, including D2SR reward function and pruning strategy.The D2SR algorithm solves the difficulty of designing traditional dense reward function. In addition, the pruning method is used to solve the problem of slow convergence of DRL models in multitask scenario. In the object grasping example, compared with the traditional method, the method proposed in this paper shortens the working time of the robot, improves the working accuracy, and improves the optimization effect and computational efficiency of the robot when dealing with multi-tasking problems.

# REFERENCE

[1] Sanfilippo F, Zafar M H, Wiley T, et al. From caged robots to highfives in robotics: Exploring the paradigm shift from human–robot interaction to human–robot teaming in human–machine interfaces[J]. Journal of Manufacturing Systems, 2025, 78: 1-25.   
[2] Qian C, Ren H. Deep reinforcement learning in surgical robotics: enhancing the automation level[J]. Handbook of Robotic Surgery, 2025: 89-102.   
[3] Khadivi M, Charter T, Yaghoubi M, et al. Deep reinforcement learning for machine scheduling: Methodology, the state-of-the-art, and future directions[J]. Computers & Industrial Engineering, 2025: 110856.   
[4] Wang X, Wang Y, Su X, et al. Deep reinforcement learning-based air combat maneuver decision-making: literature review, implementation tutorial and future direction[J]. Artificial Intelligence Review, 2024, 57(1): 1.   
[5] Peng P, Lin W, Wu W, et al. A survey on computation offloading in edge systems: From the perspective of deep reinforcement learning approaches[J]. Computer Science Review, 2024, 53: 100656.   
[6] Sartoretti G, Kerr J, Shi Y, et al. Primal: Pathfinding via reinforcement and imitation multi-agent learning[J]. IEEE Robotics and Automation Letters, 2019, 4(3): 2378-2385.   
[7] Wang T, Ruan Z, Wang Y, et al. Control strategy of robotic manipulator based on multi-task reinforcement learning[J]. Complex & Intelligent Systems, 2025, 11(3): 175.   
[8] Pramuk M P, Kumar M V, Kashyap P S, et al. Goal Driven Multi-Robot Navigation in Simulated Environments with Federated Deep Reinforcement Learning[C]//2024 9th International Conference on Control and Robotics Engineering (ICCRE). IEEE, 2024: 114-120.   
[9] Wang J, Hirota K, Wu X, et al. Hybrid bidirectional rapidly exploring random tree path planning algorithm with reinforcement learning[J]. Journal of Advanced Computational Intelligence and Intelligent Informatics, 2021, 25(1): 121-129.   
[10] Yao Q, Zheng Z, Qi L, et al. Path planning method with improved artificial potential field—a reinforcement learning perspective[J]. IEEE access, 2020, 8: 135513-135523.   
[11] Brockman G, Cheung V, Pettersson L, et al. Openai gym[J]. arXiv preprint arXiv:1606.01540, 2016.   
[12] Domínguez-Barbero D, García-González J, Sanz-Bobi M Á. Twindelayed deep deterministic policy gradient algorithm for the energy management of microgrids[J]. Engineering Applications of Artificial Intelligence, 2023, 125: 106693.   
[13] Lillicrap T P, Hunt J J, Pritzel A, et al. Continuous control with deep reinforcement learning[J]. arXiv preprint arXiv:1509.02971, 2015.\   
[14] Dong K, Luo Y, Cheng E, et al. Balance between efficient and effective learning: Dense2sparse reward shaping for robot manipulation with environment uncertainty[C]//2022 IEEE/ASME International Conference on Advanced Intelligent Mechatronics (AIM). IEEE, 2022: 1192-1198.   
[15] Andrychowicz M, Wolski F, Ray A, et al. Hindsight experience replay[J]. Advances in neural information processing systems, 2017, 30.   
[16] Yeom S K, Seegerer P, Lapuschkin S, et al. Pruning by explaining: A novel criterion for deep neural network pruning[J]. Pattern Recognition, 2021, 115: 107899.   
[17] Vadera S, Ameen S. Methods for pruning deep neural networks[J]. IEEE Access, 2022, 10: 63280-63300.   
[18] Mnih V, Kavukcuoglu K, Silver D, et al. Human-level control through deep reinforcement learning[J]. nature, 2015, 518(7540): 529-533.   
[19] Haarnoja T, Zhou A, Hartikainen K, et al. Soft actor-critic algorithms and applications[J]. arXiv preprint arXiv:1812.05905, 2018.
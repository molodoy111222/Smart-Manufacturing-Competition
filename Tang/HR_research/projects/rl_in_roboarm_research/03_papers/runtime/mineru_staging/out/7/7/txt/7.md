# A Motion Planning Approach of Mobile Robots Based on Multi-Task Deep Reinforcement Learning

$1 ^ { \mathrm { s t } }$ Haotian Li College of Intelligence Science and Technology National University of Defense Technology Changsha, China haotli@126.com

$2 ^ { \mathrm { n d } }$ Changxin Zhang College of Intelligence Science and Technology National University of Defense Technology Changsha, China changxzhang@163.com

$3 ^ { \mathrm { r d } }$ Xinglong Zhang College of Intelligence Science and Technology National University of Defense Technology Changsha, China zhangxinglong $1 8 @$ nudt.edu.cn

Abstract—Recently, deep reinforcement learning has been applied to various fields, including motion planning for mobile robots. However, when applied to motion planning in dynamic environments, there are still issues such as slow convergence speed and insufficient planning success rate. Besides, during the motion planning process of a robot, conflicts may arise between its goal-oriented task and obstacle avoidance task, resulting in the robot being stuck or having difficulty finding the correct action. In this paper, a motion planning approach based on multitask deep reinforcement learning is proposed. In the proposed approach, we decompose the motion planning task into two subtasks: goal orientation and obstacle avoidance. Based on the Twin Delayed Deep Deterministic policy gradient algorithm, we apply the multi-task learning method of projecting conflicting gradients to handle the gradient conflicts between sub-tasks. It assists in finding better optimization directions for the actor network, which avoids overestimating the improvement of the dominant task while underestimating the performance of the nondominant task. We also improve the policy evaluation method of the Twin Delayed Deep Deterministic policy gradient algorithm. In designing the reward function, we incorporate the idea of artificial potential fields to increase the tendency of the robot to move away from obstacles and adapt to dynamic environments. Finally, we design comparative experiments for mobile robot motion planning, demonstrating that the proposed approach can improve the convergence speed of deep reinforcement learning and the success rate of motion planning.

Index Terms—deep reinforcement learning, motion planning, task decomposition, artificial potential field

# I. INTRODUCTION

With the progress and development of science and technology, mobile robots are gradually entering various fields, making people’s work and life more convenient. As the key to mobile robots, motion planning has become one of the research emphases in academia and industry. The task of motion planning is to enable the mobile robot to independently plan the motion to reach the target point from the starting point without collision under the condition of satisfying its motion model and constraints. In the past decades, many scholars have conducted in-depth research on this problem and put forward many effective algorithms, which have good performance in many application environments [1], [2].

When the application environment of mobile robots is more and more complex, the ability of self-adaptation and self-learning has become an important development direction. Traditional planning approaches have been unable to meet the needs of mobile robots. In this case, deep reinforcement learning, which combines the perceptual ability of deep learning with the decision-making ability of reinforcement learning, shows great potential [3]. Different from traditional motion planning algorithms that separate perception and planning, the motion planning algorithm based on deep reinforcement learning integrates them together [4].

However, there are still many issues in the application of deep reinforcement learning in motion planning, such as the high cost of training time and the low success rate of planning in the dynamic environment. Besides, during the motion planning process of a robot, conflicts may arise between its goal-oriented task and obstacle avoidance task, resulting in the inability of the robot to execute the correct actions. In order to alleviate such conflicts and improve the convergence speed and success rate of motion planning, we propose a motion planning approach based on multi-task deep reinforcement learning for the dynamic environment. We decompose the motion planning problem into two sub-tasks: goal orientation and obstacle avoidance. Then the method of multi-task learning is applied to handle gradient conflicts between subtasks. We have also improved the policy evaluation method to enable the deep reinforcement learning algorithm to better adapt to dynamic environments. In addition, we have incorporated the concept of artificial potential field (APF) into the design of the reward function, enabling the robot to avoid obstacles in dynamic environments. The contributions of this work are summarized below.

• For motion planning in the dynamic environment, we proposed an approach based on deep reinforcement learn-

ing. We divided motion planning into two sub-tasks: goal orientation and obstacle avoidance. Then we incorporated the idea of multi-task learning (MTL) to deal with the conflict between the two sub-tasks. We have employed an algorithm known as projecting conflicting gradients (PC-Grad). We also improved the way of policy evaluation to take more dynamic information into account, so that the algorithm can perform better in the dynamic environment. • We introduced the idea of artificial potential field in motion planning based on deep reinforcement learning to increase the tendency of the robot to move away from obstacles. • In order to simulate a more realistic environment, we have set up a dynamic environment in Gazebo, which includes both static obstacles and dynamic pedestrians. We evaluated the performance of our approach in the environment and proved that our approach can improve the convergence rate of deep reinforcement learning and the success rate of motion planning.

Section II presents the related work. Then section III elaborates the problem formulation of motion planning. The motion planning approach we designed is introduced in Section IV. Section $\mathrm { v }$ presents our experiments and results. Section VI provides the conclusion.

# II. RELATED WORKS

Different from traditional methods, motion planning based on deep reinforcement learning is an end-to-end machine learning approach and it has a better ability to be used in unknown environments. It draws on the idea of trial and error. Mobile robots constantly interact with the dynamic environment, so that the robot can get the optimal policy to realize the motion planning of mobile robots in the unknown dynamic environment.

The Deep Q-Network (DQN) model proposed in [5] is a representative of the value-based method. Inspired by DQN, van Hasselt et al. introduced neural networks into the Double Q-learning algorithm and proposed Deep double Q-network (DDQN) in [6], which improved the DQN algorithm and reduced the risk of overestimating Q value. Tai et al. used the DQN algorithm and took the depth image obtained by the camera as input to design a simulation environment with various obstacles and realized the motion planning of the mobile robot in the simulation environment in [7]. However, DQN can only deal with discrete motion sets of mobile robots, and can not deal with problems in continuous motion space well.

Deep reinforcement learning based on Actor-Critic (AC) framework has a good performance in processing robot motion planning tasks in continuous action space [8]. It can be used for indoor navigation [9] and target search [10]. [11] proposed Deep Deterministic Policy Gradient (DDPG) algorithm based on the AC framework model. It has performed well in completing tasks such as transportation and search of mobile robots [12]. In order to solve the problem that the Q value is overestimated in DDPG, Scott et al. proposed the Twin

Delayed Deep Deterministic policy gradient algorithm (TD3) [13]. [14] used TD3 for local navigation of mobile robots and completed motion planning of wheeled robots from robots to target points. Soft Actor-Critic (SAC) combines maximum entropy with AC structure, and performs much better than DDPG in some application fields [15]. It enables legged mobile robots to quickly learn walking skills [16]. Schulman et al. proposed Proximal Policy Optimization (PPO) to make the action selection of robots more exploratory in [17]. The Asynchronous Advantage Actor-Critic (A3C) algorithm allows robots to train asynchronously in parallel. It performs well in various continuous motion Spaces and reduces the need for hardware during training [18].

In recent years, there have been more applications of deep reinforcement learning in the field of mobile robotics. [19] used the fused data of 2D laser scanners and RGB-D cameras as input to realize the navigation of the robot in the real environment. [20] proposed an actor-critic structure whose policy is a function of the goal as well as the current state, which makes the algorithm converge faster. Zhang et al. used the depth image obtained by the camera as input to realize the motion planning of the mobile robot in the real indoor environment in [21]. Deep reinforcement learning is also suitable for legged robots with complex special structures, such as catapult-leg structure and wheel-leg structure [8].

# III. PROBLEM FORMULATION

Taking Fig. 1 as an example, the motion planning for mobile robots involves finding a sequence of motion control that satisfies both dynamic and static constraints in the environment, allowing the robot to move from its initial position to a target position without collision. The motion planning model takes the readings of lidar as input and outputs motion instructions.

The motion planning approach adopted in this paper is based on deep reinforcement learning, thus enabling the modeling of the problem using reinforcement learning. Moreover, the state transition matrix cannot be obtained by the robot directly. Therefore, we can treat this problem as a model-free reinforcement learning problem.

At each time step, the robot interacts with the environment by executing an action $a _ { t }$ , which changes the state $s _ { t }$ , and receives feedback from the environment in the form of a reward. Our motion planning approach does not require prior mapping and our robot only has partial observation rather than complete observation of the map. Therefore, for the deterministic policy gradient algorithm adopted in this paper, the problem can be formulated as finding the policy $\pi$ :

$$
\boldsymbol { a } _ { t } = \pi \left( \boldsymbol { s } _ { t } \right)
$$

where $a _ { t }$ represents the action taken by the robot at time step $t$ and $s _ { t }$ denotes the state at time step $t$ , which includes lidar data, target position information and the action $a _ { t - 1 }$ taken at the time step $t - 1$ .

This policy can generate a set of actions based on the states, which satisfies the constraints in the environment and enable the robot to move toward the target point. The robot needs to interact with the environment to obtain a large number of trajectories, from which it can acquire experiential data and optimize the policy. However, during the process of optimizing policies, conflicts may arise between the sub-tasks of goal orientation and obstacle avoidance, and many current motion planning approaches based on deep reinforcement learning exhibit imperfect performance in dynamic environments. Therefore, we propose a motion planning approach based on multi-task deep reinforcement learning.

![](images/12ba22b901c014c2aefa4c88de9800d3b18b2a43a8d5b4a47f88f1695a40dcfc.jpg)  
Fig. 1. Motion Planning in Environment

# IV. APPROACH

This section presents our motion planning approach based on deep reinforcement learning, which builds a task decomposition architecture.

# A. Design of approach with task decomposition and multi-task learning

The motion planning problem of mobile robots in complex dynamic environments can be decomposed into two major tasks: goal orientation and obstacle avoidance. If it is treated as a single task, conflicts may arise, and the critic network may not converge to reasonable state values. Thus we decompose the motion planning task into two sub-tasks, goal orientation and obstacle avoidance, and design two sets of critic networks to learn their corresponding value functions. We score the states based on goal orientation and obstacle avoidance. For the multi-task scenario after decomposition, we use PCGrad to alleviate gradient conflicts between the two tasks in order to avoid overestimating the improvement of the dominant task and underestimating the performance of the non-dominant task.

We design our approach on the TD3 algorithm [14]. Fig. 2 illustrates the overall structure of our approach. The distance information, the robots’ action and target point information are set as the system’s state. After task decomposition, our approach sets the critic network into two groups. Critic network 1 1, critic network 1 2, target critic network 1 1 and target critic network 1 2 correspond to the goal-oriented task. The reward values used in the parameter updating process are obtained from the goal-oriented reward function. Similarly, critic network 2 1, critic network 2 2, target critic network 2 1 and target critic network 2 2 correspond to the obstacle avoidance task. The reward values used in the parameter updating process are obtained from the obstacle avoidance reward function. For the actor network’s parameter updating process, rather than directly using the sum of gradients from the two tasks, we will use PCGrad to handle gradient conflicts in order to obtain better optimization directions. This allows the robot to balance between goal orientation and obstacle avoidance.

![](images/fa482ebe7d91c0590e5ea099a5cdd9a55bb3a7f283053d0ad7aba950ce1294d3.jpg)  
Fig. 2. The overall structure of the task decomposed motion planning approach. The target network corresponding to them has been omitted.

PCGrad will be introduced briefly [22]. In the context of multi-task learning, it is common to decompose it into multiple local problems corresponding to different tasks [23], [24]. Eventually, different distillation techniques are employed to combine the local models into a single multi-task policy [25], [26]. However, in this paper, we adopt a more concise and effective approach called project conflicting gradients (PCGrad), which allows for the use of a single shared model without the need for distillation. The cosine similarity $\phi _ { i j }$ is defined as the angle between two task gradients $g _ { i }$ and $g _ { j }$ . We define the gradients as conflicting when $\cos \phi _ { i j } < 0$ . PCGrad takes the following steps to address this problem:

1) Determine whether $g _ { i }$ conflicts with $g _ { j }$ by calculating the cosine similarity between vectors $g _ { i }$ and $g _ { j }$ , where negative values indicate gradient conflicts.   
2) If the cosine similarity is negative, we project the gradient of each task onto the normal plane of the gradient of the other task:

$$
g _ { i } = g _ { i } - { \frac { g _ { i } g _ { j } } { \left\| g _ { i } \right\| ^ { 2 } } }
$$

If there is no conflict between gradients, the original gradient $g _ { i }$ remains unchanged 3) Repeat the above process for all tasks randomly sampled from the current batch to obtain gP Ci . The final gradient direction can be obtained by:

$$
g ^ { P C } = \sum g _ { i } ^ { P C }
$$

PCGrad can alleviate gradient conflicts among different tasks and find better optimization directions. It can be applied by adjusting the gradient projection step in the optimizer.

To combine PCGrad with TD3, it is necessary to analyze the application of TD3 in multi-task reinforcement learning (RL). In multi-task RL, different reward functions can be set for different tasks and corresponding critic networks can be trained. For example, motion planning can be trained with two sets of networks, one for goal orientation and the other for obstacle avoidance, corresponding to two tasks.

The combination of PCGrad and TD3 is reflected in the process of updating the actor network parameters. The loss function can be viewed as the negative sum of the Q-values estimated by each critic network. Instead of using the vector sum of the gradients of each task and calculating the final gradient, the PCGrad algorithm is used for gradient surgery to obtain the gradient for updating the actor network parameters. The gradient is computed using the PCGrad algorithm, which addresses the issue of gradient conflicts between subtasks.

By incorporating PCGrad into the improved TD3 algorithm for multi-task DRL, the adverse effects caused by gradient conflicts can be alleviated. Moreover, it can avoid overestimation of improvement in dominant tasks and underestimating the performance of non-dominant tasks.

# B. Improvement of policy evaluation method

The critic network parameters update of the TD3 algorithm requires computing its target value and then minimizing the error between the network value and the target value using gradient descent. The target value is calculated based on the following formula:

$$
y  r _ { k } + \gamma \operatorname* { m i n } Q _ { \theta ^ { \prime } } ( s _ { k + 1 } , a _ { k + 1 } )
$$

where $y$ represents the target value, $r _ { k }$ is the reward obtained at time step $k$ , $( s _ { k + 1 } , a _ { k + 1 } )$ denotes the next state-action pair, and $Q$ represents the state-action value.

However, when the TD3 algorithm is applied to motion planning, the environment is often dynamic, and the actions taken by the robot are often coherent. Therefore, computing the target value solely based on the reward obtained at the current time step and the value function obtained by the next state-action pair may fail to meet practical needs [27]. To address this limitation, we propose the following modifications to the aforementioned formula:

$$
y  \sum _ { l = 0 } ^ { L - 1 } r _ { k + l } + \gamma ^ { L } \operatorname* { m i n } Q _ { \theta ^ { \prime } } ( s _ { k + L } , a _ { k + L } )
$$

where $y$ represents the target value, $r _ { k + l }$ is the reward obtained at time step $k { + } l$ , $\left( { { s } _ { k + L } } , { { a } _ { k + L } } \right)$ denotes the next $L$ state-action pair, and $Q$ represents the value function.

The multi-step policy evaluation can take into account the reward values of $L$ steps, which not only enables a more accurate evaluation of the actions and states in a dynamic environment but also accelerates the convergence of the critic networks.

# C. Deep Reinforcement learning Setup

1) State space and action space: The state $s _ { t }$ at time step $t$ includes lidar data $l _ { t }$ , the distance and angle from the robot to the target point, and the action $a _ { t - 1 }$ taken at the time step $t - 1$ . The laser data is divided into n equidistant sectors of $3 6 0 ^ { \circ }$ , and the nearest distance measurement in each sector is selected, forming the $\mathbf { n }$ -dimensional vector $l _ { t }$ . We design continuous motion space. The linear velocity range is [0,1] $\mathrm { ( m / s ) }$ and the angular velocity range is [-1,1] (rad/s).

2) Reward function with artificial potential field: In our algorithm architecture, there are two main tasks to be completed: one is to guide the mobile robot to the target point, and the other is to enable the mobile robot to autonomously avoid obstacles when moving to the target point. Therefore, two corresponding reward functions need to be designed. In order to design a dense reward function and promote the trend of robots avoiding obstacles, we consider incorporating the concept of artificial potential field into the reward function design.

The artificial potential field method is a local planning algorithm that incorporates the concept of potential fields. This algorithm assumes the existence of repulsive fields for obstacles and a gravitational field for the goal. The force that the robot receives from the field increases as the distance between the robot and the target or obstacle decreases. The resultant force in the potential field affects the motion of mobile robots.

When designing the reward function for obstacle avoidance tasks, we assume the existence of repulsive fields around the obstacles. The range information of lidar is regarded as discrete obstacle points. When the robot is not within the influence range of the obstacles, its potential energy value is zero. When the robot is within the influence range of the obstacles, the smaller the distance between them, the greater the potential energy value, and vice versa. We make the reward value proportional to the potential energy value. Moreover, when a collision is detected, the robot will receive a negative reward. Therefore, for the obstacle avoidance task, we define the reward function as:

$$
\mathrm { \Delta r _ { \ o b s } ~ } = \left\{ \begin{array} { c } { { - 1 0 0 \mathrm { \quad } , d _ { o b s } \leq d _ { \operatorname* { m i n } } } } \\ { { \sum - 0 . 5 k _ { 1 } \left( \frac { 1 } { d _ { o b s } } - \frac { 1 } { d _ { 0 } } \right) ^ { 2 } , d _ { o b s } > d _ { \operatorname* { m i n } } } } \end{array} \right.
$$

where $k _ { 1 }$ represents the proportion coefficient of the repulsive field, $d _ { o b s }$ represents the distance between the robot and the obstacle, and $d _ { 0 }$ is a threshold value that represents the influence range of the obstacle. The sum only takes into account the nearest $n ^ { \prime }$ obstacle points. $d _ { m i n }$ refers to the size of the robot.

The reward function for goal-oriented task does not adopt the concept of a gravitational field. It can be designed based on the speed and angular velocity of the mobile robot to reflect the time optimality and trajectory smoothness of motion planning. Moreover, when the target point is reached, the robot will receive a positive reward. So the reward function for goaloriented task is designed as:

$$
\mathrm { ~ r ~ } _ { \mathrm { g o a l } } = \left\{ \begin{array} { c } { { 8 0 , d _ { g o a l } \leq d _ { \operatorname* { m i n } } } } \\ { { k _ { 2 } v - k _ { 3 } \omega , d _ { g o a l } > d _ { \operatorname* { m i n } } } } \end{array} \right.
$$

where $k _ { 2 }$ and $k _ { 3 }$ are the proportionality coefficients for the velocity and angular velocity rewards, respectively; $v$ and $\omega$ denote the linear and angular velocities of the robot, while $d _ { g o a l }$ represents the distance between the robot and the target point.

![](images/74afe33c7d0e5de614183fee80c3e08ad8b8582343589e9edee7102538e57855.jpg)  
Fig. 3. Network architecture

![](images/322e37a8d8b8599623ab095f4b06b9d7ad6aad04024a6e3525480754bae104b7.jpg)  
Fig. 4. Simulation environment

3) Network architecture: The critic network and actor network are constructed separately [14]. Our algorithm employs multiple critic networks, but all of them share the same structure. Therefore, we will only introduce one of the critic networks here, as shown in Fig. 3(a). The critic network takes a pair of state $s$ and action $a$ as inputs. The state space and action space have been defined previously. $s$ and $a$ are separately fed into different fully connected layers, and then combined to output a parameter representing the Q value. The actor network is shown in Fig. 3(b). Rectified linear unit (ReLU) activation is applied after each layer. The last layer sends two action parameters to the output layer, representing the robot’s linear velocity and angular velocity, respectively.

# V. EXPERIMENTS AND RESULTS

# A. Experiments setup

The experiment was conducted in the Gazebo simulator to simulate a real environment. The training was performed on a computer equipped with an NVIDIA Geforce GTX. The simulation environment used in this study was modified from the open-source world model in [14], with dynamic obstacles added as shown in Fig. 4. The pedestrian in the environment will keep moving. The blue area represents the scanning range of the lidar. Each episode ended when the target point was reached, a collision was detected, or 500 steps were taken. The positions of the robot and the target point are randomly set in each episode.

# B. Experimental results

In the established simulation environment, we trained the mobile robot using different methods. Specifically, we employed the TD3 algorithm using the reward function without APF and with APF and the approach we have devised above using the reward function with APF. The form of the reward function with APF has been provided earlier, while the reward function without APF is defined in (8). The motion planning ability of the robot is evaluated every 50 episodes. The success rate is recorded during the evaluation process.

$$
\begin{array} { r } { R = \left\{ \begin{array} { c } { 8 0 , d _ { g o a l } \leq d _ { \operatorname* { m i n } } } \\ { k _ { 2 } v - k _ { 3 } \omega , d _ { g o a l } > d _ { \operatorname* { m i n } } , d _ { o b s } > d _ { \operatorname* { m i n } } } \end{array} \right. } \\ { - 1 0 0 , d _ { o b s } \leq d _ { \operatorname* { m i n } } } \end{array}
$$

where $k _ { 2 }$ and $k _ { 3 }$ are the proportionality coefficients for the velocity and angular velocity rewards, respectively; $v$ and $\omega$ denote the linear and angular velocities of the robot; $d _ { o b s }$ represents the distance between the robot and the obstacle and $d _ { g o a l }$ represents the distance between the robot and the target point

Before comparing the convergence rate of the algorithm with the success rate of motion planning, we first show the motion of our approach. Fig. 5(a)-5(f) show the process of robot transportation in the simulation environment. Fig. 6 shows the motion trajectory visualized by rviz, which successfully avoids both static and dynamic obstacles in the environment and reaches the target point.

To demonstrate the effectiveness of our approach in reducing training time, we evaluated the motion planning capability during the training process. A successful motion planning of a mobile robot is achieved when it is able to move from its initial position to the target position without any collisions. During the training process, we evaluated and recorded the success rate of motion planning every 50 episodes, as shown in Fig. 7(a) and Fig. 7(b). At the beginning of the training, the robot can only explore the environment and constantly collide with obstacles, resulting in a low success rate and high penalty value. As the number of training episodes increases, the success rate of robot motion planning also increases. It can be observed that TD3 without APF converges at around 2700 episodes, TD3 with APF converges at around 2300 episodes, while our approach converges at around 1500 episodes. The introduction of artificial potential fields and our improvement to the TD3 algorithm can both enhance the convergence speed of deep reinforcement learning. The introduction of artificial potential fields enhances the obstacle information obtained by the robot from the environment, enabling it to learn obstacle avoidance policy more quickly and improve the convergence speed of the algorithm. Our proposed improvements to the policy evaluation method can accelerate the convergence of the critic network towards the value function, while the integration of PCGrad can identify better optimization directions for the actor network, which can enhance the convergence speed of the algorithm.

We also conducted tests on the success rate of each approach. We utilized the trained network parameters for evaluation, allowing the robot to perform 500 motion planning tasks, and recorded its success rate, as shown in Table I. It can be observed that utilizing artificial potential fields to design reward functions can effectively enhance the tendency of robots to avoid obstacles and improve the success rate of motion planning. Moreover, it demonstrates the effectiveness of our approach in improving the success rate of motion planning. The task decomposition of motion planning combined with PCGrad to handle gradient conflicts can better balance goal orientation and obstacle avoidance, and improve the success rate of motion planning. The improvement of the evaluation method can take more time-varying environmental information into account, making the robot more adaptable to dynamic environments.

![](images/5f00246e12df2c59e6e465e6f0f38db0c9fcc61f9c62f9e102a779db14296487.jpg)  
Fig. 5. Motion process. A sample motion planning process was captured in chronological order.

![](images/d9753d75472e51328e5f2244edcb7664468a261009d3165be304eef0668249e6.jpg)  
Fig. 6. Trajectory in rviz

![](images/ce6f2f47b61668e5ff812a8f2963ed1cc4e220bece7edf3e513d03555ee7dc7c.jpg)  
Fig. 7. The result of the experiment. (a) The comparison of the success rate between TD3 without APF and TD3 with APF; (b) The comparison of success rate between TD3 with APF and ours

In the proposed approach, the motion planning task is decomposed into two sub-tasks: goal orientation and obstacle avoidance. Then multi-task learning is adopted on the basis of task decomposition. The TD3 algorithm is used as the basis, and two sets of critic networks are trained for the two sub-tasks. When updating the actor network parameters, a gradient surgery method called PCGrad is used to find a better optimization direction. Besides, we improve the TD3 policy evaluation method by using the multi-step policy evaluation. The idea of artificial potential field is incorporated into the reward function design to increase the tendency of the robot to stay away from obstacles. Finally, We design the experiment to verify that our improvements can accelerate the convergence of the DRL algorithm and increase the success rate of the motion planning task.

# VI. CONCLUSIONS

This paper proposes a task decomposed motion planning approach based on multi-task deep reinforcement learning.

Of course, there is still further work to be done in the future. When considering multi-task learning methods, we chose PCGrad, which can be further combined with other multi-task learning methods. In task decomposition, we divided motion planning into two sub-tasks, and in the future, there could be better and more detailed divisions.

# REFERENCES

TABLE ICOMPARISON OF APPROACHES  

<table><tr><td rowspan=1 colspan=1>Approaches</td><td rowspan=1 colspan=1>Success Rate</td><td rowspan=1 colspan=1>Convergence Speed</td></tr><tr><td rowspan=1 colspan=1>TD3without APF</td><td rowspan=1 colspan=1>80.2%</td><td rowspan=1 colspan=1>2700 episodes</td></tr><tr><td rowspan=1 colspan=1>TD3with APF</td><td rowspan=1 colspan=1>82%</td><td rowspan=1 colspan=1>2300 episodes</td></tr><tr><td rowspan=1 colspan=1>Ours</td><td rowspan=1 colspan=1>87.3%</td><td rowspan=1 colspan=1>1500 episodes</td></tr></table>

[1] S. LaValle, “Rapidly-exploring random trees: A new tool for path planning,” Research Report 9811, 1998.   
[2] A. H. Karami and M. Hasanzadeh, “An adaptive genetic algorithm for robot motion planning in 2d complex environments,” Computers & Electrical Engineering, vol. 43, pp. 317–329, 2015. unknown dynamic environments based on deep reinforcement learning,” Sensors, vol. 19, no. 18, p. 3837, 2019.   
[4] W. Schwarting, J. Alonso-Mora, and D. Rus, “Planning and decisionmaking for autonomous vehicles,” Annual Review of Control, Robotics, and Autonomous Systems, vol. 1, pp. 187–210, 2018.   
[5] V. Mnih, K. Kavukcuoglu, D. Silver, A. Graves, I. Antonoglou, D. Wierstra, and M. Riedmiller, “Playing atari with deep reinforcement learning,” arXiv preprint arXiv:1312.5602, 2013.   
[6] H. Van Hasselt, A. Guez, and D. Silver, “Deep reinforcement learning with double q-learning,” vol. 30, no. 1, 2016.   
[7] L. Tai and M. Liu, “Mobile robots exploration through cnn-based reinforcement learning.” Robotics and biomimetics, vol. 3, pp. 1–8, 2016.   
[8] H. SUN, C. Hu, and J. Zhang, “Deep reinforcement learning for motion planning of mobile robots,” Control and Decision, vol. 36, no. 6, p. 12, 2021.   
[9] J. Kulhanek, E. Derner, T. De Bruin, and R. Babu ´ ska, “Vision-based ˇ navigation using deep reinforcement learning,” pp. 1–8, 2019.   
[10] T. Li, J. Pan, D. Zhu, and M. Q.-H. Meng, “Learning to interrupt: A hierarchical deep reinforcement learning framework for efficient exploration,” in 2018 IEEE International Conference on Robotics and Biomimetics (ROBIO). IEEE, 2018, pp. 648–653.   
[11] T. P. Lillicrap, J. J. Hunt, A. Pritzel, N. Heess, T. Erez, Y. Tassa, D. Silver, and D. Wierstra, “Continuous control with deep reinforcement learning,” arXiv preprint arXiv:1509.02971, 2015.   
[12] C. Wang, J. Wang, J. Wang, and X. Zhang, “Deep reinforcement learning-based autonomous uav navigation with sparse rewards,” IEEE Internet of Things Journal, vol. 7, no. 7, pp. 6180–6190, 2020.   
[13] S. Fujimoto, H. Hoof, and D. Meger, “Addressing function approximation error in actor-critic methods,” pp. 1587–1596, 2018.   
[14] R. Cimurs, I. H. Suh, and J. H. Lee, “Goal-driven autonomous exploration through deep reinforcement learning,” IEEE Robotics and Automation Letters, vol. 7, no. 2, pp. 730–737, 2021.   
[15] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft actor-critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” PMLR, pp. 1861–1870, 2018.   
[16] J. I. Kim, M. Hong, K. Lee, D. Kim, Y.-L. Park, and S. Oh, “Learning to walk a tripod mobile robot using nonlinear soft vibration actuators with entropy adaptive reinforcement learning,” IEEE Robotics and Automation Letters, vol. 5, no. 2, pp. 2317–2324, 2020.   
[17] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, “Proximal policy optimization algorithms,” arXiv preprint arXiv:1707.06347, 2017.   
[18] Q. Liu, J. Zhai, Z. Zongchang, S. Zhong, Q. Zhou, P. Zhang, and X. Jin, “A survey on deep reinforcement learning,” Chinese Journal of Computers, pp. 1–27, 2018.   
[19] H. Surmann, C. Jestel, R. Marchel, F. Musberg, H. Elhadj, and M. Ardani, “Deep reinforcement learning for real autonomous mobile robot navigation in indoor environments,” arXiv preprint arXiv:2005.13857, 2020.   
[20] Y. Zhu, R. Mottaghi, E. Kolve, J. J. Lim, A. Gupta, L. Fei-Fei, and A. Farhadi, “Target-driven visual navigation in indoor scenes using deep reinforcement learning,” in 2017 IEEE international conference on robotics and automation (ICRA). IEEE, 2017, pp. 3357–3364.   
[21] J. Zhang, J. T. Springenberg, J. Boedecker, and W. Burgard, “Deep reinforcement learning with successor features for navigation across similar environments,” pp. 2371–2378, 2017.   
[22] T. Yu, S. Kumar, A. Gupta, S. Levine, K. Hausman, and C. Finn, “Gradient surgery for multi-task learning,” Advances in Neural Information Processing Systems, vol. 33, pp. 5824–5836, 2020.   
[23] S. Levine, C. Finn, T. Darrell, and P. Abbeel, “End-to-end training of deep visuomotor policies,” The Journal of Machine Learning Research, vol. 17, no. 1, pp. 1334–1373, 2016.   
[24] D. Ghosh, A. Singh, A. Rajeswaran, V. Kumar, and S. Levine, “Divideand-conquer reinforcement learning,” 2017.   
[25] G. Hinton, O. Vinyals, and J. Dean, “Distilling the knowledge in a neural network,” arXiv preprint arXiv:1503.02531, 2015.   
[26] W. M. Czarnecki, R. Pascanu, S. Osindero, S. Jayakumar, G. Swirszcz, and M. Jaderberg, “Distilling policy distillation,” pp. 1331–1340, 2019.   
[27] X. Zhang, Y. Peng, B. Luo, W. Pan, X. Xu, and H. Xie, “Modelbased safe reinforcement learning with time-varying state and control constraints: An application to intelligent vehicles,” arXiv preprint
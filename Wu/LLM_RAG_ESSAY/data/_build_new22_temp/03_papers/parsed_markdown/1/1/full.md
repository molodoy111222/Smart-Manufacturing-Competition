# High maneuverability control of Single-track Two-wheeled Robot in Narrow Terrain based on Reinforcement Learning

Qingyuan Zheng1, Xianjin $Z \mathrm { h u } ^ { 2 }$ , Yang Deng1, Yu Tian1, Zhang Chen1 and Bing Liang1

Abstract— The single-track two-wheeled (STTW) robot has the advantages of small size and flexibility, and it is designed to travel in narrow terrain such as mountains or jungles. In this article, a reinforcement learning-based control method is proposed to solve the problem that STTW robots drive fast in narrow terrain with limited visibility. This control method integrates STTW robot path planning, trajectory tracking, and balance control in a single framework. Based on this framework, we define state, action, and reward function for narrow terrain passing tasks. At the same time, we design the actor network and the critic network structures and use the Twin Delayed Deep Deterministic Policy Gradient (TD3) to train these neural networks to construct a controller. Next, we verify the proposed control method on a simulation platform. The simulation results show that the obtained controller allows the STTW robot to effectively pass the training terrain. In addition, this article conducts a simulation comparison to prove advantages of training with the TD3 algorithm and the effectiveness of the reward function.

# I. INTRODUCTION

A single-track two-wheeled (STTW) robot is an autonomous mobile robot with the structure of an unmanned bicycle or motorcycle. Since it has the characteristics of a speed block, small size, simple structure, and strong offroad capability, it has been widely applied in the fields of transportation, rescue and disaster relief, and field and military operations. The STTW robot is an underactuated system with static instability and dynamic stability. Therefore, some researchers have studied the balance control of STTW robots at normal driving speeds over the years [1], [2], [3]. As the related research has progressed, scholars have explored the STTW robot in a high-speed state [4], lowspeed state [5] and even a zero-speed state [6], [7], [8]. These studies have only considered driving on structured roads, so some scholars have studied the obstacle avoidance driving problem for STTW robots [9]. To solve the underactuated problem of the STTW robot system, many scholars have proposed adding additional actuators to the robot, such as the control moment gyro (CMG) [8], [10], [11], inverted pendulum [7], [12], [13] and reaction wheel [14], [15]. Their research has made important contributions to the development of STTW robots. However, these works are not thorough regarding the problem of STTW robots driving in unstructured terrain, and the related literature only involves research on obstacle avoidance of STTW robots. Little research has been conducted on narrow terrain which is a common unstructured terrain. However, passing through narrow terrain is an advantage of STTW robots, and studying this task can demonstrate their value. In addition, narrow terrain is more common in mountainous and jungle terrain, which includes many stones and trees, produces fog during the day, and lacks lights at night. These complex situations create low visibility. Therefore, this article studies fast driving of STTW robots in narrow terrain with limited visibility, and a control method that allows STTW robots to pass through narrow terrain is proposed. This control method is a coupled framework of balanced control, local path planning, and path tracking. Compared to traditional path planning and control methods, using reinforcement learning to achieve narrow terrain passing tasks has certain advantages. First, reinforcement learning can integrate path planning and control under a single framework. In this way, planning and control algorithms do not need to be designed separately. Second, this article uses the modelfree reinforcement learning algorithm to solve the problem, which avoids building a dynamic model for the STTW robot. In addition, reinforcement learning is more advantageous in handling control problem with a sophisticated state space.

The contributions of this article are as follows:

1) This article proposes a deep reinforcement learningbased STTW robot control method. This proposed method includes control and local path planning.   
2) In this article, the proposed control method is applied to realize STTW robot driving in narrow terrain with limited visibility. To the best of our knowledge, this paper is the first to study STTW robots in terms of narrow terrain.

The rest of this paper is organized as follows. In Section II, some related research activities are presented. Section III designed the control method for STTW robots. Simulation settings and results are provided in Section IV. The final section gives the conclusion of this article.

# II. RELATED WORK

Reinforcement Learning (RL) is a type of machine learning that learns the Markov Decision Process (MDP) of the optimal strategy by allowing the agent to continuously interact with the environment through a ”trial and error”

approach. Reinforcement learning has two important components: one that is value function-based and another that is policy gradient-based.

On the one hand, temporal difference learning [16] and Qlearning [17] are common reinforcement learning strategies based on value functions. Mnih et al. [18] used deep learning [19] combined with Q-learning and proposed a deep Qnetwork (DQN). To solve the problem of unstable training, the DQN uses the experience replay mechanism and target network technology. However, Q-learning has the problem of overestimating the action-value function. Hasselt et al. [20] proposed a Double DQN (DDQN) algorithm based on the DQN and Double Q-learning algorithm to solve this problem.

On the other hand, reinforcement learning algorithms based on policy gradients are also an important component of reinforcement learning, especially when applied in continuous action spaces. The more basic policy gradient algorithms include the REINFORCE [21] algorithm and the Actor-Critic (AC) [22] algorithm. Combining the ideas of the Deterministic Policy Gradient (DPG) [23], AC algorithm and DQN, Lillicrap et al. proposed the Deep Deterministic Policy Gradient (DDPG) [24]. Many scholars have improved the DDPG [25], [26], of which the most influential is the Twin Delayed Deep Deterministic Policy Gradient (TD3) [27]. The TD3 uses two critic networks for learning and delays updates to both the target network and the policy. These improvements address the DDPG overestimation problem and improve the training stability. To ensure that policy optimization is performed in a non-deteriorating direction, Schulman et al. proposed Trust Region Policy Optimization (TRPO) [28] , which can ensure that the policy optimization iterations are monotonically improved. To address the problem that the optimization problem in TRPO is difficult to solve and has high computational complexity, the Proximity Policy Optimization (PPO) [29] uses pruning technology to approximate TRPO’s objective function. Furthermore, Haarnoja et al. combined the AC and Maximum Entropy Model to propose the Soft Actor-Critic (SAC) [30]. In recent years, many studies have also applied reinforcement learning to STTW robots [31], [32], but these works do not involve the path planning of STTW robots.

# III. CONTROL METHOD FOR STTW ROBOTS WITH LOCAL PATH PLANNING

The STTW robot control method proposed in this article is developed for narrow terrain with limited visibility. This method uses reinforcement learning to construct the controller.

# A. Definition of State, Action, and Reward Function

First, we define the state of the robot as $s , s$ is divided into two components. The first component, $s _ { 1 }$ , is the information regarding the terrain ahead within $D _ { 1 }$ meters. Here, the terrain information must be discretized. First, the terrain heights that are $D _ { 1 }$ meters in front of the STTW robot and $D _ { 2 }$ meters on the left and right are sampled. One point is sampled every $D _ { 1 } / 4 0$ meters in the front, and one point is sampled every $D _ { 2 } / 2 0$ meters in the lateral direction. Then, the sampling point records the altitude data at the location. Finally, these data can form a $4 1 \times 4 1$ matrix. This process is shown in Figure 1. (The primary purpose of Figure. 1 is to illustrate the process, and the number of sampling points is not consistent with the number in the method.)

![](images/9d9b70f0904133fd068a43e44dc3a08516ffe529eba8ecf2193068a745583a83.jpg)  
Fig. 1. State $s _ { 1 }$ settings.

The second component, $s _ { 2 }$ , is a 10-dimensional vector used to represent the robot’s state information. $s _ { 2 } =$ $\left[ a _ { k - 1 } , \nu _ { p } , \theta , \dot { \theta } , \bar { \Psi } _ { Y } , \Psi _ { R } , \dot { \Psi } _ { Y } , \dot { \Psi } _ { R } , \ddot { \Psi } _ { Y } , \ddot { \Psi } _ { R } \right]$ . Among them, $a _ { k - 1 }$ represents the action at the previous moment, $\nu _ { p }$ indicates the speed of the robot, and $\theta$ and $\dot { \theta }$ represent the angle and angular velocity of the robot front wheel steering. $\Psi _ { Y }$ , $\dot { \Psi } _ { Y }$ and $\ddot { \Psi } _ { Y }$ represent the robot’s yaw angle, yaw angular velocity and yaw angular acceleration, and $\Psi _ { R }$ , $\dot { \Psi } _ { R }$ and $\ddot { \Psi } _ { R }$ represent the robot’s roll angle, roll angular velocity, and roll angular acceleration. The system coordinates for the STTW robot are shown in Figure 2.

![](images/95f52074cff562e54a80e29f205470bde3d552a9f9ba283f60720d647b26f51e.jpg)  
Fig. 2. System coordinates.

In this paper, the task of passing through narrow terrain is supposed to be a fixed-speed driving task. The robot needs to maintain balance and steer through the steering, so the action taken by the agent is the steering torque. $a = [ F _ { s t } ]$ , $F _ { s t }$ represent the rotational torque needed by the robot’s

steering motor.

To successfully pass through narrow terrain, we construct an efficient reward function.

$$
r = C _ { 1 } - C _ { 2 }
$$

where $C _ { 1 }$ represents the bonus points obtained by the STTW robot during the driving process. (the longer the distance traveled, the more bonus points are obtained.) $C _ { 2 }$ represents the penalty assigned when the robot falls into a canyon or hits an obstacle.

![](images/fdbe032e796b27f3d6f3479e2dcd74097f7cce50e685438dcb812f44b759d735.jpg)  
Fig. 3. Network structure: (a) Actor network and (b) Critic network.

# C. Training Algorithms

This article uses a reinforcement learning algorithm, TD3 [27], as the training algorithm. During the training process, the actor network generates an action input for the information processing module. Then, the information processing module converts the action into the STTW robot’s steering torque and plugs it into the dynamic model. The dynamic model is solved according to the input, and then the solved robot position and attitude data are transmitted to the information processing module. The information processing module calculates the states $s _ { 1 } , \ s _ { 2 }$ and the reward value r according to these data and transmits it to the agent. The agent uses the data in the replay buffer to update the network.

# IV. SIMULATION SETTINGS AND RESULTS

In this study, we used MATLAB/Simulink and BikeSim as the simulation platform. BikeSim is a motorcycle dynamics simulation software that can simulate motorcycle driving and calculate the corresponding physical indicators.

# A. Terrain Structure

The terrain structure map used for training is shown in Figure 4. The total length of the runway was 100 meters, the width of the narrow section was 1 meter, and the runway was 3 meters above the ground. There were two obstacles on both sides of the runway at 63 meters, and the road width between the obstacles was 0.8 meters.

# B. Network Structure

![](images/9f2399f4df53d653ad980542d4f3289c96f90d1545a098b72cdc47277d111a2d.jpg)  
Fig. 4. Terrain construction.

The control method adopted in this article has two critic networks and one actor network with the same structure; these structures are shown in Figure 3. Figure 3(a) depicts the actor network, with two inputs: terrain information $s _ { 1 }$ and robot attitude information $s _ { 2 }$ . These information generate 2-dimensional actions through the network. Compared with the actor network, the critic network must add an action input. The output of critic network is also a one-dimensional action value that is used to evaluate the quality of the actor network’s output action value.

# B. Simulation Parameter Settings

Regarding the relevant parameters of reinforcement learning, the control frequency was $2 5 \mathrm { H z }$ . The maximum duration of each episode was 11 seconds, and the discount factor was 0.998. The size of random experience mini-batch was 250, and the target network update coefficient was $1 0 ^ { - 3 }$ . To set the sampling points, $D _ { 1 }$ was set to 10 meters, and $D _ { 2 }$ was set to 2.5 meters. For convenience during training, the sampling points that the robot could pass were marked as 1, and the sampling points that could not be passed were marked as -1. The reward function was set as follows:

![](images/b2c50e22c3f78fdb545bc888f47443bb66b6abef3b123a66637fe148b130a765.jpg)  
Fig. 5. Results of STTW robot driving on narrow terrain. (a) front wheel trajectory (b) steering angle (c) roll angle (d) yaw angle.

$$
r = C _ { 1 } - C _ { 2 }
$$

where

$$
C _ { 1 } = \left\{ \begin{array} { l l } { 0 } & { x \leq 5 } \\ { 0 . 2 } & { 5 < x \leq 1 0 } \\ { 0 . 4 } & { 1 0 < x \leq 1 5 } \\ { 0 . 6 } & { 1 5 < x \leq 2 3 . 5 } \\ { 1 . 2 } & { 2 3 . 5 < x \leq 3 5 } \\ { 1 . 4 } & { 3 5 < x \leq 4 3 . 5 } \\ { 2 } & { 4 3 . 5 < x \leq 6 3 . 5 } \\ { 2 . 5 } & { x \geq 6 3 . 5 } \end{array} \right.
$$

and

$$
C _ { 2 } = { \left\{ \begin{array} { l l } { 3 \quad } & { { \mathrm { i f ~ t h e ~ r o b o t ~ f a l l s ~ o f f } } } \\ { 4 \quad } & { { \mathrm { i f ~ t h e ~ r o b o t ~ c o l l i d e s } } } \end{array} \right. }
$$

The driving speed of STTW robot was set to $2 5 ~ \mathrm { k m / h }$ . The robot can only perceive the geographic information 10 meters

ahead, meaning there were only 1.44 seconds during which the robot could react and adjust its attitude. This high-speed driving task is therefore relatively difficult.

# C. Training Results

After training, we constructed an STTW robot controller for narrow terrain. The trajectory of the STTW robot on the training terrain is shown in Figure 5(a). When the STTW robot was 13.5 meters in front of the runway, it drove in the middle of the road as much as possible and maintained its body balance. When the robot reached 13.5 meters (point A), it observed that the terrain 10 meters ahead may require it to turn left; therefore, it took the appropriate action of turning the front wheel to the left. As seen in Figure 5(b), the front wheel began to deflect to the left at the 1.9th second. At the same time, it can be seen from Figure 5(c) that the body began to lean to the left. When the STTW robot had driven to 24 meters (point B), the received information indicated a narrow road section with a width of one meter, so it began to adjust the angle of the front wheel. When it had driven to 31 meters (point C), the robot considered that the front should turn right and adjusted the steering to deflect to the right. It can be seen from Figure 5(c) and Figure 5(d) that at 4.6 seconds, the body leaned to the left, and the yaw angle began to gradually decrease. When the STTW robot drove to 58 meters(point D), it perceived a narrower road of 0.8 meters wide ahead. Therefore, it adjusted the steering angle to pass this road smoothly. Finally, the STTW robot again drove onto a narrow road with a width of 1 meter and then successfully completed the task of passing through all the narrow terrain.

![](images/d88bfdf25e16c01b015f346554b16a5c90a4894fbb21a26728c057dd5c4a8431.jpg)  
Fig. 6. Comparison between different reinforcement learning control algorithms. (a) The average reward of the last 30 episodes. (b) The average maximum distance of the last 30 episodes.

# D. Comparison between Different Reinforcement Learning Training Algorithms

This paper proposes a framework of STTW robot path planning and control methods based on reinforcement learning. The framework can not only use TD3 as the training algorithm for the agent, but also other reinforcement learning algorithms. For example, DDQN, DDPG and PPO can be used as training algorithms for our framework. The DDQN is a reinforcement learning algorithm based on the value function, which requires the action value output by the agent to be discrete. Therefore, we define the output of the DDQN as 11 actions that range from -10N to 10N, and we set an action every 2N. The comparison results of the simulation are shown in Figure 6. As can be seen from Figure 6(a), TD3 has the fastest training speed and is relatively stable after convergence. From Figure 6(b), it can be seen that after TD3’s 2805th training episode, the robot can pass the entire runway.

![](images/3410c8770f75d7e4a61825972e2a9046c7bf4fb4a002ae99a7a6edb5ab27098e.jpg)  
Fig. 7. Comparison between different reward functions. (a) The average reward of the last 30 episodes. (b) The average maximum distance of the last 30 episodes.

# E. Comparison between Different Reward Functions

This article proposes a reward function that allows STTW robots to complete narrow terrain passing tasks. To discuss the effect of this reward function, we conducted comparative training on different reward functions. The reward function for the comparison is as follows:

$$
r _ { 0 } = C _ { 1 } - C _ { 2 }
$$

$$
r _ { 1 } = C _ { 1 }
$$

$$
r _ { 2 } = 1 - C _ { 2 }
$$

The comparison results are shown in Figure 7, where r0 represents the reward function used in section 4 It can be seen from Figure 7(a) that this reward function converges faster than other reward value functions. It can be seen from Figure 7(b) that $r _ { 1 }$ and $r _ { 2 }$ has completed the task of passing through narrow terrain at the end of training.

# V. CONCLUSION

In this article, we proposed an STTW robot control method with local path planning to adapt to narrow terrain with limited visibility. First, we defined the state and action according to the framework of reinforcement learning and designed a reward function that is effective for narrow terrain tasks. We also conducted comparative training to verify the effectiveness of the reward function. Second, according to the defined state,we designed the reward function, the actor network structure and the critic networks structure. Then, we used the TD3 algorithm to train these neural networks and constructed a controller for the STTW robot. The comparative training results show that using TD3 results in a faster training speed than other reinforcement learning algorithms. Finally, we tested the trained controller and verify that it can perform well when tasked with passing through narrow terrains. In the future, the STTW robot control method proposed in this article can be applied on a wider scale, especially to more complex narrow terrain.

# REFERENCES

[1] Y. Tanaka and T. Murakami, ”A study on straight-line tracking and posture control in electric bicycle,” IEEE Transactions on Industrial Electronics, vol. 56, no. 1, pp. 159-168, 2008.   
[2] K. J. Astrom, R. E. Klein, and A. Lennartsson, ”Bicycle dynamics and control: adapted bicycles for education and research,” IEEE Control Systems Magazine, vol. 25, no. 4, pp. 26-47, 2005.   
[3] Y. Sun, M. Zhao, B. Wang, X. Zheng, and B. Liang, ”Polynomial controller for bicycle robot based on nonlinear descriptor system,” in IECON 2020 The 46th Annual Conference of the IEEE Industrial Electronics Society, 2020: IEEE, pp. 2792-2797.   
[4] S. Suryanarayanan, M. Tomizuka, and M. Weaver, ”System dynamics and control of bicycles at high speeds,” in Proceedings of the 2002 American Control Conference (IEEE Cat. No. CH37301), 2002, vol. 2: IEEE, pp. 845-850.   
[5] Y. Yu and M. Zhao, ”Steering control for autonomously balancing bicycle at low speed,” in 2018 IEEE International Conference on Robotics and Biomimetics (ROBIO), 2018: IEEE, pp. 33-38.   
[6] Y. Zhang, J. Li, J. Yi, and D. Song, ”Balance control and analysis of stationary riderless motorcycles,” in 2011 IEEE International Conference on Robotics and Automation, 2011: IEEE, pp. 3018-3023.   
[7] L. Keo and M. Yamakita, ”Control of an autonomous electric bicycle with both steering and balancer controls,” Advanced Robotics, vol. 25, no. 1-2, pp. 1-22, 2011.   
[8] H. Yetkin, S. Kalouche, M. Vernier, G. Colvin, K. Redmill, and U. Ozguner, ”Gyroscopic stabilization of an unmanned bicycle,” in 2014 American Control Conference, 2014: IEEE, pp. 4549-4554.   
[9] S. Stasinopoulos, M. Zhao, and Y. Zhong, ”Human behavior inspired obstacle avoidance & road surface quality detection for autonomous bicycles,” in 2015 IEEE International Conference on Robotics and Biomimetics (ROBIO), 2015: IEEE, pp. 2121-2126.   
[10] A. Beznos et al., ”Control of autonomous motion of two-wheel bicycle with gyroscopic stabilisation,” in Proceedings. 1998 IEEE International Conference on Robotics and Automation (Cat. No. 98CH36146), 1998, vol. 3: IEEE, pp. 2670-2675.   
[11] P. Wang, J. Yi, and T. Liu, ”Stability and control of a rider?bicycle system: Analysis and experiments,” IEEE Transactions on Automation Science and Engineering, vol. 17, no. 1, pp. 348-360, 2019.   
[12] P. Seekhao, K. Tungpimolrut, and M. Parnichkun, ”Development and control of a bicycle robot based on steering and pendulum balancing,” Mechatronics, vol. 69, p. 102386, 2020.   
[13] C.-L. Hwang, H.-M. Wu, and C.-L. Shih, ”Fuzzy sliding-mode underactuated control for autonomous dynamic balance of an electrical bicycle,” IEEE transactions on control systems technology, vol. 17, no. 3, pp. 658-670, 2009.   
[14] Y. Kim, H. Kim, and J. Lee, ”Stable control of the bicycle robot on a curved path by using a reaction wheel,” Journal of Mechanical Science and Technology, vol. 29, no. 5, pp. 2219-2226, 2015.   
[15] L. Chen et al., ”Robust control of reaction wheel bicycle robot via adaptive integral terminal sliding mode,” Nonlinear Dynamics, vol. 104, no. 3, pp. 2291-2302, 2021.   
[16] R. S. Sutton, ”Learning to predict by the methods of temporal differences,” Machine learning, vol. 3, no. 1, pp. 9-44, 1988.   
[17] C. J. Watkins and P. Dayan, ”Q-learning,” Machine learning, vol. 8, no. 3, pp. 279-292, 1992.   
[18] V. Mnih et al., ”Playing atari with deep reinforcement learning,” arXiv preprint arXiv:1312.5602, 2013.   
[19] I. Goodfellow, Y. Bengio, and A. Courville, Deep learning. MIT press, 2016.   
[20] H. Van Hasselt, A. Guez, and D. Silver, ”Deep reinforcement learning with double q-learning,” in Proceedings of the AAAI conference on artificial intelligence, 2016, vol. 30, no. 1.   
[21] R. J. Williams, ”Simple statistical gradient-following algorithms for connectionist reinforcement learning,” Machine learning, vol. 8, no. 3, pp. 229-256, 1992.   
[22] J. Peters and S. Schaal, ”Natural actor-critic,” Neurocomputing, vol. 71, no. 7-9, pp. 1180-1190, 2008.   
[23] D. Silver, G. Lever, N. Heess, T. Degris, D. Wierstra, and M. Riedmiller, ”Deterministic policy gradient algorithms,” in International conference on machine learning, 2014: PMLR, pp. 387-395.   
[24] T. P. Lillicrap et al., ”Continuous control with deep reinforcement learning,” arXiv preprint arXiv:1509.02971, 2015.   
[25] M. Vecerik et al., ”Leveraging demonstrations for deep reinforcement learning on robotics problems with sparse rewards,” arXiv preprint arXiv:1707.08817, 2017.   
[26] M. Hausknecht and P. Stone, ”Deep reinforcement learning in parameterized action space,” arXiv preprint arXiv:1511.04143, 2015.   
[27] S. Fujimoto, H. Hoof, and D. Meger, ”Addressing function approximation error in actor-critic methods,” in International conference on machine learning, 2018: PMLR, pp. 1587-1596.   
[28] J. Schulman, S. Levine, P. Abbeel, M. Jordan, and P. Moritz, ”Trust region policy optimization,” in International conference on machine learning, 2015: PMLR, pp. 1889-1897.   
[29] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, ”Proximal policy optimization algorithms,” arXiv preprint arXiv:1707.06347, 2017.   
[30] T. Haarnoja et al., ”Soft actor-critic algorithms and applications,” arXiv preprint arXiv:1812.05905, 2018.   
[31] S. Choi, T. P. Le, Q. D. Nguyen, M. A. Layek, S. Lee, and T. Chung, ”Toward self-driving bicycles using state-of-the-art deep reinforcement learning algorithms,” Symmetry, vol. 11, no. 2, p. 290, 2019.   
[32] X. Zhu, X. Zheng, Q. Zhang, Z. Chen, Y. Liu, and B. Liang, ”Natural Residual Reinforcement Learning for Bicycle Robot Control,” in 2021 IEEE International Conference on Mechatronics and Automation (ICMA), 2021: IEEE, pp. 1201-1206.
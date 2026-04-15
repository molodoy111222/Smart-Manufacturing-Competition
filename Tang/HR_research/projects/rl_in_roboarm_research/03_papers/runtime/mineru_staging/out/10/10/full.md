# Sim-to-Real Transfer for Robotics using Model-free Curriculum Reinforcement Learning

Mochammad Rizky Diprasetya, Ali Nafih Pullani, Andreas Schwung Department of Automation Technology and Learning Systems South Westphalia University of Applied Sciences Soest, Germany   
{diprasethya.mochammadrizky, pullani.alinafih, schwung.andreas} $@$ fh-swf.de

Abstract—In this paper we propose a novel approach for transfer of model-free Reinforcement Learning (RL) methods from simulation to a real-world model of a six-link robotic arm for industrial tasks. We develop an alternative approach to training robots for industrial tasks solely using a simulation of the system instead of the physical model itself as direct training on the physical robot models is a time and energy-consuming endeavor. The use of simulations not only ensures safe and controlled training implementation but also permits parallelization of the environment for improved training speed. As actions learned through the reinforcement learning approach in simulation often underperform in the real world because of the considerable gap in modeling real-world physical effects involved in robot actuation we therefore focuses on developing a iterative learning scheme using increasingly more high-fidelity models of the robot and the subsequent transfer. The experimental results prove the effectiveness of the proposed approach where combining the finetuned RL algorithm with the high-fidelity simulation of the robot resulted in a hundred percent task completion rate in simulation and subsequently in the real world.

Index Terms—Sim-to-real transfer, Reinforcement learning, Curriculum learning, robotics

# I. INTRODUCTION

The industrial sector is undergoing rapid technological advancements to become an interconnected intelligent system capable of improved production efficiency, quality, and higher flexibility, owing to the recent developments in the Internet of Things (IoT), Artificial Intelligence (AI), and Robotics. Even though robots are widely used in conventional industries, they require extensive programming and human interventions. Deep reinforcement learning (DRL) approaches offer an alternative framework that enables the robot to learn from its experience and adapt to new environments with limited human interventions.

DRL has been successfully implemented for various applications in robotics. However, most of the RL implementations in robotics are in a simulated environment of the robot rather than in the real world. This is primarily due to the high data generation requirement for training the RL algorithms. Acquiring high-quality data in large volumes requires operating the robots multiple times, which is a cumbersome process that leads to high energy consumption and potential damage to the system. An alternative for acquiring data from the physical robot is to collect data from a high-fidelity simulation of the robot and transfer the learning from the virtual experience with flexible policy to the real world. A versatile policy that bridges the gap between the simulated and real world can be obtained by carefully fine-tuning the learning process. However, detailed physics simulations as required for training are typically computationally expensive resulting in long training times.

In this paper, we focus on implementing a transfer of intelligent RL policies that requires very limited if no real-world data while reducing the computational complexity of detailed simulations without compromising the accuracy of intended tasks. Specifically, we propose an iterative learning scheme that uses a small-scale simulation model of the robot for initial training and hyperparameter optimization while shifting towards a detailed, though computationally expensive simulation model for finetuning. We also focus on implementing a lesstested value-based RL algorithm called normalized advantage function (NAF) and analyzing its performance on advanced robots such as UR5. The concept put under test in this thesis is to let the robot learn industrial tasks (for instance, to reach specific points in space and move objects from one place to another) on its own using the NAF algorithm in simulations and subsequently in the real world.

To sum up, this study makes the following contributions:

• We propose a novel approach for sim-to-real transfer in robotics tasks using the recently proposed NAF approach to RL.   
We propose an iterative learning scheme based on available simulation platforms of varying complexity, which allow a sim-to-real transfer without any finetuning and hence, without real-world interactions.   
• We showcase the practical application of the proposed RL-based sim-to-real transfer approach for different robotics tasks using a UR5 robot.

The structure of this paper is organized as follows. Section II explores prior work in RL applications for robotics as well as sim-to-real transfer approaches. In Section III, we introduce the applied RL algorithm and introduce the simulation environments. Section IV focuses on the novel sim-to-real transfer framework based on iterative learning. Subsequently,

Section $\mathrm { v }$ presents the results of the experiments, while Section VI concludes the work and explores extensions for future research.

# II. RELATED WORK

We discuss related work with respect to RL in robotics tasks as well as sim-to-real transfer.

# A. Reinforcement Learning

The applications of RL in robotics range from the locomotion of mobile robots to the actuation of industrial robots and dates back to the early works [1]–[3]. Using advanced algorithms and ANN, the application scope of RL expanded to cover advanced robots and complex industrial tasks [4], [5]. Recently, the UR5 was trained to reach points in cartesian space in simulation and real-world using a novel RL architecture [6] with novel avoidance systems for collisions of the robot with objects or itself. This work mostly focuses on avoiding collisions rather than accurate positioning and orientation of the end-effector. In [7], a modular robot was trained to reach a single target based on ROS-based Gazebo simulation. Even though the algorithms were successfully implemented, using a single target point does not ensure generalization and may lead to overfitting. In [8], vision-based deep-RL with UR5 is demonstrated using the DDPG algorithm to actuate the robot for reaching spatial points. However, the training was exclusive to the simulation of the robot.

In [9], a novel value-based RL algorithm called NAF algorithm is introduced extending value-based RL policies to continuous action spaces. Unlike actor-critic policies, which use two separate ANN for policy search and value estimation, the NAF algorithm relies on a single NN resulting in higher sample efficiency and faster convergence In [9], the use of model-based inferences using imagination rollouts to accelerate model-free learning is proposed. The promising results, which hint at efficient learning in both simulation and realworld environments, inspired the use of NAF in this work.

# B. Simulation-to-Real Transfer

Simulation-to-Real transfer methods are widely used for various tasks as training the physical robot is cumbersome and impractical. Kaspar et al. [10] demonstrate that system identification can transfer policies from the simulation without additional training on the physical system using an Operational Space Control framework with joint constraints for a peg-in-hole task. Similarly, [11] directly transferred the policy trained in simulation for picking a set of small objects with minor modifications to the filtering process. However, the transfer was not steadfast as the success rate for picking various objects varied from 60 to 90 percent. In more recent research, [12] successfully transferred policies for arranging and stacking cubes from simulation resulting in an accuracy of 59-61 percent in the real environment. The paper claims to be the first successful attempt at the simulation-to-real transfer of a long-term multi-step task with progress reversal.

Multiple projects have attempted the ’Domain Randomization’ method for transferring Reinforcement Learning policies from simulation to the robot. In [13], the authors created around 100 random parameter combinations by randomizing different aspects of the real environment. In the training phase, the randomization of parameters was combined with the Hindsight Experience Relay and Recurrent Deterministic Policy Gradient algorithm. The policy retained a similar performance with the real robot as in simulation by successfully adapting to the real-world dynamics [13].

# III. ROBOTICS ENVIRONMENTS

In this section, we present the environments used for the approach. Specifically, we first present the real laboratory robot environment followed by the used simulation environments in Mujoco and Gazebo.

# A. Real Robot

A physical model of UR5 was used for the final phase of this work. Figure 1 shows the model in the laboratory. The model weighs 20.6 kilograms with a payload of 5 kilograms. Additionally, a ’Robotiq 2F-85 Gripper’ was used with the end-effector. The Robotiq 2F-85 model has two fingers and can open and close along a single axis. The end-effector has 85 millimeters clearance when opened and is used for pushing objects and pick-and-place operations within the payload limitation.

# B. MuJoCo Simulation

MuJoCo is an open-source advanced physics engine owned by DeepMind Technologies. The software is widely used in research for simulating mechanical systems, robots, and biomechanical elements. The software is built on the $\mathrm { C / C } { + + }$ library and uses a ’MuJoCo Modeling XML File’ for the model definitions. The engine handles both forward and inverse dynamics even with contacts and physical constraints [14]. For testing the RL algorithms, a model of UR5 was built from scratch in MuJoCo. The specifications of the simulations were matched to the ones available on the official website of Universal Robots [15]. The model was defined in the XML format and used for primary test runs and hyperparameter optimization, as it is faster than the Gazebo simulation.

![](images/cdaa499df871e0d1863a998f4f14b76497cab75c9158549088290dabf63c5bfb.jpg)  
Fig. 1: UR5 Robot in the laboratory.

# C. Gazebo simulation

Gazebo is an advanced 3D robot simulator managed by ’Open Robotics’ [16]. The open-source software supports distributed simulation and dynamic asset loading. It uses an advanced ODE physics engine, which can handle collision detection and advanced contact dynamics. It uses an Object-Oriented Graphics Rendering Engine and Open Graphics Library, both of which are built on $\mathrm { C } / \mathrm { C } { + + }$ programming language. Gazebo is readily integrated with ROS using a bridge that automatically handles Gazebo’s protobuf message conversion to ROS message and vice versa. Gazebo also allows the inclusion of various sensors of the physical robot, including a camera, depth sensors, LIDAR (Light Detection and Ranging), and magnetometers, in the simulation. To build a simulation of the robot in Gazebo, a robot model was built in the URDF. The specifications of the robot were taken from the official website [15]. In general, the Gazebo simulation offers a more detailed model of the robotic movement at the cost of a higher computational load per episode during the training.

# IV. MODEL-FREE ITERATIVE REINFORCEMENT LEARNING

In this section, we present the model-free RL approach with an iterative learning schedule.

# A. Normalized Advantage Function algorithm

The NAF algorithm is a value-based RL algorithm that is similar to the Q-learning algorithm but extended to the continuous state and action spaces [17]. The NAF algorithm solves this issue by exploiting the bilinear form of the advantage function to calculate the $\mathbf { q }$ -values, thus, generalizing the use of valuebased RL algorithms.

The advantage function is defined as the advantage of taking a certain action (how better an action is) over the average value of the state that the environment is in. Mathematically,

1: Randomly initialize normalized Q network $Q ( \mathbf { x } , \mathbf { u } | \theta ^ { Q } )$   
2: Initialize target network $Q ^ { \prime }$ with weight $\theta ^ { Q ^ { \prime } }  \theta ^ { Q }$   
3: Initialize replay buffer $R \gets \emptyset$ .   
4: for episode $= 1 , M$ do   
5: Initialize a random process $n$ for action exploration,   
6: Receive initial observation state $\mathbf { x } _ { 1 } \sim p ( \mathbf { x } _ { 1 } )$   
7: for $t = 1 , T$ do   
8: Select action $\mathbf { u } _ { t } = \mu ( \mathbf { x } _ { t } | \theta ^ { \mu } ) + \eta _ { t }$   
9: Execute $\mathbf { u } _ { t }$ and observe $r _ { t }$ and $\mathbf { x } _ { t + 1 }$   
10: Store transition $\left( \mathbf { x } _ { t } , \mathbf { u } _ { t } , r _ { t } , \mathbf { x } _ { t + 1 } \right)$ in $R$   
11: for iteration $= 1 , I$ do   
12: Sample a random minibatch of $m$ transitions   
13: from $R$   
14: Set $y _ { i } = r _ { i } + \gamma V ^ { \prime } ( \mathbf { x } _ { i + 1 } \vert \theta ^ { Q ^ { \prime } } )$   
15: Update $\theta ^ { Q }$ by minimizing the loss:   
16: $\begin{array} { r } { L = \frac { 1 } { N } \sum _ { i } ( y _ { i } - Q ( \mathbf x _ { i } , \mathbf u _ { i } | \theta ^ { Q } ) ) ^ { 2 } } \end{array}$   
17: Update the target network:   
18: $\theta ^ { \dot { Q } ^ { \prime } }  \tau \theta ^ { Q } + \overline { { { ( 1 - \tau ) \theta ^ { Q } } } } ^ { \prime }$ ;   
19: end for   
20: end for   
21: end for

where $\mu ( s )$ is the action with the maximum estimated qvalue and $P ( s )$ is the state-dependant positive square matrix. Substituting Eq. (2) in (1) gives:

$$
Q ( s , a ) = \frac { - 1 } { 2 } ( a - \mu ( s ) ) ^ { T } P ( s ) ( a - \mu ( s ) ) + V ( s ) .
$$

Eq. (3) is used in NAF algorithm for estimating the $\mathbf { q }$ -values of state-action pairs, i.e. $\mu ( s ) , P ( s )$ , and $V ( s )$ are the variables that need to be estimated by neural networks as discussed in subsection IV-B.

The mechanism of the NAF algorithm can be better explained using the pseudocode of the algorithm from the authors (refer Alg. 1). Initially, two ANNs are instantiated randomly (called $q$ -network and target $q$ -network). Then, the experiences from interaction with the environment are collected and stored in a replay buffer. At the end of each episode, a random sample from the replay buffer is used to update the ${ \bf q }$ -network by backpropagating the MSE of the predictions. After a specific number of episodes, the target ${ \bf q }$ -network (which maps the desired policy) is updated using ’Polyak’ averaging from the parameters of the $\mathbf { q }$ -network as given by

$$
A ( s , a ) = Q ( s , a ) - V ( s )
$$

where $A ( s , a )$ is the advantage value of a certain action $a$ taken from state $s$ , $Q ( s , a )$ is the $\mathbf { q }$ -value of state-action pair and $V ( s )$ is the value of the state. The advantage function can also be expressed in the bilinear form as:

$$
A ( s , a ) = - \frac { 1 } { 2 } ( a - \mu ( s ) ) ^ { T } P ( s ) ( a - \mu ( s ) )
$$

$$
\begin{array} { r } { \theta _ { t + 1 } ^ { \mathrm { t a r g } } = \tau \theta _ { t } + ( 1 - \tau ) \theta _ { t } ^ { \mathrm { t a r g } } . } \end{array}
$$

In Eq. (4), θtargt and $\theta _ { t }$ are the parameters of the target $q$ - network and $q$ -network, respectively. The parameter $\tau$ determines the amount of update to the target $\mathbf { q }$ -network from the qnetwork. Updating the parameters of the target neural network incrementally stabilizes the learning process and prevents divergence or oscillation of the target NN parameters.

![](images/b2c44d5f7a008cc88b5780fa90278d6a0e892f57163ebd1ddac2cd990282905d.jpg)  
Fig. 2: Network architecture for NAF algorithm

# B. Neural Network Implementation

The NAF algorithm requires the neural network to predict three variables $( \mu ( s ) , P ( s )$ and $V ( s ) )$ in Eq. (3). The ANNs were designed such that the algorithm uses a set of common layers for all three variables followed by separate layers for individual predictions. The $\mathrm { \bf P }$ -matrix can be expressed in terms of a lower-triangular matrix

$$
P ( s ) = L ( s ) ( L ( s ) ) ^ { T } .
$$

The $\mathrm { \bf P }$ -matrix prediction layer in Fig. 2 is used for predicting the elements of the lower-triangular matrix $L ( s )$ instead of predicting the $P ( s )$ directly. Using a common base network for predicting the three variables improves the performance and convergence rate of the algorithm.

# C. Environment Exploration

The NAF algorithm requires adding noise to the actions from the policy which at best decays gradually over the training period to ensure a stable policy. As we sample noise from a normal distribution with a zero mean value we decay the standard deviation by

$$
\varepsilon _ { n e w } = m a x \left( \varepsilon _ { e n d } , \ \varepsilon _ { s t a r t } - \frac { e p o c h } { \varepsilon _ { d e c a y \_ f a c t o r } } \right) .
$$

where $\varepsilon _ { s t a r t }$ is the initial and $\varepsilon _ { e n d }$ is the final exploration rate which does not reduce further during the training. A small exploration value is retained in the policy to ensure that the agent does not get stuck. The $\varepsilon _ { d e c a y \_ f a c t o r }$ determines the speed of decay of the exploration rate as the epochs progress.

# $D$ . Iterative learning scheme

As previously discussed, simulation environments typically have to trade-off between the accuracy of the model and computational load. At the same time, model-free RL typically requires a huge amount of environment interactions to obtain optimal learning results. Hence, we aim to arrange the environment interaction in such a way that the computational load is reduced while obtaining sufficient learning results. Therefore, we propose the iterative learning schedule as shown in the pseudo-code of Algorithm 2.

For the problem at hand, we start the training in the MuJoCo environment as it is considerably faster than the Gazebo simulation. However, the accuracy of the MuJoCo is lower resulting in a bigger sim-to-real gap. Hence, after obtaining sufficient results in MuJoCo, i.e. the number of targets achieved during the last 100 episodes is sufficient, the training in MuJoCo is stopped and handed over to the Gazebo environment. To this end, the NN parameters of the Gazebo environment are initialized with the ones from the MuJoCo environment. This allows to transfer of the knowledge obtained during training in the previous environment. Finally, the tasks are tested in the real world using the NN parameters of the last environment.

# Algorithm 2 Iterative learning scheme for the RL agent

1: Given: Simulation environments $S _ { 1 } , . . . , S _ { m }$ ,   
2: Init: NN weights for first environment $\theta _ { 1 }$ ,   
3: Input: No. of Episodes $N$ , Thresholds for target achieved   
$\lambda _ { 1 } , . . . , \lambda _ { m }$ ,   
4: for Every Sim environment $i$ do   
5: while Targets achieved in prev. 100 episodes $< \lambda _ { i }$ &   
6: episode count $< N$ do   
7: Run NAF (Algorithm 1) for one episode,   
8: Increase episode count by one,   
9: end while   
10: Init NN weights of $S _ { i + 1 }$ with $\theta _ { i + 1 } = \theta _ { i }$   
11: end for   
12: Deployment: Test agent on the real environment with $\theta _ { m }$

# V. EXPERIMENTS

We present the experiments conducted in both simulation environments and the real system and present the results.

# A. Experimental Setup

The essential elements of RL experiments are the observation and action space, and the reward function which are described in the following subsections.

1) Observation Space: The states observed by the agent during the learning process are the current joint angles (6 values), end-effector position (3 values), end-effector orientation (4 values), target position (3 values), and target orientation (4 values). Thus, the dimension of the observation space for the experiments is 20. The position of the end-effector and targets are measured based on the global cartesian system, whereas the orientations are measured using quaternions. The targets are chosen randomly from a list of predefined targets at the beginning of each episode.

2) Reward Function: The major considerations for the design of the reward function are the reduction of the error associated with the end-effector position and orientation and the avoidance of collision resulting in the following linear reward function

$$
\mathrm { r e w a r d } = \pmb { \alpha } \cdot e _ { d i s t } + \pmb { \beta } \cdot e _ { o r i e n t } + \pmb { \gamma } \cdot e _ { c o l l } .
$$

The three components of the reward function are the Euclidean distance $e _ { d i s t }$ between the current end-effector position and target, the end-effector orientation error $e _ { o r i e n t }$ with desired orientation, and collision $e _ { c o l l }$ . The episode ends immediately if there is a collision. Hence, the third term is not an integer but a boolean for collision check. The factors $\alpha , \beta$ , and $\gamma$ are relative weights associated with each of the components and are negative integers. The rewards are calculated during each step and stored by the algorithm.

3) Evaluation Metrics: The metrics used for evaluating the effectiveness and efficiency of the training phase in the simulations are as follows:

Cumulative Rewards: The total reward (7) is collected and summed up for the total length of an episode, irrespective of the occurrence of early termination.

Accuracy: The accuracy of the end-effector pose with respect to the target pose where an euclidean distance of 1 millimeter or less from the target is considered a successful termination of the episode. Similarly, an orientation error of fewer than 5 degrees is permitted and not penalized.

Policy Network Loss: The policy network loss is calculated as the difference between the expected value of future rewards under the policy being followed and the cumulative reward calculated based on the current reward.

Success Rate: The success rate is measured using two metrics in the experiments. The first metric is the number of times the targets are achieved. However, a more relevant measure of success is the number of times the targets were achieved in the previous 100 episodes which gives a better insight into the effectiveness of the policy in the region of the episode number.

Sim-to-Real Transfer: The policy transferred from simulation to physical model is evaluated for both reaching and pushing tasks by the task completion rate. The physical model was run for 100 episodes with randomly chosen targets from simulation for testing the reaching task. For the pushing task, three straight-line trajectories were chosen and the task was carried out 20 times. The accuracy was measured using

$$
{ \mathrm { x c c e s s ~ R a t e } } = { \frac { \mathrm { N u m b e r ~ o f ~ s u c c e s s f u l ~ r u n s } } { \mathrm { T o t a l ~ n u m b e r ~ o f ~ t r i a l ~ r u n s } } } .
$$

4) Hyperparameter Optimization: The hyperparameters were optimized using ’Optuna’ library. The optimization process tracked the total number of times the targets were achieved and fine-tuned the parameters to maximize the target achievement. The parameter optimization algorithm investigated over 50 combinations of parameters suggesting the most promising combination as given in Table I which was used for all subsequent experimentation in simulation and real world.

# B. Simulation Results

Figures 3 and 4 show the reward and loss value trends during the training in the Mujoco and Gazebo environment, respectively. As the training progressed, the cumulative reward approached zero in both environments, indicating a positive learning of actions by the agents. Furthermore, the convergence is much faster in Gazebo which indicates the successful transfer of pretraining in Mujoco to the Gazebo environment. Due to this, the number of episodes required for the computationally expensive Gazebo simulation can be drastically reduced. Figure 5 further indicates this results where the targets achieved in Gazebo reaches $100 \%$ within 1500 episodes.

TABLE I: Results from hyperparameter optimization   

<table><tr><td rowspan=1 colspan=1>Optimized parameters for training</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>Batch size</td><td rowspan=1 colspan=1>50</td></tr><tr><td rowspan=1 colspan=1>Learning rate</td><td rowspan=1 colspan=1>0.00047236</td></tr><tr><td rowspan=1 colspan=1>Hidden size</td><td rowspan=1 colspan=1>175</td></tr><tr><td rowspan=1 colspan=1>Optimizer</td><td rowspan=1 colspan=1>AdamW</td></tr><tr><td rowspan=1 colspan=1>Loss function</td><td rowspan=1 colspan=1>Smooth L1 Loss</td></tr><tr><td rowspan=1 colspan=1>Discount factor</td><td rowspan=1 colspan=1>0.99</td></tr><tr><td rowspan=1 colspan=1>Buffer Capacity</td><td rowspan=1 colspan=1>147000</td></tr><tr><td rowspan=1 colspan=1>Samples per epoch</td><td rowspan=1 colspan=1>4000</td></tr><tr><td rowspan=1 colspan=1>Target network updation rate</td><td rowspan=1 colspan=1>0.0053816</td></tr><tr><td rowspan=1 colspan=1>Initial exploration rate</td><td rowspan=1 colspan=1>1.0367</td></tr><tr><td rowspan=1 colspan=1>Final exploration rate</td><td rowspan=1 colspan=1>0.39669</td></tr><tr><td rowspan=1 colspan=1>Exploration decay factor</td><td rowspan=1 colspan=1>5000</td></tr></table>

![](images/1e3a285fa3ea21fc995a47c31a942eb747ef2552be674e53c269697ec2b522f2.jpg)  
Fig. 3: Cumulative rewards from episodes for Mujoco (left) and Gazebo (right)

# C. Simulation-to-Real Transfer

The policy obtained from the training phase was transferred directly to the physical model without any modification. Even though the policy was trained for ’reaching task’ during the training, the policy NN learns navigation from a given point to the target point in the region it is trained for. Therefore, both the ’reaching task’ and ’pushing task’ were tried in the experiments with physical robots. The objects used included a cube of dimensions $1 2 \times 1 2 \times 1 2$ centimeters and a cuboid of $2 0 \times 1 5 \times 1 2$ centimeters. Three parallel trajectories were used for the experiments. Figure 6 shows an episode in the real world. In the figure, the robot pushes the object from its position to the endpoint in a straight line and resets itself to the home position. The reaching task and pushing tasks were repeated 100 and 20 times, respectively. The results are recorded in Table II. The table proves that the policy accurately actuated the robot according to the task at hand, in spite of the differences between the simulation and the physical robot.

![](images/0060167491e320be0e5b7fcf717f156586c579ed4821a04f92fae0039949feda.jpg)  
Fig. 4: Policy network losses for Mujoco (left) and Gazebo (right)

![](images/46c1a1f11ea792c2a6f6e5807340645cb337dc96dced2180bcb4b18a029179ca.jpg)  
Fig. 5: Targets achieved in previous 100 episodes for Mujoco (left) and Gazebo (right)

The policy was transferred without any additional training in the real environment.

TABLE II: Sim-to-Real transfer performance   

<table><tr><td rowspan=1 colspan=1>Task</td><td rowspan=1 colspan=1>Trials</td><td rowspan=1 colspan=1>Success</td><td rowspan=1 colspan=1> Success Rate</td></tr><tr><td rowspan=1 colspan=1>Reaching</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>100%</td></tr><tr><td rowspan=1 colspan=1>Pushing</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>100 %</td></tr></table>

# VI. CONCLUSION

We investigated the sim-to-real transfer of a value-based RL algorithm for an industrial UR5 robot. The proposed iterative learning approach allows the RL policy to continuously learn and adapt faster without any physical interaction with the system. The algorithm learns optimal actions for the tasks assigned to the robot on its own using the experience gained from its interaction with the environment attaining a perfect task completion rate in two different simulations using different physics engines. Hence, the work not only established the effectiveness of the NAF algorithm for industrial robot actuation but also demonstrated that a policy trained in a highfidelity simulation can be directly transferred to the physical robot, under the right circumstances.

# REFERENCES

[1] S. Mahadevan and J. Connell, “Automatic programming of behaviorbased robots using reinforcement learning,” Artificial intelligence, vol. 55, no. 2-3, pp. 311–365, 1992.   
[2] V. Gullapalli, J. A. Franklin, and H. Benbrahim, “Acquiring robot skills via reinforcement learning,” IEEE Control Systems Magazine, vol. 14, no. 1, pp. 13–24, 1994.   
[3] C. G. Atkeson and S. Schaal, “Robot learning from demonstration,” in ICML, vol. 97, 1997, pp. 12–20.   
[4] T. Matsubara, J. Morimoto, J. Nakanishi, M.-a. Sato, and K. Doya, “Learning cpg-based biped locomotion with a policy gradient method,” Robotics and Autonomous Systems, vol. 54, no. 11, pp. 911–920, 2006. [5] N. Kohl and P. Stone, “Policy gradient reinforcement learning for fast quadrupedal locomotion,” in IEEE International Conference on Robotics and Automation, 2004. Proceedings. ICRA’04. 2004, vol. 3. IEEE, 2004, pp. 2619–2624.   
[6] T.-H. Pham, G. De Magistris, and R. Tachibana, “Optlayer-practical constrained optimization for deep reinforcement learning in the real world,” in 2018 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2018, pp. 6236–6243.   
[7] Y. L. E. Nuin, N. G. Lopez, E. B. Moral, L. U. S. Juan, A. S. Rueda, V. M. Vilches, and R. Kojcev, “Ros2learn: a reinforcement learning framework for ros 2,” arXiv preprint arXiv:1903.06282, 2019. [8] R. Jiang, Z. Wang, B. He, and Z. Di, “Vision-based deep reinforcement learning for ur5 robot motion control,” in 2021 IEEE International Conference on Consumer Electronics and Computer Engineering (ICCECE). IEEE, 2021, pp. 246–250.   
[9] S. Gu, T. Lillicrap, I. Sutskever, and S. Levine, “Continuous deep qlearning with model-based acceleration,” in International conference on machine learning. PMLR, 2016, pp. 2829–2838.   
[10] M. Kaspar, J. D. M. Osorio, and J. Bock, “Sim2real transfer for reinforcement learning without dynamics randomization,” in 2020 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2020, pp. 4383–4388.   
[11] M. Breyer, F. Furrer, T. Novkovic, R. Siegwart, and J. Nieto, “Flexible robotic grasping with sim-to-real transfer based reinforcement learning,” arXiv preprint arXiv:1803.04996, 2018.   
[12] A. Hundt, B. Killeen, N. Greene, H. Wu, H. Kwon, C. Paxton, and G. D. Hager, ““good robot!”: Efficient reinforcement learning for multi-step visual tasks with sim to real transfer,” IEEE Robotics and Automation Letters, vol. 5, no. 4, pp. 6724–6731, 2020.   
[13] X. B. Peng, M. Andrychowicz, W. Zaremba, and P. Abbeel, “Sim-to-real transfer of robotic control with dynamics randomization,” in 2018 IEEE international conference on robotics and automation (ICRA). IEEE, 2018, pp. 3803–3810.   
[14] E. Todorov, T. Erez, and Y. Tassa, “Mujoco: A physics engine for modelbased control,” in 2012 IEEE/RSJ international conference on intelligent robots and systems. IEEE, 2012, pp. 5026–5033.   
[15] U. Robots, “Ur5.” [Online]. Available: https://www.universal-robots. com/3d/ur5.html   
[16] O. Robotics, “About gazebo.” [Online]. Available: https://gazebosim. org/about   
[17] S. Gu, T. Lillicrap, I. Sutskever, and S. Levine, “Continuous deep qlearning with model-based acceleration,” in International conference on machine learning. PMLR, 2016, pp. 2829–2838.

![](images/25617c2fdc32b94640b5169ace11e8f9f8dd2ca0821cc6deb82c262a35c66965.jpg)  
Fig. 6: Transferred policy in action in physical model
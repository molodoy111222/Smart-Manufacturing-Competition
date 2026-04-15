# Quadrupedal Locomotion Control in Complex Terrains Based on Deep Reinforcement Learning

Zhaojun Chen   
College of Automation Engineering   
Shanghai University of Electric Power Shanghai, China megabetajunchen@gmail.com   
Jianliang Mao\*   
College of Automation Engineering   
Shanghai University of Electric Power   
Shanghai, China   
jl mao@shiep.edu.cn   
\*Corresponding author Chuanlin Zhang   
College of Automation Engineering   
Shanghai University of Electric Power Shanghai, China clzhang@shiep.edu.cn

Abstract—This paper presents a deep reinforcement learning (DRL)-based locomotion control framework for quadrupedal robots operating in complex terrains. Addressing the limitations of traditional model-based methods—such as reliance on precise dynamic modeling and poor adaptability to unknown environments—we formulate locomotion control as a reinforcement learning problem using proprioceptive state encoding and a comprehensive reward function. The proposed framework employs Proximal Policy Optimization (PPO) to train policies in simulation (Isaac Gym) and transfers them to real-world deployment (DeepRobotics Lite3). Experimental results demonstrate robust performance across diverse challenging terrains, including slopes, rocky paths, and stair climbing, with stable base control, collision avoidance, and efficient joint actuation. The method achieves effective sim-to-real transfer without explicit terrain modeling, highlighting its potential for real-world applications in searchand-rescue, inspection, and exploration tasks.

Index Terms—quadrupedal robots, deep reinforcement learning, complex terrain adaptation, proximal policy optimization, sim-to-real

# I. INTRODUCTION

Quadrupedal robots have demonstrated remarkable potential in complex scenarios such as disaster response, exploration, and power infrastructure inspection due to their superior terrain adaptability and locomotion flexibility [1]. Compared to wheeled or tracked robots, quadrupedal robots can traverse rugged terrain through discrete foot-end contact points, making them indispensable for tasks such as post-disaster search and rescue and high-voltage transmission line inspections [2]. However, traditional model-based control methods heavily rely on precise dynamic modeling and prior environmental knowledge [3]. When encountering unknown terrain or scenarios, their performance often degrades significantly due to model inaccuracies [4].

This limitation arises from two primary factors. First, the dynamics of quadrupedal robots exhibit strong nonlinearity and hybrid characteristics [5]. Second, the physical properties of complex terrain are difficult to measure accurately in real time [6]. Deep reinforcement learning has emerged as a promising data-driven alternative, allowing robots to autonomously learn adaptive locomotion strategies [7]. Among DRL methods, proximal policy optimization has become dominant due to its sample efficiency and training stability [8].

Traditional approaches adopt hierarchical control architecture. The MIT Cheetah team introduced convex model predictive control (Convex MPC), simplifying the robot into a single rigid-body model [9]. ANYbotics integrated MPC with wholebody control (WBC), enabling navigation of unstructured terrains [10]. However, these methods rely on simplified models, and their performance deteriorates when terrain complexity exceeds model assumptions [11].

Deep reinforcement learning eliminates the need for handcrafted controllers. Hwangbo et al. introduced domain randomization to enhance policy robustness [12]. Lee et al. extended this using privileged learning, enabling policy adaptation to complex terrain using only proprioceptive feedback [13]. Recent work combines vision and proprioception for autonomous navigation [14]. This work employs PPO, ensuring training stability while maintaining efficient policy optimization [15].

Our proposed framework addresses these limitations through three key innovations. (1) A proprioceptive state encoding scheme that captures essential locomotion dynamics without explicit terrain modeling, (2) A hierarchical reward architecture combining task completion objectives with stability constraints, and (3) A domain randomization pipeline that bridges the sim-to-real gap. The method demonstrates particular effectiveness in handling discontinuous terrain transitions - a challenging scenario for conventional controllers - through its learned adaptive strategies.

# II. METHODS

As shown in Fig. 1, the locomotion control framework for quadrupedal robots based on deep reinforcement learning in complex terrain scenarios primarily consists of two parts: simulation model training and real-world model inference. The control objective is to maintain the balance and stability of the quadrupedal robot during manual control via a joystick. The reinforcement learning algorithm employed is the online learning-based PPO algorithm.

![](images/28a7571d1767db9cfc8c37df09a270503720a027e73845960e7754fe70723fd6.jpg)  
Fig. 1. (a) A deep reinforcement learning-based locomotion control framework for quadrupedal robots in complex terrain scenarios. (b) Sim-to-real transfer schematic for quadrupedal robots in complex terrain scenarios.

The advantage function $A _ { t }$ is estimated using Generalized Advantage Estimation (GAE), which provides a balance between bias and variance through the $\lambda$ parameter.

GAE is defined as:

$$
A _ { t } ^ { \operatorname { G A E } ( \gamma , \lambda ) } = \sum _ { l = 0 } ^ { T - t + 1 } ( \gamma \lambda ) ^ { l } \delta _ { t + l }
$$

where $\delta _ { t } ~ = ~ r _ { t } + \gamma V _ { \phi } ( s _ { t + 1 } ) - V _ { \phi } ( s _ { t } )$ is the TD residual, $\gamma \in [ 0 , 1 ]$ is the discount factor, $\lambda \in [ 0 , 1 ]$ controls the biasvariance tradeoff, $T$ is the episode horizon length, $V _ { \phi }$ is the value function with parameters $\phi$ , and $s _ { t }$ , $a _ { t } , r _ { t }$ represent state, action, and reward at time $t$ respectively.

The policy objective with probability ratio clipping is:

$$
\mathcal { L } _ { \pi } ( \theta ) = \mathbb { E } _ { t } \left[ \operatorname* { m i n } \left( r _ { t } ( \theta ) A _ { t } , \operatorname { c l i p } ( r _ { t } ( \theta ) , 1 - \epsilon , 1 + \epsilon ) A _ { t } \right) \right]
$$

where $r _ { t } ( \theta ) = \pi _ { \theta } ( a _ { t } | s _ { t } ) / \pi _ { \theta _ { \mathrm { o l d } } } ( a _ { t } | s _ { t } )$ is the probability ratio and $\epsilon$ is the clipping parameter.

The value function is optimized via:

$$
\mathcal { L } _ { V } ( \phi ) = \frac { 1 } { 2 } \mathbb { E } _ { t } \left[ \left( V _ { \phi } ( s _ { t } ) - R _ { t } \right) ^ { 2 } \right]
$$

with Rt = PTk=t being the discounted return.

An entropy bonus encourages exploration:

$$
\mathcal { L } _ { E } ( \theta ) = \mathbb { E } _ { t } \left[ \mathcal { H } ( \pi _ { \theta } ( \cdot | s _ { t } ) ) \right]
$$

where $\mathcal { H }$ denotes the policy entropy.

The complete optimization objective combines these components:

$$
\mathcal { L } ( \theta , \phi ) = \mathcal { L } _ { \pi } ( \theta ) - c _ { V } \mathcal { L } _ { V } ( \phi ) + c _ { E } \mathcal { L } _ { E } ( \theta )
$$

with $c _ { V }$ and $c _ { E }$ as the value function and entropy coefficients respectively.

$$
\begin{array} { r l r } { \Xi \theta ^ { * } , \phi ^ { * } \mathrm { ~ s . t . ~ } \mathcal { L } ( \theta ^ { * } , \phi ^ { * } ) = } & { { } } & { } \\ { \operatorname* { s u p } _ { \theta , \phi } \left( \mathcal { L } _ { \pi } ( \theta ) - c _ { V } \mathcal { L } _ { V } ( \phi ) + c _ { E } \mathcal { L } _ { E } ( \theta ) \right) } & { { } } & { } \end{array}
$$

where $\theta ^ { * }$ and $\phi ^ { * }$ are the locally optimal policy and value function parameters respectively.

TABLE I PROXIMAL POLICY OPTIMIZATION (PPO) ALGORITHM   

<table><tr><td colspan="2">Algorithm 1:Proximal Policy Optimization (PPO)</td></tr><tr><td>1</td><td>Initialize policy parameters θ,value function parameters , clipping threshold ε,entropy coeficient C2,and learning rates.</td></tr><tr><td>2 3</td><td>for episode=1,2,...,N do Collect trajectories {Ti} using current policy π and store</td></tr><tr><td></td><td>(St,at,rt,St+1,d) in buffer.</td></tr><tr><td>4</td><td>Compute advantages At and returns Rt via GAE (Eq.1)</td></tr><tr><td>5</td><td>Sample mini-batches from buffer.</td></tr><tr><td>6</td><td>Calculate policy ratio.</td></tr><tr><td>7</td><td>Compute clipped surrogate objective (Eq.2)</td></tr><tr><td>8</td><td>Update value function via MSE loss (Eq.3)</td></tr><tr><td>9</td><td>Add entropy bonus.</td></tr><tr><td>10</td><td>Perform gradient ascent on total loss (Eq.5)</td></tr><tr><td></td><td>0←0+aVθ(Lπ(θ)-cvLv(Φ)+cELε(0))</td></tr><tr><td>11</td><td>Clip gradients if |Vell2&gt;max_grad_norm.</td></tr><tr><td>12</td><td></td></tr></table>

The robotic system’s state and action spaces are formally defined as follows:

$$
R ( s _ { t } , a _ { t } ) = \sum _ { i } w _ { i } \cdot r _ { i } ( s _ { t } , a _ { t } )
$$

where $w _ { i }$ represents the weight for each reward component $r _ { i }$ . The detailed reward components are defined as follows:

$$
\begin{array} { r l } & { \gamma = \gamma _ { \mathrm { s c } } = \frac { \gamma _ { \mathrm { s c } } ^ { 2 } } { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \alpha _ { \mathrm { s c } } ^ { 2 } \beta _ { \mathrm { t r } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \alpha _ { \mathrm { s c } } ^ { 2 } \beta _ { \mathrm { t r } } ^ { 2 } \sqrt { \alpha _ { \mathrm { s c } } ^ { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } \\ & { \gamma = \alpha _ { \mathrm { s c } } - \gamma _ { \mathrm { s c } } ^ { 2 } + \gamma _ { \mathrm { s c } } ^ { 2 } } \end{array}
$$

$$
\mathbf { s } _ { t } \in \mathbb { R } ^ { 1 1 7 } = \left\{ \begin{array} { l } { \left[ v _ { x , \mathrm { c m a x } } , \ v _ { y , \mathrm { c m a x } } , \ v _ { y , \mathrm { c m a x } } , \ \omega _ { z , \mathrm { c m a x } } \right] ^ { \mathrm { T } } } \\ { \left[ \phi , \ \theta , \ \psi \right] ^ { \mathrm { T } } } \\ { \left[ \omega _ { x } , \ \omega _ { y } , \ \omega _ { z } \right] ^ { \mathrm { T } } } \\ { \left[ q _ { 1 } - q _ { 1 , \mathrm { d e f a l a t } } , \ \dots , \ q _ { 1 2 } - q _ { 1 2 , \mathrm { d e f a l i } } \right] ^ { \mathrm { T } } } \\ { \left[ \dot { q } _ { 1 } / \dot { q } _ { 1 , \mathrm { m a x } } , \ \dots , \ \dot { q } _ { 1 2 } / \dot { q } _ { 1 2 , \mathrm { m a x } } \right] ^ { \mathrm { T } } } \\ { \left[ \mathbf { \dot { q } } _ { t - 2 } - \mathbf { \dot { q } } _ { \mathrm { d e f a l i t } } , \ \mathbf { \dot { q } } _ { t - 1 } - \mathbf { \dot { q } } _ { \mathrm { d e f a l i t } } \right] ^ { \mathrm { T } } } \\ { \left[ \dot { \mathbf { q } } _ { t - 2 } / \dot { q } _ { \mathrm { m a x } } , \ \dot { \mathbf { q } } _ { t - 1 } / \dot { \mathbf { q } } _ { \mathrm { m a x } } \right] ^ { \mathrm { T } } } \\ { \left[ \mathbf { \dot { q } } _ { t - 2 } , \ \mathbf { a } _ { t - 1 } \right] ^ { \mathrm { T } } } \end{array} \right.
$$

where $v . \mathrm { , c m d }$ are commanded velocities, $v . \mathrm { , m a x }$ their maximum values, $( \phi , \theta , \psi )$ represent Euler angles, $( \omega _ { x } , \omega _ { y } , \omega _ { z } )$ angular velocities, $q _ { i }$ joint positions with defaults $q _ { i }$ ,default, ${ \dot { q } } _ { i }$ joint velocities with maximums $\dot { q } _ { i , \operatorname* { m a x } }$ , and $\mathbf { q } _ { t - k } , \dot { \mathbf { q } } _ { t - k } , \mathbf { a } _ { t - k }$ historical positions,velocities,actions.

The action space represents target joint positions:

$$
\mathbf { a } _ { t } \in \mathbb { R } ^ { 1 2 } = \left[ a _ { 1 } , \ \ldots , \ a _ { 1 2 } \right] ^ { \top }
$$

The reward function $R ( s _ { t } , a _ { t } ) ~ \in ~ \mathbb { R }$ is formulated as a weighted combination of multiple components, each addressing specific locomotion objectives:

where $\mathbf { v } \in \mathbb { R } ^ { 3 }$ denotes the base linear velocity, $\omega \in \mathbb { R } ^ { 3 }$ the angular velocity, $k _ { \mathrm { p i t c h r o l l } }$ the penalty coefficient for pitch/roll deviations, $\mathbf { g } \in \mathbb { R } ^ { 3 }$ the gravity vector projected onto the robot frame, $h$ the base height, $\tau \in \mathbb { R } ^ { 1 2 }$ the joint torques, $\mathbf { F } _ { j } \in \mathbb { R } ^ { 3 }$ the contact forces at foot $j , \ t _ { f }$ the duration of foot $f$ being airborne, $\sigma _ { \mathrm { t r a c k } }$ the velocity tracking bandwidth, and $\mathbb { I } ( \cdot )$ the indicator function.

# III. PERFORMANCE VALIDATION

The simulation platform used in the experiments is Isaac Gym, which incorporates various simulated terrains. The quadrupedal robot is required to follow randomly given linear and angular velocities while maintaining balance. To evaluate the training progression, we first analyze the reward functions. Fig. 2 demonstrates the learning curve throughout the training process. For deeper insight into the learning dynamics, we examine the component rewards that constitute the total reward function. Fig. 3 presents this detailed breakdown.

Following simulation training, we validated the controller’s performance on physical hardware. The experimental platform was the DeepRobotics Lite3, tested across multiple challenging scenarios. To quantitatively assess the robot’s dynamic performance during complex maneuvers, we present detailed sensor measurements during stair climbing. Fig. 5-7 reveals that the robot maintains stable kinematic and dynamic performance during stair ascent. The joint trajectories show smooth transitions while torque profiles remain within safe operating limits. IMU measurements confirm effective balance maintenance throughout the climbing process.

![](images/fad205636e9a666b346ce46658c6b2ab4e5b5e998ec8e0a7d8bcdbc44535265d.jpg)  
Fig. 2. Total-reward function curve during reinforcement learning training shows the average cumulative reward across all parallel training environments. Each environment contributes to the reward accumulation per episode.

# IV. CONCLUSION

Our study proposes a deep reinforcement learning-based locomotion control framework for quadrupedal robots in complex terrain scenarios, addressing the limitations of traditional model-based approaches. By formulating locomotion control as a reinforcement learning optimization problem with proprioceptive state encoding and meticulously designed reward functions, the learned policy achieves robust adaptive performance without requiring explicit terrain modeling. Through simulation training on the Isaac Gym platform and real-world validation on the Lite3 hardware platform, the method demonstrates effective performance in challenging terrain scenarios, maintaining stability without base collisions or falls throughout testing, thereby ensuring both safety and performance with excellent sim-to-real transfer capability.

![](images/13647d48bb26711117e8a66ef51adf43b9f0525ed0baa93b034edcac9ba0abde.jpg)  
Fig. 4. Real-world testing of quadrupedal locomotion control in complex terrain demonstrates stable performance on 20-degree inclined slopes, mountain-like stone-paved paths, pebble-covered terrain with approximately $2 \mathrm { \ c m }$ diameter stones, staircases with a step height of roughly $1 0 \ \mathrm { c m }$ . The trained model maintained robust operation during deployment.

![](images/e3b1b01fcead420714918a47a485edc4334ce5ddfb0c24e6961f216c8eecfc2e.jpg)

![](images/02cc8143ac22dffd4a2956ce5bceac82dbe66e7f9f567ce7c5be861af70ea0fa.jpg)  
Fig. 3. The reward function consists of multiple components during reinforcement learning training, with the primary reward tracking the reference linear and angular velocities.   
Fig. 5. Visualization of the joint position curves for the quadrupedal robot during stair ascent.

![](images/a5a3253884c80e1bb17e0ff93395e833e3dc0799573617e9f8315950f13ce072.jpg)  
Fig. 6. Visualization of the joint torque curves for the quadrupedal robot during stair ascent.

![](images/d61a566038391dece96d7439d82208c08fd2d424371a4778596e5d579d8d6e3b.jpg)  
Fig. 7. Visualization of the imu data for the quadrupedal robot during stair ascent.

# REFERENCES

[1] Hutter M, Gehring C, Jud D, et al. Anymal-a highly mobile and dynamic quadrupedal robot[C]//2016 IEEE/RSJ international conference on intelligent robots and systems (IROS). IEEE, 2016: 38-44.   
[2] Lee J, Hwangbo J, Wellhausen L, et al. Learning quadrupedal locomotion over challenging terrain[J]. Science robotics, 2020, 5(47): eabc5986.   
[3] Zhu T, Mao J, Han L, et al. Real-time dynamic obstacle avoidance for robot manipulators based on cascaded nonlinear MPC with artificial potential field[J]. IEEE Transactions on Industrial Electronics, 2024, 71(7): 7424-7434.   
[4] Liu Q, Mao J, Han L, et al. Predictive observer-based dual-rate prescribed performance control for visual servoing of robot manipulators with view constraints[J]. IEEE Transactions on Cybernetics, 2025, 55(5): 2424-2436.   
[5] Huang X, Li Z, Xiang Y, et al. Creating a dynamic quadrupedal robotic goalkeeper with reinforcement learning[C]//2023 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2023: 2715-2722.   
[6] Zeng X, Zhang H, Yue L, et al. Adaptive Model Predictive Control with Data-driven Error Model for Quadrupedal Locomotion[C]//2024 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2024: 5731-5737.   
[7] Xie Z, Da X, Van de Panne M, et al. Dynamics randomization revisited: A case study for quadrupedal locomotion[C]//2021 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2021: 4955- 4961.   
[8] Lee J, Schroth L, Klemm V, et al. Exploring Constrained Reinforcement Learning Algorithms for Quadrupedal Locomotion[C]//2024 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2024: 11132-11138.   
[9] Lee J, Kim J, Ubellacker W, et al. Safety-critical control of quadrupedal robots with rolling arms for autonomous inspection of complex environments[C]//2024 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2024: 3485-3491.   
[10] Sombolestan M, Nguyen Q. Hierarchical adaptive control for collaborative manipulation of a rigid object by quadrupedal robots[C]//2023 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2023: 2752-2759.   
[11] Yang B, Jiao J, Wang L, et al. An online interactive approach for crowd navigation of quadrupedal robots[C]//2022 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE, 2022: 13556- 13562.   
[12] Hwangbo J, Lee J, Hutter M. Per-contact iteration method for solving contact dynamics[J]. IEEE Robotics and Automation Letters, 2018, 3(2): 895-902.   
[13] Miki T, Lee J, Hwangbo J, et al. Learning robust perceptive locomotion for quadrupedal robots in the wild[J]. Science robotics, 2022, 7(62): eabk2822.   
[14] Seo M, Gupta R, Zhu Y, et al. Learning to walk by steering: Perceptive quadrupedal locomotion in dynamic environments[C]//2023 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2023: 5099-5105.   
[15] Schneider L, Frey J, Miki T, et al. Learning risk-aware quadrupedal locomotion using distributional reinforcement learning[C]//2024 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2024: 11451-11458.
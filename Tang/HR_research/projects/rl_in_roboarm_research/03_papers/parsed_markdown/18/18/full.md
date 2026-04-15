# Reinforcement Learning-based AUV Trajectory Tracking and Obstacle Avoidance Control in Wave Disturbance Environments

Tianze Zhang College of Mechanical and Electronic Engineering China University of Petroleum (East China) Qingdao, China 20240112@upc.edu.cn

Yue Zhang\* Institute of Marine Science and Technology Shandong University Qingdao, China zhangyue2019@mail.sdu.edu.cn

Abstract—Trajectory tracking control and obstacle avoidance control are fundamental to the Autonomous Underwater Vehicle (AUV) in executing various tasks. However, much of the existing research has treated these two tasks separately. In this paper, a trajectory tracking control framework that integrates obstacle avoidance is proposed, leveraging deep reinforcement learning algorithms. Specifically, we enhance the Proximal Policy Optimization (PPO) algorithm by improving the clipping of policy probability ratios to improve the learning performance of the AUV during the training phase. Simulation results demonstrate that the proposed method enables the AUV to avoid collisions with obstacles while successfully accomplishing the trajectory tracking task in a disturbance environment of wave. Furthermore, the method exhibits a faster training speed compared to other reinforcement learning algorithms.

Keywords—autonomous underwater vehicles, reinforcement learning, trajectory tracking, obstacle avoidance.

# I. INTRODUCTION

As humanity relentlessly explores and utilizes the deep sea, the significance of Autonomous Underwater Vehicles (AUVs) has grown exponentially. During their operational processes, AUVs are typically required to traverse predetermined paths while surveying specific oceanic areas, all the while ensuring collision avoidance with various objects. This necessitates the implementation of two fundamental control tasks: trajectory tracking control and obstacle avoidance control.

Several studies have been conducted to address these two basic control tasks. Shen et al. developed a novel Lyapunovbased model predictive control (LMPC) framework and controlled an AUV to perform a trajectory tracking task [1]. Bingul et al. proposed a base hybrid intelligent PID control controller to ensure stable and accurate trajectory tracking performance of AUVs in complex underwater environments [2]. Wang et al. designed an adaptive model predictive control method based on Laguerre function to realize the trajectory tracking problem of AUV under complex hydrological conditions [3]. Huang et al. proposed a generalized framework for AUV trajectory tracking based on deep reinforcement learning (DRL) control methods [4]. There are also a number of studies focusing on obstacle avoidance control for AUVs. Xu et al. proposed AUV obstacle avoidance control based on deep reinforcement learning algorithm [5]. Putranti et al. used a robust-saved energy control and obstacles avoidance technique for an Autonomous Underwater Vehicle (AUV) [6]. These previous studies have indeed approached trajectory tracking and obstacle avoidance as separate and distinct subjects.

Recently, several studies have considered the problem of obstacle avoidance in the trajectory tracking control of AUVs. Sahu, B.K. et al. constructed a control law based on mathematical potential functions for trajectory tracking control of an underactuated AUV in obstacle environment [7] Shahab et al. proposed a robust nonlinear model predictive control (NMPC) scheme for underactuated autonomous underwater robots (AUVs) to realize a trajectory tracking task in a fixed obstacle environment [8]. However, these methods rely on manually tuned feedback gains. Liu et al. discussed the trajectory tracking and obstacle avoidance control of AUVs accomplished in a vertical plane dynamic obstacle environment based on barrier Lyapunov function (BLF) [9]. This work is very valuable, but still relies on manual adjustment of the controller parameters as well as the position and attitude of the moving obstacle.

As stated above, model-based control algorithms have been widely used in AUV trajectory tracking and obstacle avoidance control. However, in many cases, these traditional model-based control methods have their specific limitations. The control performance depends heavily on the accurate construction of the AUV model and the environment description, and variable disturbances can also adversely affect the performance [10]. Sun et al. [11] and Huang et al. [12] highlighted the shortcomings of various previous control strategies for AUVs, including PID, active disturbance rejection control (ADRC), model predictive control (MPC), sliding mode control (SM), backstepping control and adaptive controllers. In contrast, the DRL algorithm is able to overcome the limitations of these previous control methods and is more suitable for solving control problems in complex marine environments that are difficult to model accurately due to the learning capability, fitting ability, and model-free features of neural networks. Sun et al. implemented AUV trajectory tracking control under disturbances based on the Deep Deterministic Policy Gradient (DDPG) method [11]. Zhang et al. [13] used an improved PPO algorithm to solve the 3D docking problem for AUVs under complex disturbances. Zhang et al. proposed a control method based on DDPG to simultaneously realize AUV trajectory tracking and fixed or movable obstacle avoidance [10].

In recent years, model-free methods based on Deep Reinforcement Learning (DRL) have garnered extensive attention from researchers due to their advantages over traditional methods [14][15]. These methods have also achieved notable progress in the field of AUV control [16][17]. Ma et al. [18] proposed a DRL based controller, whose neural network was used to learn the state transition function. The method has the ability to sense changes in the environment surrounding the AUV and can control the AUV model-free to accomplish the path-following task. Cao et al. [19] proposed a target search method based on the A3C algorithm in unknown underwater environments. Simulation results demonstrate that the model-free method can search the environment faster and more extensively. DRL enable the learning of optimal control policies through interactions between the agent and the environment, eliminating the need for system models or manual parameter adjustments. Leveraging these advantages, this paper addresses the trajectory tracking and obstacle avoidance control of AUVs using a DRL-based approach. The workflow of the proposed DRL algorithm is illustrated in Fig. 1.

![](images/454bd3a145a6182b31a56b0c96eda2bab266f855c4247dbbca5bcb49f1e07934.jpg)  
Fig.1. DRL-based AUV trajectory tracking obstacle avoidance control

The contribution of this paper can be summarized as follows:

1. A simulated AUV working environment containing wave disturbances and obstacles is constructed.

2. A Markov decision process (MDP) is constructed based on the AUV trajectory tracking and obstacle avoidance control problem, and appropriate observation and reward functions are designed.

3. An improved PPO algorithm is proposed and verified that it helps to improve the learning performance of the RL agent and can control the AUV to accomplish the trajectory tracking and obstacle avoidance task.

# II. PROBLEM DESCRIPTION

# A. AUV Dynamic Model

To maneuver an underactuated AUV in 3D space, it is essential to formulate the AUV's dynamic and kinematic models within suitable coordinate frames. This paper utilizes two coordinate systems: The origin of the earth-fixed coordinate system is fixed at a point on the ground. The origin of the body-fixed coordinate system is fixed at the center of gravity of the AUV. In earth-fixed coordinate, the $\eta$ -axis points north, the $\xi$ axis points east, and the $\zeta$ -axis points towards the center of the Earth. In the body-fixed coordinate, the $x$ -axis points forward, the $y$ -axis points to the starboard side, and the $\mathbf { Z }$ -axis points to the bottom of the AUV. The two right-hand coordinate systems are depicted in Fig. 2.

![](images/0c78c370f2dfc28b46b122841cfb0dcd15195e6307c396a3d8cb959de247dbf9.jpg)  
Fig. 2. Coordinate systems describing the motion of the AUV

The six degrees of freedom (DOFs) include translational movements—surge, sway, and heave in the horizontal, vertical, and lateral directions—and rotational movements— roll, pitch, and yaw around the $x$ -axis, $y .$ -axis, and $z$ -axis, respectively. In this study, we use the vector $\eta$ to describe the position and orientation of the AUV in the geodetic coordinate system, and the vector $\nu$ to describe the linear and angular velocities of the AUV in the body coordinate system. Assuming the perfect symmetry, and considering the restoring moment, we follow the approach outlined in [20] and Fossen’s theory [21] to ignore the influence of roll. Consequently, we construct a 5-DOF dynamic model of the AUV for use in the simulation.

$$
\begin{array} { r l } & { \left\{ \begin{array} { l } { ( m - X _ { i } ) \dot { u } = X + f _ { u } + X _ { u | \parallel } u \vert \vert u \vert + X _ { u u } u ^ { 2 } + X _ { w } \nu ^ { 2 } + X _ { w w } w ^ { 2 } + X _ { q q } q ^ { 2 } } \\ { ( m - Y _ { i } ) \dot { \nu } = f _ { \nu } - ( m - Y _ { u r } ) u r + Y _ { w } u \nu + Y _ { v | \parallel } \nu \vert \nu \vert } \end{array} \right. } \\ & { \left\{ \begin{array} { l } { ( m - Z _ { w } ) \dot { w } = f _ { w } - ( m - Z _ { u q } ) u q + Z _ { u n } u w + Z _ { v | \parallel } w \vert w \vert + m z _ { g } q ^ { 2 } } \\ { ( I _ { y } - M _ { i } ) \dot { q } = M + f _ { q } + M _ { q | \mathrm { q } } q \vert q \vert - M _ { u q } u q - M _ { u n } u w } \end{array} \right. } \\ & { \left. \begin{array} { l } { - ( z _ { g } W - z _ { b } B ) \sin \theta - m z _ { g } ( w q - \nu r ) } \\ { ( I _ { z } - N _ { \mathrm { \dot { r } } } ) \dot { r } = N + f _ { r } + N _ { w } u \nu + N _ { v | \mathrm { p } } \nu \vert \nu \vert + N _ { w } u r } \end{array} \right. } \end{array}
$$

The parameters of the kinematic model used in previous work [16] were adopted. Consequently, the dynamic model of AUV can be succinctly written using the Newton-Euler framework as follows.

$$
M \dot { \nu } + C ( \nu ) \nu + D ( \nu ) \nu + g ( \eta ) = \tau _ { f } + \tau _ { w }
$$

where $M$ stands for the inertia matrix, accounting for added mass. $C$ stands for the Coriolis centripetal force matrix. $D$ denotes the fluid damping matrix. $_ g$ captures the effect of gravity and buoyancy. $\tau _ { f }$ refers to the output generated by the AUV actuators. $\tau _ { w }$ is the disturbances caused by wave.

The underactuated AUV features a stern propeller, along with both horizontal and vertical rudders, i.e., its actuator action space is $[ f , \delta _ { t } ^ { r } , \delta _ { t } ^ { s } ]$ . The propeller generates thrust within the range of 0N to 500N, while the deflection angles of both rudder groups can vary between $- 2 5 ^ { \circ }$ and $2 5 ^ { \circ }$ °.

# B. Wave Disturbances Environment

AUVs inevitably experience disturbance from waves while operating. In this paper, the disturbance effects of waves on AUVs are considered. Specifically, the disturbance forces and moments acting on the five degrees of freedom of the AUV are obtained using a superposition of subharmonics with completely random amplitudes and phases.

$$
\tau _ { w } = \sum _ { i = 1 } ^ { n } \zeta _ { i j } \mathrm { s i n } ( ( 2 \pi / T _ { i j } ) t + \varphi _ { i j } )
$$

where $\zeta _ { i j }$ is amplitude of sub-wave $i$ in $j$ episode, $\zeta _ { i j } \sim$ $U ( - 5 , 5 )$ . $T _ { i j }$ is periodicity, $\zeta _ { i j } \sim U ( 5 , 2 0 0 ) . \varphi$ $\varphi _ { i j }$ is initial phase, $\varphi _ { i j } \sim U ( - \pi , \pi )$ . 100 subharmonics were used for superposition, and the obtained disturbance forces and moments on each degree of freedom of the AUV are shown in the example in Fig. 3.

![](images/276120cf48806fc7aa4aac8a40cdb69fc007d3e9389c092efdb2b56d93448c86.jpg)  
Fig 3. An example of the effect of wave disturbances to AUV’s 5-DOF

# C. Trajectory Tracking

The goal of trajectory tracking is to minimize the tracking error of the time-varying reference trajectory by optimizing the propeller thrust $f _ { t }$ and rudder angle $\delta _ { t } ^ { r } , \delta _ { t } ^ { s }$ . In this paper, tracking error consists of distance error $d _ { t } ^ { p a t h }$ ??ℎ, yaw error ?????????? and pitch error ?????? $e _ { t } ^ { p i t c h }$ . The distance error $d _ { t } ^ { p a t h }$ represents the Euclidean distance between the AUV position $( x , y , z )$ and the trajectory points $( x _ { t } ^ { r e f } , y _ { t } ^ { r e f } , z _ { t } ^ { r e f } )$ at the current time step. The $d _ { t }$ is formed as follow.

$$
d _ { t } ^ { p a t h } = \sqrt { \left( x _ { t } ^ { r e f } - x \right) ^ { 2 } + \left( y _ { t } ^ { r e f } - x \right) ^ { 2 } + \left( z _ { t } ^ { r e f } - x \right) ^ { 2 } }
$$

The yaw error $e _ { t } ^ { y a w }$ and pitch error $e _ { t } ^ { p i t c h }$ are defined as shown below.

$$
\left\{ \begin{array} { l l } { e _ { t } ^ { y a w } = \psi _ { t } ^ { r e f } - \psi _ { t } } \\ { e _ { t } ^ { p i t c h } = \theta _ { t } ^ { r e f } - \theta _ { t } } \end{array} \right.
$$

where, $\psi _ { t }$ is the current yaw, $\psi _ { r e f }$ is desired yaw. Lineof-sight (LOS) guidance law is employed for desired yaw angle $\varphi _ { t } ^ { r e f }$ and desired pitch angle ${ \boldsymbol { \theta } } _ { t } ^ { r e f }$ . Using the current position $\left( x _ { t - 1 } ^ { r e f } , y _ { t - 1 } ^ { r e f } , z _ { t - 1 } ^ { r e f } \right)$ $( x _ { t } , y _ { t } , z _ { t } )$ ?? , and the desired trajectory points $\left( x _ { t } ^ { r e f } , y _ { t } ^ { r e f } , z _ { t } ^ { r e f } \right)$ to calculate the navigation angles $\alpha _ { k }$ and $\beta _ { k }$ .

$$
\begin{array} { r } { \alpha _ { k } = a r c t a n \frac { y _ { t } ^ { r e f } - y _ { t - 1 } ^ { r e f } } { x _ { t } ^ { r e f } - x _ { t - 1 } ^ { r e f } } } \end{array}
$$

$$
\begin{array} { r } { \beta _ { k } = a r c t a n \frac { - ( z _ { t } ^ { r e f } - z _ { t - 1 } ^ { r e f } ) } { \sqrt { ( x _ { t } ^ { r e f } - x _ { t - 1 } ^ { r e f } ) ^ { 2 } + ( y _ { t } ^ { r e f } - y _ { t - 1 } ^ { r e f } ) ^ { 2 } } } } \end{array}
$$

The tracking error vector can be defined in the $\{ S F \}$ coordinate system as, where e denotes the cross-track error and h denotes the vertical-track error. $R _ { I } ^ { S F } ( \alpha _ { k } , \beta _ { k } )$ is the transformation matrix from the geodesic coordinate system $\{ I \}$ to $\{ S F \}$ , then the tracking error vector can be calculated as:

$$
\begin{array} { r } { R _ { I } ^ { S F } ( \alpha _ { p } , \beta _ { p } ) = \left[ { \begin{array} { c c c } { \cos \alpha _ { p } \cos \beta _ { p } } & { \sin \alpha _ { p } \cos \beta _ { p } } & { - \sin \beta _ { p } } \\ { - \sin \alpha _ { p } } & { \cos \alpha _ { p } } & { 0 } \\ { \cos \alpha _ { p } \sin \beta _ { p } } & { \sin \alpha _ { p } \sin \beta _ { p } } & { \cos \beta _ { p } } \end{array} } \right] } \end{array}
$$

$$
\varepsilon = \left[ \begin{array} { l } { 0 } \\ { e } \\ { h } \end{array} \right] = R _ { I } ^ { S F } ( \alpha _ { p } , \beta _ { p } ) ^ { T } \left| \begin{array} { l } { x _ { t } - x _ { i } ^ { r e f } } \\ { y _ { t } - y _ { i } ^ { r e f } } \\ { z _ { t } - z _ { i } ^ { r e f } } \end{array} \right|
$$

Then, the desired course angle $\varphi _ { r e f }$ and $\theta _ { r e f }$ can be obtained by the following formula：

$$
\begin{array} { r } { \varphi _ { t } ^ { r e f } = \alpha _ { k } + a r c t a n \frac { e } { \Delta } } \end{array}
$$

$$
\begin{array} { r } { \theta _ { t } ^ { r e f } = \beta _ { k } + a r c t a n \frac { h } { \sqrt { \Delta ^ { 2 } + e ^ { 2 } } } } \end{array}
$$

where $\Delta$ is forward-looking distance. It is specified to be twice the length of the AUV in this paper.

# III. PROPOSED METHOD

In this section, the trajectory tracking and obstacle avoidance control problem is formulated as an MDP by defining the agent's observations of the environment and the reward function derived from the environment. Based on this formulation, we present our proposed controller, which based on the improved PPO algorithm.

# A. Markov Decision Process

MDP can be expressed as tuple $\angle S , A , P , r , \gamma >$ , where $S$ is the state space, $A$ is the action space. $P { \mathrm { : } } S \times A \times S \to R$ is the state transition probability distribution. $\gamma \in ( 0 , 1 )$ is the discount factor. $r \colon S \times A \to R$ stands for the transfer reward function. The probability distribution, $\pi ( { a } | { s } )$ , stands for the mapping from state $s$ to action $a$ . The purpose of DRL is to search for the optimal policy $\pi ^ { * }$ that maximizes the expected cumulative discount total reward. The definition of a value function is usually written in the following form:

$$
\mathcal { Q } ^ { \pi } ( s , a ) = \mathbb { E } _ { \pi } \left\lfloor \sum _ { k = 0 } ^ { \infty } \gamma ^ { k } r ( s _ { t + k } , a _ { t } ) \vert s _ { t } = s , a _ { t } = a \right\rfloor
$$

$$
V ^ { \pi } ( s ) = \mathbb { E } _ { \pi } \left\lfloor \sum _ { k = 0 } ^ { \infty } \gamma ^ { k } r ( s _ { t + k } , a _ { t + k } ) \vert s _ { t } = s \right\rfloor
$$

The advantage function is defined as:

$$
A ^ { \pi } ( s , a ) = Q ^ { \pi } ( s , a ) - V ^ { \pi } ( s )
$$

The objective function of PPO is defined as:

$$
J ^ { P P O } ( \theta ) = \mathbb { E } _ { s _ { t } \sim \rho _ { \pi ^ { o l d } } , a _ { t } \sim \pi ^ { o l d } } \Big [ c l i p ^ { P P O } \big ( \rho _ { t } ( \theta ) \big ) A ^ { \pi _ { \theta } ^ { o l d } } ( s , a ) \Big ]
$$

In the original PPO algorithm [22], the mechanical old-tonew network probability cut ratio is calculated as follows:

$$
c l i p ^ { P P O } ( \rho _ { t } ( \theta ) ) = \left\{ 1 + \varepsilon , \quad \rho _ { t } ( \theta ) \geq 1 + \varepsilon , \right.
$$

where $\rho _ { t } ( \theta ) = { \frac { \pi _ { \theta } ^ { n e w } ( a _ { t } | s _ { t } ) } { \pi _ { \theta } ^ { o l d } ( a _ { t } | s _ { t } ) } }$ stands for the probability ratio between the new policy and the old policy.

# B. Observation Space

The observation space is the input term for the perception of the environment by the RL agents. In this paper, four types of information such as tracking error vectors, 3D relative distances to the reference trajectory, the AUV's own motion state, and the AUV's relative distances and relative angles to the obstacles are selected as observation components in the following form:

$$
o b s = \left\{ \pmb { \eta } _ { t } ^ { e r r o r } , d _ { t } ^ { p a t h } , \pmb { \nu } _ { t } ^ { } , \pmb { \eta } _ { t } ^ { o b s t } \right\}
$$

$$
\pmb { \eta } _ { t } ^ { e r r o r } = [ x _ { t } - x _ { i } ^ { r e f } , y _ { t } - y _ { i } ^ { r e f } , z _ { t } - z _ { i } ^ { r e f } ] ^ { T }
$$

$$
\pmb { \eta } _ { t } ^ { o b s t } = [ \psi _ { t } ^ { o b s t } , \theta _ { t } ^ { o b s t } , d _ { t } ^ { r e a l } ] ^ { T }
$$

where $\psi _ { t } ^ { o b s t }$ represents the relative angle between the AUV and the obstacle in the horizontal plane, $\theta _ { t } ^ { o b s t }$ represents the relative angle between the AUV and the obstacle in the vertical plane, and $d _ { t } ^ { r e a l }$ represents the three-dimensional distance between the AUV and the obstacle.

# C. Reward Function

The purpose of the action penalty term is to minimize useless actions of the actuator:

The DRL agent update the neural network based on the reward signals fed back from the environment. In the method proposed in this paper, four types of reward components such as AUV approaching the reference trajectory, AUV approaching the LOS navigation angle, obstacle avoidance, and action-value penalty term are designed to assist the agent in learning.

First, the distance reward component is obtained by calculating the distance between the AUV and the reference trajectory:

$$
r _ { d i s t } = c l i p \left( l g _ { 2 } ( d _ { t } ^ { p a t h } + \varepsilon ) , - 3 , 3 \right)
$$

The navigation angle reward is obtained based on the desired angle obtained from the LOS:

$$
\left\{ \begin{array} { l l } { r _ { y a w } = \cos ( \psi _ { t } ^ { r e f } ) } \\ { r _ { p i t c h } = \cos ( \theta _ { t } ^ { r e f } ) } \end{array} \right.
$$

The obstacle avoidance reward component is obtained by calculating the distance to the obstacle:

$$
r _ { o b s t } = \left\{ \begin{array} { c c } { 0 \ , } & { d _ { t } ^ { r e a l } \leq d _ { \mathrm { \tiny { d e t e c t } } } } \\ { c l i p \big ( l o g _ { 1 0 } d _ { t } ^ { o b s t } , - 2 , 2 \big ) , } & { d _ { t } ^ { r e a l } > d _ { \mathrm { \tiny { d e t e c t } } } } \end{array} \right.
$$

$$
r _ { a c t } = - ( | f _ { t } | + | \delta _ { t } ^ { r } | + | \delta _ { t } ^ { s } | )
$$

Thus, the reward function can be obtained as:

$$
r _ { t } = r _ { d i s t } + r _ { y a w } + r _ { p i t c h } + r _ { o b s t } + r _ { a c t }
$$

# D. Adaptive Rollback Authentic Boundary PPO

By incorporating the constraint between the new and old policies network [23], $\left| \pi _ { \theta } ^ { n e w } ( a _ { t } \mid s _ { t } ) - \pi _ { \theta } ^ { o l d } ( a _ { t } \mid s _ { t } ) \right| \leq \varepsilon \pi _ { \theta } ^ { n e w } ( a _ { t } \mid s _ { t } )$ ,the authentic clipping boundary is proposed. Combined with a rollback mechanism, the clipping mechanism can be formed as the following formula:

$$
c l i p ^ { R M A B } ( \rho _ { \mathrm { t } } ( \theta ) ) = \left\{ \begin{array} { l l } { \displaystyle - \upsilon \rho _ { \mathrm { t } } ( \theta ) + \frac { \upsilon + 1 } { 1 + \varepsilon } , } & { \displaystyle \rho _ { \mathrm { t } } ( \theta ) \leq \frac { 1 } { 1 + \varepsilon } } \\ { \displaystyle - \upsilon \rho _ { \mathrm { t } } ( \theta ) + \frac { \upsilon + 1 } { 1 - \varepsilon } , } & { \displaystyle \rho _ { \mathrm { t } } ( \theta ) \geq \frac { 1 } { 1 - \varepsilon } } \\ { \displaystyle \rho _ { \mathrm { t } } ( \theta ) , } & { \displaystyle o t h e r w i s e } \end{array} \right.
$$

Here, $\upsilon$ is the rollback factor. This rollback mechanism mitigates mechanical clipping from negatively affecting the output. If the ratio $\rho _ { t } ( \theta )$ is beyond over the clipping range, the update of $\theta$ is backed off instead of simply fixing the ratio at its limit value. Based on above mechanism, the learning ability of PPO has enhanced significantly. However, its fixed clipping boundaries limit the agent's exploration of the state space and utilization of experience. There are two issues to consider. First, if the ratio $\rho _ { t } \mathopen { } \mathclose \bgroup \left( \theta \aftergroup \egroup \right)$ becomes excessively large, the rollback operation might fail to converge. Second, the rollback procedure introduces other hyperparameter that needs to be fine-tuned according to the specific empirical knowledge of the problem at hand. Therefore, an adaptive authentic boundary rollback clipping PPO mechanism is proposed.

![](images/0d6805a2b7ae86581071029ebebe971981fbac92c2d633c45bfb5ac1790c3dd6.jpg)  
Fig. 4. Adaptive rollback Authentic boundary clipping.

The task completion times based on nearly 100 episodes and an adaptive function using sigmoid functions were built:

$$
\upsilon ( \eta ) = 1 - \frac { 1 } { 1 + e ^ { - 0 . 1 \eta } }
$$

Consequently, the impact of the real boundary adaptive rollback clipping operation is illustrated in Fig. 4. And the clip operation can be rewritten as:

$$
c l i p ^ { A R A B } ( \rho _ { t } ( \theta ) ) = \left\{ \begin{array} { l l } { \displaystyle - \upsilon ( \eta ) \rho _ { t } ( \theta ) + \frac { \upsilon + 1 } { 1 + \varepsilon } , } & { \displaystyle \rho _ { t } ( \theta ) \leq \frac { 1 } { 1 + \varepsilon } } \\ { \displaystyle - \upsilon ( \eta ) \rho _ { t } ( \theta ) + \frac { \upsilon + 1 } { 1 - \varepsilon } , } & { \displaystyle \rho _ { t } ( \theta ) \geq \frac { 1 } { 1 - \varepsilon } } \\ { \displaystyle \rho _ { t } ( \theta ) , } & { \displaystyle o t h e r w i s e } \end{array} \right.
$$

The trained DRL agent can be equated as motion controller for AUV. Its inputs are reference trajectory information and normalized observations. The amount of actuator movement of the AUV is obtained after computation by the trained neural network, the controller and finally the output of the motion state in the presence of disturbances as shown in Fig. 5.

![](images/a25c405bcf7081eb7395eb64ef9a3d808af9c64d85621cc3ab671c3e644e11e6.jpg)  
Fig. 5. Block diagram of the controller based on trained DRL.

# IV. SIMULATION

# A. Simulation Setting

In the simulation, the AUV's starting point is randomly positioned within 0 to 5 meters of the reference trajectory's starting point, with its orientation angle also set randomly. In this section, a 3D spiral trajectory commonly used by AUVs in real life is considered as the reference trajectory, and its trajectory variation is defined by the time parameter t, whose mathematical expression is shown below:

$$
\left\{ \begin{array} { l l } { \displaystyle x ^ { r } = 1 8 \times \sin \left( \frac { \pi } { 2 5 } t \right) } \\ { \displaystyle y ^ { r } = 1 8 \times \cos \left( \frac { \pi } { 2 5 } t \right) } \\ { \displaystyle z ^ { r } = 0 . 2 t - 2 0 } \end{array} \right.
$$

In addition, a number of moving spherical obstacles with a radius of $1 \textrm { m }$ are arranged on the reference trajectory to simulate suspended obstacles commonly found in marine environments with wave disturbance. Specifically, the center of the obstacle makes a reciprocal motion with a speed of $0 . 5 \mathrm { m / s }$ around its original starting point, and the detection distance of the AUV is set to $2 0 \mathrm { m }$ . All simulations were run on a PC equipped with a 12600kf-cpu, $3 2 \mathrm { g }$ -RAM, and 4070s-GPU. The simulation program was coded in python 3.8 and relied on pytorch 12.1 to build the neural network and gym 0.25.2 to build the simulation task environments.

# B. Simulation Results

The performance of the agents in each episode was recorded during the training process. The whole training process lasted for 1000 episodes, and the rewarded performances received by the two RL agents are shown in Fig. 6. The hyparameters used in the two algorithms are shown in Tab. I.

![](images/aa22e71bae17be5ba8c40f8edce8cfbb0d3f356b7d3197197ecaa6aebc9ea4c9.jpg)  
Fig. 6. Rewarded performance of two RL agents during the training phase.

The proposed ARAB-PPO algorithm demonstrates a capacity for faster learning during the initial training phases through interactions with the environment, while also achieving more consistent convergence toward higher rewards in the later stages. The original PPO algorithm showed poor learning speed and stability in the training phase. Fig. 7 shows the 3D trajectory of the AUV with two controllers in the trajectory tracking obstacle avoidance control task heavy after training.

TABLE I. DRL ALGORITHM HYPERPARAMETERS   

<table><tr><td>Hyperparameters</td><td>Value</td></tr><tr><td>Number of Hidden Layers</td><td>2</td></tr><tr><td>Number of neurons in the hidden layer</td><td>128</td></tr><tr><td>Learning Rate</td><td>0.005</td></tr><tr><td>Hidden layer activation function</td><td>Relu</td></tr><tr><td>Output layer activation function</td><td>tanh</td></tr><tr><td>Optimizer</td><td>Adam</td></tr><tr><td>Cumulative Reward Discount Factor Y</td><td>0.99</td></tr><tr><td>Training Episods</td><td>1000</td></tr><tr><td>Batch size</td><td>128</td></tr></table>

![](images/4c975d1be30979e99962af1e20e21e5bf37114a46b8578c0472abc8ea10b9b1f.jpg)  
Fig.7. Example of AUV tracking a 3D spiral curve and performing obstacle avoidance. Based on the training the DRL agents, AUV completed the tracking of the helix, as well as completed the avoidance of multiple obstacles.

It can be seen that the ARAB-PPO controlled AUV is able to accomplish the trajectory tracking task with smaller tracking error and can accomplish the obstacle avoidance control task with smoother trajectory. The performance of the trained RL agents in 1000 tests is tabulated in Tab. II.

TABLE II. THE PERFORMANCE OF THE TRAINED RL   

<table><tr><td>RL Agent</td><td>Average Cumulative Tracking Error</td><td>Collision Rate</td></tr><tr><td>ARAB-PPO</td><td>902.43 m</td><td>5.31%</td></tr><tr><td>PPO</td><td>1078.14 m</td><td>8.36%</td></tr></table>

As shown by the average cumulative tracking error, the ARAB-PPO agent is better trained and is able to accomplish obstacle avoidance tracking with higher accuracy. As can be seen by the collision rate, the presence of wave disturbance affects the safety of obstacle avoidance of the AUV, but the ARAB-PPO is able to complete the task with a higher level of safety.

# V. CONCLUSIONS

In this paper, an AUV trajectory tracking and obstacle avoidance control algorithm is proposed based on the improved PPO algorithm. Simulation results show that the proposed method is able to enhance the learning speed of the AUV agent to achieve higher rewards in the training phase, and is able to achieve lower average cumulative tracking errors as well as lower collision rates in the testing phase.

In the future, we will use “Simulation training $^ +$ Deployment fine-tuning” to experiment on a real AUV. In addition, we will explore the control effect of combining state observers with DRL controllers.

# REFERENCES

[1] Shen, Chao, Yang Shi, and Brad Buckham. "Trajectory tracking control of an autonomous underwater vehicle using Lyapunov-based model predictive control." IEEE Transactions on Industrial Electronics 65.7 (2017): 5796-5805.   
[2] Bingul, Zafer, and Kursad Gul. "Intelligent-PID with PD feedforward trajectory tracking control of an autonomous underwater vehicle." Machines 11.2 (2023): 300.   
[3] Wang, Weiran, et al. "Adaptive MPC trajectory tracking for AUV based on Laguerre function." Ocean Engineering 261 (2022): 111870.   
[4] Huang F, Xu J, Yin L, et al. "A general motion control architecture for an autonomous underwater vehicle with actuator faults and unknown disturbances through deep reinforcement learning." Ocean Engineering 263 (2022): 112424.   
[5] Xu J, Huang F, Wu D, et al. "A learning method for AUV collision avoidance through deep reinforcement learning." Ocean Engineering 260 (2022): 112038.   
[6] Putranti V, Ismail Z H. "Robust-save energy controller on an autonomous underwater vehicle with obstacles avoidance." 2016 IEEE International Conference on Underwater System Technology: Theory and Applications (USYS). IEEE, 2016.   
[7] Sahu, Basant Kumar, and Bidyadhar Subudhi. "Potential functionbased path-following control of an autonomous underwater vehicle in an obstacle-rich environment." Transactions of the Institute of Measurement and Control 39.8 (2017): 1236-1252.   
[8] Heshmati-Alamdari, Shahab, Alexandros Nikou, and Dimos V. Dimarogonas. "Robust trajectory tracking control for underactuated autonomous underwater vehicles in uncertain environments." IEEE Transactions on Automation Science and Engineering 18.3 (2020): 1288-1301.   
[9] Liu, Jianyu, Min Zhao, and Lei Qiao. "Adaptive barrier Lyapunov function-based obstacle avoidance control for an autonomous underwater vehicle with multiple static and moving obstacles." Ocean engineering 243 (2022): 110303.   
[10] Zhang C, Cheng P, Du B, et al. "AUV path tracking with real-time obstacle avoidance via reinforcement learning under adaptive constraints." Ocean Engineering 256 (2022): 111453.   
[11] Sun Y, Ran X, Zhang G, et al. "AUV path following controlled by modified Deep Deterministic Policy Gradient." Ocean Engineering 210 (2020): 107360.   
[12] Huang F, Xu J, Yin L, et al. "A general motion control architecture for an autonomous underwater vehicle with actuator faults and unknown disturbances through deep reinforcement learning." Ocean Engineering 263 (2022): 112424.   
[13] Zhang T, Miao X, Li Y, et al. "AUV 3D docking control using deep reinforcement learning." Ocean Engineering 283 (2023): 115021.   
[14] Gangapurwala, Siddhant, Alexander Mitchell, and Ioannis Havoutis. "Guided constrained policy optimization for dynamic quadrupedal robot locomotion." IEEE Robotics and Automation Letters 5.2 (2020): 3642-3649.   
[15] Karimi, Masoud, and Mojtaba Ahmadi. "A reinforcement learning approach in assignment of task priorities in kinematic control of redundant robots." IEEE Robotics and Automation Letters 7.2 (2021): 850-857.   
[16] Zhang T, Miao X, Li Y, et al. "AUV surfacing control with adversarial attack against DLaaS framework." IEEE Transactions on Computers 73.2 (2021): 327-339.   
[17] Jiang Peng, Shiji Song, and Gao Huang. "Attention-based metareinforcement learning for tracking control of AUV with time-varying dynamics." IEEE Transactions on Neural Networks and Learning Systems 33.11 (2021): 6388-6401.   
[18] Ma D, Chen X, Ma W, Zheng H and Qu F. "Neural Network Model-Based Reinforcement Learning Control for AUV 3-D Path Following." IEEE Transactions on Intelligent Vehicles, 9.1(2024):893-904.   
[19] Cao X, Sun C and Yan M. "Target Search Control of AUV in Underwater Environment With Deep Reinforcement Learning." IEEE Access 7(2019): 96549-96559.   
[20] Liang X, Qu X, Wan L, et al. "Three-dimensional path following of an underactuated AUV based on fuzzy backstepping sliding mode control." International Journal of Fuzzy Systems 20 (2018): 640-649.   
[21] Fossen, T.I. Handbook of Marine Craft Hydrodynamics and Motion Control; Wiley: Trondheim, Norway, 2016.(182-186)   
[22] Schulman J, Wolski F, Dhariwal P, et al. "Proximal policy optimization algorithms." arXiv preprint arXiv:1707.06347 (2017).   
[23] Cheng, Yuhu, Longyang Huang, and Xuesong Wang. "Authentic boundary proximal policy optimization." IEEE Transactions on Cybernetics 52.9 (2021): 9428-9438.
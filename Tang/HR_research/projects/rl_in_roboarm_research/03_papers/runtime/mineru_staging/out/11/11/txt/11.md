# Research on Control Problems of vectored thruster AUVs with deep reinforcement learning

Tao Liu1,2,\*   
School of Ocean Engineering and   
Technology, Sun Yat-sen University&   
Southern Marine Science and   
Engineering Guangdong Laboratory   
(Zhuhai)   
Key Laboratory of Comprehensive   
Observation of Polar Environment (Sun   
Yat-sen University), Ministry of   
Education   
Zhuhai, China   
liutao55@mail.sysu.edu.cn Junhao Huang1 School of Ocean Engineering and   
Technology, Sun Yat-sen University& Southern Marine Science and   
Engineering Guangdong Laboratory (Zhuhai)   
Sun Yat-sen University& Southern Marine Science and Engineering Guangdong Laboratory (Zhuhai) Zhuhai, China huangjh287@mail2.sysu.edu.cn   
Jintao Zhao1   
School of Ocean Engineering and   
Technology, Sun Yat-sen University&   
Southern Marine Science and   
Engineering Guangdong Laboratory   
(Zhuhai)   
Sun Yat-sen University& Southern   
Marine Science and Engineering   
Guangdong Laboratory (Zhuhai)   
Zhuhai, China   
zhaojt6@mail2.sysu.edu.cn

Abstract—In comparison to traditional fin and rudder propulsion devices, vector thruster autonomous underwater vehicles (AUVs) are renowned for their superior maneuverability, particularly at low or zero speeds. This study introduces a control strategy for vector thruster AUVs that employs deep reinforcement learning algorithms for threedimensional random point and trajectory tracking. Simulation tests are conducted to investigate the motion of vector propelled AUVs. The utilization of deep reinforcement learning algorithms in this research demonstrates the potential of this approach in designing control strategies for vector thruster AUVs, ultimately enhancing maneuverability and autonomy in underwater exploration.

# Keywords—Autonomous Underwater Vehicle; Reinforcement Learning; Trajectory tracking

# I. INTRODUCTION

With the rapid advancement of modern industry and information technology, humans are increasingly exploring the depths of the sea. Among various types of unmanned underwater vehicles, the autonomous underwater vehicles (AUVs) have emerged as a vital tool for marine resources exploration and development [1] [2], marine information monitoring [3], marine reconnaissance and rescue[4], and rescue missions . This is due to their exceptional underwater performance, adaptability, and mission execution capabilities. As AUVs technology advances, its tasks have become more diverse and complex, and there is a growing demand for improved motion quality. Vector thruster AUVs offer superior maneuverability at very low speeds, making them ideal for performing complex tasks.

In recent years, Reinforcement Learning has been widely employed in robotic control. This control approach optimizes the agent's actions by maximizing the cumulative reward gained from interactions with the environment, ultimately aiming to identify the optimal control strategy. Reinforcement learning control can effectively adapt to different control models, complete tasks under complex conditions, and effectively reduce the workload and time of controller design. In addition, reinforcement learning can endow AUVs with the ability to self-learning from the environment, enabling them to cope with complex environments and solve complex problems. Carreras M et al. [5] introduced a behavior-based approach that combines hybrid behavior coordination with semi-online neural Q learning (SONQL), enabling the control of underwater vehicles. To overcome the uncertainty of model parameters and the interference of unknown environment, Cui R et al. [6] [7] introduced a reinforcement learning control method utilizing two neural networks. One neural network serves to approximate the unknown nonlinear parameters, compensating for uncertainty, while the other approximates the tracking performance evaluation function. Extensive numerical simulations validate the robustness and effectiveness of this control method. $\mathrm { Y u R }$ et al. [8] developed a control system for horizontal AUVs trajectory tracking using deep reinforcement learning. The system employs two neural networks for action selection and the accuracy evaluation of selected action. Sun Y et al. [9] utilized the DDPG algorithm for underwater path tracking control of AUVs, leading to significant improvements in trajectory tracking performance. Gastett C et al. [10] designed a control method based on reinforcement learning to achieve robotic thruster control through model-free RL.Wu et al. [11] proposed a model-free reinforcement learning algorithm based on the deterministic policy gradient method (DPG), enabling learning of state feedback controllers from AUVs' sampling trajectories. When faced with the difficulty of modeling AUVs in complex environment, Duan K et al. [12] introduced a model-free tracking control strategy for AUVs under unknown disturbance. This strategy's effectiveness was confirmed through numerical simulations. Wang Y et al. [13] introduced an Actor-Critic algorithm combined with a supervised controller for underwater target tracking control of biomimetic underwater vehicles (BUVs). This approach was verified for its effectiveness and robustness across multiple application scenarios. These studies provide valuable insights and technical support for the application of reinforcement learning in AUVs control systems.

# II. AUVS MODELING

# A. Coordinate system

With the goal of accurately describing the underwater motion of AUVs, two coordinate systems are typically utilized: the body coordinate system $\{ \mathrm { B } \}$ and the ground coordinate system $\{ \mathbf { G } \}$ . To represent the angular relationship between these two systems, the angles between the $\{ \mathrm { B } \}$ system and the corresponding coordinate axes of the northeast-down coordinate system $\{ \mathrm { N E D } \}$ are commonly selected, also known as the Euler angles. It should be noted that the choice of rotation order for the Euler angles can result in different coordinate system conversion relations.

Fig. 1 illustrates the relationships among $\{ \mathbf { G } \}$ system, $\{ \mathrm { B } \}$ system and $\{ \mathrm { N E D } \}$ system. The $\{ \mathbf { G } \}$ system uses a base point O on the ground as the origin. The coordinate axes are stationary with respect to the ground, with the $\mathbf { X }$ -axis pointing towards the geographical north pole, the y-axis pointing towards the geographical east, and the $\mathbf { Z }$ -axis perpendicular to the tangent plane at this point. The $\{ \mathrm { B } \}$ system uses the center of buoyancy of the AUVs as the origin, with $x _ { b }$ -axis points forward along the longitudinal axis of the AUVs, $y _ { b }$ -axis pointing to the right, perpendicular to $x _ { b }$ -axis, $z _ { b }$ -axis pointing downward, perpendicular to $O _ { b } - x _ { b } y _ { b }$ plane. The $\{ \mathrm { N E D } \}$ system can be seen as a $\{ \mathbf { G } \}$ system moving with the AUVs, its origin is fixed on the AUVs, and generally coincides with the origin of the $\{ \mathrm { B } \}$ system. The direction of the coordinate axis is the same as that of the $\{ \mathbf { G } \}$ system.

![](images/f3fb0d4feb3442362cfda15509f2b63d0814c8bdd731803e4cd10ff904c0c2ac.jpg)  
Fig. 1. Coordinate system and motion of AUVs in six degrees of freedom.

# B. Kinematic model

According to the previous section, three rotation angles will be obtained by rotating the $z _ { n } , y _ { n }$ and $x _ { n }$ axes of the $\{ \mathrm { N E D } \}$ system in turn to coincide with the $\{ \mathrm { B } \}$ system, which are the required Euler angles, the yaw $\psi$ , pitch $\theta$ and roll $\phi$ , respectively.

Set $\pmb { \eta } _ { 1 } = [ x , y , z ] ^ { \mathrm { T } }$ and $\pmb { \eta } _ { 2 } = [ \phi , \theta , \psi ] ^ { \mathrm { T } }$ to describe the position vector and orientation vector of the AUVs in the $\{ \mathbf { G } \}$ system, where $x , y , z$ are the three Cartesian coordinates, and $\phi , \theta , \psi$ are the three attitude components, respectively. Set $\pmb { v } _ { 1 } = [ u , v , w ] ^ { \operatorname { T } }$ and $\pmb { v } _ { 2 } = [ p , q , r ] ^ { \mathrm { \tilde { T } } }$ to describe the linear velocity vector and angular velocity vector of the AUVs in the $\{ \mathrm { B } \}$ system, where $u , w , v$ are the translational velocity component along the $x _ { b } , \ y _ { b }$ , $z _ { b }$ axis, and $p , q , r$ are the three rotational velocity components, respectively. The AUVs kinematics equations [14] Error! Reference source not found.can be expressed as follows:

$$
\dot { \pmb { \eta } } = \pmb { J } ( \pmb { \eta } _ { 2 } ) \pmb { v }
$$

$$
J ( \pmb { \eta } _ { 2 } ) = \bigl [ \begin{array} { c c } { \pmb { R } } & { \pmb { 0 } } \\ { \pmb { 0 } } & { \pmb { T } } \end{array} \bigr ]
$$

with:

$$
\begin{array} { r } { \pmb { \eta } = [ x , y , z , \phi , \theta , \psi ] ^ { \mathrm { T } } } \\ { \pmb { v } = [ u , v , w , p , q , r ] ^ { \mathrm { T } } } \end{array}
$$

$$
\begin{array} { c } { { R = \left[ \begin{array} { c c } { { \cos \psi \cos \theta } } & { { - \sin \psi \cos \phi + \cos \psi \sin \theta \sin \phi } } \\ { { \sin \psi \cos \theta } } & { { \cos \psi \cos \phi + \sin \phi \sin \theta \sin \psi } } \\ { { - \sin \theta } } & { { \cos \theta \sin \phi } } \\ { { \sin \psi \sin \phi + \cos \psi } } & { { } } \\ { { - \cos \psi \sin \phi + \sin \theta \sin \psi \cos \phi } } \end{array} \right] } } \\ { { \cos \theta \cos \phi } } \\ { { \theta } } \\ { { T = \left[ \begin{array} { c c } { { 1 } } & { { \sin \phi \tan \theta } } & { { \cos \phi \tan \theta } } \\ { { 0 } } & { { \cos \phi } } & { { - \sin \phi } } \\ { { 0 } } & { { \frac { \sin \phi } { \cos \theta } } } & { { \frac { \cos \phi } { \cos \theta } } } \end{array} \right] } } \end{array}
$$

where, $\pmb R$ is the rotation matrix that transforms the translational velocity vector from the $\{ \mathrm { B } \}$ system to the $\{ \mathbf { G } \}$ system, and $\pmb { T }$ is the rotation matrix that transforms the angular velocity vector from the $\{ \mathrm { B } \}$ system to the $\{ \mathbf { G } \}$ system.

# C. Dynamic model

When considering the relationship between external generalized force and AUVs motion, the dynamic equations of AUVs can be presented based on the Newton–Euler method [14] Error! Reference source not found.as follows:

$$
M \dot { \nu } + C ( v ) v + D ( v ) v + g ( \eta ) = \tau + \tau _ { d }
$$

where, $M$ is the inertial matrix caused by the rigid body and additional mass. $\pmb { C } ( \pmb { v } )$ accounts for the Coriolis and centripetal matrix. ${ \pmb g } ( { \pmb \eta } )$ is a vector of restoring force, which results from the gravity and the buoyancy. $\pmb { D } ( \pmb { v } )$ is the hydrodynamic damping matrix including the linear and quadratic drag. $\pmb { \tau }$ represents the generalized external thrust forces and moments. $\pmb { \tau _ { d } }$ is the external interference forces and moments.

During the AUVs movement, the change of the roll angle $\phi$ is very small. During the calculation process, it can be set to zero. At this point, the kinematic and Dynamic equations of AUVs can be appropriately simplified as Eq. (8) and Eq. (9) during the calculation.

$$
\left\{ \begin{array} { l l } { \dot { x } = u * \cos \psi \cos \theta - v * \sin \psi + w * \cos \psi \sin \theta } \\ { \dot { y } = u * \sin \psi \cos \theta - v * \cos \psi + w * \sin \theta \sin \psi } \\ { \dot { z } = - u * \sin \theta + w * \cos \theta } \\ { \dot { \theta } = q } \\ { \dot { \psi } = \frac { 1 } { \cos \theta } * r } \end{array} \right.
$$

$$
\left\{ \begin{array} { l l } { ( m - X _ { i } ) { \dot { u } } + m z _ { g } { \dot { q } } = \sum f _ { x } + F _ { x } + d _ { x } } \\ { ( m - Y _ { \bar { v } } ) { \dot { v } } - Y _ { \bar { r } } { \dot { r } } = \sum f _ { y } + F _ { y } + d _ { y } } \\ { ( m - Z _ { \bar { w } } ) { \dot { w } } - Z _ { \bar { q } } { \dot { q } } = \sum f _ { z } + F _ { z } + d _ { z } } \\ { m z _ { g } { \dot { u } } + \left( I _ { y y } - M _ { \bar { q } } \right) { \dot { q } } - M _ { \bar { w } } { \dot { w } } = \sum f _ { m } + F _ { z } L + d _ { m } } \\ { ( I _ { z z } - N _ { \bar { r } } ) { \dot { r } } - N _ { \bar { v } } { \dot { v } } = \sum f _ { n } - F _ { y } L + d _ { n } } \end{array} \right.
$$

with:

$$
\begin{array} { r l } & { \sum f _ { x } = - ( W - B ) \sin \theta + X _ { u | | u | } \lvert u \rvert + \left( X _ { w q } - m \right) w q } \\ & { \qquad + X _ { q q } q ^ { 2 } + ( X _ { w } + m ) w r + X _ { r e r } r ^ { 2 } } \\ & { \sum f _ { y } = Y _ { v | | v | } \lvert v \rvert + Y _ { r | | r } r \lvert r \rvert + \left( Y _ { w r } - m \right) u r } \\ & { \qquad + Y _ { w } u v + m z _ { g } q r } \\ & { \sum f _ { z } = ( W - B ) \cos \theta + X _ { v | | w | } \lvert w \rvert + Z _ { q | | q } \lvert q \rvert | } \\ & { \qquad + \left( Z _ { u q } + m \right) u q + Z _ { w | | w | } u \rangle + m Z _ { g } q ^ { 2 } } \\ & { \sum f _ { m } = - \left( x _ { g } W - z _ { s } B \right) \sin \theta + M _ { w | | w | } w \rvert + M _ { q | | q | } q \rvert } \\ & { \qquad + M _ { u | | q } u q + m Z _ { | | w | } - w \rvert q \rangle + M _ { w | | | w | } w } \\ & { \qquad + M _ { v | | | \tau } \lvert v | + N _ { r | | \tau } r \rvert ) + N _ { w } u r + N _ { w | | | w | } w } \end{array}
$$

# III. DRL ALGORITHM FOR AUVS

# A. DRL algorithm

Reinforcement learning is a promising approach for AUVs control, as it enables the AUVs to learn and adapt to complex and dynamic environments, thereby enhancing its ability to perform tasks with a higher degree of autonomy. The fundamental principle of reinforcement learning is to refine agent actions iteratively to identify optimal strategies by optimizing cumulative rewards from interactions with the surrounding environment. This approach enables agents to perform tasks effectively in complex environments. The DDPG and TD3 algorithms, which employ the Actor-Critic framework, combine value-based and policy-based methods to achieve superior control strategies. The structure of TD3 and DDPG is shown in Fig. 2 , both algorithms are composed of two parts, online-network and target-network, and TD3 has one more critic-network in each part than DDPG. In the DRL algorithm, the target value $y _ { t }$ used for training the critic networks is calculated as the sum of the immediate reward $r _ { t }$ and the discounted value of the next state-action pair $( s _ { t + 1 } , a _ { t + 1 } )$ using a discount factor $\gamma$ . Mathematically, it can be expressed as $y _ { t } = r _ { t } + \gamma Q ( s _ { t + 1 } , a _ { t + 1 } ) .$ . To update the actor network, the TD3 algorithm aims to maximize the Q-value function $Q ( s _ { t } , a _ { t } )$ . By adjusting the actor's parameters, the algorithm seeks to find the actions that yield the highest expected Q-value for a given state. This process of updating the actor network enhances the AUV's ability to select actions that lead to better performance and higher rewards.

The online-critic network will be optimized by minimizing the loss function ]hcc:

$$
L o s s = \frac { 1 } { N } { \sum _ { i } \left( y _ { i } - Q ( s _ { t } , a _ { t } ) \right) ^ { 2 } }
$$

where $y _ { t } = r _ { t } + \gamma Q ( s _ { t + 1 } , a _ { t + 1 } )$ . The actor network will be updated by maximize the function $Q ( s _ { t } , a _ { t } )$ . And the Targe networks will be updated by using the corresponding online network and the soft method in Eq. (1), which method will ensure stability during the training process.

$$
\left\{ \begin{array} { l } { { \theta _ { Q ^ { \prime } } = \tau \theta _ { Q } + ( 1 - \tau ) \theta _ { Q ^ { \prime } } } } \\ { { \theta _ { \mu ^ { \prime } } = \tau \theta _ { \mu } + ( 1 - \tau ) \theta _ { \mu ^ { \prime } } } } \end{array} \right.
$$

where $\theta _ { Q }$ and $\theta _ { \mu }$ stand for the parameters of the online-critic and online-actor, respectively; $\theta _ { Q ^ { \prime } }$ and $\theta _ { \mu ^ { \prime } }$ stand for the parameters of the online-critical and online-actor.

# $B$ . DRL algorithm for AUVs

In the control task of three-dimensional random points, state design is carried out in the $\{ \mathbf { G } \}$ system and the $\{ \mathrm { B } \}$ system, respectively. In the $\{ \mathbf { G } \}$ system, the state will be designed as ${ \pmb S } _ { G } = ( d i r , { \pmb g o a l } ^ { \mathrm { T } } , \widehat { \pmb \eta } ^ { \mathrm { T } } , \widehat { \pmb v } ^ { \mathrm { T } } )$ , with the ${ \pmb g o a l = }$ $[ x _ { p } , y _ { p } , z _ { p } ] ^ { \mathrm { T } }$ , $\widehat { \pmb { \eta } } = [ x , y , z , \theta , \psi ] ^ { \mathrm { T } }$ and $\widehat { \pmb { v } } = [ u , v , w , q , r ] ^ { \mathrm { T } }$ . In the $\{ \mathrm { B } \}$ system, the state will be designed as $\pmb { S } _ { B } =$ $\big ( d i r , g o a l _ { B } ^ { \mathrm { T } } , \widehat { \pmb { \eta } } _ { 2 } ^ { \mathrm { T } } , \widehat { \pmb { v } } _ { 2 } ^ { \mathrm { T } } \big )$ , $\widehat { \pmb { \eta } } _ { 2 } = [ \theta , \psi ] ^ { \mathrm { T } }$ and $\widehat { \pmb { v } } _ { 2 } = [ q , r ] ^ { \mathrm { T } }$ , and the ${ \pmb g o a l } _ { B }$ will be got by follow way:

$$
\overset { \overline { { \mathbf { J } } } } { \mathbf { \Lambda } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { J } } { = } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { R } } } = \overset { \mathbf { J } } { \mathbf { R } } { - } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { = } } \overset { \mathbf { \Lambda } } { \mathbf { R } } { - } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \underset { \mathbf { \Lambda } } { \mathbf { \Lambda } } } \overset { \mathbf { \Lambda } } { \mathbf { \Lambda } }
$$

$$
\pmb { R } = \left[ \begin{array} { c c c } { \cos \psi \cos \theta } & { - \sin \psi } & { \cos \psi \sin \theta } \\ { \sin \psi \cos \theta } & { \cos \psi } & { \sin \theta \sin \psi } \\ { - \sin \theta } & { 0 } & { \cos \theta } \end{array} \right]
$$

The reward function for both method is designed as $r =$  arctan Oq. The Oq at the $k$ {th instant defined as follows: $d i r ( k ) =$

$$
\sqrt { \left( x ( k ) - x _ { d } ( k ) \right) ^ { 2 } + \left( y ( k ) - y _ { d } ( k ) \right) ^ { 2 } + \left( z ( k ) - z _ { d } ( k ) \right) ^ { 2 } }
$$

In the control task of trajectory tracking, the state will be designed by using the method, which has best performing in the task of three-dimensional random points.

# IV. SIMULATION

To evaluate the feasibility of the controller based on reinforcement learning for AUVs, simulation studies are conducted to evaluate performance under various scenarios and disturbances in a simulated environment. The model's detailed parameters are presented in Error! Reference source not found.

![](images/5fa15421de35bea6b28b24ac8d35dc5fcd42ccb43fa2dcb53a727d2e779bcbcf.jpg)

![](images/789f843bf6e9d4a71ba62cc23d29e7a34c026d559834ed5c517db346c40cb829.jpg)  
Fig. 2 The structure of DDPG and TD3.

# A. The control of three-dimensional random points

Vectored thruster AUVs exhibit superior maneuverability at low speeds, making it easier to recover the AUV underwater. This recovery process comprises two critical phases: the guidance phase and the docking recovery phase. The guidance phase involves navigating the AUV from its initial position to a designated recovery waypoint. In this study, we focus on the control challenges associated with guiding the AUV to three-dimensional random points during the guidance phase.

![](images/a47a4bade42fdef48a72e4a012df568e29c97671699fcfca9a499636ab964b5f.jpg)  
(b) DDPG – BODY coordinate system.

![](images/9d887055f3b12826cd058cc7059f83c009ffe406c597048245d76e9f6670717e.jpg)  
Fig. 3 The test result of the for controllers.

In this section, four kinds of controllers are designed in the $\{ \mathrm { B } \}$ system and the $\{ \mathbf { G } \}$ system by using the two deep reinforcement learning algorithms, DDPG and TD3, respectively. The test results with 500 random points are presented in Fig. 3, where (a) shows the distance error of the controller designed using the TD3 algorithm in the $\{ \mathrm { B } \}$ system, (b) represents the distance error of the controller designed using the DDPG algorithm in the $\{ \mathrm { B } \}$ system, (c) displays the distance error of the controller designed using the TD3 algorithm in the $\{ \mathbf { G } \}$ system. Finally, (d) illustrates the distance error of the controller designed using the DDPG algorithm in the $\{ \mathbf { G } \}$ system. The blue dashed line in each subgraph represents the average error of 500 test results. And the Fig. 4 shows the trace of four controllers with $g o a l =$ 8,8,1 and $g o a l = [ 7 , - 1 0 , 5 ] ^ { \mathrm { T } }$ as target points.

Simulation results demonstrate that the controller designed in the body coordinate system exhibits superior overall performance, significantly enhancing the guidance phase of AUV recovery operations. This approach allows the controller to learn the AUV's control strategy from its first-person perspective, effectively filtering out irrelevant information and focusing on critical aspects of the navigation task. By reducing the control state inputs and streamlining the training process, we achieve faster convergence and superior training outcomes.

![](images/7ef45e6c5ac25edb20721ab915ca19bde77e54df03d797cedafffc1ba5981375.jpg)  
Fig. 4 The tracks of four controllers.

![](images/72d4e0e457b40bbc217fad39cee96e9a176fce196c31728f3efb2aeaa6ca68d4.jpg)  
(b) The x-y-z tracking results

![](images/c4d149bd8350d9c63411374eb648724254684d3fedd8c362199e7c0159ef03fd.jpg)  
Fig. 5 The results of trajectory tracking.

# B. The control of trajectory tracking

Trajectory tracking serves as a key technological foundation for AUVs to accomplish diverse underwater tasks. This simulation experiment in this section is based on the result from previous section. The TD3 DRL algorithm is used to design the trajectory tracking controller in the body coordinate system. And a common trajectory will be chosen for this task, which is the spiral trajectory and is defined as follows:

$$
{ \pmb x } _ { r e f } = \left\{ \begin{array} { c c } { 1 0 \cos \displaystyle \frac { t } { 5 } + 1 5 } \\ { 1 0 \sin \displaystyle \frac { t } { 5 } + 1 5 } \\ { 0 . 0 8 t } \end{array} \right. \quad 0 s \leq t \leq 6 0 s
$$

with the interference force $\pmb { \tau } _ { d }$ can be expressed in the following form:

$$
\pmb { \tau } _ { d } = \left\{ \begin{array} { c } { 2 \sin 0 . 2 \pi t + \mathrm { c l i p } ( \mathcal { N } ( 0 , 0 . 1 ^ { 2 } ) , - 0 . 5 , 0 . 5 ) } \\ { 2 \cos 0 . 1 \pi t + \mathrm { c l i p } ( \mathcal { N } ( 0 , 0 . 1 ^ { 2 } ) , - 0 . 5 , 0 . 5 ) } \\ { \cos 0 . 1 \pi t + \mathrm { c l i p } ( \mathcal { N } ( 0 , 0 . 1 ^ { 2 } ) , - 0 . 5 , 0 . 5 ) } \\ { 0 . 1 \sin 0 . 2 \pi t + \mathrm { c l i p } ( \mathcal { N } ( 0 , 0 . 1 ^ { 2 } ) , - 0 . 0 5 , 0 . 0 5 ) } \\ { 0 . 1 \cos 0 . 2 \pi t + \mathrm { c l i p } ( \mathcal { N } ( 0 , 0 . 1 ^ { 2 } ) , - 0 . 0 5 , 0 . 0 5 ) } \end{array} \right.
$$

where the ${ \mathcal { N } } ( \mu , \sigma ^ { 2 } )$ denotes a Gaussian distribution characterized by a mean of $\mu$ and a variance of $\sigma ^ { 2 }$ ; and cli $\rho ( n , m i n , m a x )$ refers to a function that truncates $n$ with Ge and Gqã as upper and lower bounds.

The article employs adaptive sliding mode control (SMC) as the comparative experiment to demonstrate the efficacy of the control strategy in addressing external disturbances. The test results are presented in Fig. 5. The (a) shows the threedimensional trajectory tracking result and the partial enlarged view of the initial stage; the (b) is the tracking results in $x$ , , $z$ directions; the (c) is the tracking error in Oq . In these images, black dashed curves represent the target trajectory, while blue dash-dotted curves and red dotted curves represent the tracking results under SMC and RL strategies, respectively. From the results, it can be seen that the tracking curves of both control strategies can achieve stable and effective tracking results. But from subgraph (c), it can be seen that SMC has a larger tracking error compared to RL. The average tracking error after 50 seconds of RL is $0 . 0 3 \mathrm { m }$ , while the average value of SMC is $0 . 1 7 \mathrm { m }$ .

# V. CONCLUSION

The research presented in this paper delves into the intricate control challenges posed by vectored thruster AUVs. The initial focus is on conducting a comprehensive force analysis of underdrive vectored thruster AUVs. This analysis aims to understand the intricacies of thrust generation and its impact on the vehicle's motion. Following this, a simplified 5- DOF kinematics and dynamics model is developed. This model serves as a foundation for designing controllers that can effectively navigate the AUV through underwater environments. To address the control challenges, two DRL algorithms, TD3 and DDPG, are employed. Controllers were implemented in both the ground coordinate system and the body coordinate system, and three-dimensional random points were used for simulation training and testing to assess their relative performance. The results obtained from the simulations reveal that the controller designed in the body coordinate system exhibits superior control performance. Finally, a trajectory tracking controller is developed to track desired trajectories with precision and stability, Simulation results are compared with those obtained using SMC, further validating the effectiveness of the proposed control strategy.

TABLE I. VALUES OF THE AUV INERTIA AND HYDRODYNAMIC PARAMETER   

<table><tr><td>Parameters</td><td>Value</td><td>Parameters</td><td>Value</td><td>Parameters</td><td>Value</td><td>Parameters</td><td>Value</td></tr><tr><td>m</td><td>30.48 kg</td><td>Xulul</td><td>-1.62 kg/m</td><td>Xu</td><td>-0.93kg</td><td>xwq</td><td>-35.5 kg/rad</td></tr><tr><td>W</td><td>299N</td><td>Yv11</td><td>-1310 kg/m</td><td>Y</td><td>-35.5 kg</td><td>Xqq</td><td>-1.93 kg·m/rad</td></tr><tr><td>B</td><td>306N</td><td>Yrlrl</td><td>0.632 kg:m/rad²</td><td>Y</td><td>1.93 kg·m/rad</td><td>Xvr</td><td>35.5 kg/rad</td></tr><tr><td>L</td><td>0.611 m</td><td>Zwlwl</td><td>-1310 kg/m</td><td>Zw</td><td>-35.5 kg</td><td>Xrr</td><td>-1.93 kg:m/rad</td></tr><tr><td>xg</td><td>0m</td><td>Zql</td><td>-0.632 kg·m/rad²</td><td>Z</td><td>-1.93 kg:m/rad</td><td>Yur</td><td>5.22 kg/rad</td></tr><tr><td>yg</td><td>0m</td><td>Mwlwl</td><td>3.18 kg</td><td>Mw</td><td>-1.93 kg·m</td><td>Yuv</td><td>-28.6 kg/m</td></tr><tr><td>Zg</td><td>0.0196 m</td><td>Mqlql</td><td>-188 kg·m2/rad2</td><td>Ma</td><td>-4.88 kg·m2/rad</td><td>Zuq</td><td> -5.22 kg/rad</td></tr><tr><td>xb</td><td>0m</td><td>Nvlvl</td><td>-3.18 kg</td><td>N</td><td>-4.88 kg·m2/rad</td><td>Zuw</td><td>-28.6 kg/m</td></tr><tr><td>yb</td><td>0m</td><td>Nrlrl</td><td>-94 kg·m2/rad²</td><td>ND</td><td>1.93 kg·m</td><td>Muq</td><td>-2 kg·m/rad</td></tr><tr><td>Zb</td><td>0m</td><td>Nur</td><td>-2 kg·m/rad</td><td>Nuv</td><td>-24 kg</td><td>Muw</td><td>24kg</td></tr><tr><td>ly</td><td>3.45 kg·m²</td><td>1zz</td><td>3.45 kg·m²</td><td></td><td></td><td></td><td></td></tr></table>

# REFERENCES

[1] C. Cheng, Q. Sha, B. He, and G. Li, “Path planning and obstacle avoidance for auv: A review,” Ocean Engineering, vol. 235, p. 109355, 2021.   
[2] L. Hong, R. Fang, X. Cai, and X. Wang, “Numerical investigation on hydrodynamic performance of a portable auv,” Journal of Marine Science and Engineering, vol. 9, no. 8, p. 812, 2021.   
[3] F. Sagala and R. T. Bambang, “Development of sea glider autonomous underwater vehicle platform for marine exploration and monitoring,” 2011.   
[4] W. Kirkwood, “Development of the dorado mapping vehicle for multibeam, subbottom, and sidescan science missions,” Journal of Field Robotics, vol. 24, no. 6, pp. 487–495, 2007.   
[5] M. Carreras, J. Yuh, J. Batlle, and P. Ridao, “A behavior-based scheme using reinforcement learning for autonomous underwater vehicles,” IEEE Journal of Oceanic Engineering, vol. 30, no. 2, pp. 416–427, 2005.   
[6] R. Cui, C. Yang, Y. Li, and S. Sharma, “Neural network based reinforcement learning control of autonomous underwater vehicles with control input saturation,” in 2014 UKACC International Conference on Control (CONTROL). IEEE, 2014, pp. 50–55.   
[7] R. Cui, C. Yang, Y. Li, and S. Sharma, “Adaptive neural network control of auvs with control input nonlinearities using reinforcement learning,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 47, no. 6, pp. 1019–1029, 2017.   
[8] R. Yu, Z. Shi, C. Huang, T. Li, and Q. Ma, “Deep reinforcement learning based optimal trajectory tracking control of autonomous underwater vehicle,” in 2017 36th Chinese control conference (CCC). IEEE, 2017, pp. 4958–4965..   
[9] Y. Sun, C. Zhang, G. Zhang, H. Xu, and X. Ran, “Three-dimensional path tracking control of autonomous underwater vehicle based on deep reinforcement learning,” Journal of Marine Science and Engineering, vol. 7, no. 12, p. 443, 2019.   
[10] C. Gaskett, D. Wettergreen, A. Zelinsky et al., “Reinforcement learning applied to the control of an autonomous underwater vehicle,” in Proceedings of the Australian conference on robotics and automation (AuCRA99), 1999.   
[11] H. Wu, S. Song, K. You, and C. Wu, “Depth control of model-free auvs via reinforcement learning,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 49, no. 12, pp. 2499–2510, 2018.   
[12] K. Duan, S. Fong, and C. P. Chen, “Reinforcement learning based model-free optimized trajectory tracking strategy design for an auv,” Neurocomputing, vol. 469, pp. 289–297, 2022.   
[13] Y. Wang, C. Tang, S. Wang, L. Cheng, R. Wang, M. Tan, and Z. Hou, “Target tracking control of a biomimetic underwater vehicle through deep reinforcement learning,” IEEE Transactions on Neural Networks and Learning Systems, vol. 33, no. 8, pp. 3741–3752, 2021.   
[14] T. I. Fossen, Handbook of marine craft hydrodynamics and motion control. John Wiley & Sons, 2011.
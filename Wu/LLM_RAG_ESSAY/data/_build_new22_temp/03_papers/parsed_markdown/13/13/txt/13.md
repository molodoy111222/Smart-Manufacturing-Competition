# Recovery Control of USV Based on DRL and LADRC under Environmental Disturbances

Zihao Li   
School of Naval Architecture and   
Ocean Engineering   
Huazhong University of Science   
and Technology   
Wuhan, China   
M202272189@hust.edu.cn   
Yuling Shi   
School of Naval Architecture and   
Ocean Engineering   
Huazhong University of Science   
and Technology   
Wuhan, China   
shiyuling2024@163.com   
Wenhao Xie   
School of Naval Architecture and   
Ocean Engineering   
Huazhong University of Science   
and Technology   
Wuhan, China   
778405764@qq.com   
Zhiqiang Cheng   
School of Naval Architecture and   
Ocean Engineering   
Huazhong University of Science   
and Technology   
Wuhan, China   
3079833706@qq.com   
Guoyuan Tang\*   
School of Naval Architecture and   
Ocean Engineering   
Huazhong University of Science   
and Technology   
Wuhan, China   
tgyuan@hust.edu.cn   
\*Corresponding author

Abstract—A novel control approach merging deep reinforcement learning (DRL) and linear active disturbance rejection control (LADRC) is proposed to improve the recovery success rate of underactuated unmanned surface vehicles (USVs) under environmental disturbances. Firstly, the USV’s three degree-of-freedom model and models of environmental disturbances are established. Aiming at recovery guidance for underactuated USVs, an improved line-of-sight (LOS) guidance law is adopted to calculate the desired heading angle and surge speed. Then, LADRC is used to stabilize the tracking errors of heading angle and surge speed, with the twin delayed deep deterministic policy gradient (TD3) algorithm adjusting its parameters in real time. Simulation results validate that the proposed approach is efficient in the recovery control of the USV and superior to conventional LADRC, even in the presence of complex environmental disturbances.

# Keywords—Underactuated unmanned surface vehicle, Recovery control, LOS guidance law, Linear active disturbance rejection control, Deep reinforcement learning

# I. INTRODUCTION

Due to the limitation of endurance, it is necessary to use a mother ship to launch and recover unmanned surface vehicles (USVs) during ocean exploration, combat, and other tasks. The majority of existing recovery technologies require manual assistance, leading to issues like low success rates and inefficiency under environmental disturbances. Therefore, it is urgent to conduct research on the autonomous recovery control of USVs, which is directly related to their future applications and development [1].

The recovery task requires the USV to track the moving mother ship. However, a USV without a side thruster is typically underactuated, making it difficult to control. The line-of-sight (LOS) guidance law was proposed to address the underactuated issue and has been widely used in tracking control of USV.

Huang proposes a novel LOS guidance law to solve the trajectory tracking problem of the underactuated USV [2]. Xia improves the LOS guidance law to provide trajectory tracking guidance for the underactuated AUV [3]. These publications demonstrate the effectiveness of LOS in addressing timeconstrained issues. For this reason, this paper applies an improved LOS guidance law to provide both the desired heading angle and surge speed during the recovery process.

To track the desired values obtained by LOS, the controller must be able to compensate for both external environmental disturbances and internal model uncertainties. However, existing methods face the following challenges: PID control is difficult to deal with nonlinear systems and external disturbances, fuzzy control relies on empirical data, and the chattering phenomenon in sliding mode control(SMC) limits its applications. Therefore, a method that can avoid the drawbacks above is required. Benefiting from model independence [4], active disturbance rejection control (ADRC) has been applied in engineering practice [5][6]. Furthermore, the linear ADRC (LADRC) simplifies the controller structure and maintains control accuracy[7]. Considering that actual model parameters are hard to measure, LADRC is used to regulate the heading angle and surge speed of USV in this study.

Environmental changes will degrade the performance of controllers when their parameters are fixed. To solve this problem, deep reinforcement learning (DRL) is introduced to adjust parameters. At present, many DRL algorithms have been proposed and used in practice, including deep deterministic policy gradient (DDPG), twin delayed DDPG (TD3), and asynchronous advantage actor-critic (A3C). Zheng realizes the trajectory tracking control of USV by adjusting the parameters of the LADRC controller with DDPG [8]. Zhang implements the DDPG-based target interception and obstacle avoidance control of USV [9]. These published papers demonstrate the effectiveness of DDPG in controlling USV. However, DDPG is prone to overestimating and oscillating, and TD3 can overcome those problems [10]. As a result, TD3 is used to adjust the realtime parameters of LADRC in this study.

The primary contributions of this study are outlined below.

• A novel model-free approach merging LOS, LADRC, and DRL is proposed to realize the recovery control of the underactuated USV. The heading angle and surge speed controllers are constructed using LADRC, which can compensate for the influence caused by external environmental disturbances and internal model uncertainties. TD3 is used to adjust the parameters of controllers in real time to maintain high control accuracy in varying environments.

The rest of this paper is organized as follows: The USV’s motion model and the recovery problem are defined in Section II. A detailed design of the recovery approach is introduced in Section III. Simulation results and analysis are shown in Section IV. Conclusions are presented in Section V.

# II. PROBLEM DESCRIPTION

# A. Modeling of USV

Ignoring heave, roll, and pitch motions, a three-degree-offreedom model of USV is established. As shown in Fig. 1, an earth-fixed frame $O _ { E } X _ { E } Y _ { E }$ and a body-fixed frame $O _ { B } X _ { B } Y _ { B }$ are introduced to describe the motion of USV.

![](images/f3ef7938d6fc25595809fffd9536869ac0f71025ec5c607a5861617d064566d7.jpg)  
Fig. 1. Schematic diagram of USV coordinates

The kinematic and dynamics equations of USV in the plane can be expressed as follows:

$$
\begin{array} { r l } & { \int \dot { \eta } = J \left( \eta \right) \nu } \\ & { \Biggl \{ \left( M _ { \scriptscriptstyle A } + M _ { \scriptscriptstyle R B } \right) \dot { \nu } + \left( C _ { \scriptscriptstyle A } \left( \nu \right) + C _ { \scriptscriptstyle R B } \left( \nu \right) \right) \nu + D \left( \nu \right) \nu = \tau + \tau _ { \scriptscriptstyle E } } \\ & { \qquad J \left( \eta \right) = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] } \end{array}
$$

where $\eta = [ x , y , \psi ] ^ { \mathrm { T } }$ is the position vector of USV in $O _ { E } X _ { E } Y _ { E }$ ; $\nu = [ u , \nu , r ] ^ { \mathrm { T } }$ is the velocity vector of USV in $O _ { B } X _ { B } Y _ { B } ; J ( \eta )$ is the rotation matrix from $O _ { E } X _ { E } Y _ { E }$ to $O _ { B } X _ { B } Y _ { B }$ .

Furthermore, $M _ { R B }$ is the rigid-body mass and inertia matrix; $M _ { A }$ is the hydrodynamic added mass matrix; $C _ { R B }$ is the rigidbody mass Coriolis and centripetal matrix; $C _ { A }$ is the added mass Coriolis and centripetal matrix; $D$ is the hydrodynamic damping matrix. All the matrices mentioned above can be found in [11]. $\tau$ is the control input vector, and the following equation represents the vector of forces and torque generated by two propellers.

$$
\tau = \left[ \begin{array} { c } { T _ { l } + T _ { r } } \\ { 0 } \\ { B _ { 0 } \left( T _ { l } - T _ { r } \right) / 2 } \end{array} \right]
$$

where $T = ( 1 - t ) ^ { 2 } \rho n ^ { 2 } \mathrm { D } _ { P } ^ { 4 } K _ { T } ( J _ { P } )$ is the thrust of the propeller; $B _ { 0 }$ is the distance between propellers.

$\tau _ { E }$ is the environmental disturbances vector, including the forces and torques caused by wind, waves, and currents. The specific modeling of environmental disturbances is established in the next subsection.

# B. Modeling of environmental disturbances

Three environment models are considered to illustrate the disturbances brought by wind, waves, and currents.

1) Wind Model

For a sailing USV, the wind disturbance vector can be expressed as [11]:

$$
\tau _ { w i n d } = \left[ \begin{array} { c } { { \rho _ { a } V _ { r w } ^ { 2 } A _ { F w } C _ { X } \left( \gamma _ { r w } \right) \mathord { \left/ { \vphantom { \rho _ { r w } ^ { 2 } A _ { F w } C _ { X } \left( \gamma _ { r w } \right) 2 } 2 } \right. \kern - delimiterspace } 2 } } \\ { { \rho _ { a } V _ { r w } ^ { 2 } A _ { L w } C _ { Y } \left( \gamma _ { r w } \right) \mathord { \left/ { \vphantom { \rho _ { r w } ^ { 2 } A _ { L w } C _ { Y } \left( \gamma _ { r w } \right) 2 } 2 } \right. \kern - delimiterspace } 2 } } \\ { { \rho _ { a } V _ { r w } ^ { 2 } A _ { F w } L _ { o a } C _ { N } \left( \gamma _ { r w } \right) \mathord { \left/ { \vphantom { \rho _ { r w } ^ { 2 } \left( \gamma _ { r w } \right) 2 } 2 } \right. \kern - delimiterspace } 2 } } \end{array} \right]
$$

where $\rho _ { a }$ is the air density; $V _ { m }$ is the relative wind speed; $A _ { F w }$ and $A _ { L w }$ are the frontal and lateral projected wind areas; $L _ { o a }$ is the overall length; $C _ { X } , C _ { Y }$ , and $C _ { N }$ are the nondimensional wind coefficients; $\gamma _ { r w }$ is the wind encounter angle.

# 2) Wave Model

The slow drift motion caused by second-order waves is considered, and the wave disturbance vector can be expressed as [12]:

$$
\tau _ { w a v e } = \left[ \begin{array} { c } { \rho L _ { o a } a ^ { 2 } \cos \chi C _ { X w } ( \lambda ) / 2 } \\ { \rho L _ { o a } a ^ { 2 } \sin \chi C _ { Y w } ( \lambda ) / 2 } \\ { \rho L _ { o a } ^ { 2 } a ^ { 2 } \sin \chi C _ { N w } ( \lambda ) / 2 } \end{array} \right]
$$

where $\rho$ is the seawater density; $a$ is the wave amplitude; $\chi$ is the wave encounter angle; $\lambda$ is the wavelength; $C _ { X w } , C _ { Y w } ,$ and $C _ { N w }$ are the nondimensional wave coefficients.

# 3) Current Model

The current disturbance vector can be calculated by replacing the generalized velocity vector in the hydrodynamic terms with relative velocity:

$$
\begin{array} { r l } & { M _ { R B } \dot { \nu } + C _ { R B } \left( \nu \right) \nu + M _ { A } \dot { \nu _ { r } } + C _ { A } \left( \nu _ { r } \right) \nu _ { r } + D \left( \nu _ { r } \right) \nu _ { r } } \\ & { = \tau + \tau _ { w i n d } + \tau _ { w a v e } } \end{array}
$$

where $\nu _ { r }$ is the relative current velocity vector.

# C. Formulation of Recovery Problem

The object of the paper is to recover the USV to the stationary or moving mother ship. As shown in Fig. 2, another body-fixed frame $O _ { D } X _ { D } Y _ { D }$ is established, whose origin point is set at the center of the stern ramp of the mother ship. Assuming that the mother ship can overcome the environmental disturbances and sail at a determined surge speed and sway speed, its motion model can be constructed as follows:

$$
\left\{ \begin{array} { l l } { x _ { d } = u _ { d } \cos \psi _ { d } - \nu _ { d } \sin \psi _ { d } } \\ { y _ { d } = u _ { d } \sin \psi _ { d } + \nu _ { d } \cos \psi _ { d } } \\ { \psi _ { d } = r _ { d } } \\ { \nu _ { d } = \left( - m _ { 1 1 } u _ { d } r _ { d } - d _ { 2 2 } \nu _ { d } \right) \big / m _ { 2 2 } } \end{array} \right.
$$

where $[ x _ { d } , y _ { d } , \psi _ { d } ] ^ { \mathrm { T } }$ is the position vector of the mother ship in the reference frame $O _ { E } X _ { E } Y _ { E }$ ; $[ u _ { d } , \nu _ { d } , r _ { d } ] ^ { \mathrm { T } }$ is the velocity vector of the mother ship in the reference frame $O _ { D } X _ { D } Y _ { D }$ . Correspondingly, the position errors between the USV and the mother ship in $O _ { D } X _ { D } Y _ { D }$ can be expressed as:

$$
{ \left[ \begin{array} { l } { x _ { e } } \\ { y _ { e } } \end{array} \right] } = { \left[ \begin{array} { l l } { \cos \left( \psi _ { d } \right) } & { \sin \left( \psi _ { d } \right) } \\ { - \sin \left( \psi _ { d } \right) } & { \cos \left( \psi _ { d } \right) } \end{array} \right] } { \left[ \begin{array} { l } { x - x _ { d } } \\ { y - y _ { d } } \end{array} \right] }
$$

During the recovery process, the USV must control its velocity based on real-time state information about itself and the mother ship, ensuring the position errors converge to 0 as quickly as possible [1]. Therefore, an appropriate guidance law must be designed to accomplish the recovery task in arbitrary initial states. In addition, the designed controller should be antidisturbance.

![](images/d4bc9329e50a7dd6e0e0b265745c3c657b9366aabcd4b9939fda0c378fe0e280.jpg)  
Fig. 2. Schematic diagram of position errors between USV and mother ship

# III. RECOVERY CONTROL FOR USV

Aiming to achieve effective recovery control of the underactuated USV, a novel approach merging improved LOS guidance law, LADRC, and DRL is proposed. The structure of the proposed recovery control system is illustrated in Fig. 3.

![](images/637f6f55467755a8d5f3622e1dbe6f9623462f8bf47795d4bb4acf60b46d2fd0.jpg)  
Fig. 3. The recovery control system of USV

# A. Improved LOS Guidance Law

Considering the underactuated character of USV, an improved LOS guidance law is given as:

$$
\left\{ \begin{array} { l } { \psi _ { p } = \psi _ { d } - \arctan \left( - y _ { e } / \Delta \right) - \beta } \\ { \qquad \quad } \\ { u _ { p } = \left( U _ { d } - k _ { x } x _ { e } \right) \cos \beta \left( \sqrt { y _ { e } ^ { 2 } + \Delta ^ { 2 } } \Big / \Delta \right) } \\ { \qquad \quad } \\ { \Delta = \Delta _ { \operatorname* { m i n } } + \left( \Delta _ { \operatorname* { m a x } } - \Delta _ { \operatorname* { m i n } } \right) e ^ { - k _ { \mathrm { a } } \left| y _ { e } \right| } } \end{array} \right.
$$

where $\psi _ { p }$ and $u _ { p }$ are the expected heading angle and the expected surge speed; $\psi _ { d }$ and $U _ { d }$ are the actual heading angle and resultant speed of the mother ship; $\beta = \arctan ( \nu / u )$ is the drift angle; $\Delta$ is the variable forward-looking distance; $k _ { x }$ and $k _ { \Delta }$ are positive constants.

Assumption 1. The heading angle and surge speed track the desired values precisely such that $\psi = \psi _ { p }$ and $u = u _ { p }$ .

Lemma 1. According to [1], the convergence of the position errors can be guaranteed if Assumption 1 is satisfied.

# B. Design of Linear Active Disturbance Rejection Controller

To meet assumption 1, appropriate controllers are designed in this subsection. Due to the USV's coupling characteristics, achieving simultaneous control of the heading angle and surge speed is also a significant challenge. As previously stated, LADRC can be used to estimate and compensate for both internal uncertainty and external disturbances. As a result, LADRC is used to regulate propeller speed to achieve the desired heading angle and surge speed, as specified in (9).

# 1) Heading angle controller

From (1) to (6), the relationship between the heading angle $\psi$ and the square difference of propeller speeds $n _ { l } ^ { 2 } - n _ { r } ^ { 2 }$ is as follows:

$$
\ddot { \psi } = f _ { \psi } \left( u , \nu , r \right) + a _ { \psi } \tau _ { E r } + b _ { \psi } \left( n _ { l } ^ { 2 } - n _ { r } ^ { 2 } \right)
$$

Let $y _ { 1 } = \psi - \psi _ { p }$ , the following system can be obtained:

$$
\ddot { y } _ { 1 } = b _ { \psi } \left( n _ { l } ^ { 2 } - n _ { r } ^ { 2 } \right) + \underbrace { \left( - \ddot { \psi } _ { p } + f _ { \psi } \left( u , \nu , r \right) + a _ { \psi } \tau _ { E r } \right) } _ { f _ { 1 } }
$$

where $f _ { 1 }$ can be regarded as the total disturbance, including internal uncertainty and external disturbance; $a _ { \psi }$ and $b _ { \psi }$ are model-related parameters.

Define the state variables as $x _ { 1 } = y _ { 1 }$ , $x _ { 2 } = { \dot { y } } _ { 1 }$ , and $x _ { 3 } = f _ { 1 }$ , the linear extended state observer (LESO) of the heading angle can be obtained as [13]:

$$
\left\{ \begin{array} { l } { \dot { \hat { x } } _ { 1 } = \hat { x } _ { 2 } + \alpha _ { 1 } \left( y _ { 1 } - \hat { x } _ { 1 } \right) } \\ { \dot { \hat { x } } _ { 2 } = \hat { x } _ { 3 } + \alpha _ { 2 } \left( y _ { 1 } - \hat { x } _ { 1 } \right) + \hat { b } _ { 1 } \left( n _ { l } ^ { 2 } - n _ { r } ^ { 2 } \right) } \\ { \dot { \hat { x } } _ { 3 } = \alpha _ { 3 } \left( y _ { 1 } - \hat { x } _ { 1 } \right) } \end{array} \right.
$$

where $\hat { x } _ { i } \left( i = 1 , 2 , 3 \right)$ are observer states; $\alpha _ { 1 } , \ \alpha _ { 2 }$ , and $\alpha _ { 3 }$ are observer gains, and their values directly affect the accuracy of observed states. Generally, taking $\alpha _ { 1 } = 3 \omega _ { 1 }$ $\alpha _ { 2 } = 3 \omega _ { 1 } ^ { 2 }$ and $\alpha _ { 3 } = \omega _ { 1 } ^ { 3 }$

The observed information can then be used to compensate for the total disturbance:

$$
n _ { l } ^ { 2 } - n _ { r } ^ { 2 } = \frac { - k _ { 1 } \left( \psi _ { d } - \hat { x } _ { 1 } \right) - k _ { 2 } \hat { x } _ { 2 } - \hat { x } _ { 3 } } { \hat { b } _ { \psi } }
$$

where $k _ { 1 } , k _ { 2 }$ , and $\omega _ { \mathrm { l } }$ are controller parameters to be adjusted.

2) Surge speed controller

Similar to (10), the relationship between the surge speed $u$ with the square sum of propeller speeds $n _ { l } ^ { 2 } + n _ { r } ^ { 2 }$ is as follows:

$$
\dot { u } = f _ { u } \left( u , \nu , r \right) + a _ { u } \tau _ { E u } + b _ { u } \left( n _ { l } ^ { 2 } + n _ { r } ^ { 2 } \right)
$$

Let $y _ { 2 } = u - u _ { p }$ , the following system can be obtained:

$$
\dot { y } _ { 2 } = b _ { u } \left( n _ { l } ^ { 2 } + n _ { r } ^ { 2 } \right) + \underbrace { \left( - \dot { u } _ { d } + f _ { u } \left( u , \nu , r \right) + a _ { u } \tau _ { E u } \right) } _ { f _ { 2 } }
$$

where $f _ { 2 }$ is the total disturbance; $a _ { u }$ and $b _ { u }$ are model-related parameters.

Define the state variables as $z _ { 1 } = y _ { 2 }$ and $z _ { 1 } = f _ { 2 }$ , the surge speed LESO can be obtained as:

$$
\left\{ \begin{array} { l } { { \dot { \hat { z } } } _ { 1 } = { \hat { z } } _ { 2 } + \beta _ { 1 } \left( y _ { 2 } - { \hat { z } } _ { 1 } \right) + { \hat { b } } _ { u } \left( n _ { l } ^ { 2 } + n _ { r } ^ { 2 } \right) } \\ { \qquad \quad { \dot { \hat { z } } } _ { 2 } = \beta _ { 2 } \left( y _ { 2 } - { \hat { z } } _ { 2 } \right) } \end{array} \right.
$$

where $\hat { z } _ { i } \left( i = 1 , 2 \right)$ are observer states; $\beta _ { 1 }$ and $\beta _ { 2 }$ are observer gains. Generally, taking $\beta _ { 1 } = 2 \omega _ { 2 }$ and $\dot { \beta } _ { 2 } = 2 \dot { \omega } _ { 2 } ^ { 2 }$

The observed information can then be used to compensate for the total disturbance:

$$
n _ { l } ^ { 2 } + n _ { r } ^ { 2 } = \frac { - k _ { 3 } \left( u _ { d } - \hat { z } _ { 1 } \right) - \hat { z } _ { 2 } } { \hat { b } _ { u } }
$$

where $k _ { 3 }$ and $\omega _ { 2 }$ are controller parameters to be adjusted.

After attaining the values of ${ \displaystyle n _ { l } ^ { 2 } - n _ { r } ^ { 2 } }$ and $n _ { l } ^ { 2 } + n _ { r } ^ { 2 }$ , the respective values of $n _ { l }$ and $n _ { r }$ can be calculated, thereby solving the aforementioned issue of achieving simultaneous control of the heading angle and surge speed.

Lemma 2. According to [13], the convergence of $y _ { 1 }$ and $y _ { 2 }$ can be guaranteed if suitable controller parameters are chosen.

# C. DRL-based Control Parameters Adjustment

As previously mentioned, environmental changes will degrade the performance of controllers when their parameters are fixed. Therefore, it is necessary to employ controllers with adaptive parameters to offer improved maneuverability and antidisturbance capability. Notably, DRL algorithms can make optimal decisions based on the system’s state [14]. When suitable training parameters are selected, DRL is capable of enhancing the performance of LADRC.

By introducing three mechanisms (twin Q-Networks, target policy smoothing, and delayed policy updates), TD3 overcomes the issues of overestimation and oscillation of DDPG. Therefore, the TD3 algorithm is used to adjust the LADRC controller parameters to reduce the total absolute errors in the recovery process.

DRL can be described by a Markov decision process $( S , A$ , $R _ { ☉ }$ ), with $S , A$ , and $R$ representing the state, action, and reward sets, respectively [15]. The detailed environment and agent settings are as follows:

1) state:

$$
S = \left\{ x _ { e } , \dot { x } _ { e } , y _ { e } , \dot { y } _ { e } \right\}
$$

where the position errors $x _ { e }$ and $y _ { e } ,$ , along with their derivatives are considered as the state of the DRL agent.

2) action:

$$
A = \left\{ k _ { 0 1 } , k _ { 0 2 } , k _ { 1 1 } , \omega _ { 0 1 } , \omega _ { 0 2 } \right\}
$$

where the LADRC controller parameters, namely $k _ { 1 } , k _ { 2 } , k _ { 3 }$ , $\omega _ { \mathrm { l } }$ and $\omega _ { 2 }$ , are considered as the action of the DRL agent. Furthermore, limits are made on controller parameters as follows:

$$
\begin{array} { c } { 5 < k _ { i } < 2 5 , i \in \left\{ 1 , 2 , 3 \right\} } \\ { 5 < \omega _ { i } < 1 5 , \omega \in \left\{ 1 , 2 \right\} } \end{array}
$$

3) reward:

$$
r = - w _ { 1 } \left| x _ { e } \right| - w _ { 2 } \left| y _ { e } \right| - w _ { 3 } \mathrm { s i g n } ( x _ { e } \left| x _ { e } \right| ) - w _ { 4 } \mathrm { s i g n } ( y _ { e } \left| y _ { e } \right| )
$$

where $w _ { i } , i \in \{ 1 , 2 , 3 , 4 \}$ are weight coefficients.

Deep neural networks play a crucial role in DRL algorithms. As shown in Fig. 4, the actor network accepts the state as input and outputs the action, and the critic network accepts the state and action as inputs and outputs the Q value [16].

![](images/923d8163bef006bcd6eb06d84d75edfd389c810320a4001c3bc9d527a272ca97.jpg)  
Fig. 4. Structure of actor and critic networks

# IV. SIMULATION AND ANALYSIS

To verify the effectiveness of the proposed recovery control method, various simulations are carried out. The parameters of the USV model can be found in [17], and the parameters of the mother ship model can be found in [18]. The TD3-LADRC system has been trained for 1000 episodes and the accumulated reward curve is shown in Fig. 5.

The performance of TD3-LADRC is compared with that of LADRC using fixed parameters of $k _ { 1 } { = } 2 4$ , $k _ { 2 } { = } 8$ , $k _ { 3 } = 2 0$ , $\omega _ { 1 } = 1 2$ , and $\omega _ { 2 } { = } 1 2$ . The other parameters used are listed in TABLE I.

![](images/93024619a6085104093f346a9168c6a8b4bb524cd574631adeb1674b722cdb93.jpg)  
Fig. 5. Accumulated reward of the recovery mission

TABLE I. CONTROL PARAMETERS AND WEIGHT COEFFICIENTS  

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Values</td><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>kx</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>bu</td><td rowspan=1 colspan=1>2.5×10-4</td></tr><tr><td rowspan=1 colspan=1>k</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>W1</td><td rowspan=1 colspan=1>0.5</td></tr><tr><td rowspan=1 colspan=1>△max</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>W2</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>△min</td><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>W3</td><td rowspan=1 colspan=1>0.25</td></tr><tr><td rowspan=1 colspan=1>b</td><td rowspan=1 colspan=1>2.5×10-4</td><td rowspan=1 colspan=1>W4</td><td rowspan=1 colspan=1>0.25</td></tr></table>

# A. Simulation Case 1

In this case, the surge and sway speed of the mother ship are defined as follows:

$$
\begin{array} { l } { \left\{ u _ { d } = 1 . 2 \right. } \\ { \left. \left[ r _ { d } = 0 . 0 6 \right. \right. } \end{array}
$$

The initial position of the USV is $[ - 2 0 \mathrm { m } , - 3 0 \mathrm { m } , 3 0 ^ { \circ } ] ^ { \mathrm { T } } .$ , while the initial position of the mother ship is $[ 0 \mathrm { m } , 0 \mathrm { m } , 0 ^ { \circ } ] ^ { \mathrm { T } }$ ; The environmental conditions are set as follows: the wind speed is $6 { + } 2 \mathrm { s i n } ( 0 . 2 \mathrm { t } ) \mathrm { m } / \mathrm { s }$ , with a wind angle of $1 8 0 ^ { \circ }$ ; the wavelength is $0 . 3 \substack { + 0 . 1 \sin ( 0 . 0 5 \mathrm { t } - 4 5 ^ { \circ } ) \mathrm { m } }$ , with a wave angle of $1 5 0 ^ { \circ }$ ; the current speed is $0 . 2 \substack { + 0 . 1 \sin ( 0 . 1 1 + 4 5 ^ { \circ } ) } \mathrm { m / s }$ , with a current angle of $4 0 ^ { \circ }$ . The simulation results are obtained as follows:

![](images/f1b2b7985e019af8713b5e82cfca22a6dd65a376785c6321014cd82babadc51b.jpg)  
Fig. 6. Motion trajectories of USV under different control methods

![](images/7eea3c945a7cddfbf4bb29a6c3111d4bbf3ce9d499156a3feea8da668b9b65db.jpg)  
Fig. 7. Time responses of TD3-LADRC parameters

![](images/1033a0024468ae6dc0909cb8657927781af542f312bd476e9552f7ae007e4106.jpg)  
Fig. 8. Time responses of propellers speed

As illustrated in Fig. 6, the proposed TD3-LADRC approach precisely realizes recovery control. It can be seen in Fig. 7 that the DRL agent is capable of adjusting the parameters of the LADRC controller in real time. In comparison with [8], the controller parameters change more smoothly, avoiding the rapid fluctuations in the controller’s outputs. As listed in TABLE II. TD3-LADRC significantly reduces the tracking errors compared to LADRC and ADRC, except for the heading error. TD3-LADRC also achieves control accuracy comparable to that of the SMC. The increase in heading error is attributed to the fact that TD3-LADRC outputs higher propeller speed to reduce the total errors, resulting in decreased steering torque in the initial acceleration stage.

TABLE II. TOTAL ABSOLUTE TRACKING ERRORS   

<table><tr><td rowspan=1 colspan=1>Errors</td><td rowspan=1 colspan=1>TD3-LADRC</td><td rowspan=1 colspan=1>LADRC</td><td rowspan=1 colspan=1>ADRC</td><td rowspan=1 colspan=1>SMC</td></tr><tr><td rowspan=1 colspan=1>xe</td><td rowspan=1 colspan=1>1.23×104</td><td rowspan=1 colspan=1>1.47×104</td><td rowspan=1 colspan=1>1.35×104</td><td rowspan=1 colspan=1>1.04×104</td></tr><tr><td rowspan=1 colspan=1>ye</td><td rowspan=1 colspan=1>4.09×103</td><td rowspan=1 colspan=1>4.87×103</td><td rowspan=1 colspan=1>4.64×103</td><td rowspan=1 colspan=1>4.20×103</td></tr><tr><td rowspan=1 colspan=1>Ye</td><td rowspan=1 colspan=1>1.52×10²</td><td rowspan=1 colspan=1>1.62×10²</td><td rowspan=1 colspan=1>2.19×10²</td><td rowspan=1 colspan=1>1.91×10²</td></tr><tr><td rowspan=1 colspan=1>ue</td><td rowspan=1 colspan=1>1.93×102</td><td rowspan=1 colspan=1>1.61×10²</td><td rowspan=1 colspan=1>1.74×10²</td><td rowspan=1 colspan=1>1.79×10²</td></tr></table>

# B. Simulation Case 2

In this case, the surge and sway speed of the mother ship are defined as follows:

$$
\left\{ { \begin{array} { l } { u _ { d } = 1 . 4 } \\ { r _ { d } = 0 . 0 8 \cos ( \pi t / 3 0 ) } \end{array} } \right.
$$

The initial position of the USV is $[ - 3 0 \mathrm { m } , 2 0 \mathrm { m } , 0 ^ { \circ } ] ^ { \mathrm { T } } ,$ while the initial position of the mother ship is $[ 0 \mathrm { m } , 0 \mathrm { m } , 0 ^ { \circ } ] ^ { \mathrm { T } }$ ; The environment conditions are changed as follows: the wind speed is $6 { + } 2 \mathrm { s i n } ( 0 . 2 \mathrm { t } ) \mathrm { m } / \mathrm { s }$ , with a wind angle of $- 1 3 5 ^ { \circ }$ ; the wavelength is $0 . 3 \substack { + 0 . 1 \sin ( 0 . 0 5 \mathrm { t } + 4 5 ^ { \circ } ) \mathrm { m } }$ , with a wave angle of $- 1 5 0 ^ { \circ }$ °; the current speed is $0 . 2 \substack { + 0 . 1 \sin ( 0 . 1 \mathrm { t } - 4 5 ^ { \circ } ) \mathrm { m / s } }$ , with a current angle of $- 3 0 ^ { \circ }$ °.

Although the simulation settings change significantly, TD3- LADRC is also capable of adjusting parameters based on tracking errors, demonstrating its adaptability to different conditions. As illustrated in Fig. 9, TD3-LADRC maintains better control precision compared to LADRC and ADRC.

Different from SMC, TD3-LADRC requires only a rough estimate of model-related parameters $b _ { \psi }$ and $b _ { u }$ .

![](images/e6ef30e66dfe196d0f0dfc7a14e5e372a4bb83b1d96e10b4cd2aa5185b5cce0b.jpg)  
Fig. 9. Motion trajectories of USV under different control methods

![](images/0109f311ed886dca3d1e344bd77ef1128beeb408342b3f5e9be05a69ca26c86e.jpg)  
Fig. 10. Time responses of TD3-LADRC parameters

![](images/ca3d39cb5d69117373909c9acd0b004ce05283baebf7ae202f89cfdd7becee42.jpg)  
Fig. 11. Time responses of propellers speed

TABLE III. TOTAL ABSOLUTE TRACKING ERRORS   

<table><tr><td rowspan=1 colspan=1>Errors</td><td rowspan=1 colspan=1>TD3-LADRC</td><td rowspan=1 colspan=1>LADRC</td><td rowspan=1 colspan=1>ADRC</td><td rowspan=1 colspan=1>SMC</td></tr><tr><td rowspan=1 colspan=1>xe</td><td rowspan=1 colspan=1>9.76×10</td><td rowspan=1 colspan=1>1.30×104</td><td rowspan=1 colspan=1>1.14×104</td><td rowspan=1 colspan=1>8.57×103</td></tr><tr><td rowspan=1 colspan=1>ye</td><td rowspan=1 colspan=1>7.04×103</td><td rowspan=1 colspan=1>7.49×104</td><td rowspan=1 colspan=1>7.18×103</td><td rowspan=1 colspan=1>7.23×103</td></tr><tr><td rowspan=1 colspan=1>Ye</td><td rowspan=1 colspan=1>1.69×10²</td><td rowspan=1 colspan=1>1.42×10²</td><td rowspan=1 colspan=1>2.17×10²</td><td rowspan=1 colspan=1>1.89×10²</td></tr><tr><td rowspan=1 colspan=1>ue</td><td rowspan=1 colspan=1>2.43×10²</td><td rowspan=1 colspan=1>1.44×10²</td><td rowspan=1 colspan=1>2.33×10²</td><td rowspan=1 colspan=1>1.94×10²</td></tr></table>

# V. CONCLUSIONS

Combined with LOS, DRL, and LADRC, a novel control approach is proposed in this paper, improving the recovery success rate of underactuated USVs under environmental disturbances. An improved LOS guidance law is adopted to solve the underactuated issue, and LADRC is used to track the desired values obtained by LOS. Aiming at the varying environments, TD3 is employed to adjust the parameters of LADRC in real time. Simulation results demonstrate the effectiveness of the proposed approach, and the TD3-LADRC approach performs better than the conventional LADRC with fixed parameters in complex environments. Future practical trials will be conducted to confirm the recovery control method's reliability further.

# REFERENCES

[1] W. Yu, J. Wang, G. Tang, M. Li, and Y. Qiao. Dual-attention-based optical terminal guidance for the recovery of unmanned surface vehicles. Ocean Engineering, 2021, 239.   
[2] H. Huang, M. Gong, Y. Zhuang, S. Sharma, and D. Xu. A new guidance law for trajectory tracking of an underactuated unmanned surface vehicle with parameter perturbations. Ocean Engineering, 2019, 175217-222.   
[3] Y. Xia, K. Xu, Y. Li, G. Xu, and X. Xiang. Improved line-of-sight trajectory tracking control of under-actuated AUV subjects to ocean currents and input saturation. Ocean Engineering, 2019, 17414-30.   
[4] J. Han. From PID to Active Disturbance Rejection Control. IEEE Transactions on Industrial Electronics, 2009, 56(3): 900-906.   
[5] H. Zhang, X. Zhang, R. Bu. Active disturbance rejection control of ship course keeping based on nonlinear feedback and ZOH component. Ocean Engineering, 2021, 233.   
[6] C. Liu, X. Xiang, L. Yang, J. Li, and S. Yang. A hierarchical disturbance rejection depth tracking control of underactuated AUV with experimental verification. Ocean Engineering, 2022, 264.   
[7] C. Sun, M. Liu, C. Liu, X. Feng, and H. Wu. An Industrial Quadrotor UAV Control Method Based on Fuzzy Adaptive Linear Active Disturbance Rejection Control. Electronics, 2021, 10(4): 376-376.   
[8] Y. Zheng, J. Tao, J. Hartikainen, et al. DDPG based LADRC trajectory tracking control for underactuated unmanned ship under environmental disturbances. Ocean Engineering, 2023, 271.   
[9] C. Zhang, P. Cheng, B. Lin, W. Zhang, and W. Xie. DRL-based target interception strategy design for an underactuated USV without obstacle collision. Ocean Engineering, 2023, 280.   
[10] S. Fujimoto, H. Hoof, D. Meger. Addressing function approximation error in actor-critic methods. International conference on machine learning. PMLR, 2018: 1587-1596.   
[11] T. I. Fossen. HOW TO INCORPORATE WIND, WAVES AND OCEAN CURRENTS IN THE MARINE CRAFT EQUATIONS OF MOTION. IFAC Proceedings Volumes, 2012, 45(27): 126-131.   
[12] Q. Shan, X. Wang, T. Li, et al. Finite-time control for USV path tracking under input saturation with random disturbances. Applied Ocean Research, 2023, 138.   
[13] Z. Pu, R. Yuan, J. Yi, and X. Tan. A Class of Adaptive Extended State Observers for Nonlinear Disturbed System. IEEE Transactions on Industrial Electronics, 2015, 62(9): 5858-5869.   
[14] V. N. T. Thanh, T. N. Manh, et al. Autonomous Navigation for Omnidirectional Robot Based on Deep Reinforcement Learning. IJMERR, 2020, 9(8).   
[15] D. Lee, D. Cha. Path Optimization of a Single Surveillance Drone Based on Reinforcement Learning. IJMERR, 2020, 9(12).   
[16] K. Yeom. Deep Reinforcement Learning Based Autonomous Driving with Collision Free for Mobile Robots. IJMERR, 2022, 11(5): 338-344.   
[17] Z. Zhang, J. Ren. Non-parametric dynamics modeling for unmanned surface vehicle using spectral metric multi-output Gaussian processes learning. Ocean Engineering, 2024, 292.   
[18] J. Li, Y. Fan, J. Liu. Adaptive NN formation tracking control for the multiple underactuated USVs with prescribed performance and input saturations. Ocean Engineering, 2023, 290.
# Fixed Time Disturbance Observer-Based Trajectory Tracking Control of Unmanned Surface Vessel

Jiaxian Liu, Yunsheng Fan\*, Dongdong Mu, Yongsheng Zhao College of Marine Electrical Engineering, Dalian Maritime Unversity, Danlian 116026, P. R. China E-mail: yunsheng@dlmu.edu.cn

Abstract: The high-precision tracking control problem of unmanned surface vehicle with model parameter uncertainty and unknown ocean disturbance is considered. A dynamic surface sliding mode control method for ship trajectory tracking based on fixed time is proposed. Firstly, the model parameter uncertainties and unknown ocean disturbances are regarded as composite disturbances, and a disturbance observer is designed to accurately estimate the disturbances in a fixed time. Secondly, the dynamic surface control technology is used to avoid direct derivation of the desired speed, which simplifies the calculation process. Furthermore, the hyperbolic tangent reaching law is constructed, which effectively weakens the output chattering of the controller. By selecting the appropriate Lyapunov function, it is proved that the control law can ensure that all the error signals of the control closed-loop system are uniformly ultimately bounded. Finally, The ’LanXin’ USV experimental model is used for simulation research, and the results prove the effectiveness of the proposed control scheme.

Key Words: USV, trajectory tracking, disturbance observer, fixed time control, dynamic surface

# 1 Introduction

In recent years, the problem of motion control of underactuated systems has been a research hotspot [1] . Most of the ships currently sailing at sea (only equipped with propeller main propeller and rudder device for propulsion and steering) are typical underactuated systems. With the implementation of the national marine strategy, the unmanned surface vehicle (USV, unmanned surface vehicle) has played an important role in marine engineering such as deep sea exploration, water quality monitoring, and underwater topographic survey. However, the theoretical challenges of trajectory tracking technology and the growth of emerging application requirements at sea have made relevant personnel pay great attention to the research of ship trajectory control [2] .

Due to the highly nonlinear and cross-coupled dynamics of USV, uncertain model parameters and unpredictable complex environment, it brings great challenges to USV trajectory tracking control. In order to realize the autonomous operation capability of the unmanned ship under various sea conditions, it is necessary to further improve the antiinterference ability of the controller. Wang et al. used the robustness of ADRC to reduce the influence of parameter perturbation, and carried out simulation verification under parameter perturbation. [3] Borhaug et al used the RBF neural network to reconstruct the disturbance term in the model, making it include the perturbation of the model parameters, and estimated it by designing the control law[4] . Liu Aiming at the path tracking control problem with uncertain ship model parameters, the neural network algorithm is used to approach the unknown part of the model, and the parameter adaptive law is designed to control the external constant value disturbance or slow time-varying disturbance[5] . B.S.Park et al introduced the neural network into the observer to estimate uncertainty and speed, and proposed an adaptive output feedback saturation controller to realize the trajectory tracking control of underactuated ships under input saturation[6] . Liao et al introduced dynamic surface control (dynamic surface control, DSC) technology to design trajectory tracking control law, in which DSC technology is used to eliminate the derivation of virtual control law in the process of backstepping controller design. The ”differential explosion” problem[7] . Wang et al combined the dynamic surface design method with adaptive neural control, and proposed a dynamic surface neural network automatic neural network for the unknown nonlinear strict feedback triangular single-input single-output (Single-input single-output) system. Adapt to the control method[8].

In USV trajectory tracking control, the system convergence speed is an important performance index, which reflects the response characteristics of the tracking system. At present, many researches are carried out in the field of asymptotic stability. If fixed-time control technology can be added to it, it will be a direction in this field. Fixed time control can ensure that the system is stable within a fixed time, At the same time, it has faster convergence speed and higher steady-state accuracy. In recent years, it has gradually become a research hotspot in the field of USV control[9] . Wu et al used a fixed time integral sliding mode disturbance observer for disturbance processing in a nonlinear multi-agent system, which greatly enhanced the stability of the system and was not affected by the initial value of the system state Influence[10] . Zhang et al combines a fixed-time state observer with a non-singular terminal SMC to realize fixedtime tracking control of USV under unknown velocity and complex disturbances[11] . Cui et al proposed a fixed-time control scheme based on integral SMC and a fixed-time unknown observer to realize USV fixed-time control with unknown model parameters[12] . Compared with the existing USV tracking control scheme, the main innovations of this paper are as follows : ( 1 ) The model parameter uncertainty and ocean wind, wave and current disturbance are regarded as lumped uncertainties. Based on the fixed time theory, a new disturbance observer is designed to estimate the lumped uncertainties efficiently and accurately. The observer not only guarantees that the observation error is zero, but also ensures that the observation error converges within a fixed time. And independent of the initial observation error. ( 2 ) The sliding mode reaching law based on hyperbolic tangent is constructed, which improves the convergence speed of the expected velocity error and effectively weakens the chattering problem of the controller to achieve smooth control input. In addition, in the controller design process, the dynamic surface control technology is used to avoid the complex derivation problem in formula derivation, which makes the controller design easy to implement in engineering.

The structure of this chapter is as follows $:$ Section 1 gives the introduction ; Section 2 gives the problem description and speed error ; Section 3 gives the controller design and stability proof ; Section 4 is MATLAB numerical simulation ; Finally, the full text is summarized in section 5.

# 2 Problem Formulation

# 2.1 Key Lemma

Lemma $\mathbf { 1 } ^ { [ 1 4 ] }$ If the positive definite function $V ( t , x )$ satisfies $\dot { V } = - a V + b$ , Where $0 \leq a < \infty , 0 < b < \infty , a$ and $b$ are both bounded constants, then

$$
V ( t , x ) \leq ( V ( t _ { 0 } ) - \frac { b } { a } ) e ^ { - a ( t - t _ { 0 } ) } + \frac { b } { a }
$$

According to the Lyapunov stability theory, all the state variables in the closed-loop system $V ( t , x )$ are consistent and ultimately bounded, And when $t \to \infty$ , $\begin{array} { r } { V ( t ) \to \frac { b } { a } } \end{array}$

Lemma $\pmb { 2 } ^ { [ 1 5 ] }$ Consider the following scalar system:

$$
\dot { x } = - \beta _ { 1 } x ^ { a _ { 1 } / a _ { 2 } } - \beta _ { 2 } x ^ { b _ { 1 } / b _ { 2 } } , x ( 0 ) = x _ { 0 }
$$

In the formula, $\beta _ { 1 } , \beta _ { 2 } > 0 ; a _ { 1 } , a _ { 2 } , b _ { 1 } , b _ { 2 }$ are all positive odd numbers, and satisfy $a _ { 1 } > a _ { 2 } , b _ { 1 } < b _ { 2 }$ . Then the system (2) converges in a fixed time, and the convergence time is not affected by the initial state of the system, and its convergence time T satisfies:

$$
T < = T _ { m a x } ( x _ { 0 } ) = \frac { 1 } { \beta _ { 1 } } \cdot \frac { a _ { 2 } } { a _ { 1 } - a _ { 2 } } + \frac { 1 } { \beta _ { 2 } } \cdot \frac { b _ { 2 } } { b _ { 2 } - b _ { 1 } }
$$

Lemma $\mathbf { 3 } ^ { [ 1 6 ] }$ If there is a continuous radially bounded function $V : R ^ { n } \to R _ { + } \cup \{ 0 \}$ , This function satisfies:

2) For any $x ( t )$ , the inequality $\dot { V } ( x ) ~ \leq ~ - \lambda _ { 1 } V ^ { c _ { 1 } } ( x ) ~ -$ $\lambda _ { 2 } V ^ { c _ { 2 } } ( x )$ are all established, $\lambda _ { 1 } , \lambda _ { 2 } , c _ { 1 } , c _ { 2 }$ are all positive numbers and $0 < c _ { 1 } < 1 , c _ { 2 } > 1$ , Then the system converges in a fixed time, and its convergence time $\mathrm { T }$ satisfies:

$$
T < = T _ { m a x } = \frac { 1 } { \lambda _ { 1 } ( 1 - c _ { 1 } ) } + \frac { 1 } { \lambda _ { 2 } ( c _ { 2 } - 1 ) }
$$

# 2.2 Mathematical Model of USV

The motion of USV on the earth level is shown in figure 1. First, the inertial coordinate system and the attached body coordinate system are defined. Among them, $O _ { e } X _ { e } Y _ { e } Z _ { e }$ is the inertial coordinate system, $o _ { b } x _ { b } y _ { b } z _ { b }$ is the attached body coordinate system . The origin $O _ { e }$ of the inertial coordinate system is a fixed point on the horizontal surface of the earth, where the $O _ { e } X _ { e }$ axis points to the true north, and the $O _ { e } Y _ { e }$ axis points to the positive In the east direction, the $O _ { e } Z _ { e }$ axis points to the center of the earth. The far point $o _ { b }$ of the attached body coordinate system is usually selected as the geometric center point of the USV structure, the $o _ { b } x _ { b }$ axis points to the front of the USV, the $o _ { b } y _ { b }$ axis points to the right of the USV, and the $O _ { b } z _ { b }$ axis points directly to the bottom of the USV.

The heave, roll and pitch motions are ignored, and only the longitudinal, lateral and yaw motions of the USV are considered. The USV 3 degree-of-freedom(DOF) kinematic equation is as follows:

$$
\left\{ \begin{array} { l l } { \dot { x } = u \cos \psi - \nu \sin \psi } \\ { \dot { y } = u \sin \psi + \nu \cos \psi } \\ { \dot { \psi } = r } \end{array} \right.
$$

where $( x , y , \psi )$ are the abscissa, ordinate and heading of the USV in the inertial coordinate system, $( u , v , r )$ represents the longitudinal, lateral and yaw velocities of the USV in the attachment coordinate system.

Considering the USV has modeling errors, parameter disturbances and external wind, wave and current disturbances, the 3-DOF dynamic equation of the USV is as follows:

$$
\left\{ \begin{array} { l } { { \dot { u } = \displaystyle \frac { m _ { 2 2 } } { m _ { 1 1 } } v r - \displaystyle \frac { d _ { 1 1 } } { m _ { 1 1 } } u + \displaystyle \frac { \tau _ { u } + \tau _ { w u } + \Delta u } { m _ { 1 1 } } } } \\ { { \dot { v } = - \displaystyle \frac { m _ { 1 1 } } { m _ { 2 2 } } u r - \displaystyle \frac { d _ { 2 2 } } { m _ { 2 2 } } v + \displaystyle \frac { \tau _ { w v } + \Delta v } { m _ { 2 2 } } } } \\ { { \dot { r } = \displaystyle \frac { m _ { 1 1 } - m _ { 2 2 } } { m _ { 3 3 } } u v - \displaystyle \frac { d _ { 3 3 } } { m _ { 3 3 } } r + \displaystyle \frac { \tau _ { r } + \tau _ { w r } + \Delta r } { m _ { 3 3 } } } } \end{array} \right.
$$

where $\tau _ { u }$ and $\tau _ { r }$ are the longitudinal and steering moments of the USV; $m _ { 1 1 }$ , $m _ { 2 2 }$ , $m _ { 3 3 }$ are the inertia components composed of USV inertia and hydrodynamic additional inertia; $d _ { 1 1 } , d _ { 2 2 } , d _ { 3 3 }$ are the hydrodynamic damping coefficients of USV; $( \Delta u , \Delta v , \Delta r )$ and $( \tau _ { w u } , \tau _ { w v } , \tau _ { w r } )$ are ship model errors and external environmental disturbances caused by wind, wave and current acting on the hull in the direction of $u , v , r$ .

![](images/5982544fbc12b38d6577714412428356873f81f58cbc925e41f198de15ab6bce.jpg)  
Fig. 1: USV coordinate system

# 2.3 Tracking Dynamic Error

Before explaining the trajectory tracking control problem studied in this paper, combined with the USV kinematics model (3) and dynamics model (4), the tracking position error is defined as follows:

$$
\begin{array} { r } { x _ { e } = x - x _ { d } } \\ { y _ { e } = y - y _ { d } } \end{array}
$$

In the formula, $x _ { d }$ and $y _ { d }$ are the expected position coordinates. By deriving the formula ( 5 ) and using the formula ( 3 ), the following dynamic tracking position error can be obtained :

$$
\left[ \dot { x } _ { e } \right] = \left[ \cos \psi \right. \left. - \sin \psi \right] \left[ u \right] - \left[ \dot { x } _ { d } \right]
$$

Similarly, define the tracking speed error as:

$$
\begin{array} { r } { e _ { u } = u - u _ { d } } \\ { e _ { v } = v - v _ { d } } \end{array}
$$

In the formula, $u _ { d }$ and $v _ { d }$ are the expected longitudinal and lateral speeds of the ship, by deriving the formula (7), and then using the formula (4), the following formula can be obtained:

$$
\begin{array} { l } { { \dot { e } _ { u } = \frac { m _ { 2 2 } } { m _ { 1 1 } } v r - \frac { { d _ { 1 1 } } } { m _ { 1 1 } } u + \frac { \tau _ { u } + \tau _ { w u } + \Delta u } { m _ { 1 1 } } - \dot { u } _ { d } } } \\ { { \dot { e } _ { v } = - \frac { m _ { 1 1 } } { m _ { 2 2 } } u r - \frac { { d _ { 2 2 } } } { m _ { 2 2 } } v + \frac { \tau _ { w v } + \Delta v } { m _ { 2 2 } } - \dot { v } _ { d } } } \end{array}
$$

The control target of this paper: for the underactuated ship mathematical model (3) and (4), Considering the uncertain part of the ship model, the saturation of the propeller of the ship and complex disturbances such as external wind, wave and current, the design trajectory tracking control laws $\tau _ { u }$ and $\tau _ { r }$ , The position of the USV can keep up with the desired time-varying trajectory within a fixed time.

# 3 Controller Design

The controller proposed in this section is designed to solve the trajectory tracking problem of underactuated USVs. The controller design process is mainly divided into two stages. The first stage deals with the desired linear longitudinal and lateral velocities (i.e. $u _ { d }$ and $v _ { d . }$ ) at the kinematic level, In the second stage, control laws are designed for $\tau _ { u }$ and $\tau _ { r }$ to ensure that the velocity of the USV converges to the desired velocity of the first stage within a fixed time.

# 3.1 Design of a Fixed-time Lumped Disturbance Observer

In order to facilitate the design of the observer, the USV mathematical model can be expressed in the following form:

$$
\left\{ \begin{array} { l l } { \dot { \eta } = R ( \psi ) \nu } \\ { \dot { \nu } = M ^ { - 1 } \left( \tau - C ( \nu ) \nu - D ( \nu ) \nu + \Lambda \right) } \end{array} \right.
$$

In the formula, $\Lambda = M R ^ { T } \delta$ , $\boldsymbol { \delta } = [ \delta _ { u } , \delta _ { v } , \delta _ { r } ] ^ { T }$ represents the lumped uncertainty item of USV caused by internal model uncertainty and external unknown disturbance. Among them, $R ( \psi )$ is the rotation matrix; $M = M ^ { T } > 0$ represents the inertia matrix, which is the superposition of the rigid body inertia matrix of the unmanned ship and the attached body inertia matrix; $C ( \nu ) = - C ( \nu ) ^ { T }$ represents the Coriolis force matrix, which contains hydrodynamic derivative parameters obtained from sea trials; $D ( \nu )$ is the damping matrix, which is composed of linear and nonlinear damping effects on the UAV. The matrix is specifically expressed as follows:

$$
\begin{array} { r } { R ( \psi ) = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] , M = \left[ \begin{array} { c c c } { m _ { 1 1 } } & { 0 } & { 0 } \\ { 0 } & { m _ { 2 2 } } & { m _ { 2 3 } } \\ { 0 } & { m _ { 3 2 } } & { m _ { 3 3 } } \end{array} \right] } \end{array}
$$

$$
C ( \nu ) = \left[ \begin{array} { c c c } { { 0 } } & { { 0 } } & { { c _ { 1 3 } ( \nu ) } } \\ { { 0 } } & { { 0 } } & { { c _ { 2 3 } ( \nu ) } } \\ { { - c _ { 1 3 } ( \nu ) } } & { { - c _ { 2 3 } ( \nu ) } } & { { 0 } } \end{array} \right]
$$

$$
D ( \nu ) = \left[ \begin{array} { c c c } { { d _ { 1 1 } ( \nu ) } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { d _ { 2 2 } ( \nu ) } } & { { d _ { 2 3 } ( \nu ) } } \\ { { 0 } } & { { - d _ { 2 3 } ( \nu ) } } & { { - d _ { 3 3 } ( \nu ) } } \end{array} \right]
$$

Assumption 1 In the ship trajectory tracking control system, Assuming that there is a lumped uncertain term $\Lambda$ in the system, And satisfy continuous differentiable and bounded, $\| \Lambda \| \leq \Gamma$ , $\Gamma$ is a normal number.

Introduce auxiliary variables $\Theta = v - \varrho$ , where

$$
\begin{array} { r } { \dot { \varrho } = M ^ { - 1 } \left\{ \mu _ { 1 } \Theta + \mu _ { 2 } s i g n ( \Theta ) + \mu _ { 3 } s i g ^ { a } ( \Theta ) \right. } \\ { \left. + \mu _ { 4 } s i g ^ { b } ( \Theta ) - [ C ( v ) v + D ( v ) v - \tau ] \right\} } \end{array}
$$

where $\mu _ { 1 } , \mu _ { 2 } , \mu _ { 3 } , \mu _ { 4 }$ are the positive parameters of the lumped disturbance observer, $\mu _ { 2 } < \Gamma$ , $a , b$ are normal numbers, satisfying: $0 < a < 1 , b > 1$ .

Under the condition of satisfying assumption 1, Design the following Fixed-time Disturbance Observer(FTDO):

$$
\hat { \Lambda } = \mu _ { 1 } \Theta + \mu _ { 2 } s i g n ( \Theta ) + \mu _ { 3 } s i g ^ { a } ( \Theta ) + \mu _ { 4 } s i g ^ { b } ( \Theta )
$$

Choose the following Lyapunov function:

$$
V _ { f } = \frac { 1 } { 2 } \Theta ^ { T } M \Theta
$$

Derivation of the above equation :

$$
\begin{array} { r l } { \dot { V } _ { f } = \Theta ^ { T } , M \Theta } & { } \\ & { = \Theta ^ { T } ( M \bar { \nu } - M \bar { \rho } ) } \\ & { = \Theta ^ { T } ( \Lambda \bar { \rho } + \mu _ { 0 } \bar { \nu } - \mu _ { 0 } z \bar { \sigma } m ( \Theta ) - \bar { \rho } \bar { \alpha } \bar { s } \bar { s } \bar { z } ^ { \alpha } ( \Theta ) } \\ & { \quad - \mu _ { 0 } z \bar { \nu } \bar { s } \bar { s } ^ { \alpha } ( \Theta ) ) } \\ & { \quad - \Theta \bar { \alpha } \bar { s } \bar { s } \bar { s } \bar { s } ^ { \beta } ( \Theta ) \biggr \{ \Theta } \biggr \}  \\ & { = \Theta \bar { \alpha } \bar { s } - \mu _ { 1 } | \Theta | | ^ { 2 } - \mu _ { 2 } | | \Theta | | - \bar { \rho } \bar { s } \bar { s } \bar { s } \bar { z } ^ { \alpha + \bar { \sigma } m ^ { - 1 } } ( \Theta ) } \\ & { \quad - \mu _ { 0 } z \bar { \nu } \bar { s } ^ { \beta + 1 } ( \Theta ) } \\ & { \leq ( \Gamma - \bar { \rho } \bar { \alpha } ) \bigl | \Theta | | - \bar { \rho } \bar { s } | \bigr | | \Theta | \bigr | ^ { 2 } } \\ & { \quad - \mu _ { 0 } z \bar { \nu } \bar { s } ^ { \alpha + 1 } ( \Theta ) - \bar { \rho } \bar { s } \bar { s } \bar { s } \bar { s } ^ { \beta + 1 } ( \Theta ) } \\ & { \leq - \mu _ { 1 } | \Theta | ^ { 2 } - \bar { \rho } \bar { s } \bar { s } \bar { s } \bar { s } \bar { s } ^ { \alpha } ( \Theta ) - \bar { \rho } \bar { s } \bar { s } \bar { s } ^ { \beta + 1 } ( \Theta ) } \\ &  \leq - \mu _ { 0 } z \bar { \nu } \bar { s } ^ { \alpha + 1 } ( | \Theta | ) ^ { 2 } - \mu _ { 0 } z \bar { \nu } \bar { s } ^  \alpha + \bar \end{array}
$$

where $\begin{array} { r } { 0 < \frac { a + 1 } { 2 } < 1 , \frac { b + 1 } { 2 } > 1 } \end{array}$ , according to Lemma 2 and Lemma 3, we know that the FTDO designed above is globally fixed-time stable.

# 3.2 Desired Speed Design

In order to facilitate the design of the controller, the desired longitudinal and lateral velocities are designed as follows:

$$
\left[ { \begin{array} { l } { u _ { d } } \\ { v _ { d } } \end{array} } \right] = \left[ { \begin{array} { l l } { \cos \psi } & { \sin \psi } \\ { - \sin \psi } & { \cos \psi } \end{array} } \right] \left[ { \begin{array} { l } { { \dot { x } } _ { d } + l _ { x } \operatorname { t a n h } ( - k _ { x } x _ { e } ) } \\ { { \dot { y } } _ { d } + l _ { y } \operatorname { t a n h } ( - k _ { y } y _ { e } ) } \end{array} } \right]
$$

where $k _ { x } , k _ { y } , l _ { x } , l _ { y }$ are design parameters greater than zero.

According to the transformation of the formula (3), the following equation can be obtained:

$$
{ \left[ { \begin{array} { l } { u } \\ { v } \end{array} } \right] } = { \left[ \begin{array} { l l } { \cos \psi } & { \sin \psi } \\ { - \sin \psi } & { \cos \psi } \end{array} \right] } { \left[ { \begin{array} { l } { { \dot { x } } } \\ { { \dot { y } } } \end{array} } \right] }
$$

Then put the formula (14) and (15) into the formula (7), and get the following equation:

$$
{ \left[ { \begin{array} { l } { e _ { u } } \\ { e _ { v } } \end{array} } \right] } = \varpi \left[ { \dot { x } } _ { e } - l _ { x } \operatorname { t a n h } ( - k _ { x } x _ { e } ) \right]
$$

where

$$
{ \boldsymbol { \varpi } } = { \left[ \begin{array} { l l } { \cos \psi } & { \sin \psi } \\ { - \sin \psi } & { \cos \psi } \end{array} \right] }
$$

$| \varpi | = 1$ and $\varpi$ is a non-singular matrix.

The derivative of the formula (14) with respect to time is:

$$
\begin{array} { r l } & { [ \dot { u } _ { d } ] = r [ - \sin \psi \quad \cos \psi ] [ \dot { x } _ { d } + l _ { x } \operatorname { t a n h } ( - k _ { x } x _ { e } ) ] } \\ & { [ \dot { v } _ { d } ] = r [ - \cos \psi \quad - \sin \psi ] [ \dot { y } _ { d } + l _ { y } \operatorname { t a n h } ( - k _ { y } y _ { e } ) ] } \\ & { ~ + [ \cos \psi \quad \sin \psi ] [ \ddot { x } _ { d } - l _ { x } k _ { x } \dot { x } _ { e } \operatorname { s e c h } ^ { 2 } ( - k _ { x } x _ { e } ) ] } \\ & { ~ - \sin \psi \quad \cos \psi ] [ \dot { y } _ { d } - l _ { y } k _ { y } \dot { y } _ { e } \operatorname { s e c h } ^ { 2 } ( - k _ { y } y _ { e } ) ] } \\ & { ~ = [ r v _ { d } ] + } \\ & { ~ [ \cos \psi \quad \sin \psi ] [ \ddot { x } _ { d } - l _ { x } k _ { x } \dot { x } _ { e } \operatorname { s e c h } ^ { 2 } ( - k _ { x } x _ { e } ) ] ~ ( 1 7 ) } \end{array}
$$

For the convenience of formula derivation, $\dot { u } _ { d }$ and $\dot { v } _ { d }$ will not be expanded in the following text.

# 3.3 Sliding Mode Controller Design

In order to design the trajectory tracking sliding mode controller, the first-order integral sliding mode surface of the forward error $e _ { u }$ and the first-order differential sliding mode surface of the lateral drift velocity $e _ { v }$ are given:

$$
S _ { u } ( t ) = e _ { u } + \lambda _ { 1 } \int _ { 0 } ^ { t } e _ { u } ( \tau ) d \tau ,
$$

$$
\begin{array} { r } { S _ { v } ( t ) = \dot { e } _ { v } + \lambda _ { 2 } e _ { v } , } \end{array}
$$

In the formula, $\lambda _ { 1 } , \lambda _ { 2 } > 0$ is the design parameter.

The traditional backstepping control method tends to produce a ”differential explosion” problem when deriving the desired velocity ${ \dot { u } } _ { d } , { \dot { v } } _ { d }$ , which leads to a sharp increase in the amount of calculation and complexity, In order to solve this problem, a dynamic surface control algorithm is introduced, the new state vector $D = [ D _ { 1 } \mathrm { ~  ~ \Gamma ~ } \bar { D _ { 2 } } ] ^ { T } \in R ^ { 3 }$ is the output of the first-order low-pass filter of $\dot { d } = \left[ u _ { d } \quad v _ { d } \right] ^ { T }$ whose mathematical expression is :

$$
T \dot { \cal D } + { \cal D } = d , { \cal D } ( 0 ) = d ( 0 ) ,
$$

where $\mathrm { T }$ is the filter time constant, which can be obtained from the above formula:

$$
{ \dot { D } } = { \frac { ( d - D ) } { T } }
$$

Define system filter tracking error vector $\boldsymbol { y } \in R ^ { 3 }$

$$
\pmb { y } = \pmb { D } - \pmb { d }
$$

combined (4) and (8), The time derivative of the sliding surface (18)(19) is:

$$
\dot { S } _ { u } = \frac { m _ { 2 2 } } { m _ { 1 1 } } v r - \frac { d _ { 1 1 } } { m _ { 1 1 } } u + \frac { \tau _ { u } + \tau _ { w u } + \Delta u } { m _ { 1 1 } } - \dot { D } _ { 1 } + \lambda _ { 1 } e _ { u }
$$

$$
\begin{array} { r l } { \dot { S } _ { v } = \ddot { v } - \ddot { v } _ { d } + \lambda _ { 2 } ( \dot { v } - \dot { v } _ { d } ) } & { { } } \\ { = \ddot { v } - F + u _ { d } \dot { r } + \lambda _ { 2 } ( \dot { v } - \dot { D } _ { 2 } ) } & { { } } \end{array}
$$

where the following definitions are made

$$
\begin{array} { l } { { \displaystyle { \ddot { w } = - \frac { m _ { 1 1 } } { m _ { 2 2 } } \dot { u } r - \frac { m _ { 1 1 } } { m _ { 2 2 } } u \dot { r } - \frac { d _ { 2 2 } } { m _ { 2 2 } } \dot { v } + \frac { \dot { \Delta } v + \dot { \tau } _ { w v } } { m _ { 2 2 } } } } } \\ { { \dot { r } = ( \tau _ { r } + \tau _ { w r } + \Delta _ { r } - d _ { 3 3 } r - ( m _ { 2 2 } - m _ { 1 1 } ) u v ) / m _ { 3 3 } } } \\ { { \dot { F } = - \dot { u } _ { d } r + ( r ( \gamma _ { x } - \ddot { x } _ { d } ) + ( \ddot { y } _ { d } - \dot { \gamma } _ { y } ) ) c o s ( \psi ) } } \\ { { \quad \quad + ( r ( \gamma _ { y } - \ddot { y } _ { d } ) - ( \ddot { x } _ { d } - \dot { \gamma } _ { x } ) ) s i n ( \psi ) } } \\ { { \gamma _ { x } = l _ { x } k _ { x } \dot { x } _ { e } \mathrm { s e c h } ^ { 2 } ( - k _ { x } x _ { e } ) } } \\ { { \gamma _ { y } = l _ { y } k _ { y } \dot { y } _ { e } \mathrm { s e c h } ^ { 2 } ( - k _ { y } y _ { e } ) } } \end{array}
$$

combining the above to get

$$
{ \dot { s } } _ { v } = { \frac { b _ { 1 } } { m _ { 2 2 } } } { \dot { r } } + { \frac { b _ { 2 } } { m _ { 2 2 } } }
$$

$$
\begin{array} { l } { { b _ { 1 } = m _ { 2 2 } u _ { d } - m _ { 1 1 } u } } \\ { { { } } } \\ { { b _ { 2 } = - m _ { 1 1 } \dot { u } r - d _ { 2 2 } \dot { v } + m _ { 2 2 } ( - F + \lambda _ { 2 } ( \dot { v } - \dot { D } _ { 2 } ) ) } } \end{array}
$$

In order to ensure that the sliding mode surface can converge to zero within a finite time and weaken the chattering of the actuator, the following sliding mode reaching law is selected:

$$
\begin{array} { r l } & { \dot { S } _ { u } = - k _ { 1 } S _ { u } - w _ { 1 } \operatorname { t a n h } ( S _ { u } ) } \\ & { \dot { S } _ { v } = - k _ { 2 } S _ { v } - w _ { 2 } \operatorname { t a n h } ( S _ { v } ) } \end{array}
$$

where $k _ { 1 } , k _ { 2 } \ge 0 , w _ { 1 } , w _ { 2 } > 0$

Therefore, the trajectory tracking surge and yaw control laws are chosen such that:

$$
\begin{array} { l } { { \tau _ { u } = \tau _ { u e q } + \tau _ { u v s s } } } \\ { { \quad } } \\ { { \tau _ { r } = \tau _ { r e q } + \tau _ { r v s s } } } \end{array}
$$

where

$$
\begin{array} { l } { \tau _ { u e q } = - m _ { 2 2 } v r + d _ { 1 1 } u - \hat { \Lambda } _ { u } + m _ { 1 1 } \dot { D } _ { 1 } - m _ { 1 1 } \lambda _ { 1 } e _ { u } } \\ { \tau _ { u v s s } = m _ { 1 1 } ( - k _ { 1 } S _ { u } - w _ { 1 } \operatorname { t a n h } ( 0 . 5 S _ { u } ) ) } \\ { \tau _ { r e q } = - \displaystyle \frac { b _ { 2 } } { b _ { 1 } } m _ { 3 3 } - ( m _ { 1 1 } - m _ { 2 2 } ) u v + d _ { 3 3 } r - \hat { \Lambda } _ { r } } \\ { \tau _ { r v s s } = \displaystyle \frac { m _ { 2 2 } m _ { 3 3 } ( - k _ { 2 } S _ { v } - w _ { 2 } \operatorname { t a n h } ( 0 . 5 S _ { v } ) ) } { b _ { 1 } } } \end{array}
$$

# 3.4 Proof of Stability

Choose the following Lyapunov function:

$$
V _ { r } = { \frac { 1 } { 2 } } m _ { 1 1 } S _ { u } ^ { 2 } + { \frac { 1 } { 2 } } m _ { 2 2 } m _ { 3 3 } S _ { v } ^ { 2 } + { \frac { 1 } { 2 } } { \pmb y } ^ { T } { \pmb y }
$$

Then the derivative of $V _ { r }$ with respect to time is:

$$
\begin{array} { r l } & { \dot { V } _ { r } = m _ { 1 1 } S _ { u } \dot { S } _ { u } + m _ { 2 2 } m _ { 3 3 } S _ { v } \dot { S } _ { v } + y ^ { T } \dot { y } } \\ & { \quad = S _ { u } ( - m _ { 1 1 } k _ { 1 } S _ { u } - m _ { 1 1 } w _ { 1 } \operatorname { t a n h } ( 0 . 5 S _ { u } ) + \tilde { \Lambda } _ { u } ) + } \\ & { \quad \quad S _ { v } [ m _ { 2 2 } m _ { 3 3 } ( - k _ { 2 } S _ { v } - w _ { 2 } \operatorname { t a n h } ( 0 . 5 S _ { v } ) ) + b _ { 1 } \tilde { \Lambda } _ { r } ] } \\ & { \quad \quad + y ^ { T } \dot { y } } \\ & { \quad \le - m _ { 1 1 } k _ { 1 } S _ { u } ^ { 2 } - m _ { 2 2 } m _ { 3 3 } k _ { 2 } S _ { v } ^ { 2 } + S _ { u } \tilde { \Lambda } _ { u } + b _ { 1 } S _ { v } \tilde { \Lambda } _ { r } } \\ & { \quad \quad + y ^ { T } \dot { y } } \end{array}
$$

For $\boldsymbol { y } ^ { T } \dot { \boldsymbol { y } }$

$$
\begin{array} { l } { { \displaystyle { \dot { y } = \dot { D } - \dot { d } } } } \\ { { \displaystyle \quad = - \frac { y } { T } + \hbar ( { \dot { x } _ { d } } , { \ddot { x } _ { d } } , { \dot { y } _ { d } } , { \ddot { y } _ { d } } , { x _ { e } } , { \dot { x } _ { e } } , { y _ { e } } , { \dot { y } _ { e } } , \psi , { \dot { \psi } } ) } } \end{array}
$$

$\hbar ( \cdot )$ is a nonlinear continuous function, the specific expansion is see the formula ( 17 ). Consider compact sets $\Omega _ { d } =$ $\left\{ \left( x _ { d } , \dot { x } _ { d } , \ddot { x } _ { d } , y _ { d } , \dot { y } _ { d } , \ddot { y _ { d } } \right) : x _ { d } ^ { 2 } + \dot { x } _ { d } ^ { 2 } + \ddot { x } _ { d } ^ { 2 } + y _ { d } ^ { 2 } + \dot { y } _ { d } ^ { 2 } + \ddot { y } _ { d } ^ { 2 } \leq B _ { 0 } \right\}$ $\Omega _ { 1 } \ = \ \{ ( s _ { 1 } , y _ { 1 } , s _ { 2 } ) : L _ { 1 } \leq \omega _ { 0 } \}$ Where $B _ { 0 } , \omega _ { 0 }$ is a given positive number, we know that $\Omega _ { d } \times \Omega _ { 1 }$ is also a compact set, And the nonlinear continuous function $\hbar ( \cdot )$ has a maximum value $M _ { u }$ in the $\Omega _ { d } \times \Omega _ { 1 }$ compact set. so

$$
\begin{array} { c } { { \displaystyle y ^ { T } \dot { \boldsymbol y } = - \frac { \boldsymbol y ^ { T } \boldsymbol y } { T } + \frac { \boldsymbol y ^ { T } \boldsymbol y } { T } + \boldsymbol y ^ { T } \dot { \boldsymbol y } } } \\ { { = - \frac { \boldsymbol y ^ { T } \boldsymbol y } { T } + \boldsymbol y ^ { T } ( \frac { \boldsymbol y } { T } + \dot { \boldsymbol y } ) } } \\ { { \le - \frac { \boldsymbol y ^ { T } \boldsymbol y } { T } + a _ { 2 } \boldsymbol y ^ { T } \boldsymbol y + \frac { M _ { u } ^ { 2 } } { 4 a _ { 2 } } } } \end{array}
$$

$a _ { 2 }$ is a normal number.

Combined with the above formula, and according to $\mathrm { Y } \mathrm { \mathrm { - } }$ oung’s inequality, the formula (28) can be written as:

$$
\begin{array} { r l } & { \dot { V } _ { r } \leq - ( m _ { 1 1 } k _ { 1 } - 0 . 5 ) S _ { u } ^ { 2 } + 0 . 5 ( \tilde { \Lambda } _ { u } ) ^ { 2 } + 0 . 5 ( \tilde { \Lambda } _ { r } ) ^ { 2 } } \\ & { \hphantom { \frac { \dot { V } _ { r } } { \mu _ { 1 } \mu _ { 2 } } } - \bigl ( m _ { 2 2 } m _ { 3 3 } k _ { 2 } - 0 . 5 ( b _ { 1 } ) ^ { 2 } \bigr ) S _ { v } ^ { 2 } } \\ & { \hphantom { \frac { \dot { V } _ { r } } { \mu _ { 2 } \mu _ { 3 } } } - ( \frac { 1 } { T } - a _ { 2 } ) { \pmb y } ^ { T } { \pmb y } + \frac { M _ { u } ^ { 2 } } { 4 a _ { 2 } } } \\ & { \leq - 2 \kappa V _ { r } + c } \end{array}
$$

where $\tilde { \Lambda } _ { u } = \Lambda _ { u } - \hat { \Lambda } _ { u }$ , $\tilde { \Lambda } _ { r } = \Lambda _ { r } - \hat { \Lambda } _ { r }$ , $c = 0 . 5 ( \tilde { \Lambda } _ { v m a x } ) ^ { 2 } +$ $\begin{array} { r } { 0 . 5 ( \tilde { \Lambda } _ { r m a x } ) ^ { 2 } + \frac { M _ { u } ^ { 2 } } { 4 a _ { 2 } } } \end{array}$ $\kappa = \operatorname* { m i n } \{ m _ { 1 1 } k _ { 1 } - 0 . 5 , m _ { 2 2 } m _ { 3 3 } k _ { 2 } -$ $0 . 5 ( m _ { 2 2 } m _ { 3 3 } b _ { 1 } ) ^ { 2 } , \frac { 1 } { T } - a _ { 2 } \}$ $\begin{array} { r } { \frac { 1 } { T } - a _ { 2 } > 0 } \end{array}$ turbance should be bounded, that is, $| \tilde { \Lambda } _ { u } | \leq \Lambda _ { u m a x } , | \tilde { \Lambda } _ { r } | \leq$ $\tilde { \Lambda } _ { r m a x }$ . According to Lemma 1, $V _ { r }$ is uniformly ultimately bounded. It can be seen from the above formula that the signals $S _ { u } , S _ { v }$ in the system are consistent and eventually bounded, and then we know that $u _ { e } , v _ { e }$ are bounded, From the formula (16), it can be seen that the USV position tracking error $x _ { e } , y _ { e }$ is bounded, It is known that all errors in the closed-loop system of USV trajectory tracking control are uniform and ultimately bounded.

# 3.5 Yaw Stability Analysis

Choose the following Lyapunov function:

$$
V _ { 1 } = { \frac { 1 } { 2 } } m _ { 3 3 } r ^ { 2 }
$$

The derivative of $V _ { 1 }$ to time is:

$$
\dot { V } _ { 3 } = r ( \tau _ { r } + \tau _ { w r } + \Delta _ { r } - ( m _ { 2 2 } - m _ { 1 1 } ) u v - d _ { 3 3 } r )
$$

If $| \tau _ { r } + \tau _ { w r } + \Delta _ { r } - ( m _ { 2 2 } - m _ { 1 1 } ) u v | < | d _ { 3 3 } r | \ \dot { V } _ { 3 } < 0 \dot { V } _ { 3 }$ is a decreasing function, so $r$ is a decreasing function under condition $| \tau _ { r } + \tau _ { w r } + \Delta _ { r } - ( m _ { 2 2 } - m _ { 1 1 } ) u v | < | d _ { 3 3 } r |$ , and $\tau _ { r } , \tau _ { w r } , \Delta _ { r } , u , v$ is bounded, so $r$ is also bounded.

# 4 Simulation Results

In order to verify the effectiveness of the trajectory tracking control algorithm for underactuated ships based on fixed time observers designed in this paper, The ”LanXin” USV of Dalian Maritime University is used for simulation verification, and the model parameters are: $m _ { 1 1 } =$ 2652. $5 2 k g , m _ { 2 2 } = 2 8 2 5 . 5 7 k g , m _ { 3 3 } = 4 2 0 1 . 6 8 k g , d _ { 1 1 } =$ $8 4 8 . 1 3 k g / s , d _ { 2 2 } = 1 0 1 6 2 . 4 4 k g / s , d _ { 3 3 } = 2 2 7 2 1 . 6 3 k g / s$ . The other parameters of the control law are selected as: $\mu _ { 1 } =$ $2 . 5 8 M , \mu _ { 2 } = 6 M , \mu _ { 3 } = 3 . 4 M , \mu _ { 4 } = 2 . 9 M , a = 0 . 7 4 , b =$ 1.1, λ1 $= 0 . 5 , \lambda _ { 2 } = 1 , T = 0 . 3 , l _ { x } = 3 , l _ { y } = 1 . 5 , k _ { x } =$ $1 . 5 , k _ { y } = 3$ , $k _ { 1 } = 1 . 1 , k _ { 2 } = 0 . 9 5 , w _ { 1 } = 1 . 1 , w _ { 2 } = 0 . 9 5$ .

It is assumed that the external wind and wave disturbances and model uncertainties are as follows :

$$
\left\{ \begin{array} { l l } { \tau _ { w u } = 4 0 0 \sin ( 0 . 2 t + \pi / 6 ) + 5 0 \cos ( 0 . 5 t ) + 3 v r - 0 . 4 u } \\ { \tau _ { w v } = 2 0 \sin ( 0 . 0 7 t + \pi / 5 ) + 1 0 \cos ( 0 . 3 t ) - 2 u r - 3 . 5 v } \\ { \tau _ { w r } = 1 0 \sin ( 0 . 1 t + \pi / 4 ) + 1 5 \cos ( 0 . 4 t ) + 0 . 3 u v - 5 r } \end{array} \right.
$$

The reference trajectory is set to:

$$
\left\{ \begin{array} { l } { { x _ { d } = 1 5 0 \sin ( 2 \pi t / 1 3 0 ) } } \\ { { y _ { d } = 1 5 0 \cos ( 2 \pi t / 1 3 0 ) } } \end{array} \right. \mathrm { ~ }
$$

The initial position of the USV is set to: $\begin{array} { r l r } { [ x ( 0 ) , y ( 0 ) , \psi ( 0 ) ] ^ { T } } & { { } = } & { [ 0 m , 1 0 0 m , 0 r a d ] ^ { T } } \end{array}$ The initial speed is set to: $[ u ( 0 ) , v ( 0 ) , r ( 0 ) ] ^ { T } = [ 0 m , 0 m , 0 r a d ] ^ { T }$ .

The simulation results are as follows: Figure (2) shows the expected trajectory and actual driving trajectory of the USV; Figure (3) shows the position tracking error of USV in the direction of $x , y$ in the inertial coordinate system; Figure (4) shows the velocity of USV in the direction of $u , v , r$ in the attached coordinate system; Figure (5) shows the output curve of the controller designed in this paper; The figure (6) shows the observed value and the actual lumped disturbance under the action of the lumped disturbance observer, It can be seen from the figure that the designed observer can realize accurate estimation and compensation of lumped disturbance.

![](images/9577980d5696e50a1411c9418b7af9a1dc1b20d172d010a79523366aefd55bb0.jpg)  
Fig. 2: Comparison chart of USV actual trajectory and expected trajectory

# 5 Conclusion

In this paper, the problem of USV trajectory tracking with model parameter uncertainty and ocean wind, wave and current disturbance is studied. Combining fixed-time control, synovial film control, dynamic surface control techniques and disturbance observers, A USV trajectory tracking control strategy under complex disturbances is proposed. By constructing a fixed-time observer to accurately estimate the aggregate disturbance caused by the USV internal model uncertainty and external unknown disturbance, The hyperbolic tangent reaching law is used to avoid the chattering problem of the controller, And the dynamic surface control technology is introduced to avoid direct derivation of the desired velocity variable. Through simulation experiments, it is fully verified that the designed tracking control scheme can accurately track the preset trajectory.

![](images/a339ccd8538379d9285301c68299cb28260db71dc93704bc2c3c2e63c441b6f2.jpg)  
Fig. 3: USV position error curve

![](images/a4680f4437ca736d54c0a3ad8f0a9c7b6568604ad452e5731567b6826812ce8a.jpg)  
Fig. 4: USV real-time speed curve

![](images/8c2625f5e3c22ee9054f0981fe2767bbef6c05be2dbc8af3a39f45ac4bb08f5f.jpg)  
Fig. 5: USV control input curve

![](images/be738027739051cc8173ea226c063b5c0f86e7c11559062823fe2487cbba2e2f.jpg)  
Fig. 6: Comparison of FTDO observations and actual lumped disturbances

# References

[1] Manley J E. Unmanned surface vehicles, 15 years of development[C]//OCEANS 2008. Ieee, 2008: 1-4.   
[2] Azzeri M N, Adnan F A, Zain M Z M. Review of course keeping control system for unmanned surface vehicle[J]. Jurnal Teknologi, 2015, 74(5).   
[3] Changshun W, Huang Z, Yu Y. USV trajectory tracking control system based on ADRC[C]//2017 Chinese Automation Congress (CAC). IEEE, 2017: 7534-7538.   
[4] Borhaug E, Pavlov A, Pettersen K Y. Integral LOS control for path following of underactuated marine surface vessels in the presence of constant ocean currents[C]//2008 47th IEEE conference on decision and control. IEEE, 2008: 4984-4991.   
[5] Liu Y, Guo C, Shen Z P, et al. Stable adaptive neural network control of path following for underactuated ships[J]. Control theory and applications, 2010, 27(2): 169-174.   
[6] Liu Z, Zhang Y, Yu X, et al. Unmanned surface vehicles: An overview of developments and challenges[J]. Annual Reviews in Control, 2016, 41: 71-93.   
[7] Liao Y, Wan L, Zhuang J. Backstepping dynamical sliding mode control method for the path following of the underactuated surface vessel[J]. Procedia Engineering, 2011, 15: 256-263.   
[8] Wang D, Huang J. Neural network-based adaptive dynamic surface control for a class of uncertain nonlinear systems in strict-feedback form[J]. IEEE transactions on neural networks, 2005, 16(1): 195-202.   
[9] Zuo Z, Tian B, Defoort M, et al. Fixed-time consensus tracking for multiagent systems with high-order integrator dynamics[J]. IEEE Transactions on Automatic Control, 2017, 63(2): 563- 570.   
[10] Wu Y, Wang Z, Huang Z. Distributed fault detection for nonlinear multi-agent systems under fixed-time observer[J]. Journal of the Franklin Institute, 2019, 356(13): 7515-7532.   
[11] Zhang J, Yu S, Yan Y. Fixed-time velocity-free sliding mode tracking control for marine surface vessels with uncertainties and unknown actuator faults[J]. Ocean Engineering, 2020, 201: 107107.   
[12] Cui J, Sun H. Fixed-time trajectory tracking control of autonomous surface vehicle with model uncertainties and disturbances[J]. Complexity, 2020, 2020: 1-10.   
[13] Zhu Q D, Yu R T, Xia G H, et al. Sliding-mode robust tracking control for underactuated surface vessels with parameter uncertainties and external disturbances[J]. Control theory & applications, 2012, 29(7): 959-964.   
[14] Wang S, Fu M, Wang Y. Robust adaptive steering control for unmanned surface vehicle with unknown control direction and input saturation[J]. International Journal of Adaptive Control and Signal Processing, 2019, 33(7): 1212-1224.   
[15] Zuo Z. Non-singular fixed-time terminal sliding mode control of non-linear systems[J]. IET Control Theory and Applications, 2014, 9(4): 545-552.   
[16] Gao Z Y, Guo G. Fixed-time formation control of AUVs based on a disturbance observer[J]. Acta Automatica Sinica, 2019, 45(6): 1094-1102.
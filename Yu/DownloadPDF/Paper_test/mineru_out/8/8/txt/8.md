# Cooperative control for an air-water-ground system with an UAV, an USV and an UGV

$1 ^ { \mathrm { s t } }$ Shaopeng Sun School of Electrical and Information Engineering Tianjin University Tianjin, China sunshaopeng@tju.edu.cn

$2 ^ { \mathrm { n d } }$ Ziqi Qin   
School of Electrical and   
Information Engineering   
Tianjin University   
Tianjin, China   
qinziqi1 $. 1 4 3 @$ tju.edu.cn   
$3 ^ { \mathrm { r d } }$ Peng Li   
School of Electrical and   
Information Engineering   
Tianjin University   
Tianjin, China   
lipeng $2 0 1 7 @$ tju.edu.cn

$4 ^ { \mathrm { t h } }$ Hongjiu Yang School of Electrical and Information Engineering Tianjin University Tianjin, China yanghongjiu@tju.edu.cn

Abstract—With the continuous progress of science and technology and the increasing complexity of the global security situation, traditional inspection methods struggle to meet the needs of modern society. Consequently, an air-water-ground inspection system that integrates multiple platforms has emerged as a research hotspot. In this paper, a cooperative air-water-ground control system consisting of an unmanned aerial vehicle (UAV), an unmanned ground vehicle (UGV), and an unmanned surface vessel (USV) is proposed. Sliding mode controllers (SMC) are designed to track the selected trajectories for the UGV and USV, respectively. The UAV acts as a communication relay to track the positional midpoints of the UGV and USV in real time. The UAV acts as a communication relay, tracking the positional midpoints of the UGV and USV in real time. To accurately estimate and compensate for unknown wind disturbances and ensure system robustness, an extended state observer (ESO) is introduced to estimate the state of the UAV and achieve positional disturbance rejection control using an integral terminal sliding mode controller. Simulation results demonstrate that the proposed controller can achieve high-precision position control with robustness and disturbance rejection performance.

Index Terms—Air-water-ground system, integral terminal sliding mode control, extended state observer.

outdoor environments, stabilized position control is essential for quadrotors under wind disturbance [9].

In this paper, backstepping sliding mode control strategies are designed for the UGV and USV [10]. An integral terminal sliding mode controller [11] and a nonlinear extended state observer (NESO) [12] are designed for UAV, incorporating wind disturbances into the mathematical model of the quadrotor. For the UGV, the trajectory tracking control problem of a 4WD sliding-steering wheeled robot is investigated, and an experiment-based kinematic model construction method is proposed [13]. For the water-jet propelled unmanned surface vessel, the six degrees of freedom are reduced to three degrees of freedom by applying the marine maneuvering game (MMG) separation concept to establish the underactuated model [14]. Finally, a simulation model is built in MATLAB to verify the effectiveness of the proposed control approach for the UAV.

# II. SYSTEM MODELLING AND PRELIMINARIES

A. Kinematic modeling of UGV

# I. INTRODUCTION

In recent years, with the continuous development of informatization and intelligence, air-water-ground systems are being gradually integrated [1]. The cooperative system is composed by an UAV, UGV and USV. As the communication relay between the USV and the UGV, the UAV can ensure the communication quality of the entire air-water-ground inspection platform [2]. Additionally, due to its flight characteristics, the UAV provides the USV and UGV with a broad field of view [3] and can perceive complex conditions in advance [4]. With advancements in control theory, various control methods have been employed to achieve accurate trajectory tracking and attitude disturbance rejection, including backstepping control [5], model predictive control (MPC) [6], sliding mode control (SMC) [7], and active disturbance rejection control (ADRC) [8]. To provide an open field of view for the UGV and USV in

![](images/051752b43e86b6a6d428389b0f6a8d21ff5ca1fbd8dc2a90eaf9b2007ab6e72b.jpg)  
Fig. 1: Structure of the sliding-steering wheeled robot

The structure of the sliding-steering wheeled robot is shown in Figure 1, where $X _ { g } , Y _ { g } , O$ represents the global coordinate system, and $x _ { g } , y _ { g } , o$ denotes the vehicle body coordinate system. Assuming that the UGV moves in a plane, the linear velocity in the vehicle body coordinate system is given as $\boldsymbol { v } _ { g } = [ v _ { x g } , v _ { y g } , 0 ] ^ { T }$ , and the angular velocity is represented as $\boldsymbol { \omega } _ { g } = [ 0 , 0 , \omega _ { z g } ] ^ { T }$ . Define $q _ { g } = [ X _ { g } , Y _ { g } , \theta _ { g } ] ^ { T }$ as the state vector describing the UGV in the global coordinate system, where $X$ and $Y$ are the positions of the UGV, and $\theta _ { g }$ is the yaw angle of the UGV. $\dot { q } _ { g } = [ \dot { X } _ { g } , \dot { Y } _ { g } , \dot { \theta } _ { g } ] ^ { T }$ denotes the generalized velocity vector in the global coordinate system. The coordinate transformation matrix is obtained as

$$
\left[ \begin{array} { c } { \dot { X } _ { g } } \\ { \dot { Y } _ { g } } \\ { \dot { \theta } _ { g } } \end{array} \right] = \left[ \begin{array} { c c c } { \cos ( \theta ) } & { - \sin ( \theta ) } & { 0 } \\ { \sin ( \theta ) } & { \cos ( \theta ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { c } { v _ { x g } } \\ { v _ { y g } } \\ { \omega _ { z g } } \end{array} \right]
$$

Let $\omega _ { l }$ and $\omega _ { r }$ represent the speeds of the left and right wheels, respectively. The instantaneous centers of rotation (ICRs) for the left tire, right tire, and the car body are denoted as $I C R _ { l }$ , $I C R _ { r }$ , and $I C R _ { G }$ , respectively. These three rotation centers lie on a line perpendicular to the $\mathbf { X }$ -axis, with coordinates $( x _ { l } , y _ { l } ) , ( x _ { r } , y _ { r } )$ , and $( x _ { g } , y _ { g } )$ in the vehicle coordinate system. It is obtained that

$$
\left[ \begin{array} { l } { v _ { x g } } \\ { v _ { y g } } \\ { \omega _ { z g } } \end{array} \right] = \left[ \begin{array} { l l } { \frac { - y _ { r } } { y _ { l } - y _ { r } } } & { \frac { y _ { r } } { y _ { l } - y _ { r } } } \\ { \frac { x _ { G } } { y _ { l } - y _ { r } } } & { \frac { - x _ { G } } { y _ { l } - y _ { r } } } \\ { \frac { - 1 } { y _ { l } - y _ { r } } } & { \frac { 1 } { y _ { l } - y _ { r } } } \end{array} \right] \left[ \begin{array} { l } { \omega _ { l } r } \\ { \omega _ { r } r } \end{array} \right]
$$

where $\begin{array} { r } { y _ { l } = \frac { v _ { x } - \omega _ { l } r } { \omega _ { z } } } \end{array}$ , $\begin{array} { r } { y _ { r } = \frac { v _ { x } - \omega _ { r } r } { \omega _ { z } } } \end{array}$ and $\begin{array} { r } { x _ { G } = x _ { l } = x _ { r } = - \frac { v _ { y } } { \omega _ { Z } } } \end{array}$ , $\omega _ { z }$ represents the angular velocity of the rotation centers. The UGV is a symmetric model about the $\mathbf { X }$ -axes and y-axes, the instantaneous centers (2) can be simplified as follows

$$
\left\{ \begin{array} { l l } { v _ { x g } = \frac { v _ { l } + v _ { r } } { 2 } } \\ { v _ { y g } = 0 } \\ { \omega _ { z g } = \frac { - v _ { l } + v _ { r } } { 2 y _ { 0 } } } \end{array} \right.
$$

where $v _ { l } = \omega _ { l } r$ , $v _ { r } = \omega _ { r } r$ , The lateral velocity of UGV $v _ { y g } =$ 0, The turning radius of trajectory can be expressed as

$$
R = \frac { v _ { l } + v _ { r } } { - v _ { l } + v } y _ { 0 }
$$

The 4WD wheeled robot kinematic model can be reduced to a 2WD differential model by introducing a virtual wheelbase $d _ { L R } = \lambda d _ { w b }$ , where $\lambda$ is a scale factor, $d _ { w } b$ denotes the actual wheelbase. Let actual velocity vector be $\eta _ { g } = [ v _ { g } , \omega _ { g } ] ^ { \top }$ , the kinematic model of the UGV is shown as

$$
\left[ \begin{array} { c } { v _ { g } } \\ { \omega _ { g } } \end{array} \right] = \left[ \begin{array} { c c } { 0 . 5 } & { 0 . 5 } \\ { \frac { - 1 } { \lambda d _ { w b } } } & { \frac { 1 } { \lambda d _ { w b } } } \end{array} \right] \left[ \begin{array} { c } { \omega _ { l } r } \\ { \omega _ { r } r } \end{array} \right]
$$

# B. Kinematic modeling of UAV

The coordinate system of the UAV is shown in Fig. 2, as shown in Fig. 2, let $\{ X , Y , Z , O \}$ be the global coordinate system, $\{ x _ { a } , y _ { a } , z _ { a } , o _ { a } \}$ be the airframe coordinate system, $\varphi$ $\theta$ and $\psi$ correspond to the roll angle, the pitch angle and the yaw angle of the quadrotor, respectively. The external perturbation caused by gusts of wind is denoted as $d$ . It is necessary to complete the transformation of the variables between the two coordinate systems, a coordinate transformation matrix is expressed as

$$
J = \left[ \begin{array} { c c c c } { C _ { \theta } C _ { \varphi } } & { S _ { \theta } C _ { \varphi } S _ { \psi } - S _ { \varphi } C _ { \psi } } & { S _ { \theta } C _ { \varphi } C _ { \psi } + S _ { \varphi } S _ { \psi } } \\ { C _ { \theta } S _ { \varphi } } & { S _ { \theta } S _ { \varphi } S _ { \psi } + C _ { \varphi } C _ { \psi } } & { S _ { \theta } S _ { \varphi } C _ { \psi } - C _ { \varphi } S _ { \psi } } \\ { - S _ { \theta } } & { C _ { \theta } S _ { \psi } } & { C _ { \theta } C _ { \psi } } \end{array} \right]
$$

![](images/28d6dab2ce7c94ce317a0a7c5a6d84e6b2db473152c73876938b8711145afd6a.jpg)  
Fig. 2: Coordinate system of UAV

where $C _ { \theta } = \cos ( \theta )$ , $S _ { \theta } = \sin ( \theta )$ , $C _ { \varphi } = \cos ( \varphi )$ , $S _ { \varphi } = \sin ( \varphi )$ , $C _ { \psi } = \cos ( \psi )$ , $S _ { \psi } = \sin ( \psi )$ . Through the coordinate transformation matrix (6), the mechanical analysis of the UAV in the ground coordinate system and airframe coordinate system can obtain the following Newton-Euler equations

$$
\left\{ \begin{array} { l l } { \ddot { x } _ { a } = ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { c o s } ( \psi ) + \mathrm { s i n } ( \varphi ) \mathrm { s i n } ( \psi ) ) \frac { U _ { 1 } } { m _ { a } } } \\ { \ddot { y } _ { a } = ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { s i n } ( \psi ) - \mathrm { s i n } ( \varphi ) \mathrm { c o s } ( \psi ) ) \frac { U _ { 1 } } { m _ { a } } } \\ { \ddot { z } _ { a } = ( \cos ( \varphi ) \mathrm { c o s } ( \theta ) ) \frac { U _ { 1 } } { m _ { a } } - g } \\ { \ddot { \varphi } _ { a } = ( q r ( I _ { y } - I _ { z } ) + U _ { 2 } ) / I _ { x } } \\ { \ddot { \theta } _ { a } = ( p r ( I _ { z } - I _ { x } ) + U _ { 3 } ) / I _ { y } } \\ { \ddot { \psi } _ { a } = ( p q ( I _ { x } - I _ { y } ) + U _ { 4 } ) / I _ { z } } \end{array} \right.
$$

where $p , q , r$ are the angular velocities of rotation of the quadrotor UAV around the axes $x , y$ and $z$ of the global coordinate system, $I _ { x } x , I _ { y } y , I _ { z } z$ are the moment of inertia of the quadrotor UAV rotating around the axes, $m _ { a }$ denotes the mass of the UAV, $g$ is the acceleration of gravity, $U _ { 1 } , U _ { 2 } , U _ { 3 } , U _ { 4 }$ are the control quantities

$$
\left[ \begin{array} { c } { { U _ { 1 } } } \\ { { U _ { 2 } } } \\ { { U _ { 3 } } } \\ { { U _ { 4 } } } \end{array} \right] = \left[ \begin{array} { c } { { F _ { 1 } + F _ { 2 } + F _ { 3 } + F _ { 4 } } } \\ { { M _ { 4 } - M _ { 2 } } } \\ { { M _ { 3 } - M _ { 1 } } } \\ { { M _ { 1 } - M _ { 2 } + M _ { 3 } - M _ { 4 } } } \end{array} \right]
$$

where $F$ is the lift force provided by the motor and propeller, and $M$ is the motor lift torque. Introducing the gust interference $d$ , simplify the model so that the UAV arms are of equal length and symmetrically distributed, then $I _ { x } x = I _ { y } y$ . Neglecting the effect of gusts on height, the simplified dynamics model are as follows

$$
\left\{ \begin{array} { l l } { \ddot { x } _ { a } = ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { c o s } ( \psi ) + \mathrm { s i n } ( \varphi ) \mathrm { s i n } ( \psi ) ) \frac { U _ { 1 } } { m _ { a } } + \frac { d _ { x } } { m _ { a } } } \\ { \ddot { y } _ { a } = ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { s i n } ( \psi ) - \mathrm { s i n } ( \varphi ) \mathrm { c o s } ( \psi ) ) \frac { U _ { 1 } } { m _ { a } } + \frac { d _ { y } } { m _ { a } } } \\ { \ddot { z } _ { a } = ( \cos ( \varphi ) \mathrm { c o s } ( \theta ) ) \frac { U _ { 1 } } { m _ { a } } - g } \\ { \ddot { \varphi } _ { a } = ( q r ( I _ { y } - I _ { z } ) + U _ { 2 } ) / I _ { x } } \\ { \ddot { \theta } _ { a } = ( p r ( I _ { z } - I _ { x } ) + U _ { 3 } ) / I _ { y } } \\ { \ddot { \psi } _ { a } = ( p q ( I _ { x } - I _ { y } ) + U _ { 4 } ) / I _ { z } } \end{array} \right.
$$

# C. Kinematic modeling of USV

The water-jet propelled USV model is shown in Fig. 3, which conforms to the modeling principle of MMG separation idea. The MMG separation idea is to decompose the force conditions or moments of the unmanned ship into individual force applying objects. $\{ X , Y , O \}$ denote the global coordinate system and $\{ x _ { s } , y _ { s } , o _ { s } \}$ represent the vessel coordinate system. Force analysis of the USV yields the following kinematic model

![](images/5331df80a3d8de216ba63cd1e17c813b63178b7ab959a5ada5fd6eef22969bcb.jpg)  
Fig. 3: Coordinate system of USV

$$
\left\{ \begin{array} { l l } { \dot { x _ { s } } = u \mathrm { c o s } ( \psi _ { s } ) - v \mathrm { s i n } ( \psi _ { s } ) + V _ { \theta _ { s } } \mathrm { c o s } ( \theta _ { s } ) } \\ { \dot { y _ { s } } = u \mathrm { s i n } ( \psi _ { S } ) + v \mathrm { c o s } ( \psi _ { s } ) + V _ { \theta _ { s } } \mathrm { s i n } ( \theta _ { s } ) } \\ { \dot { \psi _ { s } } = r } \end{array} \right.
$$

where $u , \ v$ and $r$ are the components of the USV velocity along the $x , \ y$ and $z$ axes relative to the vessel coordinate system, respectively, $V _ { \theta }$ denotes the water velocity, $\{ \varphi _ { s } , \psi _ { s } \theta _ { s } \}$ are the roll, yaw angle and direction angle of water flow, respectively. Due to the small size of the USV and ignoring the interference of the water surface flow velocity, the simplified kinematic model is as follows:

$$
\left[ \begin{array} { l } { u } \\ { v } \\ { r } \end{array} \right] = \left[ \begin{array} { c c c } { \cos ( \psi _ { s } ) } & { \sin ( \psi _ { s } ) } & { 0 } \\ { \sin ( \psi _ { s } ) } & { - \cos ( \psi _ { s } ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { l } { \dot { x } _ { s } } \\ { \dot { y } _ { s } } \\ { \dot { \psi } _ { s } } \end{array} \right]
$$

where $u$ and $v$ are the component of usv velocity with respect to the coordinate axis. According to the MMG separation method, the force exerted on the unmanned ship is decomposed into individual force applying objects, the dynamic model is as follows

$$
\left\{ \begin{array} { l l } { \dot { x } _ { s } = u { \cos } ( \psi _ { s } ) - v { \sin } ( \psi _ { s } ) + V _ { \theta _ { s } } { \cos } ( \theta _ { s } ) } \\ { \dot { y } _ { s } = u { \sin } ( \psi _ { s } ) + v { \cos } ( \psi _ { s } ) + V _ { \theta _ { s } } { \sin } ( \theta _ { s } ) } \\ { \dot { \psi } _ { s } = r } \\ { \dot { u } = ( X _ { p } + X _ { i } + X _ { q } + X _ { w } ) / m _ { s } + r } \\ { \dot { v } = ( Y _ { p } + Y _ { i } + Y _ { q } + Y _ { w } ) / m _ { s } - u r } \\ { \dot { r } = ( N _ { p } + N _ { i } + N _ { q } + N _ { w } ) / I } \end{array} \right.
$$

where $\{ X _ { p } , Y _ { p } , N _ { p } \}$ are the longitudinal thrust, lateral thrust and vertical thrust torque of the USV, $\{ X _ { i } , Y _ { i } , N _ { i } \}$ denote the inertial hydrodynamics, $\{ X _ { p } , Y _ { p } , N _ { p } \}$ represent the viscous hydrodynamics and $\{ X _ { p } , Y _ { p } , N _ { p } \}$ are the environmental disturbance force, respectively, $m _ { s }$ is the mass of USV.

# III. CONTROLLER DESIGN AND STABILITY ANALYSIS

# A. Dual closed-loop control of UGV

A dual closed-loop control strategy is proposed for UGV, and in the outer-loop control, a kinematics-based backstepping controller is designed to generate the desired linear and angular velocities through positional and heading angular errors. The output of the outer loop controller is solved by inverse kinematics and input to the sliding mode controller in the inner loop, which outputs the control torque for each motor. Based on kinematic model (5), the error system of UGV is obtained as

$$
\left\{ \begin{array} { l l } { \dot { e } _ { x g } = \omega e _ { y g } - v + v _ { r } \cos ( e _ { \theta g } ) } \\ { \dot { e } _ { y g } = - \omega e _ { x g } + v _ { r } \sin ( e _ { \theta g } ) } \\ { \dot { e } _ { \theta g } = \omega _ { r g } - \omega _ { g } } \end{array} \right.
$$

Based on the error system (13), the kinematic controller is designed as follows

$$
\eta _ { K g } = \left[ \begin{array} { c c } { v _ { K } } \\ { \omega _ { K } } \end{array} \right] \left[ \begin{array} { c c } { v _ { r } \mathrm { c o s } ( e _ { \theta g } ) + k _ { x } e _ { x g } } \\ { \omega _ { r } + \frac { k _ { y } v _ { r } e _ { y g } } { \sqrt { 1 + e _ { x g } ^ { 2 } + e _ { y g } ^ { 2 } } } + k _ { \theta } \mathrm { s i n } ( e _ { \theta } ) } \end{array} \right]
$$

where $v _ { r }$ and $\omega _ { r }$ are reference linear velocity and the reference angular velocity, respectively. The inverse kinematic model of the UGV is given as

$$
\left[ \begin{array} { c } { \omega _ { r } } \\ { \omega _ { l } } \end{array} \right] = \left[ \begin{array} { c c } { \frac { 1 } { r } } & { \frac { \lambda d _ { w } b } { 2 r } } \\ { \frac { 1 } { r } } & { \frac { - \lambda d _ { w } b } { 2 r } } \end{array} \right] \left[ \begin{array} { c } { v _ { g } } \\ { \omega _ { g } } \end{array} \right]
$$

let desired speed of the left and right side motors be $\omega _ { l K }$ and $\omega _ { r K }$ , the motor speed error system is expressed as

$$
\left\{ \begin{array} { l l } { e _ { i } = \omega _ { i K } - \omega _ { i } } \\ { \dot { e } _ { i } = \dot { \omega } _ { i K } - \tau _ { i } / I _ { i } } \end{array} \right.
$$

where $I _ { i }$ are the moment of inertia of each wheel, $\tau _ { i }$ are the drive motor torque for each wheel, $i \in \{ 1 , 2 , 3 , 4 \}$ . Based on the fal function, the following integral sliding mode surface is chosen as

$$
s _ { i g } = e _ { i } + \xi _ { 1 i } \int _ { 0 } ^ { t } \mathrm { f a l } ( e _ { \epsilon } ) d _ { \epsilon }
$$

where $\xi _ { 1 i }$ is an adjustable parameter, the fal function takes the following form

$$
\mathsf { f a l } ( \varrho ( t ) , \vartheta , \delta ) = \left\{ \begin{array} { l l } { \varrho ( t ) / \delta ^ { 1 - \vartheta } , } & { | \varrho ( t ) | \leq \delta } \\ { | \varrho ( t ) | ^ { \vartheta } \operatorname { s i g n } ( \varrho ( t ) ) , } & { | \varrho ( t ) | > \delta } \end{array} \right.
$$

The convergence rate of the sliding mode surface (17) is chosen as $\begin{array} { r } { \dot { s _ { i } } = - \xi _ { 2 i } \mathrm { s i g n } ( s _ { i } ) } \end{array}$ , where $\xi _ { 2 i } > 0$ is an adjustable parameter, the integral sliding mode controller is as follows

$$
\tau _ { i g } = I _ { i } ( \dot { \omega } _ { i K } + \xi _ { 1 i } \mathrm { f a l } ( e _ { i } ) + \xi _ { 2 i } \mathrm { s i g n } ( s _ { i } ) )
$$

B. Dual closed-loop control of USV

Similar to the UGV, the dual closed-loop control strategy is also designed for the USV. According to (12), the error system of USV in the vessel coordinate system is obtained as

$$
\left\{ \begin{array} { l l } { \dot { e } _ { x s } = - u ( t ) + u _ { r } \mathrm { c o s } ( e _ { \theta s } ) - v _ { r } \mathrm { s i n } ( e _ { \theta s } ) + w e _ { y s } } \\ { \dot { e } _ { y s } = - v ( t ) + u _ { r } \mathrm { s i n } ( e _ { \theta s } ) - v _ { r } \mathrm { c o s } ( e _ { \theta s } ) - w e _ { x s } } \\ { \dot { e } _ { \theta s } = w _ { r } - w } \end{array} \right.
$$

Based on the error system, the kinematic controller is given as

$$
\eta _ { K s } = \left[ \begin{array} { c } { u _ { k s } } \\ { v _ { k s } } \\ { w _ { k s } } \end{array} \right] \left[ \begin{array} { c } { u _ { r } \cos ( e _ { \theta s } ) - v _ { r } \sin ( e _ { \theta s } ) + k _ { x s } e _ { x s } } \\ { u _ { r } \sin ( e _ { \theta s } ) - v _ { r } \cos ( e _ { \theta s } ) + k _ { y s } e _ { \theta s } } \\ { w _ { r } + k _ { y s } k _ { \theta s } \sin ( e _ { \theta s } ) } \end{array} \right]
$$

where $u _ { k } , v _ { k } , \omega _ { k }$ are the expected longitudinal, lateral, and angular velocities of the USV, respectively, $k _ { x } s , k _ { y } s , k _ { \theta s }$ are positive adjustable parameters. An integral sliding mode control law is designed for the inner loop controller, The integral slide mold surface is designed as

$$
s _ { s } = e _ { v s } + k _ { 1 s } \int _ { 0 } ^ { t } \mathrm { f a l } ( e _ { \epsilon } ) d _ { \epsilon }
$$

where $e _ { v s } = v _ { K s } - v _ { s }$ denotes the velocity error of USV, the sliding mode controller is given as

$$
\tau _ { s } = \frac { 1 } { b _ { 0 } } ( v _ { v } - d _ { v } + k _ { 1 s } \mathrm { f a l } ( e ) + k _ { 2 s } s _ { s } + k _ { 3 s } \mathrm { s i g n } ( s _ { s } ) )
$$

C. ESO design and stability analysis for UAV

A simplified UAV dynamics model is built as (9), containing an external gust disturbance term. A position loop ESO is designed to compensate for the perturbations with the following tracking error system

$$
\left\{ \begin{array} { l l } { \ddot { e } _ { x a } = - \frac { U _ { 1 } } { m _ { a } } ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { c o s } ( \psi ) + \mathrm { s i n } ( \varphi ) \mathrm { s i n } ( \psi ) ) } \\ { \qquad + \ddot { x } _ { d a } + \frac { d _ { x } } { m _ { a } } } \\ { \ddot { e } _ { y a } = - \frac { U _ { 1 } } { m _ { a } } ( \cos ( \varphi ) \mathrm { s i n } ( \theta ) \mathrm { s i n } ( \psi ) - \mathrm { s i n } ( \varphi ) \mathrm { c o s } ( \psi ) ) } \\ { \qquad + \ddot { y } _ { d a } + \frac { d _ { y } } { m _ { a } } } \end{array} \right.
$$

Let $u _ { f 1 } , u _ { f 2 }$ be virtual control inputs for $\mathbf { X }$ -axis and y-axis, respectively, the system state expression can be obtained as

$$
\left\{ \begin{array} { l l } { \ddot { x } _ { a } = u _ { f 1 } + d _ { x } } \\ { \ddot { y } _ { a } = u _ { f 2 } + d _ { y } } \end{array} \right.
$$

Considering that the $\mathbf { X }$ and $\mathsf { y }$ directions are symmetric, the same steps are taken in designing the ESO and only the $\mathbf { X }$ - axis is considered and the extended system is obtained as

$$
\left\{ \begin{array} { l l } { \dot { x } _ { 1 } = u _ { f 1 } + d _ { x } - b _ { 0 } u _ { x } } \\ { \dot { d } _ { x } = h } \end{array} \right.
$$

where $x _ { 1 a } ~ = ~ { \dot { x } } _ { a }$ , $h$ represents the derivative of the wind disturbance in the $\mathbf { X }$ -direction, the NESO is designed as

$$
\left\{ \begin{array} { l } { \dot { z _ { 1 } } = u _ { f 1 } + z _ { 2 } - L _ { 1 } \left| \hat { e } _ { x 1 } \right| ^ { \frac { 1 } { 2 } } \mathrm { s i g n } ( \hat { e } _ { x 1 } ) } \\ { \dot { z _ { 2 } } = - \frac { L _ { 2 } } { 2 } \mathrm { t a n h } ( \beta \hat { e } _ { x 1 } ) } \end{array} \right.
$$

where $z _ { 1 } , z _ { 2 }$ are the estimates of $x _ { 1 }$ and $d _ { x }$ , $\hat { e } _ { x 1 } = z _ { 1 } - x _ { 1 }$ denotes the estimate error, $L _ { 1 } , L _ { 2 }$ are adaptive gains, $L _ { 1 }$ is expressed as

$$
\dot { L } _ { 1 } = \left\{ \begin{array} { l l } { \omega _ { 1 } \sqrt { \frac { l _ { 1 } } { 2 } } \mathrm { s i g n } ( | \hat { e } _ { x 1 } | - \eta ) , } & { L _ { x 1 } > L _ { x m } } \\ { \mu , } & { L _ { x 1 } \leq L _ { x m } } \end{array} \right.
$$

let $L _ { 2 } \ = \ 2 \varepsilon \dot { L } _ { 1 }$ , where $\omega _ { 1 } , l _ { 1 } , \eta , \varepsilon , \mu$ are adjustable positive parameters. Let $\hat { e } _ { x 1 } = z _ { x 2 } - d _ { x }$ , $\hat { e } _ { x 2 }$ denotes the estimation

error of $d _ { x }$ , the observation error system is obtained

$$
\left\{ \begin{array} { l } { \dot { \hat { e } } _ { x 1 } = \hat { e } _ { x 2 } - L _ { 1 } \left| \hat { e } _ { x 1 } \right| ^ { \frac { 1 } { 2 } } \mathrm { s i g n } ( \hat { e } _ { x 1 } ) } \\ { \dot { \hat { e } } _ { x 2 } = - h - \frac { 1 } { 2 } L _ { 2 } \mathrm { t a n h } ( \beta \hat { e } _ { x 1 } ) } \end{array} \right.
$$

Lemma 1. The estimation error system is stable for any initial estimation error if the following inequality holds

$$
L _ { 1 } > \frac { \varepsilon ( 1 + 2 \sigma _ { 2 } ) } { \vartheta } + \frac { \vartheta - \sigma _ { 2 } + 4 \varepsilon ^ { 2 } } { 4 \varepsilon \vartheta }
$$

where $\vartheta$ and $\sigma _ { 2 }$ are any positive number and satisfy the inequality $t > t _ { f }$ , $| \hat { e } _ { 1 } | \le \mu$

Adaptive gains $L _ { 1 } , L _ { 2 }$ satisfy the following inequality

$$
\left\{ \begin{array} { l l } { L _ { 1 } \leq L _ { m } + \omega _ { 1 } t _ { f } \sqrt { \frac { l _ { 1 } } { 2 } } } \\ { L _ { 2 } \leq 2 \varepsilon ( L _ { m } + \omega _ { 1 } t _ { f } \sqrt { \frac { l _ { 1 } } { 2 } } ) } \end{array} \right.
$$

Let $\gamma _ { 1 } = | \hat { e } _ { x 1 } | ^ { \frac { 1 } { 2 } } \operatorname { s i g n } ( \hat { e } _ { x 1 } )$ , $\gamma _ { 2 } = \hat { e } _ { x 2 }$ , it can be concluded that $\hat { e } _ { x 1 } , \hat { e } _ { x 2 }$ converge in finite time if in finite time $\gamma _ { 1 } , \gamma _ { 2 }$ , and there are equations $\left| \gamma _ { 1 } \right| ^ { 2 } = \left| \hat { e } _ { x 1 } \right|$ , $\mathrm { s i g n } ( \gamma _ { 1 } ) = \mathrm { s i g n } ( \hat { e } _ { x 1 } )$ .

Proof. Based on the above process, the Lyapunov function is chosen as

$$
\begin{array} { c } { { V _ { 1 } = \gamma ^ { \top } P \gamma } } \\ { { P = \left[ \begin{array} { c c } { { \vartheta + 4 \varepsilon ^ { 2 } } } & { { - 2 \varepsilon } } \\ { { - 2 \varepsilon } } & { { 1 } } \end{array} \right] } } \end{array}
$$

the derivative of the Lyapunov function is given as

$$
\dot { V } _ { 1 } = - \frac { 1 } { 2 \left| \gamma _ { 1 } \right| } \gamma ^ { \top } Q \gamma
$$

if equation L1 > ε(1+2σ2) $\begin{array} { r } { L _ { 1 } > \frac { \varepsilon ( 1 + 2 \sigma _ { 2 } ) } { \vartheta } + \frac { \vartheta - \sigma _ { 2 } + 4 \varepsilon ^ { 2 } } { 4 \varepsilon \vartheta } } \end{array}$ holds, it is obtained that

$$
\begin{array} { c } { { \displaystyle \dot { V } _ { 1 } \leq - \frac 1 { 2 | \gamma _ { 1 } | } \gamma ^ { \top } Q \gamma \leq - \frac 1 { 2 | \gamma _ { 1 } | } \gamma ^ { \top } \gamma = - \frac \varepsilon { | \gamma _ { 1 } | } \| \gamma \| ^ { 2 } < 0 } } \\ { { \displaystyle V _ { 1 } ^ { \frac 1 2 } \geq \lambda ^ { \frac 1 2 } ( P ) \| \gamma \| > 0 } } \end{array}
$$

The Lyapunov function $V _ { 1 }$ is positive and its derivative $\dot { V _ { 1 } }$ is negative, the error system is bounded and the observer converges according to the Lyapunov method.

# D. Controller design and stability analysis for UAV

An integral terminal sliding mode controller is designed to achieve control performance of a quadrotor under gust disturbances for stable communication relaying to UGV and USV. The following tracking error system is obtained from the extended system (26) as

$$
\left\{ \begin{array} { l l } { \dot { e } _ { 1 a } = e _ { 2 a } } \\ { \dot { e } _ { 2 a } = u + h - \ddot { x } _ { r a } } \end{array} \right.
$$

where $x _ { r a }$ denotes the reference position in $\mathbf { X }$ -direction, $e _ { 1 a } , e _ { 2 a }$ are teh position tracking error and speed tracking error, respectively. In order to achieve precise positional control

of the UAV, the sliding surface is given as

$$
\begin{array} { l } { { \displaystyle s _ { a } = \varepsilon _ { 1 } + k _ { 1 } | e _ { 1 a } | ^ { \lambda _ { 1 } } \mathrm { s i g n } ( e _ { 1 a } ) + k _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } } \mathrm { s i g n } ( e _ { 2 a } ) } } \\ { { \displaystyle ~ + k _ { 3 } \int _ { 0 } ^ { t } e _ { 1 a } ( \tau ) d \tau } } \end{array}
$$

where $k _ { 1 } , \ k _ { 2 }$ and $k _ { 3 }$ are positive adjustable parameters, let $1 < \lambda _ { 2 } < 2$ , $\lambda _ { 1 } > \lambda _ { 2 }$ . A sliding surface accessibility condition is given as

$$
s _ { a } \dot { s } _ { a } \le 0
$$

a reaching law is designed to satisfy the accessibility condition (37), it is shown as

$$
\dot { s } _ { a } = - k _ { 4 } \mathrm { s i g n } ( s _ { a } ) - k _ { 5 } s _ { a }
$$

where $k _ { 4 } , k _ { 5 }$ are positive adjustable parameters. An integral terminal sliding mode controller is designed as

$$
\begin{array} { c } { { u = - z _ { 2 } - \displaystyle \frac { 1 } { k _ { 2 } \lambda _ { 2 } } | e _ { 2 a } | ^ { 2 - \lambda _ { 2 } } \mathrm { s i g n } ( e _ { 2 a } ) F _ { 1 } } } \\ { { - \displaystyle \frac { k _ { 3 } } { k _ { 2 } \lambda _ { 2 } } | e _ { 2 a } | ^ { 1 - \lambda _ { 2 } } e _ { 1 a } - k _ { 4 } \mathrm { s i g n } ( s _ { a } ) } } \\ { { - k _ { 5 } s _ { a } + \ddot { x } _ { r a } } } \end{array}
$$

Theorem 1. Consider the tracking error system with the integral terminal sliding mode controller (39). If there exist $k _ { 2 } > 0 , k _ { 4 } > 0$ and $k _ { 5 } > 0$ , then the tracking error system (35) converges to zero.

Proof. The Lyapunov function is given as

$$
V _ { 2 } = \frac { 1 } { 2 } s _ { a } ^ { 2 }
$$

the derivation of the Lyapunov function (40) yields to

$$
\begin{array} { c } { { \dot { V } _ { 2 } ( s _ { a } ) = k _ { 2 } \lambda _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } - 1 } ( h - z _ { 2 } ) s _ { a } - k _ { 2 } \lambda _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } - 1 } k _ { 5 } s _ { a } ^ { 2 } } } \\ { { - k _ { 2 } \lambda _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } - 1 } k _ { 4 } | s _ { a } | } } \end{array}
$$

the Lyapunov function (41) is rewritten as

$$
\begin{array} { r } { \dot { V } _ { 2 } ( s _ { a } ) \leq - k _ { 2 } \lambda _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } - 1 } k _ { 4 } | s _ { a } | - k _ { 2 } \lambda _ { 2 } | e _ { 2 a } | ^ { \lambda _ { 2 } - 1 } k _ { 5 } s _ { a } ^ { 2 } \leq 0 } \end{array}
$$

which implies that $\dot { V } _ { 2 }$ is negative definite, this completes the proof.

# IV. SIMULATION ANALYSIS

In order to analyze the observation performance of the NESO and the control performance of the SMC proposed in this thesis, path tracking simulations are performed in MATLAB for UAV. Assuming that the UGV and USV in the air-water-ground system are well controlled by default, and the midpoints of their positions are used as reference positions for the UAV, in the form of lemniscate lines. The controller parameters of UAV are given in Table I.

The cascade PID controller is used as the attitude loop controller of the UAV and the trajectory tracking effect and error of the UAV are shown in Fig. 4 and Fig. 5 respectively.

As shown in fig. 5, precise position control is realized in the $\mathbf { X }$ and y directions, with a maximum error of only $0 . 0 7 m$ in the y direction. For the simulation in the $\mathbf { X }$ -direction, the external perturbation is set to be $d _ { x } ( t ) = 1 . 5 \mathrm { s i n } ( 0 . 0 1 5 t ) +$ $2 . 5 \mathrm { t a n h } ( 0 . 0 1 t )$ , and the external perturbation in the y-direction is set to be $d _ { y } ( t ) = 0 . 5 \mathrm { s i n } ( 0 . 0 1 3 t ) + 0 . 5 \mathrm { c o s } ( 0 . 0 1 t )$ . The system control period is 0.01s. The estimated results of ESO are shown in Fig. 6 and Fig. 7.

![](images/59a02fa3888a060bc41d2a1736a1c7deab3efb5688e98b10802456fa4f7dccdc.jpg)  
Fig. 4: Trajectory tracking result of UAV

![](images/e83f55e26630d1bb1469b9060a79100ec50111e02fcfa91c8f158ff538eedee8.jpg)  
Fig. 5: Tracking error result of UAV

![](images/89e569fa065c4cf904f46c41122eb62c9b76ae46bd1481a631407b7aee41fedd.jpg)  
Fig. 6: X-direction disturbance estimation result

TABLE I: Parameters of the integral terminal SMC   

<table><tr><td></td><td>Parameter|k1 k2 k3 k4 k5 λ1 λ2</td></tr><tr><td></td><td>X-direction|1.30 4.50 0.70 2.90 3.30 1.40 1.29</td></tr><tr><td></td><td>Y-direction|1.30 4.50 0.70 2.90 3.30 1.40 1.29</td></tr></table>

![](images/14f487c1082517e0a0c38bb7dae2feba8c8fba73e7ef56672671d4e148780716.jpg)  
Fig. 7: Y-direction disturbance estimation result

It can be seen from Fig. 6 and Fig. 7 that with the ESO estimates the gust disturbance during the simulation process, the terminal integral SMC overcomes the external disturbance and guarantees the position tracking accuracy and effectiveness in the $\mathbf { X }$ , y directions.

# V. CONCLUSION

This paper has presented a nonlinear control strategy for a quadrotor subjected to wind disturbances. The nonlinear control strategy includes a nonlinear ESO and an integral terminal sliding mode controller to deal with wind disturbances. The effectiveness of the nonlinear ESO and the integral terminal sliding mode controller is proved based on Lyapunov methods. In order to complete the surrounding control experiment, an Ackermann vehicle is selected as the ground moving target. By reasonable design and implementation of the airground experiment, the nonlinear control strategy has achieved satisfactory results for the quadrotor in surrounding control.

# REFERENCES

[1] Z. Guo, H. Ren, H. Li, and Q. Zhou, “Adaptive-critic-based eventtriggered intelligent cooperative control for a class of second-order constrained multiagent systems,” IEEE Transactions on Artificial Intelligence, vol. 4, no. 6, pp. 1654–1665, 2023.   
[2] S. Zhang, J. Zhou, D. Tian, Z. Sheng, X. Duan, and V. C. M. Leung, “Robust cooperative communication optimization for multi-uav-aided vehicular networks,” IEEE Wireless Communications Letters, vol. 10, no. 4, pp. 780–784, 2021.   
[3] B. Kada, M. Khalid, and M. S. Shaikh, “Distributed cooperative control of autonomous multi-agent uav systems using smooth control,” Journal of Systems Engineering and Electronics, vol. 31, no. 6, pp. 1297–1307, 2020.   
[4] J. Zhou, D. Tian, Z. Sheng, X. Duan, and X. Shen, “Joint mobility, communication and computation optimization for uavs in air-ground cooperative networks,” IEEE Transactions on Vehicular Technology, vol. 70, no. 3, pp. 2493–2507, 2021.   
[5] Z. Zheng and H. Yi, “Backstepping control design for uav formation with input saturation constraint and model uncertainty,” in 2017 36th Chinese Control Conference (CCC), 2017, pp. 6056–6060.   
[6] Z. Du, H. Zhang, Z. Wang, and H. Yan, “Model predictive formation tracking-containment control for multi-uavs with obstacle avoidance,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 54, no. 6, pp. 3404–3414, 2024.   
[7] T. Yin, Z. Gu, and X. Xie, “Observer-based event-triggered sliding mode control for secure formation tracking of multi-uav systems,” IEEE Transactions on Network Science and Engineering, vol. 10, no. 2, pp. 887–898, 2023.   
[8] L.-X. Xu, H.-J. Ma, D. Guo, A.-H. Xie, and D.-L. Song, “Backstepping sliding-mode and cascade active disturbance rejection control for a quadrotor uav,” IEEE/ASME Transactions on Mechatronics, vol. 25, no. 6, pp. 2743–2753, 2020.   
[9] L. Wei, M. Chen, and S. Shi, “Dynamic event-triggered consensus costbased switching control for uav formation with disturbances,” IEEE Transactions on Intelligent Vehicles, vol. 9, no. 2, pp. 3531–3543, 2024.   
[10] N. Ullah, Y. Mehmood, J. Aslam, A. Ali, and J. Iqbal, “Uavs-ugv leader follower formation using adaptive non-singular terminal super twisting sliding mode control,” IEEE Access, vol. 9, pp. 74 385–74 405, 2021.   
[11] N. P. Nguyen, H. Oh, and J. Moon, “Continuous nonsingular terminal sliding-mode control with integral-type sliding surface for disturbed systems: Application to attitude control for quadrotor uavs under external disturbances,” IEEE Transactions on Aerospace and Electronic Systems, vol. 58, no. 6, pp. 5635–5660, 2022.   
[12] G. Qi, X. Li, and Z. Chen, “Problems of extended state observer and proposal of compensation function observer for unknown model and application in uav,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 52, no. 5, pp. 2899–2910, 2022.   
[13] H. Wang, Z. Zuo, Y. Wang, and H. Yang, “Composite nonlinear pathfollowing control for unmanned ground vehicles with anti-windup eso,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 52, no. 9, pp. 5865–5876, 2022.   
[14] J. Li, G. Zhang, Q. Shan, and W. Zhang, “A novel cooperative design for usv uav systems: 3d mapping guidance and adaptive fuzzy control,” IEEE Transactions on Control of Network Systems, vol. 10, no. 2, pp. 564–574, 2023.
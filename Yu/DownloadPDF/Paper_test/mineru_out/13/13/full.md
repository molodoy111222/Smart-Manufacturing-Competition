# Trajectory Tracking Control for Unmanned Surface Vehicles with Input Quantization

Jie Zheng, Ying Liu, Songyan Yao, Wuquan Li School of Mathematics and Statistics Science, Ludong University, Yantai 264025, P. R. China E-mail: jeeiz77@126.com, lying94 $@$ 126.com, ysy772978438@126.com, sea81 $@$ 126.com

Abstract: In this paper, a trajectory tracking control strategy for unmanned surface vehicles (USVs) with unknown time-variant disturbances is proposed. Firstly, in order to avoid the chattering phenomenon caused by unknown input interference, a hysteresis quantizer is introduced to quantize the input signals to filter out the influence of small fluctuations. Secondly, a disturbance observer is designed to estimate the unknown time-variant disturbances, and a quantized trajectory tracking control strategy based on the disturbance observer is proposed according to the Backstepping technique. Then, the stability of the closed-loop system is proved by using Lyapunov stability theory. Finally, the simulation results verify that the proposed control strategy can make the USV track the desired trajectory.

Key Words: Disturbance observer, Hysteretic quantizer, Backstepping, Unmanned surface vehicle, Trajectory tracking

# 1 Introduction

USVs are a kind of tool for exploring and developing the ocean. Because of their small sizes, easy operations and good flexibilities, they are widely used in various fields of Marine research [1]-[2]. The USVs are more likely to be affected by external disturbances such as wind and waves when sailing on the water surface, which make the USVs deviate from the planned trajectory. Therefore, it is highly essential to investigate the trajectory tracking and control of USVs.

Some researchers tried to design the vehicles trajectory controllers by using simplified linear models and combining traditional methods such as feedforward and linear quadratic Gaussian feedback control [3]. However, the dynamic characteristics of the vehicle in actual operation are very complicated, and its tracking control is highly nonlinear in nature. In recent years, with the rapid development of nonlinear control technology, remarkable progress has been made in applying it to vehicle nonlinear maneuvering mathematical model. For example, [4] proposed an online deep learning control method. And [5] proposed a robust nonlinear model predictive control strategy for trajectory tracking of underactuated autonomous underwater vehicles in a confined workspace. [6] designed an event-triggered adaptive fixedtime fuzzy controller to solve the fixed-time trajectory tracking problem of underactuated USVs. However, the above research results in [4]-[6] do not consider the problem of input quantification.

In the field of control, quantification plays a crucial role. The pioneering works on quantization control for stochastic systems with multiplicative noise are [7]. The quantitative tracking control results for nonlinear systems with unstable linearization are obtained in [8]. However, the above papers do not apply the quantitative problem to the field of vehicles. Quantization is of great significance to the precise control and stable operation of the vehicle, and can avoid the chattering phenomenon caused by unknown input disturbances. [9] proposed a control law design method based on the combination of Backstepping and dynamic surface technologies to solve the problem of maritime communication limitation and quantification of USVs. [10] constructed a general thruster fault model and designed an adaptive quantitative sliding mode fault-tolerant controller. [11] proposed a sliding mode control scheme for autonomous underwater vehicle trajectory tracking control under the quantitative influence of state and control inputs.

Furthermore, the USVs will be subjected to various external disturbances which will seriously affect the tracking accuracies and stabilities of USVs. So it is necessary to design the disturbance observer. Specifically, as demonstrated in [12], based on the theoretical analysis and practical validation, it is more effective to design interference observers by combining extended state observer methodology with highorder sliding mode techniques. [13] used non-singular fast terminal sliding mode and finite time interference observer technology to construct a finite time control scheme.

Inspired by the above research results, this paper studies the USVs trajectory tracking control problem with unknown time-variant disturbances and input quantization. Compared with the above results, this paper has the following contributions: (i) This paper considers the quantization input and introduces a hysteresis quantizer, which can reduce the influence of some small interferences on the control effect, so that the USVs can maintain relatively stable trajectory tracking performance in the face of disturbances. (ii) Through the design of disturbance observer, it can accurately monitor and estimate the external disturbances caused by the complex marine environment, so as to enhance the adaptability and robustness of the USVs control system.

# 2 Problem formulation

Let $\eta = [ x , y , \psi ] ^ { T }$ denote the position of the USVs in the Earth-fixed coordinate frame $( O X _ { o } Y _ { o } )$ [14], where $( x , y )$ represents the position and $\psi \in [ 0 , 2 \pi ]$ is the yaw angle. The velocity vector $\boldsymbol { v } = [ u , v , r ] ^ { T }$ is expressed in the body-fixed frame $( A X Y )$ , where $( u , v )$ represents the linear velocity, and $r$ represents the angular velocity. Therefore, the mathematical model of the USVs can be formulated as follows.

$$
\begin{array} { c } { { \dot { \eta } = R ( \psi ) v , } } \\ { { M \dot { v } = - C ( v ) v - D ( v ) v + q ( \tau ) + \delta . } } \end{array}
$$

where $q ( \tau ) = [ q _ { 1 } ( \tau _ { 1 } ) , q _ { 2 } ( \tau _ { 2 } ) , q _ { 3 } ( \tau _ { 3 } ) ] ^ { T }$ is the quantized control input vector with ${ \boldsymbol { \tau } } = [ \tau _ { 1 } , \tau _ { 2 } , \tau _ { 3 } ] ^ { \mathrm { { T } } }$ the control input vector to be designed, ${ \boldsymbol { \delta } } ( t ) = [ \delta _ { 1 } ( t ) , \delta _ { 2 } ( t ) , \delta _ { 3 } ( t ) ] ^ { T }$ represents the external disturbances.

And $R ( \psi )$ represents the rotation matrix which is defined as

$$
\begin{array} { r } { R ( \psi ) = \left[ \begin{array} { c c c } { c o s ( \psi ) } & { - s i n ( \psi ) } & { 0 } \\ { s i n ( \psi ) } & { c o s ( \psi ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] , } \end{array}
$$

with the property $R ^ { - 1 } ( \psi ) = R ^ { T } ( \psi )$ . Here, $M$ represents the inertia matrix, $C ( \upsilon )$ represents the antisymmetric matrix, and $D ( v )$ is the damping matrix. These matrices are defined in the context as indicated

$$
C ( v ) = \left[ \begin{array} { c c c } { { 0 } } & { { 0 } } & { { c _ { 1 3 } ( v ) } } \\ { { 0 } } & { { 0 } } & { { c _ { 2 3 } ( v ) } } \\ { { - c _ { 1 3 } ( v ) } } & { { - c _ { 2 3 } ( v ) } } & { { 0 } } \end{array} \right] ,
$$

$$
D ( v ) = \left[ \begin{array} { c c c } { d _ { 1 1 } ( v ) } & { 0 } & { 0 } \\ { 0 } & { d _ { 2 2 } ( v ) } & { d _ { 2 3 } ( v ) } \\ { 0 } & { d _ { 3 2 } ( v ) } & { d _ { 3 3 } ( v ) } \end{array} \right] .
$$

In (4)-(5)

$$
\begin{array} { r l } & { m _ { 1 1 } = m - X _ { \dot { u } } , m _ { 2 2 } = m - Y _ { \dot { v } } , m _ { 2 3 } = m x _ { g } - Y _ { \dot { r } } , } \\ & { m _ { 3 2 } = m x _ { g } - N _ { \dot { v } } , m _ { 3 3 } = I _ { z } - N _ { \dot { r } } , } \\ & { c _ { 1 3 } ( v ) = - m _ { 2 2 } v - m _ { 2 3 } r , c _ { 2 3 } ( v ) = m _ { 1 1 } u , } \\ & { d _ { 1 1 } ( u ) = - X _ { \dot { u } } - X _ { | | u | } | u | , } \\ & { d _ { 2 2 } ( v , r ) = - Y _ { v } - Y _ { | v | } | v | - Y _ { | r | v } | r | , } \\ & { d _ { 2 3 } ( v , r ) = - Y _ { r } - Y _ { | v | } | v | - Y _ { | r | r } | r | , } \\ & { d _ { 3 2 } ( v , r ) = - N _ { v } - N _ { | v | } | v | - N _ { | r | v } | r | r | , } \\ & { d _ { 3 3 } ( v , r ) = - N _ { r } - N _ { | v | r } | v | - N _ { | r | r } | r | , } \end{array}
$$

$$
{ \cal M } = \left[ \begin{array} { c c c } { { m _ { 1 1 } } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { m _ { 2 2 } } } & { { m _ { 2 3 } } } \\ { { 0 } } & { { m _ { 3 2 } } } & { { m _ { 3 3 } } } \end{array} \right] ,
$$

where $m$ is the mass of the vehicle, $I _ { z }$ is the moment of inertia, $Y _ { \dot { r } } ~ = ~ N _ { \dot { v } } , X _ { * } , Y _ { * } , N _ { * }$ represent the hydrodynamic parameters acting on the USV.

The reference frame associated with the USV is depicted in Fig 1. Here, design the hysteretic quantizer as follows

![](images/7d97e901fdc7105dfa374e003370e6712265d64876b836cbdc5f583f0f69d37b.jpg)  
Fig. 1: Reference frame

$$
\begin{array} { r } { {  { \mathcal { I } } } _ { i s } ( \tau _ { i } ) = \left\{ \begin{array} { l l } { \tau _ { i k } \mathrm { s g n } ( \tau _ { i } ) , } & { \frac { \tau _ { i k } } { 1 + \alpha _ { 1 } } < | \tau _ { i } | \leq \tau _ { k } , } \\ & { \tau _ { i } < 0 , \mathrm { o r } \tau _ { i } > 0 } \\ & { \tau _ { i k } < 0 , \mathrm { o r } \tau _ { i } > 0 } \\ & { \tau _ { i k } < | \tau _ { i } | \leq \frac { \tau _ { i k } } { 1 - \alpha _ { i } } , } \\ { \tau _ { i k } ( 1 + \alpha _ { i } ) \mathrm { s g n } ( \tau _ { i } ) , } & { \tau _ { i k } < | \tau _ { i } | \leq \frac { \tau _ { i k } } { 1 - \alpha _ { i } } , } \\ & { \tau _ { i } < 0 , \mathrm { o r } \tau _ { i } > 0 } \\ & { \frac { \tau _ { i k } } { 1 - \alpha _ { i } } < | \tau _ { i } | \leq \frac { \tau _ { i k } ( 1 + \alpha _ { i } ) } { 1 - \alpha _ { i } } , } \\ { 0 , } & { 0 \leq | \tau _ { i } | < 1 + \alpha _ { i } , } \\ & { \tau _ { i k } < 0 , \mathrm { o r } \tau _ { i } > 0 } \\ & { \frac { \tau _ { i k } } { \alpha _ { i } } \leq | \tau _ { i } | < \tau _ { s , \mathrm { m i n } } , } \end{array} \right. } \end{array}
$$

where $\tau _ { i k } = \rho _ { i } ^ { 1 - k } \tau _ { i , m i n }$ with integer $k = 1 , 2 , \cdots$ , $i \ =$ $1 , 2 , 3$ and $\tau _ { i , m i n } > 0$ denotes the size of the dead-zone for $q _ { i } ( \tau _ { i } )$ and $0 < \rho _ { i } < 1 , \alpha _ { i } = ( 1 - \rho _ { i } ) / ( 1 + \rho _ { i } )$ .

First of all, note that the hysteretic quantizer $q _ { i } ( \tau _ { i } )$ can be expressed as the sum of two separate parts as follows:

$$
q _ { i } ( \tau _ { i } ) = \tau _ { i } + d _ { i } ,
$$

where $d _ { i }$ represents the nonlinear term, for which, the following lemma holds.

Lemma 1[15]: The nonlinearity $d _ { i }$ satisfies the following inequalities:

$$
\begin{array} { r l r } & { } & { d _ { i } ^ { 2 } \leq \alpha _ { i } ^ { 2 } \tau _ { i } ^ { 2 } , \quad \forall | \tau _ { i } | \geq \tau _ { i , m i n } , } \\ & { } & { d _ { i } ^ { 2 } \leq \tau _ { i , m i n } ^ { 2 } , \quad \forall | \tau _ { i } | \leq \tau _ { i , m i n } . } \end{array}
$$

Assumption $I$ : The rate of change of disturbances is constrained, such that we have the following condition

$$
\lVert \dot { \boldsymbol { \delta } } ( t ) \rVert \leq C _ { z } < \infty ,
$$

where $C _ { z }$ is a nonnegative constant.

Assumption 2: The reference trajectory $\eta _ { d }$ is smooth, and its first time derivative $\dot { \eta } _ { d }$ and second time derivative ${ \ddot { \eta } } _ { d }$ are all bounded.

The control objective of this paper is to design a quantitative control law $\tau$ such that the position and yaw angle $\eta ( t )$ of the USV with unknown time-variant disturbances and quantized control inputs can track the desired trajectory $\eta _ { d } ( t )$ .

# 3 Controller design

This section outlines the design of a disturbance observer for estimating the unknown, time-variant external disturbances described by (1) and (2). Following this, we propose a quantitative trajectory tracking controller for the vehicle, which addresses the control objectives outlined in Section 2.

Design the disturbance observer in the following manner:

$$
\begin{array} { r l } & { \hat { \delta } = \beta + K _ { 0 } M v , } \\ & { \dot { \beta } = - K _ { 0 } \beta - K _ { 0 } [ - D ( v ) v - C ( v ) v } \\ & { \quad \quad + q ( \tau ) + K _ { 0 } M v ] , } \end{array}
$$

where $\hat { \boldsymbol { \delta } } = [ \hat { \delta } _ { 1 } , \hat { \delta } _ { 2 } , \hat { \delta } _ { 3 } ] ^ { T }$ represents the disturbance estimate, $K _ { 0 }$ is a 3-dimensional positive definite matrix, and $\beta$ is a 3- dimensional auxiliary vector used in the intermediate steps.

Let $\tilde { \delta } \ = \ [ \tilde { \delta } _ { 1 } , \tilde { \delta } _ { 2 } , \tilde { \tilde { \delta } } _ { 3 } ] ^ { T }$ denote the estimation error of the disturbance vector $\delta$ , defined as

$$
\tilde { \delta } = \delta - \hat { \delta } .
$$

By combining (2), (11), and (12), we derive

$$
\begin{array} { r l r } { \dot { \hat { \delta } } = \dot { \beta } + K _ { 0 } M v } \\ { \ } & { = - K _ { 0 } \beta - K _ { 0 } [ - D ( v ) v - C ( v ) v + q ( \tau ) + K _ { 0 } M v ] } \\ { \quad } & { \ + K _ { 0 } [ q ( \tau ) + \delta - D ( v ) v - C ( v ) v ] } \\ { \ } & { = - K _ { 0 } \beta - K _ { 0 } [ K _ { 0 } M v - \delta ] } \\ { \ } & { = K _ { 0 } [ \delta - ( \beta + K _ { 0 } M v ) ] } \\ { \ } & { = K _ { 0 } ( \delta - \hat { \delta } ) . } & { ( 1 ^ { \mathcal { L } } } \end{array}
$$

Then, the derivative of (13) is

$$
\dot { \tilde { \delta } } = \dot { \delta } - \dot { \hat { \delta } } = \dot { \delta } - { \cal K } _ { 0 } ( \delta - \hat { \delta } ) = \dot { \delta } - { \cal K } _ { 0 } \tilde { \delta } .
$$

Consider the candidate Lyapunov function given by:

$$
V _ { e } = { \frac { 1 } { 2 } } \tilde { \delta } ^ { T } \tilde { \delta } .
$$

From (15), we get

$$
\dot { V } _ { e } = \tilde { \delta } ^ { T } ( - K _ { 0 } \tilde { \delta } + \dot { \delta } ) = - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \tilde { \delta } ^ { T } \dot { \delta } .
$$

Based on the subsequent complete square inequality:

$$
\tilde { \delta } ^ { T } \dot { \delta } \leq \varepsilon _ { 1 } \tilde { \delta } ^ { T } \tilde { \delta } + \frac { 1 } { 4 \varepsilon _ { 1 } } \dot { \delta } ^ { T } \dot { \delta } ,
$$

where $\varepsilon _ { 1 } > 0$ , (17) can be expressed as

$$
\begin{array} { r l } & { \dot { V } _ { e } \leq - \lambda _ { m i n } ( K _ { 0 } ) \tilde { \delta } ^ { T } \tilde { \delta } + \varepsilon _ { 1 } \tilde { \delta } ^ { T } \tilde { \delta } + \frac { 1 } { 4 \varepsilon _ { 1 } } \dot { \delta } ^ { T } \dot { \delta } } \\ & { \qquad \leq - 2 [ \lambda _ { m i n } ( K _ { 0 } ) - \varepsilon _ { 1 } ] V _ { e } + \frac { C _ { z } ^ { 2 } } { 4 \varepsilon _ { 1 } } } \\ & { \qquad \leq - \gamma V _ { e } + c , } \end{array}
$$

where

$$
\begin{array} { l } { { \displaystyle c = \frac { C _ { z } ^ { 2 } } { 4 \varepsilon _ { 1 } } , } } \\ { { \gamma = 2 [ \lambda _ { m i n } ( K _ { 0 } ) - \varepsilon _ { 1 } ] , } } \\ { { \varepsilon _ { 1 } < \lambda _ { m i n } ( K _ { 0 } ) , } } \end{array}
$$

and in the formulas above, $\lambda _ { m i n } ( \cdot )$ denotes the smallest eigenvalue. The following theorem is then presented.

Theorem $I$ : The disturbance observer described by equations (11) and (12) ensures that the error in disturbance estimation $\ddot { \delta }$ exponentially converges to a region $\Omega _ { \delta }$ .

Proof: By solving (19), we obtain

$$
0 \leq V _ { e } ( t ) \leq \frac { c } { \gamma } + [ V _ { e } ( 0 ) - \frac { c } { \gamma } ] e ^ { - \gamma t } .
$$

From equation (23), it is evident that $V _ { e }$ will exponentially converge to a region $\Omega _ { Q }$ around the origin and ultimately be bounded. The radius of this region is given by

$R _ { Q } = C _ { z } ^ { 2 } / [ 8 \varepsilon ( \lambda _ { m i n } ( K _ { 0 } ) - \varepsilon _ { 1 } ) ]$ . Furthermore, using the definition of $V _ { e }$ , the disturbance estimation error will also exponentially converge to a region $\Omega _ { n }$ ,which is centered at the origin, with a radius $R _ { m } = C _ { z } / [ 2 \sqrt { \varepsilon ( \lambda _ { m i n } ( K _ { 0 } ) - \varepsilon _ { 1 } ) } ]$ .

Remark $^ { l }$ : When $C _ { z } = 0$ , the disturbance is unknown constant disturbance, the disturbance observer exhibits exponential stability. As a result, $\tilde { \delta }$ will decay exponentially to zero. At this time, the disturbance is unknown constant disturbance.

We define the desired trajectory of the vehicle as $\eta _ { d } =$ $[ x _ { d } , y _ { d } , \psi _ { d } ] ^ { T }$ and introduce the following error vectors:

$$
\begin{array} { r } { \eta _ { e } = \eta - \eta _ { d } , } \\ { \chi _ { e } = v - \chi _ { 1 } , } \end{array}
$$

where $\chi _ { 1 }$ represents the stabilization function vector.

The design of the control law will proceed through the subsequent two stages.

Step $^ { l }$ : We design the Lyapunov function candidate as follows:

$$
V _ { 1 } = \frac { 1 } { 2 } \eta _ { e } ^ { T } \eta _ { e } .
$$

The time derivative of $\eta _ { e }$ is given by

$$
\begin{array} { r l } & { \dot { \eta } _ { e } = \dot { \eta } - \dot { \eta } _ { d } } \\ & { \quad = R ( \psi ) v - \dot { \eta } _ { d } } \\ & { \quad = R ( \psi ) \chi _ { e } + R ( \psi ) \chi _ { 1 } - \dot { \eta } _ { d } . } \end{array}
$$

By (27), we get

$$
\begin{array} { r l } & { \dot { V } _ { 1 } = \eta _ { e } ^ { T } \dot { \eta } _ { e } } \\ & { \qquad = \eta _ { e } ^ { T } [ R ( \psi ) \chi _ { 1 } - \dot { \eta } _ { d } ] + \eta _ { e } ^ { T } R ( \psi ) \chi _ { e } . } \end{array}
$$

The vector of stabilization function is chosen as

$$
\chi _ { 1 } = R ^ { - 1 } ( \psi ) ( - C _ { 1 } \eta _ { e } + \dot { \eta } _ { d } ) ,
$$

where $C _ { 1 }$ is a 3-dimensional positive matrix.

By substituting (29) into (28), we obtain

$$
\begin{array} { r l } & { \dot { V } _ { 1 } = \eta _ { e } ^ { T } [ ( - C _ { 1 } \eta _ { e } + \dot { \eta } _ { d } ) - \dot { \eta } _ { d } ] + \eta _ { e } ^ { T } R ( \psi ) \chi _ { e } } \\ & { \qquad = - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \eta _ { e } ^ { T } R ( \psi ) \chi _ { e } . } \end{array}
$$

Step 2: By combining (2) and (25), we derive

$$
\begin{array} { r c l } { { } } & { { } } & { { \dot { \chi } _ { e } = \dot { v } - \dot { \chi } _ { 1 } } } \\ { { } } & { { } } & { { = M ^ { - 1 } [ - C ( v ) v - D ( v ) v + q ( \tau ) } } \\ { { } } & { { } } & { { + \delta - M \dot { \chi } _ { 1 } ] . } } \end{array}
$$

The candidate for the augmented Lyapunov function is to be considered:

$$
V _ { 2 } = V _ { 1 } + \frac { 1 } { 2 } \chi _ { e } ^ { T } M \chi _ { e } + \frac { 1 } { 2 } \tilde { \delta } ^ { T } \tilde { \delta } .
$$

The time derivative of $V _ { 2 }$ is expressed using (15), (30), and (31)

$$
\begin{array} { l } { { \dot { V } _ { 2 } = \dot { V } _ { 1 } + \chi _ { e } ^ { T } M \dot { \chi _ { e } } + \tilde { \delta } ^ { T } \dot { \tilde { \delta } } } } \\ { { \ } } \\ { { \quad = - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \eta _ { e } ^ { T } R ( \psi ) \chi _ { e } + \chi _ { e } ^ { T } [ - C ( v ) v } } \\ { { \quad \ } } \\ { { \quad \quad - D ( v ) v + q ( \tau ) + \delta - M \dot { \chi } _ { 1 } ] + \tilde { \delta } ^ { T } \dot { \tilde { \delta } } } } \\ { { \ \quad = - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \eta _ { e } ^ { T } R ( \psi ) \chi _ { e } + \chi _ { e } ^ { T } [ - C ( v ) v } } \\ { { \quad \ } } \\ { { \quad \qquad - D ( v ) v + q ( \tau ) + \delta - M \dot { \chi } _ { 1 } ] } } \\ { { \ \qquad \quad + \tilde { \delta } ^ { T } \dot { \delta } - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } . } } \end{array}
$$

Let

$$
\begin{array} { c } { { g = R ^ { T } ( \psi ) \eta _ { e } - C ( v ) v - D ( v ) v - M \dot { \chi } _ { 1 } } } \\ { { \qquad + \hat { \delta } + C _ { n } \chi _ { e } + Q \chi _ { e } , } } \end{array}
$$

where $Q = d i a g [ k _ { 1 } , k _ { 2 } , k _ { 3 } ]$ and $C _ { n }$ is a 3-dimensional positive matirx.

By substituting (34) into (33), we have

$$
\begin{array} { r } { \dot { V } _ { 2 } = - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \chi _ { e } ^ { T } g + \chi _ { e } ^ { T } ( \tau + d ) - \chi _ { e } ^ { T } \hat { \delta } + \tilde { \delta } ^ { T } \dot { \delta } } \\ { - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \chi _ { e } ^ { T } \delta - \chi _ { e } ^ { T } C _ { n } \chi _ { e } - \chi _ { e } ^ { T } Q \chi _ { e } , \qquad ( } \end{array}
$$

where

$$
\begin{array} { c } { { \chi _ { e } ^ { T } d = [ \chi _ { e 1 } , \chi _ { e 2 } , \chi _ { e 3 } ] [ d _ { 1 } , d _ { 2 } , d _ { 3 } ] ^ { T } } } \\ { { = \chi _ { e 1 } d _ { 1 } + \chi _ { e 2 } d _ { 2 } + \chi _ { e 3 } d _ { 3 } . } } \end{array}
$$

Then, we can get

$$
\begin{array} { r l r } {  { \chi _ { e i } d _ { i } \leq \alpha _ { i } | \chi _ { e i } \tau _ { i } | + \tau _ { i , m i n } | \chi _ { e i } | } } \\ & { } & { \leq - \alpha _ { i } \chi _ { e i } \tau _ { i } + \frac { 1 } { 4 k _ { i } } \tau _ { i , m i n } ^ { 2 } + k _ { i } \chi _ { e i } ^ { 2 } , } \end{array}
$$

so, we have

$$
\chi _ { e } ^ { T } d \leq - \chi _ { e } ^ { T } K \tau + \tau _ { m i n } ^ { T } P \tau _ { m i n } + \chi _ { e } ^ { T } Q \chi _ { e } ,
$$

$\begin{array} { r } { P = d i a g [ \frac { 1 } { 4 k _ { 1 } } } \end{array}$ , $\frac { 1 } { 4 k _ { 2 } }$ , $\textstyle { \frac { 1 } { 4 k _ { 3 } } } ]$ , $K = d i a g [ \alpha _ { 1 } , \alpha _ { 2 } , \alpha _ { 3 } ]$

By substituting (38) into (35), we get

$$
\begin{array} { r l } & { \dot { V } _ { 2 } \leq - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \chi _ { e } ^ { T } g + \chi _ { e } ^ { T } \tau - \chi _ { e } ^ { T } K \tau } \\ & { \qquad + \tau _ { m i n } ^ { T } P \tau _ { m i n } + \chi _ { e } ^ { T } Q \chi _ { e } - \chi _ { e } ^ { T } \hat { \delta } } \\ & { \qquad + \tilde { \delta } ^ { T } \dot { \delta } - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \chi _ { e } ^ { T } \delta } \\ & { \qquad - \chi _ { e } ^ { T } C _ { n } \chi _ { e } - \chi _ { e } ^ { T } Q \chi _ { e } } \\ & { \leq - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + \chi _ { e } ^ { T } g + \chi _ { e } ^ { T } ( I - K ) \tau } \\ & { \qquad + \tau _ { m i n } ^ { T } P \tau _ { m i n } + \chi _ { e } ^ { T } Q \chi _ { e } - \chi _ { e } ^ { T } \hat { \delta } } \\ & { \qquad + \tilde { \delta } ^ { T } \dot { \delta } - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \chi _ { e } ^ { T } \delta } \\ & { \qquad - \chi _ { e } ^ { T } C _ { n } \chi _ { e } - \chi _ { e } ^ { T } Q \chi _ { e } , } \end{array}
$$

where matrix $I$ is an identity matrix.

So, every component of the control vector $\tau$ is designed as

$$
\tau _ { i } = - \frac { \chi _ { e i } g _ { i } ^ { 2 } } { ( 1 - \alpha _ { i } ) \sqrt { \chi _ { e i } ^ { 2 } g _ { i } ^ { 2 } + \varpi _ { i } ^ { 2 } } } ,
$$

where $\varpi _ { i }$ is a positive design parameter, in which it can be verified that

$$
( 1 - \alpha _ { i } ) \chi _ { e i } \tau _ { i } = - \frac { \chi _ { e i } g _ { i } ^ { 2 } } { \sqrt { \chi _ { e i } ^ { 2 } g _ { i } ^ { 2 } + \varpi _ { i } ^ { 2 } } } \leq \varpi _ { i } - \chi _ { e i } g _ { i } .
$$

Indeed, the above inequality holds since

$$
\begin{array} { c } { \displaystyle - \frac { \chi _ { e i } ^ { 2 } g _ { i } ^ { 2 } } { \sqrt { \chi _ { e i } ^ { 2 } g _ { i } ^ { 2 } + \varpi _ { i } ^ { 2 } } } \leq - \frac { ( \chi _ { e i } g _ { i } ) ^ { 2 } } { | \chi _ { e i } g _ { i } | + \varpi _ { i } } } \\ { < - \frac { ( \chi _ { e i } g _ { i } ) ^ { 2 } - \varpi _ { i } ^ { 2 } } { | \chi _ { e i } g _ { i } | + \varpi _ { i } } } \\ { \leq \varpi _ { i } - \chi _ { e i } g _ { i } , } \end{array}
$$

so we can obtain that

$$
\begin{array} { r } { \chi _ { e } ^ { T } ( I - K ) \tau \leq 3 \varpi - \chi _ { e } ^ { T } g , } \end{array}
$$

where $\varpi = m a x \{ \varpi _ { 1 } , \varpi _ { 2 } , \varpi _ { 3 } \}$

By substituting (43) into (39), it follows that

$$
\begin{array} { r l } & { \dot { V } _ { 2 } \leq - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + 3 \varpi + \tau _ { m i n } ^ { T } P \tau _ { m i n } + \tilde { \delta } ^ { T } \dot { \delta } } \\ & { \qquad - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \chi _ { e } ^ { T } \tilde { \delta } - \chi _ { e } ^ { T } C _ { n } \chi _ { e } . } \end{array}
$$

Considering (18) and the following complete square inequalities:

$$
\begin{array} { c } { { \displaystyle \chi _ { e } ^ { T } \tilde { \delta } \leq \varepsilon _ { 2 } \chi _ { e } ^ { T } \chi _ { e } + \frac { 1 } { 4 \varepsilon _ { 2 } } \tilde { \delta } ^ { T } \tilde { \delta } , } } \\ { { - \chi _ { e } ^ { T } C _ { n } \chi _ { e } \leq - \lambda _ { m i n } ( C _ { n } M ^ { - 1 } ) \chi _ { e } ^ { T } M \chi _ { e } , } } \end{array}
$$

where $\varepsilon _ { 2 } > 0$ , (44) can be expressed as

$$
\begin{array} { l } { { \displaystyle \dot { V } _ { 2 } \leq - \eta _ { e } ^ { T } C _ { 1 } \eta _ { e } + 3 \varpi + \tau _ { m i n } ^ { T } P _ { T m i n } } } \\ { { \displaystyle ~ - \chi _ { e } ^ { T } C _ { n } \chi _ { e } + \varepsilon _ { 1 } \delta ^ { T } \tilde { \delta } + \frac { 1 } { 4 \varepsilon _ { 1 } } \delta ^ { T } \tilde { \delta } } } \\ { { \displaystyle ~ - \tilde { \delta } ^ { T } K _ { 0 } \tilde { \delta } + \varepsilon _ { 2 } \chi _ { e } ^ { T } \chi _ { e } + \frac { 1 } { 4 \varepsilon _ { 2 } } \tilde { \delta } ^ { T } \tilde { \delta } } } \\ { { \displaystyle \leq - \left[ \lambda _ { m i n } ( C _ { n } M ^ { - 1 } ) - \varepsilon _ { 2 } \lambda _ { m a x } ( M ^ { - 1 } ) \right] \chi _ { e } ^ { T } \chi _ { e } } } \\ { { \displaystyle ~ - \lambda _ { m i n } ( C _ { 1 } ) \eta _ { e } ^ { T } \eta _ { e } + 3 \varpi + \tau _ { m i n } ^ { T } P \tau _ { m i n } } } \\ { { \displaystyle ~ - \left[ \lambda _ { m i n } ( K _ { 0 } ) - \frac { 1 } { 4 \varepsilon _ { 2 } } - \varepsilon _ { 1 } \right] \tilde { \delta } ^ { T } \tilde { \delta } + \frac { C _ { 2 } ^ { T } } { 4 \varepsilon _ { 1 } } } . }  \end{array}
$$

Let

$$
\begin{array} { r } { \lambda _ { m i n } ( C _ { n } M ^ { - 1 } ) - \varepsilon _ { 2 } \lambda _ { m a x } ( M ^ { - 1 } ) > 0 , } \\ { \lambda _ { m i n } ( K _ { 0 } ) - \displaystyle \frac { 1 } { 4 \varepsilon _ { 2 } } - \varepsilon _ { 1 } > 0 , } \end{array}
$$

where $\lambda _ { m a x } ( \cdot )$ denotes the largest eigenvalue of a matrix.

Then, we can obtain

$$
\begin{array} { r } { \dot { V _ { 2 } } ( t ) \le - 2 \mu V _ { 2 } ( t ) + \sigma , } \end{array}
$$

where

$$
\begin{array} { c } { { \mu = m i n \{ \lambda _ { m i n } ( C _ { n } M ^ { - 1 } ) - \varepsilon _ { 2 } \lambda _ { m a x } ( M ^ { - 1 } ) , } } \\ { { { } } } \\ { { \lambda _ { m i n } ( C _ { 1 } ) , \lambda _ { m i n } ( K _ { 0 } ) - \displaystyle \frac { 1 } { 4 \varepsilon _ { 2 } } - \varepsilon _ { 1 } \} , } } \\ { { { } } } \\ { { \sigma = 3 \varpi + \displaystyle \frac { C _ { z } ^ { 2 } } { 4 \varepsilon _ { 1 } } + \tau _ { m i n } ^ { T } P \tau _ { m i n } . } } \end{array}
$$

Remark 2: The nonlinear terms of the quantizer in (44) can be eliminated by employing inequalities, thereby mitigating their impact on the system’s stability and achieving enhanced robustness.

Theorem 2: The quantized trajectory control law based on Assumption 2 can ensure that all signals of the controlled system are globally bounded, the actual trajectory can track the desired trajectory and the position tracking error converges to a small neighborhood of zero.

Proof: By solving the inequality (48), we obtain

$$
0 \leq V _ { 2 } ( t ) \leq \frac { \sigma } { 2 \mu } + [ V _ { 2 } ( 0 ) - \frac { \sigma } { 2 \mu } ] e ^ { - 2 \mu t } .
$$

From (49), it is evident that $V _ { 2 } ( t )$ is globally uniformly ultimately bounded. Therefore, $\eta _ { e }$ , $\chi _ { e }$ , and $\tilde { \delta }$ are globally uniformly bounded, as shown in (32). As a result, $\chi _ { 1 }$ and $\upsilon$ are also globally uniformly ultimately bounded. Given that $\eta _ { d }$ and $\delta$ are bounded, it follows that both $\eta$ and $\hat { \delta }$ are also bounded.

By (32) and (49), we have

$$
\| z _ { 1 } \| \leq \sqrt { \frac { \sigma } { \mu } + 2 [ V _ { 2 } ( 0 ) - \frac { \sigma } { 2 \mu } ] e ^ { - 2 \mu t } } .
$$

It follows that for any $\mu _ { z _ { 1 } } > { \sqrt { \sigma / \mu } }$ , there exists a constant $T _ { z _ { 1 } } ~ > ~ 0$ such that $\| z _ { 1 } \| ~ \le ~ \mu _ { z _ { 1 } }$ for all $t ~ > ~ T _ { z _ { 1 } }$ . Consequently, the trajectory tracking error $z _ { 1 }$ of the vehicle will eventually converge to the compact set $\Omega _ { z e } : = \{ z _ { 1 } \in$ $R ^ { 3 } | \| z _ { 1 } \| \leq \mu _ { z _ { 1 } } \}$ . The vehicle’s actual trajectory can accurately track any specified reference trajectory with the desired level of precision. This is achieved by appropriately tuning the design parameters $C _ { 1 }$ , $C _ { n }$ , and $K _ { 0 }$ , which allows the first term on the right-hand side of the inequality to be minimized to an arbitrarily small value. This confirms the validity of Theorem 2.

# 4 Simulation

To assess the effectiveness of the proposed the quantitative control law, CyberShip II was selected for simulation.

Assume that the initial state of the USV is $\eta ( 0 ) ~ =$ $[ 2 , 3 , \pi / 4 ] ^ { T }$ , $\begin{array} { r c l } { \boldsymbol { v } ( 0 ) } & { = } & { [ 0 , 0 , 0 ] ^ { T } } \end{array}$ , The parameter matrices are chosen as $C _ { 1 } ~ = ~ d i a g [ 0 . 0 6 , 0 . 0 6 , 0 . 0 6 ]$ , $\begin{array} { r l } { C _ { n } } & { { } = } \end{array}$ diag[150, 150, 150], $Q = d i a g [ 1 , 1 , 1 ]$ , $K _ { 0 } = d i a g [ 2 , 2 , 2 ]$ , select the following parameters, $\alpha _ { 1 } = \alpha _ { 2 } = \alpha _ { 3 } = 0 . 0 5$ , $\varpi _ { 1 } = \varpi _ { 2 } = \varpi _ { 3 } = 0 . 1$ .

Choosing the reference trajectory as follows:

$$
\begin{array} { l c l } { x _ { d } = 4 ( s i n ( 0 . 0 6 t ) + 1 ) , } \\ { y _ { d } = 3 ( - c o s ( 0 . 0 6 t ) + 1 ) , } \\ { \psi _ { d } = 0 . 0 3 t . } \end{array}
$$

The unknown time-variant disturbance is selected as follows:

$$
\begin{array} { l } { \delta ( t ) = [ \delta _ { 1 } ( t ) , \delta _ { 2 } ( t ) , \delta _ { 3 } ( t ) ] ^ { T } } \\ { = \left[ \begin{array} { c } { 1 . 4 + 1 . 5 s i n ( 0 . 1 t ) + 2 s i n ( 0 . 0 3 t ) } \\ { 2 s i n ( 0 . 0 3 t - \pi / 6 ) - 0 . 9 + 1 . 5 s i n ( 0 . 0 3 t ) } \\ { - s i n ( \pi / 3 + 0 . 0 9 t ) - 4 s i n ( 0 . 0 1 t ) } \end{array} \right] . } \end{array}
$$

The simulation outcomes are depicted in Figs 2-6:

![](images/a82d2c549add7b1683b61bda7c5dc1ef1515935a05f5237670840714523b0b2f.jpg)  
Fig. 2: Reference and actual trajectory under unknown timevariant disturbances

Among them, Fig 2 shows that the proposed quantitative control scheme can enable the USVs to track the given reference trajectory; Fig 3 illustrates the capability of the designed disturbance observer to accurately estimate the unknown time-variant external disturbances; Fig 4 represents the $x , y , \psi$ track tracking image respectively, and it can be seen from the figure that these three components can track the upper reference trajectory respectively. Fig 5 represents the tracking error diagram of the three components, which eventually converges to a small neighborhood of zero with the increase of time, and Fig 6 represents the control inputs $\tau _ { 1 } , \tau _ { 2 } , \tau _ { 3 }$ and quantized control inputs $q _ { 1 } ( \tau _ { 1 } ) , q _ { 2 } ( \tau _ { 2 } ) , q _ { 3 } ( \tau _ { 3 } )$ . From the figures, we can see that the proposed quantized control scheme can save communication resources.

![](images/ba2d2d5bdc3c0b9d9ad33bea76b0e39b1077cb9070e7bf2141f6a8198730e94b.jpg)  
Fig. 3: Unknown time-variant disturbances $\delta _ { 1 } , \delta _ { 2 } , \delta _ { 3 }$ and their estimations $\hat { \delta } _ { 1 } , \hat { \delta } _ { 2 } , \hat { \delta } _ { 3 }$

![](images/723f2bedfc09e3bee88dc2231dc794fd79be58912cc87df10861dc2d5adae2e1.jpg)  
Fig. 4: Position tracking curves

![](images/eb9b81f252549aa499ed71ba7c272ffc24fc449c328ff608c0e623fa7970eb2e.jpg)  
Fig. 5: Position tracking error curves

![](images/5ce0403d68ef442a299cfbd7542b81f595f53867c2639efc3ecc667a2f02e6cc.jpg)  
Fig. 6: Control inputs $\tau _ { 1 } , \tau _ { 2 } , \tau _ { 3 }$ and quantized control inputs $q _ { 1 } ( \tau _ { 1 } ) , q _ { 2 } ( \tau _ { 2 } ) , q _ { 3 } ( \tau _ { 3 } )$ curves

# 5 Conclusion

In this paper, a trajectory tracking strategy based on a disturbance observer is proposed to realize the trajectory tracking control of USVs with unknown time-variant disturbance. In this method, input quantization is considered and hysteresis quantizer is introduced to avoid chattering caused by unknown input interference and a disturbance observer is designed to observe unknown time-variant disturbance, which greatly improves the adaptability and robustness of the system. Simulation results further show that this strategy has good performance of disturbance observation and trajectory tracking. Future research will further expand the method, focusing on solving the complex disturbance suppression problem under the model uncertainty and external unknown disturbance coupling, so as to improve the dynamic performance and robustness of the closed-loop system.

# References

[1] Y. Yang, J. Du, H. Liu, et al, A trajectory tracking robust controller of surface vessels with disturbance uncertainties, IEEE Transactions on Control Systems Technology, 22(4): 1511- 1518, 2013.   
[2] B. Huang, H. Peng, C. Zhang, et al, Distributed optimal coordinated control for unmanned surface vehicles with interleaved periodic event-based mechanism, IEEE Transactions on Vehicular Technology, 73(12): 18073-18086, 2024.   
[3] T. Holzhuter, LQG approach for the high-precision track control of ships, IEE Proceedings-Control Theory and Applications, 144(2): 121-127, 1997.   
[4] Z. Peng, F. Xia, L. Liu, et al, Online deep learning control of an autonomous surface vehicle using learned dynamics, IEEE Transactions on Intelligent Vehicles, 9(2): 3283-3292, 2024.   
[5] S. Heshmati-Alamdari, A. Nikou, D.V. Dimarogonas, Robust trajectory tracking control for underactuated autonomous underwater vehicles in uncertain environments, IEEE Transactions on Automation Science and Engineering, 18(3): 1288- 1301, 2020.   
[6] S. Song, J.H. Park, B. Zhang, et al, Event-triggered adaptive practical fixed-time trajectory tracking control for unmanned surface vehicle, IEEE Transactions on Circuits and Systems II: Express Briefs, 68(1): 436-440, 2020.   
[7] L. Wei, H. Zhang, M. Fu, Quantized control for stochastic system, Proceedings of the 30th Chinese Control Conference. IEEE, 152-157, 2011.   
[8] Y. Liu, W. Li, X. Yao, Quantized tracking control for nonlinear systems with unstable linearization, Science China Information Sciences, 64(7): 179205, 2021.   
[9] W. Li, Y. Wang, J. Ning, et al, Unmanned ship heading tracking control strategy with state quantization and input quantization, Chinese Journal of Ship Research, 19(1): 111-118, 2023.   
[10] L. Hao, H. Zhang, H. Li, et al, Sliding mode fault-tolerant control for unmanned marine vehicles with signal quantization and time-delay, Ocean Engineering, 215: 107882, 2020.   
[11] Y. Yan, S. Yu, Sliding mode tracking control of autonomous underwater vehicles with the effect of quantization, Ocean Engineering, 151: 322-328, 2018.   
[12] J. Guerrero, J. Torres, V. Creuze, et al, Adaptive disturbance observer for trajectory tracking control of underwater vehicles, Ocean Engineering, 200: 107080, 2020.   
[13] N. Wang, H.R. Karimi, H. Li, et al, Accurate trajectory tracking of disturbed surface vehicles: A finite-time control approach, IEEE/ASME Transactions on Mechatronics, 24(3): 1064-1074, 2019.   
[14] T. I. Fossen, Marine Control System, Guidance, Navigation and Control of Ships, Rigs and Underwater Vehicles. Trondheim, Norway, Marine Cyernetics, 2002.   
[15] X. Yu, Y. Lin, Adaptive backstepping quantized control for a class of nonlinear systems, IEEE Transactions on Automatic Control, 62(2): 981-985, 2016.
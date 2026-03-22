# Trajectory Tracking of Unmanned Surface Vehicle based on Terminal Sliding Mode

$1 ^ { \mathrm { s t } }$ Yue Xie School of Automation Chongqing University Chongqing, China xieyue $@$ stu.cqu.edu.cn

$2 ^ { \mathrm { n d } }$ Yunfei Dai School of Automation Chongqing University Chongqing, China yfdai15 $@$ 163.com

$3 ^ { \mathrm { r d } }$ Xin Li School of Automation Chongqing University Chongqing, China lixin971115@163.com

$4 ^ { \mathrm { t h } }$ Qing Chen School of Electrical Engineering Chongqing University of Science and Technology Chongqing, China 2021049@cqust.edu.cn

$5 ^ { \mathrm { t h } }$ Jiemin Yuan   
School of Electrical Information   
Southwest Petroleum University   
Chengdu, China   
jiemyuan@swpu.edu.cn   
$6 ^ { \mathrm { { t h } } }$ Zhipeng Lu   
Xinhua News Agency   
Beijing,China   
luzhipeng25@hotmail.com

Abstract—The tracking problem of the unmanned surface vehicle system is considered in the paper. First, we propose a sliding mode controller (SMC) with nonsingular terminal method to reject the external disturbance. Then, a disturbance observer (DO) is designed to improve the accuracy of the trajectory tracking. Furthermore, the trajectory tracking of the unmanned surface vehicle is realized, then we use Lyapunov stability method to analyze the stability of the tracking error system. Finally, we use simulation to prove the superiority of the proposed method.

Index Terms—Unmanned surface vehicle, terminal sliding mode, disturbance observer

# I. INTRODUCTION

With the development and utilization of the ocean in recent years, unmanned surface vehicles (USVs) play an increasingly important role. Therefore, many researchers are focusing on the trajectory tracking of USVs. The USV system is a classical nonlinear system with external perturbation and uncertainties. Many control theories can be applied to the nonlinear systems, such as robust PID control, adaptive fault-tolerant control, predictive control, SMC and so on. Considering the above proposed control methods, the SMC can suppress the external perturbation and uncertainty of the system well, and has the advantages of fast response.

The SMC method includes linear sliding mode (LSM), integral sliding mode (ISM), terminal sliding mode (TSM), etc. [1]. The chatting phenomenon is inevitable in the LSM based control when the switching rate increases. It is not satisfactory when the USV is moving. An ISM controller is

This work was supported in part by the National Natural Science Foundation of China under grant (No.61991400, No.61991403, No.62273064, No.62250710167, No.61860206008, No.61933012, and No.62203078), in part by the Innovation Support Program for International Students Returning to China under grant (No.cx2022016), and in part by the City-School Partnership Program of Nanchong City under grant (No.SXQHJH025, and No.SXHZ053).

proposed in [2] for the USV system, in which the precise manoeuvring problem is solved upon using the classical sliding mode control through integral terms. The proposed method improves the steady-state accuracy of trajectory tracking, and implements trajectory tracking with modeling uncertainty and external perturbations. The TSM method is proposed in [3], but there exists a singularity problem, that is, the control input needs to be infinite to ensure the accessibility of the SMC surface. The work [4] introduces a non-singular fast TSM control method with adaptive theory. The proposed method achieves finite-time convergence, and solves the singularity problem. Therefore, TSM control method can be used to solve the trajectory tracking of USV. The application of disturbance observer can improve the accuracy of trajectory tracking subject to the system uncertainty and external disturbances. A comprehensive overview of disturbance-observer-based methods can be seen in [5]. The work [6] studies a original method based on DO, but the selection of parameters has certain constraints. In [7], a general systematic approach that does not demand an accurate dynamic model is proposed. Because of the advantage of feedforward control, the disturbance observer can provide fast convergence rate, and effectively reject the disturbance. The vehicle can track the designed trajectory subject to the external disturbances and slow velocity change in [8]. The design method of a finite-time DO is proposed in [9], and the finite-time convergence rate of the DO is proved in [10]. It is noted that the above disturbance observer is applied to the track trajectory in the USV in [11].

This paper deals with the external perturbation of the USVs system, and it is convenient to use the non-singular TSM control method to design controller. The application of disturbance observer ensures better tracking performance than traditional sliding mode controller.

# II. DYNAMIC MODE OF UNMANNED SURFACE VEHICLE

Two coordinate systems are commonly used to describe a vehicle’s motion at sea level: inertial coordinate system and vehicle coordinate system. Vehicles generally have six degrees of freedom when moving at sea, which are pitch, roll, heave, pitch, roll and yaw. For the motion problem of surface vehicles, pitch, roll and heave can be ignored, and only the other three degrees of freedom, namely the horizontal motion, can be studied. In this context, the mathematical model of unmanned surface vehicle motion and dynamics can be presented as follows:

$$
\left\{ \begin{array} { c } { \dot { \eta } = J v } \\ { M \dot { v } + C v + D v = \tau + \tau _ { w } } \end{array} \right.
$$

Namely,

$$
\left[ \begin{array} { c } { \dot { x } } \\ { \dot { y } } \\ { \dot { \psi } } \end{array} \right] = \left[ \begin{array} { c c c } { \cos ( \psi ) } & { - \sin ( \psi ) } & { 0 } \\ { \sin ( \psi ) } & { \cos ( \psi ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { c } { u } \\ { v } \\ { r } \end{array} \right] ,
$$

and

$$
\begin{array} { r l } & { \begin{array} { r } { M = \left[ \begin{array} { c c c } { m _ { 1 1 } } & { 0 } & { 0 } \\ { 0 } & { m _ { 2 2 } } & { 0 } \\ { 0 } & { 0 } & { m _ { 3 3 } } \end{array} \right] , } \end{array} } \\ & { \begin{array} { r } { C + D = \left[ \begin{array} { c c c } { D _ { 1 1 } } & { 0 } & { - m _ { 2 2 } v } \\ { 0 } & { D _ { 2 2 } } & { m _ { 1 1 } u } \\ { m _ { 2 2 } v } & { - m _ { 1 1 } u } & { D _ { 3 3 } } \end{array} \right] , } \end{array} } \\ & { \begin{array} { r } { \tau + \tau _ { w } = \left[ \begin{array} { c c c } { \tau _ { u } + \tau _ { w u } } & & \\ { \tau _ { u v } } & \\ { \tau _ { r } + \tau _ { w r } } \end{array} \right] } \end{array} } \end{array}
$$

where $( x , y )$ is the coordinate shipboard coordinate system (CS) in global CS, $\psi$ is the bow angle of unmanned craft, the angle between the direction of the combined velocity and the axis of the shipboard CS is called the drift angle, and its components are respectively $u$ and $v , r$ is the heading angular velocity, $\eta$ is the coordinate of the origin shipboard coordinate system in geodetic system, $J$ is the transformation matrix from shipboard CS to geodetic CS, $C$ is parameter matrix with Coriolis and centripetal force, $M$ is the matrix parameter with inertial, $D$ is the parameter matrix with damping, $\tau _ { u }$ and $\tau _ { r }$ is the longitudinal thrust and steering torque, respectively; $\tau _ { w u }$ , $\tau _ { w v }$ , and $\tau _ { w r }$ is the disturbance force and torque generated by second-order waves.

For the convenience of controller design,let $T = \eta ^ { - 1 }$ , the dynamic model of unmanned surface vehicle is transformed into:

$$
M T \ddot { \eta } + M \dot { T } \dot { \eta } = \tau + \tau _ { d }
$$

$T$ will be divided into invariant and variable two parts, $T =$ $T _ { 0 } + T _ { 1 }$ . Let $M T _ { 0 } = M _ { 0 }$ , the model can be converted into:

$$
M _ { 0 } \ddot { \eta } + M \dot { T } \dot { \eta } = \tau + \tau _ { d }
$$

where $\tau _ { d } = - M T _ { 1 } \ddot { \eta } - ( C + D ) T \dot { \eta } + \tau _ { w }$ , ${ \boldsymbol { \tau } } = \left[ \begin{array} { l l l } { \tau _ { u } } & { 0 } & { \tau _ { r _ { - } } } \end{array} \right] ^ { T }$ is the control input of the USV, ${ \boldsymbol { \tau } } _ { d } = { \left[ \begin{array} { l l l } { { \boldsymbol { \tau } } _ { d 1 } } & { { \boldsymbol { \tau } } _ { d 2 } } & { { \boldsymbol { \tau } } _ { d 3 } } \end{array} \right] } ^ { T }$ is the lumped perturbation of the USV.

The tracking error is defined as:

$$
\begin{array} { l } { { e _ { 1 } = \eta - \eta _ { d } } } \\ { { e _ { 2 } = \dot { \eta } - \dot { \eta } _ { d } , } } \end{array}
$$

where $\boldsymbol { \eta _ { d } } = \left[ \begin{array} { l l l } { x _ { d } } & { y _ { d } } & { \psi _ { d } } \end{array} \right] ^ { T }$ is the designed trajectory.

The dynamic equation of tracking error is

$$
\begin{array} { r l } & { { \dot { e } } _ { 1 } = e _ { 2 } , } \\ & { { e } _ { 2 } = { \ddot { \eta } } - { \ddot { \eta } _ { d } } } \\ & { \quad = - M _ { 0 } { } ^ { - 1 } M T { \dot { \eta } } - { \ddot { \eta } _ { d } } + M _ { 0 } { } ^ { - 1 } ( \tau + \tau _ { d } ) } \end{array}
$$

The terminal sliding surface is

$$
{ \boldsymbol { S } } = { \dot { \boldsymbol { e } } } _ { 1 } + k _ { 1 } { \boldsymbol { e } } _ { 1 } ^ { \ f _ { 1 } } + k _ { 2 } { \boldsymbol { S } } _ { a u }
$$

where $\begin{array} { r l r } { S } & { { } \mathrm { ~  ~ { ~ \ b ~ = ~ \ b ~ } ~ } } & { \left[ \begin{array} { c c c } { S _ { 1 } } & { S _ { 2 } } & { S _ { 3 } } \end{array} \right] ^ { T } , } \end{array}$ $S _ { a u }$ $[ \begin{array} { c c c } { S _ { a u 1 } } & { S _ { a u 2 } } & { S _ { a u 3 } } \end{array} ] ^ { T } . \stackrel {  } { k } _ { 1 } ~ > ~ 0 , k _ { 2 } ~ > ~ 0 , ~ j $ $f _ { 1 } ~ \geq ~ 1$ are sliding mode surface parameters. $S _ { a u i }$ is as follows, $i = { 1 , 2 , 3 }$

$$
S _ { a u i } = \left\{ \begin{array} { c } { { e _ { 1 i } { } ^ { f _ { 2 } } , \bar { S } _ { i } = 0 \mathrm { o r } \bar { S } _ { i } \neq 0 , | e _ { 1 i } | \geq \varepsilon } } \\ { { c _ { 1 } e _ { 1 i } + c _ { 2 } s i g n ( e _ { 1 i } ) e _ { 1 i } { } ^ { 2 } , \mathrm { o t h e r } } } \end{array} \right.
$$

where $\varepsilon$ is a positive number, $\bar { S } _ { i } ~ = ~ \dot { e } _ { 1 i } + k _ { 1 } ( e _ { 1 i } ) ^ { f _ { 1 } } ~ +$ $k _ { 2 } e _ { 1 i } { } ^ { f _ { 2 } } , f _ { 2 } \ = \ \frac { n } { m } , n$ and $m$ both are positive odd numbers, $\begin{array} { r } { \frac { 1 } { 2 } < k _ { 2 } < 1 , c _ { 1 } \overset { \cdots } { = } ( 2 - k _ { 2 } ) \varepsilon ^ { k _ { 2 } - 1 } , c _ { 2 } = ( k _ { 2 } - 1 ) \varepsilon ^ { k _ { 2 } - 2 } . } \end{array}$ .

The derivative of Equation (7) is

$$
\dot { S } = \dot { e } _ { 2 } + k _ { 1 } f _ { 1 } d i a g ( e _ { 1 } ^ { \ f _ { 1 } - 1 } ) e _ { 2 } + k _ { 2 } \dot { S } _ { a u }
$$

where $\dot { S } _ { a u } = \left[ \begin{array} { l l l } { \dot { S } _ { a u 1 } } & { \dot { S } _ { a u 2 } } & { \dot { S } _ { a u 3 } } \end{array} \right] ^ { T } .$

$$
\dot { S } _ { a u i } = \left\{ \begin{array} { c } { { f _ { 2 } e _ { 1 i } { } ^ { f _ { 2 } - 1 } e _ { 2 i } , \bar { S } _ { i } = 0 \mathrm { o r } \bar { S } _ { i } \not = 0 , | e _ { 1 i } | \geq \varepsilon } } \\ { { c _ { 1 } \dot { e } _ { 1 i } + 2 c _ { 2 } s i g n ( e _ { 1 i } ) e _ { 2 i } { } ^ { 2 } , \mathrm { o t h e r } } } \end{array} \right.
$$

Remark $1 . \ c _ { 1 }$ and $c _ { 2 }$ are chosen to ensure that $S _ { a u i }$ and its derivative are continuous.

Assumption 1. The perturbation $\tau _ { d }$ is a bounded function that satisfies the following conditions:

$$
\| \tau _ { d } \| \le R
$$

where $R$ represents the upper limit of the disturbance.

The design controller is

$$
\tau = \tau _ { e q } + \tau _ { s w }
$$

where $\tau _ { e q }$ is the equivalent control rate, $\tau _ { s w }$ is the switching control rate.

$\tau _ { e q }$ and $\tau _ { s w }$ are respectively expressed as:

$$
\begin{array} { l } { { \tau _ { e q } ~ = ~ M _ { 0 } T \dot { \eta } + M _ { 0 } \ddot { \eta } _ { d } } } \\ { { \qquad - k _ { 1 } f _ { 1 } M _ { 0 } d i a g ( e _ { 1 } { } ^ { f _ { 1 } - 1 } ) e _ { 2 } - k _ { 2 } M _ { 0 } \dot { S } _ { a u } } } \\ { { \tau _ { s w } ~ = ~ - M _ { 0 } ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) - c _ { 5 } s i g n ( S ) } } \end{array}
$$

where $0 < \rho < 1$ , $c _ { 3 } > 0$ , $c _ { 4 } > 0$ , $c _ { 5 } > R$ .

The following analysis shows the tracking error $e _ { 1 } ( t )$ decreases to zero in a finite time.

Theorem 1: Considering the unmanned surface vehicle model(4), Select a non-singular fast TSM surface (7), SMC is (10),(11), then $e _ { 1 }$ will decrease to zero in finite time.

Proof: The whole proof process is divided into arrival stage and sliding stage.

Arrival stage: Select Lyapunov function as following:

$$
V _ { 1 } = \frac { 1 } { 2 } S ^ { T } S
$$

Differentiating $V _ { 1 } ( t )$ yields that

$$
\begin{array} { l c l } { { \dot { V } _ { 1 } } } & { { = } } & { { S ^ { T } \dot { S } } } \\ { { } } & { { = } } & { { S ^ { T } ( \dot { e } _ { 2 } + k _ { 1 } f _ { 1 } d i a g ( e _ { 1 } { } ^ { f _ { 1 } - 1 } ) e _ { 2 } } } \\ { { } } & { { } } & { { + k _ { 2 } \dot { S } _ { a u } ) } } \\ { { } } & { { = } } & { { S ^ { T } ( - M _ { 0 } { } ^ { - 1 } M T \dot { \eta } - \ddot { \eta } _ { d } } } \\ { { } } & { { } } & { { + M _ { 0 } { } ^ { - 1 } ( \tau + \tau _ { d } ) } } \\ { { } } & { { } } & { { + k _ { 1 } f _ { 1 } d i a g ( e _ { 1 } { } ^ { f _ { 1 } - 1 } ) e _ { 2 } + k _ { 2 } \dot { S } _ { a u } ) } } \end{array}
$$

Uniting equation (10),(11) into (13), it is seen that

$$
\begin{array} { c } { { \dot { V } _ { 1 } = S ^ { T } ( - ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) } } \\ { { - { M _ { 0 } } ^ { - 1 } c _ { 5 } s i g n ( S ) + { M _ { 0 } } ^ { - 1 } \tau _ { d } ) } } \end{array}
$$

By combining (9) and (14), it is seen that,

$$
\begin{array} { r l } { \dot { V } _ { 1 } \leq } & { S ^ { T } ( - ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) } \\ { \leq } & { - c _ { 3 } \| S \| ^ { 2 } - c _ { 4 } \| S \| ^ { \rho + 1 } } \\ { = } & { - 2 c _ { 3 } V _ { 1 } - 2 ^ { \frac { \rho + 1 } { 2 } } c _ { 4 } V _ { 1 } ^ { \frac { \rho + 1 } { 2 } } } \end{array}
$$

where $\textstyle { \frac { 1 } { 2 } } \ < \ { \frac { \rho + 1 } { 2 } } \ < \ 1$ , in finite time, state $e _ { 1 }$ can reach the SMC surface.

Sliding stage: When the tracking error state is stabilized to the SMC surface, $S \equiv 0$ and ${ \dot { S } } \equiv 0$ . The dynamic equation of tracking error is

$$
\dot { e } _ { 1 } + k _ { 1 } e _ { 1 } { } ^ { f _ { 1 } } + k _ { 2 } S _ { a u } = 0
$$

There are two possible situations in which the error tracking state approaches zero. In the first case, $| e _ { 1 i } | \ge \varepsilon , i = 1 , 2 , 3$ , the tracking error state approaches along the surface of TSM in finite time. In the second case, $| e _ { 1 i } | < \varepsilon , i = 1 , 2 , 3$ , the tracking error state approaches 0 along the traditional sliding mode surface. Select a relatively small value $\varepsilon$ to ensure that $| e _ { 1 i } | \ge \varepsilon , i = 1 , 2 , 3$ is true, then in the sliding state, the tracking error state will approach 0 along the non-singular fast TSM surface in a finite time. The CS converges to the reference trajectory in a finite time.

IV. DESIGN OF FINITE TIME DO

Assumption 2. The disturbance $\tau _ { d }$ is differentiable of third order and satisfies

$$
\tau _ { d } \leq R
$$

where unknown constant $R < \infty$

By [11], finite-time disturbance observer is designed as:

$$
\begin{array} { r l } & { \dot { z } _ { 0 } = v _ { 0 } + { M _ { 0 } } ^ { - 1 } \tau - { M _ { 0 } } ^ { - 1 } { M T } \dot { \eta } - \ddot { \eta } _ { d } } \\ & { v _ { 0 } = - \lambda _ { 0 } L ^ { \frac { 1 } { 4 } } s i g n ^ { \frac { 3 } { 4 } } ( z _ { 0 } - e _ { 2 } ) + z _ { 1 } } \\ & { \dot { z } _ { 1 } = v _ { 1 } } \\ & { v _ { 1 } = - \lambda _ { 1 } L ^ { \frac { 1 } { 3 } } s i g n ^ { \frac { 2 } { 3 } } ( z _ { 1 } - v _ { 0 } ) + z _ { 2 } } \\ & { \dot { z } _ { 2 } = v _ { 2 } } \\ & { v _ { 2 } = - \lambda _ { 2 } L ^ { \frac { 1 } { 2 } } s i g n ^ { \frac { 1 } { 2 } } ( z _ { 2 } - v _ { 1 } ) + z _ { 3 } } \\ & { \dot { z } _ { 3 } = - \lambda _ { 3 } L s i g n ( z _ { 3 } - v _ { 2 } ) } \end{array}
$$

where $L > 0$ is the finite-time disturbance observer coefficient, $z _ { i } = [ z _ { i 1 } , z _ { i 2 } , z _ { i 3 } ] ^ { T } , i = 0 , 1 , 2 , 3$ , z0, z1, z2, z3 are the estimates of $e _ { 2 } , { M _ { 0 } } ^ { - 1 } \tau _ { d } , { M _ { 0 } } ^ { - 1 } { \dot { \tau } _ { d } } , { M _ { 0 } } ^ { - 1 } { \ddot { \tau } _ { d } }$ , respectively.

The controller is designed as

$$
\tau = \tau _ { e q } + \tau _ { s w 1 }
$$

where

$$
\begin{array} { l } { { \tau _ { e q } ~ = ~ M _ { 0 } T \dot { \eta } + M _ { 0 } \ddot { \eta } _ { d } } } \\ { { \qquad - k _ { 1 } f _ { 1 } M _ { 0 } d i a g ( e _ { 1 } { } ^ { f _ { 1 } - 1 } ) e _ { 2 } - k _ { 2 } M _ { 0 } \dot { S } _ { a u } } } \\ { { \tau _ { s w } ~ = ~ - M _ { 0 } ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) - M _ { 0 } z _ { 1 } } } \end{array}
$$

where the reaching law parameter $\ : 0 < \rho < 1 , c _ { 3 } > 0 , c _ { 4 } > 0 \ :$ .

The following analysis shows that $e _ { 1 } ( t )$ decreases to zero in a finite time.

Theorem $_ { 2 } :$ Consider the model of unmanned surface vehicle (4), design a finite-time DO (18), select a surface of non-singular fast TSM (7), sliding mode controller is (19),(20), then $e _ { 1 }$ will decrease to zero in finite time.

Proof: The whole proof process is divided into arrival stage and sliding stage.

Arrival stage: Select Lyapunov function as following:

$$
V _ { 2 } = \frac { 1 } { 2 } S ^ { T } S
$$

Differentiating $V _ { 2 }$ yields that

$$
\begin{array} { r c l } { { \dot { V } _ { 2 } } } & { { = } } & { { S ^ { T } \dot { S } } } \\ { { } } & { { = } } & { { S ^ { T } ( \dot { e } _ { 2 } + k _ { 1 } f _ { 1 } d i a g ( { e _ { 1 } } ^ { f _ { 1 } - 1 } ) e _ { 2 } + k _ { 2 } \dot { S } _ { a u } ) } } \\ { { } } & { { = } } & { { S ^ { T } ( - M _ { 0 } { } ^ { - 1 } M T \dot { \eta } - \ddot { \eta } _ { d } + M _ { 0 } { } ^ { - 1 } ( \tau + \tau _ { d } ) } } \\ { { } } & { { } } & { { + k _ { 1 } f _ { 1 } d i a g ( { e _ { 1 } } ^ { f _ { 1 } - 1 } ) e _ { 2 } + k _ { 2 } \dot { S } _ { a u } ) } } \end{array}
$$

Uniting equation(19),(20) into (22), it is seen that

$$
\begin{array} { l } { { \dot { V } _ { 2 } ~ = ~ S ^ { T } ( - ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) } } \\ { { ~ - z _ { 1 } + M _ { 0 } { } ^ { - 1 } \tau _ { d } ) } } \end{array}
$$

The error variables used are as follows

$$
\begin{array} { r l } & { \theta _ { 0 } = z _ { 0 } - e _ { 2 } } \\ & { \theta _ { 1 } = z _ { 1 } - M _ { 0 } ^ { - 1 } \tau _ { d } } \\ & { \theta _ { 2 } = z _ { 2 } - M _ { 0 } ^ { - 1 } \dot { \tau } _ { d } } \\ & { \theta _ { 3 } = z _ { 3 } - M _ { 0 } ^ { - 1 } \ddot { \tau } _ { d } } \end{array}
$$

Combined with the finite-time DO (18) and (24), the error dynamics of the DO are:

$$
\begin{array} { r l } & { \dot { \theta } _ { 0 } = - \lambda _ { 0 } L ^ { \frac { 1 } { 4 } } s i g n ^ { \frac { 3 } { 4 } } ( z _ { 0 } - e _ { 2 } ) + z _ { 1 } - { M _ { 0 } } ^ { - 1 } { \tau _ { d } } } \\ & { \quad = - \lambda _ { 0 } L ^ { \frac { 1 } { 4 } } s i g n ^ { \frac { 3 } { 4 } } ( \theta _ { 0 } ) + \theta _ { 1 } } \\ & { \dot { \theta } _ { 1 } = - \lambda _ { 1 } L ^ { \frac { 1 } { 3 } } s i g n ^ { \frac { 2 } { 3 } } ( z _ { 1 } - v _ { 0 } ) + z _ { 2 } - { M _ { 0 } } ^ { - 1 } \dot { \tau } _ { d } } \\ & { \quad = - \lambda _ { 1 } L ^ { \frac { 1 } { 3 } } s i g n ^ { \frac { 3 } { 3 } } ( \theta _ { 1 } - \dot { \theta } _ { 0 } ) + \theta _ { 2 } } \\ & { \dot { \theta } _ { 2 } = - \lambda _ { 2 } L ^ { \frac { 1 } { 2 } } s i g n ^ { \frac { 1 } { 2 } } ( z _ { 2 } - v _ { 1 } ) + z _ { 3 } - { M _ { 0 } } ^ { - 1 } \dot { \tau } _ { d } } \\ & { \quad = - \lambda _ { 2 } L ^ { \frac { 1 } { 2 } } s i g n ^ { \frac { 1 } { 2 } } ( \theta _ { 2 } - \dot { \theta } _ { 1 } ) + \theta _ { 3 } } \\ & { \dot { \theta } _ { 3 } = z _ { 3 } - M _ { 0 } - \dot { \tau } _ { d } ^ { - 1 } } \\ & { \quad = - \lambda _ { 3 } L s i g n ( \theta _ { 3 } - \dot { \theta } _ { 2 } ) - { M _ { 0 } } ^ { - 1 } \dot { \tau } _ { d } } \end{array}
$$

By [11], using the observation error $\theta _ { 1 } , \theta _ { 2 } , \theta _ { 3 } , \theta _ { 4 }$ can be stabilized in a finite time, as shown below

$$
\begin{array} { l } { { z _ { 0 } \equiv e _ { 2 } , z _ { 1 } \equiv M _ { 0 } { } ^ { - 1 } \tau _ { d } , } } \\ { { z _ { 2 } \equiv M _ { 0 } { } ^ { - 1 } \dot { \tau } _ { d } , z _ { 3 } \equiv M _ { 0 } { } ^ { - 1 } \ddot { \tau } _ { d } , \forall t \geq T _ { 1 } } } \end{array}
$$

where $0 < T _ { 1 } < \infty$ . Combining (23) and (26), we can get

$$
\begin{array} { c } { { \dot { V } _ { 2 } \leq S ^ { T } ( - ( c _ { 3 } S + c _ { 4 } s i g n ^ { \rho } ( S ) } } \\ { { \leq - c _ { 3 } \| S \| ^ { 2 } - c _ { 4 } \| S \| ^ { \rho + 1 } } } \\ { { = - 2 c _ { 3 } V _ { 2 } - 2 ^ { \frac { \rho + 1 } { 2 } } c _ { 4 } V _ { 2 } ^ { \frac { \rho + 1 } { 2 } } } } \end{array}
$$

where $\textstyle { \frac { 1 } { 2 } } < { \frac { \rho + 1 } { 2 } } < 1$ . The tracking error state can approach the SMC surface in a finite time.

In the sliding stage, the tracking error state will approach zero along the non-singular fast TSM surface. The CS can approach to the reference trajectory in a finite time. The proof is completed.

# V. SIMULATION

In this section, the proposed control method is verified to demonstrate the USV tracking performance through a comparative simulation, and to indicate the influence of disturbance observer.

# A. Non-singular fast TSM control based on finite-time DO

The physical parameters are set as $m _ { 1 1 } = m _ { 1 2 } = 2 0 0 0 k g$ , $m _ { 3 3 } = 3 2 0 0 k g \cdot m$ , $D _ { 1 1 } \ = \ D _ { 2 2 } \ = \ 1 0 0 N \cdot s / m$ , $D _ { 3 3 } =$ $1 0 0 N \cdot s$ .

The designed trajectory $\eta _ { d } ( t )$ is selected as:

$$
\begin{array} { l } { x _ { d } = 3 \cos ( 0 . 1 t ) } \\ { y _ { d } = 3 \sin ( 0 . 1 t ) } \\ { \psi _ { d } = \pi / 3 } \end{array}
$$

The CS starting point is set as $\eta ( 0 ) = \left[ 2 , 1 , \pi / 4 \right] ^ { T }$ , $\dot { \eta } ( 0 ) =$ $[ 0 , 0 , 0 ] ^ { T }$ , and $\ddot { \eta } ( \bar { 0 } ) ~ = ~ { [ 0 , 0 , 0 ] } ^ { T }$ . The perturbation $\tau _ { w }$ is set as $\tau _ { w } = [ 1 + 3 0 \cos ( 0 . 1 t ) , 3 0 \cos ( 0 . 1 t ) , 0 . 1 + \sin ( 0 . 1 t ) ]$ . The parameters of the non-singular fast TSM controller are chosen as follows: $k _ { 1 } ~ = ~ 1$ , $k _ { 2 } ~ = ~ 1$ , $f _ { 1 } = { \frac { 9 } { 7 } }$ , $f _ { 2 } = { \frac { 9 } { 7 } }$ , $\varepsilon \ = \ 0 . 1$ . The parameters of the finite-time DO are chosen as follows: $\lambda _ { 0 } = 2$ , $\lambda _ { 1 } = 2$ , $\lambda _ { 2 } = 1$ , $\lambda _ { 3 } = 1$ , $L = 0 . 0 2$ . Select other parameters as follows: $c _ { 3 } = 0 . 1$ , $c _ { 4 } = 0 . 1$ .

![](images/1abdc8dc0e161f380c29428d66ae63595509224bf4df0700ea7b3c3bf74013b5.jpg)  
Fig. 1. The error of the trajectory.

![](images/a4783fb0e6e647a840ccb1f1f95be50dd3257201660a452d40bf673d8743e710.jpg)  
Fig. 2. Trajectory tracking of the USV.

![](images/0c27cc5aad391c151a71c8371aa2287d404e08f713ead4653a7e56af0e9d2ad6.jpg)  
Fig. 3. The output of the finite-time DO.

Fig.1–Fig.3 are the simulation results. Fig. 1 shows that the tracking error can rapidly converge to zero within 10s, and there is no obvious and sharp fluctuation in the convergence process. This proves that the controller designed in this paper can make the unmanned surface vehicle system obtain excellent dynamic and steady performance. Fig. 2 shows that the controller designed in this paper can make the system have a particularly fast tracking speed, in addition, high tracking accuracy and robustness are also obvious. As can be seen from Fig. 3, the DO we designed can also identify external disturbances in a short time with good accuracy. Moreover, the process was completed within a limited time frame.

# B. Non-singular fast TSM control

The parameter of the non-singular fast TSM controller is consistent with Simulation A, and the finite-time DO is not applied.

Fig.4–Fig.5 are the simulation results. Comparing the Fig.4 with the Fig.1, it shows that there exists error in trajectory tracking of unmanned surface vehicle without compensation mechanism. Comparing the Fig.5 with the Fig.2, it is clear that the tracking performance of the CS is poor without the disturbance observer. Even if the target trajectory is tracked for a short time, it will be separated after a period of time.

A more serious situation appears in the tracking of direction angle. If the perturbation observer designed in this paper is not used, the error of the USV will be quite huge, and it can almost be regarded as unable to complete the tracking task.

![](images/a96ece22c0012dcccc943f707b5c39eceb91d50fd6526ca8047698659d35fd1c.jpg)  
Fig. 4. The error of the trajectory without disturbance observer.

![](images/3ea74e540ad997a52f01da245f49a50533c6e9006e34c56ca7c86c751fdb889f.jpg)  
(a) Trajectory tracking of $X$ axis without disturbance observer

![](images/e8988419d37ce186a9fa33d49d30596035b23b2a4a1577daf26242aa75b735c0.jpg)  
(b) Trajectory tracking of $Y$ axis without disturbance observer

![](images/508210347d6e86a40a9384bf1c8ea39b61d7c50fe9491188a75dc63ecd26f759.jpg)  
Fig. 5. Trajectory tracking of the USV without disturbance observer.

# VI. CONCLUSION

In this paper, a control strategy combining non-singular fast TSM control technique and finite-time DO method is designed for unmanned surface vehicle system with external disturbance. The proposed controller can ensure that the unmanned surface vehicle system can track the proposed target trajectory. The simulations show that the unmanned surface vehicle CS can achieve good transient performance and steady-state tracking accuracy under the joint action of the controller and the finite-time DO designed in this paper, while the tracking performance of the system will deteriorate significantly if the observer is not used. This proves the effectiveness of the proposed controller and strategy.

# REFERENCES

[1] S. He, D. Lin, and J. Wang, “Chattering-free adaptive fast convergent terminal sliding mode controllers for position tracking of robotic manipulators,” Proceedings of the Institution of Mechanical Engineers, vol. 230, no. 4, pp. 514–526, 2016.   
[2] M. Kim, H. Joe, J. Kim, and S-C. Yu, “Integral sliding mode controller for precise manoeuvring of autonomous underwater vehicle in the presence of unknown environmental disturbances,” International Journal of Control, vol. 88, no. 10, pp. 2055–2065, 2015.   
[3] M. Zhihong, A. P. Paplinski, and H. R. Wu, “A robust MIMO terminal sliding mode control scheme for rigid robotic manipulators,” IEEE transactions on automatic control, vol. 39, no. 12, pp. 2464–2469, 1994.   
[4] L. Qiao, and W. Zhang, “Trajectory tracking control of AUVs via adaptive fast nonsingular integral terminal sliding mode control,” IEEE Transactions on Industrial Informatics, vol. 16, no. 2, pp. 1248–1258, 2019.   
[5] W. H. Chen, J. Yang, L. Guo, and S. Li, “Disturbance-observerbased control and related methods–An overview,” IEEE Transactions on industrial electronics, vol. 63, no. 2, pp. 1083–1095, 2015.   
[6] W. H. Chen, “Disturbance observer based control for nonlinear systems,” IEEE/ASME transactions on mechatronics, vol. 9, no. 4, pp. 706–710, 2004.   
[7] A. Mohammadi, M. Tavakoli, H. J. Marquez, and F. Hashemzadeh, “Nonlinear disturbance observer design for robotic manipulators,” Control Engineering Practice, vol. 21, no. 3, pp. 253–267, 2013.   
[8] A. Mohammadi, H. J. Marquez, and M. Tavakoli, “Disturbance observerbased trajectory following control of nonlinear robotic manipulators,” Proceedings of the 23rd CANCAM, pp. 5–9, 2011.   
[9] A. Levant, “Higher-order sliding modes, differentiation and outputfeedback control,” International journal of Control, vol. 76, no. 9-10, pp. 924–941, 2003.   
[10] K. Lu, and Y. Xia, “Adaptive attitude tracking control for rigid spacecraft with finite-time convergence,” Automatica, vol. 49, no. 12, pp. 3591– 3599, 2013.   
[11] X. Yang, J. Yan, C. Hua , and X. Guan, “Trajectory tracking control of autonomous underwater vehicle with unknown parameters and external disturbances,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 51, no. 2, pp. 1054–1063, 2019.
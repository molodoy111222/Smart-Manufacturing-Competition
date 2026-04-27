# LPV modeling and gain scheduling H infinity control of ball screw with varying dynamics

Peng Deng   
State Key Laboratory of Mechanical   
Transmission & College of Mechanical   
and Vehicle Engineering   
Chongqing University   
Chongqing, China   
pengdeng@cqu.edu.cn   
Jianhui Zhang   
State Key Laboratory of Mechanical   
Transmission & College of Mechanical   
and Vehicle Engineering   
Chongqing University   
Chongqing, China   
zhangjianhuileo@163.com   
Renjie Zhou   
State Key Laboratory of Mechanical   
Transmission & College of Mechanical   
and Vehicle Engineering   
Chongqing University   
Chongqing, China   
rjzhou666@163.com   
Zhijiang Xie\*   
State Key Laboratory of Mechanical   
Transmission & College of Mechanical   
and Vehicle Engineering   
Chongqing University   
Chongqing, China   
xie@cqu.edu.cn   
Chao Chen\*   
College of Computer Science   
Chongqing University   
Chongqing, China   
cschaochen@cqu.edu.cn   
Tao Huang\*   
State Key Laboratory of Mechanical   
Transmission & College of Mechanical   
and Vehicle Engineering   
Chongqing University   
Chongqing, China   
thuang@cqu.edu.cn

Abstract—Ball screw drive (BSD) is a precision transmission mechanism widely used in high-precision positioning or tracking system. The dynamic behavior of BSD varies with position and load, which causes tracking errors and poor robustness. Therefore, this paper proposes a polytopic linear parameter varying (LPV) model to express the varying dynamic behavior of BSD. Based on the polytopic LPV model, an LPV gain schedule (GS) H infinity controller is proposed for the BSD with varying dynamics. Finally, simulation experiments of trajectory tracking comparison are conducted. The results demonstrate that the proposed polytopic LPV modeling and GS H infinity control are effective in achieving accurate trajectory tracking and excellent robustness.

Keywords—polytopic LPV, ball screw drive, gain scheduling, H infinity synthesis, trajectory tracking.

# I. INTRODUCTION

High-speed transmission mechanism is the core of productivity and part quality improvement in manufacturing industry [1, 2, 3]. BSD is one of the most used high-speed transmission mechanisms, which can achieve micron-level accuracy by converting rotary motion of the motor into linear motion of the nut-driven workpiece stage [4, 5]. In practice, the dynamics of BSD are continuously changing with the variation of workpiece stage position and load during the movements. Two key reasons are as follows: (1) Variation of the workpiece stage position changes the payload length and mass distribution of the ball screw shaft. (2) Variation of workpiece stage load mass changes the force on the BSD. The varying dynamics of BSD cause significant tracking error and poor robustness of the control system. Consequently, it is crucial to accurately model the variable dynamics, and develop motion control strategies to achieve accurate trajectory tracking performance and improve control system robustness simultaneously [6].

The variable dynamics of BSD mainly depend on the position and load of the workpiece stage [7, 8], which can be modeled as an LPV system [9]. LPV modeling methods of BSD are mainly theoretical modeling and experimental modeling. For theoretical modeling, elastic deformation [10], stiffness variations [11], and transverse deformation [12] are regarded as varying parameters in LPV modeling. For experimental modeling, time-domain and frequency domain identification methods are studied in global or local work conditions [13]. The global identification can obtain the LPV model directly. On the other hand, in the local identification, the final LPV model is obtained by interpolation [14, 15] of the local linear time-invariant (LTI) model. The LPV models mainly divided into gridding-based from, polytopic form, and multiplier based linear fractional transformation (LFT) form, which take different control strategies. For gridding-based form, the complexity of model building and controller implementation increases dramatically with the number of grid dimensions [16]. For the LFT-LPV form, it is more difficult that the mathematical derivation and analysis of the LFT-LPV modeling and control. The LPV system controller design problem is usually translated into solving a set of linear matrix inequalities (LMIs) on the trajectory of the variation of the scheduling variables. System stability and performance can be guaranteed when all LMIs within the parameter variation range are solved. For the polytopic LPV form, the parameters set of it belongs to a multi-vertex convex set, and the analysis of the whole LPV system can be transformed into the analysis of these vertices. Therefore, the problem of solving infinitely LMIs can be reduced to solve finite LMIs at the vertices, which makes the polytopic LPV approach attractive. However, it is still challenging that the building of polytopic model with fewer affine parameters, otherwise it will cause more vertices with more LMIs to solve.

Inspired by above challenges, this paper proposes a polytopic LPV model with only 3 affine parameters and a polytope-based GS $\mathrm { H } _ { \infty }$ control strategy. Specifically, the polytope representations of LPV model are presented. Based on the polytopic LPV model, the LPV GS $\mathrm { H } _ { \infty }$ control strategy is proposed with mixed sensitivity synthesis. Finally, the effective and robustness of the proposed control strategy is verified by simulation compared with the conventional PID controller and $\mathrm { H } _ { \infty }$ controller.

# II. LPV DYNAMICS MODEL OF BSD

This section proposes an LPV modeling approach that can obtain a BSD’s polytopic LPV model with only three variable parameters, which is convenient for the following control synthesis.

# A. LPV transfer function model of BSD

The BSD can be modeled as a single input single output (SISO) LPV transfer function (TF) $G ( { \pmb p } , s )$

$$
G ( p , s ) = { \frac { y ( s ) } { u ( s ) } } = { \frac { R ( p ) } { s ( J _ { e } ( p ) s + B _ { e } ( p ) ) } } + \sum _ { k = 1 } ^ { N } { \frac { P _ { k } ( p ) + Q _ { k } ( p ) s } { s ^ { 2 } + 2 \xi _ { k } ( p ) \omega _ { k } ( p ) s + \omega _ { k } ( p ) ^ { 2 } } }
$$

where the $u$ and $y$ are input and output, respectively, the $J _ { e } ( \pmb { p } )$ and $B _ { e } ( { \pmb p } )$ are the moment of inertia and viscous damping for the rigid body mode respectively, $\xi _ { k } ( p )$ and $\omega _ { k } ( \pmb { p } )$ are damping ratio and natural frequency of the $k$ -th flexible mode respectively, and the integer $N$ is the number of flexible modes of the screw included in the model. $P _ { k } ( \pmb { p } )$ , $Q _ { k } ( \pmb { p } )$ , and $R ( { \pmb p } )$ determine the gain of each mode and the zeroes of the $k$ -th flexible mode. Moreover, $J _ { e } ( { \pmb p } )$ , $B _ { e } ( { \pmb p } )$ , $\xi _ { k } ( p )$ , $\omega _ { k } ( \pmb { p } )$ , $P _ { k } ( \pmb { p } )$ , $Q _ { k } ( \pmb { p } )$ , and $R ( { \pmb p } )$ are varying under different positions $x _ { T }$ and load $m _ { T }$ of workpiece stage. Thus, those variables should be pressed as the functions of ${ \pmb p } =$ $\begin{array} { r l } { [ x _ { T } } & { { } m _ { T } ] } \end{array}$ , which is the scheduling sequence related to the position and load.

In order to obtain the LPV TF model $G ( { \pmb { p } } _ { i } , s )$ with fixed scheduling parameters $\pmb { p } _ { i }$ as accurately as possible, the closedloop identification can be adopted. From [17], considering the first-order flexible mode, the denominator and numerator of (1) are four order and one order, respectively. The (1) can be rewritten as

$$
G ( p _ { i } , s ) = { \frac { k _ { 0 } ( p _ { i } ) \big ( 2 \xi _ { 1 } ( p _ { i } ) \omega _ { 1 } ( p _ { i } ) - \alpha ( p _ { i } ) \big ) s + k _ { 0 } ( p _ { i } ) \omega _ { 1 } ( p _ { i } ) ^ { 2 } } { s \big ( s + \alpha ( p _ { i } ) \big ) \big ( s ^ { 2 } + 2 \xi _ { 1 } ( p _ { i } ) \omega _ { 1 } ( p _ { i } ) s + \omega _ { 1 } ( p _ { i } ) ^ { 2 } \big ) } }
$$

where $\begin{array} { r } { \alpha ( { \pmb p } _ { i } ) = \frac { B _ { e } ( { \pmb p } _ { i } ) } { J _ { e } ( { \pmb p } _ { i } ) } , k _ { 0 } ( { \pmb p } _ { i } ) = - P _ { 1 } ( { \pmb p } _ { i } ) . } \end{array}$

# B. Polytope representation form of LPV model

For obtaining the polytope representation of the LPV model and for the controller synthesis and design, the $G ( { \pmb { p } } _ { i } , s )$ of (2) can be transformed into an LPV modal state space form [18] as

$$
\begin{array} { r } { \int \dot { \mathbf { x } } _ { \mathrm { m } } \left( t \right) = A _ { \mathrm { m } } ( p ) x _ { \mathrm { m } } ( t ) + B _ { \mathrm { m } } ( p ) u ( t ) } \\ { \mathbf { \left[ \begin{array} { l } { \mathbf { \boldsymbol { y } } _ { \mathrm { m } } ( t ) = C _ { \mathrm { m } } ( p ) \mathbf { \boldsymbol { x } } _ { \mathrm { m } } ( t ) + D _ { \mathrm { m } } ( p ) \mathbf { \boldsymbol { u } } ( t ) } \end{array} \right] } } \end{array}
$$

where the ${ \boldsymbol { u } } , { \boldsymbol { y } } ,$ , and $x _ { m }$ are the input, output, and state variable vectors, respectively. The $A _ { m } ( { \pmb { p } } )$ , $B _ { m } ( p )$ , $\pmb { C _ { m } } ( \pmb { p } )$ and $\pmb { D _ { m } } ( \pmb { p } )$ are the system matrices, which include the rigid body mode and $N .$ -th order flexible modes.

The modal state space form of (3) can be transformed as an affine parameter-dependent representation, and the transfer function matrix (TFM) form can be expressed as

$$
\left[ \begin{array} { l l } { A ( p ) - s E ( p ) } & { B ( p ) } \\ { C ( p ) } & { D ( p ) } \end{array} \right] = S _ { 0 } + \sum _ { i = 1 } ^ { k } p _ { i } S _ { i } , S _ { i } = \left[ \begin{array} { l l } { A _ { i } - s E _ { i } } & { B _ { i } } \\ { C _ { i } } & { D _ { i } } \end{array} \right] ( p _ { i } ) .
$$

where $A ( p ) , B ( p ) , C ( p ) , D ( p )$ , and $\pmb { { \cal E } } ( \pmb { p } )$ are affine functions of real parameters $\pmb { p }$ . Moreover, $\pmb { { \cal E } } ( \pmb { p } )$ is nonsingular matrix. $\pmb { p } _ { i } , \pmb { S } _ { 0 }$ , and $\pmb { S } _ { i }$ are the affine parameters, constant system matrix, and variable system matrices, respectively.

Considering that the increase in the number of vertex systems leads to an exponential increase in the difficulty of solving the controller optimization. 3 affine parameters with 8 vertex systems in the affine parameter-dependent representation are considered. The LPV system $P$ can be written as

$$
P = S _ { 0 } + p _ { 1 } S _ { 1 } + p _ { 2 } S _ { 2 } + p _ { 3 } S _ { 3 }
$$

where $p _ { 1 } = 2 \xi _ { 1 } ( \pmb { p } ) \omega _ { 1 } ( \pmb { p } )$ , $p _ { 2 } = \omega _ { 1 } ( \pmb { p } ) ^ { 2 }$ , $p _ { 3 } = k _ { 0 } ( \pmb { p } )$ ,

$$
\begin{array}{c} S _ { 0 } = { [ \begin{array} { l l l l } { 0 } & { 1 } & { 0 } & { 0 } \\ { 0 } & { - \alpha } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 1 } \\ { 0 } & { 0 } & { 0 } & { 0 } \end{array} ] } 0 { [ \begin{array} { l } { 0 } \\ { 0 } \\ { 0 } \\ { 0 } \\ { 0 } \end{array} ] } , S _ { 1 } = { [ \begin{array} { l l l l } { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { - 1 } \end{array} ] } 0  \\ { { [ \begin{array} { l l l l } { 0 } & { 0 } & { 1 } & { 0 } \\ { 1 } & { 0 } & { 1 } & { 0 } \end{array} ] } 0 { [ \begin{array} { l } { 0 } \\ { 0 } \\ { 0 } \end{array} ] } } \end{array} ]  
$$

$$
S _ { 2 } { = } \left[ \begin{array} { c c c c } { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { { - 1 } } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \end{array} \right] , S _ { 3 } { = } \left[ \begin{array} { c c c c } { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } \end{array} \right] 0 ~ 
$$

The polytope representation of the LPV model can be transformed from the affine parameter-dependent representation, as shown in Fig. 1.

![](images/a9e746ba8305271c8bc88a142f69e31587b2be0c6423717f4149396180c48e35.jpg)  
Fig. 1. Affine parameter-dependent to polytope.

The 8 vertex systems of parameter-dependent representation can be mapped into 8 vertex systems of the polytopic model. The TFM of the 8 vertex systems can be expressed as

$$
\left\{ \begin{array} { c } { M _ { 1 } = S _ { 0 } + \underline { { p _ { 1 } } } S _ { 1 } + \underline { { p _ { 2 } } } S _ { 2 } + \underline { { p _ { 3 } } } S _ { 3 } } \\ { M _ { 2 } = S _ { 0 } + \underline { { p _ { 1 } } } S _ { 1 } + \underline { { p _ { 2 } } } S _ { 2 } + \overline { { p _ { 3 } } } S _ { 3 } } \\ { \qquad \cdots } \\ { M _ { 8 } = S _ { 0 } + \overline { { p _ { 1 } } } S _ { 1 } + \overline { { p _ { 2 } } } S _ { 2 } + \overline { { p _ { 3 } } } S _ { 3 } } \end{array} \right.
$$

Where ${ \underline { { { p _ { i } } } } }$ and $\overline { { p _ { i } } }$ are the lower and upper bounds of the parameter $p$ . The polytope representation of the LPV model can be expressed as

$$
\mathrm { { \bf C o } } \left\{ M _ { 1 } , \cdots , M _ { 8 } \right\} = \left\{ \sum _ { i = 1 } ^ { k } \alpha _ { i } M _ { i } \vert \alpha _ { i } \geq 0 , \sum _ { i = 1 } ^ { k } \alpha _ { i } = 1 \right\}
$$

where $M _ { i } = \left[ \begin{array} { c c } { { { \pmb A } _ { i } - { \pmb s } { \pmb E } _ { i } } } & { { { \pmb B } _ { i } } } \\ { { { \pmb C } _ { i } } } & { { { \pmb D } _ { i } } } \end{array} \right]$ , $M _ { 1 } , \cdots , M _ { 8 }$ are given vertex systems and denote the convex hull of $\pmb { C _ { o } } . \pmb { M } _ { i }$ is any signal system in the convex hull of $c _ { o }$ .

# III. POLYTOPE-BASED LPV GS $\mathrm { H } _ { \infty }$ CONTROL

In this section, an LPV GS $\mathrm { H } _ { \infty }$ control strategy for the polytope LPV model is proposed to realize the closed-loop performance, robustness, and robust stability of the BSD.

# A. Control structure of polytope-based $G S H _ { \infty }$

For the typical polytope-based GS feedback control diagram, mixed sensitivity-based $\mathrm { H } _ { \infty }$ control strategy is adopted as shown in Fig. 2. In this figure, $r , \ e , \ u , \ y , \ d$ , and $n$ are reference input, error, and control input, measurement output, external disturbance, and noise signal, respectively. $P ( { \pmb p } )$ and $\pmb { p }$ are the generalized LPV plant and GS parameters, respectively. $z _ { 1 }$ and $z _ { 2 }$ are the performance index vector. $W _ { p } ( s )$ and $W _ { u } ( s )$ are the weight function.

![](images/91e91f53f88bdb91941f99e0b92b346fac971376d358ad3f31710f96be282f74.jpg)  
Fig. 2. $S / K S$ mixed sensitivity-based $\mathrm { H } _ { \infty }$ control diagram

The control objectives of the feedback controller $\pmb { K } ( \pmb { p } )$ can be expressed as follows.

1) Command tracking error is minimized.

2) The control input $u$ ) such as actuator force and torque) is kept within the specified range.

# 3) External disturbance suppression with robust stability

This control framework describes the internal connection between the controller and the model as shown in Fig. 3. In this figure, $W _ { p } ( s )$ and $W _ { u } ( s )$ are the weighting function of sensitivity function $S ( { \pmb p } )$ and controller sensitivity function $R ( { \pmb p } )$ . Moreover, $S ( \pmb { p } )$ is the transfer function between the reference input $r$ and the tracking error $e$ , and $R ( { \pmb p } )$ is the transfer function between the reference input $r$ and the control input $u$ . The sensitivity function $S ( { \pmb p } )$ and controller sensitivity function $R ( { \pmb p } )$ can be expressed as

$$
\left\{ \begin{array} { l l } { S ( p ) = ( I + P ( p ) K ( p ) ) ^ { - 1 } } \\ { R ( p ) = K ( p ) S ( p ) } \end{array} \right.
$$

Weighting function design is an important step in controller design, which can simplify the model analysis process and facilitate controller design. For achieving the command tracking and output interference suppression in a certain frequency domain, it is required that the gain of $S ( { \pmb p } )$ in the corresponding frequency domain is sufficiently small. For $R ( { \pmb p } )$ , robust stabilization of the closed-loop system requires that the controller $\pmb { K } ( \pmb { p } )$ be internally stabilized by

$P ( { \pmb p } )$ . For the two-block control problem, each block can be described as

# B. Polytope-based GS $H _ { \infty }$ weighting function design

Weighting function design is an important step in controller design, which can simplify the model analysis process and facilitate controller design. For achieving the command tracking and output interference suppression in a certain frequency domain, it is required that the gain of $S ( { \pmb p } )$ in the corresponding frequency domain is sufficiently small. For $R ( { \pmb p } )$ , robust stabilization of the closed-loop system requires that the controller $\pmb { K } ( \pmb { p } )$ be internally stabilized by $P ( { \pmb p } )$ . For the two-block control problem, each block can be described as

$$
\left\{ \begin{array} { l l } { \sigma ( S ( p ) ( j \omega ) ) < \displaystyle { \frac { 1 } { \left| W _ { p } ( j \omega ) \right| } } } \\ { \sigma ( R ( p ) ( j \omega ) ) < \displaystyle { \frac { 1 } { \left| W _ { u } ( j \omega ) \right| } } } \end{array} \right.
$$

where $\sigma$ is the maximum singular value of the matrix. The purpose of weighting functions $W _ { p } ( s )$ an $W _ { p } ( s )$ is introduced to penalize the tracking error $e$ and the control signal $u$ . The design of weighting functions should follow the following principles:

1) $W _ { p } ( s )$ : high gain low pass characteristics generally,   
2) $W _ { p } ( s )$ : a small constant.

# C. Polytope-based $G S H _ { \infty }$ synthesis

Based on the abovementioned polytopic LPV model and weighting function, an LPV GS $\mathrm { H } _ { \infty }$ controller designed by standard $\mathrm { H } _ { \infty }$ control synthesis is proposed in this section.

Adopting standard $\mathrm { H } _ { \infty }$ controller design ideology, the generalized LPV plant $\pmb { G } ( \pmb { p } )$ mapping exogenous inputs $\pmb { \omega }$ and control input $u$ to control measured output $y$ are considered, as shown in Fig. 3. In this figure, $\pmb { \omega }$ is consisting of reference signal $r$ , sensor noise $n$ , and disturbance $d$ typically, and $\mathbf { z }$ is the performance output $z _ { 1 }$ and $z _ { 2 }$ to be minimized. $\pmb { K } ( \pmb { p } )$ is the GS $\mathrm { H } _ { \infty }$ controller to be designed, moreover, $\pmb { K } ( \pmb { p } )$ can be considered a component of the robust control system, and absorbed into the interconnection system.

![](images/81435101ce553dfd3d722d915753e3dd6712eb8f2aeb0cc51c8387275c53d663.jpg)  
Fig. 3. Standard structure of $\mathrm { H } _ { \infty }$ control and synthesis

In $\mathrm { H } _ { \infty }$ control synthesis, the controller is synthesized by optimizing the $\mathrm { H } _ { \infty }$ -norm of the weighting function $W _ { p } ( s )$ and $W _ { u } ( s )$ , a transfer function from the exogenous input $\pmb { \omega }$ to the performance output $\mathbf { z }$ can be expressed as

$$
{ \left[ \begin{array} { l } { z } \\ { y } \end{array} \right] } = \pmb { G } ( p ) { \left[ \begin{array} { l } { \omega } \\ { u } \end{array} \right] }
$$

In order to seek an LPV controller guaranteeing quadratic $\mathrm { H } _ { \infty }$ performance $\gamma$ for the closed-loop system, achieving accurate track tracking and improving the robustness of the system. The control input $u$ is defined as

$$
u = K ( p ) y
$$

Then the indicator functions $\mathbf { z }$ and disturbance $\pmb { \omega }$ map is bounded by $\gamma$ .

$$
\left\| \mathbf { z } \right\| _ { 2 } < \gamma \left\| \omega \right\| _ { 2 }
$$

However, there are demanding implementation conditions of the optimal controller. In practice, $\mathrm { H } _ { \infty }$ suboptimal controllers are generally obtained that are very close to the optimal controller in a normative sense. The weighting function satisfies

$$
\left\| F _ { l } ( G ( p ) , K ( p ) ) \right\| _ { \infty } = \left\| \begin{array} { c } { { W _ { p } S ( p ) } } \\ { { W _ { u } K ( p ) S ( p ) } } \end{array} \right\| _ { \infty } = \gamma _ { \mathrm { s o p t } }
$$

where $\gamma _ { s o p t }$ is a positive number and smaller than 1, and the minimum value is in relation to the generalized LPV plants $\pmb { G } ( \pmb { p } )$ . The iterative solution of $\gamma _ { s o p t }$ is obtained by convex solve.

# IV. SIMULATION VERIFICATION

In this section, the proposed polytope LPV modeling and GS $\mathrm { H } _ { \infty }$ control approaches are validated by simulation. A typical BSD is illustrated as Fig. 4. The BSD is driven by rotary motor, leading the table linear motion. To simulate the actual system, the entire simulation was conducted at the sample frequency of $5 \mathrm { k H z }$ .

![](images/1d7d9091b7575fbe5cc6043f0c04aca2ec1508809992775e5906882c05f14a39.jpg)  
Fig. 4. Ball screw drive system.

# A. Polytope-based $G S H _ { \infty }$ controller design

Based on the abovementioned polytopic LPV model and weighting function, an LPV GS $\mathrm { H } _ { \infty }$ controller designed by standard $\mathrm { H } _ { \infty }$ control synthesis is proposed in this section. According to the $S / K S$ mixed sensitivity-based $\mathrm { H } _ { \infty }$ method, the designed weighting functions are as follows:

$$
\begin{array} { l } { \displaystyle { \bigg [ W _ { P } ( s ) = \frac { 1 2 5 0 0 } { s ^ { 2 } + 1 . 2 s + 1 } } } \\ { \displaystyle { W _ { u } ( s ) = 0 . 0 6 } } \end{array}
$$

The LPV GS $\mathrm { H } _ { \infty }$ controller $\pmb { K } ( \pmb { p } )$ for plant $\pmb { G } ( \pmb { p } )$ can be designed using convex solve through LMI. The bode diagram of LPV GS $\mathrm { H } _ { \infty }$ controller $\pmb { K } ( \pmb { p } )$ is shown in the Fig. 5. In this figure, $\boldsymbol { K } _ { 1 } , \cdots , \boldsymbol { K } _ { 8 }$ are state space form of the controller. Moreover, the designed 6-order controller $\pmb { K } ( \pmb { p } )$ is effectively in computationally demanding situations and can achieve realtime control implementation.

![](images/ac7043eff212ced234fc902b8147113484cdf555e8ae1f008a24876fef1e7f8a.jpg)  
Fig. 5. Bode diagram of LPV GS $\mathrm { H } _ { \infty }$ controller.

# B. Trajectory tracking simulation experiment

In the trajectory tracking simulation experiment, the BSD is tested to follow a reference signal that travels $0 . 3 0 \mathrm { ~ m } ,$ forward and then backward. The desired experimental trajectory is the fourth-order type with maximum velocity, maximum acceleration, and maximum jerk of $0 . 2 5 ~ \mathrm { m / s }$ , 1.00 $\mathrm { m } / \mathrm { s } ^ { 2 }$ , and $8 . 0 0 \mathrm { m } / \mathrm { s } ^ { 3 }$ , respectively. The comparison of tracking error of PID control, $\mathrm { H } _ { \infty }$ control, and LPV GS $\mathrm { H } _ { \infty }$ control under the same experimental trajectory are shown in Fig. 6.

![](images/0b83dbc9d8dae675959868ded858741e9786769b76fe1682dda1d18cef85011b.jpg)  
Fig. 6. Tracking error comparison under different control.

The average absolute tracking error, the maximum absolute tracking error, and the root mean square error (RMSE) in the experiments are listed in Table 1. The maximum tracking errors of PID control and $\mathrm { H } _ { \infty }$ control are $0 . 2 2 7 ~ \mathrm { m m }$ and $0 . 1 4 7 \ \mathrm { m m }$ , respectively. While the maximum tracking error of LPV GS $\mathrm { H } _ { \infty }$ control is $0 . 0 6 6 \mathrm { m m }$ , and the maximum experimental tracking error are reduced by about $71 \%$ and $55 \%$ in comparison with the other two control configurations.

The RMSE of LPV GS $\mathrm { H } _ { \infty }$ control is significantly reduced compared with $\mathrm { H } _ { \infty }$ control and PID control, which indicates that the error of LPV GS $\mathrm { H } _ { \infty }$ control is more concentrated. In summary, the experimental results show that LPV GS $\mathrm { H } _ { \infty }$ control has lower tracking error and higher trajectory tracking performance.

TABLE I. TRACKING ERROR OF THREE CONTROL CONFIGURATIONS   

<table><tr><td rowspan=2 colspan=1>Configurations</td><td rowspan=1 colspan=3>Table Column Head</td></tr><tr><td rowspan=1 colspan=1>Averageabs.error(mm)</td><td rowspan=1 colspan=1>Maximumabs.error(mm)</td><td rowspan=1 colspan=1>RMSE (mm)</td></tr><tr><td rowspan=1 colspan=1>PID control</td><td rowspan=1 colspan=1>0.041</td><td rowspan=1 colspan=1>0.227</td><td rowspan=1 colspan=1>0.083</td></tr><tr><td rowspan=1 colspan=1>Hocontrol</td><td rowspan=1 colspan=1>0.037</td><td rowspan=1 colspan=1>0.147</td><td rowspan=1 colspan=1>0.051</td></tr><tr><td rowspan=1 colspan=1>LPV GS Ho</td><td rowspan=1 colspan=1>0.015</td><td rowspan=1 colspan=1>0.066</td><td rowspan=1 colspan=1>0.021</td></tr></table>

# V. CONCLUSION

In this paper, a polytopic LPV model with 3 affine parameters and 8 vertices is first obtained by affine parameterdependent representation. Based on the polytopic LPV model, the LPV GS $\mathrm { H } _ { \infty }$ control strategy is proposed through polytopebased GS representation. Especially, in this control strategy, mixed sensitivity $S / K S$  synthesis with weighting function design is adopted. The GS $\mathrm { H } _ { \infty }$ controller is designed to ensure the global robust quadratic optimal control of the whole LPV system by computing only 8 LMIs. At last, the comparative experiment results validated that the proposed LPV modeling and GS $\mathrm { H } _ { \infty }$ control has higher trajectory tracking accuracy and better robustness. Therefore, the proposed LPV modeling and GS $\mathrm { H } _ { \infty }$ control is effective to solve the variable dynamics problem of BSD and improve the tracking accuracy and robustness simultaneously.

# ACKNOWLEDGMENT

Funding: This work was supported by the National Key R&D Program of China under Grant [2022YFB3206700], and the Independent Research Project of State Key Laboratory of Mechanical Transmission under Grant [SKLMT-ZZKT-2022M06].

# REFERENCES

[1] T. Huang, Y. Kang, S. Du, Q. Zhang, Z. Luo, Q. Tang, and K. Yang, ͆A survey of modeling and control in ball screw feed-drive system,” The International Journal of Advanced Manufacturing Technology, vol. 121, no. 5-6, pp. 2923–2946, 2022.   
[2] Y. Liu, X. Feng, Y. Li, Z. Su, and H. Liu, “Research on displacement fluctuation reduction for hydrostatic lead screw feed system at lowspeed operation under variable loads,” Precision Engineering, vol. 79, pp. 251–263, 2023.   
[3] L. Cao, C.-H. Park, and S.-C. Chung, “Real-time thermal error prediction and compensation of ball screw feed systems via model order reduction and hybrid boundary condition update,” Precision Engineering, vol. 77, pp. 227–240, 2022.   
[4] H. K. Shirvani, Y. Hosseinkhani, and K. Erkorkmaz, “Suppression of harmonic positioning errors in ball-screw drives using adaptive feedforward cancellation,” Precision Engineering, vol. 68, pp. 235– 255, 2021.   
[5] A. Dumanli and B. Sencer, “Optimal high-bandwidth control of ballscrew drives with acceleration and jerk feedback,” Precision Engineering, vol. 54, pp. 254–268, 2018.   
[6] J. Zhang, H. Zhang, C. Du, and W. Zhao, “Research on the dynamics of ball screw feed system with high acceleration,” International Journal of Machine Tools and Manufacture, vol. 111, pp. 9–16, 2016.   
[7] S. Frey, A. Dadalau, and A. Verl, “Expedient modeling of ball screw feed drives,” Production Engineering, vol. 6, no. 2, pp. 205–211, 2012.   
[8] L. Dong and W. Tang, “Hybrid modeling and analysis of structural dynamic of a ball screw feed drive system,” Mechanics, vol. 19, no. 3, pp. 316–323, 2013.   
[9] E. Schulz, P. B. Cox, R. Toth, and H. Werner, “Lpv state-space identification via io methods and efficient model order reduction in comparison with subspace methods,” in 2017 IEEE 56th Annual Conference on Decision and Control (CDC). IEEE, 2017, pp. 3575– 3581.   
[10] X. Zhang, J. Zhang, W. Zhang, T. Liang, H. Liu, and W. Zhao, “Integrated modeling and analysis of ball screw feed system and milling process with consideration of multi-excitation effect,” Mechanical Systems and Signal Processing, vol. 98, pp. 484–505, 2018.   
[11] W. Symens, H. Van Brussel, and J. Swevers, “Gain-scheduling control of machine tools with varying structural flexibility,” CIRP Annals, vol. 53, no. 1, pp. 321–324, 2004.   
[12] L. Zhang, T. Wang, G. Wang, and S. Tian, “Hybrid dynamic modeling and analysis of a ball-screw-drive spindle system,” Journal of Mechanical Science and Technology, vol. 31, pp. 4611–4618, 2017.   
[13] D. Turk, T. Singh, and J. Swevers, “Linear parameter-varying system identification of an industrial ball screw setup,” in 2018 IEEE 15th International Workshop on Advanced Motion Control (AMC). IEEE, 2018, pp. 90–95.   
[14] B. Paijmans, W. Symens, H. Van Brussel, and J. Swevers, “Identification of interpolating affine lpv models for mechatronic systems with one varying parameter,” European Journal of Control, vol. 14, no. 1, pp. 16–29, 2008.   
[15] T. Huang, S. Du, Q. Zhang, and H. Cao, “Modeling method of linear variable parameter dynamic model test of ball screw transmission system,” Journal of Mechanical Engineering, vol. 58, no. 1, pp. 98–106, 2022.   
[16] C. Hoffmann and H. Werner, “A survey of linear parameter-varying control applications validated by experiments or high-fidelity simulations,” IEEE Transactions on Control Systems Technology, vol. 23, no. 2, pp. 416–433, 2014.   
[17] D. J. Gordon and K. Erkorkmaz, “Accurate control of ball screw drives using pole-placement vibration damping and a novel trajectory prefilter,” Precision Engineering, vol. 37, no. 2, pp. 308–322, 2013.   
[18] T. Huang, K. Yang, Y. Zhu, Q. Tang, F. Liu, and Y. Wang, “Pole assignment control of mimo motion systems with flexible structures and its application to an ultraprecision wafer stage,” IEEE/ASME Transactions on Mechatronics, vol. 23, no. 5, pp. 2273–2284, 2018.
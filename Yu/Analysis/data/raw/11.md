# Research on Cooperative Containment Control Strategy of Unmanned Surface Vehicle Formation Based on Fixed Time

$1 ^ { \mathrm { s t } }$ Dongdong Mu College of Marine Electrical Engineering Dalian Maritime University Dalian, China ddmu@dlmu.edu.cn

$2 ^ { \mathrm { n d } }$ Tao Wu College of Marine Electrical Engineering Dalian Maritime University Dalian, China 2461968489@qq.com

$3 ^ { \mathrm { r d } }$ Hao Sun   
Hebei Qinhuangdao Ecological   
Environment Monitoring Cente   
Hebei, China   
1527070377@qq.com   
$4 ^ { \mathrm { t h } }$ Hongbiao Li   
Shanghai Jiao Tong University   
Shanghai, China   
hongbiao.li@keliangtek.com   
$5 ^ { \mathrm { t h } }$ Linlong Shi   
Dalian Maritime University   
City, Country   
linlong.shi@keliangtek.com   
$6 ^ { \mathrm { t h } }$ Shengli Dong   
Shanghai Ship Transport Science   
Research Institute Co., Ltd   
City, Country   
dong.shengli@coscoshipping.com

7th Yao He College of Marine Electrical Engineering Dalian Maritime University Dalian, China heyao dlmu@qq.com

$8 ^ { \mathrm { t h } }$ Yunsheng Fan College of Marine Electrical Engineering Dalian Maritime University Dalian, China yunsheng@dlmu.edu.cn

$9 ^ { \mathrm { t h } }$ Yongwei Lin   
Tianjin Hongtu Aviation   
Technology Group Co., Ltd   
City, Country   
linyongwei7890@dingtalk.com

Abstract—This study focuses on the containment control of Unmanned surface vehicle (USV) formations, aiming to achieve real - time updates of information states between USVs through a distributed system and to ensure that each following USV maintains the predetermined formation within the area defined by the leader. The communication topology is designed to enhance the flexibility of formation shape transformation, and a fixed - time algorithm is introduced to construct the control laws, observers, and controllers to ensure system stability. In response to input saturation, an auxiliary dynamic system solution is proposed. The stability of the control strategy is proven using Lyapunov functions, and the effectiveness and rationality of the strategy are verified through simuNPS simulation.

Index Terms—Unmanned surface vehicles, fixed-time, input saturation, containment control, simuNPS, formation control

# I. INTRODUCTION

The ocean covers $7 1 \%$ of the Earth’s surface [1], vital for global trade and energy. As China’s maritime power building speeds up, there’re achievements in marine Scientific and Technical. USVs are useful for marine development. In trajectory tracking, especially underactuated Unmanned Surface Vehicle formation control, there are challenges like external disturbances and actuator saturation. This research targets these issues and presents a formation control strategy for flexible formation change and better application in resource surveys and mission execution.

USVs, new marine equipment, are small and light. Their stability is affected by waves and wind at sea, influencing navigation accuracy and mission execution. So, accurately estimating and compensating external time-varying disturbances is key. Fan et al [2] used a finite-time observer, Peng [3] proposed a DADO (Disturbance Adaptive Disturbance Observer), and Zhao et al [4] designed an APESO (Adaptive Parameter Estimation and State Observer). The fixed-time observer has benefits like fast convergence and is more adaptable than the finite-time one.

In multi-agent systems, formation control is a crucial research area, and multiple methods have been extensively studied and applied. These include the leader-follower method [5] [6], the virtual structure method [7], the behavior-based method [8], and the graph theory-based method. The containment control concept combines multiple methods’ advantages, similar to the graph theory-based method in distributed coordination and handling changes, while dealing with complex factors and advancing the development of USV formation

control.

This paper proposes a set of fixed - time distributed containment control algorithms for USV formation control to address the problems of formation shape, stability, and input saturation in USV formation control. The contributions of this paper are as follows:

1) Introduce graph theory to design virtual control laws for follower ships, achieve USV formation transformation by changing topology, and enhance flexibility.   
2) Design relevant controllers and disturbance observers based on fixed - time theory.   
3) Introduce a smooth saturation function and design an auxiliary function for compensation.

The rest of this paper is organized as follows. In Section 2, mathematical model and problem formulation are given. Section 3 is devoted to a systematic procedure for the proposed controller. In Section 4, analysis of system stability and performance of the controller are formulated. In Section 5, some numerical simulations are given to illustrate the effectiveness of the proposed approach. Section 6 contains the conclusion.

# II. PRELIMINARIES AND PROBLEM FORMULATION

# A. Basic Lemma

Lemma $I$ : Consider the system:

$$
\begin{array} { l } { { \dot { x } ( t ) = f ( x ( t ) ) } } \\ { { { x } ( 0 ) = 0 , \quad f ( 0 ) = 0 } } \end{array}
$$

where $x \in \mathbb { R } ^ { n }$ is the state variable of the system, and $f ( \cdot )$ is a smooth nonlinear function. Equation (1) is Lyapunov stable. If there exists a convergence time $T ( x _ { 0 } )$ such that for all $t \geq T$ , $x ( t ) = 0$ holds constantly, and the convergence time $T$ is a bounded constant independent of the initial state of the system, then the system is fixed - time stable. [9]

Lemma 2: For the system (1), if there exists a continuous positive - definite function $V ( x )$ , the following inequality holds [10]:

$$
\begin{array} { r } { \dot { V } ( x ) \le - ( \mu _ { 1 } V ^ { \alpha } ( x ) + \mu _ { 2 } V ^ { \beta } ( x ) ) ^ { \gamma } + \delta } \end{array}
$$

where $\mu _ { 1 }$ , $\mu _ { 2 }$ , $\alpha$ , $\beta$ and $\gamma$ are all positive real numbers and satisfy $\alpha \gamma \in ( 0 , 1 )$ , $\beta \gamma \in ( 1 , \infty )$ , $\delta > 0$ . Then the system (1) is practically fixed - time stable. In addition, the inequality:

$$
\{ \operatorname* { l i m } _ { t \to T } x | V ( x ) \leq \operatorname* { m i n } \{ \mu _ { 1 } ^ { - { \frac { 1 } { \alpha } } } ( { \frac { \delta } { 1 - \omega ^ { \gamma } } } ) ^ { \frac { 1 } { \alpha ^ { \gamma } } } , \ \mu _ { 2 } ^ { - { \frac { 1 } { \alpha } } } ( { \frac { \delta } { 1 - \omega ^ { \gamma } } } ) ^ { \frac { 1 } { \beta ^ { \gamma } } } \} \} _ { \mathrm { { I } } }
$$

It is used to represent the residual set of system (1), where $0 < \omega \leq 1$ . The convergence time satisfies:

$$
T \leq \frac { 1 } { \mu _ { 1 } ^ { \gamma } \omega ^ { \gamma } ( 1 - \alpha \gamma ) } + \frac { 1 } { \mu _ { 2 } ^ { \gamma } \omega ^ { \gamma } ( \beta \gamma - 1 ) }
$$

Lemma 3: For $x _ { i } \in R$ , $i = 1 , \cdots , n$ , and $a _ { i } \in ( 0 , 1 )$ , the following inequality holds [11]:

$$
\left( \sum _ { i = 1 } ^ { n } | x _ { i } | \right) ^ { a _ { 1 } } \leq \sum _ { i = 1 } ^ { n } | x _ { i } | ^ { a _ { 1 } }
$$

Lemma $^ { 4 }$ : For $x _ { i } \in R _ { + }$ , $i = 1 , \cdots , n$ , and $a _ { 2 } \in ( 1 , \infty )$ the following inequality holds [12]:

$$
\left( \sum _ { i = 1 } ^ { n } x _ { i } \right) ^ { a _ { 2 } } \leq n ^ { a _ { 2 } - 1 } \sum _ { i = 1 } ^ { n } x _ { i } ^ { a _ { 2 } }
$$

# B. Problem Formulation

Consider a cluster system composed of $N$ underactuated USVs, and the unmanned boat numbers range from $U S V _ { 1 }$ to $U S V _ { N }$ .The kinematic and dynamic model expressions of the $i$ -th unmanned boat are as follows:

$$
\begin{array} { r } { \left\{ \dot { x } _ { i } = u _ { i } \cos ( \psi _ { i } ) - v _ { i } \sin ( \psi _ { i } ) \right. } \\ { \dot { y } _ { i } = u _ { i } \sin ( \psi _ { i } ) + v _ { i } \cos ( \psi _ { i } ) } \\ { \dot { \psi } _ { i } = r _ { i } } \end{array}
$$

$$
\left\{ \begin{array} { l l } { { \dot { u } } _ { i } = f _ { u i } + \frac { \tau _ { u i } + \tau _ { w u i } } { m _ { 1 1 } } } \\ { { \dot { v } } _ { i } = f _ { v i } + \frac { \tau _ { w v i } } { m _ { 2 2 } } } \\ { { \dot { r } } _ { i } = f _ { r i } + \frac { \tau _ { r i } + \tau _ { w r i } } { m _ { 3 3 } } } \end{array} \right.
$$

where $M = d i a g ( m 1 1 , m 2 2 , m 3 3 )$ ,represents the positive definite symmetric inertia matrix of USV.

$C ( v ) \ = \ \left[ \begin{array} { c c c } { { 0 } } & { { 0 } } & { { c _ { 1 3 } } } \\ { { 0 } } & { { 0 } } & { { c _ { 2 3 } } } \\ { { c _ { 3 1 } } } & { { c _ { 3 2 } } } & { { 0 } } \end{array} \right]$ represents the Coriolis force matrix of $\mathrm { U S V } , c _ { 1 3 } ~ = ~ - c _ { 3 1 } ~ = ~ - m _ { 2 2 } v , c _ { 2 3 } ~ = ~ - c _ { 3 2 } ~ = ~ - c _ { 3 3 } ~ = ~ - c _ { 3 4 } ~$ $m _ { 1 1 } u$ , $D \ = \ d i a g ( d _ { 1 1 } , d _ { 2 2 } , d _ { 3 3 } )$ , $\begin{array} { r } { f _ { u i } \ = \ \frac { m _ { 2 2 } } { m _ { 1 1 } } v _ { i } r _ { i } \ - \ \frac { d _ { 1 1 } } { m _ { 1 1 } } u _ { i } } \end{array}$ $\begin{array} { r } { f _ { v i } = - \frac { m _ { 1 1 } } { m _ { 2 2 } } u _ { i } r _ { i } - \frac { d _ { 2 2 } } { m _ { 2 2 } } v _ { i } } \end{array}$ , $\begin{array} { r } { f _ { r i } = - \frac { m _ { 1 1 } m _ { 2 2 } } { m _ { 3 3 } } u _ { i } v _ { i } - \frac { d _ { 3 3 } } { m _ { 3 3 } } r _ { i } , \tau = } \end{array}$ $[ \tau _ { u i } , 0 , \tau _ { r i } ] ^ { T }$ represents the input force and moment of the USV, ${ \tau _ { w i } } ~ = ~ [ \tau _ { w u i } , \tau _ { w v i } , \tau _ { w r i } ] ^ { T }$ denotes the external environmental disturbances acting on the USV. In practice, the torque that the actuator can provide is often limited. Therefore, this chapter will consider the actuator saturation situation. The saturation function expression is as follows:

$$
\pmb { \tau } _ { j i } = \pmb { \tau } _ { j i M } \times \mathrm { e r f } \left( \frac { \sqrt { \pi } } { 2 \tau _ { j i M } } \tau _ { c j i } \right) , j = u , r
$$

where $\begin{array} { r } { \tau _ { j i M } = \frac { \tau _ { j i , m a x } + \tau _ { j i , m i n } } { 2 } + \frac { \tau _ { j i , m a x } - \tau _ { j i , m i n } } { 2 } \mathrm { s i g n } ( \tau _ { c j i } ) } \end{array}$ , and $\operatorname { e r f } ( * )$ represents a real - valued continuous and differentiable Gaussian error function. Its specific expression is shown in the following equation:

$$
\operatorname { e r f } ( x ) = { \frac { 2 } { \sqrt { \pi } } } \int _ { 0 } ^ { x } \exp ( - t ^ { 2 } ) d t
$$

For the convenience of designing subsequent control laws, ewrite equation (7) into the following form:

$$
\left\{ \begin{array} { l l } { \dot { \boldsymbol { \eta } } _ { i } = \bar { \mathbf { R } } _ { i } ( \psi _ { i } ) \left[ \begin{array} { l } { u _ { i } } \\ { v _ { i } } \end{array} \right] } \\ { \dot { \psi } _ { i } = r _ { i } } \end{array} \right.
$$

where $\bar { \pmb { \eta } } _ { i } ~ = ~ [ x _ { i } , y _ { i } ] ^ { T }$ , and $\bar { \mathbf { R } } _ { i } ( \psi _ { i } )$ is a two - dimensional rotation matrix, which is expressed as follows:

$$
\begin{array} { r l } & { \bar { \pmb R } ^ { \pmb { \bar { T } } } ( \psi _ { i } ) \bar { \pmb R } ( \psi _ { i } ) = I _ { 2 \times 2 } , \| \bar { \pmb R } ( \psi _ { i } ) \| = 1 , \bar { \pmb R } ^ { T } ( \psi _ { i } ) = - \bar { \pmb R } ( \psi _ { i } ) } \\ & { \dot { \pmb R } ( \psi _ { i } ) = \bar { \pmb R } ( \psi _ { i } ) \pmb S ( r _ { i } ) . \mathrm { W h e r e } \pmb S ( r _ { i } ) = \left[ 0 \begin{array} { c c } { - r _ { i } } \\ { r _ { i } } & { 0 } \end{array} \right] . } \end{array}
$$

In the cooperative formation control of multiple unmanned surface vehicles (USVs), the communication topology is modeled as a directed graph $G \ = \ \{ V , \varepsilon \}$ , where the node set $V = \{ 1 , 2 , \dots , N \}$ includes $M$ follower USVs and $N - M$ virtual leader USVs, and the edge set $\varepsilon$ represents information flow (if $\mathrm { U S V } _ { j }$ transmits data to $\mathrm { U S V } _ { i }$ , then $( j , i ) \in \varepsilon )$ . The adjacency matrix $A = [ a _ { i j } ] \in \mathbb { R } ^ { N \times N }$ is defined as $a _ { i j } = 1$ if $( j , i ) \in \varepsilon$ , otherwise 0 (with no self-edges: $a _ { i i } = 0 ,$ ). The degree matrix $D = \mathrm { d i a g } ( d _ { 1 } , \ldots , d _ { N } )$ satisfies $\begin{array} { r } { d _ { i } = \sum _ { j = 1 } ^ { N } a _ { i j } } \end{array}$ , and the Laplacian matrix $\pmb { L } = \pmb { D } - \pmb { A }$ is partitioned as:

$$
{ \pmb { L } } = \left[ \begin{array} { c c } { { { \pmb { L } } _ { 1 } } } & { { { \pmb { L } } _ { 2 } } } \\ { { { \bf 0 } } } & { { { \pmb { L } } _ { 4 } } } \end{array} \right] ,
$$

where $\pmb { L } _ { 1 } \in \mathbb { R } ^ { M \times M }$ describes follower-to-follower communication, $\pmb { L } _ { 2 } \in \mathbb { R } ^ { M \times ( N - M ) }$ represents leader-to-follower links, $\pmb { L } _ { 4 } \in \mathbb { R } ^ { ( N - M ) \times ( N - M ) }$ captures leader-to-leader interactions, and the zero block 0 indicates no communication from followers to leaders.

# C. The control objective

Based on the above - mentioned preliminary knowledge, the control objective of this chapter is for all followers in the formation system to enter the convex hull area formed by the virtual leaders as shown in Figure 1 within a fixed time, that is:

$$
\operatorname* { l i m } _ { t  T _ { i 1 } } \| \bar { \eta } _ { i } - \sum _ { f = M + 1 } ^ { N } a _ { f } \bar { \eta } _ { f } ( \psi _ { f } ) \| \leq \sigma _ { f }
$$

where $\sigma _ { f }$ represents a very small positive number; $\begin{array} { r l } { i } & { { } = } \end{array}$ $1 , \cdots , M$ , $f = M + 1 , \cdots , N ;$ ; $T _ { i 1 }$ is the upper bound of the fixed - time convergence; af ≥ 0 and satisfies Nf=M+1 af = 1.

# III. DESIGN OF DISTRIBUTED CONTAINMENT CONTROL SYSTEM FOR MULTIPLE USVS

A. Design of Distributed containment Virtual Control Law

![](images/b9b0496a63229090f444d65ad33892eb53bc8773c6b162c84e438f2970b9fe85.jpg)  
Fig. 1. The Diagram of Multi-USVs Containment Control Guided by Multivirtual Leaders

In this section, the cooperative containment position error is initially defined. Subsequently, a distributed virtual control law is devised in accordance with the cooperative containment error, thereby enabling the follower vehicles to track the corresponding desired target point and ultimately fulfill the objective of containment control. Definition of the Cooperative containment Position Error:

$$
e _ { c i 1 } = \bar { \pmb { R } } _ { i } ^ { T } \left( \psi _ { i } \right) \left[ \sum _ { j = 1 } ^ { M } a _ { i j } \left( \bar { \eta } _ { i } - \bar { \eta } _ { j } \right) + \sum _ { l = M + 1 } ^ { N } a _ { i l } \left( \bar { \eta } _ { i } - \bar { \eta } _ { l } \right) \right]
$$

where $e _ { c i 1 }$ represents the cooperative containment position error of the $i$ -th follower vehicle in the body - fixed coordinate system, which consists of two parts: the position error with the adjacent follower vehicles and the position error with the virtual leader ships.

Taking the derivative of $e _ { c i 1 }$ with respect to time, we get:

$$
\begin{array} { c } { { \displaystyle { { \dot { e } } } _ { c i 1 } = - S ( r _ { i } ) { e } _ { c i 1 } + \sum _ { j = 1 } ^ { N } a _ { i j } \left[ { u } _ { i } \right] } } \\ { { - { \bar { \pmb { R } } } _ { i } ^ { T } ( \psi _ { i } ) \left( \sum _ { j = 1 } ^ { M } a _ { i j } { \bar { \eta } } _ { j } + \sum _ { l = M + 1 } ^ { N } a _ { i l } { \bar { \eta } } _ { l } \right) } } \end{array}
$$

Since virtual control laws cannot be designed in the v - direction to stabilize $e _ { c _ { 1 } }$ , an auxiliary variable $\sigma$ is introduced to solve the under - actuated problem at the kinematic level. After introducing $\sigma$ , the coordinated position error is re - defined as:

$$
e _ { c i 2 } = e _ { c i 1 } + \left[ \sigma \right]
$$

Similarly, the derivative of $e _ { c i 2 }$ with respect to time is obtained as:

$$
\begin{array} { c } { { e _ { c i 2 } = - S ( r _ { e } ) e _ { c _ { i 2 } } + { \varpi _ { i } } v _ { i } + \displaystyle \sum _ { j = 1 } ^ { N } a _ { i j } \left[ \begin{array} { c } { { 0 } } \\ { { v _ { j } } } \end{array} \right] } } \\ { { - \bar { \pmb { R } } _ { i } ^ { T } ( \psi _ { i } ) \displaystyle \left( \sum _ { j = 1 } ^ { M } a _ { i j } \dot { \bar { \eta } } _ { j } + \sum _ { l = M + 1 } ^ { N } a _ { i l } \dot { \bar { \eta } } _ { l } \right) } } \end{array}
$$

$\begin{array} { r } { \varpi _ { i } = d i a g \{ \sum _ { j = 1 } ^ { N } a _ { i j } , \sigma \} } \end{array}$ and $\pmb { v } _ { i } = [ u _ { i } , r _ { i } ] ^ { T }$

For the $i$ -th ship, design the following fixed - time distributed containment virtual control law:

$$
\boldsymbol { \alpha _ { v i } } = \boldsymbol { \varpi _ { i } ^ { - 1 } } \left( \begin{array} { l } { \bar { \pmb { R } } _ { i } ^ { T } ( \psi _ { i } ) \left( \displaystyle \sum _ { j = 1 } ^ { M } a _ { i j } \dot { \pmb { \eta } } _ { j } + \displaystyle \sum _ { l = M + 1 } ^ { N } a _ { i l } \dot { \pmb { \eta } } _ { l } \right) } \\ { - \pmb { K } _ { c 1 } s i g ^ { w _ { v } } ( \pmb { e } _ { c _ { i 2 } } ) - \pmb { K } _ { c 2 } s i g ^ { r _ { v } } ( \pmb { e } _ { c _ { i 2 } } ) } \\ { - \displaystyle \sum _ { j = 1 } ^ { N } a _ { i j } \left[ \boldsymbol { 0 } _ { j } \right] } \end{array} \right) _ { \mathcal { L } }
$$

where $\begin{array} { r } { s i g ( e ) = s i g n ( e ) | e | , \alpha _ { v i } = [ \alpha _ { u i } , \alpha _ { r i } ] ^ { T } \in \mathbb { R } ^ { 2 \times 1 } } \end{array}$ is the virtual control law, and $K _ { c i } \in \mathbb { R } ^ { 2 \times 2 } ( i = 1 , 2 )$ is the diagonal matrix. Combining equations (16) and (17), when $u _ { i } - \alpha _ { u i }  0$ and $r _ { i } - \alpha _ { r i }  0$ , the following equation holds true.

$$
\dot { \pmb { e } } _ { c i 2 } = - \pmb { S } ( r _ { i } ) \pmb { e } _ { c i 2 } - \pmb { K } _ { c 1 } s i g ^ { w 1 } ( \pmb { e } _ { c i 2 } ) - \pmb { K } _ { c 2 } s i g ^ { r 1 } ( \pmb { e } _ { c i 2 } )
$$

# B. Design of fixed-time disturbance observer

For the convenience of the design of the observer, the mathematical model of the unmanned surface vehicle can also be written in the following form:

$$
\begin{array} { r } { \left\{ \dot { \pmb { \eta } } _ { i } = \pmb { R } _ { i } ( \psi ) \pmb { v } _ { i } \right. } \\ { \pmb { \dot { v } } _ { i } = \pmb { M } _ { i } ^ { - 1 } ( \pmb { \tau } _ { i } - \pmb { C } _ { i } \pmb { v } _ { i } - \pmb { D } _ { i } \pmb { v } _ { i } + \pmb { \tau } _ { w i } ) } \end{array}
$$

Introduce the auxiliary variable $\pmb { { \cal E } } = { \pmb { M } } { \pmb v } - { \pmb { M } } { \pmb \vartheta }$ , where

$$
\dot { \pmb { \vartheta } } _ { i } = \pmb { M } _ { i } ^ { - 1 } \left( \begin{array} { l } { \pmb { K } _ { f 1 } \pmb { E } _ { i } + \pmb { K } _ { f 2 } s i g n ( \pmb { E } _ { i } ) } \\ { + \pmb { K } _ { f 3 } s i g n ^ { w f } \big ( \pmb { E } _ { i } \big ) + \pmb { K } _ { f 4 } s i g n ^ { r f } \pmb { E } _ { i } ) } \\ { - \big [ \pmb { C } _ { i } \pmb { v } _ { i } - \pmb { D } _ { i } \pmb { v } _ { i } + \pmb { \tau } _ { w i } \big ] } \end{array} \right) _ { \pmb { \tau } }
$$

$K _ { f 1 } , K _ { f 2 } , K _ { f 3 } , K _ { f 4 }$ are design parameters, where $K _ { f 1 } , K _ { f 3 } , K _ { f 4 } > 0 , \ K _ { f 2 } > \tau _ { w , m a x }$ , $w _ { f }$ and $r _ { f }$ are positive constants, and satisfy $0 { < } w _ { f } { < } 1$ , $r _ { f } { > } 1$ .

Design $\hat { \tau } _ { w }$ is the following equation.

$$
\begin{array} { r l } & { \hat { \boldsymbol { \tau } } _ { w } = \boldsymbol { K } _ { f 1 } \boldsymbol { E } _ { i } + \boldsymbol { K } _ { f 2 } s i g n ( \boldsymbol { E } _ { i } ) \boldsymbol { K } _ { f 3 } s i g ^ { w _ { f } } ( \boldsymbol { E } _ { i } ) } \\ & { \qquad + \boldsymbol { K } _ { f 4 } s i g ^ { r _ { f } } ( \boldsymbol { E } _ { i } ) } \end{array}
$$

C. Design of the auxiliary dynamic system.

It can be obtained according to(8) :

$$
\dot { \pmb v } _ { i } = \bar { \pmb f } _ { i } + \bar { M } ^ { - 1 } ( \bar { \pmb \tau } _ { i } + \bar { \pmb \tau } _ { w _ { i } } )
$$

where $\begin{array} { r c l } { \bar { \pmb { f } } _ { i } } & { = } & { [ f _ { u i } , f _ { r i } ] ^ { T } . } \end{array}$ , $\bar { M } = \mathrm { d i a g } \{ m _ { 1 1 } , m _ { 3 3 } \}$ , $\begin{array} { r l } { \bar { \tau } _ { i } } & { { } = } \end{array}$ $[ \tau _ { u i } , \tau _ { r i } ] ^ { T }$ , $\bar { \tau } _ { w i } = [ \tau _ { w u i } , \tau _ { w r i } ] ^ { T }$ .

Define the speed tracking error $e _ { v i }$ of the $i$ -th following ship as:

$$
e _ { v _ { i } } = { \bar { v } } _ { i } - \alpha _ { v _ { i } } - \delta _ { i }
$$

where ${ \pmb { \sigma } } _ { i } = [ \sigma _ { u i } , \sigma _ { r i } ] ^ { T }$ is an auxiliary compensation variable introduced to solve the input saturation problem.

Define the following auxiliary dynamic saturation system:

$$
\dot { \pmb { \delta } } _ { i } = - \pmb { K } _ { \delta _ { i } } \pmb { \sigma } _ { i } + \bar { \pmb { M } } ^ { - 1 } \Delta \bar { \pmb { \tau } } _ { i }
$$

where ${ K } _ { \delta _ { i } } \in { \cal R } ^ { 2 \times 2 }$ is a positive definite diagonal matrix, and $\Delta \bar { \tau } _ { i } = \bar { \tau } _ { i } - \bar { \tau } _ { c i }$ is the difference between the actual control signal and the input saturation - constrained control signal.

D. Design of the auxiliary dynamic system.

Derive both sides of equation (23), and we get:

$$
\begin{array} { r l } & { \dot { \pmb { e } } _ { v _ { i } } = \dot { \pmb { v } } _ { i } - \dot { \pmb { \alpha } } _ { v _ { i } } - \dot { \pmb { \delta } } _ { i } } \\ & { \qquad = \bar { \pmb { f } } _ { i } + \bar { \pmb { M } } ^ { - 1 } \bar { \pmb { \tau } } _ { w _ { i } } - \dot { \pmb { \alpha } } _ { v _ { i } } + \pmb { K } _ { \delta _ { i } } \pmb { \delta } _ { i } + \bar { \pmb { M } } ^ { - 1 } \bar { \pmb { \tau } } _ { c _ { i } } } \end{array}
$$

where ${ K } _ { \delta _ { i } } \in { \cal R } ^ { 2 \times 2 }$ are positive definite diagonal matrices.

# IV. STABILITY ANALYSIS

Construct the following Lyapunov function:

$$
V _ { 1 } = \frac { 1 } { 2 } \sum _ { i = 1 } ^ { M } e _ { c _ { i 2 } } ^ { T } \pmb { e } _ { c _ { i 2 } }
$$

Take the derivative with respect to time on both sides of the above equation,and according to Lemma 3 and Lemma 4, we get:

$$
\begin{array} { r l } { \displaystyle } & { \dot { V _ { 1 } } = \sum _ { i = 1 } ^ { M } e _ { c _ { i 2 } } ^ { T } e _ { c _ { i 2 } } } \\ { \displaystyle } & { \le - \sum _ { i = 1 } ^ { M } ( K _ { c 1 } ( e _ { c _ { i 2 } } ) ^ { w _ { c } + 1 } + K _ { c 2 } ( e _ { c _ { i 2 } } ) ^ { r _ { c } + 1 } ) } \\ { \displaystyle } & { \le - C _ { 1 } V _ { 1 } ^ { \frac { w _ { c + 2 } } { 2 } } - C _ { 2 } V _ { 1 } ^ { \frac { r _ { c } + 2 } { 2 } } } \end{array}
$$

where $\begin{array} { r l r } { C _ { 1 } } & { { } \dots } & { = } \end{array} \qquad 2 ^ { ( w _ { c } + 1 ) / 2 } \lambda _ { \operatorname* { m i n } } ( K _ { c 1 } )$ , $\begin{array} { r l } { C _ { 2 } } & { { } = } \end{array}$ $M ( 2 / M ) ^ { ( r _ { c } + 1 ) / 2 } \lambda _ { \mathrm { m i n } } ( K _ { c 2 } )$ . According to Lemma3, the cooperative containment position error $e _ { c i 2 }$ can converge to 0 within a fixed time $T _ { e c }$ , and the convergence time $T _ { e c }$ satisfies the following inequality:

$$
T _ { e _ { c } } \leq \frac { 2 } { C _ { 1 } ( w _ { c } - 1 ) } + \frac { 2 } { C _ { 2 } ( r _ { c } - 1 ) }
$$

Construct the following Lyapunov function:

$$
V _ { 2 } = \frac { 1 } { 2 } \pmb { { \cal E } } ^ { T } \pmb { { \cal E } }
$$

Derive the above equation:

$$
\begin{array} { r l } & { \dot { V } _ { 2 } = E ^ { T } \dot { E } = E ^ { T } ( M \dot { \boldsymbol { v } } - M \dot { \hat { \boldsymbol { \vartheta } } } ) } \\ & { \quad \le ( \tau _ { w , \mathrm { m a x } } - K _ { f 2 } ) \left\| E \right\| - K _ { f 1 } \left\| E \right\| ^ { 2 } } \\ & { \quad - \left. E \right. ^ { { w _ { f } } + 1 } - K _ { f 4 } \left. E \right. ^ { { r _ { f } } + 1 } } \\ & { \quad \le C _ { 3 } V _ { 2 } ^ { \frac { { w _ { f } } + 1 } { 2 } } - C _ { 4 } V _ { 2 } ^ { \frac { { r _ { f } } + 1 } { 2 } } } \end{array}
$$

where $0 ~ < ~ ( w _ { f } ~ + ~ 1 ) / 2 ~ < ~ 1$ , $( r _ { f } \ + \ 1 ) / 2 > 1 , C _ { 3 } =$ $2 ^ { ( w _ { f } + 1 ) / 2 } K _ { f 3 }$ , $\bar { C } _ { 4 } \ = \ 2 ^ { ( r _ { f } + 1 ) / 2 } K _ { f 4 }$ . According to Lemma 2, the FTDO designed in this paper is fixed - time convergent, and the convergence time $T _ { 1 }$ satisfies the following inequality:

$$
T _ { f } \le - \frac { 2 } { C _ { 3 } ( w _ { f } - 1 ) } + \frac { 2 } { C _ { 4 } ( r _ { f } - 1 ) }
$$

Construct the following Lyapunov function:

$$
V _ { 3 } = \frac { 1 } { 2 } \sum _ { i = 1 } ^ { M } e _ { v _ { i } } ^ { T } e _ { v _ { i } }
$$

Taking the derivative of both sides of the above equation with respect to time and according to Lemma 3 and Lemma 4, we obtain expressions similar to those in the proof of equation (27). Therefore, the detailed derivation process will not be repeated here.We can directly conclude that the coordinated containment position error $e _ { v _ { i } }$ converges to zero within a fixed time $T _ { e _ { v } }$ , and the convergence time $T _ { e _ { v } }$ satisfies the following inequality:

$$
T _ { e { v } } \le - \frac { 2 } { C _ { 5 } ( w _ { v } - 1 ) } + \frac { 2 } { C _ { 6 } ( r _ { v } - 1 ) }
$$

$$
\begin{array} { r l r l r l } & { \mathrm { w h e r e } } & { C _ { 5 } } & { = } & { 2 ^ { ( w _ { v } + 1 ) / 2 } \lambda _ { \mathrm { m i n } } ( K _ { v 1 } ) , \quad C _ { 6 } } & & { = } \\ & { M ( 2 / M ) ^ { ( r _ { v } + 1 ) / 2 } \lambda _ { \mathrm { m i n } } ( K _ { v 2 } ) . } \end{array}
$$

In the multi - unmanned - surface - vehicle (USV) containment control system with the controlled objects (7) and (8), by designing the distributed containment virtual control law, the finite - time disturbance observer (FTDO) and the auxiliary saturation system, a fixed - time controller is designed. All the tracking errors in the entire closed - loop system can be stabilized within a fixed time and the geometric control objective is achieved. This formation system satisfies the actual fixed - time stability, and the upper bound of the convergence time is $T = \operatorname* { m a x } \{ T _ { i } \} \leq T _ { e c } + T _ { f } + T _ { e v }$ .

# V. SIMULATION VERIFICATION

The USVs’ model adopted the ”Lan Xin”, and the interference was modeled with the real sea wave interference. The specific data was shown in [13]. The initial states of the five follower vehicles are set respectively as shown in Table 1 and the controller parameters are shown in Table 2. Where ${ \pmb I } _ { 2 } = d i a g ( 1 , 1 ) , { \pmb I } _ { 3 } = d i a g ( 1 , 1 , 1 )$ .

TABLE I INITIAL POSITIONS AND VELOCITIES OF USVS   

<table><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>Initial position no</td><td rowspan=1 colspan=1>Initial velocity vo</td></tr><tr><td rowspan=1 colspan=1>USV1</td><td rowspan=1 colspan=1>-30m,-10m,0rad]T</td><td rowspan=1 colspan=1>[0m/s,0m/s,0rad/s]T</td></tr><tr><td rowspan=1 colspan=1>USV2</td><td rowspan=1 colspan=1>[-16m,0m,0rad]T</td><td rowspan=1 colspan=1>[0m/s,0m/s,0rad/s]T</td></tr><tr><td rowspan=1 colspan=1>USV3</td><td rowspan=1 colspan=1>[-15m,15m,0rad]T</td><td rowspan=1 colspan=1>[0m/s,0m/s,0rad/s]T</td></tr><tr><td rowspan=1 colspan=1>USV4</td><td rowspan=1 colspan=1>[-18m,10m,0rad]T</td><td rowspan=1 colspan=1>[0m/s,0m/s,0rad/s]T</td></tr><tr><td rowspan=1 colspan=1>USV5</td><td rowspan=1 colspan=1>-23m,17m,0radT</td><td rowspan=1 colspan=1>[0m/s,0m/s,0rad/s]T</td></tr></table>

![](images/d5115cd3e76e0bff6ba675b565deaeeb0d237e6f6375fa11c47ccaa58968f69a.jpg)  
Fig. 2. Communication topology diagram

TABLE II TABLE OF PARAMETERS AND VALUES   

<table><tr><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Value</td><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Value</td><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.8</td><td rowspan=1 colspan=1>Ku1</td><td rowspan=1 colspan=1>2.512</td><td rowspan=1 colspan=1>Ku2</td><td rowspan=1 colspan=1>3.612</td></tr><tr><td rowspan=1 colspan=1>Kf1</td><td rowspan=1 colspan=1>2000I3</td><td rowspan=1 colspan=1>Kf2</td><td rowspan=1 colspan=1>2500I3</td><td rowspan=1 colspan=1>Kf3</td><td rowspan=1 colspan=1>2300I3</td></tr><tr><td rowspan=1 colspan=1>Kf4</td><td rowspan=1 colspan=1>230013</td><td rowspan=1 colspan=1>Ku1</td><td rowspan=1 colspan=1>1.7I2</td><td rowspan=1 colspan=1>Ku2</td><td rowspan=1 colspan=1>1.712</td></tr><tr><td rowspan=1 colspan=1>wc,wf,wu</td><td rowspan=1 colspan=1>0.8</td><td rowspan=1 colspan=1>rcrf,ru</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>ksi</td><td rowspan=1 colspan=1>1.412</td></tr><tr><td rowspan=1 colspan=1>Wc,wf,wu</td><td rowspan=1 colspan=1>0.8</td><td rowspan=1 colspan=1>rc,rf,ru</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td></tr></table>

![](images/ac6e6fe1de284e260b848193a1b8cb1310de86f6f6196d11ae4700e08a50ecfd.jpg)  
Fig. 3. Distributed containment control trajectory

To verify the effectiveness of the distributed fixed - time containment control of multiple USVs, a multi - USV network system with five under - actuated USVs and four virtual leaders is designed, taking the “Lan Xin” of Dalian Maritime University as the research object. Three formation types are preset. Followers $1 \ \cdot \ 5$ obtain virtual leaders’ information according to the given topology. The trajectory equations of virtual leaders $6 \textsuperscript { - 9 }$ are $x _ { 6 } = 4 0 \sqrt { 2 } + \bar { 3 } t$ , $y _ { 6 } = - 4 0 { \sqrt { 2 } } +$ $3 t ; x _ { 7 } = 1 0 { \sqrt { 2 } } + 3 t$ , $y _ { 7 } = 4 0 { \sqrt { 2 } } + 3 t ; x _ { 8 } = - 1 0 { \sqrt { 2 } } + 3 t$ , $y _ { 8 } =$ $- 4 0 \sqrt { 2 } + 3 t ; x _ { 9 } = - 4 0 \sqrt { 2 } + 3 t$ , $y _ { 9 } = 4 0 { \sqrt { 2 } } + 3 t$ .During the simulation, this paper uses the simuNPS to obtain the simulation results. Figure 3 shows that with the proposed controller, the five follower vehicles can complete formation transformation and converge within the ”convex hull” formed by the four virtual vehicles under real disturbances. Figure 4 shows that the containment position errors of the follower vehicles converge to the region near the origin quickly. Figures 5 shows the control input curves of the follower vehicles under the fixed - time plan, and the variation is within the physical tolerance range of the actuator. Figure 6 shows the comparison curve of the lumped disturbance acting on ’USV1’ and its observed values. Figure 7 gives the real - time speed information of the follower vehicles in three degrees of freedom.

# VI. CONCLUSIONS

This paper studies the distributed containment control problem of multiple unmanned surface vehicles (USVs) guided by multiple virtual leaders. Firstly, graph theory knowledge is introduced to design virtual control laws to achieve formation, and the formation is preset and changed. A fixed - time disturbance observer and a new - type auxiliary saturation system are designed, and a controller is designed and stability is proved.Finally, use simuNPS to simulate the corresponding effects.

# REFERENCES

[1] Georgian S, Hameed S, Morgan L, et al. Scientists’ warning of an imperiled ocean[J]. Biological Con-ser-vation, 2022, 272: 109595.

![](images/f9c6563e534f48f9cb486f688b854d3176e1f3b45ac3535b1c91b50e367894f8.jpg)  
Fig. 4. Contains position errors of the following USVs

![](images/a567bd9ded3d8bc68c87e78d8c67c0b439daefe4ebe59f8e170cc72659469953.jpg)  
Fig. 7. The actual speed of the following USVs

![](images/6e55944ffbc346c5c5a840eb4d7fd6cc24591078f79136d9ed98552038a9831e.jpg)  
Fig. 5. Control inputs of following USVs

![](images/3f95ee48b90de732496c55f4b5cbf165bd63075153009d285046c01d29bf47cd.jpg)  
Fig. 6. Disturbance and observations of USV1

[2] Fan Z, Xu Y, Fu M. Finite-time command filtered back-stepping control for USV path following[C]//OCEANS 2023-Limerick. IEEE, 2023: 1-6.   
[3] Peng Z, Wang D, Wang J. Data-driven adaptive dis-turbance observers for model-free trajectory tracking control of maritime autonomous surface ships[J]. IEEE Transactions on Neural Networks and Learning Systems, 2021, 32(12): 5584-5594.   
[4] Zhao J, Cai C, Liu Y. Barrier Lyapunov Function-based adaptive prescribed-time extended state observers design for unmanned surface vehicles subject to unknown dis-turbances[J]. Ocean Engineering, 2023, 270: 113671.   
[5] Z. Li, M. J. Er, B. Wang and Y. Zhao, ”Leader-follower Formation Control of Unmanned Surface Vehicles Using Non-singular Terminal Sliding Mode Strategy,” 2021 4th International Conference on Intelligent Autonomous Systems (ICoIAS), Wuhan, China, 2021, pp. 318-323, doi: 10.1109/ICoIAS53694.2021.00063.   
[6] Wu, T., Xue, K., Wang, P. Leader-follower formation control of USVs using APF-based adaptive fuzzy logic nonsingular terminal sliding mode control method. J Mech Sci Technol 36, 2007–2018 (2022). https://doi.org/10.1007/s12206-022-0336-y   
[7] Vilia, Daniel Khede Dourado, and Mario Sarcinelli-Filho. ”Exploiting the Line Virtual Structure Formation for Cooperation of Two Mobile Robots.” 2023 International Conference on Unmanned Aircraft Systems (ICUAS). IEEE, 2023.   
[8] Peccoud, S., Xing, S., Yang, T., and Stansbury, R. S. (2024, March). Behavior-Based Communication-Aware Formation Control in Dynamic Multi-Agent Systems for Jamming Detection and Avoidance. In SoutheastCon 2024 (pp. 552-558). IEEE.   
[9] Polyakov A. Nonlinear feedback design for fixed-time stabilization of linear control systems[J]. IEEE transactions on Automatic Control, 2011, 57(8): 2106-2110.   
[10] Zuo Z, Tian B, Defoort M, et al. Fixed-time consensus tracking for multiagent systems with high-order integrator dynamics[J]. IEEE Transactions on Automatic Control, 2017, 63(2): 563-570.   
[11] Chen M, Wang H, Liu X. Adaptive fuzzy practical fixed-time tracking control of nonlinear systems[J]. IEEE Transactions on Fuzzy Systems, 2019, 29(3): 664-673.   
[12] Jin, X. Adaptive fixed-time control for MIMO nonlinear systems with asymmetric output constraints using universal barrier functions[J]. IEEE Transactions on Automatic Control, 2018, 64(7): 3046-3053.   
13] Mu, D., Lang, Z., Fan, Y., Zhao, Y., Zhu, G., and Gao, Y. (2024). Trajectory tracking control of unmanned surface vehicle based on optimized barrier Lyapunov function under real ocean wave modeling. Journal of the Franklin Institute, 361(16), 107182.
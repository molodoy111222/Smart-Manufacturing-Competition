# Fixed-time Fault-tolerant Formation Control for Unmanned Surface Vehicles with Actuator Faults

Dezhi Yang², Wenzhao $\mathrm { Y u } ^ { 1 , 2 , 3 ^ { * } }$ ,Zhe $\mathrm { D u } ^ { 1 , 2 }$ ,Chaoyi $\mathrm { L i } ^ { 2 }$ ,Haixiang $\mathrm { X u } ^ { 1 , 2 , 3 }$ .KeyLaboratoryofHighPerformance ShipTechnology(Wuhan UniversityofTechnology),MinistryofEducation,Wuhan43063 China

E-mail: wzyu@whut.edu.cn

School of Naval Architecture,Oceanand Engine Power Engineering, Wuhan Universityof Technology, Wuhan 43063, Chir

3.Hainan Institute of Wuhan University of Technology, Sanya 572024,Hainan, China

Corresponding author: Wenzhao $\mathrm { Y u }$ (E-mail: wzyu@whut.edu.cn)

Abstract:Afixed-timefault-tolerant formationcontrolmethodisproposedtoachieverapid formationconvergenceformultiple unmanned surfacevehicles (USVs) in the presence of actuator faults and unknown environmental disturbances.Firstly,a fixed-time disturbance observer (FxDO)is designed to estimate andcompensate forunknown environmental disturbances and actuator faults.Secondly,afixed-timeconvergent estimatoris proposed toobserve the time-varyingsideslipangle.Finaly fixed-time sliding mode controller $\operatorname { \mathrm { ( F x S M C ) } }$ is presented to ensure the fixed-time convergence for the error of the kinematic. The effectiveness of the proposed methods is validated through comparative simulation results of three USVs.

Key Words: Unmanned surface vehicle,Formation control, Fixed-time disturbance observer,Actuator faults

# 1Introduction

With the advancement of marine equipment and technologies, USVs have gained widespread applications in military, civilian, and scientific research domains, owing to their strong autonomy and high stealth capabilities. However, due to the increasing diversity of operational tasks. the operational abilities of a single USV are often insufficient in complex missions that require collaboration. Hence,the clustering of USVs can accomplish different tasks within complex operational strategies[1], making them applicable in typical scenariossuch as collaborative situational awareness,maritime escort,and coordinated maritime operations[2i. The key to achieving multi-USV collaborative operations lies in path-guided coordinated control. Nevertheless, the design of such a collaborative system requires not only the fast convergence of the multi-USV system but also addressing problemsof time-varying environmental disturbances and actuator faults. so that the above tasks can be accomplished rapidly and precisely in harsh and dynamic marine environments.

However， most collaborative control systemsare characterized by asymptotic stability,which means their convergence time tends to infinity. To address this problem, Zuo et al. apply finite-time theory to second-order intelligent agents and study the robust consensus problem of multi-agent systems in undirected topology networks[3]. However, the convergence time of the system is dependent on the initial conditions. In another work,the case of input saturation and unknown disturbances (including internal dynamics and external interference） are considered, and a tracking control scheme based on a finite time extended state observer is proposed to achieve precise tracking of desired trajectories within a finite-timel4]. However, the convergence time of the disturbance observer increases with larger initial estimation errors.To settle this issue,Polyakov is the first to introduces the fixed-time control method[5], where the convergence time of the system is independent of the initial state.Zhang et al. solve this problem by combining a fixed-time disturbance observer with a nonsingular fixed-time terminal sliding mode (NFTSM) scheme[6]， enabling marine surface vessels (MSVs） to globally and stably track reference trajectories within a fixed time.

In practical marine environments,USVs may encounter unexpected situations,such as collision with unknown obstacles,entanglement of propellers or rudders,and attacks from vessels, leading to actuator failures, thereby affecting the control performance of the system. To address this issue, Zheng et al. propose a nonlinear path following scheme based on observers for surface vessels with model uncertainties, environmental disturbances,and actuator failures[7]. Zhang et al. address the fault-tolerant control problem byconsidering actuatorfailures, unknown environmental disturbances, and unmodeled dynamics. By integrating the fixed-time extended state observer (FxESO) with the fixed-time non-singular fast terminal sliding mode control (SMC), they achieve fixed-time trajectory tracking for USVs under the condition of unmeasurable system states and external disturbances[8].

Based on the above analysis,a novel fixed-time distributed sliding mode cooperative fault-tolerant control strategy is proposed for multiple USVs considering environmental disturbances and actuator faults. The main contributions of the proposed approach can be summarized as follows

(1） The proposed fixed-time disturbance observer is designed to provide the estimations of lumped disturbances including unknown environmental disturbances and actuator faults.Additionally, considering the time-varying sideslip angle caused by ocean currents in practical navigation environments，a fixed-time sideslip angle observer is designed to enhance the tracking accuracy.

(2） Based on the proposed fixed-time cooperative guidance law, a fixed-time sliding mode control scheme is integrated into the distributed cooperative control scheme to improve tracking performance significantly. By ensuring fast convergence of the kinematic error for each USV, the effectiveness of the developed kinematic control law and the dynamic control law is validated successfully through comparative simulation results.

# 2Problem formulation and preliminaries

# 2.1 Graph theory

The topology graph $G = \left\{ V , E \right\}$ is used to depict the information transmission relationships among USVs.The node collection $V = \left\{ \boldsymbol { n } _ { 1 } , \cdots , \boldsymbol { n } _ { \mathrm { { N } } } \right\}$ consists of multiple USVs, andtheset $E = \left\{ \left( \boldsymbol { n } _ { i } , \boldsymbol { n } _ { j } \right) \right\} \subseteq V \times V$ representsthe connectivity links between USVs for communication. The element $\left( { { n } _ { i } } , { { n } _ { j } } \right)$ in the set represents that ith USV can access information fromjth USV,where jth vehicle is considered asthe neighboring USV of ithUSV. $N _ { i } = \left\{ j \in V , ( i , j ) \in \mathcal { E } \right\}$ represents the collection of all neighboring USVs for ith USV. The adjacency matrix $\pmb { \mathcal { A } } = \left[ \boldsymbol { a } _ { i j } \right] \in \mathbb { R } ^ { \mathrm { N } \times \mathrm { N } }$ determines the connections between USVs, with $a _ { _ { i j } } = 1$ if USVs ith and jth are connected, and $a _ { i j } = 0$ otherwise.TheLaplacianmatrix $\pmb { \mathcal { L } } = \left[ \boldsymbol { l } _ { i j } \right] \in \mathbb { R } ^ { \mathrm { N } \times \mathrm { N } }$ associated with graph $\pmb { G }$ is defined as $\pmb { \mathcal { L } } = \pmb { \mathcal { D } } - \pmb { \mathcal { A } }$ where $\begin{array} { r l } { \pmb { \mathcal { D } } = { } } & { { } ~ d i a g \left( d _ { 1 } ^ { \phantom { \dagger } } \cdots d _ { \mathrm { N } } ^ { \phantom { \dagger } } \right) \in \mathrm { R } ^ { \mathrm { N } \times \mathrm { N } } } \end{array}$ with $d _ { i } = \textstyle \sum _ { j = 1 } ^ { \mathrm { { N } } } a _ { i j }$

# 2.2 Lemmas and Assumptions

Lemma $\mathbf { 1 } ^ { [ 9 ] }$ . Consider a nonlinear system ${ \dot { x } } ( t ) = f ( x ( t ) ) ~ .$ If there exists a continuously differentiable function $V ( x )$ andsatisfies $\dot { V } ( \xi ) \leq - k _ { 1 } V ^ { \alpha } ( \xi ) - k _ { 2 } V ^ { \beta } ( \xi ) + \mathcal { G }$ for some $k _ { 1 } > 0$ ， $k _ { 2 } > 0$ ， $0 < \alpha < 1$ ， $\beta > 1$ ， $\mathcal { S } > 0$ , it is proven to be globally asymptotically stable with a finite upper bound on the convergence time $T \leq \frac { 1 } { k _ { 1 } \beta ( 1 - \alpha ) } + \frac { 1 } { k _ { 2 } \alpha ( \beta - 1 ) }$

# 2.3Mathematical Model of USV

There are two types of coordinate frames for the USV mathematical model: the world frame and the body-fixed frame. Asshown in Fig. 1， the targetpoints $\pmb { \eta } _ { d k } ( k = 0 , 1 , . . . , n )$ are located on the reference path $\boldsymbol { P } _ { k }$

Consider a network of multiple USVs,labeled as 1 to $N$ the mathematical model for the ith USV can be described as follow

$$
\begin{array} { r } { \left\{ \dot { x } _ { i } = U _ { i } \cos \psi _ { w i } \right. } \\ { \dot { y } _ { i } = U _ { i } \sin \psi _ { w i } } \\ { \left. \dot { \psi } _ { w i } = r _ { i } + \dot { \beta } _ { i } \right. } \end{array}
$$

where $\pmb { \eta } _ { i } = \left[ x _ { i } , y _ { i } , \psi _ { i } \right] ^ { T }$ denotes the position and attitude vector of the ith USV. $\pmb { \nu } _ { i } = \left[ u _ { i } , \upsilon _ { i } , r _ { i } \right] ^ { T }$ denotes the velocity vector. $\beta _ { i } = \arctan ( \upsilon _ { i } / u _ { i } )$ isthe sideslip angle,and $U _ { i } = \sqrt { u _ { i } ^ { 2 } + \upsilon _ { i } ^ { 2 } }$ is the total speed of the ith USV.The dynamic model for the ith USV is given as follows:

$$
\left\{ \begin{array} { l l } { \dot { u } _ { i } = \frac { m _ { 2 2 , i } } { m _ { 1 1 , i } } v _ { i } r _ { i } - \frac { d _ { 1 1 , i } } { m _ { 1 1 , i } } u _ { i } + \frac { \tau _ { u i } } { m _ { 1 1 , i } } + \frac { d _ { w u i } } { m _ { 1 1 , i } } } \\ { \dot { v } _ { i } = - \frac { m _ { 1 1 , i } } { m _ { 2 2 , i } } u _ { i } r _ { i } - \frac { d _ { 2 2 , i } } { m _ { 3 3 , i } } v _ { i } + \frac { d _ { w v i } } { m _ { 2 2 , i } } } \\ { \dot { r } _ { i } = \frac { m _ { 1 1 } - m _ { 2 2 } } { m _ { 3 3 , i } } u _ { i } v _ { i } - \frac { d _ { 3 3 , i } } { m _ { 3 3 , i } } r _ { i } + \frac { \tau _ { r i } } { m _ { 3 3 , i } } + \frac { d _ { w r i } } { m _ { 3 3 , i } } } \end{array} \right.
$$

where ${ \pmb M } _ { i } = d i a g ( m _ { 1 1 , i } , m _ { 2 2 , i } , m _ { 3 3 , i } )$ is the inertia matrix of thevessel. $D _ { i } = d i a g ( d _ { 1 1 , i } , d _ { 2 2 , i } , d _ { 3 3 , i } )$ representsthe hydrodynamic damping matrix. $\pmb { \tau } _ { i } = \left[ \tau _ { u i } , 0 , \tau _ { r i } \right] ^ { T }$ isthe controlforce. $\pmb { d } _ { w i } = \left[ d _ { w u i } , d _ { w o i } , d _ { w r i } \right] ^ { T }$ representsthe time-varying external disturbances.

![](images/69ce2c64a8fe0e59f605e7787d159d62f1be064da4ca58481c7b09faef7b5b16.jpg)  
Fig.1: Multi-path-guided formation control system for USVs

# 3Fixed-Time Cooperative Guiding Law Design

# 3.1Fixed-Time Disturbance Observer

A fixed-time disturbance observer is given

$$
\begin{array} { r l r } {  { M _ { i } \dot { \hat { \boldsymbol { \nu } } } _ { i } = \pmb { \tau } _ { h i } - \pmb { C } _ { i } ( \hat { \pmb { \nu } } _ { i } ) \hat { \nu } _ { i } - \pmb { D } _ { i } ( \hat { \pmb { \nu } } _ { i } ) \hat { \pmb { \nu } } _ { i } + \kappa _ { i 1 } ( s i g ^ { 1 / 2 } ( \Xi _ { i } ) } } \\ & { } & { + \mu s i g ^ { 3 / 2 } ( \Xi _ { i } ) ) + \hat { \pmb { \tau } } _ { i l u m p } } \end{array}
$$

where $\boldsymbol { \tau } _ { h i } = \left[ \tau _ { h u i } , 0 , \tau _ { h r i } \right] ^ { T }$ isthe desired control input, $\pmb { \tau } _ { i l u m p } = \left[ d _ { u i } , d _ { \nu i } , d _ { r i } \right] ^ { T } = \pmb { d } _ { w i } + \pmb { \tau } _ { i } - \pmb { \tau } _ { h i }$ represents the aggregate disturbance, $\hat { \pmb { \tau } } _ { \boldsymbol { i l u m p } }$ is the estimated value of $\pmb { \tau } _ { i l u m p }$ , and the update laws for $\pmb { \Xi } _ { i }$ and $\hat { \pmb { \tau } } _ { i l u m p }$ are designed as follows

$$
\left\{ \begin{array} { l l } { \Xi _ { i } = M _ { i } \pmb { \nu } _ { i } - M _ { i } \hat { \pmb { \nu } } _ { i } } \\ { \dot { \hat { \tau } } _ { i l u m p } = \kappa _ { i 2 } ( 2 \mu \Xi _ { i } + \displaystyle \frac { 3 } { 2 } \mu ^ { 2 } s i g ^ { 2 } ( \Xi _ { i } ) + s i g ( \Xi _ { i } ) ) } \end{array} \right.
$$

where $\mu \ , \ \kappa _ { i 2 }$ is a positive constant.

# 3.2Fixed-Time Cooperative Guidance Law

For the ith USV， the path following error can be expressed as

$$
\begin{array} { r } { \left[ \begin{array} { l } { x _ { e i } } \\ { y _ { e i } } \end{array} \right] = \left[ \begin{array} { l l } { \cos \gamma _ { d i } } & { - \sin \gamma _ { d i } } \\ { \sin \gamma _ { d i } } & { \cos \gamma _ { d i } } \end{array} \right] ^ { T } \left[ \begin{array} { l } { x _ { i } - x _ { d i } ( \theta _ { i } ) } \\ { y _ { i } - y _ { d i } ( \theta _ { i } ) } \end{array} \right] } \end{array}
$$

where $\gamma _ { d i } = \mathrm { a t a n } 2 ( y _ { d i } ^ { ' } , x _ { d i } ^ { ' } ) \quad . \quad x _ { d i } ^ { \prime } = \hat { \sigma } x _ { d i } ( \theta _ { i } ) / \hat { \sigma } \theta _ { i } ~ , y _ { d i } ^ { ' } =$ $\partial y _ { _ { d i } } ( \theta _ { i } ) / \partial \theta _ { i }$

The derivative of(5) is given as follows

$$
\begin{array} { r } { \left\{ \dot { x } _ { e i } = U _ { i } \cos ( \psi _ { i } + \beta _ { i } - \gamma _ { d i } ) + \dot { \gamma } _ { d i } y _ { e i } - u _ { d i } ^ { * } \dot { \theta } _ { i } \right. } \\ { \dot { y } _ { e i } = U _ { i } \sin ( \psi _ { i } + \beta _ { i } - \gamma _ { d i } ) - \dot { \gamma } _ { d i } x _ { e i } , } \\ { \left\{ \dot { \psi } _ { w i } = r _ { i } + \dot { \beta } _ { i } \right. \qquad } \end{array}
$$

where $u _ { d i } ^ { * } = \sqrt { x _ { d i } ^ { ' 2 } + y _ { d i } ^ { ' 2 } }$

The fixed-time guidance law for ith USV is given by the following expression

$$
\begin{array} { r } { \left\{ \boldsymbol { u } _ { d i } = - k _ { i 1 } s i g ^ { \varepsilon _ { 1 } } ( \boldsymbol { x } _ { e i } ) - k _ { i 2 } s i g ^ { \varepsilon _ { 2 } } ( \boldsymbol { x } _ { e i } ) + u _ { d i } ^ { * } \nu _ { i s } \right. } \\ { \left. + 2 U _ { i } \sin ^ { 2 } ( \frac { \psi _ { i } - \psi _ { d i } } { 2 } ) + U _ { i } \sin ( \psi _ { i } - \psi _ { d i } ) \hat { \beta } _ { i } \right. } \\ { \left\{ \psi _ { d i } = \gamma _ { d i } - \arctan ( \frac { k _ { p } \hat { \gamma } _ { e i } } { \Delta } + \tan \hat { \beta } _ { i } ) \right. \qquad } \\ { \left. r _ { d i } = \dot { \psi } _ { d i } - k _ { i \nu 1 } s i g ^ { \varepsilon _ { 1 } } ( \psi _ { e i } ) - k _ { i \nu 2 } s i g ^ { \varepsilon _ { 2 } } ( \psi _ { e i } ) , \right. } \end{array}
$$

where $\nu _ { i s }$ represents the reference velocity,and $\hat { \beta } _ { i }$ is the estimated value of $\beta _ { i } \lrcorner \psi _ { e i } = \psi _ { i } - \psi _ { d i } , k _ { i 1 } , k _ { i 2 } , k _ { p } , k _ { i \psi 1 }$ ， $k _ { i \psi 2 }$ are positive constant, $0 < \varepsilon _ { \mathrm { 1 } } < 1$ ， $\varepsilon _ { 2 } > 1$

To compensate for the unknown sideslip angle caused by environmental disturbances,a fixed-time sideslip angle observer is designed as follows

$$
\begin{array}{c} \begin{array} { r } { \left\{ \dot { \hat { x } } _ { e i } = U _ { i } \cos ( \psi _ { i } - \gamma _ { d i } ) - U _ { i } \sin ( \psi _ { i } - \gamma _ { d i } ) \hat { \beta } _ { i } + \dot { \gamma } _ { d i } \hat { y } _ { e i } \right.} \\ { - u _ { d i } ^ { * } \dot { \theta } - k _ { x 1 } \sin \psi ^ { m } ( \tilde { x } _ { e i } ) - k _ { x 2 } \sin ^ { n } ( \tilde { x } _ { e i } ) } \\ { \dot { \hat { y } } _ { e i } = U _ { i } \sin ( \psi _ { i } - \gamma _ { d i } ) + U _ { i } \cos ( \psi _ { i } - \gamma _ { d i } ) \hat { \beta } _ { i } - \dot { \gamma } _ { d i } \hat { x } _ { e i } } \\ { - k _ { y 1 } \sin ^ { m } ( \tilde { y } _ { e i } ) - k _ { y 2 } \sin ^ { n } ( \tilde { y } _ { e i } ) } \\ { \dot { \hat { \beta } } _ { i } = C ( U _ { i } \sin ( \psi _ { i } - \gamma _ { d i } ) \tilde { x } _ { i e } - U _ { i } \cos ( \psi _ { i } - \gamma _ { d i } ) \tilde { y } _ { e i } ) } \end{array}   \end{array}
$$

where $\tilde { x } _ { e i } = \hat { x } _ { e i } - x _ { e i } , \tilde { y } _ { e i } = \hat { y } _ { e i } - y _ { e i }$ represent the estimator error, $k _ { x 1 } \ , \ k _ { x 2 } \ , \ k _ { y 1 } \ , \ k _ { y 2 } \ , \ C$ are positive constants, $0 < m < 1 \ , n > 1 \ , \dot { \theta } _ { i } = \nu _ { { } _ { i s } } - \omega _ { i }$ ,and $\omega _ { i }$ is the parameter to be designed

$$
e _ { \theta i } = \sum _ { j = 1 } ^ { N } a _ { i j } \left( \theta _ { i } - \theta _ { j } \right)
$$

The update law for $\omega _ { i }$ is given as follows

$$
\omega _ { i } = \mu _ { i } e _ { \theta i } - \mu _ { i } u _ { d i } ^ { * } x _ { e i }
$$

where $\mu _ { i }$ is a positive constant.

# 4Fixed-Time Sliding Mode Controller

Define the error of surge velocity and yaw velocity

$$
\begin{array} { l } { \displaystyle \int u _ { { e i } } = } \\ { \displaystyle r _ { { e i } } = } r _ { i } -  \end{array} { u } _ { { d i } }
$$

Substituting (11） into the time derivative of (2） is as follows

$$
\begin{array} { r } { \left\{ \dot { u } _ { e i } = \frac { m _ { 2 2 , i } } { m _ { 1 1 , i } } \upsilon _ { i } r _ { i } - \frac { d _ { 1 1 , i } } { m _ { 1 1 , i } } u _ { i } + \frac { \tau _ { u i } } { m _ { 1 1 , i } } + \frac { d _ { u i } } { m _ { 1 1 , i } } - \dot { u } _ { d i } \right. } \\ { \left\{ \dot { r } _ { e i } = \frac { m _ { 1 1 , i } - m _ { 2 2 , i } } { m _ { 3 3 , i } } u _ { i } \upsilon _ { i } - \frac { d _ { 3 3 , i } } { m _ { 3 3 , i } } r _ { i } + \frac { \tau _ { r i } } { m _ { 3 3 , i } } + \frac { d _ { r i } } { m _ { 3 3 , i } } - \dot { r } _ { d i } \right. } \end{array}
$$

Define the following sliding surface as (13)

$$
\left\{ \begin{array} { l l } { s _ { u i } = u _ { e i } } \\ { s _ { r i } = r _ { e i } } \end{array} \right.
$$

The following integral sliding surface is constructed

$$
\left\{ \begin{array} { l } { { \dot { s } } _ { u i } = - k _ { u 1 } s i g ^ { \alpha _ { u } } \left( s _ { u i } \right) - k _ { u 2 } s i g ^ { \alpha _ { r } } \left( s _ { u i } \right) } \\ { { \dot { s } } _ { r i } = - k _ { r 1 } s i g ^ { \alpha _ { u } } \left( s _ { r i } \right) - k _ { r 2 } s i g ^ { \alpha _ { r } } \left( s _ { r i } \right) } \end{array} \right.
$$

where $k _ { u 1 } , k _ { u 2 } , k _ { r 1 } , k _ { r 2 }$ are positive constants, $0 < \alpha _ { _ u } < 1$ ， $\alpha _ { r } > 1$

Substituting (12),(13) into (14), the fixed-time SMC is given as

$$
\left\{ \begin{array} { l l } { \tau _ { h u i } = - m _ { 1 1 , i } ( k _ { u 1 } s i g ^ { \alpha _ { u } } ( u _ { e i } ) + k _ { u 2 } s i g ^ { \alpha _ { r } } ( u _ { e i } ) ) - m _ { 2 2 , i } \upsilon _ { i } r _ { i } } \\ { \quad \quad + m _ { 1 1 , i } \dot { u } _ { d i } + d _ { 1 1 , i } u _ { i } - \hat { d } _ { u i } } \\ { \tau _ { h r i } = - m _ { 3 3 , i } ( k _ { r 1 } s i g ^ { \alpha _ { u } } ( r _ { e i } ) + k _ { r 2 } s i g ^ { \alpha _ { r } } ( r _ { e i } ) ) - m _ { 1 1 , i } u _ { i } \upsilon _ { i } } \\ { \quad \quad + m _ { 2 2 , i } u _ { i } \upsilon _ { i } + m _ { 3 3 , i } \dot { r } _ { d i } + d _ { 3 3 , i } r _ { i } - \hat { d } _ { r i } } \end{array} \right.
$$

# 5Stability Analysis

Theorem 1: The tracking errors $\boldsymbol { u } _ { e i }$ and $r _ { e i }$ of (11) converge to a small neighborhood around zero within a fixed time by choosing the designed parameters appropriately.

Proof: Define the following Lyapunov function

$$
V _ { 1 } = \frac { 1 } { 2 } u _ { e i } ^ { 2 } + \frac { 1 } { 2 } r _ { e i } ^ { 2 } + \frac { 1 } { 2 } \psi _ { e i } ^ { 2 }
$$

The derivative of (16) is given as follows

$$
\begin{array} { r l } & { \dot { V _ { 1 } } = u _ { e i } ( - k _ { u 1 } s i g ^ { \alpha _ { \alpha } } ( u _ { e i } ) - k _ { u 2 } s i g ^ { \alpha _ { \nu } } ( u _ { e i } ) + m _ { u 1 , u } ^ { - 1 } ( d _ { u i } - \hat { d } _ { u i } ) ) } \\ & { + r _ { e i } ( - k _ { r 1 } s i g ^ { \alpha _ { \nu } } ( r _ { e i } ) - k _ { r 2 } s i g ^ { \alpha _ { \nu } } ( r _ { e i } ) + m _ { s 3 , i } ^ { - 1 } ( d _ { r _ { i } } - \hat { d } _ { r i } ) ) } \\ & { + \psi _ { e i } ( - k _ { \nu 1 } s i g ^ { \alpha _ { \nu } } ( \psi _ { e i } ) - k _ { \nu 2 } s i g ^ { \alpha _ { \nu } } ( \psi _ { e i } ) ) } \\ & { \leq - \omega _ { 1 } \bigl ( | u _ { e i } | _ { \quad + } ^ { | \alpha _ { \nu } | ^ { \alpha _ { e 1 } + 1 } } + | r _ { e i } | _ { \quad + } ^ { | \alpha _ { \nu } | ^ { \alpha _ { e 1 } + 1 } } + \left| \psi _ { e i } \right| _ { \quad + } ^ { | \alpha _ { \nu } | ^ { \alpha _ { e 1 } + 1 } } \bigr ) - \omega _ { 2 } \bigl ( \left| u _ { e i } \right| _ { \quad + } ^ { | \alpha _ { r } | ^ { \alpha _ { r } + 1 } } + \left| r _ { e i } \right| _ { \quad + } ^ { | \alpha _ { r } | ^ { \alpha _ { e 1 } + 1 } } \bigr ( 1 7 } \\ & { + \left| \psi _ { e i } \right| _ { \quad + } ^ { | \alpha _ { r } | ^ { \alpha _ { r } + 1 } } \bigr ) + m _ { 1 1 } ^ { - 1 } u _ { e i } \bigl ( d _ { u i } - \hat { d } _ { u i } \bigr ) + m _ { 3 3 } ^ { - 1 } r _ { e i } ( d _ { n i } - \hat { d } _ { n i } ) } \\ &  \leq - 2 ^  \frac  \end{array}
$$

where@=min{kukr1,kiy1}，@=min{ku2,kr2,kiγ2}, $\gamma _ { 1 } = m _ { _ { 1 1 , i } } ^ { - 1 } u _ { _ { e i } } ( d _ { u i } - \hat { d } _ { u i } ) + m _ { _ { 3 3 , i } } ^ { - 1 } r _ { e i } ( d _ { r i } - \hat { d } _ { r i } )$ ．To verify that the aggregate disturbance $\pmb { \tau } _ { i l u m p }$ can be accurately observed, define $\pmb { Z } _ { i } = \pmb { \tau } _ { i l u m p } - \hat { \pmb { \tau } } _ { i l u m p }$ ， the observer error system can be expressed as

$$
\begin{array} { r l r } & { \displaystyle \left\{ \dot { \Xi } _ { i } = \kappa _ { i 1 } ( s i g ^ { 1 / 2 } ( \Xi _ { i } ) + \mu s i g ^ { 3 / 2 } ( \Xi _ { i } ) ) + { \cal Z } _ { i } \right. } \\ & { \displaystyle \left. \left\{ \dot { \pmb { Z } } _ { i } = \dot { \hat { \tau } } _ { i l u m p } - \kappa _ { i 2 } ( 2 \mu \Xi _ { i } + \cfrac { 3 } { 2 } \mu ^ { 2 } s i g ^ { 2 } ( \Xi _ { i } ) + s i g ( \Xi _ { i } ) ) \right. \right. } \end{array}
$$

According to the proof process of the fixed-time disturbance observer in reference[10], $\pmb { Z } _ { i }$ converges to zero after a fixed time, meaning that $d _ { u i } \equiv \hat { d } _ { u i } , \ d _ { r i } \equiv \hat { d } _ { r i }$

By applying Lemma 1, the error $u _ { e i } , \ r _ { e i } , \psi _ { e i }$ of (16) will converge in a fixed time.

Theorem 2: The tracking rrors $x _ { e i } , y _ { e i } , \tilde { \beta } _ { i }$ and $e _ { \theta i }$ of (6),(8) and (9) converge to a small neighborhood around zero within a fixed time by choosing the designed parameters appropriately.

Proof: Define the following Lyapunov function

$$
V _ { 2 } = \frac { 1 } { 2 } x _ { e i } ^ { 2 } + \frac { 1 } { 2 } y _ { e i } ^ { 2 } + \frac { 1 } { 2 } \tilde { x } _ { e i } ^ { 2 } + \frac { 1 } { 2 } \tilde { y } _ { e i } ^ { 2 } + \frac { 1 } { 2 } \tilde { \beta } _ { i } ^ { 2 } + \frac { 1 } { 2 } e _ { \theta } ^ { \tau } P e _ { \theta }
$$

The differentiation of(19) is given as follows

$$
\begin{array} { r l } & { \gamma _ { \xi _ { - } } ^ { \xi _ { - } } - \gamma _ { k _ { 1 } } | x _ { \xi _ { + } } ^ { \xi _ { + } , \xi _ { - } } - k _ { \xi _ { - } } | \kappa _ { \xi _ { + } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { + } , \xi _ { - } } - \kappa _ { \xi _ { + } } \frac { U _ { \xi _ { - } } } { \sqrt { \kappa _ { \xi _ { - } } ^ { 2 } + ( \xi _ { + } \kappa _ { \xi } \Delta \phi ) ^ { 2 } } }  \qquad U _ { \xi _ { - } } ^ { \xi _ { + } }  } \\ & {  ( \lambda _ { \xi _ { + } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } ) \kappa _ { \xi _ { - } } ^ { \xi _ { - } , \xi _ { - } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } , \xi _ { - } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { + } , \xi _ { - } } - k _ { \xi _ { + } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } - k _ { \xi _ { + } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } | ^ { \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } }   } \\ &   - \lambda _ { \xi _ { - } } | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } - | \kappa _ { \xi _ { - } } ^ { \xi _ { + } , \xi _ { - } } - | \kappa _ { \xi _ { - } } ^  \xi _ { + } , \xi _  \end{array}
$$

By applying Lemma 1, the error $x _ { e i } , y _ { e i } , \tilde { \beta } _ { i }$ and $e _ { \theta i }$ will converge in a fixed time.

# 6Simulation Results

To validate the effectiveness of the proposed method, simulation experiments are conducted based ona cooperative system consisting of three underactuated USVs in this section. The parameters of each USV used in the simulation are the same as those of the Cybership II developed in [11].

# 6.1Thrust Allocation Algorithm

The inputs for the two propellers, $n _ { _ { L i } } ^ { \prime }$ and $n _ { _ { R i } } ^ { ' }$ , are given as follows[12]

$$
\begin{array} { l } { \displaystyle { \left[ n _ { _ { ^ L _ { i } } } ^ { ' } = K _ { u } \tau _ { h u i } + \frac { K _ { r } } { 2 } \tau _ { h r i } \right. } } \\ { \displaystyle { \left. \left[ n _ { _ { ^ L _ { R ^ { i } } } } ^ { ' } = K _ { u } \tau _ { h u i } - \frac { K _ { r } } { 2 } \tau _ { h r i } \right. \right. } } \end{array}
$$

where $n _ { { } _ { L i } } ^ { ' } , n _ { { } _ { R i } } ^ { ' }$ represent the commanded rotational speeds of two propellers, while $K _ { u }$ ， $K _ { r }$ represent the propeller gain parameters.

Remark 1. After the occurrence of actuator faults, $n _ { L i } =$ $( 1 - o _ { L i } ) n _ { L i } ^ { ' }$ ， $n _ { R i } = ( 1 - o _ { R i } ) n _ { R i } ^ { ' }$ are the actual rotational speed, $o _ { L i } ~ , ~ o _ { R i }$ are unknown loss of the actuators and satisfies $0 < o _ { L i } < 1 , 0 < o _ { R i } < 1$ .

# 6.2Results and Discussions

The communication topology of the system is depicted in Fig. 2.

![](images/f5d66049c2e342967762fd3910330f4794e246e2dabd52e5d37ab47212fb1db6.jpg)  
Fig. 2: Communication topology

The initial positions of the three USVs are as follows: $\pmb { \eta } _ { 1 } \left( 0 \right) = \left[ - 1 \mathrm { m } , - 1 \mathrm { m } , \pi / 1 2 \mathrm { r a d } \right] ^ { T }$ ， $\eta _ { 2 } \left( 0 \right) = \lbrack 4 2 \mathrm { m } , - 4 2 \mathrm { m } , 0$ rad]， $\eta _ { 3 } \left( 0 \right) = \left[ - 4 2 \mathrm { m } , 4 2 \mathrm { m } , - \pi / 4 \mathrm { r a d } \right] ^ { T }$ ．The relevant

parameters are shown in Table 1. The reference trajectory is as follows

$$
\begin{array} { c } { \pmb { \eta } _ { d i } = [ 1 5 \sqrt { 2 } \sin \left( \pi / 2 0 0 \theta _ { i } \right) + \sqrt { 2 } / 2 \theta _ { i } , } \\ { - 1 5 \sqrt { 2 } \sin \left( \pi / 2 0 0 \theta _ { i } \right) + \sqrt { 2 } / 2 \theta _ { i } ] ^ { T } } \\ { ( i = 0 , 1 , 2 , 3 ) } \end{array}
$$

Table1 Main Simulation Parameters   

<table><tr><td>Symbol</td><td>Value</td><td>Symbol</td><td>Value</td></tr><tr><td>kx1</td><td>0.1</td><td>μ</td><td>0.1</td></tr><tr><td>Kx2</td><td>1.2</td><td>m</td><td>0.5</td></tr><tr><td>ky</td><td>0.1</td><td>n</td><td>1.5</td></tr><tr><td>k2</td><td>1.5</td><td>C</td><td>1</td></tr><tr><td>k</td><td>1</td><td>ki</td><td>0.1</td></tr><tr><td>Kiy2</td><td>0.05</td><td>kiy1</td><td>0.01</td></tr><tr><td>Vis</td><td>0.5</td><td>£</td><td>0.5</td></tr><tr><td>从</td><td>0.1</td><td>8</td><td>1.5</td></tr><tr><td>k1</td><td>0.1</td><td>k</td><td>0.1</td></tr><tr><td>kr2</td><td>0.8</td><td>K2</td><td>0.01</td></tr><tr><td>au</td><td>2/3</td><td>a</td><td>2/3</td></tr><tr><td>K</td><td>100</td><td>K</td><td>200</td></tr><tr><td>OL1</td><td>50%</td><td>OR1</td><td>0</td></tr></table>

The external wind and wave disturbances are as follows

$$
\begin{array} { r } { \left\{ \begin{array} { l } { d _ { w u i } = - 0 . 1 5 \sin ( 0 . 0 0 1 \pi t - \pi / 5 ) - 0 . 1 u _ { i } ^ { 2 } \nu _ { i } r _ { i } } \\ { d _ { w \nu i } = - 0 . 0 2 \cos ( 0 . 0 0 1 \pi t + \pi / 6 ) - 0 . 1 u _ { i } ^ { 2 } \nu _ { i } r _ { i } } \\ { d _ { w r i } = - 0 . 0 4 \cos ( 0 . 0 0 1 \pi t + \pi / 3 ) - 0 . 0 1 u _ { i } ^ { 2 } \nu _ { i } r _ { i } } \end{array} \right. } \end{array}
$$

![](images/309e83acc20f3f5706329d957dbf878e1de895e48f55180c3145013591988aa6.jpg)  
Fig.3: Cooperative path following performance of FxDO-FxSMC

The left propeller of USV1 experiences a $50 \%$ reduction in rotational speed at 30Os,the method proposed in this paper is referred to as $\mathrm { F x D O - F x S M C }$ ，comparing the disturbance observer combined with the sliding mode control method (DO-SMC). Simulation results are shown in Fig.3- Fig. 10.Fig.3 illustrates the trajectories of USVs, with the desired path represented by a dashed line and the actual path represented by a solid line. Fig. 4 - Fig.5 show the trajectory error using the FxDO-FxSMC method, compared with DO-SMC.It can be observed that after the occurrence of actuator faults, the FxDo-FxSMC scheme rapidly identifies the faults and compensates for them.The maximum re-convergence time (MRT） for the DO-SMC scheme is 230s and for the FxDO-FxSMC scheme is 42s, respectively, the convergence speed of $\mathrm { F x D O - F x S M C }$ has been improved by $7 7 . 7 \%$ .The mean absolute error (MAE) of the DO-SMC scheme is $0 . 0 2 7 5 \mathrm { m }$ ,while the MAE of the FxDO-FxSMC scheme is $0 . 0 1 0 1 \mathrm { m }$ . The path tracking error has been reduced by $6 3 . 3 \%$ . It has negligible impact on the tracking performance of the system and is able to effectively follow the desired path.

Fig.6- Fig.7 depict the variations in the actual forward velocity and heading of the three USVs under two methods. It can be observed that throughout the entire process, the proposed scheme enables the USVs to quickly track the desired values.Fig.8 demonstrates the performance of the sideslip angle observer，while Fig. 9 illustratesthe observation effectiveness of the disturbance observer for USV1 in terms of total disturbance. $t _ { 0 }$ is the start time, $t _ { 0 } = 3 0 0 \mathrm { s }$ ， $t _ { f }$ is the final time, $t _ { f } = 1 2 0 0 \mathrm { s }$ . In order to quantitatively compare the estimation performance of the two observers, Table 2 presents the performance metrics of the USV1 observers.It is evident that the MRT and lumped disturbance cumulative error of $\mathrm { F x D O }$ are significantly lower.

Table 2 Performance comparison of observer for USV1   

<table><tr><td>Observer</td><td>FxDO</td><td>DO</td></tr><tr><td>MRT(s)</td><td>28</td><td>55</td></tr><tr><td>l-a(N-s)</td><td>4.07</td><td>8.99</td></tr><tr><td>-ad · s)</td><td>0.18</td><td>1.09</td></tr><tr><td>| -anldr(N·m· s)</td><td>3.00</td><td>4.18</td></tr></table>

$$
\begin{array} { l } { \displaystyle \{ \mathrm { M A E } = \frac { 1 } { t _ { f } - t _ { 0 } } \int _ { t _ { 0 } } ^ { t _ { f } }  e ( t )  d t } \\ { \displaystyle \{ \mathrm { E C } = \int _ { t _ { 0 } } ^ { t _ { f } }  \tau _ { h ^ { 2 } } ( t )  d t \} } \\ { \displaystyle \{ \mathrm { M T V } = \frac { 1 } { t _ { f } - t _ { 0 } } \int _ { t _ { 0 } } ^ { t _ { f } }  \tau _ { h 1 } ( t + 1 ) - \tau _ { h 1 } ( t )  d t } \end{array}
$$

Table 3 Performance indicators for the USV1 controller   
Fig.10 presents the actual controller output, where an actuator fault occurs at 30Os.As the fault evolves,the desired control force value increases,resulting from the compensation effect of the disturbance observer.For the   

<table><tr><td colspan="2">Indexes</td><td>Items</td><td>FxD0-FxSMC</td><td>DO-SMC</td></tr><tr><td rowspan="3">EC</td><td>Tm1(N²·s)</td><td>982.32</td><td>1001.16</td><td rowspan="3"></td></tr><tr><td>Tm1 (N²· m²·s)</td><td>78.76</td><td>79.01</td></tr><tr><td>Tmu (N)</td><td>0.2033</td><td>0.2341</td></tr><tr><td rowspan="2">MTV</td><td></td><td></td><td></td><td></td></tr><tr><td>Thr1 (N·s)</td><td>0.0096</td><td>0.0556</td><td></td></tr></table>

purpose of conducting a more comprehensive quantitative comparison, the energy consumption (EC） and the mean total input variation (MTV) have been introduced to assess control performance.MTV is employed to describe the extent of control force oscillation. The detailed evaluation data can be found in Table 3.It is evident that the proposed algorithm possesses the advantages of fast convergence, high precision，and low energy consumption. It can be observed from the figure that the fixed-time sliding mode controller exhibits significantly faster convergence speed than the DO-SMC scheme,and the DO-SMC scheme shows more severe control force oscillation.

![](images/4c2af35781aeadb3695a1bd1bc13f00fb5a96b8b369235a0c74f8a68e5daddb1.jpg)  
Fig.4: The longitudinal and cross error of FxDO-FxSMC

![](images/10b92ece01b7c9aa0ceddb90532634602bd0df106073ea8e339f16bcd9439d05.jpg)  
Fig.5: The longitudinal and cross error of DO-SMC

![](images/d181be197947bd96c2b92568880cf335ef070d76eddd2cfbccf228902016c4bd.jpg)  
Fig. 6: Velocity and heading angle tracking performance of FxDO-FxSMC

![](images/78b2e22b579eed7385b450ef6d63e0a848b29c39bf6b5e66e1f8f7f169b94e70.jpg)  
Fig.7: Velocity and heading angle tracking performance of DO-SMC

![](images/ecd18121b4206d5166d996a0e0b7fc5dce9ced1bfef90dbc14ae96857b597d9f.jpg)  
Fig. 8: Sideslip angle estimation results of FxDO-FxSMC

This paper proposes a fixed-time sliding mode control method based on the fixed-time disturbance observer to solve the cooperative fault-tolerant control problem of USVs.A fixed-time disturbance observer is designed to estimate unknown environmental disturbances and actuator faults,enhancing the robustness of the control system and ensuring the convergence of estimation errors within a fixed time. Considering the time-varying sideslip angle，a fixed-time sideslip angle observer has been designed to enhance tracking accuracy. A fixed-time sliding mode control scheme is designed and applied to the cooperative control strategy of USVs,yielding favorable control performance by achieving system convergence within a fixed time, independent of the system's initial states. Finally, simulation results are conducted using three underactuated USVs to validate the effectiveness of the proposed method.

# 7Conclusion

# References

![](images/b0a07d28f74ce9920962f56d88e189b1b25aa65f6642471f29b93f15b442a568.jpg)  
Fig.9: Total disturbance estimation results of USV1

[1]Roberts G N. Trends in marine control systems[J]. Annual Reviews in Control, 2008,32(2): 263-269.   
[2] Xia G Q, Sun C, Zhao B, Xia X M, Sun X X. Neuroadaptive distributed output feedback tracking control for multiple marinesurfacevesselswith inputandoutput constraints[J].IEEE Access, 2019,7(1): 123076-123085.   
[3] ZuoZY,TieL. Distributedrobust finite-time nonlinearconsensus protocols for multi-agent systems[J]. International Journal of Systems Science, 20i4, 47(6): 1366-1375.   
[4] Wang N,Deng Z C. Finite-time fault estimator based fault-tolerance control for a surface vehicle with input saturations[J].IEEETransactionsonIndustrial Informatics,2020,16(2): 1172-1181.   
[5] Polyakov A. Nonlinear feedback design for fixed-time stabilizationoflinearcontrolsystems[]. IEEE Transactions on Automatic Control, 2012， 57(8): 2106-2110.   
[6] ZhangJQ Yu S H,Wu D F,Yan Y.Nonsingular fixed-time terminal sliding mode trajectory tracking control for marine surface vessels with anti-disturbances[J]. Ocean Engineering,2020,217:108158.   
[7] Zheng Z， Sun L，Xie L. Error-constrained LOS path following of a surface vessel with actuator saturation and faults[J].IEEE Transactions on Systems,Man，and Cybernetics: Systems,2017,48(10): 1794-1805.   
[8] Zhang J, Yu S, Yan Y.Fixed-time velocity-free sliding mode tracking control for marine surface vesselswith uncertainties and unknown actuator faults[J].Ocean Engineering,2020,201: 107107.   
[9] Polyakov A,Efimov D,Perruquetti W.Finite-time and fixed-time stabilization:Implicit Lyapunov function approach[J].Automatica,2015,51: 332-340.   
[10] Yao Q. Robust fixed-time trajectory tracking control of marine surface vessel with feedforward disturbance compensation[J].International Journal ofSystems Science,2022,53(4): 726-742.   
[11] SkjetneR，Fossen T I，Kokotovic P V. Adaptive maneuvering,with experiments, for a model ship in a marine control laboratory[J].Automatica, 2005, 41(2): 289-298.   
[12] Qian G, Zheng X,Wang J, et al. Equilateral triangular formation of unmanned surface vehicles for target tracking with event-triggered collision avoidance[J]. Ocean Engineering, 2023,267: 113211.

![](images/9fc7627352941414005b644696281beedaff065ff417da1348b549ee889e1d10.jpg)  
Fig.10: The control force results of USV1
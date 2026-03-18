# Disturbance observer-based formation control for multiple unmanned surface vessels

Han Sun\*   
Department of Intelligent Systems Science and   
Engineering, Harbin Engineering University of Harbin   
Harbin, Heilongjiang Province, China   
Sunhan65@hrbeu.edu.cn   
Qiusu Wang   
Department of Intelligent Systems Science and   
Engineering,Harbin Engineering University of Harbin   
Harbin, Heilongjiang Province, China   
wqsheu1214@163.com

Xiaogong Lin Department of Intelligent Systems Science and Engineering, Harbin Engineering University of Harbin Harbin, Heilongjiang Province, China linxiaogong@hrbeu.edu.cn

Chonglang Lai Department of Intelligent Systems Science and Engineering,Harbin Engineering University of Harbin Harbin,Heilongjiang Province, China lcl0131@hrbeu.edu.cn

Abstract—This paper investigates the problems of formation keeping and translational control for unmanned surface vessels (USVs) in the presence of model uncertainties and external disturbances.Firstly,an adaptive sliding mode disturbance observer is introduced to estimate environmental disturbances. Based on the proposed observer, the system can effectively estimate unknown disturbances within a finite time without requiring the knowledge of the upper bounds of the disturbance and its derivative.Then, based on the state information of the neighboring vessels,the communication relationship between multiple vessels and the estimated value of the disturbance,a formation controller is designed using the auxiliary dynamic system and the dynamic surface method and to realize the USVs formation control under the disturbance of the external environment.Finally,numerical simulations are conducted to confirm the effectiveness of the controller and observer proposed for multiple unmanned surface vessels.

# Keywords-Unmanned surface vessels; formation control; adaptive sliding mode observer

# I．INTRODUCTION

Currently，the formation control problem of multiple unmanned surface vessels (USVs) has become a hot topic in the field of ocean engineering. This paper focuses on the formation maintenance and translation control problem of multiple USVs under the influence of unknown environmental disturbances and model uncertainties.This problem arises in practical applications such as search and rescue missions.The external environmental disturbances and model uncertainties caused by the complexity of the marine environment cannot be ignored in the study of formation control.

To achieve formation maneuvering, some researchers have proposed several approaches.In [1],a distributed robust adaptive formation controller was proposed to achieve formation translation with the desired formation shape.In [2],the authors designed a decentralized adaptive formation controller that ensures uniformly ultimate boundedness of the closed-loop system with prescribed performance.In [3], the authors designed a distributed robust time-varying formation controller for vessels based on dynamic surface control techniques, adaptivelawsandgraph theory.In[4], the authors introduced an adaptive synchronization algorithm for unmanned surface vehicles in a directed communication graph, ensuring prescribed performance despite limited communication and disturbances. It guarantees synchronization to the leader while maintaining initial connectivity.

Based on the preliminary study,we propose a new formation control method based on an adaptive sliding mode disturbance observer. The main features are summarized as follows:a) The disturbance observer designed in this paper is advantageous in that it does not rely on the upper bound of the disturbance or its derivative.Additionally,the observer adopts a double-layer adaptive structure that leads to a smoother estimation of disturbances,which indirectly improves the performance of the controller; b) A USVs formation control method based on the leader-follower method is proposed. For the formation control problem in the presence of unknown external environmental perturbations,a second-order sliding-mode disturbance observer is applied to estimate the perturbations,and a controller based on the auxiliary dynamic system and dynamic surface method is designed

The paper is structured as follows. Section II introduces the model of USV and some related definitions and citations. Section III introduced the adaptive sliding mode disturbance observer and the formation controller.In Section IV, simulation examples verified the effectiveness of the proposed method. Conclusions are presented in Section V.

# II.MATHEMATICAL MODEL

The formation system studied in this paper is composed of a leader and $N$ followers. $N$ followers are represented by a vertex set $V = \{ 1 , 2 , \cdots , N \}$ ，and an undirected graph $G =$ $( V , E , A )$ is used to describe the communication connection between the followers.Here, $E \subseteq V \times V$ is the edge set, $A =$ $\left[ a _ { i j } \right] \in \mathbb { R } ^ { N \times N }$ represents the adjacency matrix, and $a _ { i j } > 0$ if the ith follower can receive position information from the jth follower,otherwise $a _ { i j } = 0$ . The degree diagonal matrix is $D = d i a g \{ d _ { 1 } , d _ { 2 } , \cdots , d _ { N } \}$ with $\begin{array} { r } { d _ { i } = \sum _ { j = 1 } ^ { N } a _ { i j } } \end{array}$ for $i =$ $1 , 2 , \cdots , N$ . The Laplacian matrix is $L = D - A$

In addition this paper used an augmented graph to describe the communication relationship between the reference signal and the follower,where the reference signal is regarded as a virtual leader that can only send state information to the follower and cannot receive the state information. The adjacency matrix of the leader is $A _ { 0 } = d i a g \{ a _ { i 0 } \}$ ,If the ith follower is able to receive a message from the leader $a _ { i 0 } = 1$ ， otherwise $a _ { i 0 } = 0$ . Define the information exchange matrix as $H = L + A _ { 0 }$ . The follower in the formation system is a fully actuated device and the model is expressed as:

$$
\begin{array} { r } { \left\{ \begin{array} { l l } { \dot { \eta } _ { i } = R ( \psi _ { i } ) v _ { i } } \\ { M _ { i } \dot { \nu } _ { i } + C _ { i } ( \nu _ { i } ) \nu _ { i } + D _ { i } ( \nu _ { i } ) \nu _ { i } = \tau _ { i w } + \tau _ { i } } \end{array} \right. } \end{array}
$$

where $\eta _ { i } = [ x _ { i } , y _ { i } , \psi _ { i } ] ^ { T } \in \mathbb { R } ^ { 3 }$ is the position vector for ith follower in the earth-frame,consisting of the longitudinal and transverse displacement $( x _ { i } , y _ { i } )$ , and the heading angle $\psi _ { i } \in [ 0 , 2 \pi ] ; \nu _ { i } = [ u _ { i } , v _ { i } , r _ { i } ] ^ { T } \in \mathbb { R } ^ { 3 }$ is the velocity vector for ith follower in the body-fixed frame,consisting of the surge velocity $u _ { i }$ , the sway velocity $v _ { i }$ , and the yaw rate $r _ { i } . R ( \psi _ { i } )$ is the rotation matrix expressed as:

$$
R ( \psi _ { i } ) = \left[ \begin{array} { c c c } { \cos ( \psi _ { i } ) } & { - \sin ( \psi _ { i } ) } & { 0 } \\ { \sin ( \psi _ { i } ) } & { \cos ( \psi _ { i } ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right]
$$

where the property $\| R ( \psi _ { i } ) \| = 1 . ~ M _ { i }$ is the inertial matrix including the added mass, which is invertible,symmetric and positive definite. $C _ { i } ( \nu _ { i } )$ is the Coriolis and centripetal matrix; $D _ { i } ( \nu _ { i } )$ is the damping matrix.

$$
\begin{array} { r } { M _ { i } = \left[ \begin{array} { c c c } { m _ { i ( 1 1 ) } } & { 0 } & { 0 } \\ { 0 } & { m _ { i ( 2 2 ) } } & { m _ { i ( 2 3 ) } } \\ { 0 } & { m _ { i ( 3 2 ) } } & { m _ { i ( 3 3 ) } } \end{array} \right] } \\ { C _ { i } ( \nu _ { i } ) = \left[ \begin{array} { c c c } { 0 } & { 0 } & { c _ { i ( 1 3 ) } } \\ { 0 } & { 0 } & { c _ { i ( 2 3 ) } } \\ { c _ { i ( 3 1 ) } } & { c _ { i ( 3 2 ) } } & { 0 } \end{array} \right] } \\ { D _ { i } ( \nu _ { i } ) = \left[ \begin{array} { c c c } { d _ { i ( 1 1 ) } } & { 0 } & { 0 } \\ { 0 } & { d _ { i ( 2 2 ) } } & { d _ { i ( 2 3 ) } } \\ { 0 } & { d _ { i ( 3 2 ) } } & { d _ { i ( 3 3 ) } } \end{array} \right] } \end{array}
$$

where $m _ { i ( 1 1 ) } = m _ { i } - X _ { \dot { u } _ { i } }$ ， $m _ { i ( 2 2 ) } = m _ { i } - Y _ { \dot { v } _ { i } }$ ， $m _ { i ( 2 3 ) } =$ $m _ { i ( 3 2 ) } = m _ { i } x _ { g _ { i } } - Y _ { \dot { r } _ { i } } , m _ { i ( 3 3 ) } = I _ { z _ { i } } - N _ { \dot { r } _ { i } } , c _ { i ( 3 1 ) } = -$ $c _ { i ( 3 1 ) } = - c _ { i ( 1 3 ) } =$ $m _ { i ( 2 2 ) } v _ { i } + m _ { i ( 2 3 ) } r _ { i } , c _ { i ( 3 2 ) } = - c _ { i ( 2 3 ) } = - m _ { i ( 1 1 ) } u _ { i } ,$ $d _ { i ( 1 1 ) } =$ $- X _ { u _ { i } } - X _ { | u _ { i } | u _ { i } } | u _ { i } |$ $\vert u _ { i } \vert \ , \ d _ { i ( 2 2 ) } = - Y _ { v _ { i } } - Y _ { \vert v _ { i } \vert v _ { i } } \vert v _ { i } \vert - Y _ { \vert r _ { i } \vert v _ { i } } \vert r _ { i } \vert$ ， $d _ { i ( 2 3 ) } = - Y _ { r _ { i } } - Y _ { | v _ { i } | r _ { i } | v _ { i } | } - Y _ { | r _ { i } | r _ { i } } | r _ { i } | , d _ { i ( 3 2 ) } = - N _ { | v _ { i } | v _ { i } } | v _ { i } | -$ $N _ { | r _ { i } | v _ { i } } | r _ { i } | - N _ { v _ { i } } , d _ { i ( 3 3 ) } = - N _ { r _ { i } } - N _ { | v _ { i } | r _ { i } } | v _ { i } | - N _ { | r _ { i } | r _ { i } } | r _ { i }$ Here, $m _ { i }$ is the mass of the ith follower, $I _ { z _ { i } }$ is the moment of inertia about the earth-fixed frame, $x _ { g _ { i } }$ is the distance from the origin of the body-fixed frame to the center of gravity of the ith follower. The other symbols $X _ { * } , Y _ { * }$ ，and $N _ { * }$ are the corresponding hydrodynamic derivatives. ${ \boldsymbol \tau } _ { i } = [ \tau _ { i 1 } , \tau _ { i 2 } , \tau _ { i 3 } ] ^ { T }$ isthe control vector for ith follower produced by the propulsion system, consisting of control forces $\tau _ { i 1 }$ in surge, $\tau _ { i 2 }$ in sway,and moment $\tau _ { i 3 }$ in yaw. $\tau _ { i w } \in \mathbb { R } ^ { 3 }$ isthe environmental disturbance vector.

Assumption 1. For the USVs, the quality matrix satisfies $M = M ^ { T } > 0$ ，and the second derivative of the system's composite interference term is bounded, that is $\ddot { \tau } _ { i w } \leq L _ { i } < \infty$

Assumption 2. The communication topology graph $G$ consisting of USVs in a formation network is directed and connected. And there is at least one vessel in the followers that is connected to the leader.

# III. CONTROLLER DESIGN

In this section, the control objective of the USV leaderfollower cooperative formation is to design a distributed formation control law for each vessel based on its own state $( \eta _ { i } , \nu _ { i } )$ and the neighbor position vectors $\eta _ { j \vert _ { j \in N i } }$ ， given a cluster of multiple vessels,an unmanned surface vessel model, and a communication topology modeled as an undirected graph. The aim is to achieve a pre-specified formation for the cluster. i.e.

$$
\operatorname* { l i m } _ { t \to \infty } \| \eta _ { i } - \Delta _ { i } - \eta _ { r } \| \le \delta , \quad i = 1 , \cdots , N
$$

where $\Delta _ { i }$ is the formation shape of the ith follower relative to the virtual leader.

A. Design ofa double-layer adaptive finite-time sliding mode disturbance observer.

Lemma $1 ^ { \left[ 5 \right] }$ . Consider the dynamic system as follows:

$$
\begin{array} { r } { \sigma ( t ) = a ( t ) + u _ { s } ( t ) } \end{array}
$$

where $\sigma$ is the sliding mode variable, $u _ { s } ( t )$ denotes the control input, and $a ( t )$ denotes the uncertainty term satisfying $| a ( t ) | < a _ { 1 }$ ， where $a _ { 1 }$ is an unknown constant. The control input is selected as:

$$
\boldsymbol { u } _ { s } ( t ) = - ( k _ { s } ( t ) + \eta _ { s } ) s g n \big ( \sigma ( t ) \big )
$$

where $\eta _ { s } > 0$ ,and the adaptive law is:

$$
\begin{array} { r } { \left\{ \begin{array} { c } { k _ { s } \dot { ( } t ) = - [ R _ { s } + r _ { s } ( t ) ] s g n ( \delta _ { s } ) } \\ { \dot { r _ { s } } ( t ) = \left\{ \gamma _ { s } | \delta _ { s } ( t ) | , i f | \delta _ { s } ( t ) | > \Delta _ { s } \right. } \\ { \left. 0 , o t h e r w i s e \right. } \end{array} \right. } \end{array}
$$

where $\begin{array} { r } { \delta _ { s } ( t ) = k _ { s } ( t ) - \frac { | \overline { { u } } _ { s } | } { \alpha _ { s } } - \epsilon _ { s } , \overline { { u } } _ { s } } \end{array}$ is the filtered estimate of the equivalent control. If there exists a positive number $0 <$ $\alpha _ { s } < 1 , \ \epsilon _ { s } > 0 , \ \Delta _ { s } > 0 , \ \gamma _ { s } > 0$ satisfying the following condition:

$$
\frac { 1 } { 4 } \epsilon ^ { 2 } > \Delta _ { s } ^ { 2 } + \frac { 1 } { \gamma _ { s } } \bigg ( \frac { q _ { s } a _ { 1 } } { \alpha _ { s } } \bigg ) ^ { 2 }
$$

where $q _ { s } > 1$ satisfying $q _ { s } a _ { 1 } > | \dot { \bar { u } } _ { s } | ,$ ，then the system will reach the sliding mold surface in a finite time and produce a sliding mold motion.

# Lemma $2 ^ { [ 6 ] }$ Consider the following scalar system:

$$
{ \dot { x } } = - { \frac { m c } { n a } } \bigg ( { \frac { 1 } { b } } x ^ { \frac { m - n } { m } } + b x ^ { \frac { m + n } { m } } \bigg )
$$

where, $a , \ b , \ c$ is positive constant, $n > 0$ is even, $m > n$ is odd. Then, the equilibrium point of the above scalar system is finite time stable and the convergence time is

$$
T _ { f } = \frac { a } { c } \tan ^ { - 1 } \left( b x ^ { \frac { n } { m } } ( 0 ) \right) < \frac { a \pi } { 2 c }
$$

The first major work of this section is given next, which is the design of a disturbance observer to estimate the composite disturbance $\tau _ { i w }$ of the system. Firstly, the following auxiliary error vector is introduced:

$$
e _ { i 0 } = z _ { i } - v _ { i }
$$

where, $\mathbf { z } _ { \mathrm { i } } = [ z _ { i 1 } , z _ { 2 i } , z _ { 3 i } ] ^ { T }$ is an auxiliary variable the specific dynamics are designed as follows:

$$
\begin{array} { c } { { M _ { i } \dot { z } _ { i } = - D _ { i } v _ { i } - C _ { i } v _ { i } + \tau _ { i s } } } \\ { { - { \displaystyle \frac { m c } { n a b } } M e _ { i 0 } ^ { \frac { m - n } { m } } - { \displaystyle \frac { m c b } { n a } } M _ { i } e _ { i 0 } ^ { \frac { m + n } { m } } + v _ { i z } } } \end{array}
$$

where $a , \ b , \ c$ is a positive definite design parameter, $n > 0$ is even, $m > n$ is $\mathrm { o d d } , v _ { i z } = \left[ v _ { i z , 1 } , v _ { i z , 2 } , v _ { i z , 3 } \right] ^ { T }$ is the variable to be designed. Combining (1) and (10) is given as:

$$
M _ { i } \dot { e } _ { i 0 } = - \frac { m c } { n a b } M _ { i } e _ { i 0 } ^ { \frac { m - n } { m } } - \frac { m c b } { n a } M _ { i } e _ { i 0 } ^ { \frac { m + n } { m } } + v _ { i z } - \tau _ { i w }
$$

Define sliding mode variable:

$$
\varOmega _ { i } = M _ { i } \dot { e } _ { i 0 } + \frac { m c } { n a b } M _ { i } e _ { i 0 } ^ { \frac { m - n } { m } } + \frac { m c b } { n a } M _ { i } e _ { i 0 } ^ { \frac { m + n } { m } }
$$

The derivation of this is given as:

$$
\dot { \varOmega } _ { i } = \dot { v } _ { i z } - \dot { \tau } _ { i w }
$$

Therefore $\dot { v } _ { i z }$ can be designed as follows:

$$
\begin{array} { r } { \dot { v } _ { i z } = - ( \mathsf { r } k _ { i o } ( t ) \mathsf { \lrcorner } + \mathsf { r } \eta _ { i o } \mathsf { \lrcorner } ) \operatorname { s g n } ( \varOmega _ { i } ) } \end{array}
$$

where $\eta _ { i 0 } = \left[ \eta _ { i 0 , 1 } , \eta _ { i 0 , 2 } , \eta _ { i 0 , 3 } \right] ^ { T } , k _ { i 0 } = \left[ k _ { i 0 , 1 } , k _ { i 0 , 2 } , k _ { i 0 , 3 } \right] ^ { T }$ ， $\eta _ { i 0 , n }$ is the smaller positive number, $k _ { i 0 , n }$ is the time-varying gain to be designed. According to (17) and (18), it can be obtained that:

$$
\dot { \Omega } _ { i } = - \left( \eta _ { i 0 , n } + k _ { i 0 , n } ( t ) \right) s g n ( \varOmega _ { i } ) - \dot { \tau } _ { i w , n } , n = 1 , 2 , 3
$$

It is worth noting that a sufficient condition for generating a sliding mode motion in finite time is that the $k _ { i 0 , n } ( t ) >$ $\left| \dot { \tau } _ { i w , n } \right|$ . To improve the utility of adaptive laws, according to Lemma 1, the gain parameters are given by the double-layer adaptive law:

$$
\dot { k } _ { i 0 , n } ( t ) = - \big [ R _ { i 0 , n } + r _ { i 0 , n } ( t ) \big ] s g n \big ( \delta _ { i 0 , n } \big ) , n = 1 , 2 , 3
$$

$$
\begin{array} { r } { \dot { \gamma } _ { i 0 , n } ( t ) = \Big \{ \gamma _ { i 0 , n } \big | \delta _ { i 0 , n } ( t ) \big | , i f \big | \delta _ { i 0 , n } ( t ) \big | > A _ { i 0 , n } } \\ { 0 , o t h e r w i s e } \end{array}
$$

where $\varDelta _ { i 0 , n }$ and $\gamma _ { i 0 , n }$ are parameters to be designed, $R _ { i 0 , n }$ is a fixed number of normal. Obviously, the first layer of the adaptive law (20) directly determines the amplitude of the switching signal $k _ { i 0 , n }$ in (18).The variation of $k _ { i 0 , n }$ is also influenced by the adaptive parameters $\gamma _ { i 0 , n }$ of the second layer. The specific, parameters $\delta _ { i 0 , n } ( t )$ and $\bar { u } _ { \mathrm { i e q , n } }$ are given by the following equation:

$$
\delta _ { i 0 , n } ( t ) = k _ { i 0 , n } ( t ) - \frac { 1 } { \alpha _ { i 0 , n } } \big | \bar { u } _ { i e q , n } \big | - \epsilon _ { i 0 , n } , n = 1 , 2 , 3
$$

$$
\begin{array} { r } { \bar { u } _ { i e q , n } = \frac { 1 } { \tau _ { i o , n } } \left[ - \left( \eta _ { i 0 , n } + k _ { i 0 , n } ( t ) \right) s g n ( \varOmega _ { i } ) - \bar { u } _ { i e q , n } \right] , } \end{array}
$$

$$
n = 1 , 2 , 3
$$

where $\tau _ { i o , n }$ is time constant, $\alpha _ { i 0 , n } , \epsilon _ { i 0 , n }$ is the parameter to be designed.

# Theorem 1

Consider the system (1） and design the adaptive sliding mode observer (14) and (18), where the gain parameters are given by the two-layer adaptive law (20) and (21). where $0 <$ $\alpha _ { i 0 , n } { < } 1$ ,and $\Delta _ { i 0 , n } , \gamma _ { i 0 , n } ,$ $\epsilon _ { i 0 , n }$ satisfied the following inequality:

$$
\frac { 1 } { 4 } \epsilon _ { i 0 , n } ^ { 2 } > \left( { { \varDelta } _ { i 0 , n } } \right) ^ { 2 } + \frac { 1 } { \gamma _ { i 0 , n } } \bigg ( \frac { q _ { i 0 , n } { L _ { i n } } } { \alpha _ { i 0 , n } } \bigg ) ^ { 2 } , n = 1 , 2 , 3
$$

where $q _ { i 0 , n } > 1$ can ensure design margin of $q _ { i 0 , n } L _ { i n } >$ $\left| \bar { u } _ { i e q , n } \right|$ ，the sliding condition $k _ { i 0 , n } ( t ) > \left| \dot { d } _ { i n } \right|$ can be achieved within a finite time.Accordingly, $e _ { i 0 }$ converges to zero within a finite time,and the disturbance estimation is obtained as follows:

$$
\hat { \tau } _ { i w } = v _ { i z }
$$

Proof. For the sliding mode dynamics (17) as well as the adaptive law (20) (21),it follows from Lemma 2 that the sufficient condition $k _ { i 0 , n } ( t ) > \left| \dot { d } _ { i n } \right|$ for the sliding mode is reached in finite time,，i.e. the sliding variable $\varOmega _ { i }$ converges to zero in finite time. Thus according to (15) and (16), it is obtained:

$$
{ \dot { e _ { 0 } } } = - { \frac { m c } { n a b } } e _ { 0 } ^ { \frac { m - n } { m } } - { \frac { m c b } { n a } } e _ { 0 } ^ { \frac { m + n } { m } }
$$

Thus, according to Lemma 2, $e _ { 0 }$ will converge to zero in finite time.Further,by the definition of the sliding mode surface, it follows that $v _ { i z }$ will converge in finite time to the disturbance $\tau _ { i w }$ .Proof of Theorem 1 is complete.

# B. Formation controller design

An auxiliary dynamic system is applied to deal with the problem of actuator saturation constraints. The auxiliary dynamic system is designed as:

$$
\begin{array} { r } { \left\{ \dot { \xi } _ { i 1 } = - L _ { i 1 } \xi _ { i 1 } + a _ { i d } R ( \psi _ { i } ) \xi _ { i 2 } \right. } \\ { \left. \dot { \xi } _ { i 2 } = - L _ { i 2 } \xi _ { i 2 } + M _ { i } ^ { - 1 } \Delta \tau _ { i } \right. \qquad } \end{array}
$$

where $a _ { i d } = d _ { i } + a _ { i 0 }$ ， $\begin{array} { r } { d _ { i } = \sum _ { j \in N _ { i } } a _ { i j } } \end{array}$ ， $\varDelta \tau _ { i } = \tau _ { i } - \tau _ { i c }$ is the difference between the actual control input and the theoretical control input, $L _ { i 1 } , L _ { i 2 } \in \mathbb { R } ^ { 3 }$ is a positive definite diagonal matrix, $\xi _ { i 1 } , \xi _ { i 2 }$ is the auxiliary state vector.

# Step 1:

Define the position error vector $z _ { i 1 }$

$$
\begin{array} { r l r } {  { z _ { i 1 } = \sum _ { j \in N _ { i } } a _ { i j } [ \eta _ { i } - \Delta _ { i } - ( \eta _ { j } - \Delta _ { j } ) ] } } \\ & { } & { + a _ { i 0 } ( \eta _ { i } - \eta _ { r } - \Delta _ { i } ) - \xi _ { i 2 } } \end{array}
$$

The result of the derivation is as follows:

$$
\begin{array} { c } { \dot { z } _ { i 1 } = a _ { i d } R ( \psi ) v _ { i } - \displaystyle \sum _ { j \in N _ { i } } a _ { i j } R ( \psi ) v _ { j } - a _ { i 0 } \dot { \eta _ { r } } } \\ { + L _ { i 1 } \xi _ { i 1 } - a _ { i d } R ( \psi _ { i } ) \xi _ { i 2 } } \end{array}
$$

Then the virtual control law $\alpha _ { i 1 }$ is designed, which is of the form:

$$
\begin{array} { l } { \displaystyle \alpha _ { i 1 } = \frac { R ^ { T } ( \psi _ { i } ) } { a i d } } \\ { \displaystyle \qquad \left[ - K _ { i 1 } z _ { i 1 } + \sum _ { j \in N _ { i } } a _ { i j } R ( \psi ) v _ { j } + a _ { i 0 } \dot { \eta _ { r } } - L _ { i 1 } \xi _ { i 1 } \right] } \end{array}
$$

where $K _ { i 1 } \in \mathbb { R } ^ { 3 }$ is a positive definite diagonal matrix.

Next the output of the second-order filter is applied instead of the direct derivation of the virtual control law to avoid the

differential explosion problem caused by the traditional backstepping method,and the following second-order filter is defined:

$$
\begin{array} { r } { \dot { \bar { \alpha } } _ { i 1 } = \omega _ { n } \alpha _ { i 2 } \qquad } \\ { \dot { \alpha } _ { i 2 } = 2 \zeta \omega _ { \mathrm { n } } \alpha _ { i 2 } - \omega _ { n } ( \bar { \alpha } _ { i 1 } - \alpha _ { i 1 } ) \qquad } \end{array}
$$

where $\zeta$ is the damping ratio, $\omega _ { n }$ is the intrinsic frequency, $\alpha _ { i 1 }$ is the input to the filter, $\bar { \alpha } _ { i 1 }$ is the output of the filter, the initial state of the filter is $\alpha _ { i 1 } = 0 , \bar { \alpha } _ { i 1 } = 0 , \alpha _ { i 2 } = 0$

In order to eliminate the filtering error $( \bar { \alpha } _ { i 1 } - \alpha _ { i 1 } )$ ，the filtering compensation signal is designed as follows:

$$
\dot { \pi } _ { i 1 } = K _ { i 1 } \pi _ { i 1 } + a _ { i d } R ( \psi ) ( \dot { \bar { \alpha } } _ { i 1 } - \alpha _ { i 1 } )
$$

Define the position compensation error as:

$$
s _ { \mathrm { i } 1 } = z _ { i 1 } - \pi _ { i 1 }
$$

# Step 2

Define the velocity error vector as :

$$
\mathbf { z } _ { \mathrm { i } 2 } = v _ { i } - \dot { \bar { \alpha } } _ { i 1 } - \xi _ { i 2 }
$$

Derivation of the above equation gives

$$
\begin{array} { r } { M _ { i } \dot { z } _ { i 2 } = - C _ { i } ( \nu _ { i } ) \nu _ { i } - D _ { i } ( \nu _ { i } ) \nu _ { i } + \tau _ { i d } } \\ { + \tau _ { i w } - M _ { i } ( \dot { \alpha } _ { i 1 } - L _ { i 2 } \xi _ { i 2 } ) \quad } \end{array}
$$

Let $s _ { i 2 } = z _ { i 2 }$ and design the following control law for the USVs formation controller:

$$
\begin{array} { r } { \tau _ { i c } = - K _ { i 2 } s _ { i 2 } + C _ { i } ( \nu _ { i } ) \nu _ { i } + D _ { i } ( \nu _ { i } ) \nu _ { i } \qquad } \\ { + M _ { i } ( \dot { \alpha } _ { i d } - L _ { i 2 } \xi _ { i 2 } ) - \hat { \tau } _ { i w } - a _ { i d } R ^ { T } ( \psi ) s _ { i 1 } } \end{array}
$$

# C. Stability analysis

According to Equations (27), (33), (34), the Lyapunov function is chosen:

$$
\dot { V _ { i } } = \Sigma _ { \mathrm { i = 1 } } ^ { n } \left\{ \frac { 1 } { 2 } s _ { \mathrm { i 1 } } ^ { T } s _ { \mathrm { i 1 } } + \frac { 1 } { 2 } s _ { \mathrm { i 2 } } ^ { T } \mathsf { M } s _ { \mathrm { i 2 } } + \frac { 1 } { 2 } \xi _ { i 1 } ^ { T } \xi _ { i 1 } + \frac { 1 } { 2 } \xi _ { i 2 } ^ { T } \xi _ { i 2 } \right\}
$$

Derivation of the above equation gives:

$$
\dot { V } _ { i } = \Sigma _ { \mathrm { i = } 1 } ^ { n } \big \{ { s _ { i 1 } ^ { T } \dot { s } _ { i 1 } + s _ { i 2 } ^ { T } M \dot { s } _ { i 2 } + \xi _ { i 1 } ^ { T } \dot { \xi } _ { i 1 } + \xi _ { i 2 } ^ { T } \dot { \xi } _ { i 2 } } \big \}
$$

According to Equations (27) and (33),the first term of (34) is:

$$
\begin{array} { r l } { s _ { i 1 } ^ { T } \dot { s } _ { i 1 } = s _ { i 1 } ^ { T } ( z _ { i 1 } - \pi _ { i 1 } ) } \\ { = } & { s _ { i 1 } ^ { T } ( - \displaystyle { \sum _ { j \in M _ { i } } a _ { j } R ( \psi _ { j } ) } v _ { j } } \\ { \quad } & { \quad + a _ { i d 1 } R ( \psi _ { i } ) ( s _ { i 2 } + \bar { \alpha } _ { i 1 } + \xi _ { i 2 } ) } \\ { \quad } & { \quad - a _ { i 0 } \eta _ { r } - \bar { \xi } _ { i 1 } - \bar { \pi } _ { i 1 } ) } \\ { = } & { s _ { i 1 } ^ { T } ( - \displaystyle { \sum _ { j \in M _ { i } } a _ { i j } R ( \psi _ { j } ) } v _ { j } } \\ { \quad } & { \quad + a _ { i d } R ( \psi _ { i } ) ( s _ { i 2 } + \xi _ { i 2 } ) + a _ { i d } R ( \psi _ { i } ) ( \bar { \alpha } _ { i 1 } - \alpha _ { i 1 } ) } \\ { \quad } & { \quad + a _ { i d } R ( \psi _ { i } ) \alpha _ { i 1 } - a _ { i 0 } \bar { \eta } _ { r } - \bar { \xi } _ { i 1 } - \bar { \pi } _ { i 1 } ) } \end{array}
$$

Substituting (27) and (32) into the above equation gives:

$$
\begin{array} { l } { { \displaystyle s _ { i 1 } ^ { T } \dot { s } _ { i 1 } = s _ { i 1 } ^ { T } ( - \sum _ { j \in N _ { i } } a _ { i j } R \big ( \psi _ { j } \big ) v _ { j } + a _ { i d } R ( \psi _ { i } ) s _ { i 2 } } } \\ { ~ + a _ { i d } R ( \psi _ { i } ) \alpha _ { i c } - a _ { i 0 } \dot { \eta } _ { d } + L _ { i 1 } \xi _ { i 1 } + K _ { i 1 } \dot { \pi } _ { i 1 } ) }  \\ { { \displaystyle ~ = s _ { i 1 } ^ { T } ( a _ { i d } R ( \psi _ { i } ) s _ { i 2 } - K _ { i 1 } z _ { i 1 } + K _ { i 1 } \pi _ { i 1 } ^ { \prime } ) } } \\ { ~ = a _ { i d } R ( \psi _ { i } ) s _ { i 1 } ^ { T } s _ { i 2 } - s _ { i 1 } ^ { T } K _ { i 1 } s _ { i 1 } } \end{array}
$$

According to (34) (35) and Young's inequality, the second term in (37) is as follows:

$$
\begin{array} { r l } & { s _ { i 2 } ^ { T } M \dot { s } _ { i 2 } = s _ { i 2 } ^ { T } ( - K _ { i 2 } s _ { i 2 } - \hat { \tau } _ { i w } ( t ) - a _ { i d } R ^ { T } ( \psi _ { i } ) s _ { i 1 } + \tau _ { i w } ) } \\ & { \quad \quad = - s _ { i 2 } ^ { T } K _ { i 2 } s _ { i 2 } - a _ { i d } R ^ { T } ( \psi _ { i } ) s _ { i 2 } ^ { T } s _ { i 1 } } \\ & { \quad \quad \quad + s _ { i 2 } ^ { T } \big ( \tau _ { i w } - \hat { \tau } _ { i w } ( t ) \big ) } \\ & { \quad \quad \quad \leq - s _ { i 2 } ^ { T } K _ { i 2 } s _ { i 2 } - a _ { i d } R ^ { T } ( \psi _ { i } ) s _ { i 2 } ^ { T } s _ { i 1 } + \displaystyle \frac { 1 } { 2 } s _ { i 2 } ^ { T } s _ { i 2 } } \\ & { \quad \quad \quad \quad + \displaystyle \frac { 1 } { 2 } \big ( \tau _ { i w } - \hat { \tau } _ { i w } ( t ) \big ) ^ { T } \big ( \tau _ { i w } - \hat { \tau } _ { i w } ( t ) \big ) } \end{array}
$$

Based on (27) and Young's inequality, the third term in (37) is as follows:

$$
\begin{array} { r l } & { \xi _ { i 1 } ^ { T } \xi \cdot \underline { { \cdot } } _ { i 1 } = \xi _ { i 1 } ^ { T } ( - L _ { i 1 } \xi _ { i 1 } + a _ { i d } R ( \psi _ { i } ) \xi _ { i 2 } ) } \\ & { \qquad \leq - \xi _ { i 1 } ^ { T } L _ { i 1 } \xi _ { i 1 } + \displaystyle \frac { a _ { i d } } { 2 } \xi _ { i 1 } ^ { T } \xi _ { i 1 } + \frac { a _ { i d } } { 2 } \xi _ { i 2 } ^ { T } \xi _ { i 2 } } \end{array}
$$

The fourth item of the ditto is as follows:

$$
\begin{array} { r l } & { \xi _ { i 2 } ^ { T } \dot { \xi } _ { i 2 } = \xi _ { i 2 } ^ { T } ( - L _ { i 2 } \xi _ { i 2 } + M _ { i } ^ { - 1 } \Delta \tau _ { i } ) } \\ & { \quad \quad \quad = - \xi _ { i 2 } ^ { T } L _ { i 2 } \xi _ { i 2 } + \xi _ { i 2 } ^ { T } M _ { i } ^ { - 1 } \Delta \tau _ { i } } \\ & { \quad \quad \quad \leq - \xi _ { i 2 } ^ { T } L _ { i 2 } \xi _ { i 2 } + \frac { \lambda _ { \operatorname* { m a x } } ( M _ { i } ^ { - 1 } ) } { 2 } \xi _ { i 2 } ^ { T } \xi _ { i 2 } } \\ & { \quad \quad \quad + \frac { \dot { \lambda } _ { \operatorname* { m a x } } ( M _ { i } ^ { - 1 } ) } { 2 } \| \Delta \tau _ { i } \| ^ { 2 } } \end{array}
$$

Substituting (40-43) into (37) gives:

$$
\begin{array} { r l } { \bar { \zeta } _ { 2 } ^ { \lambda } = } & { \frac { 3 } { 8 \pi } \left( \begin{array} { c } { - \frac { 5 } { 8 } \pi \bar { U } _ { 3 } \bar { U } _ { 4 } \bar { U } _ { 5 } - z \frac { 5 } { 2 8 } \bar { U } _ { 4 } \bar { U } _ { 5 } + \frac { 1 } { 2 } \frac { 1 } { 2 } \bar { U } _ { 5 } \bar { U } _ { 4 } } \\ { + \frac { 1 } { 2 } \left( \bar { U } _ { 5 } - \bar { U } _ { 4 } \bar { U } _ { 5 } \right) \left( \bar { U } _ { 1 } - \bar { U } _ { 4 } \bar { U } _ { 5 } - \bar { U } _ { 4 } \bar { U } _ { 4 } \right) - \bar { \zeta } _ { 1 } \bar { U } _ { 1 } \bar { U } _ { 4 } } \\ { + \frac { 1 } { 2 } \left( \bar { U } _ { 6 } ^ { 2 } \bar { U } _ { 5 } + \bar { U } _ { 4 } \right) ^ { 2 } \left( \bar { U } _ { 1 } - \bar { U } _ { 4 } \bar { U } _ { 5 } - \bar { U } _ { 4 } \bar { U } _ { 2 } \right) } \\ { - \frac { 4 \bar { U } _ { 5 } \pi \bar { U } _ { 4 } \bar { U } _ { 5 } + \bar { U } _ { 4 } } { 2 } \frac { \bar { U } _ { 6 } \bar { U } _ { 5 } } { 2 4 } z \bar { U } _ { 5 } ^ { 2 }  } \end{array} \right) } \\ { \right)\leq } &  \frac { 3 } { 8 \pi } \left( \begin{array} { c } { - \frac { 3 } { 4 } \alpha _ { 3 } \alpha _ { 1 } \bar { U } _ { 4 } z \bar { U } _ { 5 } } \\ { - \frac { 1 } { 4 } \alpha _ { 3 } ( \bar { U } _ { 4 } z ) ^ { - 2 } \alpha _ { 2 } \bar { U } _ { 5 } ^ { 2 } \bar { U } _ { 4 } } \\  - \frac { 3 } { 4 } \alpha _ { 3 } ( \bar { U } _ { 4 } \end{array} \end{array}
$$

$$
\begin{array} { l } { { \mathrm { ~ / h e r e ~ } \lambda _ { \operatorname* { m i n } } ( K _ { i 1 } ) > 0 , \lambda _ { \operatorname* { m i n } } ( K _ { i 2 } ) - \frac { 1 } { 2 } > 0 , } } \\ { { \lambda _ { \operatorname* { m i n } } ( L _ { i 1 } ) - \displaystyle \frac { a _ { i d } } { 2 } > 0 , \lambda _ { \operatorname* { m i n } } ( L _ { i 2 } ) - \displaystyle \frac { a _ { i d } + \lambda _ { \operatorname* { m a x } } ( M _ { i } ^ { - 1 } ) } { 2 } > 0 } } \end{array}
$$

According to Theorem 1,the disturbance error $\dot { \varOmega } _ { i } = \tau _ { i w } -$ ${ \hat { \tau } } _ { i w } ( t )$ can converge to O in finite time,so the upper bound on the constant term is:

$$
C _ { i 1 } = \sum _ { i = 1 } ^ { n } \left\{ \frac { \lambda _ { \operatorname* { m a x } } ( M _ { i } ^ { - 1 } ) } { 2 } \left. \bar { \Delta } _ { i } \right. ^ { 2 } + \frac { 1 } { 2 } \left. \dot { \mathcal { \Omega } } _ { i } \right. ^ { 2 } \right\}
$$

Equation (44) can be written as:

$$
{ \dot { V } } _ { i } \leq - \sum _ { i = 1 } ^ { n } \left\{ \mu _ { i } V _ { i } \right\} + C _ { i 1 }
$$

where

$$
\mu _ { i } = \operatorname* { m i n } \left( { 2 \lambda _ { \operatorname* { m i n } } ( K _ { i 1 } ) , 2 \lambda _ { \operatorname* { m i n } } ( K _ { i 2 } ) - 1 , 2 \lambda _ { \operatorname* { m i n } } ( L _ { i 1 } ) - a _ { i d } , } \right)
$$

In response to the above analysis, the theorem is summarized as follows:

# Theorem 2

For the kinematic and dynamic models of USVs (1), under the assumption that the conditions are valid, the USVs formation control law designed according to the second-order sliding-mode interference observer (25)， the auxiliary dynamic system (27),and the filter (31),and the selection of the appropriate parameters can make all the signals in the closed-loop control system consistent with the eventual boundedness,realizing that the USVs form formations in accordance with the desired relative positions and keep the formation to follow the movement of the desired trajectories.

# Proof.

The result of solving inequality (46) is shown below:

$$
0 \leq V _ { i } ( t ) \leq { \frac { c _ { i 1 } } { \mu _ { i } } } + \left( V _ { i c } ( t ) - { \frac { c _ { i 1 } } { \mu _ { i } } } \right) e ^ { - \mu _ { i } t }
$$

From the inequality, $V _ { i } ( t )$ is uniformly and ultimately bounded,the signals $s _ { i 1 } , s _ { i 2 }$ ， $\xi _ { i 1 }$ and $\xi _ { i 2 }$ in the system are uniformly and ultimately bounded by the Lyapunov function. Combining the Lyapunov function (38) with the inequality (47) yields

$$
0 \leq \| s _ { i 1 } \| \leq \sqrt { \frac { 2 C _ { i 1 } } { \mu _ { i } } + 2 \left( V _ { i } ( t ) - \frac { C _ { i 1 } } { \mu _ { i } } \right) e ^ { - \mu _ { i } t } }
$$

For any $\begin{array} { r } { \theta _ { s i 1 } \geq \sqrt { \frac { 2 C _ { i 1 } } { \mu _ { i } } } , \theta _ { \xi i 1 } \geq \sqrt { 2 C _ { i 1 } / l _ { i } } , l _ { i } = \lambda _ { \operatorname* { m i n } } ( L _ { i 1 } ) - } \end{array}$ $\frac { a _ { i d } } { 2 } ;$ there exists aconstant $T _ { s i 1 }$ for all the $t > T _ { s i 1 }$ ， such that $\| s _ { i 1 } \| \leq \theta _ { s i 1 } , \| \xi _ { 1 } \| \leq \theta _ { \xi i 1 } \circ$

To prove that $z _ { i 1 }$ is bounded, it is also necessary to show that $\pi _ { i 1 }$ is bounded,by a Lyapunov function chosen with respect to the signal compensated by the filtering error as follows:

$$
V _ { i \pi } = \frac { 1 } { 2 } { \sum _ { i = 1 } ^ { n } \pi _ { i 1 } ^ { T } \pi _ { i 1 } }
$$

Derivation of both sides of the above equation with respect to time is obtained:

$$
\begin{array} { r l } & { \tilde { V } _ { i n } = \displaystyle \sum _ { i = 1 } ^ { n } \pi _ { i } ^ { \mathrm { T } } \bar { \pi } _ { i } \bar { \pi } _ { i } } \\ & { = \displaystyle \sum _ { i = 1 } ^ { n } \pi _ { i } ^ { \mathrm { T } } \Big ( - K _ { i n } \pi _ { i 1 } + \alpha _ { i i } R ( \psi _ { i j } ) ( \bar { \pi } _ { i 1 } - \alpha _ { i \ell } ) \Big ) } \\ & { \le \displaystyle \sum _ { i = 1 } ^ { n } \left\{ \begin{array} { r l } { - \pi _ { 1 } ^ { \mathrm { T } } K _ { i n } \pi _ { i 1 } + \alpha _ { i i } R ( \psi _ { i j } ) ( \bar { \pi } _ { i 1 } - \alpha _ { i \ell } ) \quad } & \\ { - \pi _ { 1 } ^ { \mathrm { T } } K _ { i n } \pi _ { i 1 } - \alpha _ { i } R ( \psi _ { i j } ) ( \bar { \pi } _ { i 1 } - \alpha _ { i \ell } ) \quad } & \end{array} \right\} } \\ & { \le \displaystyle \sum _ { i = 1 } ^ { n } \left\{ - \frac { \alpha _ { i i } } { 2 } ( \bar { \alpha } _ { i 1 } - \alpha _ { i \ell } ) ^ { T } ( \bar { \alpha } _ { i 1 } - \alpha _ { i \ell } ) \right\} } \\ & { \le \displaystyle \sum _ { i = 1 } ^ { n } \left\{ - \Big ( \lambda _ { \operatorname* { m i n } } ( K _ { i 1 } ) - \frac { \alpha _ { i i } } { 2 } \Big ) \pi _ { i } ^ { \mathrm { T } } \pi _ { i 1 } \pi _ { i 1 } + \frac { \alpha _ { i i } } { 2 } \parallel \infty \parallel ^ { 2 } \right\} } \\ & { \le \displaystyle \sum _ { i = 1 } ^ { n } \left\{ - \gamma V _ { i \ell } + C _ { i \alpha } \right\} } \end{array}
$$

where $\begin{array} { r } { \vert \bar { \alpha } _ { i 1 } - \alpha _ { i c } \vert \le \varpi , \gamma _ { i } = 2 \lambda _ { \operatorname* { m i n } } ( k _ { i 1 } ) - a _ { i d } > 0 , } \end{array}$

$C _ { i \pi } = \frac { a _ { i d } } { 2 } \parallel \varpi \parallel ^ { 2 }$ Solving the inequality gives:

$$
0 \leq V _ { i \pi } ( t ) \leq \frac { c _ { i \pi } } { \gamma _ { i } } + \left( V _ { i \pi } ( 0 ) - \frac { c _ { i \pi } } { \gamma _ { i } } \right) e ^ { - \gamma _ { i } t }
$$

From the inequality, $V _ { i \pi } ( t )$ is uniformly and ultimately bounded; according to the Lyapunov function of the filtered error compensated signal, $\pi _ { i 1 }$ is bounded:

$$
\| \pi _ { i 1 } \| \leq \sqrt { \frac { 2 c _ { i \pi } } { \gamma _ { i } } }
$$

Define the absolute error of trajectory tracking as:

$\begin{array} { r l } & { e _ { i } = \eta _ { i } - \varDelta _ { i } - \eta _ { r } } \\ { \mathrm { w h e r e } \quad e = [ e _ { 1 } ^ { T } , e _ { 2 } ^ { T } , . . . , e _ { n } ^ { T } ] ^ { T } , s _ { 1 } = [ s _ { 1 1 } ^ { T } , s _ { 1 2 } ^ { T } , . . . , s _ { 1 n } ^ { T } ] ^ { T } \quad \mathrm { a n d } } \\ & { \pi _ { 1 } = [ \pi _ { 1 1 } ^ { T } , \pi _ { 1 2 } ^ { T } , . . . , \pi _ { 1 n } ^ { T } ] ^ { T } , \mathrm { t h e ~  { \mathbb { H } } ~ i ~ \mathrm { b } ~ b o u n d e d } , \ \| e ~  { \mathbb { H } } \| \leq } \\ & { \sqrt { \frac { 2 C _ { i 1 } } { \lambda ( H ) \mu _ { i } } } + \sqrt { \frac { 2 C _ { i \pi } } { \lambda ( H ) \gamma _ { i } } } + \sqrt { \frac { 2 C _ { i 1 } } { \lambda ( H ) l _ { i } } } , \mathrm { ~ T h e ~ f o r m a t i o n ~ t r a c k i n g ~ e r r o r ~ e } } \\ & { \mathrm { c o n v e r g e s ~ t o ~ t h e ~ t i g h t ~ s e t } \varOmega _ { e } = \left\{ \| ~ e ~ \eta \| \leq \sqrt { \frac { 2 C _ { i 1 } } { \lambda ( H ) \mu _ { i } } } + \sqrt { \frac { 2 C _ { i \pi } } { \lambda ( H ) \gamma _ { i } } } + \right. } \end{array}$ $\sqrt { \frac { 2 C _ { i 1 } } { \lambda ( H ) l _ { i } } } \biggr \} ,$ where $\underline { { \lambda } } ( H )$ is the minimum eigenvalue of matrix $H$   
By choosing appropriate parameters, the tight set $\varOmega _ { e }$ can be arbitrarily small, i.e. USVs formation control can be realized. The proof is complete.

# IV. SIMULATION RESULTS

In this section, simulations show the effectiveness of the proposed observer and formation scaling controller. The formation system consists of one virtual leader and four followers indexed by $1 - 4$ . The interconnection topology is illustrated in Fig.1. The model of the ith follower used in this paper is Cybership-II [7].

The initial position vector of the USVs are defined $\mathfrak { s } \colon \eta _ { 0 } ( 0 ) = [ 0 , 0 , 0 ] ^ { T } , \eta _ { 1 } ( 0 ) = [ 1 , 1 , 0 . 5 ] ^ { T } , \eta _ { 2 } ( 0 ) = [ 2 ,$ 2,0.5]T, $\begin{array} { r } { \eta _ { 3 } ( 0 ) = [ - 1 , - 1 , 1 ] ^ { T } } \end{array}$ ， $\eta _ { 4 } ( 0 ) = [ 0 , 1 , 0 . 8 ] ^ { T }$ . Meanwhile, the initial velocity vector of the ith USV is $\boldsymbol { v } _ { i } ( 0 ) = [ 0 , 0 , 0 ] ^ { T }$ .The trajectory of the leader is selected as:

$$
\eta _ { 0 } = \left[ 1 0 s i n 0 . 0 5 t ; \right]
$$

The disturbance vector for ith follower is given by

$$
\tau _ { i w } = \left[ { \begin{array} { c } { s i n ( 0 . 4 t ) ^ { 2 } \cos ( 0 . 5 + 0 . 4 t ) + c o s ( 0 . 8 t ) } \\ { c o s ( 0 . 4 t ) ^ { 2 } \cos ( 2 + 0 . 4 t ) + s i n ( 2 + 0 . 4 t ) } \\ { s i n ( 0 . 4 t ) ^ { 2 } \sin ( 1 + 0 . 4 t ) + c o s ( 0 . 8 t ) } \end{array} } \right]
$$

Due to the limitation of the length of the article,only the first follower's estimate of the unknown environmental perturbation is given in this simulation. The SMDO parameters are selected as ： $\eta _ { 0 } = d i a g ( [ 0 . 2 , 0 . 2 , 0 . 2 ] )$ ， $\epsilon _ { i 0 } =$ diag([1.5,1.5,1.5]), $\tau _ { i o } = d i a g ( [ 0 . 0 1 , 0 . 0 1 , 0 . 0 1 ] ) ,$ $\gamma _ { i 0 } =$ diag([1.2,1.2,1.2]), $R _ { i 0 } = d i a g ( [ 0 . 0 1 , 0 . 0 1 , 0 . 0 1 ] )$ ， $\varDelta _ { i 0 } =$ diag ([0.5,0.5,0.5]), $\alpha _ { i 0 } = d i a g ( [ 0 . 9 9 9 , 0 . 9 9 9 , 0 . 9 9 9 ) ] ,$ The controllerparametersare selected as： $K _ { i 1 } =$ diag ([0.8,0.8,0.8]), $K _ { i 2 } = d i a g ( [ 6 0 , 6 0 , 6 0 ] )$ ， $L _ { i 1 } =$ $d i a g ( [ 0 . 6 , 0 . 6 , 0 . 6 ] )$ ， $L _ { i 2 } = d i a g ( [ 1 . 2 , 1 . 2 , 1 . 2 ] )$

![](images/b4917301e88f1df381842814d86f26746beb2489a605cf64048b3cec5008b9ba.jpg)  
Fig.1.Information flow among the leader and the followers

![](images/93a734da2b840d0cd1107dee196a9fd9490ac7ce7a7a7c220b80813c16ca9374.jpg)  
Fig.2.Disturbances and their estimation

![](images/92c5363e22020c98eb03d39c2062dc860fceaadabc4578fd51bfc335eb6fcea5.jpg)  
Fig.3. The formation trajectory

Fig.2. shows the estimation results of unknown environmental disturbances. Fig. 3 shows the motion trajectory of the formation system, from which the controller proposed in this paper can be seen. Under the action of the controller, the MSVs can form a formation to follow the circular trajectory motion of the virtual leader and mainly maintain the de-sired relative position to realize the formation tracking control.

# V. CONCLUSIONS

In this paper, a formation control for the multi-USVs sub-ject to unknown environmental disturbances has been studied. The proposed observer can quickly estimate external disturbances within a finite time. The proposed controller can force the formation system to move in accordance with the formation and the desired trajectory. The proposed controller enables the formation system to move in accordance with the formation and the desired trajectory. Simulations are conducted to validate the theoretical results.

# REFERENCES

[1]LU Y, ZHANG G, SUN Z,et al. Adaptive cooperative formation control of autonomous surface vessels with uncertain dynamics and external disturbances [J]. Ocean Engineering,2018,167: 36-44.   
[2] HE S,WANG M,DAI S-L,etal.Leader-follower formation control of USVs with prescribed performance and collision avoidance [J]. IEEE transactions on industrial informatics,2018,15(1): 572-81.   
[3] XIA G, SUN C, ZHAO B, et al. Robust cooperative trajectory tracking control for an unactuated floating object with multiple vessels system [J].ISA transactions,2022,123:263-71.   
[4] HE S,DAI S,DONG C.Adaptive synchronization control of uncertain multipleUSVswithprescribedperformanceandpreserved connectivity [J]. Science China Information Sciences,2022,65(9): 199201.   
[5] EDWARDS C,SHTESSEL Y B.Adaptive continuous higher order sliding mode control[J].Automatica,2016,65:183-90.   
[6] LI H,LIN X,JIANG A,et al. Control Allocation-Based Robust Tracking Control for Overactuated Surface Vessels Subject to Time-Varying Full-State Constraints [J].Electronics,2022,11(5):794.   
[7] SKJETNE R，FOSSEN T I，KOKOTOVIC P V.Adaptive maneuvering,with experiments,for a model ship in a marine control laboratory[J].Automatica,2005,41(2):289-98.
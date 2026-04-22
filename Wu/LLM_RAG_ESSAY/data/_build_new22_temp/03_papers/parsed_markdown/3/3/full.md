# Path following control for powered parafoil system based on TD3-LADRC

Yuemin Zheng1, Jin Tao\*2, Qinglin Sun\*1, Hao $\operatorname { S u n } ^ { 1 }$ , Mingwei Sun1, Zengqiang Chen1 1. College of Artificial Intelligence, Nankai University, Tianjin 300350, P. R. China E-mail: zhengyueminylm $@$ 163.com,sunql@nankai.edu.cn,sunh@nankai.edu.cn,smw sunmingwe $@$ 163.com,chenzq@nankai.edu.cn 2. Silo AI, Helsinki 00100, Finland E-mail: taoj $@$ nankai.edu.cn

Abstract: The powered parafoil system is a distinctive flight vehicle that comprises a thrust device and an airdrop parafoil, affording significant advantages such as elevated load-bearing capacity and extended flight endurance. Nonetheless, the control of this system is intricate and nonlinear due to the complex dynamics and coupling effects. This study addresses the issue of path following control for a powered parafoil using two linear active disturbance rejection control (LADRC) controllers, specifically designed for lateral path following and altitude control. The plane path following controller incorporates a guidance law to address the underactuated problem. To enhance the controllers’ efficacy, controller parameters are optimized via the twin delayed deep deterministic policy gradient (TD3) algorithm. Simulation outcomes evince that the proposed TD3-LADRC path following method adeptly tracks the intended path and altitude. The proposed approach exhibits a promising solution for the motion control of powered parafoil and possesses prospective applications in an array of aerial vehicles.

Key Words: Powered parafoil system, Path following control, twin delayed deep deterministic policy gradient algorithm, Deep reinforcement learning, Linear active disturbance rejection control

# 1 Introduction

The powered parafoil is a unique and innovative form of flexible aircraft that builds upon the traditional parafoil system for delivery tasks. The powered parafoil system comprises a thrust device and an airdrop parafoil, which offer several advantages over traditional parafoil systems. With the incorporation of a power propulsion device for altitude control, the powered parafoil system has an extended endurance and provides enhanced safety for the delivery of payloads. With features of extended endurance, enhanced safety, and simplified operation, the powered parafoil system, the powered parafoil system is a game-changer in the delivery industry, offering a safe, efficient, and accessible means of transporting payloads.

The motion control of powered parafoil represents a significant research area that has garnered considerable attention in recent years, owing to its potential applications in a variety of fields, including aerial surveillance, agriculture, and environmental monitoring [1]. However, the control of powered parafoil is an intricate and complex task due to the system’s nonlinear dynamics, which are influenced by various factors such as wind disturbance, payload variation, and changing environmental conditions. In recent years, various control methods for powered parafoil path following control problems have been proposed. Traditional control strategies such as proportional-integral-derivative (PID) control [2] and sliding mode control (SMC) [3] have been widely utilized for path tracking control of powered parafoils, but they have limitations in dealing with the nonlinear and uncertain dynamics of the system. Active disturbance rejection control (ADRC) was first proposed by Han [4], and Gao [5] subsequently proposed linear active disturbance rejection control (LADRC) based on it. Due to its simple structure, model-free nature, and easy applicability in engineering, LADRC has been rapidly studied by numerous scholars. Moreover, research on LADRC has also led to notable advancements in areas such as path planning [6], autonomous homing [7], and path following [8] for parafoil systems.

However, the selection of LADRC parameters poses another challenge, as it requires tuning the controller parameters to achieve the desired performance. Several optimization algorithms have been proposed to address this problem, which can be categorized into traditional optimization algorithms and intelligent optimization algorithms. Traditional optimization algorithms, including neural networks [9], particle swarm optimization [10], and genetic algorithms [11], have been widely employed in optimizing LADRC parameters. Although these methods have shown efficacy in enhancing the performance and robustness of LADRC control systems, they have scalability, convergence speed, and robustness limitations. On the other hand, intelligent optimization algorithms such as fuzzy logic control [12] and reinforcement learning control [13] have also been applied to optimize LADRC parameters. This paper leverages deep reinforcement learning (DRL) to optimize the controller parameters. DRL is a subfield of machine learning that enables an agent to learn optimal control policies through interactions with the environment. By employing DRL, the proposed approach can optimize LADRC parameters efficiently and effectively without relying on a predefined model. Therefore, the proposed DRL-based LADRC parameter optimization approach holds great promise for enhancing the performance and robustness of powered parafoil control systems.

The field of deep reinforcement learning (DRL) is rapidly evolving and holds great potential for solving complex problems in various domains, including robotics [14], gaming [15], and natural language processing [16]. By integrating deep learning techniques with reinforcement learning, agents can learn complex behaviors and make decisions based on state input. Several DRL algorithms have been proposed and applied to different domains, including valuebased Deep Q-network (DQN) [17] and policy-based deep deterministic policy gradient (DDPG) [18]. However, DQN is limited to dealing with systems having discrete action spaces, while DDPG can handle continuous action spaces. An improved algorithm of DDPG, Twin Delayed Deep Deterministic policy gradient (TD3) [19], addresses the problem of overestimation of the $Q$ value and exhibits superior stability.

This study proposes a path following method utilizing the TD3 algorithm-optimized LADRC control system. The aim of this research is to evaluate the effectiveness of the proposed approach in enhancing the stability and adaptability of powered parafoils in different practical scenarios, thereby improving their performance and robustness. The research contributes to the development of advanced control systems for powered parafoils, which can offer improved performance and safety in diverse operating conditions. The proposed approach offers promising applications in designing and implementing control systems for powered parafoils and can potentially lead to further developments in this field.

# 2 Expressions for 8-DOF powered parafoil

The powered parafoil system is an innovative extension of the conventional airdrop parafoil. It comprises a canopy, payload, and a propulsion device, as depicted in Figure 1. In this section, we analyze the powered parafoil’s dynamic behavior, encompassing eight degrees of freedom (DOF) that enable the system’s lateral, longitudinal, and vertical translation and its roll, pitch, and yaw movements. Moreover, the study includes the relative pitching and yawing interactions between the canopy and payload.

![](images/839351b59ff80ce75b8acc9ce9224923b19a71fbe4c05a9a7e00a0b9dd85358a.jpg)  
Fig. 1: Schematic diagram of powered parafoil system

For the detailed modeling process, readers can refer to [20]. The eight-DOFs dynamic equation can be expressed by Equation 1,

$$
\dot { x } = f ( x , u _ { 1 } , u _ { 2 } )
$$

with $\boldsymbol { x } = \left[ V _ { w } ^ { T } , W _ { w } ^ { T } , V _ { s } ^ { T } , W _ { s } ^ { T } , \dot { \psi } _ { r } , \dot { \theta } _ { r } \right] ^ { T } .$ Here, $V _ { w } = \left[ u _ { w } , v _ { w } , w _ { w } \right] ^ { T }$ and $\boldsymbol { W _ { w } } = \left[ p _ { w } , q _ { w } , r _ { w } \right] ^ { T }$ represent velocity vector and angular velocity vector in the payload coordinate system $O _ { w } X _ { w } Y _ { w } Z _ { w }$ , respectively, while $V _ { s } = \left[ u _ { s } , v _ { s } , w _ { s } \right] ^ { T }$ and $W _ { s } = \left[ p _ { s } , q _ { s } , r _ { s } \right] ^ { T }$ are in the canopy coordinate system. In addition, $\psi _ { r }$ and $\theta _ { r }$ represent relative yaw angle and relative pitch angle, respectively.

The heading angle $\psi$ of the powered parafoil is realized by the steering gear $u _ { 1 }$ , which refers to the flap deflection generated by pulling the left or right paracord of the parafoil. And $u _ { 2 }$ is the force value of the thrust device acting on the payload, which can help the parafoil system to climb.

Furthermore, the powered parafoil system has the following kinematic equation expressions:

$$
{ \left[ \begin{array} { l } { { \dot { x } } } \\ { { \dot { y } } } \\ { { \dot { z } } } \end{array} \right] } = { \left[ \begin{array} { c c c } { \operatorname { c } \theta \mathrm { c } \psi } & { \operatorname { c } \theta \mathrm { s } \psi } & { - \mathrm { s } \theta } \\ { \operatorname { s } \phi \mathrm { s } \theta \mathrm { c } \psi - \mathrm { c } \phi \mathrm { s } \psi } & { \operatorname { s } \phi \mathrm { s } \theta \mathrm { s } \psi + \mathrm { c } \phi \mathrm { c } \psi } & { \operatorname { s } \phi \mathrm { c } \theta } \\ { \operatorname { c } \phi \mathrm { s } \theta \mathrm { c } \psi + \mathrm { s } \phi \mathrm { s } \psi } & { \operatorname { c } \phi \mathrm { s } \theta \mathrm { s } \psi - \mathrm { s } \phi \mathrm { c } \psi } & { \operatorname { c } \phi \mathrm { c } \theta } \end{array} \right] } ^ { T } V _ { s }
$$

$$
\left[ \begin{array} { c } { \dot { \phi } } \\ { \dot { \theta } } \\ { \dot { \psi } } \end{array} \right] = \left[ \begin{array} { c c c } { 1 } & { \sin \phi \tan \theta } & { \cos \phi \tan \theta } \\ { 0 } & { \cos \phi } & { - \sin \phi } \\ { 0 } & { \sin \phi / \cos \theta } & { \cos \phi / \cos \theta } \end{array} \right] \boldsymbol { W _ { s } }
$$

where $\mathrm { s } \psi$ denotes $\mathrm { s i n } \psi$ and $\mathrm { c } \psi$ denotes $\cos \psi$ . And $( x , y , z )$ is the position of the powered parafoil in the inertial coordinate system. $\phi , \theta$ and $\psi$ are three Euler angles as roll angle, pitch angle and yaw angle, respectively.

# 3 Controller design for path following

The path following control of a powered parafoil system requires consideration of both lateral path tracking and altitude tracking. It is important to note that a coupling relationship exists between the lateral and longitudinal control systems. Therefore, this paper utilizes two LADRC controllers for lateral and height control, as LADRC has natural decoupling and does not rely on the model information.

# 3.1 Lateral path following controller

The lateral path tracking control requires the use of the steering gear to simultaneously achieve convergence of the heading angle and position tracking errors. The relevant schematic diagram is shown in Figure 2, where $\mathit { x } _ { r } ( i \gets$ $1 ) , y _ { r } ( i - 1 ) )$ and $( x _ { r } ( i ) , y _ { r } ( i ) )$ are two adjacent points on the target path. Then the expression for the tracking error $\Delta d$ and target yaw angle $\psi _ { d }$ can be obtained

$$
\left\{ \begin{array} { l l } { \Delta d = \frac { \hat { x } \Delta y - \hat { y } \Delta x } { \sqrt { \Delta x ^ { 2 } + \Delta y ^ { 2 } } } } \\ { \psi _ { d } = a r c \tan { ( \Delta y / \Delta x ) } } \end{array} \right.
$$

with

$$
\left\{ \begin{array} { l } { \Delta x = x _ { r } \left( i \right) - x _ { r } \left( i - 1 \right) } \\ { \Delta y = y _ { r } \left( i \right) - y _ { r } \left( i - 1 \right) } \\ { \hat { x } = x _ { r } \left( i \right) - x \left( t \right) } \\ { \hat { y } = y _ { r } \left( i \right) - y \left( t \right) } \end{array} \right.
$$

# 3.1.1 Lateral guidance law

To solve this underactuated problem, the following guidance law is adopted

$$
\psi _ { r } = \psi _ { d } - c _ { 1 } \operatorname { t a n h } \left( c _ { 0 } \Delta d \right) - \beta
$$

where $\psi _ { r }$ is the guidance yaw angle; There is the drift angle $\beta = \arctan ( v _ { s } / u _ { s } )$ ; Both $c _ { 0 }$ and $c _ { 1 }$ are positive constants. Then there exist the following Theorem 1:

![](images/5cfd5ec04dbb759fb3138663e2a83bb3ce735e5131a48805806f36c010bc589c.jpg)  
Fig. 2: Schematic diagram of lateral path following

Theorem 1 Under the premise that the yaw angle $\psi$ tracks the guidance yaw angle $\psi _ { r }$ perfectly, there exists $0 < \alpha _ { 0 } <$ $\pi$ such that the tracking error $\Delta d$ is asymptotically stable.

Proof 1 (Theorem 1) Construct the Lyapunov function as $\begin{array} { r } { V = \frac { 1 } { 2 } \Delta d ^ { 2 } } \end{array}$ , then its derivative form is

$$
\dot { V } = \Delta d \Delta \dot { d }
$$

According to Equation 4, it yeilds

$$
\Delta d = \left( x _ { r } \left( i \right) - x \left( t \right) \right) \sin \psi _ { d } - \left( y _ { r } \left( i \right) - y \left( t \right) \right) \cos \psi _ { d }
$$

As $\psi _ { d }$ is not a function of time in path following, there is no need to consider $\dot { \psi } _ { d }$ . Therefore, the derivative of Equation $^ { I 9 }$ can be expressed as

$$
\Delta \dot { d } = - \dot { x } \left( t \right) \sin \psi _ { d } + \dot { y } \left( t \right) \cos \psi _ { d }
$$

There is the following relationship between the canopy coordinate system and the inertial coordinate system

$$
\left\{ \begin{array} { l } { \dot { x } = u _ { s } \cos \psi - v _ { s } \sin \psi } \\ { \dot { y } = u _ { s } \sin \psi + v _ { s } \cos \psi } \end{array} \right.
$$

Then the expression about $\Delta \dot { d }$ can be further sorted out

$$
\Delta \dot { d } = \sqrt { u _ { s } ^ { 2 } + v _ { s } ^ { 2 } } \sin { ( \beta + \psi - \psi _ { d } ) }
$$

Under the premise of $\psi _ { . } = \psi _ { r }$ , according to Equations 7 and $I I$ , the expression of $\dot { V }$ can be obtained as

$$
\dot { V } = \Delta d \cdot \sqrt { u _ { s } ^ { 2 } + v _ { s } ^ { 2 } } \sin \left( - c _ { 1 } \operatorname { t a n h } \left( c _ { 0 } \Delta d \right) \right)
$$

Subsequently, the following three conditions below are considered

1) $\Delta d = 0$ . Then, $\dot { V } = 0$ . 2) $\Delta d > 0$ . In this case, $- \alpha _ { 0 } < - \alpha _ { 0 } \operatorname { t a n h } \left( \alpha _ { 1 } \cdot \Delta d \right) <$ 0. Then, $0 < \alpha _ { 0 } < \pi$ , and $\dot { V } < 0$ . 3) $\Delta d < 0$ . In this case, $0 < - \alpha _ { 0 } \operatorname { t a n h } \left( \alpha _ { 1 } \cdot \Delta d \right) < \alpha _ { 0 }$ . Then, $0 < \alpha _ { 0 } < \pi ,$ , and $\dot { V } < 0$ .

This shows that when $\Delta d \ne 0$ , there exists $0 < \alpha _ { 0 } < \pi$ such that $\dot { V } < 0$ .

# 3.1.2 Lateral controller design

The above guidance law converts the control problem of yaw angle $\psi$ and tracking error $\Delta d$ into the problem of yaw

angle $\psi$ tracking and guidance yaw angle $\psi _ { r }$ , and LADRC is used to realize the yaw angle control.

There is the following expression about the yaw angle and rudder of powered parafoil

$$
\ddot { \psi } = f _ { 1 } \left( \cdot \right) + f _ { 2 } \left( u _ { 1 } \right)
$$

where $f _ { 1 }$ is an expression about state variables.

In order to facilitate the design of the controller, Equation 13 is reorganized as

$$
\begin{array} { c } { { \ddot { \psi } = f _ { 1 } \left( \cdot \right) + f _ { 2 } \left( u _ { 1 } \right) - b _ { 0 1 } u _ { 1 } + b _ { 0 1 } u _ { 1 } } } \\ { { { } } } \\ { { = f _ { a } + b _ { 0 1 } u _ { 1 } } } \end{array}
$$

where $f _ { a }$ can be regarded as total disturbances including internal information of the model and external environment disturbances. And $b _ { 0 1 }$ is an adjustable parameter. To eliminate disturbances, LESO is utilized to estimate $f _ { a }$ .

Define states as $x _ { 1 1 } = \psi$ , $x _ { 1 2 } = { \dot { \psi } }$ and $x _ { 1 3 } = f _ { a }$ , then

$$
\left\{ \begin{array} { l l } { \dot { \hat { x } } _ { 1 1 } = \hat { x } _ { 1 2 } + \beta _ { 1 1 } \left( x _ { 1 1 } - \hat { x } _ { 1 1 } \right) } \\ { \dot { \hat { x } } _ { 1 2 } = \hat { x } _ { 1 3 } + b _ { 0 1 } u _ { 1 } + \beta _ { 1 2 } \left( x _ { 1 1 } - \hat { x } _ { 1 1 } \right) } \\ { \dot { \hat { x } } _ { 1 3 } = \beta _ { 1 3 } \left( x _ { 1 1 } - \hat { x } _ { 1 1 } \right) } \end{array} \right.
$$

where $\beta _ { 1 1 } , \beta _ { 1 2 }$ and $\beta _ { 1 3 }$ are observer gains; $\hat { x } _ { 1 1 }$ , $\hat { x } _ { 1 2 }$ and $\hat { x } _ { 1 3 }$ are the estimated values of $x _ { 1 1 }$ , $x _ { 1 2 }$ and $x _ { 1 3 }$ , respectively. Appropriate observer gains will bring ${ \hat { x } } _ { 1 3 } \approx x _ { 1 3 }$ , then the PD control law is used to eliminate the disturbance $f _ { a }$ , and it has the following expression

$$
u _ { 1 } = \frac { k _ { p 1 } \left( \psi _ { r } - \hat { x } _ { 1 1 } \right) - k _ { d 1 } \hat { x } _ { 1 2 } - \hat { x } _ { 1 3 } } { b _ { 0 1 } }
$$

where $k _ { p 1 }$ and $k _ { d 1 }$ are controller parameters.

Substituting Equation 16 into Equation 13, it can be found that under the action of the observer, the PD control law can eliminate the total disturbance.

# 3.2 Height controller

The height control of powered parafoil is achieved by the thrust device. Similarly, there is

$$
\ddot { z } = f _ { b } + b _ { 0 2 } u _ { 2 }
$$

where $f _ { b }$ contains unknowns such as coupling information and disturbances.

Let $x _ { 2 1 } = z$ , $x _ { 2 2 } = { \dot { z } }$ and $x _ { 2 3 } = f _ { b }$ , then LESO is designed as

$$
\left\{ \begin{array} { l l } { \dot { \hat { x } } _ { 2 1 } = \hat { x } _ { 2 2 } + \beta _ { 2 1 } \left( x _ { 2 1 } - \hat { x } _ { 2 1 } \right) } \\ { \dot { \hat { x } } _ { 2 2 } = \hat { x } _ { 2 3 } + b _ { 0 2 } u _ { 2 } + \beta _ { 2 2 } \left( x _ { 2 1 } - \hat { x } _ { 2 1 } \right) } \\ { \dot { \hat { x } } _ { 2 3 } = \beta _ { 2 3 } \left( x _ { 2 1 } - \hat { x } _ { 2 1 } \right) } \end{array} \right.
$$

where ${ \hat { x } } _ { 2 1 } , { \hat { x } } _ { 2 2 }$ and ${ \dot { x } } _ { 2 3 }$ represent the estimated states of $x _ { 2 1 }$ $x _ { 2 2 }$ and $x _ { 2 3 }$ respectively. And $\beta _ { 2 1 }$ , $\beta _ { 2 2 }$ and $\beta _ { 2 3 }$ are observer gains.

Likewise, the PD control law is designed to eliminate the estimated disturbance

$$
u _ { 2 } = \frac { k _ { p 2 } \left( z _ { d } - \hat { x } _ { 2 1 } \right) - k _ { d 1 } \hat { x } _ { 2 2 } - \hat { x } _ { 2 3 } } { b _ { 0 2 } }
$$

with $k _ { p 2 }$ and $k _ { d 2 }$ as the controller parameters.

Moreover, it should be noted that the observer gains are usually expressed by the pole configuration method: $\beta _ { 1 1 } =$

$3 \omega _ { o 1 }$ , $\beta _ { 1 2 } = 3 \omega _ { o 1 } ^ { 2 }$ , $\beta _ { 1 3 } = \omega _ { o 1 } ^ { 3 }$ for the lateral controller and $\beta _ { 2 1 } = 3 \omega _ { o 2 }$ , $\beta _ { 2 2 } = 3 \omega _ { o 2 } ^ { 2 }$ , and $\beta _ { 2 3 } = \omega _ { o 2 } ^ { 3 }$ for height controller.

To sum up, the controller parameters that need to be adjusted in the entire control system include the guidance law parameters $c _ { 0 } , c _ { 1 }$ , and the parameters of the two controllers $\omega _ { o 1 }$ , $\omega _ { o 2 }$ , $k _ { p 1 }$ , $k _ { d 1 }$ , $k _ { p 2 }$ and $k _ { d 2 }$ .

# 4 TD3-based controller parameter optimization

During the flight of a powered parafoil, the selection of controller parameters will directly affect its performance, hence, it is necessary to select adaptive controller parameters. In this paper, the TD3 algorithm is used to realize parameter optimization of $\mathrm { { \bar { \varepsilon } } } _ { p 1 } , \mathrm { { \it k } } _ { p 2 } , \mathrm { { \it k } } _ { a }$ $k _ { d 1 }$ and $k _ { d 2 }$ in the path following controller of the powered parafoil.

The state in a TD3 environment is defined as $\boldsymbol { s } = [ s _ { 1 } , s _ { 2 } ] ^ { T }$ with

$$
\left\{ \begin{array} { l l } { s _ { 1 } = \Delta d } \\ { s _ { 2 } = z - z _ { d } = \Delta z } \end{array} \right.
$$

The action space is a four-dimensional space composed of parameters $k _ { p 1 }$ , $k _ { p 2 }$ , $k _ { d 1 }$ and $k _ { d 2 }$ to be optimized, that is $\boldsymbol { a } = [ k _ { p 1 } , k _ { d 1 } , k _ { p 2 } , k _ { d 2 } ] ^ { T }$ .

The reward function is designed on the basis of the state shown as Equation 21,

$$
r = - \left| s _ { 1 } \right| - \left| s _ { 2 } \right|
$$

where the smaller the tracking error, the larger the reward value.

Additionally, the TD3 algorithm contains two critic networks $Q _ { \theta _ { 1 } } ( s , a )$ , $Q _ { \theta _ { 2 } } ( s , a )$ , two target critic networks $Q _ { \theta _ { 1 } ^ { \prime } } ( s , a )$ , $Q _ { \theta _ { 2 } ^ { \prime } } ( s , a )$ , one actor network $\pi _ { \phi } ( s )$ , and one target actor network $\pi _ { \phi ^ { \prime } } ( s )$ . Taking $Q _ { \theta _ { 1 } } ( s , a )$ as an example, $\theta _ { 1 }$ represents the network weight parameter, $( s , a )$ represents the input and $Q$ is the output of the network. The pseudocode of TD3 is found in Algorithm 1.

# Algorithm 1 TD3 Algorithm

<table><tr><td>Initialize critic networks Qe(s,a), Qez(s,a) and actor network T(s)with random parameters 01,02 and Φ. Initialize target networks Qe (s,a), Qe(s,a) and π/(s) with weights0←01,0←02and&#x27;←. Initialize replay buffer D. ift≤Tthen Select action with exploration noise α ~ T(s)+ é,ε~ N(O,o),observe rewardr and new states s&#x27;. Store transition tuple(s,a,r,s&#x27;) in D. Sample mini-batch of m transitions(s,a,r,s&#x27;) from D. a&#x27;←𝑇𝜙&#x27;(s′)+∈,∈~clip(N(O,σ&#x27;),-c,c). y←r+γmini=1,2Qe&#x27;(s&#x27;,a&#x27;). Update critics by 0 ← arg minim∑(y- Qθ (s,a))2. if t modκ then Update  by the deterministic policy gradient: VJ() = m∑VaQ0 (s,a)|a=π(s)Vπ (s). Update target networks by moving average method:0&#x27;← T0+(1-T)0,&#x27;←TΦ+(1-τ). end if</td></tr></table>

In Algorithm 1, $\gamma$ reflects the significance of the reward value in the future time, $\kappa$ represents the update step size of the actor network, and $\tau$ is the smooth factor. The purpose of the TD3 is to train an effective policy function (actor network), so that optimal controller parameters can be selected in any input state.

![](images/e7c10ce2e6d3f896ee4f15b6af9cb33fcd426d79ba56e9cdcf2f308c21c84f6a.jpg)  
Fig. 3: Structure diagram of critic network and actor network

# 5 Path following simulation results

The powered parafoil model parameters studied in this paper are shown in Table 1. And assume that the initial velocity and initial angular velocity are $\begin{array} { r l } { V _ { s } } & { { } = } \end{array}$ $\begin{array} { r l r } { V _ { w } } & { { } = } & { \left[ \begin{array} { l l l } { 1 4 . 9 } & { 0 } & { 2 . 1 } \end{array} \right] ^ { T } \mathrm { m / s } } \end{array}$ and $\begin{array} { r l r } { W _ { s } } & { { } = } & { W _ { w } } \end{array}$ = $\left[ \begin{array} { l l l } { 0 } & { 0 } & { 0 } \end{array} \right] ^ { T } \mathrm { r a d / s } ,$ respectively.

Table 1: Model parameters of powered parafoil   

<table><tr><td>ParameterDescription</td><td>Value</td></tr><tr><td>Wing span</td><td>4.5m</td></tr><tr><td>Chord length Mass of parafoil</td><td>1.3 m 1.7 kg</td></tr><tr><td>Mass of payload</td><td>20kg</td></tr><tr><td>Wing area</td><td>6.5m²</td></tr><tr><td>Aspect ratio</td><td>3.46</td></tr><tr><td></td><td></td></tr><tr><td>Rope length</td><td>3m</td></tr><tr><td>Installation angle</td><td>10°</td></tr></table>

The structure of critic network and actor network in this paper is shown in Figure 3, where the number of neurons in each hidden layer and the activation function used are marked in the dashed box. Besides, the values of hyperparameters in the TD3 algorithm are chosen as $\gamma = 0 . 9 9$ and $\tau = 0 . 0 0 5$ .

Suppose the initial position of the powered parafoil is (0,- $2 0 { , } 5 2 0 ) \mathrm { m }$ , and the expected path is a straight line $y = x$ on the $z = 5 0 0$ plane. Parameter values in the control system are chosen as $c _ { 0 } = 0 . 0 8$ , $c _ { 1 } = 0 . 2$ , $\omega _ { 1 } = 0 . 6$ , $b _ { 0 1 } = 0 . 2$ , $\omega _ { 2 } = 8$ , and $b _ { 0 2 } = 1 . 5$ . And the action space is

![](images/c0e835f781503249f0a68e047b463200f4925f43b1bf16d99371f8338642cb7c.jpg)  
Fig. 4: Path tracking effect

![](images/853043dbf11406e864c9e209f6def05b091291ccbdec40dfb29bc0dacbd5cc6b.jpg)  
Fig. 6: Position and yaw angle tracking effects

![](images/f9a7bb8bffc20c9e4182745c7088391852824abfc599fda8a5475378a2afe461.jpg)  
Fig. 5: Control variables

![](images/dbd240d443aba00e58faf65e9d79bcf41865e4c7f970b517d87171b0c6ae2de6.jpg)  
Fig. 7: Controller parameters

$$
\left\{ \begin{array} { l l } { k _ { p 1 } \in [ 0 . 5 , 5 ] } \\ { k _ { d 1 } \in [ 2 , 1 0 ] } \\ { k _ { p 2 } \in [ 0 . 6 , 5 ] } \\ { k _ { d 2 } \in [ 1 , 1 0 ] } \end{array} \right.
$$

The simulation time is 120s with a simulation sample step of 0.01s. And the simulation results are shown in Figures 4- 7. For comparison, the path following control results of the LADRC controller with parameters of $k _ { p 1 } = 0 . 5$ , $k _ { d 1 } = 2$ , $k _ { p 2 } = 0 . 6$ and $k _ { d 2 } = 1$ are also shown in the simulation results.

The above simulation results show that the proposed TD3- LADRC well realized the path tracking control of the powered parafoil. Specifically, the TD3 algorithm can select the controller parameters in real–time according to the system state, as shown in Figure 7, and then achieve a better tracking effect than the traditional fixed parameter controller. Additionally, observing Figure 5, it can be found that when the parafoil is in a stable state, its direction remains constant, resulting in zero flap deflection and a constant thrust value that keeps the parafoil at the desired height.

# 6 Conclusion

In this study, a TD3-LADRC path following method is proposed for motion control of powered parafoil systems. The proposed method addresses the complex and nonlinear dynamics of the system, as well as coupling effects, by employing LADRC controllers for lateral path following and altitude control. During the lateral path following process, a novel guidance law is proposed that transforms the problem of position tracking and heading angle following into the task of tracking the guidance yaw angle, thereby resolving the issue of underactuation. The TD3 algorithm is employed to optimize controller parameters by designing the state, action, and reward functions.

To evaluate the effectiveness of the proposed TD3- LADRC approach, path tracking results are compared with those obtained from traditional fixed parameter LADRC. However, due to space constraints, the paper does not examine the proposed method’s efficacy in the presence of wind disturbance. This topic is left for future research.

# References

[1] V. Devalla, A. K. Mondal, and O. Prakash, Performance analysis of a powered parafoil unmanned aerial vehicle using open loop flight test results and analytical results, in Proceedings of 2015 Workshop on Research, Education and Development of Unmanned Aerial Systems, 2015: 369-376.   
[2] Y. Li, M. Zhao, and M. Yao, 6-DOF Modeling and 3D Trajectory Tracking Control of a Powered Parafoil System, IEEE Access, 8: 151087-151105, 2020.   
[3] L. Yu, Q. Sun, and Y. Zheng, Trajectory tracking control of powered parafoil system based on sliding mode control in a complex environment, Aerospace Science and Techonlogy, 122: 107406, 2022.   
[4] J. Han, From PID to active disturbance rejection control, IEEE Transactions on Industrial Electronics, 56(3): 900-906, 2009.   
[5] Z. Gao, Active disturbance rejection control: a paradigm shift in feedback control system design, in 2006 American Control Conference, 2006: 7.   
[6] H. Sun, Q, Sun, and M, Sun, Accurate modeling and homing control for parafoil delivery system based on wind disturbance rejection, IEEE Transactions on Aerospace and Electronic Systems, 58(4): 2916-2934, 2022.   
[7] J. Tao, Q, Sun, and P, Tan, Autonomous homing control of a powered parafoil with insufficient altitude, ISA Transactions, 65: 516-524, 2016.   
[8] S. Luo, Q, Sun, and W, Wu, Accurate flight path tracking control for powered parafoil aerial vehicle using ADRCbased wind feedforward compensation, Aerospace Science and Techonlogy, 84: 904-915, 2019.   
[9] L. Xi, Y, Shao, and S, Zou, ADRC Based on artificial neural network for a six-rotor UAV, in 2021 40th Chinese Control Conference (CCC), 2021: 7809-7815.   
[10] X. Wu, D, Jiang, and J, Jun, Stabilization control of autonomous underwater vehicle based on decoupling algorithm and PSO-ADRC, Front Bioeng Biotechnol, 10: 843020, 2022.   
[11] Z. Yang, C, Lu, and X, Sun, Study on active disturbance rejection control of a bearingless induction motor based on an improved particle swarm optimization-genetic algorithm, IEEE Transactions on Transportation Electrification, 7(2): 694-705, 2021.   
[12] M. Touhami, A. Hazzab, and F. Mokhtari, Active disturbance rejection controller with ADRC-Fuzzy for MAS control, Electrotehnica, Electronica, Automatica, 67(2): 89-97, 2019.   
[13] Y. Zheng, J. Tao, and Q. Sun, Soft Actor-Critic based active disturbance rejection path following control for unmanned surface vessel under wind and wave disturbances, Ocean Engineering, 24: 110631, 2022.   
[14] S. Gu, E. Holly, and T. Lillocrap, Deep reinforcement learning for robotic manipulation with asynchronous off-policy updates, in 2017 IEEE International Conference on Robotics and Automation, 2017: 3389-3396.   
[15] G. Lample, and D. S. Chaplot, Playing FPS games with deep reinforcement learning, in Proceedings of the AAAI Conference on Artificial Intelligence, 2017: 2140-2146.   
[16] A. R. Sharma, and P. Kaushik, Literature survey of statistical, deep and reinforcement learning in natural language processing, in 2017 International Conference on Computing, Communication and Automation (ICCCA), 2017: 350-354.   
[17] Y. Zheng, J. Tao and Q. Sun, An intelligent course keeping active disturbance rejection controller based on Double Deep Q-network for towing system of unpowered cylindrical drilling platform, International Journal of Robust and Nonlinear Control, 31(17): 8463-8480, 2021.   
[18] Y. Hou, L. Liu and Q. Wei, A novel DDPG method with prioritized experience replay, in 2017 IEEE International Conference on Systems, Man, and Cybernetics (SMC), 2017: 316- 321.   
[19] S. Dankwa, and W. Zheng, Twin-Delayed DDPG: a deep reinforcement learning technique to model a continuous movement of an intelligent robot agent, in Proceedings of the 3rd International Conference on Vision, Image and Signal Processing, 2019: 1-5.   
[20] E. Zhu, Q. Sun and P. Tan, Modeling of powered parafoil based on Kirchhoff motion equation, Nonlinear Dynamics, 79: 617-629, 2015.
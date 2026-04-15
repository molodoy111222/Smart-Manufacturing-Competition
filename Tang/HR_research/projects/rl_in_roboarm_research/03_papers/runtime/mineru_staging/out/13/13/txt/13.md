# High-Speed Trajectory Tracking Control for Quadrotors via Deep Reinforcement Learning

Hean Hua, Hang Zhong, Hui Zhang, Member, IEEE and Yongchun Fang, Senior Member, IEEE, Yaonan Wang

Abstract—This paper presents a learning-based high-speed trajectory tracking control strategy for quadrotors, which achieves efficient learning and strong reliability by the collaboration of deep reinforcement learning (RL) and self-tuning mechanism. Different from existing methods, the proposed strategy is designed to explore optimal control performance by taking advantage of model-based self-tuning mechanism and deep reinforcement learning. Specifically, the self-tuning guided deep RL scheme is put forward for quadrotors, with superior learning efficiency and strong adaptability. Firstly, a novel self-tuning mechanism is constructed and some auxiliary variables are introduced to enhance the tracking performance. Then, based on the model-driven self-tuning design, the deep RL is proposed to achieve model-guided learning, where the tuning actions are adopted in the evaluation process during training, aiming at removing the bad explorations by the carefully designed parallel evaluation. Finally, the convergence is analyzed based on the proposed learning framework, which indicates the efficient cooperation of exploration and self-tuning mechanism. To verify the effectiveness of the proposed controller, the guided training and hardware experiments are implemented to show efficient cooperation and satisfactory high-speed trajectory tracking control of the proposed method.

Index Terms—Quadrotors, high-speed flight, deep reinforcement learning, cooperative learning, practical application.

# I. INTRODUCTION

Q UADROTORS are widely utilized in real-world appli-cations in recent years, where the vertical take-off and landing property makes it suitable for searching, environmental monitoring, and mapping, etc, in unknown environments [1]– [4]. To this end, designing accurate trajectory tracking control strategy is very important, especially in high-speed applications. However, quadrotor is a complex underactuated aerial vehicle, where the multiple disturbances, unmodeled dynamics and open-loop unstable properties, bring great difficulty in achieving precise trajectory tracking control [5]–[7].

This work was supported in part by the National Key R&D Program of China under Grant 2022YFB4701800, the Natural Science Foundation of Hunan Province under Grant 2023JJ40165, and the China Postdoctoral Science Foundation under Grant 2022M721094. (Corresponding author: Hang Zhong)

Hean Hua and Yaonan Wang are with the College of Electrical and Information Engineering, Hunan University, Changsha 410082, China and also with the National Engineering Research Center for Robot Visual Perception and Control Technology, Changsha 410082, China (e-mail: huahean@hnu.edu.cn; yaonan@hnu.edu.cn ).

Hang Zhong and Hui Zhang are with the School of Robotics, Hunan University, Changsha 410082, China and also with the National Engineering Research Center for Robot Visual Perception and Control Technology, Changsha 410082, China (e-mail: zhonghang@hnu.edu.cn; zhanghui1983 $@$ hnu.edu.cn).

Yongchun Fang is with the Institute of Robotics and Automatic Information System, College of Artificial Intelligence, Nankai University, and also with the Tianjin Key Laboratory of Intelligent Robotics, Nankai University, Tianjin 300353, China. (e-mail: fangyc@nankai.edu.cn.)

To solve the control problem of quadrotors, much effort has been devoted in recent decades. Firstly, from modelbased control point of view, plenty of control techniques have been developed, utilizing nonlinear control technology [8], [9], hierarchical method [10], robust scheme [11], sliding mode control [12], [13], and so on [14], [15]. For example, considering the stochastic disturbance of quadrotors, the finitetime, adaptive, and fuzzy control technologies are combined to derive the backstepping control scheme for quadrotors in [16]. In order to track a planar target using quadrotors, the imagebased visual servoing control is proposed in [17], presenting experimental validation in an outdoor environment. Besides, aiming at solving the attitude tracking control problem of quadrotors, the spiking neural network based design is proposed in [18]. These methods solve the trajectory tracking control problem following the modeling, controller design, and stability analysis processes. In this way, the feasible trajectory tracking control is achieved under the model driven solution. However, these methods may fail in challenging high-speed trajectory tracking applications. On the one hand, aggressive maneuvering exists in high-speed flight, where the quadrotor attitude is far from the equilibrium states, making the linearization of dynamic model invalidated to some extent. On the other hand, the aerodynamics of quadrotors in highspeed flight is different from that in traditional tracking, which is not considered in the modeling process in most solutions. Even though some dynamic tuning methods are proposed to handle the modeling and linearization errors, and disturbances, they still suffer from the model-reality matching problem, and the improved adaptability is usually obtained by sacrificing tracking accuracy, which prevents their application in quadrotor high-speed trajectory tracking.

To address the above-mentioned problems, deep learning technology provides another solutions from the date-driven point of view, which attracts attentions in recent years [19]– [22]. Specifically, deep reinforcement learning (RL) is trained following trial-and-error interaction, where the policy is updated by maximizing the designed reward function, and the obtained deep RL is expected to control quadrotors by online generating optimal signals. For example, aiming at reducing the control error of quadrotors, the integral compensator is designed in the actor-critic framework, which reduces the steady error of quadrotor effectively [23]. To intelligently adjust the control parameters of quadrotors in transporting a cable-connected payload, the deep RL policy is designed in the nonlinear control framework [24]. Besides, the traditional mode-driven method is adopted to improve the deep

RL performance by the hybrid learning framework in [25]. Recently, guided deep RL is also designed to achieve precise quadrotor control in [26]. These RL solutions are generated from the trial-and-error interaction learning, presenting modelinsensitive features, which improves the trajectory tracking performance of quadrotors [27], [28]. However, it is still challenging to transfer these RL policies to high-speed trajectory tracking application, where the generalization ability of current solutions can hardly deal with the simulation-reality differences. Therefore, it is an urgent demand to exploit high-speed oriented RL algorithm that can intelligently control quadrotors in aggressive flights while taking advantage of both modeldriven and data-driven solutions. In particular, for quadrotor high-speed trajectory tracking control, deep RL policy needs to make accurate judgment on exploration actions, which is almost impossible under current RL solutions.

After summarizing the existing methods for quadrotor highspeed trajectory tracking, it is concluded that some problems remain unresolved as follows.

1) From model-based control point of view, the unmodeled aerodynamics and external disturbances in aggressive maneuvering exist, which prevents model-driven solution in quadrotor high-speed trajectory tracking.   
2) From learning-based control point of view, instability and poor generalization problems of current RL policies are not handled yet, where the huge gap between simulation and experiment exists, restricting the high-speed application.   
3) To achieve reliable aggressive maneuvering for quadrotors, it is quite challenging to take advantage of both model and data driven methods, addressing the poor generalization, low learning efficiency, and instability problems.

In order to address these problems, a self-tuning guided RL control approach is proposed for quadrotor high-speed trajectory tracking control, where the active tuning and policy exploration are combined to achieve deep integration of model-based demonstration and data-driven RL. Firstly, based on the second order model of quadrotors, a feedback control scheme is proposed, where the self-tuning mechanism is designed to adjust the tracking performance actively. Then, utilizing the model-based solution, a novel self-tuning guided RL algorithm is proposed, which explores remarkable excellent actions according to model-based demonstrations. Besides, by introducing double critic framework in the training, the accuracy of policy evaluation is further improved, where the challenging over-estimation problem is dealt with completely. In this manner, the bad explorations are eliminated to achieve efficient learning and guarantee reliable aggressive flights. Physical experiments are implemented on a self-built quadrotor platform to show the effectiveness and tracking performance of the proposed self-tuning guided RL strategy. The contributions of this paper are listed as follows.

1) A novel self-tuning guided deep RL trajectory tracking control is proposed for quadrotors, where the self-tuning mechanism and deep RL are both taken into account to achieve high-speed flight.

![](images/aa3f0062db3b9db2888280259eaf6aa226c2b560ae40b89e8b5b2970d797b02e.jpg)  
Fig. 1. Schematic diagram of the self-tuning guided learning control system.

2) Theoretically, the self-tuning guided deep RL is designed by taking advantage of model-driven and data-driven methods, ensuing efficient policy updating and generating reliable high-speed trajectory tracking solution.   
3) Practically, the self-tuning guided deep RL guarantees satisfactory tracking control performance, and the real-world high-speed flight is achieved by the proposed learning control scheme.

The rest of this paper is organized as follows. First, the second order dynamic model of quadrotors is provided in Section II. Then, the main results are presented in Section III. After that, experimental validation and analysis are shown in Section IV. Finally, Section V concludes this paper.

# II. PROBLEM FORMULATION

In this section, the mathematical model is presented, which is adopted to design the self-tuning strategy. As shown in Fig. 1, the quadrotor is modeled as a rigid body, and the following dynamic equation is obtained

$$
\begin{array} { r l } & { \dot { \pmb { p } } = \pmb { v } , \dot { \pmb { v } } = \cfrac { 1 } { m } \left( f R e _ { 3 } - m g \pmb { e } _ { 3 } \right) } \\ & { \dot { R } = R \hat { \omega } , \dot { \omega } = \mathbb { I } ^ { - 1 } \left( \pmb { \tau } - \pmb { \omega } \times \mathbb { I } \pmb { \omega } \right) } \end{array}
$$

where $\pmb { p } \in \mathbb { R } ^ { 3 }$ and $\boldsymbol { v } \in \mathbb { R } ^ { 3 }$ stand for the quadrotor position and velocity in the inertial frame, respectively. $m \in \mathbb { R }$ stands for quadrotor mass, and $g ~ \in ~ \mathbb { R }$ denotes gravity constant. $f \in \mathbb { R }$ represents the thrust input, and $\boldsymbol { e } _ { 3 } \overset {  } { = } [ 0 \mathrm { ~ } \overset {  } { 0 } \mathrm { ~ } 1 ] ^ { \top } \in \mathbb { R } ^ { 3 }$ is a unit vector. $R \in \mathrm { S O } ( 3 )$ and $\omega ~ \in ~ \mathbb { R } ^ { 3 }$ stand for the rotation matrix from the body-fixed frame to the inertial frame, and the quadrotor angular velocity in the body-fixed frame, respectively. $\mathbb { I } \in \mathbb { R } ^ { 3 \times 3 }$ and $\tau \in \mathbb { R } ^ { 3 }$ are the quadrotor inertia matrix and the torque input, respectively.

# III. MAIN RESULTS

The objective in this paper is to design inputs $f$ and $\tau$ , guaranteeing that the quadrotor moves along the high-speed trajectories accurately. To this end, the following trajectory tracking errors are defined. The position error $\boldsymbol { e } _ { p } \in \mathbb { R } ^ { 3 }$ and velocity error $\boldsymbol { e } _ { p } \in \mathbb { R } ^ { 3 }$ are defined as $e _ { p } = p - p _ { d }$ , $e _ { v } \ =$ $\dot { e } _ { p }$ , where ${ \mathbf { } } p _ { d } \in \mathbb { R } ^ { 3 }$ denotes the desired trajectory. Then, the attitude error $\boldsymbol { e } _ { R } \in \mathbb { R } ^ { 3 }$ and angular velocity error $\boldsymbol { e } _ { \omega } \in \mathbb { R } ^ { 3 }$ are defined as $\begin{array} { r } { \boldsymbol { e } _ { R } = \frac { 1 } { 2 } \left( \boldsymbol { R } _ { d } ^ { \top } \boldsymbol { R } - \boldsymbol { R } ^ { \top } \boldsymbol { R } _ { d } \right) ^ { \vee } } \end{array}$ and $\begin{array} { r } { e _ { \omega } = \omega - R ^ { \top } R _ { d } \omega _ { d } } \end{array}$ On this basis, the auxiliary variables $\zeta$ , $\pmb { \xi } \in \mathbb { R } ^ { 3 }$ are introduced to describe the system as follows

$$
\zeta = m e _ { v } + K _ { \zeta } e _ { p } , \xi = e _ { \omega } + k _ { \xi } e _ { R }
$$

where $K _ { \zeta } = \mathrm { d i a g } [ K _ { \zeta x } , K _ { \zeta y } , K _ { \zeta z } ] \in \mathbb { R } ^ { 3 \times 3 }$ denotes a positive definite matrix, and $k _ { \xi } \in \mathbb { R }$ stands for a positive constant. To proceed, the virtual input $f _ { d } \in \mathbb { R } ^ { 3 }$ is introduced as

$$
{ { f } _ { d } } = \frac { f { { R } _ { d } } { { \boldsymbol { e } } _ { 3 } } } { e _ { 3 } ^ { \top } { { R } _ { d } ^ { \top } } { \boldsymbol { R } } { { \boldsymbol { e } } _ { 3 } } }
$$

Then, the input is rewritten as $f R e _ { 3 } ~ = ~ f _ { d } + d$ , and it is demanded to design proper virtual input $f _ { d }$ to drive the quadrotor moves along the given trajectories. To this end, the open-loop dynamics is derived as follows

$$
\begin{array} { l } { \dot { \zeta } = f _ { d } + d - m g e _ { 3 } - m \ddot { p } _ { d } + K \zeta e _ { v } , } \\ { \mathbb { I } \dot { \xi } = \pmb { \tau } + \pmb { \tau } _ { f } } \end{array}
$$

where the feedforward term $\begin{array} { r l r l } { \tau _ { f } } & { { } \in } & { { \mathbb { R } } ^ { 3 } } \end{array}$ is defined as $\begin{array} { r l r } { \pmb { \tau } _ { f } } & { { } = } & { - \pmb { \omega } \times \mathbb { I } \pmb { \omega } + \mathbb { I } \left( \hat { \pmb { \omega } } R ^ { \top } R _ { d } \pmb { \omega } _ { d } - R ^ { \top } R _ { d } \pmb { \dot { \omega } } _ { d } \right) \ + } \end{array}$ $k _ { \xi } \mathbb { I } \left( \mathrm { t r } \left[ R ^ { \top } R _ { d } \right] I - R ^ { \top } R _ { d } \right) e _ { \omega } / 2$ . On this basis, the trajectory tracking control is designed as follows

$$
\begin{array} { r l } & { \pmb { \tau } = - k _ { a } \pmb { \xi } - k _ { b } \pmb { e } _ { R } - \pmb { \tau } _ { f } , } \\ & { \pmb { f } _ { d } = m g \pmb { e } _ { 3 } + m \ddot { \pmb { p } } _ { d } - K _ { \zeta } \pmb { e } _ { v } - K _ { 1 } \pmb { \zeta } - K _ { 2 } \pmb { e } _ { p } } \end{array}
$$

where $k _ { a } ~ \in \mathbb { R }$ and $k _ { b } ~ \in ~ \mathbb { R }$ are positive parameters, and $K _ { 1 } , K _ { 2 } \in \mathbb { R } ^ { 3 \times 3 }$ denote positive definite matrices. However, the tuning process of quadrotor high-speed flight is difficult, and it is hard to achieve accurate control of quadrotors under various disturbances and uncertain system parameters. To further enhance the performance of proposed strategy (5), a self-tuning mechanism is designed to automatically adjust the key parameters in different environments. Specifically, the parameter $K _ { 2 }$ is divided into two parts as $K _ { 2 } = K _ { 2 c } + K _ { 2 v }$ where $K _ { 2 c }$ denotes a positive nominal gain, and $K _ { 2 v }$ represents the variation gain. In this way, the stability and convergence are guaranteed by $K _ { 2 c }$ , and the transient performance is automatically adjusted by generating proper $K _ { 2 v }$ in different environments, which is updated following

$$
\begin{array} { r } { \dot { K } _ { 2 v x } = k _ { x } \zeta _ { x } e _ { p x } - \mu _ { x } K _ { 2 v x } } \\ { \dot { K } _ { 2 v y } = k _ { y } \zeta _ { y } e _ { p y } - \mu _ { y } K _ { 2 v y } } \\ { \dot { K } _ { 2 v z } = k _ { z } \zeta _ { z } e _ { p z } - \mu _ { z } K _ { 2 v z } } \end{array}
$$

where $k _ { x } , _ { x _ { y } } , _ { k _ { z } , _ { \perp } \mu _ { x } , _ { } \mu _ { y } , _ { } \mu _ { z } } \ \in \ \mathbb { R }$ represent positive parameters, and $\dot { k _ { v } } = [ \dot { K } _ { 2 v x } \dot { K } _ { 2 v y } \dot { K } _ { 2 v z } ] ^ { \top } \in \mathbb { R } ^ { 3 }$ stands for the selftuning mechanism, and the obtained $k _ { v }$ denotes the diagonal elements of variation gain $K _ { 2 v }$ .

# A. Self-Tuning Guided Deep RL

Even though the guided strategy (5) performs trajectory tracking control for quadrotors, some key problems remain unresolved. First of all, the self-tuning mechanism (6) is proposed following the model knowledge, its performance largely depends on the modeling accuracy (1), which is not achieved in most cases. In practical applications, the complicated external disturbances, unmodeled aerodynamics, and parameters’ drift are unavoidable, and in this case, the selftuning mechanism is not able to tune the control performance correctly. Thus, it is demanded to design reliable modelinsensitive control strategy, which handles these challenging situations precisely by intelligently tuning the control strategy. To this end, a novel self-tuning guide deep RL is proposed for quadrotor high-speed trajectory tracking control, which is trained utilizing the self-tuning demonstrations, and better performance is guaranteed by the complete and fair evaluation using two independent critics, as shown in Fig. 2.

![](images/0bcbbcfca27f4ac96e5ce5387d03a24f707ba8bc3c3ef5b1758fcab4728f6c18.jpg)  
Fig. 2. Schematic diagram of the self-tuning and deep RL cooperation.

Aiming at designing the self-tuning guided deep RL control strategy, the actor-critic framework is adopted to parameterize the policy. Specifically, the actor outputs tuning action based on the critic’s evaluation, and the critic provides judgement for every exploration of the actor. Firstly, to suppress the tracking error effectively and simultaneously reduce the exploration state space, the integral signal is introduced following [23], where the lumped tracking error is constructed as $\begin{array} { r l } { e _ { l } } & { { } = } \end{array}$ $e _ { p } + K _ { l } \int e _ { p } \mathrm { d } t$ , with $K _ { l } ~ \in ~ \mathbb { R } ^ { 3 \times 3 }$ representing a positive definite matrix. On this basis, the input of the deep RL (actor) is designed as $\pmb { \mathscr { s } } _ { t } = [ \pmb { e } _ { m } ^ { \top } \pmb { e } _ { v } ^ { \top } ] ^ { \top } \in \bar { \mathbb { R } } ^ { 6 }$ , and the output is put forward as $\mathbf { \sigma } _ { \mathbf { { a } } _ { t } } = \in \mathbb { R } ^ { 3 }$ , where $\mathbf { \sigma } _ { \mathbf { a } _ { t } } = [ K _ { 2 v x } \ K _ { 2 v y } \ K _ { 2 v z } ] ^ { \top } \in \mathbb { R } ^ { 3 }$ denote the variation gains. It is noted that the input of the critic is the actor’s output and system states $[ \mathbf { \boldsymbol { s } } _ { t } , \mathbf { \boldsymbol { a } } _ { t } ]$ , and the output is the evaluation value $Q = V ( s _ { t } , \mathbf { a } _ { t } )$ . To achieve highperformance control, the reward function design is important, where the accurate trajectory tracking should be considered in training. Thus, the reward function is proposed to minimize the tracking error as $r _ { t } = - \| e _ { p } \| ^ { 2 }$ . Besides, the zero-mean Gaussian noise is designed for policy exploration. On this basis, the self-tuning guided deep RL is trained following Algorithm 1.

Different from most published RL method, the proposed deep RL is trained using the self-tuning actions, which continuously pushes the RL policy to explore better solutions. For existing deep RL, the policy is updated based on random exploration, where the critic’s evaluation is utilized to score every exploration, calculating gradient descent to update the network. However, these RL methods do not work for quadrotor trajectory tracking, where the state couplings and underactuated nature prevent obtaining accurate evaluation, and inefficient exploration always exists considering the complicated dynamics of quadrotors. In particular, bad actions, arisen from the random exploration, are harmful for high-

1: Initialize the actor-critic networks $\theta , V _ { 1 } , V _ { 2 }$ .   
2: Initialize target networks following $\theta , V _ { 1 } , V _ { 2 }$ .   
3: Construct replay buffers $\mathcal { R } _ { 1 }$ and $\mathcal { R } _ { 2 }$ .   
4: for episode $i = 1 , \cdots , M$ do   
5: Initialize the quadrotor states.   
6: Plan the desired trajectories.   
7: for step $j = 1 , \cdots , N$ do   
8: Generate self-tuning action $k _ { v }$ following (6).   
9: Generate RL exploration $\mathbf { } \mathbf { a } _ { t }$ randomly.   
10: Execute action $\mathbf { } \mathbf { a } _ { t }$ , and observe the reward $r _ { t }$ .   
11: Detect states $\mathbf { \boldsymbol { s } } _ { t }$ and save the transition in $\mathcal { R } _ { 1 }$ .   
12: $/ { * } \mathrm { F a i r } \ \mathrm { C o m p a r i s o n * } /$   
$T _ { 1 } = V _ { 1 } ( s _ { t } , \pmb { a } _ { t } ) - V _ { 1 } ( \pmb { s } _ { t } , \pmb { k } _ { v } )$   
$T _ { 2 } = V _ { 2 } ( s _ { t } , \pmb { a } _ { t } ) - V _ { 2 } ( \pmb { s } _ { t } , \pmb { k } _ { v } )$   
$T _ { \mathrm { m i n } } = \mathrm { m i n } \left\{ T _ { 1 } , T _ { 2 } \right\}$   
Save the $T _ { \mathrm { m i n } } > 0$ transition in $\mathcal { R } _ { 2 }$ .   
13: if $\mathcal { R } _ { 2 }$ is full then   
14: Guided updating $\mathcal { R } _ { 2 }$ .   
15: else   
16: Rough updating $\mathcal { R } _ { 1 }$ .   
17: end if   
18: end for   
19: end for

performance policy convergence, considering that the evaluation is far from accurate. Therefore, for quadrotor highspeed trajectory tracking control, the most challenge problem of deep RL is to remove the influence of bad explorations and simultaneously make the policy converge to better solutions.

To this end, the guided training is presented in this paper, where the evaluation process is elaborately designed by fully utilizing the self-tuning demonstrations. Specifically, in the first step, the critics evaluate the actor exploration and selftuning action at the same time, where the two actions are generated from deep RL and model-driven calculation, respectively. Then, the exploration actions are marked according to the self-tuning baseline, where the actions better scored than the model-driven strategy, are kept for policy improvements, guaranteeing that the trained deep RL is outperformed than the guided strategy. It is noted that, during training, random explorations and the self-tuning actions are evaluated fairly and completely, where we have introduced two independent critics to achieve precise evaluation of each exploration. In addition, traditional actor-critic RL suffers from unavoidable over-estimation problem, which tends to give high scores of bad actions. As a result, the ’high’ scored action may decrease the control performance, and even lead to unexpected failures. To address the problem, the conservative estimation of the two critics is adopted to suppress the overestimation problem. The critics’ target is calculated following $y _ { i } = r _ { i } + \gamma \operatorname* { m i n } _ { j = 1 , 2 } V _ { j } ^ { \prime } \left( s _ { i + 1 } , \pi ^ { \prime } ( s _ { i + 1 } ) + \epsilon _ { 1 } \right)$ , where $i$ represents the data sequence subscript of every sampled batch. And, random noise $\epsilon _ { 1 } \sim \mathcal { N } ( 0 , \sigma )$ is designed to smooth the deep

RL policy, guaranteeing flexible quadrotor control. Also, the delayed update technique is designed to reduce the residual temporal-difference error, making sure that the target networks and the actor policy are updated slower than the critics. On this basis, the exploration actions, better than the guided strategy in two critics’ evaluation, are regarded as excellent tries, which are utilized for policy improvements. In this manner, the twocritic-based parallel evaluation produces reliable RL policy in high-speed trajectory tracking control.

# B. Exploration and Self-Tuning Cooperation

According to the previous design, the exploration judgment is achieved by the two-critic-based parallel evaluation. However, its performance is largely influenced by the self-tuning strategy. It is hard to converge to reliable RL policy according to bad guided strategy. To achieve accurate judgment, the performance analysis of the self-tuning strategy is indispensable. To this end, Theorem 1 and the proof are given in this section.

Theorem 1: The proposed self-tuning control law (5) and updating mechanism (6) guarantee asymptotic convergence of the quadrotor trajectory tracking control.

Proof $I$ : To proceed, the Lyapunov function $V ~ \in ~ \mathbb { R }$ is designed as follows

$$
V = \frac { 1 } { 2 } \| \zeta \| ^ { 2 } + \frac { m } { 2 } e _ { p } ^ { \top } K _ { 2 c } e _ { p } + \frac { 1 } { 2 } \pmb { k } _ { v } ^ { \top } K _ { m } \pmb { k } _ { v } + \frac { 1 } { 2 } \pmb { \xi } ^ { \top } \mathbb { I } \pmb { \xi } + k _ { b } \Psi
$$

where $\pmb { k _ { v } } = [ K _ { 2 v x } \ K _ { 2 v y } \ K _ { 2 v z } ] ^ { \top } \in \mathbb { R } ^ { 3 }$ denotes the variation gain vector, and $K _ { m } = \mathrm { d i a g } [ 1 / k _ { x } , 1 / k _ { y } , 1 / k _ { z } ] \in \mathbb { R } ^ { 3 \times 3 }$ stands for the learning rate matrix of the self-tuning mechanism. $\Psi =$ $\begin{array} { r } { \frac { 1 } { 2 } \mathrm { t r } \left[ I - R _ { d } ^ { \top } R \right] } \end{array}$ represents the error function, and $\Psi$ is bounded by $\| e _ { R } \|$ as $\| \dot { e } _ { R } \| ^ { 2 } / 2 \leq \Psi \leq k _ { \Psi } \| e _ { R } \| ^ { 2 }$ , where $k _ { \Psi } \in \mathbb { R }$ stands for a positive parameter, and $\dot { \Psi } = e _ { R } \boldsymbol { e } _ { \omega }$ always holds [9]. Then, by substituting (5) into (4), the closed-loop system is obtained as follows

$$
\dot { \zeta } = - K _ { 1 } \xi - ( K _ { 2 c } + K _ { 2 v } ) e _ { p } + d , \ \mathbb { I } \dot { \xi } = - k _ { a } \xi - k _ { b } e _ { R }
$$

It is noted that $^ d$ represents the coupling term of the attitude and position loops. The rapid convergence of quadrotor attitude ensures small enough $^ d$ , thus, $d = \mathbf { 0 }$ is adopted here. More details can be found in our previous work [9]. On this basis, taking the time derivative of (7) and substituting (6) and (8) into the results, we have

$$
\begin{array} { r } { \dot { V } = - \zeta ^ { \top } K _ { 1 } \zeta - e _ { p } ^ { \top } K _ { 2 c } K _ { \zeta } e _ { p } } \\ { - k _ { v } ^ { \top } K _ { \mu } K _ { m } k _ { v } - k _ { a } \xi ^ { \top } \xi - k _ { b } k _ { \xi } e _ { R } ^ { \top } e _ { R } } \end{array}
$$

where $K _ { \mu } = \mathrm { d i a g } [ \mu _ { x } , \mu _ { y } , \mu _ { z } ] \in \mathbb { R } ^ { 3 \times 3 }$ stands for a positive definite matrix. Then, it is obtained that

$$
\begin{array} { r l } & { \dot { V } \leq - \lambda _ { 1 } \| \dot { \zeta } \| ^ { 2 } - \lambda _ { 2 c } \lambda _ { \zeta } \| e _ { p } \| ^ { 2 } } \\ & { \qquad - \lambda _ { \mu } \lambda _ { m } \| \pmb { k } _ { v } \| ^ { 2 } - k _ { a } \| \pmb { \xi } \| ^ { 2 } - k _ { b } k _ { \xi } \| e _ { R } \| ^ { 2 } \leq 0 } \end{array}
$$

where $\lambda _ { 1 }$ $_ { 1 } , \lambda _ { 2 c } , \lambda _ { \zeta } ,$ $\lambda _ { \mu }$ and $\lambda _ { m }$ denote the minimum eigenvalues of the symmetric positive definite matrices $K _ { 1 }$ , $K _ { 2 c }$ , $K _ { \zeta }$ , $K _ { \mu }$ and $K _ { m }$ , respectively. Then, LaSalle’s invariance theorem is used to prove the result, which is omitted here for brevity. This completes the proof.

![](images/a6debf0df8908121cc43e5f00f49bf9a73801c1773aa5084c29a39c80f56a88f.jpg)  
Fig. 3. Snapshot of the quadrotor high-speed flight using the proposed deep RL controller.

![](images/13443d4cbdc905b373e537cc4a4be97394a09955c837be4a8a9bda43a72c7f9f.jpg)  
Fig. 4. Schematic diagram of the quadrotor high-speed tracking experiments.

# IV. EXPERIMENTAL VALIDATION AND ANALYSIS

In this section, the high-speed trajectory tracking control performance of the proposed method is validated by conducting real-world experiments. Specifically, the proposed self-tuning guided learning scheme is first trained following Algorithm 1 in the Gazebo environment. Then, the obtained deep RL policy is tested in a homemade quadrotor by tracking high-speed trajectory. The analysis is presented based on the obtained experimental results.

# A. Self-Tuning Guided Training

The proposed RL trajectory tracking control strategy is trained using Gazebo in Ubuntu 18.04 system. The RotorS simulator [29] is adopted in the training, which provides quadrotor model for the online policy learning. Please note that we have done many tests and learning phases to ensure satisfactory control performance. For the model-driven part, according to the experience of tuning PID, proper control gains are chosen. For the data-drive deep RL, the hyperparameters are set properly, based on the parameters’ physical meaning, where the convergence rate and learning efficiency are guaranteed. After training, the obtained deep RL policy is transferred into real-world experiments without any modification.

# B. Real-World Experiments

To verify the effectiveness of the proposed method in realworld application, a homemade quadrotor is constructed, as shown in Fig. 3. Specifically, the platform is made up of three parts: 1) the mechanism structure is a typical F450 quadrotor; 2) the calculation is carried out onboard using the NUC computer; and 3) the Pixhawk autopilot is utilized to drive the motors. The Optitrack motion capture system is adopted to obtain the position and velocity measurements of the quadrotor, as shown in Fig. 4. To generate highspeed trajectories, the time optimal trajectory planning (TOTP) algorithm is constructed following [10]. Specifically, the path is designed as: $\begin{array} { r } { x _ { d } = - 0 . 9 5 \mathrm { i n } ( s ) + 1 \mathrm { m } . } \end{array}$ $y _ { d } = - 0 . 9 \mathrm { c o s } ( s ) - 0 . 5$ m, and $z _ { d } = - 0 . 4 \mathrm { c o s } ( s ) + 1 . 2 \mathrm { ~ m }$ , where the path coordinate $s \in ( 0 , 2 \pi )$ is a positive variable. Then, the obtained trajectory is fed into the proposed controller as shown in Fig. 4. On this basis, we have carried out the experiments, and the following results are obtained, as shown in Figs. 5, 6 and 7. Specifically, the trajectory tracking curves are recorded in Fig. 5. It is seen from Figs. 5 and 6 that the proposed method drives the quadrotor to follow the desired trajectory precisely in three axes. Besides, the velocity curve is plotted in Fig. 7, and it is found that the flight speed is up to $2 ~ \mathrm { m / s }$ , and the desired speed is well tracked by the proposed controller. Finally, the judgement of the deep RL policy is also recorded in Fig. 7, where the deep RL output performs better than the selftuning demonstrations, guaranteeing satisfactory high-speed trajectory tracking control performance.

![](images/b19d284c77e6bd6bb9af3f61addb5f5eb1b1c3574add8c34dcc4bec062307717.jpg)  
Fig. 5. High-speed trajectory tracking performance.

![](images/3105f552c67127599cc7d1419e28ff31c4e1d03b6594be2cc5168f6ec5351082.jpg)  
Fig. 6. The tracking error and control force in the high-speed flight.

![](images/795648400c7d6943283e956ca1f80809b14b59d3c19bd173a36be7e52833fbfa.jpg)  
Fig. 7. The velocity curves of the planning and actual flight, and the judgement of deep RL action in high-speed flight.

# V. CONCLUSION

A novel self-tuning guided deep RL strategy is proposed for quadrotor high-speed trajectory tracking control, where the model-driven self-tuning algorithm is designed to train the deep RL in exploration-demonstration cooperative manner. Specifically, the self-tuning mechanism is proposed according to the dynamics of quadrotor, which actively tunes the main control gains to guarantee adaptive trajectory tracking performance. On this basis, the deep RL policy is put forward to tune the control performance intelligently, and the self-tuning demonstrations are adopted to train the policy. In this way, the model and data driven solutions are both considered in the control framework, and better performance than the self-tuning baseline is guaranteed by the efficient cooperation. Finally, the training is carried out, and the deep RL policy is implemented in a homemade quadrotor platform, which achieves satisfactory tracking performance, indicating the effectiveness of the proposed method.

# REFERENCES

[1] Y. Shi, Y. Hua, J. Yu, X. Dong, J. Lv, and Z. Ren, “Cooperative faulttolerant formation tracking control for heterogeneous air-ground systems using a learning-based method,” IEEE Transactions on Aerospace and Electronic Systems, pp. 1–14, 2023.   
[2] C. Qin, Q. Yu, H. S. H. Go, and H. H.-T. Liu, “Perception-aware image-based visual servoing of aggressive quadrotor uavs,” IEEE/ASME Transactions on Mechatronics, vol. 28, no. 4, pp. 2020–2028, 2023.   
[3] H. Liu, W. Zhao, Z. Zuo, and Y. Zhong, “Robust control for quadrotors with multiple time-varying uncertainties and delays,” IEEE Transactions on Industrial Electronics, vol. 64, no. 2, pp. 1303–1312, 2017.   
[4] G. Sun, X. Zhang, Y. Liu, X. Zhang, and Y. Zhuang, “Safety-driven and localization uncertainty-driven perception-aware trajectory planning for quadrotor unmanned aerial vehicles,” IEEE Transactions on Intelligent Transportation Systems, pp. 1–12, 2024.   
[5] H. Cao, Y. Li, C. Liu, and S. Zhao, “Eso-based robust and highprecision tracking control for aerial manipulation,” IEEE Transactions on Automation Science and Engineering, pp. 1–17, 2023.   
[6] Y. Liang, Y. Zhu, J. Yang, L. Zhang, and M. Liu, “Tracking control of quadrotor with intermittent target measurements: A stochastic switched systems approach,” IEEE Transactions on Aerospace and Electronic Systems, vol. 59, no. 5, pp. 5302–5313, 2023.   
[7] H. Hua and Y. Fang, “A novel learning-based trajectory generation strategy for a quadrotor,” IEEE Transactions on Neural Networks and Learning Systems, pp. 1–12, 2022.   
[8] W. Xie, W. Zhang, and C. Silvestre, “Saturated backstepping-based tracking control of a quadrotor with uncertain vehicle parameters and external disturbances,” IEEE Control Systems Letters, vol. 6, pp. 1634– 1639, 2022.   
[9] H. Hua, Y. Fang, X. Zhang, and B. Lu, “A novel robust observerbased nonlinear trajectory tracking control strategy for quadrotors,” IEEE Transactions on Control Systems Technology, vol. 29, no. 5, pp. 1952–1963, 2021.   
[10] H. Hua, Y. Fang, X. Zhang, and C. Qian, “A time-optimal trajectory planning strategy for an aircraft with a suspended payload via optimization and learning approaches,” IEEE Transactions on Control Systems Technology, vol. 30, no. 6, pp. 2333–2343, 2022.   
[11] Q. Lu, B. Ren, and S. Parameswaran, “Uncertainty and disturbance estimator-based global trajectory tracking control for a quadrotor,” IEEE/ASME Trans. Mechatronics, vol. 25, no. 3, pp. 1519–1530, 2020.   
[12] H. Hua and Y. Fang, “A novel reinforcement learning-based robust control strategy for a quadrotor,” IEEE Transactions on Industrial Electronics, vol. 70, no. 3, pp. 2812–2821, 2023.   
[13] S. Lian, W. Meng, Z. Lin, K. Shao, J. Zheng, H. Li, and R. Lu, “Adaptive attitude control of a quadrotor using fast nonsingular terminal sliding mode,” IEEE Transactions on Industrial Electronics, vol. 69, no. 2, pp. 1597–1607, 2022.   
[14] X. Yan, X. Yang, B. Feng, W. Liu, H. Ye, Z. Zhu, H. Shen, and Z. Xiang, “A navigation accuracy compensation algorithm for low-cost unmanned surface vehicles based on models and event triggers,” Control Engineering Practice, vol. 146, p. 105896, 2024.   
[15] Z. Liu, J. Shi, Y. He, Z. Zhao, and H.-K. Lam, “Adaptive fuzzy control for a spatial flexible hose system with dynamic event-triggered mechanism,” IEEE Transactions on Aerospace and Electronic Systems, vol. 59, no. 2, pp. 1156–1167, 2023.   
[16] D. Yu, S. Ma, Y.-J. Liu, Z. Wang, and C. L. P. Chen, “Finite-time adaptive fuzzy backstepping control for quadrotor uav with stochastic disturbance,” IEEE Transactions on Automation Science and Engineering, pp. 1–11, 2023.   
[17] Y. Kumar, B. P. Shamsi, S. B. Roy, and S. P B, “Tracking a planar target using image-based visual servoing technique,” IEEE Transactions on Intelligent Vehicles, pp. 1–11, 2024.   
[18] W. Yu, N. Yang, Z. Wang, H. C. Li, A. Zhang, C. Mu, and S. H. Pun, “Fault-tolerant attitude tracking control driven by spiking nns for unmanned aerial vehicles,” IEEE Transactions on Neural Networks and Learning Systems, pp. 1–13, 2023.   
[19] J. Xue, Z. Liu, G. Liu, Z. Zhou, K. Zhang, Y. Tang, and J. Wang, “Robust wind-resistant hovering control of quadrotor uavs using deep reinforcement learning,” IEEE Transactions on Intelligent Vehicles, pp. 1–10, 2023.   
[20] T. Power and D. Berenson, “Learning a generalizable trajectory sampling distribution for model predictive control,” IEEE Transactions on Robotics, pp. 1–18, 2024.   
[21] M. Ma and L. Cheng, “A human-robot collaboration controller utilizing confidence for disagreement adjustment,” IEEE Transactions on Robotics, vol. 40, pp. 2081–2097, 2024.   
[22] S. Qin, H. Li, and L. Cheng, “A hybrid controller for musculoskeletal robots targeting lifting tasks in industrial metaverse,” IEEE Transactions on Cybernetics, pp. 1–12, 2024.   
[23] Y. Wang, J. Sun, H. He, and C. Sun, “Deterministic policy gradient with integral compensator for robust quadrotor control,” IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 50, no. 10, pp. 3713– 3725, 2020.   
[24] H. Hua, Y. Fang, X. Zhang, and C. Qian, “A new nonlinear control strategy embedded with reinforcement learning for a multirotor transporting a suspended payload,” IEEE/ASME Transactions on Mechatronics, vol. 27, no. 2, pp. 1174–1184, 2022.   
[25] J. Yoo, D. Jang, H. J. Kim, and K. H. Johansson, “Hybrid reinforcement learning control for a micro quadrotor flight,” IEEE Control Systems Letters, vol. 5, no. 2, pp. 505–510, 2021.   
[26] H. Hua, Y. Wang, H. Zhong, H. Zhang, and Y. Fang, “A novel guided deep reinforcement learning tracking control strategy for multirotors,” IEEE Transactions on Automation Science and Engineering, pp. 1–13, 2024.   
[27] A. Doerr, D. Nguyen-Tuong, A. Marco, S. Schaal, and S. Trimpe, “Model-based policy search for automatic tuning of multivariate pid controllers,” in 2017 IEEE International Conference on Robotics and Automation (ICRA), 2017, pp. 5295–5301.   
[28] I. Koryakovskiy, M. Kudruss, H. Vallery, R. BabuA¡ka, and W. Caarls, ˚ “Model-plant mismatch compensation using reinforcement learning,” IEEE Robotics and Automation Letters, vol. 3, no. 3, pp. 2471–2477, 2018.   
[29] F. Furrer, M. Burri, M. Achtelik, and R. Siegwart, RotorS-A Modular Gazebo MAV Simulator Framework. Springer International Publishing, 2016, pp. 595–625.
# Trajectory Tracking Control for Autonomous Driving Adaptive Cruise Control by Fusion of Model Predictive Control and Deep Reinforcement Learning

\*Haoran Yang College of Physics and Electronic Information, Guangxi University for Nationalities Nanning, China \*Corresponding author: 18565564065@163.com

Abstract—To address the challenge of achieving balanced trajectory tracking accuracy, safety, and real-time performance with a single control algorithm in autonomous adaptive cruise control (ACC) systems, this paper proposes a fusion control algorithm based on dynamic weight allocation (MPC) and dynamic response loop (DRL). First, a nonlinear vehicle dynamics model and a traffic environment model are constructed. A fusion framework is designed, in which the upper-layer DRL outputs dynamic weights and trajectory corrections, and the lower-layer MPC calculates control variables. The DDPG network is improved, and the MPC objective function and constraints are optimized. A co-simulation platform based on MATLAB/Simulink and Prescan is constructed. Comparisons are conducted with traditional MPC and DRL in three scenarios: a straight road with constant speed, a curve with variable speed, and multi-vehicle interaction. Results show that in a ${ \bf 6 0 k m / h }$ straight-line scenario, the fusion algorithm achieved a lateral root mean square deviation of $\mathbf { 0 . 0 5 \ m } .$ , a $3 7 . 5 \%$ and $5 8 . 3 \%$ reduction compared to traditional MPC and DRL, respectively. In a sharp curve scenario, the minimum safe distance deviation was $2 . 5 \ \mathbf { m } .$ , an improvement of over $1 0 0 \%$ compared to traditional algorithms, with no collisions. In a multi-vehicle scenario, the peak longitudinal acceleration rate of change was $\mathbf { 0 . 8 \ m } / \mathbf { s } ^ { 3 }$ , with a $6 0 \%$ reduction in fluctuation compared to DRL. The average computation time was ${ \bf 6 5 } \ \mathrm { m s } .$ , meeting real-time requirements and verifying the algorithm's superiority.

Keywords- Autonomous driving; adaptive cruise control; trajectory tracking control; model predictive control (MPC); deep Reinforcement learning (DRL); dynamic weight allocation; cosimulation

# I. INTRODUCTION

Driven by intelligent and connected technologies, autonomous driving is a key approach to alleviating traffic congestion and reducing accident rates. Its technological maturity is crucial to the efficiency and safety of future transportation systems. Adaptive cruise control (ACC), a key module for Level $^ { 2 + }$ autonomous driving, is responsible for longitudinal following and lateral trajectory maintenance. Its trajectory tracking accuracy and dynamic stability directly impact driving comfort and are crucial for avoiding lane departures and reducing collision risks. It is a key component in ensuring the safe implementation of autonomous driving.

Current mainstream trajectory tracking control methods face technical bottlenecks that hinder their ability to fully meet the complex requirements of real-world autonomous driving scenarios. Model Predictive Control (MPC) excels at handling dynamic constraints (such as vehicle physical limits) and road regulations (like speed limits), making it reliable in structured environments with predictable conditions. However, MPC relies heavily on a precise system model; when operating conditions deviate from the pre-established model (e.g., sudden changes in road adhesion due to rain, or unexpected vehicle cutins), its robustness to dynamic disturbances decreases significantly, leading to reduced trajectory tracking accuracy. On the other hand, traditional reinforcement learning (RL) eliminates the need for a precise system model and enables autonomous policy learning through interaction with the environment. Yet, it suffers from slow training convergence— often requiring thousands of iterations to stabilize—and poor generalization to complex scenarios (e.g., multi-vehicle interactions with multiple dynamic obstacles). These limitations make it difficult for traditional RL to meet the realtime control requirements of ACC systems, where control decisions must be made within milliseconds to ensure safety.

To contextualize this work, recent related studies (2021– 2024) are reviewed as follows: Chen et al. (2024) proposed an adaptive time-domain MPC for trajectory tracking, which improved accuracy in structured scenarios but still struggled with dynamic disturbances [1]. Li et al. (2024) optimized MPC parameters for autonomous driving, enhancing stability but remaining dependent on pre-defined models [2]. Wu et al. (2024) adjusted MPC’s prediction horizon adaptively, yet failed to address real-time response to multi-vehicle interactions [3]. For RL-based methods, Ou et al. (2024) developed a multimode ACC strategy with emergency braking, but their standard DRL model exhibited slow convergence and poor generalization in complex scenarios [4]. Yin et al. (2022) explored cooperative ACC for mixed traffic, but did not integrate MPC to compensate for RL’s real-time limitations [5]. These studies highlight the need for a fused approach that combines MPC’s constraint handling with DRL’s adaptability— a gap this paper aims to fill.

# II. DESIGN OF AN ADAPTIVE CRUISE TRAJECTORYTRACKING CONTROL ALGORITHM INTEGRATING MODELPREDICTIVE CONTROL AND DEEP REINFORCEMENT LEARNING

# A. System Modeling

# 1) Vehicle Dynamics Model

A nonlinear vehicle dynamics model is established, taking into account tire cornering characteristics and vehicle inertia. The longitudinal dynamics equations incorporate tire rolling resistance and the air resistance coefficient. Combined with the driving and braking forces, the state equation is constructed as follows: $m$ is the vehicle mass, $v _ { x }$ is the longitudinal velocity, $F _ { d }$ is the driving force, $F _ { b }$ is the braking force, $f$ is the rolling resistance coefficient, $C _ { d }$ is the air resistance coefficient, and $A$ is the frontal area. The lateral dynamics equations consider the tire slip angles $\alpha _ { f } , \alpha _ { r }$ and the cornering stiffnesses $C _ { f } , C _ { r }$ . Combined with the heading angle $\psi$ and the lateral velocity $v _ { y }$ , the state equation is constructed as follows: $I _ { z }$ is the moment of inertia about the $\mathbf { Z }$ axis, $\operatorname { a n d } l _ { f } , l _ { r }$ are the distances from the front and rear axles to the center of mass.

$$
\begin{array} { r l } & { \dot { v } _ { x } = \frac { 1 } { m } ( F _ { d } - F _ { b } - f m g - 0 . 5 C _ { d } \rho A v _ { x } ^ { 2 } ) - \dot { \psi } v _ { y } } \\ & { \dot { \psi } = \frac { 1 } { I _ { z } } \big ( l _ { f } C _ { f } \alpha _ { f } - l _ { r } C _ { r } \alpha _ { r } \big ) } \end{array}
$$

# 2) Traffic Environment Model

A traffic environment model is constructed based on the center-of-mass coordinates $( x , y )$ of the autonomous vehicle. The leading vehicle's position $( x _ { l } , y _ { l } )$ and the road curvature $\kappa$ are key parameters [6]. The lateral offset $d _ { o f f }$ of the road centerline is defined as follows. Combining the relative distance $d _ { r e l }$ and relative velocity $v _ { r e l }$ of the leading vehicle, the following equation is used to update the environmental state. $T _ { s }$ is the sampling period, and $a _ { l }$ is the acceleration of the leading vehicle.

$$
\begin{array} { r l } { d _ { o f f } { = } y - \int _ { 0 } ^ { x } { \mathrm { t a n } \left( \int _ { 0 } ^ { s } { \kappa ( \tau ) d \tau } \right) } d s } & { { } } \\ { { \left[ { d _ { r e l } ( k + 1 ) } \atop { v _ { r e l } ( k + 1 ) } \right] { = } \left[ \begin{array} { l l } { 1 } & { T _ { s } } \\ { 0 } & { 1 } \end{array} \right] \left[ { d _ { r e l } ( k ) } \right] + \left[ \begin{array} { l } { 0 . 5 T _ { s } ^ { 2 } } \\ { T _ { s } } \end{array} \right] \left( a _ { x } - a _ { l } \right) ^ { ( } } } & { { } } \end{array}
$$

# B. Fusion Control Framework Design

We propose a dynamic weight allocation MPC-DRL fusion framework. The upper-layer DRL outputs a dynamic weight $\omega ( k )$ and a trajectory correction $\Delta y _ { d } ( k ) . \omega ( k )$ is derived from an environmental complexity assessment and incorporates the acceleration and deceleration rate of the preceding vehicle $\dot { a } _ { l }$ and the road curvature rate $\dot { \kappa }$ , as shown in the following equation: $\omega _ { 0 }$ is the base weight, and $k _ { a } , k _ { \kappa }$ are weight coefficients. The lower-layer MPC calculates the control variable based on the corrected desired trajectory $y _ { d } ^ { \prime } ( k ) =$ $y _ { d } ( k ) + \Delta y _ { d } ( k )$ , achieving two-layer coordination.

$$
\omega ( k ) = \omega _ { 0 } + k _ { a } | \dot { a } _ { l } ( k ) | + k _ { \kappa } | \dot { \kappa } ( k ) |
$$

# C. Deep Reinforcement Learning Sub-algorithm Design

# 1) State Space and Action Space Definition

The state space $S = \left[ v _ { x } , e _ { y } , e _ { \psi } , a _ { x } , d _ { r e l } , v _ { r e l } , \kappa \right] , \kappa ]$ and the action space $A = [ \Delta \omega , \Delta y _ { d } , \Delta \psi _ { d } ]$ . Action constraints are

defined as follows: $\Delta \omega _ { \mathrm { m a x } } , \Delta y _ { d \mathrm { m a x } } , \Delta \psi _ { d \mathrm { m a x } }$ are the maximum action increments to ensure smooth movement.

$$
\left\{ \begin{array} { l l } { | \Delta \omega ( k ) | \le \Delta \omega _ { \operatorname* { m a x } } } \\ { | \Delta y _ { d } ( k ) | \le \Delta y _ { d \operatorname* { m a x } } } \\ { | \Delta \psi _ { d } ( k ) | \le \Delta \psi _ { d \operatorname* { m a x } } } \end{array} \right.
$$

# 2) Reward Function Design

The multi-objective reward function $R$ is shown in the following equation: $R _ { y }$ is the lateral deviation reward, $R _ { \psi }$ is the heading deviation reward, $R _ { s }$ is the safety reward, $R _ { c }$ is the comfort reward, and $R _ { v }$ is the speed tracking reward [7]. The safety reward incorporates a safe distance threshold $d _ { s a f e }$ , as shown in the following equation: $k _ { s }$ is the safety reward coefficient, and $d _ { r e l } ( k )$ is the current relative distance.

$$
\begin{array} { r l } & { R ( k ) { = } \omega _ { y } R _ { y } ( k ) + \omega _ { \psi } R _ { \psi } ( k ) + \omega _ { s } R _ { s } ( k ) + \omega _ { c } R _ { c } ( k ) + \omega _ { v } R _ { v } ( k ) } \\ & { R _ { s } ( k ) { = } \left\{ { k _ { s } } ( d _ { \mathrm { r e l } } ( k ) - d _ { \mathrm { s a f e } } ) \right. \quad d _ { \mathrm { r e l } } ( k ) { \geq } d _ { \mathrm { s a f e } } } \\ & { \left. - k _ { s } ( d _ { \mathrm { s a f e } } - d _ { \mathrm { r e l } } ( k ) ) \quad d _ { \mathrm { r e l } } ( k ) < d _ { \mathrm { s a f e } } \right. } \end{array}
$$

# 3) DRL Network Structure and Training Strategy

The Q-value output by the improved DDPG critic network is shown in the following equation, where $s ( k )$ is the state, $a ( k )$ is the action, $W _ { c } , b _ { c }$ are network parameters, and $\phi ( s ( k ) )$ is the state feature map. The target network soft update is shown in the following equation, where $\tau$ is the soft update coefficient, and $W _ { c \mathrm { T a r g e t } }$ and $W _ { c } ( k + 1 )$ are the target and current network parameters.

$$
\begin{array} { r l } & { Q ( s ( k ) , a ( k ) ; W _ { c } , b _ { c } ) { = } \sigma ( W _ { c } ^ { T } [ \phi ( s ( k ) ) ; a ( k ) ] + b _ { c } ) } \\ & { \qquad W _ { c \mathrm { T a r g e t } } ( k + 1 ) { = } \tau W _ { c } ( k + 1 ) + ( 1 - \tau ) W _ { c \mathrm { T a r g e t } } ( k ) } \end{array}
$$

# $D$ . Model Predictive Control Subalgorithm Design

# 1) Objective Function Construction

The MPC objective function is shown below: $N _ { p }$ is the prediction horizon, $N _ { c }$ is the control horizon, $e _ { y } ( k + i \mid k )$ is the lateral deviation, $e _ { \psi } ( k + i \mid k )$ is the heading deviation, $\Delta u ( k + i \mid k )$ is the control variable increment, $\xi ( k + i \mid k )$ is the constraint violation, and $\omega _ { 1 } , \omega _ { 2 } \ , \ \omega _ { 3 } , \omega _ { 4 }$ are dynamic weights.

$$
\begin{array} { r } { J = \sum _ { i = 0 } ^ { N _ { p } - 1 } \left[ \omega _ { 1 } e _ { y } ^ { 2 } ( k + i \mid k ) + \omega _ { 2 } e _ { \psi } ^ { 2 } ( k + i \mid k ) \right] + } \\ { \sum _ { i = 0 } ^ { N _ { c } - 1 } \omega _ { 3 } \Delta u ^ { 2 } ( k + i \mid k ) + \sum _ { i = 0 } ^ { N _ { p } - 1 } \omega _ { 4 } \xi ^ { 2 } ( k + i \mid k ) ( 7 ) } \end{array}
$$

# 2) Constraint Settings

The longitudinal acceleration constraint is shown in the following equation, where $a _ { x \operatorname* { m i n } } , a _ { x \operatorname* { m a x } }$ represent the minimum and maximum longitudinal accelerations. The steering angle constraint is shown in the following equation, where $\delta _ { \mathrm { m i n } } , \delta _ { \mathrm { m a x } }$ represent the minimum and maximum steering angles, ensuring the control variable remains within a safe range.

$$
\begin{array} { c } { { a _ { x \operatorname* { m i n } } \leq a _ { x } ( k + i \mid k ) \leq a _ { x \operatorname* { m a x } } , i = 0 , 1 , \ldots , N _ { p } - 1 } } \\ { { \delta _ { \operatorname* { m i n } } \leq \delta ( k + i \mid k ) \leq \delta _ { \operatorname* { m a x } } , i = 0 , 1 , \ldots , N _ { c } - 1 } } \end{array}
$$

# A. Simulation Platform Construction

A joint simulation platform was built using MATLAB/Simulink and Prescan. Prescan simulated three scenarios: a straight road (four lanes in both directions, with a road adhesion coefficient of 0.8), a gradual curve (continuous S-curve with a curvature of $0 . 0 0 5 { \cdot } 0 . 0 1 \ \mathrm { m } ^ { - 1 } ,$ ), and multi-vehicle interaction (characteristic of an urban expressway with a traffic volume of 20 vehicles/km). The leading vehicle experienced a constant speed of $3 0 { \cdot } 9 0 \ \mathrm { k m / h }$ , as well as acceleration and deceleration patterns of $\pm 1 . 5 ~ \mathrm { ~ m } / \mathrm { s } ^ { 2 }$ (normal) and $\pm 3 \mathrm { ~ \ m / s ^ { 2 } ~ }$ (sudden). MATLAB/Simulink deployed three algorithms: an MPC-DRL fusion algorithm (including dynamic weighting and improved DDPG), traditional MPC (fixed weighting), and traditional DRL (standard DDPG). The vehicle parameters were standardized (mass $1 5 0 0 ~ \mathrm { k g }$ , wheelbase $2 . 8 \textrm { m }$ , front and rear axle cornering stiffness $5 0 , 0 0 0 / 6 0 , 0 0 0 \mathrm { \textrm { N } } \mathrm { / r a d } )$ , and the simulation step size was $5 0 ~ \mathrm { m s }$ . To balance accuracy and realtime performance.

# B. Simulation Experiment Design

In a straight road uniform speed scenario, the ego vehicle initially starts at 50 meters from the leading vehicle and has a speed of zero. It must accelerate to the leading vehicle's speed and follow it steadily, verifying basic trajectory tracking and speed control. In a curve speed change scenario (800 meters, with a gentle curve in the first 400 meters and a sharp curve in the last 400 meters), the leading vehicle maintains a constant speed of $6 0 \ \mathrm { k m / h }$ for 20 seconds, accelerates to $8 0 \ \mathrm { k m / h }$ in 20- 40 seconds, and decelerates to $4 0 \ \mathrm { k m / h }$ in 40-80 seconds. This tests the system's adaptability to road and speed changes [8]. In a multi-vehicle interaction scenario (500 meters straight road $^ +$ 300 meters curve, with 10 other vehicles), a 15-second lane change by a neighboring vehicle, a 45-second sudden deceleration by the leading vehicle, and a 75-second merging vehicle are set up to verify the system's comprehensive performance under multiple interference conditions.

# C. Performance Evaluation Metric Definition

Evaluation metrics were defined along four dimensions: trajectory tracking accuracy was measured using the maximum and root mean square (RMS) values of lateral/heading angle deviations (smaller values are better); safety was measured using the minimum safe distance deviation (calculated based on a 1.5s reaction time) and the number of collisions (0 is optimal); comfort was measured using the RMS values of longitudinal acceleration and steering angle change rate (smaller values indicate smoother driving); and real-time performance was measured using the average algorithm computation time (required to be $\leq 1 0 0 \mathrm { m s } )$ [9]. These metrics were used to quantitatively compare the performance of the three algorithms.

# $D$ . Simulation Results and Analysis

1) Results for a Straight Road with a Constant-Speed Vehicle in Front

Figure 1 shows the time-domain curve of lateral deviation in a $6 0 ~ \mathrm { k m / h }$ scenario (horizontal axis: time 0-100 seconds). It can be observed that the deviation of our proposed algorithm consistently fluctuates within a $\pm 0 . 1 5 \mathrm { m }$ range, with a low frequency $\leq 3$ fluctuations per 10 seconds) [10]. The traditional MPC deviation range is expanded to $\pm 0 . 2 2 \mathrm { m }$ , with a frequency of 5 fluctuations per 10 seconds. The traditional DRL deviation range is the largest $( \pm 0 . 3 \mathrm { m } )$ , with multiple out-of-range fluctuations (e.g., deviations approaching $0 . 2 8 \mathrm { m }$ at 35s and 65s). This demonstrates that our proposed algorithm exhibits superior trajectory tracking stability in this basic scenario.

![](images/fbac0a6b571a2cdbaead20ecf57751af324d03e6ef65c523cc9fffad7e0b0afd.jpg)  
Figure 1. Time-domain curve of lateral deviation for a $6 0 \mathrm { k m / h }$ straight road scenario.

2) Results for the speed change scenario with the leading vehicle on a curve

TABLE I. COMPARISON OF COMPREHENSIVE INDICATORS OF VARIOUS ALGORITHMS FOR SPEED CHANGE SCENARIOS ON A CURVED ROAD (CURVATURE $0 . 0 1 \mathrm { M } ^ { - 1 }$ )   

<table><tr><td rowspan=1 colspan=1>AlgorithmType</td><td rowspan=1 colspan=1>Maximumlateraldeviation (m)</td><td rowspan=1 colspan=1>Heading angledeviation rootmean square ()</td><td rowspan=1 colspan=1>Minimum safetydistancedeviation (m)</td><td rowspan=1 colspan=1>Number ofcollisions(times)</td><td rowspan=1 colspan=1>Longitudinal accelerationroot mean square rate ofchange (m/s3)</td><td rowspan=1 colspan=1>Steering anglechange rateRMS(%s)</td></tr><tr><td rowspan=1 colspan=1>Algorithm inthis Article</td><td rowspan=1 colspan=1>0.15</td><td rowspan=1 colspan=1>0.4</td><td rowspan=1 colspan=1>2.5</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.6</td><td rowspan=1 colspan=1>8.2</td></tr><tr><td rowspan=1 colspan=1>TraditionalMPC</td><td rowspan=1 colspan=1>0.28</td><td rowspan=1 colspan=1>0.9</td><td rowspan=1 colspan=1>1.2</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.9</td><td rowspan=1 colspan=1>12.5</td></tr><tr><td rowspan=1 colspan=1>TraditionalDRL</td><td rowspan=1 colspan=1>0.35</td><td rowspan=1 colspan=1>1.1</td><td rowspan=1 colspan=1>0.8</td><td rowspan=1 colspan=1>1(45s)</td><td rowspan=1 colspan=1>1.2</td><td rowspan=1 colspan=1>15.7</td></tr></table>

Table I compares comprehensive metrics for a sharp curve with a curvature of $0 . 0 1 \mathrm { m } ^ { - 1 }$ . The proposed algorithm performs exceptionally well in terms of accuracy, safety, and comfort. In terms of accuracy, its maximum lateral deviation is $0 . 1 5 \mathrm { m }$ , a

$4 6 . 4 \%$ reduction compared to the traditional MPC $( 0 . 2 8 \mathrm { m } )$ and a $5 7 . 1 \%$ reduction compared to the traditional DRL $( 0 . 3 5 \mathrm { m } )$ . The root mean square (RMS) heading deviation is $0 . 4 ^ { \circ }$ , only $3 6 . 4 \%$ of the traditional DRL $( 1 . 1 ^ { \circ } )$ , demonstrating precise steering. In terms of safety, its minimum safe distance deviation is $2 . 5 \mathrm { m }$ , a $1 0 8 . 3 \%$ improvement compared to the traditional MPC $( 1 . 2 \mathrm { m } )$ and a $2 1 2 . 5 \%$ improvement compared to the traditional DRL $\left( 0 . 8 \mathrm { m } \right)$ . The algorithm achieved zero collisions throughout the entire process.

Figure 2 shows the heading angle deviation curve during the leading vehicle's speed change (horizontally, time scale: 0-80s). Key observation points are 20s (when the leading vehicle begins accelerating) and 50s (when the leading vehicle begins decelerating). At these two speed switching points, the proposed algorithm's heading angle deviation increases by only $0 . 2 ^ { \circ }$ and recovers to a stable range within 3s. Traditional MPC, due to its pre-set model parameters, cannot adapt to the leading vehicle's speed changes in real time, resulting in a deviation increase of $0 . 5 ^ { \circ }$ and a recovery time of 5s.

![](images/2bd90d7dfc95f58d81888d2feb533838503fc82edf8e4700850a7ebc55f628ef.jpg)  
Figure 2. Heading Angle Deviation Curve for a Curved Speed Change Scenario.

# 3) Results for a Complex Multi-Vehicle Interaction Scenario

![](images/83a386ab3a7519cf49a26902af0181bba1aa45fe065468fd09977a1733d2c053.jpg)  
Figure 3. Longitudinal Acceleration Rate Curve for Multi-Vehicle Interaction Scenario.

Multi-vehicle interaction scenarios are the ultimate test of an algorithm's comprehensive performance. In this scenario, our algorithm demonstrates its collaborative optimization capabilities for "precision, safety, comfort, and real-time." Regarding comfort, Figure 3 shows the longitudinal acceleration rate of change curve (horizontal axis: 0-120s). Our algorithm achieves a peak of only $0 . 8 \mathrm { m } / \mathrm { s } ^ { 3 }$ , with ${ \le } 2$ fluctuations per 10s (compared to 3 for traditional MPC and 5 for traditional DRL). This fluctuation is $60 \%$ less than that of traditional DRL.

This is because the dynamic weighting prioritizes comfort when multiple vehicles are in interference, avoiding frequent adjustments to the control variable. Traditional DRLs, on the other hand, often engage in abrupt "acceleration and deceleration" maneuvers to avoid surrounding vehicles, significantly reducing comfort.

# IV. CONCLUSION

This paper addresses the trajectory tracking challenges of the ACC system by designing and validating a fusion algorithm based on MPC and DRL. The results are as follows: The fusion algorithm leverages dynamic weight allocation to coordinate the capabilities of MPC and DRL. In straight road scenarios at $6 0 ~ \mathrm { k m / h }$ , the lateral deviation is $0 . 0 5 \mathrm { m }$ RMS and the heading angle deviation is $0 . 3 ^ { \circ }$ RMS, representing an accuracy improvement of over $3 7 . 5 \%$ compared to traditional algorithms, with excellent performance at both low and high speeds. In curves (curvature $0 . 0 1 \mathrm { m } ^ { - 1 } \ j$ , the maximum lateral deviation is $0 . 1 5 \mathrm { m }$ , a reduction of over $4 6 . 4 \%$ . The minimum safe distance deviation is $2 . 5 \mathrm { m }$ with no collision, and the longitudinal acceleration rate of change is $0 . 6 \mathrm { m } / \mathrm { s } ^ { 3 }$ RMS, meeting multidimensional requirements. In multi-vehicle interaction scenarios, the longitudinal acceleration rate of change peaks at $0 . 8 \mathrm { m } / \mathrm { s } ^ { 3 }$ , with $60 \%$ reduced fluctuation. The average computation time is $6 5 \mathrm { m s }$ , enabling the system to handle complex conditions and support safe ACC landing.

# REFERENCES

[1] Chen Zining, Tong Liang, Li Xiaodong, Liu Yi, & Xu Zifeng. Trajectory tracking control based on adaptive time-domain model predictive control. Journal of Chongqing University of Technology (Natural Science), vol. 38, pp.5 78-85, May 2024.   
[2] Li Xuehui, Su Zhen, & Zhang Junyou. Trajectory tracking control for autonomous driving based on multi-parameter optimization MPC. Journal of Chongqing University of Technology (Natural Science), vol. 38, pp. 2 55-64, February 2024.   
[3] Wu Changshui, & Gao Shaoyuan. Vehicle trajectory tracking control based on adaptive prediction time-domain parameter MPC. Journal of Chongqing University of Technology (Natural Science), vol. 38, pp. 2 99- 108, February 2024.   
[4] Ou Jian, Ma Shuai, Han Xiansheng, & Yang Echuan. Adaptive cruise control for lateral and longitudinal tracking of vehicles on curves. Journal of Chongqing University of Technology (Natural Science), vol. 38, pp.6 63-72, June 2024.   
[5] Yin Jianhua, Niu Limin, Zhang Yiqi, Si Ming, & Zhou Tianpeng. Adaptive cruise control strategy based on MPC hierarchical control. Journal of Anhui University of Technology (Natural Science Edition), vol. 42, pp.1 36-45, January 2025.   
[6] Peng Liqun, Wang Yiting, Ma Yulin, & Xu Shucai. Cooperative adaptive cruise control for mixed autonomous driving traffic. Automotive Engineering, vol. 44, pp. 8 1153-1161, August 2022.   
[7] Hu Yuanzhi, Zhang Long, & Liu Xi. Research on adaptive cruise control strategy with lane change function. Journal of Chongqing University of Technology (Natural Science), vol. 36, pp. 6 12-22, June 2022.   
[8] Liu Xiaolong, Zhang Lei, Wang Qing, Li Ranran, & An Xin. Research on vehicle adaptive cruise control strategy based on TS MPC. Foreign Electronic Measurement Technology, vol. 43, pp.7 57-64, July 2024.   
[9] Jiang Haobin, Wei Qizhi, & Li Aoxue. A Condition-Adaptive Path Tracking Control Method for Intelligent Vehicles. Journal of Chongqing University of Technology (Natural Science), vol. 36, pp.6 1-11, June 2022.   
[10] Ou Jian, Huang Dong, & Lin Jiayu. Multi-mode Adaptive Cruise Control Strategy with Emergency Braking Function. Journal of Chongqing University of Technology (Natural Science), vol. 37, pp.3 57-68, March 2023.
# DRL-based Motion Control for Unmanned Surface Vehicles with Environmental Disturbances

Xiangyu Wu College of Mechanical and Electrical Engineering Hohai University Changzhou, China xiangyuwu748@gmail.com

Changyun Wei College of Mechanical and Electrical Engineering Hohai University Changzhou, China c.wei@hhu.edu.cn

Abstract—This paper focuses on the motion planning problem of unmanned surface vehicles (USVs) under wind and wave conditions. Environmental dynamic factors such as wind and waves can cause disturbances to the motion of USVs during navigation. To address this issue, the twin delayed deep deterministic policy gradient (TD3) algorithm based on deep reinforcement learning (DRL) is introduced to combine a low-level proportional-integral $\mathbf { ( P I ) }$ controller. Then, a TD3-PI approach is proposed to adjust the PI parameters in complex environments so as to cope with wind and wave disturbances. A three-dimensional simulation environment is constructed to train the neural networks of the proposed approach. After the training process, heading angle experiments and trajectory tracking experiments under different wind and wave conditions are set up to evaluate the stability and capability of the PI algorithm and our proposed TD3-PI approach. The result shows that the TD3-PI approach outperforms the PI algorithm in terms of stability and effciency under wind and wave conditions.

Index Terms—Unmanned Surface Vehicles, Deep Reinforcement Learning, Motion Control

# I. INTRODUCTION

Recently, the exploration and development of the ocean have witnessed signifcant advancements, leading to a surge in demands for maritime operations. USVs, featuring fexibility, security and versatility, have the potential to replace humanoperated vessels to perform challenging maritime missions. The motion control capability is a fundamental requirement for USVs to effectively execute a wide range of tasks. USVs often operate in complex water environments where they may encounter control issues caused by factors such as wind and waves, resulting in imprecise and unstable motion.

The Proportional-Integral-Derivative (PID) algorithm is widely used in USVs control due to its advantages of simple implementation and easy adjustment. However, for the traditional PID algorithm, once the PID parameters are determined, they cannot be changed during the control process [1], which can limit its effectiveness under wind and wave conditions. To solve this problem, scholars have proposed various improvements and modifcations to the traditional PID algorithm. Fan [2] proposed a kind of fuzzy self-adaptive PID control algorithm to realize the self-tuning of the controller parameters. Miao [3] proposed an adaptive expert S-PID control algorithm by combing the expert control with the PID algorithm to increase the stability of the control system. Zhao [4] designed a gain scheduling PID controller for the USV to adapt to different navigation speed.

Apart from the PID algorithm, other control theories have also been utilized to mitigate the interference of waves and winds during the navigation of USVs. Wang [5] proposed a dynamics-level fnite-time fuzzy monocular visual servo scheme to regulate the USV to the desired pose in the presence of unknown dynamics. Wang [6] then combined neural network with visual servo to develop an extreme learningbased monocular visual-servo scheme to maneuver the USV suffering from disturbances. Kim [7] proposed a robust sliding model control with disturbance and state observers to control the USV under the marine environment.

With the rapid development of DRL, scholars have integrated DRL algorithms into the domain of USVs. A Smoothly-Convergent deep reinforcement learning algorithm is proposed by Zhao [8] for an underactuated USV to achieve better performance in path following problem. Woo [9] used the DRL framework to achieve collision avoidance for USVs.

Compared with traditional control methods, DRL algorithms, featuring self-learning mechanism and optimized strategy, have the potential to achieve great control performance. However, there is a scarcity of research focusing on utilizing DRL to dynamically tune PID parameters for USVs under wind and wave conditions.

Based on the above analysis, we aim to propose an approach of motion control based on DRL for USVs operating in environments with wind and waves. The main contribution of this paper can be summarized as follows:

• The PID algorithm is simplifed to the PI algorithm as a baseline. The optimal PI parameters are obtained through the application of the control response model. • A TD3-PI approach based on DRL and PI is proposed to adjust PI parameters online. A 3D simulation environment is constructed and experiments are set up in this environment to evaluate the capability of our proposed approach.

The rest of the paper is organized as follows. The problem of the disturbances of wind and waves and the USV motion model is described in Section II. The PI algorithm, the proposed DRL-based approach structure and neural networks design is demonstrated in Section III. Simulation experiments and results are presented in Section IV. Finally, we conclude our work in Section V.

# II. PROBLEM DESCRIPTION AND USV MOTION MODEL

# A. Problem Description

In complex water environments, USVs, featuring small size and limited thrust, are easily affected by dynamic factors like wind and waves, resulting in unstable heading or even collision, which puts forward high requirements on stability and accuracy of USVs. To solve this problem, USVs needs to meet the following requirements.

USVs require a well-balanced model with moderate complexity that accurately describes their motion while also meeting the control system’s design specifcations. USVs should have the ability to maintain its course in complex water environments with wind and waves. USVs need to have adaptability to environments with time-varying wind and waves.

# B. Motion Model of USVs

A 3 degree-of-freedom (DOF) model [10] is adopted . As shown in Fig. 1, two right-handed coordinate systems $\{ \{ O \} \}$ and $\{ O _ { 0 } \}$ ) are introduced to accurately describe the motion of the USV. The geodetic reference frame $\{ O \}$ is defned on the tangent plane of the earth to describe the motion state of the USV, whose origin $O$ is set at initial center of gravity, axis $O x$ points to true North, axis $O y$ points to true East, axis $O z$ points to the center of the earth. For the body-fxed reference frame $\{ O _ { 0 } \}$ , the origin $O _ { 0 }$ is fxed to the USV and set at the center of gravity, the axis $O _ { 0 } x _ { 0 }$ points towards the bow, the axis $O _ { 0 } y _ { 0 }$ points towards the starboard.

![](images/0fd60ea2f862b0c73ae9dd26017781b6cc17678cd6333c463116cd5fe23acf79.jpg)  
Fig. 1. Reference frames for USVs.

The equations of the model can be expressed as follows:

$$
\begin{array} { c } { { \dot { \eta } = J ( \eta ) v } } \\ { { } } \\ { { M \dot { v } + C ( v ) v + D ( v ) v + G ( \eta ) = \tau + \tau _ { w } } } \end{array}
$$

Where $\eta$ $\mathbf { \xi } \left( [ x , y , \psi ] ^ { T } \right)$ is the pose vector of the USV in the reference frame $\{ O \}$ , v $\left( [ u , v , r ] ^ { T } \right)$ is the velocity vector of the USV in the reference frame $\{ { \cal O } _ { 0 } \} . ~ J ( \eta )$ is the rotation matrix from $\{ O \}$ to $\{ O _ { 0 } \}$ , which can be expressed as:

$$
\begin{array} { r } { J ( \eta ) = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] } \end{array}
$$

$M$ is the inertia matrix, including the rigid body inertia matrix and the matrix of the hydrodynamic additional mass. $C \left( v \right)$ is the sum of the Coriolis centripetal force matrix of the USV and the hydrodynamic additional mass. $D \left( v \right)$ is the damping force (moment), which can be expressed as a linear matrix and a nonlinear matrix. $G \left( \eta \right)$ is the hydrostatic forces matrix. $\tau$ is the propulsion provided by the control system. $\tau _ { w }$ is the force of wind and waves. All the matrices mentioned above can be found in the reference cited as [11].

# C. Environment Model with Disturbances

Besides propulsion system, the disturbances caused by the environment plays an signifcant role during the navigation. In this paper, we utilize two environment parameter models [11] to represent the disturbances of the wind and waves.

1) Wave Model:

$$
S _ { B } ( \omega ) = \left( K _ { H } \right) ^ { 2 } \frac { \alpha g ^ { 2 } } { \omega ^ { 5 } } \exp \left[ - \frac { 5 } { 4 } \left( \frac { \omega _ { p } } { \omega } \right) ^ { 4 } \right]
$$

Where $\alpha = 8 . 1 * 1 0 ^ { 3 }$ . $K _ { H }$ is a constant defning the wave height. $g$ is the acceleration due to gravity. $\omega _ { p }$ is the peak angular frequency.

2) Wind Model:

$$
V _ { w } ( t ) = \bar { v } + v _ { g } ( t )
$$

Where total wind speed $( V _ { w } ( t ) )$ is the sum of constant speed $( \bar { v } )$ and time-varying, zero-mean wind speed $( v _ { g } ( t ) )$ defned by standard deviation $( \sigma g )$ and time constant $( \tau g )$ .

# III. THE PROPOSED DRL-BASED APPROACH

# A. Conventional PI Algorithm

Considering the simplicity of modeling and many industrial PID controllers take PI form [12], the PID algorithm is simplifed to the PI algorithm. The mathematical equation of the positional PI algorithm can be expressed as follows:

$$
\delta = K _ { p } \psi _ { e } ( t ) + \frac { K _ { i } } { T } \sum _ { 0 } ^ { t } \psi _ { e } ( t )
$$

Where $K _ { p }$ is the proportional constant. $K _ { i }$ is the integral constant. $T$ is the cycle time. $\psi _ { e } ( t )$ is the heading error calculated by Line-Of-Sight (LOS). $\delta$ is the output of the PI algorithm. To achieve heading control of the USV, $\delta$ is fed into the control system to determine the power for two thrusts to reduce the heading error. The process is repeated periodically until the heading error approaches zero, ensuring the USV maintains its desired heading.

To obtain the optimal PI parameter, the response model proposed by Nomoto [13] is utilized. After the control response experiment and model identifcation by least squares, the optimal parameters are achieved for the USV, which is 1.0141 for $K _ { p }$ , 0.0016 for $K _ { i }$ respectively.

# B. DRL-based Approach

Due to the infuence of wind and waves, the PI algorithm with fxed parameters cannot achieve the ideal control effect during navigation. To address this issue, a TD3-PI approach is proposed to adjust the parameters of the PI online to secure the accurate and stable control of the USV.

TD3, proposed by Scott Fujimoto in [14], is an improved version of the DDPG (Deep Deterministic Policy Gradient) algorithm. By introducing three mechanisms (twin Q-Networks, target policy smoothing, and delayed policy updates), the TD3 algorithm overcomes the issues of overestimation and oscillation. Fig. 2 shows the structure of the TD3 algorithm.

![](images/c211dfe6d5acc615ef95715d4cb5fa5939753b5c65d134ffc1f39c960e60434b.jpg)  
Fig. 2. The structure of the TD3 algorithm.

The structure of the proposed TD3-PI approach is shown in Fig. 3. Firstly, heading error $\psi _ { e }$ and controller output $\delta$ are input into the TD3 algorithm as states. Secondly, the TD3 algorithm outputs $K _ { p }$ and $K _ { i }$ as actions. Then a new $\delta$ is calculated and fed into the control system. Finally, the control system provides propulsion for the two thrusts.

![](images/a6dc2afb4af22af67b50ef92c1aff7c082f82de48674c51b411fe1ef4b7d6ef7.jpg)  
Fig. 3. The structure of our TD3-PI approach.

3) reward:

$$
r = e ^ { - t \cdot | \psi _ { e } | }
$$

where $t$ is the time step and is set to 0.1s. $\psi _ { e }$ is the heading error between $- 1 8 0 ^ { \circ }$ and $1 8 0 ^ { \circ }$ .

# C. Network Structure

Considering that deep neural networks play a crucial role in the TD3 algorithm, the design of the neural networks is essential. As shown in Fig. 4, the actor network and critic network both consist of three fully connected layers. The actor network takes the state space as input and outputs the action space. On the other hand, The critic network takes the state space and action space as inputs and outputs the Q-value. The number of neurons in each layer is shown in Table I.

![](images/846f006af78b68b7285f41a3d061699f7e9e2e22e831e957f3be6ab352ddd7fe.jpg)  
Fig. 4. The network structure of our proposed approach.

1) state:

$$
S = \langle \psi _ { e } , \delta \rangle
$$

# IV. EXPERIMENTS AND RESULTS

Where heading error $\psi _ { e }$ and $\delta$ is the input and output of the PI algorithm and should be considered as states.

2) action:

$$
A = \langle K _ { p } , K _ { i } \rangle
$$

Where $K _ { p }$ and $K _ { i }$ is adjusted according to the states and then output as actions to $\mathrm { P I }$ controller. Considering the characteristic of the control system, limits are made on $K _ { p }$ and $K _ { i }$ as follows:

$$
\begin{array} { c } { { 0 . 1 \leq K _ { p } \leq 2 } } \\ { { 0 . 0 0 1 \leq K _ { i } \leq 0 . 0 2 } } \end{array}
$$

# A. Experiment Setup

The hyperparameter confguration is shown in Table I. Layer size indicates the number of neurons in the fully connected layer. $\tau$ is the attenuation coeffcient of the soft update target network. Policy noise indicates the standard deviation of Gaussian noise to be added to the action.

As shown in Fig. 5, the networks are trained in the constructed 3D simulation environment for 120 episodes, with each episode consisting of 600 steps. The detailed parameters of the USV simulator can be found in the reference cited as [15]. The time step duration is set to 0.1 seconds. The training is conducted in a environment without wind and waves, and the desired heading angles are set to $3 0 ^ { \circ }$ , $6 0 ^ { \circ }$ , and $9 0 ^ { \circ }$ , respectively. For each heading angle, the training is performed for 40 episodes.

TABLE I HYPERPARAMETER CONFIGURATION   

<table><tr><td>Hyperparameter</td><td>Critic</td><td>Actor</td></tr><tr><td>Learning rate</td><td>0.0001</td><td>0.001</td></tr><tr><td>Layerl size</td><td>128</td><td>128</td></tr><tr><td>Layer2 size</td><td>128</td><td>128</td></tr><tr><td>Layer3 size</td><td>128</td><td>128</td></tr><tr><td>T</td><td>0.0005</td><td>0.0005</td></tr><tr><td>Policy noise</td><td>0.2</td><td>0.2</td></tr></table>

![](images/80e78a0cf6465b5a2cad0bb93011bd3ffa2a26c082bfbf064653315d4b1a42e8.jpg)  
Fig. 5. The 3D simulation environment.

wind and wave conditions, which leads to severe oscillations. Besides, the response speed of the PI algorithm is much slower than the TD3-PI approach. In terms of data, the performance of the two algorithms is similar in steady-state error, but the performance of the TD3-PI approach in overshoot is much better than that of the PI algorithm.

![](images/402ed81c437696400a2eaf0759c94c144445ad776c9f5902be10d71bc7620d1d.jpg)  
Fig. 6. The response curve of heading angle without wind and waves.

After the training process, heading angle experiments and path following experiments are set up to evaluate the stability and capability of the PI algorithm and the proposed TD3-PI approach under different wind and wave conditions.

# B. Heading Angle Experiments

Heading angle is the controlled variable of the PI algorithm and the TD3-PI approach and it directly refects the response speed and stability of the motion control. Experiments with expected heading angles of $3 0 ^ { \circ }$ and $9 0 °$ are carried out to test the performance of the two algorithms under different wind and wave conditions. The response curve of heading angle without wind and waves (calm) is shown in Fig. 7. While the response curve of heading angle under complex wind and wave conditions $( \bar { v } = 2 m / s$ , $K _ { H } = 0 . 1$ , $\tau _ { g } = 1 $ ) is depicted in Fig. 8. The data results are shown in Table II.

Based on Fig. 6, it can be observed that both the PI algorithm and the proposed TD3-PI approach eventually achieve the desired heading. Under calm conditions, the fxedparameter PI algorithm outperforms the TD3-PI approach in terms of oscillation amplitude and response time. The date in Table II shows that the PI algorithm has better performance in terms of steady-state error, while the TD3-PI approach has lower overshoot when it comes to stability.

In a complex environment with wind and waves, as shown in Fig. 7, both the PI and the TD3-PI exhibit oscillations in the heading response. However, the oscillations are much more severe in the case of the PI algorithm. This is because the fxed parameters PI algorithm cannot adapt to the changing

![](images/1a55cc1802c88e5c7edca87474894511aad5fc0725382ca2af50c9267677d9a7.jpg)  
Fig. 7. The response curve of heading angle under wind and wave conditions.

Based on the above analysis, both the PI algorithm and the TD3-PI approach have great performance in an environment without wind and waves. However, the TD3-PI approach outperforms the PI algorithm signifcantly under wind and wave conditions.

# C. Trajectory Tracking Experiments

Square (Fig. 8) and polyline (Fig. 9) trajectory tracking experiments are conducted respectively under dynamic wind and wave conditions $( \bar { v } ~ = ~ 3 m / s$ , $K _ { H } ~ = ~ 0 . 2$ , $\tau _ { g } ~ = ~ 1$ $\sigma _ { g } \ = \ 1 \ /$ ) to evaluate the trajectory tracking capability. The data of tracking time and maximum tracking error is shown in Table III.

TABLE IIDATA RESULTS OF HEADING ANGLE EXPERIMENTS  

<table><tr><td>Environment</td><td>Heading</td><td>Algorithm</td><td>Steady-state error</td><td>Overshoot</td></tr><tr><td>calm</td><td>30°</td><td>PI</td><td>0.00006</td><td>69.5%</td></tr><tr><td>calm</td><td>30°</td><td>TD3-PI</td><td>0.00379</td><td>45.8%</td></tr><tr><td>calm</td><td>90°</td><td>PI</td><td>0.03141</td><td>42.6%</td></tr><tr><td>calm</td><td>90°</td><td>TD3-PI</td><td>0.03396</td><td>31.9%</td></tr><tr><td>complex</td><td>30°</td><td>PI</td><td>0.00031</td><td>99.6%</td></tr><tr><td>complex</td><td>30°</td><td>TD3-PI</td><td>0.00191</td><td>15.8%</td></tr><tr><td>complex</td><td>90°</td><td>PI</td><td>0.06956</td><td>46.2%</td></tr><tr><td>comples</td><td>90°</td><td>TD3-PI</td><td>0.03102</td><td>37.9%</td></tr></table>

It can be clearly seen that the trajectory tracked by the TD3- PI approach is smoother and closer to the desired trajectory than the PI algorithm in both experiments. When it comes to data results, the TD3-PI approach spends less time tracking the whole trajectory and has lower maximum tracking error than the PI algorithm, which is more effcient and energy-saving.

The results of the two aforementioned experiments demonstrate that under dynamic wind and waves, TD3-PI possesses learning capabilities, allowing it to adjust PI parameters in real-time to adapt to changing environments. Compared to traditional PI parameters, it exhibits superior disturbance resistance.

TABLE III DATA RESULTS OF TRAJECTORY TRACKING EXPERIMENTS   

<table><tr><td>Path</td><td>Algorithm</td><td>tracking time (s)</td><td>maximum tracking error (m)</td></tr><tr><td>Square</td><td>PI</td><td>99.8</td><td>5.89</td></tr><tr><td>Square</td><td>TD3-PI</td><td>92.8</td><td>4.64</td></tr><tr><td>Polyline</td><td>PI</td><td>239.5</td><td>6.80</td></tr><tr><td>Polyline</td><td>TD3-PI</td><td>213.2</td><td>5.18</td></tr></table>

![](images/ef75b2cb4c325ac9ac96f7ba799ec7952ce9850663068dc3968d97c02e5a8243.jpg)  
Fig. 8. Trajectory tracking experiments for square motion.

![](images/62107ea2c24a265c6f60b05f7c17c812755ca64b3b83acdad9ef04ff28ace17c.jpg)  
Fig. 9. Trajectory tracking experiments for square motion.

# V. CONCLUSION

This paper focuses on motion control of the USV under dynamic wind and wave conditions. To enhance the adaptability of the control algorithm to the environment, the TD3- PI approach is proposed based on the idea of DRL. The simulation experiments show that the TD3-PI approach has better adaptability and performance under wind and wave conditions compared with the traditional fxed parameters PI algorithm. The proposed TD3-PI approach will be further used for multi-USVs systems to execute complicate tasks under wind and wave conditions in the future.

# REFERENCES

[1] A. Tsavnin, S. Efmov, and S. Zamyatin, “Overshoot elimination for control systems with parametric uncertainty via a pid controller,” Symmetry, vol. 12, no. 7, p. 1092, 2020.   
[2] F. Yunsheng, S. Xiaojie, W. Guofeng, and G. Chen, “On fuzzy selfadaptive pid control for usv course,” in 2015 34th Chinese Control Conference (CCC). IEEE, 2015, pp. 8472–8478.   
[3] R. Miao, Z. Dong, L. Wan, and J. Zeng, “Heading control system design for a micro-usv based on an adaptive expert s-pid algorithm,” Polish Maritime Research, vol. 25, no. 2, pp. 6–13, 2018.   
[4] Z. Peimin, Z. Huajun, and T. Xinchi, “The design of gain scheduling pid controller of the usv course control system,” in 2018 Chinese Automation Congress (CAC). IEEE, 2018, pp. 1408–1413.   
[5] N. Wang and H. He, “Dynamics-level fnite-time fuzzy monocular visual servo of an unmanned surface vehicle,” IEEE Transactions on Industrial Electronics, vol. 67, no. 11, pp. 9648–9658, 2020.   
[6] —, “Extreme learning-based monocular visual servo of an unmanned surface vessel,” IEEE Transactions on Industrial Informatics, vol. 17, no. 8, pp. 5152–5163, 2021.   
[7] H. Kim and J. Lee, “Robust sliding mode control for a usv waterjet system,” International Journal of Naval Architecture and Ocean Engineering, vol. 11, no. 2, pp. 851–857, 2019.   
[8] Y. Zhao, X. Qi, Y. Ma, Z. Li, R. Malekian, and M. A. Sotelo, “Path following optimization for an underactuated usv using smoothlyconvergent deep reinforcement learning,” IEEE Transactions on Intelligent Transportation Systems, vol. 22, no. 10, pp. 6208–6220, 2020.   
[9] J. Woo and N. Kim, “Collision avoidance for an unmanned surface vehicle using deep reinforcement learning,” Ocean Engineering, vol. 199, p. 107001, 2020.   
[10] T. I. Fossen, Handbook of marine craft hydrodynamics and motion control. John Wiley & Sons, 2011.   
[11] B. Bingham, C. Aguero, M. McCarrin, J. Klamo, J. Malia, K. Allen, ¨ T. Lum, M. Rawson, and R. Waqar, “Toward maritime robotic simulation in gazebo,” in OCEANS 2019 MTS/IEEE SEATTLE. IEEE, 2019, pp. 1–10.   
[12] O. Dogru, K. Velswamy, F. Ibrahim, Y. Wu, A. S. Sundaramoorthy, B. Huang, S. Xu, M. Nixon, and N. Bell, “Reinforcement learning approach to autonomous pid tuning,” Computers & Chemical Engineering, vol. 161, p. 107760, 2022.   
[13] K. Nomoto, K. Taguchi, K. Honda, and S. Hirano, “On the steering qualities of ships,” Journal of Zosen Kiokai, vol. 1956, no. 99, pp. 75– 82, 1956.   
[14] S. Fujimoto, H. Hoof, and D. Meger, “Addressing function approximation error in actor-critic methods,” in International conference on machine learning. PMLR, 2018, pp. 1587–1596.   
[15] E. I. Sarda, H. Qu, I. R. Bertaska, and K. D. von Ellenrieder, “Stationkeeping control of an unmanned surface vehicle exposed to current and wind disturbances,” Ocean Engineering, vol. 127, pp. 305–324, 2016.
# Adaptive Control Scheme for USV Trajectory Tracking Under Complex Environmental Disturbances via Deep Reinforcement Learning

Yuan Zhou , Senior Member, IEEE, Chongwei Gong , and Keran Chen

Abstract—Unmanned surface vehicles (USVs) have demonstrated impressive practical value and potential in marine Internet of Things (MIoT) system. Although trajectory-tracking control is among the most common practical technology of USVs, various limitations remain unaddressed. Existing studies have employed simple mathematical models to simulate marine environment without utilizing actual data, resulting in a lack of environmental authenticity. Moreover, a complex marine environment increases the need for robustness and adaptability of the control policy. To overcome these limitations, this study proposes a deep reinforcement learning (DRL)-based policy for USV trajectory-tracking control, which can effectively adapt to complex environmental disturbances. First, we use actual marine data, including ocean currents and winds, to construct a time-varying multielement marine environment model. Next, an effective Markov decision processes (MDPs) formulation integrating the Line of sight (LOS) guidance law is elaborately proposed, in which the composite reward function and state transition function are used to avoid ineffective exploration and achieve better convergence ability. Furthermore, an USV trajectorytracking controller based on hybrid priority twin-delayed deep deterministic policy gradient (TD3) agent is designed; specifically, a hybrid priority experience replay (HPER) mechanism is developed and integrated within the TD3. It evaluates the significance of an experience by weighing the temporal-difference (TD) error and reward value, thus enabling the USV agent to explore optimal control policies and further accelerate the network convergence. Experimental results show that our method achieves better trajectory-tracking performance than mainstream DRL-based and model-based control approaches, and adapts to different reference trajectories and different intensities of environmental disturbances with high tracking accuracy.

Index Terms—Deep reinforcement learning (DRL), marine environment, trajectory-tracking control, unmanned surface vehicles (USVs).

# I. INTRODUCTION

HE RAPID development of the intelligent vehicle technology [1] and continuous exploitation of marine resources [2] has led to increasing demand for intelligent and autonomous marine equipment. Unmanned surface vehicles (USVs) are widely used in various fields, such as resource exploration [3], marine environment monitoring [4], as well as emergency search and rescue [5], [6]. The immense scientific and military significance of USVs makes them indispensable in marine Internet of Things (MIoT) system [7], [8]. Although several studies have been conducted on USVs [9], [10], [11], high-precision trajectory-tracking control in complex and dynamic marine environments remains a crucial challenge.

The main function of trajectory-tracking control is to generate motion control commands that enable the USV to track the reference trajectory with minimal dynamic errors. Trajectorytracking control mainly comprises two aspects: 1) environment modeling and 2) the trajectory-tracking algorithm. Accurate environmental modeling is essential for trajectory-tracking problems. Unlike unmanned ground vehicles (UGVs) [12] and autonomous underwater vehicles (AUVs) [13], USVs are subject to environmental disturbances, such as ocean currents and winds during voyages, which may cause the USV to deviate from the reference trajectory, resulting in enormous tracking errors. However, earlier studies [14], [15], [16] have ignored the effects of environmental disturbances on the USV motion; thus, their environment models have low practical value. Some recent studies have incorporated environmental disturbances into USV trajectory-tracking control. However, only simple mathematical function models [17] or uniform vector fields [18], which differ significantly from real-world marine environments, have been used for simulations, leading to challenges in accurately describing the environmental disturbances. Additionally, some researchers [19] have constructed static marine environments, ignoring their dynamic changes. With the advancement of marine meteorological data acquisition methods and forecasting techniques based on large-scale meteorological models [20], actual marine observation and prediction data have been applied in many fields. Therefore, it is essential to establish a realistic and accurate marine environment model based on actual marine data for USV trajectory-tracking control.

Over the past few decades, various studies have been conducted to solve trajectory-tracking problems. Generally, trajectory-tracking algorithm uses a cascade control structure [21] consisting of a guidance law and a controller. The Line of Sight (LOS) guidance law is often used to determine the desired heading angle of the controller. The controller outputs commands that directly drive the USV propulsion system to accurately track the reference trajectory. Traditional control methods, such as sliding mode control (SMC) [22], model predictive control (MPC) [23], and linear active disturbance rejection control (LADRC) [24], have been extensively employed for USV trajectory-tracking control. However, these model-based controllers are essentially built based on mathematical estimation analysis, which leads to high computational complexity and poor portability. Furthermore, most methods ignore the dynamic disturbances in the real-world environments, which appear during the operation of the unmanned system and are independent of the system model, such as ocean currents and winds. In practical application, dynamic disturbances will bring model uncertainty [25], which makes it difficult to accurately estimate the USV dynamics model in the real environment. Intelligent trajectory-tracking controllers have been proposed to overcome the issues associated with traditional controllers, including fuzzy logic control [26] and neural-network-based control [27]. However, these intelligent controllers face challenges, such as excessive reliance on expert experience [28], weak adaptability [29] to dynamically changing environments, and long inferencing times [30]. In contrast, trajectory-tracking control has stricter requirements for model adaptability and real-time model inferencing ability under complex environmental disturbances.

With the development of deep learning and reinforcement learning techniques, deep reinforcement learning (DRL) offers the possibility of fulfilling these requirements. DRL is a model-free control method that can represent and control extremely complex systems without requiring precise system dynamics models or prior knowledge. In particular, the DRL agent learns the optimal control policy in a dynamically changing and complex environment through trial-and-errorbased interactions with the environment. DeepMind proposed the deep $Q$ -network (DQN) [31], which uses neural networks to approximate the state-action value function (also called the $Q$ -value function) to achieve learning and optimization of action policies in complex environments. The DQN algorithm can be used only in a discrete action space, whereas most USV control systems process continuous control commands. To address this challenge, researchers have proposed a deep deterministic policy gradient (DDPG) [32] algorithm, which uses an actor–critic structure to optimize the action policy. Unfortunately, this method overestimates the $Q$ -value, which may lead to unstable policy updates. Then, a twin-delayed DDPG algorithm called TD3 was proposed in [33], to overcome the problems of overestimation and high model variance in the conventional DRL algorithm.

Moreover, all the above DRL methods are based on the off-policy update process. Specifically, the agent interacts with the environment to collect experiences, stores them in the replay buffer, and uses the experience replay technique to randomly sample minibatch experience samples from the experience buffer for network training and updating. However, in large-scale complex marine environments, USV trajectorytracking control faces the challenge of a diverse variety of experiences but limited number of experience samples. Random experience replay makes it difficult to efficiently select and utilize the limited experience samples, leading to slow convergence of the model. To address this issue, prioritized experience replay (PER) was proposed in [34] to improve the sampling efficiency. Nevertheless, the PER that solely considers the TD error may result in a sampling bias because the importance of the TD error to the actor is onesided. This challenge motivated us to design a composite set of priorities for sampling experiences, aiming to stabilize and accelerate the learning process. In summary, the existing DRL methods for USV trajectory-tracking control under complex environmental disturbances continue to have some challenges.

![](images/09bf8ed025b8b45cfe08881d47153fd09ca1093b0fc2059ff35a25261c65bc3c.jpg)  
Fig. 1. Framework of adaptive control scheme for USV trajectory-tracking under complex environmental disturbances based on hybrid priority DRL.

In response to the above challenges, we propose an USV trajectory-tracking control scheme that adapts to complex environmental disturbances based on DRL (ACED-DRL), which achieves accurate and reliable trajectory tracking in dynamic and complex marine environments. Experimental studies demonstrated the effectiveness of this scheme. The USV trajectory-tracking control framework based on hybrid priority DRL is shown in Fig. 1. First, we introduced real marine data from the South China Sea to construct a grid marine environment model with dynamic ocean currents and winds. All environmental information can be obtained by sensors, including the DVL, GNSS, and IMU. Then, to overcome the effects of environmental disturbances on the USV motion, we treat USV trajectory-tracking problem as the Markov decision processes (MDPs) with continuous states and continuous actions. A novel composite reward function and reasonable state transition function are elaborately designed. Finally, we propose an USV trajectory-tracking controller based on a hybrid priority TD3 agent, which enables the USV to achieve accurate and efficient tracking performance for the reference trajectory under complex environmental disturbances. The TD3 framework with a dual-critic structure and policy-delayed update effectively avoids overestimation of the $Q$ -value and improves the stability. Above all, the hybrid priority experience replay (HPER) mechanism solves the problem of an insufficient reuse rate of important experiences and accelerates the learning process.

The main contributions of this study can be summarized as follows.

1) This study is the first to apply actual marine data from the South China Sea to environmental modeling and construct a time-varying multielement marine environment model for USV trajectory-tracking control, which improves the authenticity and reliability of the results. Specifically, the use of real data compensates for the shortcomings of the existing studies and improves the practical value of the approach.

2) Based on the characteristics of the USV motion in complex maritime environments, an effective MDPs formulation integrating the LOS guidance law is proposed. Particularly, the novel composite reward function and state transition function are proposed, which can effectively avoid invalid exploration and local optima caused by sparse rewards, ensuring the optimal policy for USV to achieve accurate and reliable tracking performance under complex environmental disturbances.

3) The HPER mechanism, which combines the sampling criterion of the TD error and reward value, is designed to provide more significant and informative experiences for neural network training. This technique significantly improves the sampling efficiency and convergence rate of TD3 when compared with those of the random sampling and PER mechanisms.

The remainder of this article is structured as follows. In Section II, we discuss the related studies. The details of the trajectory-tracking control scheme based on the DRL method are described in Section III. In Section IV, a trajectory-tracking controller based on hybrid priority TD3 is introduced. Next, we describe a series of simulation experiments and analyze the experimental results in Section V. Finally, we summarize the article and discuss the future direction for research in Section VI.

# II. RELATED WORK

# A. Development of Marine Environment Model

An environmental model is used to abstractly represent and describe various environmental elements. A well-designed environmental model can provide a realistic and accurate description of the environment and improve the accuracy and efficiency of trajectory-tracking algorithms.

Unlike in common application scenarios, the presence of environmental disturbances poses greater challenges in USV trajectory-tracking control. Early studies [14], [15], [16] did not consider the environmental disturbances in actual marine environments. Wang et al. [18] and Yao et al. [19] introduced ocean current disturbances into marine environment modeling. Zheng et al. [35] established a marine environment model that combined ocean currents and winds; however, these were uniform vector fields that did not vary in time and space. Meng et al. [36] used mathematical models to generate multiple nonuniform gyres. Gu et al. [37] introduced ocean currents, winds, and waves into an environmental model and constructed nonuniform environmental disturbances. However, they used only simple sine–cosine mathematical functions to express the environmental disturbances, which lacked data authenticity. In fact, there are severe meteorological conditions, such as severe eddies and sudden winds in the real ocean environment. Simple mathematical function models are difficult to accurately simulate the dynamic changes of different ocean elements. To study the USV motion control under harsh environmental conditions, Paravisi et al. [38] proposed a simulator for disaster scenarios, a bridge inspection scenario with fast water currents and winds. Mwaffo et al. [39] presented a unique solution, which a relevant stochastic process model based on real navigation data is proposed to simulate real-world disturbances, including waves, wind gusts, and ocean currents. To address the limitations of the existing work, we constructed a realistic and accurate timevarying multielement marine environment model based on actual data to research USV trajectory-tracking control under complex environmental disturbances, which is more valuable for practical applications.

# B. Trajectory-Tracking Algorithm

Several scholars have studied and proposed various algorithms for USV trajectory-tracking control. Wu et al. [40] proposed an event-triggered LOS guidance law and the anti-disturbance control law to improve the stability of a trajectory-tracking system. Shen et al. [41] proposed a Lyapunov-based MPC framework that utilizes online optimization to improve the trajectory-tracking performance. Fossen et al. [42] proposed a five-state extended kalman filter to achieve path-following control systems onboard the USV measurements for efficient estimation of course over ground (COG), speed over ground (SOG), and course rate. As trajectory-tracking control gradually developed intelligent capabilities, an adaptive NN controller was designed in [43], to deal with system constraints and unknown disturbances in dynamics. Zheng et al. [44] proposed a hybrid physical MPC method, which uses a deep neural network to approximate the nonlinear dynamics model of an USV and alleviate the modeling errors caused by uncertain fluid dynamics or environmental disturbances.

Subsequently, DRL was applied to trajectory-tracking control owing to its significant achievements in several fields. Zhao et al. [45] proposed a smoothly convergent DRL method based on DQN to reduce the computational complexity. Wang et al. [46] proposed a trajectory-tracking control policy based on a simplified DDPG (S-DDPG) algorithm that accelerates the convergence of the model. However, both suffer from an overestimation of the $Q$ -value, leading to poor model stability. Wang et al. [47] introduced a dualcritic design and integral compensation technique into the traditional DDPG algorithm for trajectory-tracking control, which effectively reduced the steady-state error of the control system. The MPQ-DPG method was proposed in [48], to reduce the overestimation problem of the $Q$ -value; however, it had the drawback of requiring a greater number of model parameters. He et al. [49] designed an asynchronous multithreaded proximal policy-optimized trajectory-tracking algorithm to convert the expensive online computation process into an offline training process, which improved the efficiency of model training. Fan et al. [50] developed an enhanced TD3 method for path-following control of AUVs; however, the design of the marine environment used in the experiment was relatively simple. Overall, DRL-based trajectory-tracking control algorithms do not require complex system models and can adapt to complex environmental disturbances, thus providing higher tracking accuracy and stability than the traditional trajectory-tracking control methods.

Owing to the powerful learning ability and high performance of the DRL-based method, this article utilized it for trajectory-tracking control. A controller was designed based on hybrid priority TD3, and targeted improvements and optimizations were applied to enhance its robustness and adaptability to the complexity of marine environmental disturbances.

![](images/066b8f3399487c281cea78b56e67cce36120f694dff73896ca7c3b09f084173f.jpg)  
Fig. 2. Evolution of the environment with time. (a) Three-time snapshots of ocean currents are shown as arrows overlaid on a color plot of the intensity. (b) Three-time snapshots of the winds are shown as arrows overlaid on a color plot of the intensity.

# III. TRAJECTORY-TRACKING CONTROL SCHEME BASED ON DRL

In this study, we applied DRL to address the USV trajectory-tracking problem. We present the specific design of the marine environment model and the MDPs modeling in Sections III-A and III-B, respectively.

# A. Marine Environment Model

It is important to study USV trajectory-tracking control under complex and dynamically changing environmental disturbances. To address the poor practicality of existing research, we utilized actual marine data, such as ocean currents and winds, and constructed a time-varying multielement marine environment model. The use of actual data brings the simulation environment closer to an actual marine environment, thus effectively improving the reliability and practical applicability of the trajectory-tracking algorithm.

Considering that the South China Sea is not only rich in resources but is also an important maritime transportation hub, we selected a part of the South China Sea $1 1 3 . 5 ^ { \circ } \mathrm { E } \mathrm { - } 1 1 5 . 5 ^ { \circ } \mathrm { E } .$ , $1 7 . 2 5 ^ { \circ } \mathrm { N } \mathrm { - } 1 9 . 2 5 ^ { \circ } \mathrm { N } )$ as the research object. The region was then divided into $1 2 0 ~ \times ~ 1 2 0$ grids using the grid method. To ensure comprehensive and actual environmental data, we utilized the meteorological data from the European Centre for Medium-Range Weather Forecasts (ECMWF) and satellite oceanographic data from the Copernicus Marine Environment Monitoring Service (CMEMS). When constructing the environment in this article, we processed the environment data with spatiotemporal scale scaling method. The dateset has a temporal resolution of $1 0 \mathrm { ~ s ~ }$ and a spatial resolution of $1 \textrm { m }$ . This high-resolution data helps to model ocean conditions more accurately, especially in the expression of small-scale phenomena.

The grid space used for constructing marine environment model can adequately reflect real-world conditions. Ocean currents and winds are relatively stable over certain time and spatial scales, which means that they do not change drastically over short time scales and in small areas. This stability allows the grid model to estimate ocean conditions in unobserved areas by interpolation and extrapolation methods. Subsequently, the marine data, including ocean currents and winds, were interpolated into grids using the inverse distanceweighted method. The environmental disturbances at a certain position and time for the USV are represented as

$$
I ( t ) = ( u _ { c } ( t ) , \nu _ { c } ( t ) , u _ { w } ( t ) , \nu _ { w } ( t ) ) .
$$

Specifically, $\boldsymbol { u } _ { c } ( t )$ and $\nu _ { c } ( t )$ represent the longitudinal and latitudinal velocities of the ocean currents, respectively. $u _ { w } ( t )$ and $\nu _ { w } ( t )$ represent the longitudinal and latitudinal wind velocities, respectively. Furthermore, we introduced a time factor into the environmental model, which describes the change in the marine environmental disturbances by setting up a time window. Fig. 2 depicts the visualizations of the ocean currents and winds at different times, where the black arrows in each grid indicate the corresponding environmental disturbances.

![](images/7f3a5f6961382b221001bfcf3a766637141fbf346cfa5dcadfdb6811751d7074.jpg)  
Fig. 3. Geometry of trajectory-tracking.

The orientations of the arrows represent the direction of the environmental disturbances, whereas the length of the arrows and depth of the background color indicate their intensity.

# B. MDPs Modeling

Based on the marine environment model, we modeled the trajectory-tracking problem as an MDPs formulation integrating the LOS guidance law, which comprised the construction of the state space, action space, state transition function, and reward function.

1) State and Action Space: The state vector $s _ { t }$ represents the environmental information perceived by the USV agent, which consists of the motion parameter information $s _ { \mathrm { U S V } }$ environment information $s _ { e }$ , and LOS guidance information $s _ { \mathrm { L O S } }$ . It is denoted as follows:

$$
s _ { t } = \{ s _ { \mathrm { U S V } } , s _ { e } , s _ { \mathrm { L O S } } \} .
$$

The motion parameter information is expressed as $s _ { \mathrm { U S V } } ~ =$ $\{ ( x , y ) , U , \psi \}$ , where $( x , y )$ is the current position, $U$ is the current velocity of the USV, and $\psi$ is the current heading angle. The environmental information describes the velocities of the ocean currents and winds in a marine environment, denoted as $s _ { e } ~ = ~ I ~ = ~ ( u _ { w } , \nu _ { w } , u _ { c } , \nu _ { c } )$ . The LOS guidance information can be described as $s _ { \mathrm { L O S } } = ( \psi _ { d } , \beta , x _ { e } , y _ { e } , \psi _ { e } )$ .

To narrow the tracking error between the USV and reference trajectory, we employed the LOS guidance law to calculate the desired heading angle and tracking errors in the horizontal plane. As illustrated in Fig. 3, the desired heading angle can be expressed as

the heading angle by controlling the rudder direction and simultaneously controlled the propeller thrust to regulate the velocity of the USV. The action space is a 2-D continuous space, denoted as

$$
a _ { t } = ( U ( t ) , \varphi ( t ) )
$$

where $U ( t )$ denotes the velocity of the USV and $\varphi ( t ) \in$ $[ - ( \pi / 6 ) , ( \pi / 6 ) ]$ represents the change in the heading angle.

It is worth noting that we apply zero mean standardization to scale the initial state value to a value with mean 0 and variance 1, ensuring that the states input to the model network have a unified scale. This normalization method enhances the convergence and stability of the algorithm.

2) State Transition Function: We modeled the motion process of the USV based on its driving forces and environmental disturbances during actual voyages. For a given tracking trajectory, the current heading angle of the USV is denoted as $\psi$ and its position as $( x , y )$ . The USV selects the actions based on its action policy to change the velocity and heading angle under the influence of environmental disturbances. Subsequently, the actual velocity and heading angle of the USV after executing the action $a _ { t }$ can be represented as

$$
\begin{array} { r } { \psi ^ { \prime } = \psi + \varphi ( t ) \qquad } \\ { u ( t ) = U ( t ) \cos \psi ^ { \prime } + u _ { c } ( t ) + u _ { w } ( t ) } \\ { \nu ( t ) = U ( t ) \sin \psi ^ { \prime } + \nu _ { c } ( t ) + \nu _ { w } ( t ) } \end{array}
$$

where $u ( t )$ and $\nu ( t )$ represent the actual lateral and longitudinal velocities, respectively, of the USV in an earth-fixed frame. $\psi ^ { \prime }$ represents the current heading angle of the USV after executing $\varphi ( t )$ , typically defined within the range of $( - \pi , \pi ]$ . Accordingly, the change in the position of the USV is expressed as

$$
\begin{array} { r } { \left[ x ^ { \prime } \right] = \left[ x \right] + \Delta _ { t } \left[ u ( t ) \right] } \\ { \left[ y ^ { \prime } \right] } \end{array}
$$

where $\Delta _ { t }$ is the decision time interval. In addition, because the spatial position coordinates of the USV are continuous, the values of the environmental disturbances in the marine environment model are discrete. Therefore, the values of the environmental disturbances at different locations can be obtained by distance-weighted interpolation from the adjacent grid points $I _ { i } ( t ) = ( u _ { c _ { i } } ( t ) , \nu _ { c _ { i } } ( t ) , u _ { w _ { i } } ( t ) , \nu _ { w _ { i } } ( t ) ) , i = 1 , \dots , 4 .$ . The current environmental disturbance $I ( t )$ is calculated as

$$
\psi _ { d } = \psi _ { k } - \arctan \Bigl ( \frac { y _ { e } } { \Delta } \Bigr ) - \beta
$$

where $\psi _ { k }$ is the slope of the reference trajectory, $\Delta$ is the lookahead distance, and $\beta$ is the side-slip angle. The trajectorytracking errors include the along-track error $x _ { e }$ , cross-track error $y _ { e }$ , and heading-angle error $\psi _ { e }$ . For an USV located at $( x , y )$ and a given parameterized trajectory $P _ { k } ( t )$ , the tracking errors can be calculated as

$$
\begin{array} { l } { { x _ { e } = ( x - x _ { k } ( t ) ) \cos \psi _ { k } ( t ) + ( y - y _ { k } ( t ) ) \sin \psi _ { k } ( t ) } } \\ { { y _ { e } = - ( x - x _ { k } ( t ) ) \sin \psi _ { k } ( t ) + ( y - y _ { k } ( t ) ) \cos \psi _ { k } ( t ) } } \\ { { \psi _ { e } = \psi - \psi _ { d } . } } \end{array}
$$

Furthermore, considering that USVs are mainly controlled using a rudder or propeller for vector thrust, we adjusted

$$
I ( t ) = \sum _ { i = 1 } ^ { 4 } I _ { i } ( t ) \| P _ { i } - P \| _ { 2 } / \sum _ { i = 1 } ^ { 4 } \| P _ { i } - P \| _ { 2 } .
$$

3) Reward Function Design: The reward function defines the reward signals obtained by the USV in different states and actions, which is used to guide the learning and decisionmaking processes of the agent. In USV trajectory-tracking control, the complexity and uncertainty of the marine environment can lead to sparse rewards, making it challenging for agents to obtain sufficient feedback and learn effective policies. Therefore, based on the motion characteristics of the USV in complex marine environments, we designed a composite reward function that can adapt to environmental disturbances. This reward function can guide the USV to overcome the environmental disturbances and track the reference trajectory accurately. It consists of the following components.

![](images/209a4190079d06ccd4a584cbc17d0a221901761e21b02fe67b724b826a42c7cb.jpg)  
Fig. 4. Structure of trajectory-tracking controller based on hybrid priority TD3.

The tracking error reward $r _ { E }$ calculates the penalty for deviating from the reference trajectory based on the tracking errors. It is calculated as

$$
r _ { E } = - ( K _ { 1 } | x _ { e } | ) + K _ { 2 } | y _ { e } | + K _ { 3 } | \psi _ { e } | )
$$

where $K _ { 1 } – K _ { 3 }$ are the proportional parameters assigned to penalize different error items. When the USV deviates from the reference trajectory, it incurs a significant penalty. The tracking error reward can guide the USV to reduce the tracking errors and accurately track the reference trajectory.

The heading-change reward $r _ { C }$ is used to limit the range of the change in the heading angle of the USV such that the USV is within a reasonable range in each action taken to realize a smooth transition of the heading-angle change. It is expressed as

$$
r _ { C } = - \big | \psi ^ { \prime } - \psi \big | .
$$

This setting not only conforms to the constraints related to the dynamics of the USV but also improves the trajectory-tracking accuracy.

The terminal reward $r _ { T }$ is used to encourage the USV to complete the tracking task for a given trajectory. It is defined as

$$
r _ { T } = \left\{ \begin{array} { l l } { 6 0 0 , } & { \mathrm { i f ~ s u c c e s s } } \\ { - 2 0 0 0 , \mathrm { i f ~ f a i l u r e . } } \end{array} \right.
$$

The core of DRL is goal-directed learning. When the USV successfully completes the tracking task, it receives a significant reward. However, if the USV fails to track within a specified number of steps or deviates from the tracking area, it will incur a huge penalty. In addition, larger rewards can accelerate the learning process. When the agent receives a large reward, the relevant experience is given higher priority, which helps the agent learn the excellent policy more quickly.

In addition, to avoid a deadlock during training, caused by the USV remaining stationary to avoid incurring the penalty, the step reward $r _ { S } = - t _ { \mathrm { s t e p } }$ is introduced to motivate the USV to complete the task as soon as possible within a small number of steps $t _ { \mathrm { s t e p } }$ .

Finally, the composite reward function for USV trajectorytracking control can be expressed as

$$
r = \lambda _ { 1 } r _ { E } + \lambda _ { 2 } r _ { C } + \lambda _ { 3 } r _ { S } + r _ { T }
$$

where $\lambda _ { i }$ corresponds to the reward-weighting coefficients of different reward terms. Specifically, $\lambda _ { 1 } ~ = ~ 0 . 9$ , $\lambda _ { 2 } ~ = ~ 0 . 5$ , and $\lambda _ { 3 } ~ = ~ 0 . 8$ . The parameters are based on theoretical basis [31], [51] and practical task requirements. Under the guidance of this composite reward, the USV can overcome environmental disturbances and achieve an accurate and stable tracking of the reference trajectory.

# IV. TRAJECTORY-TRACKING CONTROLLER BASED ON HYBRID PRIORITY TD3

Based on the DRL framework described in Section III, we designed a hybrid priority TD3 algorithm for USV trajectory-tracking control. The main structure and data flow are illustrated in Fig. 4. This figure shows the components: a dual-critic network structure, policy-delayed updates, targetpolicy smoothing regularization, and HPER. Most importantly, the HPER is designed to enhance the sampling efficiency and convergence rate. It employs the TD error and reward value to evaluate the significance of each experience, and preferentially samples the experiences based on the important sampling weights. These components are described in detail in Sections IV-A and IV-B.

# A. TD3 Framework

To address the overestimation of the $Q$ -value and instability of the model in traditional DRL algorithms, we introduced the TD3 framework based on an actor–critic structure for USV trajectory-tracking control. The specific advantages of this framework are as follows.

1) Dual-Critic Network Structure: To address the overestimation of the $Q$ -value, TD3 uses a network structure with two critic networks $Q _ { 1 } ( s _ { t } , a _ { t } | \mathbf { \theta } \theta ^ { \omega _ { 1 } } )$ and $Q _ { 2 } ( s _ { t } , a _ { t } ~ \vert ~ \theta ^ { \omega _ { 2 } } )$ , which correspond to their target networks $Q _ { 1 } ^ { \prime } ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { 1 } ^ { \prime } } )$ and $Q _ { 2 } ^ { \prime } ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { 2 } ^ { \prime } } )$ , respectively. Therefore, the $Q$ -values for the next state $s _ { t + 1 }$ estimated by the two target critic networks can be represented as

$$
\left\{ \begin{array} { l l } { Q _ { 1 } ^ { \prime } \Big ( s _ { t + 1 } , a _ { t + 1 } ^ { \prime } \mid \theta ^ { \omega _ { 1 } ^ { \prime } } \Big ) = Q _ { 1 } ^ { \prime } \Big ( s _ { t + 1 } , \pi ^ { \prime } \Big ( s _ { t + 1 } \mid \theta ^ { \mu ^ { \prime } } \Big ) \mid \theta ^ { \omega _ { 1 } ^ { \prime } } \Big ) } \\ { Q _ { 2 } ^ { \prime } \Big ( s _ { t + 1 } , a _ { t + 1 } ^ { \prime } \mid \theta ^ { \omega _ { 2 } ^ { \prime } } \Big ) = Q _ { 2 } ^ { \prime } \Big ( s _ { t + 1 } , \pi ^ { \prime } \Big ( s _ { t + 1 } \mid \theta ^ { \mu ^ { \prime } } \Big ) \mid \theta ^ { \omega _ { 2 } ^ { \prime } } \Big ) . } \end{array} \right.
$$

A smaller value was selected for updating the target $Q$ -value to estimate it more accurately and alleviate the effects of successive overestimations. It can be calculated as follows:

$$
y _ { t } = r ( s _ { t } , a _ { t } ) + \gamma \operatorname* { m i n } _ { 1 , 2 } Q _ { i } ^ { \prime } \Big ( s _ { t + 1 } , a _ { t + 1 } \ | \ \theta ^ { \omega _ { i } ^ { \prime } } \Big ) .
$$

The loss function is defined as

$$
L \bigl ( \theta ^ { \omega _ { i } } \bigr ) = \frac { 1 } { N } \sum _ { t = 1 } ^ { N } \bigl ( y _ { t } - Q _ { i } \bigl ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { i } } \bigr ) \bigr ) ^ { 2 } .
$$

The parameter $\theta ^ { \omega _ { i } }$ of the critic networks is updated by minimizing the loss function and gradient descent

$$
\begin{array} { c } { { \displaystyle \nabla _ { \theta ^ { \omega _ { i } } } L \big ( \theta ^ { \omega _ { i } } \big ) = \frac { 1 } { N } \sum _ { t = 1 } ^ { N } \big ( y _ { t } - { \cal Q } _ { i } \big ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { i } } \big ) \big ) } } \\ { { \cdot \nabla _ { \theta ^ { \omega _ { i } } } { \cal Q } _ { i } \big ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { i } } \big ) } } \\ { { \theta ^ { \omega _ { i } }  \theta ^ { \omega _ { i } } - \alpha _ { 1 } \nabla _ { \theta ^ { \omega _ { i } } } L \big ( \theta ^ { \omega _ { i } } \big ) } } \end{array}
$$

where $\alpha _ { 1 }$ is the learning rate of the critic networks. $\nabla _ { \theta ^ { \omega _ { i } } } L ( \theta ^ { \omega _ { i } } )$ is the gradient of the loss function in terms of $\theta ^ { \omega _ { i } }$ , and $\nabla _ { \theta ^ { \omega _ { i } } } Q _ { i } ( s _ { t } , a _ { t } \ | \ \theta ^ { \omega _ { i } } )$ is the gradient of the $Q$ -value in terms of $\theta ^ { \omega _ { i } }$ .

2) Policy-Delayed Updates: To improve the stability of the model, the policy network (actor network) is designed to be updated at a lower frequency than that of the critic networks. The number of delayed update steps of the actor network is $d$ when compared with that of the critic networks, and the parameter $\theta ^ { \mu }$ is updated to maximize the expectation of the reward so as to update $\theta ^ { \mu }$ in the direction of raising the $Q$ -value by using gradient ascent

$$
\begin{array} { c } { { \nabla _ { \theta ^ { \mu } } J \big ( \theta ^ { \mu } \big ) ~ \approx ~ \displaystyle \frac { 1 } { N } \sum _ { t = 1 } ^ { N } \nabla _ { \theta ^ { \mu } } \pi \big ( s _ { t } ~ | ~ \theta ^ { \mu } \big ) \cdot \nabla _ { \theta ^ { \omega } } Q \big ( s _ { t } , a _ { t } ~ | ~ \theta ^ { \omega } \big ) } } \\ { { \theta ^ { \mu } \gets \theta ^ { \mu } + \alpha _ { 2 } \nabla _ { \theta ^ { \mu } } J \big ( \theta ^ { \mu } \big ) } } \end{array}
$$

where $\alpha _ { 2 }$ is the learning rate of the actor network. $\nabla _ { \theta ^ { \mu } } J ( \theta ^ { \mu } )$ is the gradient of the target function $J ( \theta ^ { \mu } )$ in terms of $\theta ^ { \mu }$ . $\nabla _ { \theta ^ { \mu } } \pi ( s _ { t } \mid \theta ^ { \mu } )$ is the gradient of the policy $\pi ( s _ { t } \mid \theta ^ { \mu } )$ in terms of $\theta ^ { \mu }$ .

Furthermore, the parameters $\theta ^ { \omega _ { i } ^ { \prime } }$ and $\theta ^ { \mu ^ { \prime } }$ of the target networks are updated through the soft update mechanism, which can be expressed as follows:

$$
\begin{array} { r } { { \theta ^ { \omega _ { i } ^ { \prime } }  \varepsilon \theta ^ { \omega _ { i } } + ( 1 - \varepsilon ) \theta ^ { \omega _ { i } ^ { \prime } } } } \\ { { \theta ^ { \mu ^ { \prime } }  \varepsilon \theta ^ { \mu } + ( 1 - \varepsilon ) \theta ^ { \mu ^ { \prime } } . } } \end{array}
$$

3) Target-Policy Smoothing Regularization: Deterministic policy methods can suffer from unstable training. Therefore, we propose a regularization method to smooth the target policy by adding clipped Gaussian noise to the output actions of the target actor network to constrain the actions within a reasonable range. The formula is denoted as

$$
a _ { t + 1 } ( s _ { t + 1 } ) = \pi ^ { \prime } { \biggl ( } s _ { t + 1 } \mid \theta ^ { \mu ^ { \prime } } { \biggr ) } + \xi
$$

where $\xi \sim \operatorname { c l i p } ( \mathcal { N } ( 0 , \sigma ^ { 2 } ) , - m , m )$ is the noise, $\sigma$ is the noise standard deviation, $\mathcal { N }$ is the standard normal distribution, and $m$ is the noise bound realized through the clip(·) function. This improvement allows the policy to be updated smoothly, reducing the risk of overfitting, and improves the robustness and exploration capability of the algorithm.

# B. Hybrid Priority Experience Replay

Experience replay is widely used in off-policy DRL algorithms. Traditional experience replays randomly sample the minibatch experiences from the replay buffer with equal probability. However, different experiences have different effects on the training model: some experiences are of higher value and can have a significant impact on training, while others cannot. Therefore, this mechanism has a low training efficiency. To address this, the PER samples the experiences based on their TD error, but the importance value of each experience cannot be well demonstrated. In USV trajectorytracking control, important experiences enable the USV to track the trajectory with a smaller tracking error, whereas unimportant experiences prevent the USV from learning useful information, leading to poor performance. To improve the training efficiency and convergence speed, an HPER mechanism considering a twofactor priority weight is proposed, which considers the effects of both the TD error and reward value on the importance of the experience during sampling.

1) Sampling Criterion: The TD error reflects the difference between the current critic and target networks. The larger the absolute value of the TD error, the greater is the effect of the experience on the network correction. Moreover, the experience with a larger TD error may indicate that the agent is less familiar with the current state and therefore exhibits poorer performance. To accelerate the convergence speed and improve the utilization of important experiences, it is necessary to assign higher importance sampling weights to experiences with larger TD error during the sampling. The TD error weight $\delta _ { t }$ can be calculated as

$$
\delta _ { t } = r ( s _ { t } , a _ { t } ) + \gamma Q ^ { \prime } \Big ( s _ { t + 1 } , a _ { t + 1 } \mid \theta ^ { \omega ^ { \prime } } \Big ) - Q \big ( s _ { t } , a _ { t } \mid \theta ^ { \omega } \Big ) .
$$

In addition, the agent receives rewards by interacting with the environment during training. The value of the reward can directly reflect the quality of the action taken. The high reward value $r _ { t }$ of the experience indicates that the action $a _ { t }$ performed in the state $s _ { t }$ is excellent. Therefore, assigning larger sampling weights to experiences with higher reward values is important in encouraging an agent to learn an excellent policy. To ensure that the sampling probabilities are non-negative and follow a probability distribution, an experience with a higher reward value has a higher selection probability. The weight based on the reward value can be expressed as follows:

$$
\mathcal { R } _ { t } = \log ( | r _ { t } | + 1 ) + 1 .
$$

To avoid bias caused by large reward values, the $\log ( )$ function is used to constrain the reward value and transform it to a new scale. Therefore, the importance of the sampling priority based on the TD error and reward value can be expressed as

$$
w _ { t } = | \delta _ { t } | \times \mathcal { R } _ { t } + \epsilon
$$

where $\epsilon$ is a small positive real number to ensure that the experiences retain a chance to be selected even with a small priority.

2) Sampling Probability: The replay buffer uses a sum-tree structure [34] to store and manage the priorities of experiences. However, this greedy priority sampling focuses on a small subset of experiences: lower priority experiences cannot be sampled long after the first time they are sampled, while initial experiences with higher priority are sampled frequently. The lack of sample diversity makes network training sensitive to noise spikes and prone to overfitting. To overcome these problems, we design an experience selection function as shown in (30), which coordinates random and greedy priority sampling and ensures that low-priority experiences are replayed with nonzero probability. The probability $p ( j )$ of the experience $j$ is denoted as

$$
p ( j ) = \frac { w _ { j } ^ { \rho } } { \sum _ { k } w _ { k } ^ { \rho } }
$$

where $\rho \in [ 0 , 1 ]$ is the prioritization control coefficient and $w _ { j } ^ { \rho }$ is the weight coefficient of the experience $j$ . Specifically, when $\rho ~ = ~ 0$ , it will sample uniformly; when $\rho ~ = ~ 1$ , it will sample greedily. In the early stages of training, uniform sampling is expected to facilitate learning of the agents and convergence of the network. As training progresses, $p ( j )$ can gradually and reliably compute the value of the experience replay transformation and guide the gradient descent of the network. In practice, $\rho$ is linearly annealed to 1 to ensure stable update and continuous performance improvement.

3) Importance Sampling Weights: Nonetheless, the priority experience replay changes the distribution of the sampled data, i.e., it introduces a distributional bias to the sampling. To address this problem, we introduce bias-annealed importance sampling weights and use them to correct the biased sample distribution as follows:

$$
W _ { j } = \frac { ( N * p ( j ) ) ^ { - \Omega } } { \operatorname* { m a x } ( w _ { k } ) }
$$

where $W _ { j }$ is the weight of the experience in the minibatch $N$ and $\Omega$ is a hyperparameter with $\Omega \in ( 0 , 1 )$ . It can be expressed as

$$
\Omega = \operatorname* { m i n } \Biggl ( 1 , \Omega _ { 0 } + \frac { k ( 1 - \Omega _ { 0 } ) } { \omega _ { \Omega } } \Biggr ) .
$$

The initial weight $\Omega _ { 0 } ~ = ~ 0 . 4$ , the weight increase factor $\omega _ { \Omega } = 1 0 ^ { 5 }$ , and $k$ is the sampling times. When $\Omega \ = \ 0$ , it represents full importance sampling. When considering the

priority of the experiences, the loss function of the network is redefined as

$$
L \bigl ( \theta ^ { \omega _ { i } } \bigr ) = \frac { 1 } { N } \sum _ { t = 1 } ^ { N } \bigl ( y _ { t } - \mathcal { Q } _ { i } \bigl ( s _ { t } , a _ { t } \mid \theta ^ { \omega _ { i } } \bigr ) \bigr ) ^ { 2 } W _ { j } .
$$

Through the HPER mechanism, a TD3 agent can learn and improve its trajectory-tracking policy in a more targeted manner. This not only improves the sampling efficiency of the experiences and accelerates the learning process but also improves the generalization ability and adaptability of the USV in complex marine environments. The trajectory-tracking controller based on hybrid priority TD3 is summarized in Algorithm 1.

# V. EXPERIMENTS AND RESULTS

In this section, we first introduce the setups for the simulation environment and control policy training, and then discuss the curve and polyline tracking experiments of the USV in a simulation environment. The effectiveness of ACED-DRL is demonstrated by comparing its performance against those of the general DRL algorithms DDPG, TD3, and the model-based MPC with ACED-DRL. Next, we conducted anti-disturbance experiments to evaluate the robustness and adaptability of the proposed method to different intensities of environmental disturbances. Finally, we conducted complex scenario experiments to validate the credibility and generalizability of our method.

# A. Simulation Environment Setups

To construct a simulation environment that closely resembles the actual marine environment, we downloaded actual marine data, including ocean currents and winds, for a portion of the South China Sea $1 1 3 . 5 ^ { \circ } \mathrm { E } \mathrm { - } 1 1 5 . 5 ^ { \circ } \mathrm { E }$ and $1 7 . 2 5 ^ { \circ } \mathrm { N } -$ $1 9 . 2 5 ^ { \circ } \mathrm { N } )$ from the ECMWF and CMEMS. The marine data were then interpolated into $1 2 0 ~ \times ~ 1 2 0$ grids using inverse distance-weighted interpolation. The time-varying multielement marine environment model improves the reliability and practical value of this study. The experimental platform was built on an Ubuntu 20.04 operating system with NVIDIA RTX 3090 Ti GPU and 24 GB RAM. The simulation environment and USV dynamics models were implemented in Python 3.7. Neural network models of the DRL control policy were built using PyTorch 1.12.0, and the built-in Adam optimizer was used for network training and optimization. The DRL algorithms were trained for 10 000 episodes in the simulation environment, and the control period was 1 s for the USV. All algorithms in the experiment used the same default parameters. The relevant simulation parameters and their corresponding values are listed in Table I.

To demonstrate the generality of our proposed ACED-DRL, two reference trajectories were used in the USV trajectorytracking experiments, which are represented as follows.

1) Reference Trajectory $^ { l }$ (RT1-Curve): The RT1 can be expressed by the formula

$$
y = 3 0 \sin \left( \frac { 3 } { 5 0 } x \right) + 5 0 , x \in [ 0 , 1 1 0 ] .
$$

1: Initialize:   
2: Initialize replay buffer with capacity $D$ , minibatch $N$ , max  
imum training episode $E$ , actor update delay frequency $d$   
and maximum time step $T$ .   
3: Randomly initialize parameters of the critic, actor   
networks and their target networks: $\theta ^ { \omega _ { i } } , \theta ^ { \mu } , \theta ^ { \omega _ { i } ^ { \prime } }$ , and $\theta ^ { \mu ^ { \prime } }$   
4: for episode $= 1$ to $M$ do   
5: Load USV dynamics model and reset the marine envi  
ronment model.   
6: Observe the initial state: $s _ { t } = \{ s _ { \mathrm { U S V } } , s _ { e } , s _ { \mathrm { L O S } } \}$   
7: for $t = 1$ to $T _ { \mathrm { m a x } }$ do   
8: Select action $a _ { t } = \pi ( s _ { t } \mid \theta ^ { \mu } ) + \xi$ with exploration   
noise, get the composite reward $r _ { t }$ and transit to next   
state $s _ { t + 1 }$ ;   
9: Store the experiences $( s _ { t } , a _ { t } , r _ { t } , s _ { t + 1 } )$ into replay   
buffer, calculate and update the hybrid priority.   
10: Update the TD3 agent parameters:   
11: Sample a minibatch of experiences from the replay   
buffer according to the sample probability:   
12: $j \sim p ( j ) = w _ { j } ^ { \rho } / \overline { { \sum _ { k } w _ { k } ^ { \rho } } }$   
13: Compute the importance sampling weight:   
14: $W _ { j } = ( N * p ( j ) ) ^ { - \Omega } / \operatorname* { m a x } ( w _ { k } )$   
15: Update the critic network parameters:   
16: Update target value:   
17: $\begin{array} { r } { y _ { j } ^ { ' } = r ( s _ { j } , a _ { j } ) + \gamma \operatorname* { m i n } _ { 1 , 2 } Q _ { i } ^ { \prime } \big ( s _ { j + 1 } , a _ { j + 1 } \mid \theta ^ { \omega _ { i } ^ { \prime } } \big ) } \end{array}$   
18: Compute the loss of critic networks:   
19: $\begin{array} { r } { L ( \dot { \theta ^ { \omega _ { i } } } ) = \frac { 1 } { N } \sum _ { j = 1 } ^ { N } \big ( y _ { j } - Q _ { i } \big ( s _ { j } , a _ { j } \mid \theta ^ { \omega _ { i } } \big ) \big ) ^ { 2 } W _ { j } } \end{array}$   
20: Update the parameters using gradient descent:   
21: $\theta ^ { \omega _ { i } } \gets \theta ^ { \omega _ { i } } - \alpha _ { 1 } \nabla _ { \theta ^ { \omega _ { i } } } L ( \theta ^ { \omega _ { i } } )$   
22: Update the actor network parameters:   
23: if $t$ mod $d = 0$ then   
24: Compute the policy gradient $\nabla _ { \theta ^ { \mu } } J ( \theta ^ { \mu } )$ and   
25: update the parameters using gradient ascent:   
26: $\theta ^ { \mu }  \theta ^ { \mu } + \alpha _ { 2 } \nabla _ { \theta ^ { \mu } } J ( \theta ^ { \mu } )$   
27: end if   
28: Update the target critic and actor networks:   
29: 30: $\begin{array} { l } { { \theta ^ { \omega _ { i } ^ { \prime } }  \varepsilon \theta ^ { \omega _ { i } } + ( 1 - \varepsilon ) \theta ^ { \omega _ { i } ^ { \prime } } } } \\ { { \theta ^ { \mu ^ { \prime } }  \varepsilon \theta ^ { \mu } + ( 1 - \varepsilon ) \theta ^ { \mu ^ { \prime } } } } \end{array}$   
31: if $s _ { t + 1 }$ exceeds safety limits then   
32: Break   
33: end if   
34: end for   
35: end for   
36: Save trained actor network $\pi ( s _ { t } \mid \theta ^ { \mu } )$   
37: return Outputs

Algorithm 1 Trajectory-Tracking Controller Based on Hybrid Priority TD3   
TABLE I PARAMETER SETTING   

<table><tr><td>Parameter</td><td>Value</td></tr><tr><td>Maximum training episode E</td><td>10000</td></tr><tr><td>Maximum time step T</td><td>500</td></tr><tr><td>Replay buffer capacity D Minibatch N</td><td>100000</td></tr><tr><td>Discount factor Y</td><td>128</td></tr><tr><td>Actorupdate delay frequency d</td><td>0.99 2</td></tr><tr><td>Learning rate of actor α1 Learning rate of critics α2</td><td>0.005 0.008</td></tr><tr><td>Soft update rate ε Noise standard deviation o Noise bound m</td><td>0.005 0.5</td></tr><tr><td>Prioritization control coefficient p</td><td>0.5 0.6</td></tr><tr><td>Proportional parameters Ki,K2,K3</td><td>0.5, 0.3, 0.2</td></tr><tr><td>Reward-weighting coefficients 入1,入2,入3</td><td>0.9, 0.5, 0.8</td></tr><tr><td></td><td></td></tr><tr><td>Initial correction degree weight Ω0</td><td>0.4</td></tr><tr><td>Weight increase factor ωΩ</td><td></td></tr><tr><td>Lookahead distance △</td><td>100000 0.3m</td></tr></table>

# B. Control Policy Training Setups

The training of the trajectory-tracking policy follows Algorithm 1. In each episode, we initialized the starting position $( x _ { 0 } , y _ { 0 } )$ at (3, 50) and (10, 30) for RT1 and RT2, respectively. The initial heading angle was randomly chosen from $[ \pi / 2 , 3 \pi / 4 ]$ , and the initial velocity was randomly chosen from $1 { - } 2 ~ \mathrm { m } / \mathrm { s }$ . A significant challenge is continuously exploring continuous action spaces. We added a noise with $\sigma = 0 . 5$ to make the exploration independent of the learning process. For each step, the states were all standard normalized before being input into the actor and critic networks. Moreover, to avoid an excessive deviation of the USV from the reference trajectory and from the research area, we set the maximum time step for one episode to 500.

# C. Comparison With State-of-the-Art Algorithms

To demonstrate the advantages of our method, we compared ACED-DRL with the general DRL algorithms TD3, DDPG, and model-based MPC in the same simulation environment. In addition, we visualized the tracking trajectories and errors of the USV to prove the effectiveness of ACED-DRL. The specific experimental results and analyses are as follows.

1) Comparisons With TD3 and DDPG: To verify the stability and effectiveness of the high-precision tracking control using the proposed ACED-DRL, we compared it with TD3 and DDPG. We assumed that all have the same relevant parameters and that each training starts with randomly initialized network weights. The reward curves of ACED-DRL, TD3, and DDPG for RT1 and RT2 are shown in Fig. 5. The reward curves were plotted based on the evaluation results of five independent trials with different random seeds. The curves and shaded areas in Fig. 5, indicate the averages and standard deviations of the rewards for the five trials, respectively.

2) Reference Trajectory 2 (RT2-Polyline): RT2 is a polyline with multiple right-angled turns that start at (10, 30) and end at (110, 30).

These two reference trajectories have practical applications for USVs under various scenarios. RT1 is a sinusoidal curve with a continuously changing curvature and is extensively employed in obstacle avoidance scenarios. RT2 is widely used in marine exploration and environmental monitoring.

The curves in Fig. 5, represent the learning processes of the three DRL algorithms. The rewards of ACED-DRL converge to the maximum value in approximately 1000 episodes and have the smallest variance, which shows that ACED-DRL can quickly learn a reasonable policy and maintain stable tracking performance for both RT1 and RT2. This is due to the ability of the HPER method to frequently sample experiences that are helpful for the current policy improvement according to their importance. Experimental results show that HPER can accelerate the learning speed by about 1000 episodes compared with the TD3 algorithm. In addition, HPER improves the stability of the algorithm by reducing the variance of updates. As shown in Fig. 5, ACED-DRL performs better than others, and after the model converges, the fluctuation range of the reward obtained by the agent is smaller than that of other algorithms around the average reward. Although TD3 achieves a stable convergence of the policy, it has some gaps in terms of the learning speed and stability when compared with ACED-DRL. The rewards of DDPG converge more slowly and have a larger variance when compared with those of ACED-DRL and TD3, owing to the overestimation of the $Q$ -value.

![](images/2df64d7914431cb84e15cb1071455e3cec1881ac4f59548ffa8d22c0923d811a.jpg)  
Fig. 5. Reward curves of ACED-DRL, TD3, and DDPG for different reference trajectories. All curves are averages over five independent trials with different random seeds. Left: results corresponding to RT1. Right: results corresponding to RT2.

The above analyses show that ACED-DRL achieves a higher stability than other DRL algorithms under complex environmental disturbances. In addition, the maximum reward of ACED-DRL is higher than that of the others, which indicates that it achieves a better tracking performance. By increasing the sampling probability of important transitions, HPER enables the agent to more effectively learn hidden successes from a large number of failed experiences, thereby improving algorithm performance and adapting to ocean currents, winds, and other complex environmental disturbances.

Fig. 6 shows the performances of the four control policies for trajectory-tracking of RT1 and RT2. The red trajectories represent the tracking trajectories for different tracking control policies and the blue trajectories represent the reference trajectories. ACED-DRL achieves almost perfect tracking accuracy for different tracking trajectories after policy stabilization. In addition, it achieves excellent tracking of steep and largecurvature trajectories when compared with TD3 and DDPG. The tracking errors, including the along-track error, cross-track error, and heading-angle error, for RT1 are shown in Fig. 7. It can be seen that the tracking errors of ACED-DRL are minor when compared with those of TD3 and DDPG. Different from the regularly changing environmental disturbances in the simulated environment, in the real ocean environment, the dynamically changing ocean currents and winds bring uncertain position offsets to the USV. Therefore, the general DRL-based algorithms are difficult to sense and compensate for complex environmental disturbances, which affects the accuracy of trajectory-tracking. The HPER of ACED-DRL can perform targeted learning on important samples in difficult scenes and complex environmental disturbances, so that the model network can quickly update to the target of minimizing tracking error. Hence, we can conclude that ACED-DRL has better tracking accuracy and stability and can effectively adapt to complex environmental disturbances, such as ocean currents and winds.

2) Comparisons With Model-Based MPC: To further demonstrate the high-level tracking control accuracy achieved by our proposed ACED-DRL, we compared its tracking control performance with that of the model-based MPC. MPC is a model-based control policy that optimizes the control outputs over a finite time horizon to achieve the desired control objectives while considering the system dynamics and constraints. To clearly compare the advantages of ACED-DRL over the model-based MPC, we visualized the tracking effects of the two methods for RT1 and RT2 in Fig. 6. ACED-DRL demonstrates superior tracking accuracy and smoothness than MPC. In addition, the simulation results in Fig. 6, demonstrate that ACED-DRL outperforms the MPC in tracking sharp trajectories with large curvatures.

ACED-DRL achieves faster coordinate position convergence and smaller tracking errors than MPC. In the real ocean environment, external disturbances, such as ocean currents and winds cause huge uncertainties in the dynamic model of USV. Specifically, the USV system exhibits strong nonlinearity and coupling due to the high complexity of the hydrodynamic physical mechanism. It is often difficult for MPC to accurately model the dynamics of an USV under actual voyage conditions, which makes it less adaptable to dynamically changing environments and nonlinear USV systems. Although we adjusted several sets of control parameters to obtain the best tracking results, the presence of environmental disturbances and inherent defects in the method made it difficult for MPC to achieve better tracking results. ACED-DRL does not rely on an accurate system model and can learn the optimal policy in dynamically changing marine environments. Therefore, it can be concluded that ACED-DRL has higher tracking accuracy and anti-interference ability, making it more suitable for practical applications.

3) Inference Time Experiment: To demonstrate the advantage of our algorithm in inference time, we compared

![](images/ee72ec78a017a1a951bad81b8a3938557bc7ccea3d22972e76490d2717855864.jpg)  
Fig. 6. Tracking trajectories obtained by ACED-DRL, TD3, DDPG, and MPC for different reference trajectories. Top: results corresponding to RT1. Bottom: results corresponding to RT2. The red curves in all subfigures represent the trajectories obtained in the simulations.

TABLE II COMPARISON OF INFERENCE TIMES FOR DIFFERENT ALGORITHMS   

<table><tr><td>Algorithm</td><td>ACED-DRL</td><td>TD3</td><td>DDPG</td><td>MPC</td></tr><tr><td>Inference time</td><td>21.3ms</td><td>21.3ms</td><td>21.6ms</td><td>188.5ms</td></tr></table>

ACED-DRL with the general DRL algorithms TD3, DDPG, and model-based MPC in the same simulation environment. Table II presents the time required for different algorithms to execute one episode. The DRL-based control policy inference process is actually the neural network forward propagation process. The inference time is mainly affected by the number of model parameters and the size of input data, which is usually kept at the millisecond level. The MPC algorithm is affected by the complexity of the model and its average inference time is around $1 8 8 . 5 ~ \mathrm { m s }$ .

# D. Anti-Disturbance Experiments

The motion of the USV is determined by a combination of the control policy and the external environment. In particular, the environmental disturbance intensity is a critical factor that affects the trajectory-tracking accuracy. We defined the environmental disturbance intensity as the Euclidean norm of the lateral and longitudinal velocities. In actual marine environments, the intensities of the ocean currents and winds vary under different weather conditions. However, most simulation environments do not vary in time and space range or only rely on simple variation rules. In fact, extreme meteorological conditions, such as gyre and storm in real environments have a greater impact on USV motion. During extreme weather, the intensity of the environmental disturbance increases, leading to greater uncertainty in the motion of the USV. Specifically, ocean currents and winds can drift the position and heading of USV with uncertainty, posing a significant challenge to trajectory-tracking controllers. The real marine environment also puts forward higher requirements for the adaptability and robustness of the control policies. To further research the effect of environmental disturbances on the trajectory-tracking accuracy, we tested the robustness and adaptability of different algorithms under different environmental disturbances intensities, as explained below.

![](images/3ef0cd1251a861cc06b82af8d30b76d40b918f455fb6f782a13ba8d617e47a48.jpg)  
Fig. 7. Tracking errors obtained by ACED-DRL, TD3, DDPG, and MPC for RT1 in one tracking episode. (a) Along-track error. (b) Cross-track error. (c) Heading-angle error.

1) Robustness Experiment: We conducted a robustness experiment using a wide range of intensities of environmental disturbance. Specifically, all DRL algorithms were trained under real environmental disturbances, and the robustness of the algorithms at different intensities was trained and tested by scaling the actual environmental disturbances to different degrees. Each algorithm was trained for 10 000 episodes at different intensities of environmental disturbance, and the average reward and average cumulative absolute tracking error (including the along-track, cross-track, and heading-angle errors) were recorded. The experimental results are presented in Fig. 8.

Overall, the performance of ACED-DEL was better than those of TD3 and DDPG in tracking the reference trajectory. As shown in Fig. 8, as the intensity of the environmental disturbance increases, the average rewards of both TD3 and DDPG decrease significantly to varying degrees and the tracking errors increase. This is because environmental disturbances cause significant uncertainty in the subsequent USV position. In comparison, only ACED-DRL maintains relative stability, with minimal changes in the average rewards and tracking errors. When the intensity of environmental disturbance exceeds 1.8, the performance of ACED-DRL exhibits only a minor decline. The HPER of ACED-DRL enriches the diversity of experiences in the replay buffer so that the agent preferentially learns experiences in extreme scenarios. This mechanism improves the model adaptation under complex environmental disturbances and enables the model to adapt to environmental disturbances of different intensities. Although environmental disturbances add a significant uncertainty to the state transition function, ACED-DRL can adapt to complex environmental disturbances, learn an excellent trajectory-tracking policy, and achieve high-precision trajectory tracking.

2) Adaptation Experiment: Environmental disturbances introduce significant uncertainties into the motion of USV. To evaluate the adaptability of the trained ACED-DRL to different intensities of environmental disturbances, we trained the ACED-DRL model with a fixed environmental disturbance intensity of 1.0 and tested it at the other ten intensities. Additionally, to compare the difference between DRL-based and the model-based algorithms in environmental adaptability, we tested the tracking effect of the MPC algorithm under different intensities of environmental disturbance. The tracking errors of the USV are shown in Fig. 9.

The results of ACED-DRL are generally better than those of TD3, DDPG, and MPC in terms of the tracking error. The tracking errors of the four methods increased to varying degrees with increase in the intensity of environmental disturbance. This phenomenon aligns with both the practical and theoretical deductions. However, the tracking error of ACED-DRL was significantly smaller than others. In addition, as the intensity of the environmental disturbances increased from 0 to 3.0, TD3 and DDPG exhibited a significant increase in the tracking error, whereas that of ACED-DRL increased slowly and showed small changes. It is worth noting that MPC shows relatively stable tracking performance under low intensity environmental disturbance, but the performance decreases significantly with the increase of environmental disturbance intensity. The model-based MPC shows worse adaptability in complex marine environments. In the contrast, the trained ACED-DRL model adapts well to different environments, including the most uncertain environments.

ACED-DRL enriches the input features of the neural network by fusing the information on environmental disturbance with other tracking parameter features of the USV, which improves its learning ability and adaptability. The

TABLE III TRACKING PERFORMANCE UNDER MULTIPLE SEA ZONES   

<table><tr><td>Algorithm</td><td>Arctic Waters</td><td>Tropical Waters</td><td>Pacific Waters</td></tr><tr><td>ACED-DRL</td><td>92.6</td><td>118.8</td><td>89.4</td></tr><tr><td>TD3</td><td>173.3</td><td>236.5</td><td>161.3</td></tr><tr><td>DDPG</td><td>359.3</td><td>397.5</td><td>346.7</td></tr><tr><td>MPC</td><td>275.6</td><td>298.3</td><td>262.4</td></tr></table>

HPER of ACED-DRL alleviates the sample distribution bias during experience replay and overcomes the sensitivity of network training to noise peaks. From the experimental results and analysis, it significantly improves the robustness of the model and avoids overfitting. As a result, the USV can adapt to environmental uncertainties caused by different intensities of environmental disturbance. A well-trained model has strong generalization capability and can perform trajectory-tracking tasks in different environments. This capability also supports the diverse applications of ACED-DRL in real-world environments, making it highly valuable in practical scenarios.

# E. Complex Scenario Experiments

To further show the credibility and generalizability to other scenarios of our designed controller, we conducted tracking experiments in several complex scenarios, including multiple sea zones and obstacle scenarios. The relevant experimental results and analysis are as follows.

1) Multiple Sea Zones: Extreme meteorological conditions bring great uncertainty to the motion of USV, which makes it difficult for most trajectory-tracking controllers to effectively overcome environmental disturbances. In order to further reflect the credibility and generalization ability of the algorithm, the Arctic waters $( 6 . 3 ^ { \circ } \mathrm { E } 8 . 3 ^ { \circ } \mathrm { E }$ and $7 4 . 5 ^ { \circ } \mathrm { N - } 7 6 . 5 ^ { \circ } \mathrm { N } )$ , Tropical waters $( 7 5 . 5 ^ { \circ } \mathrm { E } / 7 . 5 ^ { \circ } \mathrm { E }$ and $0 . 5 ^ { \circ } \mathrm { S } \mathrm { - } 1 . 5 ^ { \circ } \mathrm { N } )$ , and Pacific waters $\cdot 1 8 4 . 0 ^ { \circ } \mathrm { E } { - } 1 8 6 . 0 ^ { \circ } \mathrm { E }$ and $3 3 . 5 ^ { \circ } \mathrm { N } { - 3 5 . 5 ^ { \circ } \mathrm { N } } )$ were selected for experiments, and the average tracking error was calculated. These seas can cover not only the typical weather conditions around the world but also more severe weather conditions. The experimental results are presented in Table III. The experimental results show that the adaptability of ACED-DRL is better than that of TD3, DDPG, and MPC algorithms in three different scenarios. The tracking error of ACED-DRL remains relatively stable, but increases slightly in Tropical waters. Due to the influence of wind and sea temperature, the current velocity of the ocean currents in the tropical regions is greater than that of the currents in the Arctic and North Pacific regions, which brings higher intensity of environmental disturbance to the USV. DDPG and MPC have poor adaptability in extreme weather conditions.

2) Trajectory-Tracking With Obstacle Avoidance: Most research works [11], [17], [47], [50] actually pay more attention to the tracking effect of the target trajectory in an open environment, without considering the avoidance of obstacles. To verify the trajectory-tracking control experiment in an environment with obstacles, we combine the two control policies, path planning, and trajectory-tracking, to generate a trajectory-tracking controller with obstacle avoidance. The motion rules of USV are as follows: USV first performs collision-free path planning and then tracks the target. When the sensor detects that the distance between the obstacle and the USV is less than the safe distance, the current position of the USV is used as the starting point for obstacle avoidance when the USV switches to perform the obstacle avoidance task. Then, the USV continues to perform the tracking task. The simulation results are shown in Fig. 10, where there are set at several obstacles. The experimental results show that the controller effectively realizes the trajectory-tracking with obstacle avoidance.

![](images/04c4172b8e6b7fb822aaac689b6d11fcec06b7d5ff6b428bc7d6f74f01c88475.jpg)  
Fig. 8. Influence of environmental disturbance intensity on tracking error and average reward. Each result is from the model trained and tested for a specifi intensity.

![](images/b68e0722bb45e414abdf608fc0cbeb97757257f76f02c78f273fbab4f75609f1.jpg)  
Fig. 9. Influence of environmental disturbance intensity on tracking error. All DRL-based model are trained with the environmental disturbance intensity of 1.0 and tested for intensities ranging from 0 to 3.0.

![](images/fe8471595f4b2e69b59c3e96326008cede5b9231cbd0c05c6bc627b30fe68eda.jpg)  
Fig. 10. Simulation result of tracking RT1 with obstacle avoidance.

# VI. CONCLUSION

This article proposed an USV trajectory-tracking control scheme based on DRL (ACED-DRL), which is adaptive to complex environmental disturbances and achieves accurate and reliable trajectory-tracking in dynamic and complex marine environments. We first introduced actual time-varying multifactor marine data to construct a marine environment model with considerable practical value. Subsequently, we designed a reasonable state transition and composite reward function. Furthermore, a trajectory-tracking controller based on hybrid priority TD3 was applied, which enhanced the adaptability and robustness of the USV under complex environmental disturbances. The HPER mechanism improved the stability and convergence rate of TD3. The experimental results confirmed the merits of the proposed method. It demonstrated superior performance over TD3, DDPG, and MPC owing to its ability to adapt to different intensities of environmental disturbance. The accurate and reliable tracking performance of ACED-DRL indicates the potential applicability of DRL-based methods to USVs. In summary, ACED-DRL solves several challenging issues in the field of trajectory-tracking control. Future studies should focus on developing methods with faster learning and better real-time inferencing capabilities. In addition, we planed to conduct experiments using real-world USVs.

Finally, this study is not only significant for USV but also its core ideas and technical methods are also applicable to other types of autonomous vehicles, which has a wide range of application prospects and practical significance, such as AUV and UAV trajectory-tracking task in complex environment. The real environment model, the control policy, and the HPER mechanism proposed in this article enhance the robustness and anti-interference ability of other autonomous vehicles while facing the complex environmental disturbances.

![](images/aa40f9961d589c436be102be1a2df09e965f8bcc67e432e78f8bf6ead1ae3da1.jpg)  
Fig. A1. Earth-fixed and body-fixed frames for an USV.

# APPENDIX USV DYNAMICS MODEL

The USV dynamics model is used to describe the kinematic states and dynamics characteristics in a 2-D or 3-D space. However, establishing an exact mathematical model for USVs is difficult because of their complex motion and structure. In addition, a complex USV kinematic model can significantly reduce the sampling efficiency and convergence speed of DRL algorithms. Therefore, we ignored the heave, roll, and pitch motions and simplified the motion of the USV to three degrees of freedom (3-DoF), namely the surge, sway, and yaw motions in the horizontal plane. Fig. A1 shows the 3-DoF dynamics model of the USV. Specifically, the motion of an USV typically involves motion parameters in two coordinate frames, as shown in Fig. A1, earth-fixed and body-fixed frames. Define $\boldsymbol { \eta } = [ x , y , \psi ] ^ { T }$ as the position vector, where $( x , y )$ denotes the horizontal position of the USV in the Earth-fixed frame and $\psi$ denotes the heading angle; define $\boldsymbol { \nu } = [ u , \nu , r ] ^ { T }$ as the velocity vector, where $u , \nu _ { \mathrm { { ; } } }$ , and $r$ are the velocities of the surge, sway, and yaw motions of the USV, respectively. The transformation between the coordinate frames is usually realized using the Euler matrix $J$ (also called the transformation matrix), and the kinematic equation is specifically described as

$$
\dot { \pmb { \eta } } = \pmb { J } ( \psi ) \nu .
$$

The Euler matrix is expressed as shown below

$$
\pmb { J } = \pmb { J } ( \psi ) = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] .
$$

The 3-DoF dynamics model can be expressed as

$$
\begin{array} { c } { { M \dot { \nu } + C ( \nu ) \nu + D ( \nu ) \nu = \tau _ { r } + \tau _ { p } } } \\ { { M = M _ { r b } + M _ { a } } } \end{array}
$$

where $M _ { r b }$ and $M _ { a }$ denote the rigid body mass and additional mass of the USV, respectively; $C ( \nu )$ denotes the Coriolis centripetal force matrix, and $D ( \nu )$ denotes the nonlinear hydrodynamic damping matrix. $\tau$ represents the driving force of the USV, including the propulsion $\tau _ { p }$ of the propeller and rudder force $\tau _ { r }$ .

Several nonlinear dynamics of USVs under complex environmental disturbances are yet to be accurately modeled.

Model-based control methods require accurate dynamic models, whereas DRL-based methods do not.

# REFERENCES

[1] D. Cao et al., “Future directions of intelligent vehicles: Potentials, possibilities, and perspectives,” IEEE Trans. Intell. Veh., vol. 7, no. 1, pp. 7–10, Mar. 2022. [2] F. Glaviano et al., “Management and sustainable exploitation of marine environments through smart monitoring and automation,” J. Mar. Sci. Eng., vol. 10, no. 2, p. 297, 2022. [Online]. Available: https://www. mdpi.com/2077-1312/10/2/297 [3] Q. Chen, J. Yang, J. Mao, Z. Liang, C. Lu, and P. Sun, “A path following controller for deep-sea mining vehicles considering slip control and random resistance based on improved deep deterministic policy gradient,” Ocean Eng., vol. 278, Jun. 2023, Art. no. 114069. [Online]. Available: https://www.sciencedirect.com/science/article/pii/S0029801823004535 [4] N. Su, J.-B. Wang, C. Zeng, H. Zhang, M. Lin, and G. Y. Li, “Unmanned-surface-vehicle-aided maritime data collection using deep reinforcement learning,” IEEE Internet Things J., vol. 9, no. 20, pp. 19773–19786, Oct. 2022. [5] T. Yang, Z. Jiang, R. Sun, N. Cheng, and H. Feng, “Maritime search and rescue based on group mobile computing for unmanned aerial vehicles and unmanned surface vehicles,” IEEE Trans. Ind. Informat., vol. 16, no. 12, pp. 7700–7708, Dec. 2020.   
[6] Y. Wang, W. Liu, J. Liu, and C. Sun, “Cooperative USV–UAV marine search and rescue with visual navigation and reinforcement learning-based control,” ISA Trans., vol. 137, pp. 222–235, Jun. 2023. [Online]. Available: https://www.sciencedirect.com/science/article/pii/ S0019057823000071 [7] Y. Han, Y. Xiao, Y. Gao, M. Wu, N. Li, and W. Xiang, “Reputation-aware rate Maximization for cross-media cooperative transmission in smart ocean IoT,” IEEE Internet Things J., vol. 10, no. 21, pp. 19062–19074, Nov. 2023.   
[8] H. Zeng, Z. Su, Q. Xu, and D. Fang, “USV fleet-assisted collaborative data backup in marine Internet of Things,” IEEE Internet Things J., vol. 11, no. 22, pp. 36308–36321, Nov. 2024. [9] D. Wang, H. Chen, S. Lao, and S. Drew, “Efficient path planning and dynamic obstacle avoidance in edge for safe navigation of USV,” IEEE Internet Things J., vol. 11, no. 6, pp. 10084–10094, Mar. 2024.   
[10] C. Zhang, L. Liu, Y. Wu, Z. Xu, and C. Wu, “Continuous objects tracking based on geometric centroid of feasible region in USV-assisted underwater acoustic sensor networks,” IEEE Internet Things J., vol. 11, no. 4, pp. 6032–6043, Feb. 2024.   
[11] J. Zhang, Y. Cui, X. Fan, and J. Ren, “Asynchronous multithreading reinforcement control decision method for unmanned surface vessel,” IEEE Internet Things J., vol. 10, no. 24, pp. 22806–22822, Dec. 2023.   
[12] D. Li, Y. He, X. Zhao, Y. Su, and J. Huang, “Trajectory tracking control design for dual unmanned ground vehicle cooperative handling system,” in Proc. Int. Conf. Adv. Robot. Mechatronics (ICARM), 2022, pp. 943–948.   
[13] Z. Liu, W. Cai, and M. Zhang, “Reinforcement learning-based path tracking for underactuated UUV under intermittent communication,” Ocean Eng., vol. 288, Nov. 2023, Art. no. 116076. [Online]. Available: https://www.sciencedirect.com/science/article/pii/S0029801823024605   
[14] G. Wu, H. Sun, J. Zou, and L. Wan, “The basic motion control strategy for the water-jet-propelled USV,” in Proc. Int. Conf. Mechatronics Autom., 2009, pp. 611–616.   
[15] W. Guan and K. Wang, “Autonomous collision avoidance of unmanned surface vehicles based on improved a-star and dynamic window approach algorithms,” IEEE Intell. Transp. Syst. Mag., vol. 15, no. 3, pp. 36–50, May/Jun. 2023.   
[16] X. Bai, B. Li, X. Xu, and Y. Xiao, “USV path planning algorithm based on plant growth,” Ocean Eng., vol. 273, Apr. 2023, Art. no. 113965. [Online]. Available: https://www.sciencedirect.com/ science/article/pii/S0029801823003499   
[17] W. Wang et al., “Deep reinforcement learning based tracking control of an autonomous surface vessel in natural waters,” in Proc. IEEE Int. Conf. Robot. Autom. (ICRA), 2023, pp. 3109–3115.   
[18] C. Wang, J. Du, J. Wang, and Y. Ren, “AUV path following control using deep reinforcement learning under the influence of ocean currents,” in Proc. 5th Int. Conf. Digit. Signal Process., New York, NY, USA, 2021, pp. 225–231. [Online]. Available: https://doi.org/10.1145/ 3458380.3459041   
[19] P. Yao, R. Zhao, and Q. Zhu, “A hierarchical architecture using biased min-consensus for USV path planning,” IEEE Trans. Veh. Technol., vol. 69, no. 9, pp. 9518–9527, Sep. 2020.   
[20] K. Bi, L. Xie, H. Zhang, X. Chen, X. Gu, and Q. Tian, “Accurate medium-range global weather forecasting with 3-D neural networks,” Nature, vol. 619, pp. 533–538, Jul. 2023.   
[21] M. Li, C. Guo, H. Yu, and Y. Yuan, “Line-of-sight-based global finite-time stable path following control of unmanned surface vehicles with actuator saturation,” ISA Trans., vol. 125, pp. 306–317, Jun. 2022. [Online]. Available: https://www.sciencedirect.com/science/ article/pii/S0019057821003761   
[22] A. Gonzalez-Garcia and H. Castañeda, “Guidance and control based on adaptive sliding mode strategy for a USV subject to uncertainties,” IEEE J. Ocean. Eng., vol. 46, no. 4, pp. 1144–1154, Oct. 2021.   
[23] G. Wen, J. Lam, J. Fu, and S. Wang, “Distributed MPC-based robust collision avoidance formation navigation of constrained multiple USVs,” IEEE Trans. Intell. Veh., vol. 9, no. 1, pp. 1804–1816, Jan. 2024.   
[24] J. Li and J. Xiang, “An adaptive line-of-sight guidance law for trajectory tracking of USV with LADRC,” in Proc. China Autom. Congr. (CAC), 2023, pp. 4303–4308.   
[25] M. Cheng, J. Yao, and Q. Ren, “A model predictive control approach for USV autonomous cruising via disturbance learning,” in Proc. IEEE 18th Int. Conf. Control Autom. (ICCA), 2024, pp. 988–993.   
[26] J. Li, G. Zhang, C. Liu, and W. Zhang, “COLREGs-constrained adaptive fuzzy event-triggered control for underactuated surface vessels with the actuator failures,” IEEE Trans. Fuzzy Syst., vol. 29, no. 12, pp. 3822–3832, Dec. 2021.   
[27] B. S. Park and S. J. Yoo, “Quantized-communication-based neural network control for formation tracking of networked multiple unmanned surface vehicles without velocity information,” Eng. Appl. Artif. Intell., vol. 114, Sep. 2022, Art. no. 105160. [Online]. Available: https://www. sciencedirect.com/science/article/pii/S0952197622002731   
[28] Z.-M. Zhai, M. Moradi, L.-W. Kong, B. Glaz, M. Haile, and Y.-C. Lai, “Model-free tracking control of complex dynamical trajectories with machine learning,” Nat. Commun., vol. 14, no. 1, p. 5698, 2023.   
[29] H. Chaoui and H. Gualous, “Adaptive fuzzy logic control for a class of unknown nonlinear dynamic systems with guaranteed stability,” J. Control, Autom. Elect. Syst., vol. 28, pp. 727–736, Dec. 2017.   
[30] A. Romero, Y. Song, and D. Scaramuzza, “Actor-critic model predictive control,” in Proc. IEEE Int. Conf. Robot. Autom. (ICRA), 2024, pp. 14777–14784.   
[31] V. Mnih et al., “Human-level control through deep reinforcement learning,” Nature, vol. 518, pp. 529–533, Feb. 2015.   
[32] T. P. Lillicrap et al., “Continuous control with deep reinforcement learning,” in Proc. ICLR, 2016, pp. 1–14.   
[33] S. Fujimoto, H. van Hoof, and D. Meger, “Addressing function approximation error in actor-critic methods,” in Proc. 35th Int. Conf. Mach. Learn., 2018, pp. 1–10. [Online]. Available: https://api.semanticscholar. org/CorpusID:3544558   
[34] T. Schaul, J. Quan, I. Antonoglou, and D. Silver, “Prioritized experience replay,” 2016, arXiv:1511.05952.   
[35] Y. Zheng et al., “DDPG based LADRC trajectory tracking control for underactuated unmanned ship under environmental disturbances,” Ocean Eng., vol. 271, Mar. 2023, Art. no. 113667. [Online]. Available: https:// www.sciencedirect.com/science/article/pii/S0029801823000513   
[36] J. Meng, Y. Liu, R. Bucknall, W. Guo, and Z. Ji, “Anisotropic GPMP2: A fast continuous-time gaussian processes based motion planner for unmanned surface vehicles in environments with ocean currents,” IEEE Trans. Autom. Sci. Eng., vol. 19, no. 4, pp. 3914–3931, Oct. 2022.   
[37] S. Gu, M. Zhu, G. Chen, Y. Wen, and A. Knoll, “Computing position error margin for a USV due to wind and current with a trajectory model,” Ocean Eng., vol. 262, Oct. 2022, Art. no. 111950. [Online]. Available: https://www.sciencedirect.com/science/article/pii/S0029801822012859   
[38] M. Paravisi, D. H. Santos, V. Jorge, G. Heck, L. M. Gonçalves, and A. Amory, “Unmanned surface vehicle simulator with realistic environmental disturbances,” Sensors, vol. 19, no. 5, p. 1068, 2019.   
[39] V. Mwaffo, “Formation control and collision avoidance of unmanned water surface vehicles in maritime environments,” J. Frankl. Inst., vol. 361, no. 7, p. 106791, 2024.   
[40] W. Wu, Z. Peng, D. Wang, L. Liu, and Q.-L. Han, “Network-based line-of-sight path tracking of Underactuated unmanned surface vehicles with experiment results,” IEEE Trans. Cybern., vol. 52, no. 10, pp. 10937–10947, Oct. 2022.   
[41] C. Shen, Y. Shi, and B. Buckham, “Trajectory tracking control of an autonomous underwater vehicle using Lyapunov-based model predictive control,” IEEE Trans. Ind. Electron., vol. 65, no. 7, pp. 5796–5805, Jul. 2018.   
[42] S. Fossen and T. I. Fossen, “Five-state extended Kalman filter for estimation of Speed Over Ground (SOG), Course Over Ground (COG) and course rate of Unmanned Surface Vehicles (USVs): Experimental results,” Sensors, vol. 21, no. 23, p. 7910, 2021.   
[43] R. Rout, R. Cui, and Z. Han, “Modified line-of-sight guidance law with adaptive neural network control of underactuated marine vehicles with state and input constraints,” IEEE Trans. Control Syst. Technol., vol. 28, no. 5, pp. 1902–1914, Sep. 2020.   
[44] H. Zheng, J. Li, Z. Tian, C. Liu, and W. Wu, “Hybrid physics-learning model based predictive control for trajectory tracking of unmanned surface vehicles,” IEEE Trans. Intell. Transp. Syst., vol. 25, no. 9, pp. 11522–11533, Sep. 2024.   
[45] Y. Zhao, X. Qi, Y. Ma, Z. Li, R. Malekian, and M. A. Sotelo, “Path following optimization for an Underactuated USV using smoothly convergent deep reinforcement learning,” IEEE Trans. Intell. Transp. Syst., vol. 22, no. 10, pp. 6208–6220, Oct. 2021.   
[46] Z. Wang, Y. Li, C. Ma, X. Yan, and D. Jiang, “Path-following optimal control of autonomous underwater vehicle based on deep reinforcement learning,” Ocean Eng., vol. 268, Jan. 2023, Art. no. 113407. [Online]. Available: https://www.sciencedirect.com/science/article/pii/ S0029801822026907   
[47] Y. Wang, J. Cao, J. Sun, X. Zou, and C. Sun, “Path following control for unmanned surface vehicles: A reinforcement learning-based method with experimental validation,” IEEE Trans. Neural Netw. Learn. Syst., vol. 35, no. 12, pp. 18237–18250, Dec. 2024.   
[48] W. Shi, S. Song, C. Wu, and C. L. P. Chen, “Multi pseudo $Q$ -learningbased deterministic policy gradient for tracking control of autonomous underwater vehicles,” IEEE Trans. Neural Netw. Learn. Syst., vol. 30, no. 12, pp. 3534–3546, Dec. 2019.   
[49] Z. He, L. Dong, C. Sun, and J. Wang, “Asynchronous multithreading reinforcement-learning-based path planning and tracking for unmanned underwater vehicle,” IEEE Trans. Syst., Man, Cybern., Syst., vol. 52, no. 5, pp. 2757–2769, May 2022.   
[50] Y. Fan, H. Dong, X. Zhao, and P. Denissenko, “Path-following control of unmanned underwater vehicle based on an improved TD3 deep reinforcement learning,” IEEE Trans. Control Syst. Technol., vol. 32, no. 5, pp. 1904–1919, Sep. 2024.   
[51] M. Agarwal and V. Aggarwal, “Reinforcement learning for joint optimization of multiple rewards,” 2019, arXiv:1909.02940.

![](images/a144b15c26b19ee3249b9bdb697328263e9e95d1691a771835e0740d6441d729.jpg)

Yuan Zhou (Senior Member, IEEE) received the B.Eng., M.Eng., and Ph.D. degrees in electronic engineering and communication engineering from Tianjin University, Tianjin, China, in 2006, 2008, and 2011, respectively.

Since 2011, she has been a Faculty Member with the School of Electronic Information Engineering, Tianjin University, where she is currently a Professor. From 2013 to 2014, she was a Visiting Scholar with the School of Mechanical and Electrical Engineering, University of Southern

Queensland, Toowoomba, QLD, Australia. From 2016 to 2017, she was a Visiting Scholar with the Department of Electrical Engineering, Princeton University, Princeton, NJ, USA. Her research interests include machine learning, image processing, and artificial intelligence oceanography.

![](images/dc1316c866d5dcefe16a087a63ccddf1f1221c2304f9e1de45a467281f15d671.jpg)

Chongwei Gong received the B.Eng. degree in communication engineering from Taiyuan University of Technology, Taiyuan, China, in 2022. He is currently pursuing the M.Sc degree with the School of Electrical and Information Engineering, Tianjin University, Tianjin, China.

His research interests include USV trajectorytracking control and reinforcement learning.

![](images/7ba6491bfc07feb328e34cfd4c57a8261643a0da8b9e65be31582abaa46ba9bc.jpg)

Keran Chen received the B.Eng. degree from Hebei University of Technology, Tianjin, China, in 2018, and the M.Sc. degree from Tianjin University, Tianjin, in 2021, where he is currently pursuing the Ph.D. degree in information and communication engineering.

His research interests include reinforcement learning, artificial intelligence oceanography, and multimodal understanding.
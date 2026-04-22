# Trajectory Tracking Control of Autonomous Surface Ships Based on TD3 and Curriculum Learning

Jialun Liu State Key Laboratory of Maritime Technology and Safety Intelligent Transportation Systems Research Center Wuhan University of Technology Wuhan, China jialunliu @whut.edu.cn

Keji Zhou School of Transportation and Logistics Engineering Wuhan University of Technology Wuhan, China zkj847 @ whut.edu.cn

Shijie Li\* State Key Laboratory of Maritime Technology and Safety School of Transportation and Logistics Engineering Wuhan University of Technology Wuhan, China lishijie @ whut.edu.cn

Yang Li School of Transportation and Logistics Engineering Wuhan University of Technology Wuhan, China liyang123 @ whut.edu.cn

Abstract—Trajectory tracking control is one of the key technologies for achieving ship automation and intelligence.Reinforcement learning,due to its capability to handle complex, nonlinear dynamics and adapt to environmental uncertainties, has been utilized to address trajectory tracking problems.This paper proposes a training method that combines the Twin Delayed Deep Deterministic Policy Gradient(TD3）algorithm with curriculum learning,where simpler aspects of the task are learned first before progressively increasing the complexity. This multi-phase learning approach not only accelerates the training process but also facilitate more efficient r epresentationo f the complexities associated with optimal control under various trajectories.Simulations are carried out on a model-scaled, twin-screw Azimuth Stern Drive (ASD） tug.Experimental results indicate that this multi-phase training strategy significantly outperforms traditional single-phase training methods in terms of stability and tracking accuracy. The TD3-based controller demonstrates superior adaptability and learning capability.

Keywoords-Autonomous surface ships, Trajectory tracking control, TD3, Curriculum Learning

# I.INTRODUCTION

Maritime Autonomous Surface Ships (MASS） are au-tonomous watercrafts capable of independently navigating and completing assigned tasks in marine environment. They have been widely used in felds s uch as w aterborne transportation, environmental monitoring,military reconnaissance,and search and rescue operations[1，2].Trajectory tracking control is critical for the precise navigation of autonomous surface ships, in which they need to accurately follow a predetermined timespace trajectory.It requires real-time adjustments to the ship's heading and speed,ensuring that the its motion state aligns precisely with the requirements of the target trajectory.

Model-based control methods involve designing appropriate controllers to generate control inputs by analyzing the system model and control objectives.These methods include Model Predictive Control [3], Sliding Mode Control [4], etc. Deep learning [5,6] provide a new perspective to address to trajectory control problem.By training on extensive datasets of trajectories,deep learning models can automatically extract system features and construct predictive models, thereby enabling the prediction and control of future trajectories. Reinforcement learning [7,8] further expands the application of control methods,in which an agent continuously adjusts its control strategy through a trial-and-error process to maximize cumulative rewards.Unlike traditional model-based control methods,reinforcement learning does not require an explicit system model; rather, it learns and optimizes control strategies based on environmental feedback and reward signals.

The Twin Delayed Deep Deterministic Policy Gradient (TD3)algorithm[9] is an online,off-policy deep reinforcement learning algorithm that exhibits strong optimization capabilities in problems involving continuous action and state spaces.It is based on the DDPG algorithm with the inclusion of dual critic networks,delayed action updates,and target policy smoothing,which significantly improve the algorithm's stability [10,11,12]. Curriculum learning [13] is a method that mimics the human learning process by gradually deepening concepts,aiming to guide the learning process and significantly improve learning speed [14]. It can enable the model to grasp tasks progressively from simple to complex during the training.For trajectory tracking control task of autonomous surface ships,directly learning from all types of reference trajectories can make the training process challenging and unstable.By first learning simpler tasks and then gradually increasing the difculty, curriculum learning enables the model to converge more effciently,reducing the difficulty and time required for training,thereby improving the effectiveness and robustness of learning.

This paper proposes a trajectory tracking control method for autonomous surface ships based on TD3 algorithm and curriculum learning.A deep neural network (DNN) model is constructed based on the TD3 algorithm with the objective of identifying the correlation between distance error and heading angle error between the reference and actual ship trajectories，given different propeller rotation angles and propeller rotation speeds.Then the DNN then functions as a trajectory tracking controller, whereby different reference trajectories are provided as input, the network's output is the optimal control actions. To improve training efficiency, the training process is divided into different phases based on curriculum learning.A priority selection mechanism is employed,wherein the reinforcement learning rewards serves as the determining factor. Simulation results show that this controller performs well under various trajectories. Compared to traditional training methods,this training strategy demonstrates superior stability and tracking accuracy, along with improved adaptability and learning efficiency.

The rest of the paper is organized as follows. Section 2 introduces the characteristics of ship model used in this study and the reinforcement learning algorithm. Section 3 details the multi-phase training process and the design of the trajectory tracking controller. Section 4 shows the simulation results and Section 5 gives the conclusions and future work.

# II．PRELIMINARIES

# A. Ship dynamics

The autonomous surface ship considered in this paper is a twin-screw Azimuth Stern Drive (ASD) tug equipped with two azimuth thrusters.As shown in Fig.1, it is positioned in the global coordinate system X-O-Y and the local coordinate system $\mathbf { X }$ -G-y. It is assumed to be a rigid body and its motion is described by three degrees of freedom: sway $u$ ，sway $v$ ，and yaw $r$ . The ship's position and orientation are respectively represented by the coordinates $x _ { 0 }$ and $y _ { 0 }$ ，and the heading angle $\phi$ .The dynamics model of the ship is described by the following equations:

$$
\begin{array} { r } { \left\{ \begin{array} { l } { \dot { \boldsymbol { \eta } } = \left[ \begin{array} { c c c } { \cos ( \psi ) } & { - \sin ( \psi ) } & { 0 } \\ { \sin ( \psi ) } & { \cos ( \psi ) } & { 0 } \\ { \phantom { - } 0 } & { 0 } & { 1 } \end{array} \right] \boldsymbol { v } } \\ { \boldsymbol { M } \dot { \boldsymbol { v } } = - \boldsymbol { C } ( \boldsymbol { v } ) \boldsymbol { v } - \boldsymbol { D } ( \boldsymbol { v } ) \boldsymbol { v } + \boldsymbol { \tau } + \boldsymbol { d } } \end{array} \right. } \end{array}
$$

Here, $M , C ( v )$ ,and $D ( v )$ respectively represent the ship's inertia matrix, Coriolis matrix,and centripetal matrix,while $\tau$ and $^ d$ denote control torques and external environmental disturbances.Unlike the ships with separate rudder and propeller systems, the control thrust is generated by the azimuth thrusters on both sides,and is calculated as follows:

![](images/c9de7b5a88875ccbc267d9ed0b7d62c4e4eaa718e6fd9d5417753aa67f0d856b.jpg)  
Fig.1: Three degrees of freedom ship motion coordinate system.

$$
\pmb { \tau } = \left[ \begin{array} { c c } { \cos \left( \delta _ { l } \right) } & { \cos \left( \delta _ { r } \right) } \\ { \sin \left( \delta _ { l } \right) } & { \sin \left( \delta _ { r } \right) } \\ { l _ { x } \sin \left( \delta _ { l } \right) + l _ { y } \cos \left( \delta _ { l } \right) } & { l _ { x } \sin \left( \delta _ { r } \right) + l _ { y } \cos \left( \delta _ { r } \right) } \end{array} \right] \pmb { T }
$$

in which $l _ { x }$ and $l _ { y }$ represent the distances from the two azimuth thrusters to the center of the ship along the $\mathbf { X }$ and y directions, respectively,and $_ { \mathbf { T } }$ crepresents the thrust generated by the left and right propellers.Experimental data has been used to develop the propeller thrust model:

$$
T = f _ { T } ( n )
$$

where $n$ is the propeller rotation speed of the azimuth thruster, and $f _ { T } ( \cdot )$ is the function of the control force generation.According to (2) and (3),the ship's motion is controlled by changes of the propeller rotation angles and speeds of the azimuth thrusters. This paper sets the rotational angles of the left and right propellers to be the same and defines the control variables as the propeller rotation angle $\delta$ and the propeller rotation speed $n$

# B. TD3 algorithm

Reinforcement learning considers the interaction between an agent and its environment, with the goal of learning behaviors that maximize rewards.At each discrete time step $t$ ,the agent selects an action $a _ { t }$ based on its current state $s _ { t }$ and a policy $\pi ( a _ { t } \mid s _ { t } )$ ，receiving a reward $R _ { t }$ and transitioning to the next state $s _ { t + 1 }$ . After traversing a sequence of time steps, the cumulative rewards are defined as returns,denoted as $G _ { t }$ ，which represents all rewards from time step $t$ onward, discounted by a factor $\gamma$ that determines the present value of future rewards. To obtain the optimal policy for a given task, the Bellman equation is introduced for iterative computation. By taking the expected value of returns under policy $\pi$ we obtain the function $Q _ { \pi } ( s , a )$ ，which represents the expected return for a given state $s$ and action $a$ .For a known policy $\pi ( \boldsymbol { a } _ { t } \mid \boldsymbol { s } _ { t } )$ ， $q _ { \pi } ( s , a )$ is expressed as follows:

$$
\begin{array} { l } { \displaystyle \mathrm { q } _ { \pi } \mathrm { ( s _ { t } , a _ { t } ) } = \mathrm { r } _ { \mathrm { s _ { t } , a _ { t } } } + \gamma \sum _ { s ^ { \prime } } p ( s _ { t + 1 } \mid s _ { t } , a _ { t } ) } \\ { \displaystyle \qquad \times \left[ \sum _ { \mathrm { a } _ { t + 1 } \in \mathrm { A } } \pi ( \mathrm { s } _ { \mathrm { t } + 1 } \mid \mathrm { a } _ { \mathrm { t } + 1 } ) \mathrm { q } _ { \pi } ( \mathrm { s } _ { \mathrm { t } + 1 } , \mathrm { a } _ { \mathrm { t } + 1 } ) \right] } \end{array}
$$

When both states and actions in a reinforcement learning task are continuous, the original Q-table is no longer sufficient for storing all the values of $\boldsymbol { q } ( s , a )$ . Therefore, neural networks are introduced to approximate the value function. This raises the question of how to effectively update the neural network to fit the desired value function,which is expressed as follows:

$$
\mathcal { T } \left( \omega \right) = \mathbb { E } \left[ \left( y - \hat { q } \left( s , a ; \omega \right) \right) ^ { 2 } | \left( s , a , r , s ^ { \prime } \right) \right]
$$

where $y$ denotes the true value estimate for a given state and action, while $\hat { q } ( s , a ; \omega )$ represents the approximation provided by the neural network,with $\omega$ being the network parameters.

The TD3 algorithm improves this process by introducing two Critic networks to evaluate the value function, effectively mitigating the errors caused by overestimation.Additionally, it incorporates a delayed update mechanism for the Actor network,and noise is added to the output of the Actor network, allowing it to explore a smaller region around the optimal action.The TD3 algorithm comprises six networks: Actor network, Target Actor network, Critic1 network, Target Critic1 network,Critic2 network,and Target Critic2 network.The value estimation is updated as follows:

$$
\begin{array} { c } { { y = r + \gamma \operatorname* { m i n } _ { i = 1 , 2 } \left[ q _ { \omega _ { i } ^ { \prime } } \left( s ^ { \prime } , \pi _ { \varphi ^ { \prime } } \left( s ^ { \prime } \right) + \epsilon \right) \right] } } \\ { { \epsilon \sim \mathrm { c l i p } ( N ( 0 , \sigma ) , - c , c ) } } \end{array}
$$

in which $\omega _ { 1 } ^ { \prime }$ and $\omega _ { 2 } ^ { \prime }$ represent the parameters of the Target Critic1 and Target Critic2 networks,respectively，while $\phi ^ { \prime }$ denotes the parameters of the Target Actor network.By substituting this expression into the previous equation and minimizing the error between the estimated and target values using gradient descent, the parameters of the Criticl and Critic2 networks are updated.The Actor network is updated using the Critic networks for evaluation, employing a gradient ascent algorithm to maximize the evaluation value,which is expressed as follows:

$$
\varphi _ { t + 1 } = \varphi _ { t } + \alpha _ { \varphi } \nabla _ { \varphi } \pi \left( s _ { t } ; \varphi _ { t } \right) \left( \nabla _ { \pi \left( s _ { t } \right) } q \left( s _ { t } , \pi \left( s _ { t } \right) ; \varphi _ { t + 1 } \right) \right)
$$

After updating the Actor and Critic networks, the corresponding parameters $\omega$ and $\phi$ are softly updated to their respective Target networks.The TD3 algorithm effectively addresses common challenges in reinforcement learning, significantly improving the performance and stability of the learning process.

# III.DESIGN OF TRAJECTORY TRACKING CONTROLLER

# A. Multi-phase training

Considering the practical operation of the ship and to achieve smoother movements,this paper defines the ship's actions in a continuous action space. These actions include two-dimensional information: the propeller rotation angle $\delta$ and the propeller rotation speed $n$ of the azimuth thrusters, represented as $A = \{ \delta , n \}$ . The state space design includes the distance error between the current and desired positions, the heading angle error,as well as the ship's surge velocity, sway velocity,and yaw angular velocity， denoted as $S \ =$ $\{ \Delta x , \Delta y , \Delta \psi , u , v , r \}$

The neural network structure of the TD3 algorithm follows the Actor-Critic fully connected architecture.The Actor network generates the ship's actions by inputting the current condition and outputting the speeds and orientation of the azimuth thrusters.The Critic network evaluates the action policy by inputting the ship's condition and outputting the value function corresponding to that states and actions.

The reward function is designed to minimize the trajectory deviation by measuring the proximity of the ship to the target trajectory. Using the LVS guidance strategy， the trajectory tracking task is divided into a series of control problems with a one-second interval.In each control interval, the deviations of the ship's current position from the desired position reflects the control accuracy. Although relying solely on position error can meet the control requirements,it may lead to an uneven control process,resulting in noticeable oscillations or deviations in the trajectory,which affects the overall smoothness and accuracy of the control. Considering the control smoothness,the controller incorporates the heading angle error as an auxiliary reward function.The smaller the error between the ship's heading and the desired heading calculated by the guidance rate,the smaller the penalty of the reward.In practice,the ship may not be able to follow the desired trajectory,as speed may decrease during turns.By converging the calculations of the two reward functions, the control performance of the ship will approach the desired trajectory. The reward function $R$ is defined as follows:

$$
\mathrm { R } = - \frac { \Delta \mathrm { x } } { 5 . 0 } - \frac { \Delta \mathrm { y } } { 5 . 0 } - \frac { \Delta \psi } { 1 0 0 . 0 }
$$

Since the TD3 algorithm is an online algorithm, samples are generated through continuous interaction between the agent and the environment and cannot be obtained in advance.The samples are determined by the current behavioral policy of the algorithm,which may be influenced by previously learned samples.Curriculum learning offers a method to start with simple tasks and gradually transition to more complex ones, thereby optimizing the deep reinforcement learning model incrementally by introducing more diverse training trajectories at different training phases. In implementation, the model receives different training datasets in each round, expanding from a single trajectory to multiple trajectories,allowing the model to learn more general features.This paper designs a self-paced function to evaluate the importance of each trajectory by assessing the reward, thereby determining the priority of each trajectory in training. The self-paced function is defined as follows:

![](images/20b3b68a7af87d183e0948a7dfdae411e26ff9b47457126b8867aa980638bcea.jpg)  
Fig.2: Trajectory tracking controller design based on TD3.

$$
V _ { i } ( \varepsilon ) = \left\{ \begin{array} { l l } { \frac { 1 } { N } , } & { e < 0 . 1 E } \\ { \frac { 0 . 9 \times r _ { \mathrm { m a x } } - r _ { i } } { \sum _ { j = 1 } ^ { N } ( 0 . 9 \times r _ { \mathrm { m a x } } - r _ { j } ) } , } & { e \geq 0 . 1 E } \end{array} \right.
$$

in which $V _ { i } ( \epsilon )$ represents the probability of selecting the $i$ th trajectory. $N$ denotes the total number of trajectories. $E$ represents the total number of training epochs. $R _ { i }$ is the latest reward value for the $i$ -th trajectory. $R _ { \mathrm { m a x } }$ represents the historical maximum reward value across all trajectories.This approach enables the agent to prioritize learning samples that are most beneficial for improving the current policy,reducing inefficiencies from repeated learning and avoiding over-fiting on a single trajectory.

# B. Controller design

The overall framework of the proposed trajectory tracking controller based on reinforcement learning is illustrated in Fig.2.During the training phase,different reference trajectories are introduced at different phases and solved using the TD3 algorithm to learn the optimal action selection given different tracking errors. Between different phases of training, the weights from the previous phase's network are used as initial weights.Considering the relay buffer is not inherited from the previous phase, the training trajectories in different phases must be reflected accordingly. In the control system, the Actor network is imported into the controller,and control commands are output.

# IV. SIMULATION RESULTS

# A. Training progress

The autonomous surface ship used in this training is "Qiuxin $\mathrm { N o } . 5 ^ { \prime }$ model-scaled tug[15]. The training is conducted in a static environment without external disturbances. The propeller rotation speed $n \in [ 3 0 0 , 6 0 0 ]$ revolutions per minute (RPM), and the range for propeller rotation angle $\delta \in [ - 3 5 ^ { \circ } , 3 5 ^ { \circ } ]$ degrees.The input was controlled on a 1-second cycle for the experiment ,which enables the control system to respond more quickly to adjust the ship's heading and speed to maintain stability and safety during navigation,and also prevents the control system from becoming overly sensitive due to excessively short command intervals.The hyperparameters used in the TD3 learning environment are listed in Table I.

TABLEI.HYPERPARAMETERSOFTHETD3LEARNING ENVIRONMENT.   

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>Hidden layer</td><td rowspan=1 colspan=1>3</td></tr><tr><td rowspan=1 colspan=1>Node</td><td rowspan=1 colspan=1>200-100-100</td></tr><tr><td rowspan=1 colspan=1>Epsilon steps</td><td rowspan=1 colspan=1>4000</td></tr><tr><td rowspan=1 colspan=1>ReplayBuffer size</td><td rowspan=1 colspan=1>256000</td></tr><tr><td rowspan=1 colspan=1>Batch size</td><td rowspan=1 colspan=1>128-256</td></tr><tr><td rowspan=1 colspan=1>Discount factor</td><td rowspan=1 colspan=1>0.99</td></tr><tr><td rowspan=1 colspan=1>Targetnetworkupdate</td><td rowspan=1 colspan=1>0.1</td></tr><tr><td rowspan=1 colspan=1>Exploration noise std</td><td rowspan=1 colspan=1>0.2</td></tr><tr><td rowspan=1 colspan=1>Policynoise std</td><td rowspan=1 colspan=1>0.2</td></tr><tr><td rowspan=1 colspan=1>Critic network&#x27;s learning rate in phase 1/2</td><td rowspan=1 colspan=1>5e-4/1e-5</td></tr><tr><td rowspan=1 colspan=1>Actor network&#x27;s learning rate in phase 1/2</td><td rowspan=1 colspan=1>1e-4/5e-5</td></tr></table>

The ship's initial coordinates are set to $( 0 , 0 )$ .The initial velocity is $0 \mathrm { m / s }$ ，The initial heading angle is $9 0 °$ . In phase 1,we use a 8-shape trajectory 1 as the training trajectory, as shown in Fig.3.The fluctuations in the reinforcement learning rewards observed around 25oo iterations are due to the neural network's attempt to escape local optima by adjusting the exploration rate.In phase 2, the learning difficulty is progressively increased based on the original training weights,with the training trajectories illustrated in Fig.3. During the training process, trajectories are randomly selected according to the self-paced function, emphasizing the learning of additional strategies while maintaining the original policy foundation. The changes of rewards in training are shown in Fig.4.It can be seen in Fig.4a that after 250O episodes, oscillations occurred due to the possibility that reinforcement learning may sometimes fall into local optima. By adjusting the exploration rate, the agent was able to escape these local optima. Eventually, the reward converged to approximately - 100.Fig. 4b illustrates the reward during the phase two of training. After applying the selection mechanism of the selfpaced function, the four trajectories,despite having different reward values initially,all converged to around -130.

![](images/1bf4bf6a73a89052607b10c25ead2b619e6a2c179b76a5a7a8caf14ebf460aa2.jpg)  
Fig.3:Training trajectories of different training phases

![](images/a1e96fcf6e2fb6b08a08f47e2a5d30e039bc4db6d839ecb1a0b0471bdb772244.jpg)  
Fig.4: Changes of rewards with different training phases.

# B. Control performance evaluation

The initial coordinates of the ship are set to $( 0 , 0 )$ ，with an initial speed of $0 \mathrm { m / s }$ and an initial heading angle of $6 0 ^ { \circ }$ .Two test trajectories are designed to evaluate the controller's ability to manage straight and curved trajectories.

Fig.5 shows the trajectory control performance of reference trajectory 1. It can be seen that after integrating multi-phase training,the ship follows the desired trajectory closely,with performance superior to the controller trained solely in phase one.With a single training phase, the maximum distance error is 9.87 meters,the average distance error is 2.93 meters,and the root mean square error is 3.48 meters.The maximum heading error is 75.68 degrees,the average heading error is 16.58 degrees,and the root mean square error is 11.84 degrees. With two training phases,the maximum distance error is 5.10 meters,the average distance error is 2.68 meters,and the root mean square error is 2.74 meters. The maximum heading error is 28.98 degrees, the average heading error is 7.86 degrees, and the root mean square error is 9.85 degrees.When tracking straight-lined part of the reference trajectory, the controller with two training phases outperforms the one trained with one phase in terms of both control effectiveness and stability. This implies that the proposed multi-phase training has enabled the neural network to effectively learn how to maintain the desired heading and speed. Fig. 6a and Fig. 6b respectively gives the changes of propeller rotation angles and propeller rotation speeds over time in trajectory 1 with two training phases.

![](images/7ab29e08c6211d88b200673230b65cca63e86bc5de93cea8a6758a54cfa1b0f4.jpg)  
Fig. 5: Trajectory control performance of reference trajectory 1.

![](images/2bf3bdf23a97954d2dfcb2c5f6317043c75e8d0f42017e07ac20b16cb9d3ee26.jpg)  
Fig. 6: Changes of control inputs in trajectory 1 with 2-phase training.

The second test trajectory involves tracking a virtual ship over a duration of 32O seconds,with the aim of testing control capabilities under trajectories of different curvatures. Fig.7 shows the trajectory control performance of reference trajectory 2,which consists of a series of curved sections.It is evident that for trajectory tracking of curves with different curvatures,the controller trained in phase two shows superior performance in control effectiveness and stability compared to the controller trained in phase one. With a single training phase,the maximum distance error is 6.O5 meters, the average distance error is 2.5O meters,and the root mean square error is 2.68 meters. The maximum heading error is 37.74 degrees, the average heading error is 8.31 degrees,and the root mean square error is 11.19 degrees.With two training phases, the maximum distance error is 4.49 meters, the average distance error is 2.62 meters,and the root mean square error is 2.65 meters.The maximum heading error is 28.7O degrees,the average heading error is 6.75 degrees,and the root mean square error is 8.28 degrees.When tracking curved part of the reference trajectory, although the improvement in distance error is limited, there is a significant advancement in heading control with two training phases.This also implies that multiphase training has enabled the neural network to effectively learn control strategies for varying curvatures.Fig. 8a and Fig.8b respectively gives the changes of the propeller rotation angles and the propeller rotation speeds over time in trajectory 2 with two training phases.

![](images/ca0ef510d8aba2a0d6e2388723f06f78046e6e645535dc00942b5bccddfeaa8f.jpg)  
Fig. 7: Trajectory control performance of reference trajectory 2.

![](images/128bfaf2d2b118c318d376a89ae109848d191b3939a40157e1970612c1181290.jpg)  
Fig.8: Changes of control inputs in trajectory 2 with 2-phase training.

![](images/84e8ac8e1d6e30ab950e3521d9877250c45e7299ffd31e236bc843bd82103868.jpg)  
Fig.9:Comparative evaluation of computation times in each control interval.

Fig.9 compares the computation time for calculating the optimal control actions in each control interval. It meets the requirement of a control sampling period of less than 1 second, making it acceptable for practical implementation.

# V.CONCLUSIONS AND FUTURE WORK

This paper proposes an autonomous surface ship trajectory tracking control method that combines the TD3 algorithm with curriculum learning. The TD3 algorithm is used for training optimal control policy,and a self-paced function is designed to select training trajectories. The trained neural network outputs the ship's control commands as a controller. Unlike reinforcement learning-based controllers,this method does not require extensive computational resources for optimization during the control phase.Simulation results show that the controller trained with the multi-phase strategy significantly outperforms traditional single-phase training methods in terms of stability and tracking accuracy. The proposed TD3-based controller exhibits better adaptability and learning capability.

Future work will expand this research in the following directions.Firstly,experiments will be conducted in real environments to further enhance the robustness and adaptability of the method. Secondly, the focus will be on how to effectively achieve precise control over different tasks with limited training data, thereby increasing the model's potential and practicality.

# REFERENCES

[1]M.H. A. Majid and M.R.Arshad.“Design of an autonomous surface vehicle (ASV) for swarming appli-cation".In: 2016IEEE/OES Autonomous Underwater Vehicles (AUV).2016, pp. 230-235.   
[2] Q.Wang,J. Zhang,Z.Lu,J.Pan,and G. Zong,"A Novel Fixed-timebased Unmanned Surface Vehicle Autonomous Berthing Sliding Mode Control,"in Proc.2024 7th Int. Symp.Autonomous Systems (ISAS), 2024, pp.1-6.   
[3] Y.Teng,Y.Liu,L.Wu, H. Wang,and Y. Zhang, "On Intellgent Ship Tracking Control Method Based on Hierarchical MPC," in Proc.2021 40th Chinese Control Conf.(CCC),2021, pp.2814-2819.   
[4] Y.Lei and X. Zhang,"Ship trajectory tracking control based on adaptive fast non-singular integral terminal sliding mode," Ocean Eng., vol. 311,p. 118975,2024.   
[5] M.Fu,T.Wang,and C.Wang, "Adaptive Neural-Based Finite-Time Trajectory Tracking Control for Underactuated Marine Surface Vessels With Position Error Constraint," IEEE Access,vol.7, pp.16309- 16322,2019.   
[6] Z. Shen, Y.Liu,H.Xue,Y.Hu,and Z.Liu,"H finite-time prescribed performance trajectory tracking control of MSVs with self-adjusting neural networks," Ocean Eng., vol.297,p.117016,2024.   
[7] H.Xiao,Y.Feng,M.Wu,and X.Gu, "Reinforcement learning-driven dynamic obstacle avoidance for mobile robot trajectory tracking,"Knowl.-Based Syst.，vol.297, p．111974，2024.Yuhei   
[8] Y.Higo,K. Goto,Y. Yamashita,and H. Koseki, "Development of trajectory-tracking maneuvering system for automatic berthing/unberthing based on double deep Q-network and experimental validation with an actual large ferry," Ocean Eng., vol. 287,p. 115750,2023.   
[9] S.Fujimoto,H. van Hoof,and D.Meger, "Addressing Function Approximation Error in Actor-Critic Methods,"in Proc.Int. Conf. Machine Learning (ICML),2018.   
[10]X. Shen,J. Zhang,Y.Wang,and Z.Wang,"Variable impedance control method for robot contact force based on TD3 algorithm," in Proc. China Autom. Congr. (CAC),2022,pp.2327-2332.   
[11] X. Zhao and S. Zheng,"Robot trajectory planning optimization algorithm based on improved TD3 algorithm," in Proc.Int. Conf. Intell. Commun.Netw.(ICN),2023, pp.281-285.   
[12] P.Li,Y.Wang,and Z.Gao,"Path planning of mobile robot based on improved TD3 algorithm,"in Proc.IEEE Int.Conf.Mechatronics Autom. (ICMA),2022,pp.715-720.   
[13] Y.Bengio,J.Louradour,R.Collobert,and J.Weston, "Curriculum learning," in Proc.26th Annu.Int.Conf.Mach.Learn. (ICML),Montreal,QC,Canada,2009,pp.41-48.   
[14] Y.Yin et al., "Autonomous navigation of mobile robots in unknown environments using off-policy reinforcement learning with curriculum learning,"Expert Syst.Appl.,vol.247,p.123202,2024.   
[15] X.You et al., "A novel model-based parameters estimation combining local optimization and global optimization of nonlinear ship models with physical experiment dataset,"arXiv preprint arXiv:2312.05644, 2023.[Online].Available: https://arxiv.org/ abs/2312.05644
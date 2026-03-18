# Cooperative path planning for USVs assembly task

Pen Yao   
College of Engineering   
Ocean University of China   
Qingdao, China   
yp@ouc.edu.cn Yating Lou   
College of Engineering   
Ocean University of China Qingdao, China   
lyt1234@stu.ouc.edu.cn Keqiao Wu   
College of Engineering   
Ocean University of China Qingdao, China   
wukeqiao@stu.ouc.edu.cn

Abstract—In recent years, with the gradual increase of human exploration and development of marine resources, unmanned surface vessel (USV) has shown great application prospects. In this paper, a distributed cooperative path planning method for USVs assembly task is proposed. First, a guidance vector field is constructed for local path planning based on the global path to guide USVs to avoid obstacles, and a reinforcement learning strategy is introduced for adaptive coefficient adjustment of the vector field. Then, the speed of each USV is regulated using the average consensus theory to satisfy the constraint of simultaneous arrival. Finally, simulation experiments are conducted to verify the feasibility and effectiveness of the proposed approach.

Index Terms—guidance vector field, path planning, deep reinforcement learning.

# I. INTRODUCTION

In recent years, with the implementation of unmanned technology in marine resource exploration and exploitation, unmanned surface vessel (USV) is showing great application prospects in both military and civilian fields with their advantages of low cost, high mobility, and high autonomy [1]. However, facing various complex environmental factors such as unstructured unknown obstacles at sea and local detection will greatly increase the difficulty of multi-USV system operations. This paper studies the cooperative path planning problem of multi-USV assembly tasks in complex marine environments, aiming to improve the autonomy and cooperative effect of the multi-USV system.

The assembly task requires multiple USVs to start from their initial positions and reach their individual target positions in the shortest possible time under various types of constraints such as obstacle avoidance, collision avoidance, and simultaneous arrival. This task includes single USV path planning and multi-USV assembly. When USV is sailing along the global path, avoidance is required for unknown obstacles, i.e. local variations on the global path. Kobayashi, Masato, and Motoi, Naoki [2] proposed a novel local path planning method based on the dynamic window approach (DWA) with virtual manipulators (DWV). The robot can avoid dynamic obstacles and generate safe paths that include non-straight lines and non-arc path lines. Li et al. [3] presented an improved artificial potential field (APF) based regression search (RS) method, which can very easily escape from local minima and oscillatory movements. The APF method is fast and can be used for local planning, but suffers from the problem of local minima [4]. In summary, the above methods are more suitable for simpler environment, while it is difficult to combine the requirements of computational efficiency and optimality in complex unstructured environments, resulting in great challenges for USV guidance safety.

Assembly entails the addition of further constraints such as collision avoidance and simultaneous arrival based on single USV path planning. To achieve collision avoidance among USVs, constraint equations can be added directly to the optimization problem [5], or other USVs can be used as virtual obstacles [6]. To achieve simultaneous arrival of USVs, a strict cooperative formation or cluster control strategy [7], [8] can be adopted, or a flexible path length or guidance speed adjustment strategy can be employed [9]. For example, in [10], the guidance speed was adjusted by average consensus theory, both of which satisfied the simultaneous arrival constraint in USV assembly. However, most of the existing studies are limited to cooperative path planning in small scenarios and static obstacles, lacking consideration of the local detection performance of sensors, communication delays, and other factors of USVs. This greatly increases the complexity of the USV’s cooperative path planning problem for assembly task and needs to be further investigated.

Based on the above analysis, this paper proposes a distributed cooperative path planning method for handling multi-USV assembly task. The null-space guidance vector field (NSGVF) algorithm is first proposed based on the pre-planned global paths to achieve local path planning for USV and achieve the effect of avoiding unknown obstacles in the environment. Then, a deep reinforcement learning strategy is introduced for adaptive adjustment of the coefficient of vector field. Finally, the average consensus theory [11] is used to regulate the guidance speed to achieve simultaneous arrival of multi-USV.

We construct the rest of the paper in the following order: Section II gives an overview of the problem for the multi-USV assembly task and the decomposition of the problem into two parts: single USV local path planning and multi-USV assembly. Section III presents local path planning based on the null-space guidance vector field. Section IV provides speed regulation based on average consensus theory. In Section V, we run simulations and give experimental results and analysis. Finally, Section VI concludes the paper.

# II. PROBLEM FORMULATION

The multi-USV assembly process requires single USVs to be able to navigate autonomously and avoid dynamic and static obstacles in the environment at all times while meeting inter-USV collision avoidance. In this paper, the problem is divided into two sub-problems: single-USV local path planning and multi-USV assembly.

# A. Single-USV Local Path Planning

For the path planning of a single USV, assume that the USV $v$ has obtained a global path $P = \{ p _ { 1 } , p _ { 2 } , . . . , p _ { k - 1 } , p _ { k } \}$ from the start point to the target point in the known sea as shown in Fig. 1. The USV $v$ follows a straight line segment $p _ { i } p _ { i + 1 } ( i = 1 , 2 , \dots , k - 1 )$ . However, considering factors such as possible unknown dynamic obstacles in the environment, additional local path planning is required to ensure that the generated path can be applied in USV path tracking.

![](images/3d5964932fd4104691442d180e5a2d1d78ec3dd120c52334db76a4ffc4d733fa.jpg)  
Fig. 1. Global Sea Map.

# B. Multi-USV Assembly

In this paper, a multi-USV system $V = \{ v _ { 1 } , v _ { 2 } , \ldots , v _ { n } \}$ based on a distributed framework is utilized. It is assumed that each USV must plan its own path according to the information from the environment or the detected obstacles. In addition, each USV should avoid other USVs as obstacles in the environment. It is also assumed that there is no communication delay between USVs since they can communicate with each other and share their positions in real-time. To achieve the assembly task, each USV must be regulated to navigate at a speed that satisfies the constraint of simultaneous arrival.

# III. LOCAL PATH PLANNING BASED ON NULL SPACE GUIDANCE VECTOR FIELD

# A. Modified Guidance Vector Field

In this paper, a global path is pre-planned using Glasius Bio-inspired Neural Network (GBNN) [12]. We utilize a modified guidance vector field (MGVF) based local path planning algorithm to simulate the flow field in two-dimensional environment to obtain smooth local paths.

The steps of the MGVF algorithm are as follows: after the target position is determined, the initial guidance vector field is first established without considering the obstacle environment. Then the influence of the obstacle on the initial guidance vector field is quantified and a modulation matrix is established. Then the initial guidance vector field is modified by the modulation matrix to obtain the MGVF in the obstacle environment. Finally, the planned path of the USV is obtained by iterative integration in the MGVF.

First, the initial guidance vector field is established using the target location as the sink point, and its guidance vector $\pmb { u } ( p )$ is defined as follows:

$$
\boldsymbol { \mathbf { \mathit { u } } } ( p ) = - \left[ \frac { V _ { 0 } ( x - x _ { d } ) } { d ( p , p _ { d } ) } \ \frac { V _ { 0 } ( y - y _ { d } ) } { d ( p , p _ { d } ) } \right] ^ { \mathrm { T } }
$$

where $V _ { 0 }$ denotes the navigation speed of the USV, $d ( p , p d )$ denotes the Euclidean distance between the USV’s current position $\boldsymbol { p } = [ x , y ] ^ { \mathrm { T } }$ and the target position $\boldsymbol { p _ { d } } = [ x _ { d } , y _ { d } ] ^ { \mathrm { T } }$ .

Then, assuming the presence of $K$ obstacles in the environment, the perturbation of the initial guidance vector field by the obstacles is quantified by the modulation matrix:

$$
M ( p ) = \sum _ { k = 1 } ^ { K } \omega _ { k } ( p ) M _ { k } ( p )
$$

where $\omega _ { k } ( p )$ denotes the weight coefficient of the k-th obstacle, and its value depends on the distance of the USV from the obstacle. In general, the further the USV is from an obstacle, the smaller the weight coefficient of that obstacle.

$M _ { k } ( p )$ denotes the modulation matrix for the k-th obstacle:

$$
\begin{array} { r } { M _ { k } ( p ) = I - \frac { n _ { k } ( p ) n _ { k } ( p ) ^ { \mathrm { T } } } { | I _ { k } ( p ) | ^ { \frac { 1 } { \rho _ { k } } } n _ { k } ( p ) ^ { \mathrm { T } } n _ { k } ( p ) } } \\ { + \frac { t _ { k } ( p ) n _ { k } ( p ) ^ { \mathrm { T } } } { | I _ { k } ( p ) | ^ { \frac { 1 } { \varepsilon _ { k } } } | t _ { k } ( p ) | | n _ { k } ( p ) | } } \end{array}
$$

where $\pmb { I }$ is a 2-order unit matrix; $T _ { k } ( p )$ is the surface equation of the k-th obstacle, ${ \pmb n } _ { k } ( p ) \ { \pmb t } _ { k } ( p )$ are the normal and tangential vectors to the surface of the obstacle respectively. The direction of $\scriptstyle t _ { k } ( p )$ is determined by the tangential direction $\theta _ { k }$ coefficient and there are two possibilities $\theta _ { k } = 0$ or $\theta _ { k } = \pi$

In (3), $\rho _ { k }$ and $\varepsilon _ { k }$ are defined as follows:

$$
\begin{array} { l } { \rho _ { k } = \rho _ { k } ^ { 0 } \cdot e x p \big [ 1 - \frac { 1 } { d ( p , p _ { d } ) d ( p , o _ { k } ) } \big ] } \\ { \varepsilon _ { k } = \varepsilon _ { k } ^ { 0 } \cdot e x p \big [ 1 - \frac { 1 } { d ( p , p _ { d } ) d ( p , o _ { k } ) } \big ] } \end{array}
$$

where $d ( p , o _ { k } )$ denotes the distance between the USV and the surface of the $\mathrm { k \Omega }$ -th obstacle. $\rho _ { k } ^ { 0 }$ and $\varepsilon _ { k } ^ { 0 }$ are constants greater than 0. $\rho _ { k }$ and $\varepsilon _ { k }$ represent the repulsive and tangential response coefficients for the $\mathrm { k \Omega }$ -th obstacle

The obtained modulation matrix $M ( p )$ is then used to obtain the desired modified guidance vector field:

$$
\overline { { { \pmb u } } } ( p ) = { \pmb M } ( p ) { \pmb u } ( p )
$$

Finally, the next way point of the USV is obtained by integrating the guidance vector:

$$
p _ { n e x t } = p + \overline { { { \bf u } } } ( p ) \Delta T
$$

where $\Delta T$ is the step length. A series of discrete waypoints are obtained by iteratively solving the above steps, and the lines are connected to form the path of the USV.

# B. Null-Space Guidance Vector Field

To solve unstructured obstacles, an NSGVF method for unknown obstacles is proposed in this paper [13]. After establishing the initial guidance vector field, the USV senses the local environment information through the mounted lidar sensors and builds a modulation matrix based on the point cloud data. The guidance vectors generated from the point cloud information are calculated and prioritized according to each modulation matrix; the final guidance vectors are derived using the null-space strategy to realize the bypass of the unknown obstacles and complete the path planning.

Assuming that a total of $k$ available point cloud data are received, the modulation matrix defined in (3) is improved by using $M _ { k } ( p )$ to denote the k-th modulation matrix.

$$
\begin{array} { r } { M _ { k } ( p ) = \pmb { I } - \frac { \pmb { n } _ { k } ( p ) \pmb { n } _ { k } ( p ) ^ { \mathrm { T } } } { ( e ^ { d _ { k } ( p ) } ) ^ { \frac { 1 } { \rho _ { k } } } \pmb { n } _ { k } ( p ) ^ { \mathrm { T } } \pmb { n } _ { k } ( p ) } } \\ { + \frac { \pmb { t } _ { k } ( p ) \pmb { n } _ { k } ( p ) ^ { \mathrm { T } } } { ( e ^ { d _ { k } ( p ) } ) ^ { \frac { 1 } { \varepsilon _ { k } } } | \pmb { t } _ { k } ( p ) | | \pmb { n } _ { k } ( p ) | } } \end{array}
$$

Then, combining (3) with (5) yields the total guidance vector:

$$
\overline { { \pmb { u } } } ( p ) = \sum _ { k = 1 } ^ { K } { \pmb { u } } _ { k } ( p )
$$

where ${ \pmb u } _ { k } ( \ b { p } )$ represents the guidance vector generated by the $\mathrm { k }$ -th point cloud information.

Finally, the guidance vectors are fused using a null-space strategy to obtain the final NSGVF:

$$
\overline { { \pmb { u } } } ( p ) = \pmb { u } _ { 1 } ( p ) + \sum _ { k = 2 } ^ { K } \biggl ( \prod _ { j = 1 } ^ { k - 1 } \Bigl ( I - \frac { { \pmb { u } } _ { j } ( p ) { \pmb { u } } _ { j } ( p ) ^ { \operatorname { T } } } { { \pmb { u } } _ { j } ( p ) ^ { \operatorname { T } } { \pmb { u } } _ { j } ( p ) } \Bigr ) \pmb { u } _ { k } ( p ) \biggr )
$$

As in (6), the next waypoint of the USV is obtained by integrating the guidance vector $\overline { { { \pmb u } } } ( \ b { p } )$ .

From (7), it can be seen that the modulation matrix is closely related to the repulsive response coefficient $\rho$ and tangential response coefficient $\varepsilon$ of each obstacle. Usually, the repulsive response coefficient affects the timing of USV avoidance while the tangential response coefficient affects the magnitude. In addition, the tangential direction coefficient $\theta$ affects the direction of USV avoidance. Therefore, different combinations of the abovementioned avoidance coefficients can be selected to obtain multiple paths. Therefore, these coefficients can be optimized to obtain the final USV path.

# C. Soft Actor Critic

As mentioned above, the repulsive response coefficient $\rho$ , tangential response coefficient $\varepsilon$ , and tangential direction coefficient $\theta$ largely determine the merit of the planning results. To improve the quality of the planned paths and to enhance the generalizability of the NSGVF algorithm, we use deep reinforcement learning method to achieve adaptive adjustment of the key coefficients of the NSGVF algorithm.

In this paper, the deep reinforcement learning framework of Soft Actor-Critic (SAC) is used, as shown in Fig. 2, with the pose of the USV and the sampled point cloud data as the state space, which is sampled at $5 ^ { \circ }$ intervals over a range of $1 0 0 ^ { \circ }$ in front of the USV. The state space is therefore defined as:

$$
\pmb { \mathcal { S } } = \left[ p ^ { \mathrm { T } } , \varphi ( p ) , ( p _ { d } - p ) ^ { \mathrm { T } } , d _ { 1 } , d _ { 2 } , \dots , d _ { 2 1 } \right]
$$

where $\varphi ( p )$ is the current heading angle of the USV, and $d _ { 1 } , d _ { 2 } , \ldots , d _ { 2 1 }$ denotes the distance information of point cloud of 21 groups.

The NSGVF’s obstacle avoidance coefficients corresponding to the 21 point cloud data are taken as the action space:

$$
\pmb { \mathcal { A } } = \left[ \rho _ { 1 } , \varepsilon _ { 1 } , \theta _ { 1 } , \rho _ { 2 } , \varepsilon _ { 2 } , \theta _ { 2 } , \dots , \rho _ { 2 1 } , \varepsilon _ { 2 1 } , \theta _ { 2 1 } \right]
$$

The reward function is defined as follows:

$$
\pmb { \mathcal { R } } = \omega _ { o b s } r _ { o b s } + \omega _ { a n g } r _ { a n g } + \omega _ { l e n } r _ { l e n }
$$

where $r _ { o b s }$ characterizes the distance of the USV to the surface of the obstacle, and the further the USV is from the obstacle, the greater the reward value will be. $r _ { a n g }$ indicates the amount of change in USV heading angle after performing NSGVF according to the current action, and the smaller the change in heading angle, the larger the reward can be. $r _ { l e n }$ indicates that the distance between the next waypoint planned after the execution of NSGVF and the target location, with smaller distance and greater reward value. $\omega _ { o b s }$ , $\omega _ { a n g }$ , $\omega _ { l e n }$ denote the weights of the corresponding reward terms of the reward function.

The USV is trained in simulation environment and the trained model of neural network is obtained after multiple iterations. The model can then adaptively adjust the obstacle avoidance coefficients required by the NSGVF according to the current state of the USV. In this way, the USV can achieve local path planning based on the NSGVF.

# IV. SPEED REGULATION BASED ON CONSENSUS THEORY

In this paper, a distributed multi-USV model is used, i.e. each USV plans its path separately based on the environment or detected obstacle information. In this paper, the navigation speed of each USV is adjusted according to the global and local paths so that the estimated time of arrival (ETA) of each USV converges to satisfy the constraint of simultaneous arrival.

In this paper, a first-order dynamic model of a stable control system is used to determine each control input:

$$
\dot { \tau _ { i } } = - \frac { k ( u _ { i } ^ { d } - u _ { i } ) } { u _ { i } } \tau _ { i }
$$

![](images/a4d4edb37772d2534172df98aa06d77d3037531a7afa75d4cc446b1232942052.jpg)  
Fig. 2. DRL framework.

Since the USV arrival time is to be regulated consistently in this paper, $s _ { i }$ is the estimated time of arrival for the USV $\tau _ { i }$ , i.e. $s _ { i } = \tau _ { i }$ . The $\dot { s } _ { i } = y _ { i }$ is known from (15), so the control input $y _ { i }$ is therefore obtained from (18) in the following form:

$$
y _ { i } = - \frac { k ( u _ { i } ^ { d } - u _ { i } ) } { u _ { i } } \tau _ { i }
$$

Combining (16) with (19) yields:

$$
u _ { i } ^ { d } = u _ { i } + \frac { u _ { i } } { k \tau _ { i } } \sum _ { j = 1 } ^ { N } a _ { i , j } ( \tau _ { i } - \tau _ { j } )
$$

$$
\boldsymbol { a } = \boldsymbol { k } ( \boldsymbol { u } ^ { d } - \boldsymbol { u } )
$$

where $u ^ { d }$ denotes the desired speed of the USV; $k$ is the inverse of the time constants of each state, respectively.

The information exchange relationship between $N$ USVs can be represented by a weighted directed graph $G \ =$ $( V , E , A )$ , where $V = \{ 1 , 2 , \dots , N \}$ is the set of vertices, each of which represents a USV; $E \subseteq \{ ( i , j ) : i , j \in V , i \neq j \}$ is the set of edges in the directed graph, where $e _ { i j } = ( i , j ) \in E$ denotes the direction of information transfer from the USV $v _ { i }$ to the USV $v _ { j }$ ; $\pmb { A } = [ a _ { i j } ] \in \mathbf { R } ^ { N \times N }$ is a weighted adjacency matrix, where each element $a _ { i j }$ denotes the weight of the communication connection between the $v _ { i }$ and the $v _ { j }$ . The Laplace matrix $\pmb { L }$ is defined to describe the connectivity of the network, where each element has the following form:

$$
l _ { i j } = \left\{ \begin{array} { l l } { \sum _ { i = 1 } ^ { N } a _ { i j } , } & { i = j } \\ { - a _ { i j } , } & { i \neq j } \end{array} \right.
$$

In the multi-USV system $G = ( V , E , A )$ , it is assumed that the state of each USV can be obtained using a 1-order dynamic model as follows:

$$
{ \dot { s _ { i } } } = y _ { i } , i \in V
$$

where $s _ { i }$ denotes the state of the USV $v _ { i } ; y _ { i }$ denotes the control input to the model.

To achieve consensus of state, the control input $y _ { i }$ is given by the following form:

$$
y _ { i } = - \sum _ { j = 1 } ^ { N } a _ { i j } ( s _ { i } - s _ { j } ) , i \in V
$$

In this paper, assuming that all USVs start sailing at moment $t ~ = ~ 0$ , the estimated time of arrival $\tau _ { i }$ for the USV $v _ { i }$ at moment $t$ can be defined as follows:

$$
\tau _ { i } = t + \frac { l _ { i } } { u _ { i } }
$$

where $l _ { i }$ is the length of the remaining path. Thus $l _ { i }$ denotes the remaining path length of the USV $v _ { i }$ , it is possible to obtain $i _ { i } = - u _ { i }$ . From (13) and (17), it follows that:

where $u _ { i } ^ { d }$ is the desired speed of the USV. By bringing the obtained speed into each USV, the problem of simultaneous assembly of multi-USV can be solved.

# V. SIMULATION

# A. Analysis of NSGVF Local Planning Results

In order to implement local path planning for USV, the SAC algorithm used in the NSGVF algorithm needs to be trained. In this paper, a simulation environment of size $5 0 0 \mathrm { m } \times 5 0 0 \mathrm { m }$ is built in MATLAB software, containing 32 obstacles whose positions, sizes, and shapes are randomly generated. The SAC training parameters are set as follows:

TABLE ISAC ALGORITHM TRAINING PARAMETERS  

<table><tr><td>Parameters</td><td>Value</td></tr><tr><td>Maximum number of training episodes</td><td>20000</td></tr><tr><td>Maximum step per episode</td><td>200</td></tr><tr><td>Sampling time</td><td>0.1s</td></tr><tr><td>Replay buffer</td><td>10000000</td></tr><tr><td>Weights of reward terms</td><td>Wobs=0.5,wang = 0.3,wlen = 0.2</td></tr></table>

Before starting training, the SAC algorithm does not have any priori information about the environment; after starting training, the agent is guided by the reward function to learn and gradually obtain the strategy that maximizes the cumulative reward. The change in cumulative reward for the training process of the SAC algorithm is shown in Fig. 3.

From the analysis of Fig. 3, it can be seen that at the beginning of training, due to the absence of a priori information about the environment, the agent continuously tries to make mistakes under the role of the initial strategy and obtains a low cumulative reward. As training proceeds, SAC constantly updates its strategy through learning, making the cumulative reward gradually increase; after about 2000 training iterations, SAC’s strategy has converged, allowing the agent to achieve maximum cumulative reward and stabilize within a certain range. At this point, the training is complete.

Once the SAC algorithm has been trained, the NSGVF algorithm can be applied to local path planning for the USV. It is assumed that there are unknown obstacles in the simulation environment of size $1 0 0 0 \mathrm { m } \times 1 0 0 0 \mathrm { m }$ , so in this case the USV needs to detect and avoid the unknown obstacles on the global path when performing local planning. Also, the path generated by the GBNN algorithm is taken as the global path. NSGVF algorithm is used to plan the local path of each USV. Fig. 4 shows the planned path of each USV.

![](images/08893853a67231323f43e5b97546571012d68f084d346f754f6ea7b4ee24b328.jpg)  
Fig. 3. The SAC training process.

# B. Analysis of USV Assembly Results

The experiment uses six USVs to verify the feasibility of the proposed method and assumes no unknown obstacles in the environment exist. The GBNN path is used as the global path and the global path of each USV is known. The NSGVF algorithm is used for local planning and the average consensus theory is used to adjust the guidance speed of the NSGVF so that each USV arrives at the same time. The experimental results are shown in Fig. 5.

In the above figure, each USV performs local path planning through the NSGVF algorithm, during which the average consensus theory is used to adjust the velocity magnitude so that the USVs can reach the target point simultaneously. The right part of Fig. 5 is a local zoomed-in view at the assembly location, showing the path of each USV as it approaches its respective target point. When approaching the target point, USV-4 is seen as an obstacle to USV-6 because it is close to the USV-4 and USV-4 is in front of USV-6, and USV-6 is also avoiding USV-4 as it approaches the target point. The remaining path, velocity, ETA, and control input for each USV changes during the assembly process as shown in Fig. 6.

Since the initial velocity of the USVs is $0 ~ \mathrm { m / s }$ , each USV is first accelerated in the velocity change, and the velocity is adjusted according to the average consensus theory when the velocity reaches $5 ~ \mathrm { m / s }$ , and is finally stable in a certain size range. In addition, the ETA curve of each USV is finally overlapped through the average consensus theory.

When unknown obstacles exist in the environment, the USV assembly experiment is conducted again with the same initial conditions as when there are no-unknown obstacles, and the experimental results are obtained as shown in Fig. 7.

Similar to the USV assembly results in the environment without unknown obstacles, USV-2 is closer to USV-1 as it approaches its target point and therefore generates a leftward avoidance behavior according to NSGVF to avoid collision with USV-1. USV-6 also generates a leftward avoidance behavior to avoid USV-4. In addition, each USV also avoids unknown obstacles based on point cloud data through the NSGVF algorithm.

![](images/0a4f163250836061bb96f8e359121a8d9de323ba7791d4c3b11b5731473bfb29.jpg)  
Fig. 4. Paths planned for 6 USVs.

![](images/125bba833dfac69f9b3083fb925f90f17db92d628c7b45ff113e716f1d15d820.jpg)  
Fig. 5. Multi-USV assembly results.

# VI. CONCLUSION

This paper addresses path planning in the multi-USV assembly task. Firstly, the NSGVF local path planning method is proposed and then combined with the SAC algorithm in deep reinforcement learning. The local planning method adjusts its obstacle avoidance coefficients by using the point cloud data returned from the lidar so that the USVs can avoid unknown obstacles and navigate in the specified direction. Secondly, the average consensus theory is used to adjust the navigational velocity of each USV to meet the constraint of simultaneous arrival. Finally, the experimental results show that the NSGVF local planning method can make the USVs avoid unknown obstacles on the global path smoothly and generate feasible local paths; the average consensus theory can adjust the navigational speed of the USVs, and finally make the estimated arrival time of the USVs be equal to achieve the USV assembly task.

![](images/83910b5aee20be65bd82e5c414f2ab75bfa84be416d87fd70eaedcdfed924276.jpg)  
Fig. 6. The status of each USV.

![](images/48c6b8e40e82f741b24a586c5bfd6089dc05454c961cf4245498c499baf7b284.jpg)  
Fig. 7. Multi-USV assembly results in unknown obstacle environment.

In future studies, we will further improve the kinematic model, considering the perturbation of USV by factors such as ocean currents in the marine environment, to make the proposed method more robust.

# REFERENCES

[1] J. E. Manley, ”Unmanned surface vehicles, 15 years of development,” OCEANS 2008, Quebec City, QC, Canada, 2008, pp. 1-4, doi: 10.1109/OCEANS.2008.5152052.   
[2] M. Kobayashi and N. Motoi, ”Local Path Planning: Dynamic Window Approach With Virtual Manipulators Considering Dynamic Obstacles,” in IEEE Access, vol. 10, pp. 17018-17029, 2022, doi: 10.1109/AC-CESS.2022.3150036.   
[3] G. Li, A. Yamashita, H. Asama and Y. Tamura, ”An efficient improved artificial potential field based regression search method for robot path planning,” 2012 IEEE International Conference on Mechatronics and Automation, Chengdu, China, 2012, pp. 1227-1232, doi: 10.1109/ICMA.2012.6283526.   
[4] P. Yao, Z. Xie, ”Autonomous obstacle avoidance method for AUV based on modified guidance vector fields,” in Journal of Automation, 2020, 46(8): 1670-1680.   
[5] Gheneti, B. H. (2019). Reconfigurable Autonomous Surface Vehicles: perception and trajectory optimization algorithms (Doctoral dissertation, Massachusetts Institute of Technology).   
[6] P. Svec et al., ”Dynamics-aware target following for an autonomous surface vehicle operating under COLREGs in civilian traffic,” 2013 IEEE/RSJ International Conference on Intelligent Robots and Systems, Tokyo, Japan, 2013, pp. 3871-3878, doi: 10.1109/IROS.2013.6696910.   
[7] Bibuli, M., Singh, Y., Sharma, S., Sutton, R., Hatton, D., Khan, A. (2018). A two layered optimal approach towards cooperative motion planning of unmanned surface vehicles in a constrained maritime environment. Ifac-Papersonline, 51(29), 378-383.   
[8] Z. Qin, Research on unmanned surface boat motion control and cluster coordination planning methods. Heerbin: Harbin Engineering University.   
[9] P. Yao, Z. Zhao and Q. Zhu, ”Path Planning for Autonomous Underwater Vehicles With Simultaneous Arrival in Ocean Environment,” in IEEE Systems Journal, vol. 14, no. 3, pp. 3185-3193, Sept. 2020, doi: 10.1109/JSYST.2019.2937346.   
[10] Yao, P., Qi, S. Obstacle-avoiding path planning for multiple autonomous underwater vehicles with simultaneous arrival. Sci. China Technol. Sci. 62, 121–132 (2019).   
[11] W. Ren, R. W. Beard and E. M. Atkins, ”Information consensus in multivehicle cooperative control,” in IEEE Control Systems Magazine, vol. 27, no. 2, pp. 71-82, April 2007, doi: 10.1109/MCS.2007.338264.   
[12] P. Yao, K. Wu and Y. Lou, ”Path Planning for Multiple Unmanned Surface Vehicles Using Glasius Bio-Inspired Neural Network With Hungarian Algorithm,” in IEEE Systems Journal, doi: 10.1109/JSYST.2022.3222357.   
[13] P. Yao, K. Wu, (2022, March). Obstacle Avoidance for AUV Based on Null Space Modified Guidance Vector Field and Fuzzy Coefficient Regulator. In Proceedings of 2021 International Conference on Autonomous Unmanned Systems (ICAUS 2021) (pp. 1558-1567). Singapore: Springer Singapore.
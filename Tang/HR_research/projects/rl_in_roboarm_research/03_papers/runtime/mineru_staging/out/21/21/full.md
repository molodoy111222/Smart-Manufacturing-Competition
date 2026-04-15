# Control of Continuum Manipulators with Shape Constraints via Deep Reinforcement Learning

Nima Maghooli, Omid Mahdizadeh, Mohammad Bajelani, and S. Ali A. Moosavian

Center of Excellence in Robotics and Control, Advanced Robotics and Automated Systems (ARAS) Department of Mechanical Engineering, K. N. Toosi University of Technology, Tehran, Iran

Emails: nima.maghooli@ut.ac.ir, omid.mahdizadeh@email.kntu.ac.ir, bajelani@email.kntu.ac.ir, moosavian@kntu.ac.ir

Abstract — Continuum robots, while versatile for handling complex tasks, present significant challenges in control system design. This paper introduces a novel framework that integrates position and orientation control laws to address shape constraints effectively. Specifically, a Deep Reinforcement Learning (DRL) strategy is proposed to facilitate trajectory tracking within the desired orientation. To ensure safety, the framework directly controls the end-effector's position and orientation in the workspace, avoiding unsafe zones. A centralized control law, the Modified Transpose Jacobian (MTJ), is employed to resolve the robot's redundancy without relying on inverse kinematics. The proposed approach is validated through simulations on a Tendon-Driven Continuum Robot (TDCR), demonstrating superior performance compared to similar learning-based controllers.

Keywords — Continuum Manipulators, Shape Constraints, Position and Orientation Control, Deep Reinforcement Learning

# I. INTRODUCTION

The control of continuum robots has garnered significant attention in recent years due to their unique ability to adapt to complex environments. These robots, often referred to as soft robots, are characterized by their continuous structure and flexible movement, which make them ideal candidates for applications in areas such as minimally invasive surgery, industrial automation, and space exploration. However, the inherent complexity in modeling and controlling continuum robots has made their efficient control a challenging task. Traditional control techniques often struggle to deal with the high degrees of freedom and the continuous nature of these systems. As a result, researchers have turned to advanced techniques such as Reinforcement Learning (RL) to address these challenges. This research introduces an innovative method for controlling continuum robots using deep reinforcement learning, with the goal of overcoming shape constraints. An overview of the problem being addressed and the performance of the designed control system is illustrated in Figure 1.

Reinforcement Learning (RL), a powerful machine learning approach, has shown promise in controlling continuum robots, particularly in scenarios where traditional model-based control methods are insufficient. RL algorithms enable robots to learn optimal control policies through interaction with their environment, thereby bypassing the need for explicitly programmed models of the robot's dynamics. Recent studies have demonstrated the effectiveness of RL in continuum robot control across various applications, including trajectory tracking, obstacle avoidance, and path planning [1-3]. For example, in [4], the authors employed

Deep Deterministic Policy Gradient (DDPG) for controlling a planar continuum robot, leveraging forward and velocity kinematics to efficiently navigate from an initial point to a goal point. Similarly, in [5], a novel Axis-space frameworkbased Deep RL method was proposed to improve convergence speed and accuracy in controlling a cable-driven soft continuum robot.

![](images/357711fdb8765c5b2f68d71bc5cabba2f33dea0308f88324f2aedb29b29415db.jpg)  
Fig. 1. Continuum manipulator with shape constraints.

Despite these advancements, several challenges remain. A major obstacle is the high dimensionality of the state and action spaces in continuum robots, which often leads to slow convergence and suboptimal performance in traditional RL approaches. To address this, various modifications to existing RL algorithms have been proposed. For instance, in [6], a study on hybrid RL control strategies highlighted the potential of combining model-based methods with RL to improve both convergence speed and control accuracy in soft continuum robots. Moreover, in [7], the authors explored the impact of different reward functions on the performance of RL algorithms, emphasizing the importance of reward design in achieving efficient control.

Recent developments have also focused on expanding the range of tasks that RL-based systems can handle. In [8], the authors presented a novel RL controller for a soft robot actuated by pneumatic chambers, showcasing the ability to learn complex 3D trajectories. This paper underscores the importance of RL in controlling robots with intricate deformation dynamics, such as soft robotic fish, where the challenge lies in controlling both the movement and shape of the robot simultaneously. Further, [9] introduced ELFNet, a model-free RL method that demonstrated improved performance over other algorithms such as SAC, allowing for real-world application in 3D continuum robot control. This study provides strong evidence that RL can be applied directly to real continuum robots without the need for simulationbased pre-training, thereby reducing the gap between simulation and real-world applications.

Furthermore, recent work has also examined the use of RL in a wide variety of soft robots. In [10], a soft robotic fish, actuated by artificial muscles, was modeled and controlled using visual learning-based methods, marking an important step in integrating vision with reinforcement learning to achieve effective locomotion. Similarly, [11] proposed an intelligent controller based on Fuzzy Reinforcement Learning (FRL) for trajectory tracking of a tendon-driven continuum robot, showcasing the controller's ability to handle changes in friction and inertia, which are common challenges in soft robot control.

This research significantly contributes to enabling the MTJ controller to achieve precise trajectory tracking under shape constraints. By leveraging reinforcement learning as an optimal adaptive gain-tuning system, the proposed approach reduces training time by focusing on parameter optimization within a predefined framework. This results in a robust and lightweight controller, well-suited for real-world applications, minimizing instability issues while providing adaptable gains for accurate task-space trajectory tracking.

The paper is organized as follows: The Introduction provides an overview of the study's motivation, background, and relevance, highlighting the need for learning-based control strategies for tendon-driven continuum robots. The Preliminary Materials section presents the development of the simulation model and the design elements of the control system, including the Jacobian matrix. The Proposed Learning-based Controller section details the integration of the MTJ control strategy with the DDPG algorithm, enabling the TDCR to track desired trajectories while adhering to shape constraints. The Obtained Results section showcases the learning outcomes and simulation results, offering a detailed performance comparison between the proposed method and a similar approach using a Fuzzy Inference System (FIS). Finally, the Conclusions section summarizes the study’s key findings, outlines its contributions to the field, and suggests directions for future research.

# II. PRELIMINARY MATERIALS

This section presents the foundational prerequisites for the controller design. Integrated position and orientation control is achieved by distributing forces and mapping them from the workspace to the joint space through the linear and angular Jacobian matrices. These matrices are derived from the forward kinematics equations, which are specifically formulated for tendon-driven continuum robots modeled under the Piecewise Constant Curvature (PCC) assumption [12, 13].

# A. Forward Kinematics Equations

The transformation matrix for the sub-segments of a continuum robot forms the basis of the forward kinematics equations. By expressing the configuration space variables $( s , \kappa , \phi )$ in terms of the joint space variables $( L )$ , the transformation matrix is obtained to determine the position and orientation of each sub-segment as follows:

$$
\pmb { T } ( \pmb { L } ) = \left[ \begin{array} { l l } { \pmb { \mathcal { R } } ( \pmb { L } ) } & { \pmb { \mathcal { X } } ( \pmb { L } ) } \\ { \mathbf { 0 } _ { 1 \times 3 } } & { \quad 1 } \end{array} \right]
$$

In this matrix, $x$ represents the position vector of the related sub-segment in the workspace, $\mathbfcal { R }$ is the corresponding rotation matrix, and $\pmb { L }$ is the vector of the robot's joint space variables. The transformation matrices for individual subsegments are sequentially multiplied to compute the transformation matrix for each segment. By imposing the coupling conditions between segments, the position and orientation of the end-effector relative to the inertial frame are determined.

# B. Linear Jacobian Matrix

The linear Jacobian matrix establishes the mapping ${ \dot { \pmb x } } =$ $J _ { L } \dot { \pmb { L } }$ at the velocity level, where $\dot { x }$ is the linear velocity vector of the end-effector in the workspace, and $\dot { \pmb { L } }$ is the vector of joint space velocities. The elements of the linear Jacobian matrix are computed using partial derivatives as follows:

$$
\begin{array} { c } { \displaystyle { J _ { n m } = \frac { \partial \mathcal { X } _ { n } } { \partial L _ { m } } } } \\ { \displaystyle n \in \{ 1 , \dots , \dim ( \mathcal { X } ) \} , \ m \in \{ 1 , \dots , \dim ( L ) \} } \end{array}
$$

# C. Angular Jacobian Matrix

The angular Jacobian matrix defines the mapping ${ \pmb \Omega } =$ $J _ { A } { \dot { \pmb { L } } }$ at the velocity level, where $\pmb { \it { \Omega } } \pmb { \it { \Omega } } \pmb { \it { \Omega } } \pmb { \it { \Omega } } \pmb { \it { \Omega } } \pmb { \it { \Omega } }$ is the angular velocity vector of the end-effector in the workspace. Assuming that the rotation matrix describing the orientation of the end-effector relative to the inertial frame is known, the components of the angular velocity vector are related to the rotation matrix as follows:

$$
\dot { R } R ^ { T } = \left[ \begin{array} { c c c } { 0 } & { - \Omega _ { z } } & { \Omega _ { y } } \\ { \Omega _ { z } } & { 0 } & { - \Omega _ { x } } \\ { - \Omega _ { y } } & { \Omega _ { x } } & { 0 } \end{array} \right]
$$

The derivative of the rotation matrix is computed using the Kronecker product as:

$$
\frac { d \pmb { \mathcal { R } } ( L ) } { d t } = \frac { \partial \pmb { \mathcal { R } } ( L ) } { \partial L } ( \pmb { I _ { n } } \otimes \dot { L } )
$$

Subsequently, the components of the angular velocity vector are expressed in terms of the joint space variables and velocities $( r = f ( L ) )$ as follows:

$$
\begin{array} { r } { \Omega _ { x } = \dot { r } _ { 3 1 } r _ { 2 1 } + \dot { r } _ { 3 2 } r _ { 2 2 } + \dot { r } _ { 3 3 } r _ { 2 3 } } \\ { \Omega _ { y } = \dot { r } _ { 1 1 } r _ { 3 1 } + \dot { r } _ { 1 2 } r _ { 3 2 } + \dot { r } _ { 1 3 } r _ { 3 3 } } \\ { \Omega _ { z } = \dot { r } _ { 2 1 } r _ { 1 1 } + \dot { r } _ { 2 2 } r _ { 1 2 } + \dot { r } _ { 2 3 } r _ { 1 3 } } \end{array}
$$

From this equation, the elements of the angular Jacobian matrix are derived using partial derivatives.

$$
\begin{array} { c } { \displaystyle { J _ { A _ { n m } } = \frac { \partial \varOmega _ { n } } { \partial \dot { L } _ { m } } } } \\ { \displaystyle { n \in \{ 1 , \dots , d i m ( \varOmega ) \} , m \in \left\{ 1 , \dots , d i m \big ( \dot { L } \big ) \right\} } } \end{array}
$$

Using the above formulations, the linear and angular Jacobian matrices for the robot's end-effector can be computed. These matrices will serve as critical components in the subsequent controller design.

# III. PROPOSED LEARNING-BASED CONTROLLER

This section describes the methodology for the integrated control of the position and orientation of the end-effector of a tendon-driven continuum robot. The robot discussed here consists of two segments, each equipped with three tendons, allowing six independent coordinates to be controlled in the workspace. In this study, these coordinates correspond to the position and orientation of the robot's end-effector. The control strategy for these components is detailed below.

# A. Orientation Control

To control the orientation of the end-effector, the orientation error is defined based on the rotation matrix as follows:

$$
\pmb { e } _ { \pmb { \mathcal { R } } } = \pmb { \mathcal { R } } _ { d e s } \times \pmb { \mathcal { R } } _ { a c t } ^ { T }
$$

Subsequently, this error is described in the workspace using the equivalent axis–angle representation of rotation:

$$
\begin{array} { c } { { \theta = \cos ^ { - 1 } \left( { \displaystyle \frac { t r a c e ( { \pmb e } _ { \mathcal R } ) - 1 } { 2 } } \right) } } \\ { { { } } } \\ { { { \hat { s } = \displaystyle \frac { 1 } { 2 \sin ( \theta ) } \left[ { \pmb e } _ { R _ { 1 3 } } - { \pmb e } _ { R _ { 2 3 } } \right] } } } \\ { { { } } } \end{array}
$$

In these equations, $\hat { \pmb S }$ and $\theta$ represent the equivalent axis and angle for the rotation matrix. The orientation error in the workspace $( e _ { \theta } )$ is computed as follows:

$$
\pmb { e } _ { \theta } = \theta \hat { \pmb { s } } = [ \theta s _ { x } \quad \theta s _ { y } \quad \theta s _ { z } ] ^ { T } = [ \theta _ { x } \quad \theta _ { y } \quad \theta _ { z } ] ^ { T }
$$

Using this vector, a centralized controller in the workspace is designed to minimize the orientation error. With the angular Jacobian matrix, the control effort (tendon tensions) is computed as follows:

$$
\pmb { T } _ { \pmb { \theta } } = { \pmb { J } _ { \pmb { A } } } ^ { T } \pmb { \mathcal { F } } _ { \pmb { \theta } }
$$

In this equation, $\mathcal { F } _ { \theta } = [ n _ { x } \quad n _ { y } \quad n _ { z } ]$ is the vector of generalized forces in the workspace, generated by an arbitrary controller $( { \mathcal { C } } _ { A } )$ . The general form of this variable is expressed as follows:

$$
\pmb { \mathcal { F } } _ { \pmb { \theta } } = \mathcal { C } _ { A } ( \pmb { e } _ { \theta } )
$$

# B. Position Control

To control the position of the end-effector, the position error is defined based on the desired and actual position vectors as follows:

$$
\pmb { e } _ { x } = \pmb { \mathcal { X } } _ { d e s } - \pmb { \mathcal { X } } _ { a c t }
$$

Using this vector, a centralized controller in the workspace is designed to minimize the position error. With the linear Jacobian matrix, the control effort (tendon tensions) is computed as follows:

$$
\pmb { T } _ { x } = { \pmb { J } _ { L } } ^ { T } \pmb { \mathcal { F } } _ { x }
$$

In this equation, $\pmb { \mathcal { F } } _ { x } = [ f _ { x } \quad f _ { y } \quad f _ { z } ]$ is the vector of generalized forces in the workspace, generated by an arbitrary controller $( \mathcal { C } _ { L } )$ . The general form of this variable is expressed as follows:

$$
\pmb { \mathcal { F } } _ { x } = \mathcal { C } _ { L } ( \pmb { e } _ { x } )
$$

To illustrate the determination of the structures $\mathcal { C } _ { L }$ and $\mathcal { C } _ { A }$ , the use of a PID controller is considered. In this case, the generalized forces in the workspace are calculated as follows:

$$
\left[ \begin{array} { l } { \boldsymbol { \mathcal { F } } _ { x } } \\ { \boldsymbol { \mathcal { F } } _ { \theta } } \end{array} \right] = \left[ \begin{array} { l } { \boldsymbol { \mathcal { C } } _ { L } ( \boldsymbol { e } _ { x } ) } \\ { \boldsymbol { \mathcal { C } } _ { A } ( \boldsymbol { e } _ { \theta } ) } \end{array} \right] = \left[ K _ { P } \boldsymbol { e } _ { t } + K _ { I } \int \boldsymbol { e } _ { t } d t + K _ { D } \dot { \boldsymbol { e } } _ { t } \right] , \boldsymbol { e } _ { t } = \left[ \begin{array} { l } { \boldsymbol { e } _ { x } } \\ { \boldsymbol { e } _ { \theta } } \end{array} \right]
$$

$$
\begin{array} { r } { \boldsymbol { K } _ { i } = \left[ \begin{array} { c c c c c c c } { ( k _ { i } ) _ { x } } & { 0 } & { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { ( k _ { i } ) _ { y } } & { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { ( k _ { i } ) _ { z } } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { ( k _ { i } ) _ { \theta _ { x } } } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { ( k _ { i } ) _ { \theta _ { y } } } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { 0 } & { ( k _ { i } ) _ { \theta _ { z } } } \end{array} \right] } \end{array}
$$

$$
i = P , I , D
$$

The block diagram of the proposed controller is presented in Figure 2. The steps for designing the Modified Transpose Jacobian (MTJ) controller with online gain-tuning via deep reinforcement learning are outlined in [14]. For comparison, the results of this controller are evaluated against a similar structure employing a fuzzy inference system [15].

![](images/89dad024e9382e5094ac81f83a97be95ff40e9e73d3e4f171aacba183f886f0c.jpg)  
Fig. 2. Block diagram of the proposed learning-based controller.

# IV. OBTAINED RESULTS

This section presents the obtained results during the learning process and evaluates the performance of the proposed controller in a simulation environment. Figure 3 compares the average sum of discounted rewards obtained by the actor network with the value function estimated by the critic network (i.e., the estimated discounted cumulative longterm reward). This comparison demonstrates the learning agent's effectiveness in estimating the optimal policy. As shown in this figure, the value function estimated by the critic network stabilizes after approximately 4000 episodes, indicating that the expected return of rewards per episode has converged. Similarly, the average rewards graph reveals that, after around 5000 episodes, the actor network successfully identifies the optimal policy, as the average sum of discounted rewards closely matches the critic network's output, representing the expected cumulative reward per episode.

![](images/b505017c4e8ab0a02398c1a0cb35c769e5be5a3c0d8085cbc6e8e9435a2812a6.jpg)  
Fig. 3. Comparison of the average sum of discounted rewards with the value function estimated by the critic network.

To assess the integrated position and orientation control strategy, a reference trajectory and desired orientation for the end-effector are defined. By adjusting the orientation, the robot's shape is modified to meet shape constraints. The desired orientation is represented using Euler angles (ZYZ Euler sequence), and the corresponding rotation matrix $\left( \mathcal { R } _ { d e s } \right)$ is derived from these angles. If $\alpha$ is the yaw angle and $\beta$ the pitch angle, while assuming the roll angle $( \gamma )$ is free, the rotation matrix is computed as follows:

$$
\pmb { \mathcal { R } } _ { d e s } = \pmb { \mathcal { R } } _ { Z ^ { \prime } Y ^ { \prime } } ( \alpha , \beta ) = \left[ \begin{array} { c c c } { c \alpha c \beta } & { - s \alpha } & { c \alpha s \beta } \\ { s \alpha c \beta } & { c \alpha } & { s \alpha s \beta } \\ { - s \beta } & { 0 } & { c \beta } \end{array} \right]
$$

By specifying the yaw $( \alpha )$ and pitch $( \beta )$ angles, the desired orientation of the end-effector is determined. A simple circular trajectory in the horizontal plane is designed for the endeffector to illustrate the controller’s ability to reshape the robot. The obtained results are presented in the following. Figure 4 compares the root mean square error (RMSE) of the three components of the position error in the workspace. The reinforcement learning-based strategy outperforms the fuzzy inference system across all components.

![](images/44f53387d05429c1af3ef04626d5b50fe4faf903cbfcc65d6df16e06dc4836a4.jpg)  
Fig. 4. Comparison of position error in trajectory tracking.

Figure 5 provides a similar comparison for the RMSE of the orientation error components. Here again, reinforcement learning demonstrates superior performance over the fuzzy inference system.

![](images/88cf69f5af9d1178e4aa21d6297608d3f0451751eefa6feb7ea77b9241587921.jpg)  
Fig. 5. Comparison of orientation error in trajectory tracking.

Figure 6 compares tendon tensions for both control strategies. Both of them maintain positive tendon tensions at all times, reflecting effective operation in the null space of the Jacobian matrix. Notably, during curvature changes (i.e., between 2.36 and 3.93 seconds, when the pitch angle changes from 0 to 30 degrees), reinforcement learning achieves smooth tension adjustments without oscillations, whereas the fuzzy inference system introduces noticeable oscillations.

![](images/d0bf9ef0ca57b53b99d482ae7be6e39ba2934cefa3cfa614b0b428ca5ef0ac08.jpg)  
Fig. 6. Comparison of tendon tensions variation in shape-changing.

Figure 7 illustrates the robot’s movement at 15 distinct moments in the presence of two obstacles in the workspace. From moments 1 to 9, the robot follows the desired trajectory with a pitch angle of 0 degrees. Between moments 10 and 13, the pitch angle changes to 30 degrees, leading to a noticeable reconfiguration of the robot. In moments 14 and 15, as the pitch angle returns to 0 degrees, the robot's configuration reverts to its original shape. A key observation is the direct influence of the end-effector's orientation on the robot's configuration. Adjusting the orientation allows the curvature direction of the segments to be altered. This capability represents a significant advancement toward the development of shape control for continuum robots in the workspace.

![](images/28860254ffedba7290f4131c72572abf4a9cfafddaa864b00b53918da3ae9473.jpg)  
Fig. 7. Illustrative results for the shape-changing during the trajectory tracking.

# V. CONCLUSIONS

# REFERENCES

This paper presented an integrated position and orientation control strategy for continuum robots, designed to reshape their configuration in the presence of shape constraints. A key feature of the proposed approach was its independence from inverse kinematics and redundancy resolution, relying instead on trajectory tracking and the desired end-effector orientation. This method demonstrated versatility and potential for extension to other robotic arms. In real-world applications, continuum robots have garnered significant attention due to their high adaptability in constrained environments. The proposed method was developed to maximize the potential of these robots. A simulation example was provided to demonstrate the effectiveness of the strategy. The results, with the RMSE of less than 0.02 meters for position and less than 0.03 radians for orientation, validated the efficacy of this approach. Future work will focus on force and impedance control to facilitate effective interaction between the robot and its working environment.

[1] S. Djeffal, M. R. Morakchi, A. Ghoul, and T. C. Kargin, “DDPG-based reinforcement learning for controlling a spatial three-section continuum robot,” Franklin Open, vol. 6, p. 100077, Mar. 2024, doi: 10.1016/J.FRAOPE.2024.100077.

[2] A. Mazumder, “Reinforcement Learning Based Controller for a Soft Continuum Robot,” Proceedings of the 8th International Conference on Big Data, Knowledge and Control Systems Engineering, BdKCSE 2023, 2023, doi: 10.1109/BDKCSE59280.2023.10339746.

[3] D. Jiang, Z. Cai, Z. Liu, H. Peng, and Z. Wu, “An Integrated Tracking Control Approach Based on Reinforcement Learning for a Continuum Robot in Space Capture Missions,” J Aerosp Eng, vol. 35, no. 5, p. 04022065, Jun. 2022, doi: 10.1061/(ASCE)AS.1943-5525.0001426.

[4] T. C. Kargin and J. Kołota, “A Reinforcement Learning Approach for Continuum Robot Control,” Journal of Intelligent and Robotic Systems: Theory and Applications, vol. 109, no. 4, pp. 1–14, Dec. 2023, doi: 10.1007/S10846-023-02003-0/METRICS.

[5] D. Wei, J. Zhou, Y. Zhu, J. Ma, and S. Ma, “Axisspace framework for cable-driven soft continuum robot control via reinforcement learning,” Communications Engineering 2023 2:1, vol. 2, no. 1, pp. 1–9, Sep. 2023, doi: 10.1038/s44172-023-00110- 2.

[6] X. Wang, Y. Li, and K. W. Kwok, “A Survey for Machine Learning-Based Control of Continuum Robots,” Front Robot AI, vol. 8, p. 730330, Sep. 2021, doi: 10.3389/FROBT.2021.730330/BIBTEX.

[7] J. Kołota and T. C. Kargin, “Comparison of Various Reinforcement Learning Environments in the Context of Continuum Robot Control,” Applied Sciences 2023, Vol. 13, Page 9153, vol. 13, no. 16, p. 9153, Aug. 2023, doi: 10.3390/APP13169153.

[8] L. Pantoja-Garcia, V. Parra-Vega, R. Garcia-Rodriguez, and C. E. Vázquez-García, “A Novel Actor—Critic Motor Reinforcement Learning for Continuum Soft Robots,” Robotics 2023, Vol. 12, Page 141, vol. 12, no. 5, p. 141, Oct. 2023, doi: 10.3390/ROBOTICS12050141.

[9] R. Morimoto, S. Nishikawa, R. Niiyama, and Y. Kuniyoshi, “Model-free reinforcement learning with ensemble for a soft continuum robot arm,” 2021 IEEE 4th International Conference on Soft Robotics, RoboSoft 2021, pp. 141–148, Apr. 2021, doi: 10.1109/ROBOSOFT51838.2021.9479340.

[10] S. K. Rajendran and F. Zhang, “Design, Modeling, and Visual Learning-Based Control of Soft Robotic Fish Driven by Super-Coiled Polymers,” Front Robot AI, vol. 8, p. 809427, Mar. 2022, doi: 10.3389/FROBT.2021.809427/BIBTEX.

[12] P. Rao, Q. Peyron, S. Lilge, and J. Bugrgner-Kahrs, “How to Model Tendon-Driven Continuum Robots and Benchmark Modelling Performance,” Front Robot AI, vol. 7, p. 630245, Feb. 2021, doi: 10.3389/FROBT.2020.630245/BIBTEX.

[13] H. Yuan, L. Zhou, and W. Xu, “A comprehensive static model of cable-driven multi-section continuum robots considering friction effect,” Mech Mach Theory, vol. 135, pp. 130–149, May 2019, doi: 10.1016/J.MECHMACHTHEORY.2019.02.005.

[14] N. Maghooli, O. Mahdizadeh, M. Bajelani, and S. A. A. Moosavian, “Learning-based Control for Tendon-Driven Continuum Robotic Arms,” Dec. 2024, Accessed: Dec. 15, 2024. [Online]. Available: https://arxiv.org/abs/2412.04829v1

[15] N. Maghooli, O. Mahdizadeh, and S. A. A. Moosavian, “Intelligent Model-Free Control for Tendon-Driven Continuum Robotic Arms,” 11th RSI International Conference on Robotics and Mechatronics, ICRoM 2023, pp. 606–613, 2023, doi: 10.1109/ICROM60803.2023.10412410.
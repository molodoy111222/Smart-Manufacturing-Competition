# A Multimodal Information Fusion Framework for Robotic Assembly with Deep Reinforcement Learning

Yongkui Liu\*   
School of Mechano-Electronic Engineering   
Xidian University   
Xi'an, China   
yongkuiliu@163.com   
\*Corresponding author

Zinan Wang School of Mechano-Electronic Engineering Xidian University Xi'an, China 2921186673@qq.com

Zilu Zhu School of Mechano-Electronic Engineering Xidian University Xi'an, China zilu_zhu@163.com

Qianji Wang School of Mechano-Electronic Engineering Xidian University Xi'an, China qianji_wang_xidian@163.com

Bin Zi School of Mechano-Electronic Engineering Xidian University Xi'an, China zibinhfut@163.com

Abstract—Assembly is a key process in intelligent manufacturing, but traditional robot assembly relies on precise programming and lacks adaptability to diverse production. Existing reinforcement learning methods face challenges such as high data dependence, dimensionality issues, and poor sim-to-real transfer. This paper proposes a multimodal information fusion framework for robotic assembly with deep reinforcement learning. The framework extracts visual features using a lightweight neural network, fuses them with force signals, and applies hierarchical fusion at both the feature and decision levels. The fused representation is used as input to a Soft Actor-Critic (SAC) model, which improves learning efficiency and robustness. Experiments in simulation and physical peg-in-hole tasks show that the method achieves faster convergence and higher assembly success rates than the baseline. This study demonstrates the advantages of multimodal information fusion for efficient and low-cost deployment of robotic assembly systems.

Keywords—Deep reinforcement learning, Industrial robot, Multimodal information fusion, Sim-to-real transfer, Peg-in-hole assembly

# I. INTRODUCTION

In the era of smart manufacturing, assembly, as an indispensable core link in the production process that consumes the most manpower, directly determines enterprise competitiveness[1]. Compared to traditional manual assembly, industrial robots liberate labor to a certain extent through high efficiency and precision[2]. However, early robots relied on precise position control models, requiring extensive parameter configuration and complex offline programming. They had limited functionality and could only complete specific tasks, failing to adapt to the current manufacturing paradigm shift toward "high variety, low volume, and customization."

In recent years, with the rapid development of embodied intelligence, significant breakthroughs have been achieved in its core technologies. Among them, the continuous evolution of multi-sensor information fusion[3], reinforcement learning[4], and imitation learning[5] provides crucial technical support for addressing uncertainties in industrial assembly processes (e.g., environmental disturbances, part errors, and operational fluctuations), while effectively enhancing the operational flexibility and autonomous intelligence of assembly systems. Tang et al. [6] proposed a reinforcement learning–based policy optimization method that significantly improved the success rate of complex component assembly.; Luo et al. [7] leveraged imitation learning to achieve rapid transfer of assembly actions.

However, from the perspective of practical industrial applications, these technologies still face numerous challenges. First, in complex industrial assembly environments, the collection and collaborative processing of multimodal information can easily lead to the curse of dimensionality. Second, techniques like reinforcement learning and imitation learning have strong data dependencies, with performance improvements relying on large-scale, high-quality data[8]. This results in high training costs in real environments, with safety difficult to guarantee during training. While training in simulation environments can reduce costs and accelerate iterations, deviations in physical parameters and environmental information often make the learned strategies difficult to transfer directly to real scenarios[9], failing to meet the demands for rapid deployment and dynamic adjustment in industrial assembly.

To address these issues, this paper proposes a deep reinforcement learning peg-in-hole assembly strategy based on multi-sensor information. First, it introduced a multimodal information feature fusion framework. A SqueezeNet network was pre-trained to extract visual features, which served as prior guided knowledge. Combined with force information, training is conducted in a simulation environment using the SAC algorithm. Finally, sim-to-real transfer is achieved through finetuning of the visual network, with its effectiveness verified in real environments.

# II. MULTIMODAL INFORMATION FUSION FRAMEWORK

Reinforcement learning algorithms typically require extensive trial-and-error interactions with the environment to explore optimal strategies. Strategies in the early stages of training are often completely random, leading to low learning efficiency, slow convergence, and potential unnecessary hardware wear or damage in practical applications[10]. Therefore, extracting and fusing multimodal information features as prior guiding knowledge can reduce blind exploration in the initial learning phase, improve skill learning efficiency, and enhance strategy stability and robustness.

# A. Visual Features

In robot peg-in-hole assembly tasks, vision primarily provides the relative pose relationship between the workpiece and the base to be assembled. Therefore, this paper adopted a deep learning method. The camera is deployed in front of the assembly platform to capture images of the workpiece and base. A lightweight convolutional neural network, SqueezeNet, is used to classify the visual images. Its output reflected the relative positional relationship between the workpiece and base under the current pose. This information guided the robot’s next movement direction and served as part of the state space input to the reinforcement learning model.

SqueezeNet, proposed by F. N. Iandola et al., is a lightweight convolutional neural network designed to drastically reduce parameters while maintaining high accuracy. Its core innovation is the Fire module, which consists of a squeeze layer that uses $1 \times 1$ convolutions to reduce input channels, followed by an expand layer that combines $1 \times 1$ and $3 { \times } 3$ convolutions to balance efficiency and representational power. In addition, SqueezeNet employs three strategies: reducing the use of $3 { \times } 3$ filters, compressing input channels before expensive operations, and delaying downsampling to retain more feature details. With these designs, SqueezeNet achieves AlexNet-level accuracy with only 1/50 of its parameters[11], making it well-suited for real-time robotic assembly tasks where both efficiency and accuracy are essential. The structure of SqueezeNet is shown in Fig. 1.

![](images/7a81a8ea3edcc8108666e9b57fef93f07e4a3ecb34fbc3cb0efa1fa70775366d.jpg)  
Fig. 1. The structure of SqueezeNet.

# B. Force Features

During the assembly process, the magnitude and direction of contact forces directly reflect the contact state between workpieces. This paper uses a six-dimensional force/torque sensor to guide robot motion through decoupled contact force analysis, thereby improving the precision and robustness of assembly operations. The least squares method is employed for mean filtering, gravity compensation, and zero-point calibration of the raw force/torque data. The processed force feature information is integrated into the reinforcement learning state space.

# C. Multimodal Information Fusion

Multi-sensor information fusion can be categorized by fusion levels into data-level fusion, feature-level fusion, and decision-level fusion. In this work, a hierarchical multisensor fusion approach is proposed. Specifically, visual information intuitively reflects the relative pose between workpieces. Therefore, the extracted one-dimensional visual features together with the normalized six-dimensional force/torque features were concatenated at the feature level, forming the multimodal state space input for the reinforcement learning model to generate action vectors. Subsequently, at the decision level, visual features are combined with the action space for secondary fusion, thereby enhancing the accuracy and efficiency of policy generation in the assembly task. With this layered fusion strategy, reinforcement learning can more effectively exploit multimodal perception, enabling robust decision-making in complex assembly processes. The overall algorithm framework is illustrated in Fig. 2.

![](images/65d2e65fa5f4be47a8f30b8661a97886a7ec2fcf0d179486cb490c0170912328.jpg)  
Fig. 2. Framework of multimodal information fusion algorithm

III. ROBOT DEEP REINFORCEMENT LEARNING MODELING FOR ASSEMBLY

# A. Soft Actor-Critic

The Soft Actor-Critic (SAC) algorithm is a model-free deep reinforcement learning method that employs a dual Q-network design: the algorithm maintains two structurally identical but parameter-independent Q-networks, each configured with a corresponding target network. The target networks achieve delayed updates by slowly copying the main network parameters, providing stable target signals for Q-value learning and effectively suppressing oscillations during training. Additionally, SAC’s policy network uses a stochastic Gaussian policy, outputting probability distributions of continuous actions rather than deterministic actions, further aligning with entropy maximization exploration needs. SAC is an off-policy algorithm that reuses data from the experience replay buffer, reducing sampling costs while balancing training stability and data utilization efficiency[12]. The optimal policy $\pi ^ { * }$ of the SAC algorithm is defined as：

$$
\pi ^ { * } = \arg \operatorname* { m a x } _ { \pi } \mathbb { E } _ { \pi } \Bigg [ \sum _ { t = 0 } \gamma ^ { t } \big ( r ( s _ { t } , a _ { t } ) + \alpha H ( \pi ( \cdot | s _ { t } ) ) \big ) \Bigg ]
$$

where $\gamma$ is the discount factor for attenuating future reward weights; $r ( s _ { t } , a _ { t } )$ is the immediate reward obtained by the agent in state $s _ { t }$ after taking action $a _ { t }$ at step $t : \alpha$ is a regularization coefficient controlling the importance of entropy; $H ( \pi ( \cdot | s _ { t } ) )$ represents the entropy of policy $\pi$ in state $s _ { t }$ .

# B. State Space

The state space in reinforcement learning is a structured collection of all possible key states in the environment, supporting the agent’s full process from perceiving the environment to optimizing decisions. The core of assembly tasks is the force information generated by dynamic contact processes, while assembly time steps serve as a temporal context to complement force information effectively. Force information depicts instantaneous interaction states, and time steps provide global temporal constraints for the process, along with extracted visual features. Therefore, the state space in this paper is defined as:

$$
S = \left[ F _ { x } , F _ { y } , F _ { z } , T _ { x } , T _ { y } , T _ { z } , t , V \right]
$$

where $F$ and $T$ represent the forces and torques at the robot end-effector along the Cartesian axes $x , y , z ; t$ represents the current assembly time step; $V$ represents the extracted visual features.

# C. Action Space

The action space is the representational set of all feasible operations for the agent interacting with the environment in reinforcement learning. In the specific task scenario of peg-inhole assembly, the action space is constructed as a multidimensional parameter combination including adjustments to the robot end-effector pose, specifically as follows:

$$
A = \left[ P _ { _ x } , P _ { _ y } , P _ { _ z } , O _ { _ x } , O _ { _ y } , O _ { _ z } \right]
$$

where $P$ represents the translation amounts of the robot endeffector along the Cartesian axes $x , y , z \colon 0$ represents the rotation angles of the robot end-effector around the axes $x , y , z$ .

# $D$ . Reward Function

In the reinforcement learning framework, the agent relies on reward signals to drive policy optimization, and the design of the reward function directly affects the algorithm’s convergence and efficiency. For the peg-in-hole assembly task, the reward function must not only evaluate the completion of the assembly task but also consider the characteristics of contact force changes during assembly. Based on this, the constructed reward function R consists of the following components:

$$
R _ { s t e p } = - \lambda _ { 1 } \times \left. \left[ F _ { n o r m } , T _ { n o r m } \right] \right. _ { 2 } - \lambda _ { 2 }
$$

$$
R _ { F m a x } = \left\{ \begin{array} { l l } { - \big \| [ F , T ] \big \| _ { \infty } , } & { \mathrm { i f } ~ \big \| F \big \| _ { \infty } > F _ { \mathrm { t h } } ~ \mathrm { o r } ~ \big \| T \big \| _ { \infty } > T _ { \mathrm { t h } } } \\ { 0 , } & { \mathrm { o t h e r w i s e } } \end{array} \right.
$$

$$
R _ { s u c c e s s } = { \left\{ \begin{array} { l l } { \lambda _ { 3 } , } & { { \mathrm { i f ~ s u c c e s s } } } \\ { 0 , } & { { \mathrm { i f ~ n o t ~ s u c c e s s } } } \end{array} \right. }
$$

$$
R = R _ { s t e p } + R _ { F m a x } + R _ { s u c c e s s }
$$

where $R _ { s t e p }$ represents the per-step reward function in reinforcement learning, including contact force penalties and a base penalty, with $F _ { n o r m } , T _ { n o r m }$ denoting normalized forces and torques; $R _ { F m a x }$ represents penalties for force or torque exceeding limits, where $F _ { \mathrm { t h } } , T _ { \mathrm { t h } }$ are force and torque thresholds; $R _ { s u c c e s s }$ represents the reward for completing the peg-in-hole assembly task; $R$ is the reward function, and $\lambda _ { 1 } , \lambda _ { 2 } , \lambda _ { 3 }$ are constants configurable according to the assembly scenario.

# IV. EXPERIMENTS AND ANALYSIS

To verify the effectiveness and generalization ability of the proposed algorithm, algorithm training is conducted in a robot peg-in-hole assembly simulation scenario, leveraging the controllability and repeatability of the simulation environment to explore optimal operation strategies for peg-in-hole assembly tasks. Subsequently, validation is performed in both simulation and real environments, with the baseline SAC algorithm for comparison.

# A. Visual Feature Extraction Experiments Based on SqueezeNet

Visual network training collects and processes datasets in the simulation environment. Sampling points are randomly set within a $1 0 ~ \mathrm { m m }$ range around the hole. The robot is controlled to reach these points and collect images representing a relative positional relationship between the peg and hole. All images are divided into four categories, representing the peg being in the front-left, rear-left, front-right, and rear-right of the hole. To reduce feature ambiguity, data with relative pose errors less than $1 \mathrm { m m }$ on the x and y axes are excluded. All images were captured at a resolution of $3 2 0 { \times } 2 5 6$ for consistency. Before training, images were normalized to [0,1] and augmented through random rotation $( \pm 1 0 ^ { \circ } )$ and brightness adjustment $( \pm 1 5 \% )$ to improve robustness. A total of 1061 images were collected. The dataset is split into training and test sets in an 8:1:1 ratio. The training loss and test set confusion matrix are shown in Figs. 3 and 4.

![](images/f315cdc23731ce4cb4d9899c8238d507b391708cfa064ae9e60f9f11aefa10ce.jpg)  
Fig. 3. The curve of loss function variation during training.

![](images/bd72cd3a31617c1a4ebff88d38dc16f7e91ec16d8c2e616295c4c0f097e04bc9.jpg)  
Fig. 4. The confusion matrix of the model on the test set.

Since the task is relatively simple, the lightweight neural network SqueezeNet converges to a good result within 10 epochs. Moreover, SqueezeNet has a small number of parameters and fast response speed, without affecting the control cycle of peg-in-hole assembly, effectively avoiding interference with the overall iteration efficiency due to model computation time.

# B. Simulation Experiments

A simulation platform is built based on CoppeliaSim robot simulation software, It included the robot, two-finger gripper, camera, force/torque sensor, peg-in-hole assembly workpiece, and assembly platform.

![](images/d8127d6727b67b1ecd7fcdeca0c39f1812ec32c6221db705c25074541c6d1d47.jpg)  
Fig. 6. Episode rewards during simulation training

![](images/5ba0dc9bfeff06844505722ac9db26cdffe496a98464331b3edf39a82d73dd8f.jpg)  
Fig. 5. Simulation environment of peg-in-hole assembly

During reinforcement learning training, the algorithm is trained for 1000 episodes, with a maximum of 50 exploration steps per episode. The model’s hyperparameters are set as shown in Table I. These hyperparameters were selected empirically based on prior SAC studies [7] and preliminary experiments.

TABLE I. HYPER-PARAMETERS SETTINGS   

<table><tr><td>Parameter Name</td><td>Parameter Value</td></tr><tr><td>Reply_buffer size</td><td>106</td></tr><tr><td>Batch size</td><td>128</td></tr><tr><td>Discounted Factor</td><td>0.99</td></tr><tr><td>Soft update factor</td><td>5×10-3</td></tr><tr><td>Learning rate</td><td>3×10-4</td></tr></table>

The comparison of episode reward changes during training for the proposed Multimodal information reinforcement learning (M-SAC) algorithm and the baseline SAC algorithm is shown in the figure. It can be seen that the M-SAC algorithm, guided by visual information, has higher episode rewards in the initial stage and basically converges around 200 episodes, significantly ahead of SAC’s 500 episodes, with higher final episode rewards, indicating that M-SAC finds a better strategy.

![](images/4688419218b44e846d3a371d7894e4f76ed831bc8f7c633a90b8968aa63900f6.jpg)  
Fig. 7. Episode rewards during simulation testing

An additional 100 episodes of testing in the simulation environment yield results as shown in the figure, similar to the training situation. The assembly success rate of M-SAC is $9 8 \%$ , while SAC’s is $91 \%$ , but SAC’s episode rewards remain lower.

# C. Physical Experiments

![](images/8628e4a2cffdb6053ca0534c25235fb9941c20b58f36b21dede7f645f9beac65.jpg)  
Fig. 8. Physical environment of peg-in-hole assembly

The physical experiment platform consists of a UR5 robot with an OnRobot HEX-E QC six-axis force/torque sensor and a customized RG2 gripper integrated at its end-effector. The vision system uses an Intel RealSense D435i camera, and robot control is achieved via the RTDE (Real-Time Data Exchange) interface (Fig. 8).

In physical experiments, considering the high training cost of reinforcement learning algorithms in real environments, the SAC algorithm is directly transferred from the simulation to the real environment for testing. Since visual information collection is relatively easy, an additional 400 images are collected and input into the SqueezeNet network for fine-tuning to build a new visual model. This is then combined with the M-SAC algorithm trained in the simulation environment for joint transfer to the real environment for testing, ultimately obtaining episode reward results from 100 test episodes (Fig. 9).

![](images/ab965601da72918f7ab0b8ce3fdf79922bcb15c569f2b303cde5eca895686103.jpg)  
Fig. 9. Episode rewards during physical testing.

The success rate of M-SAC in the physical environment is $9 4 \%$ , while the baseline SAC algorithm is only $12 \%$ . The reason is the differences in force/torque information between simulation and real environments, making exploration strategies from simulation inapplicable directly to the physical environment. However, M-SAC, through simple configuration and fine-tuning of the visual network with real-environment image information, significantly reduces the impact of force/torque information differences, effectively lowering the cost of sim-to-real transfer.

# V. CONCLUSION

This study proposed an efficient deep reinforcement learning assembly strategy based on multimodal information for robotic assembly that integrated multi-sensor data. The method addressed issues in applying reinforcement learning to robot assembly processes, such as low learning efficiency, poor transferability, and the curse of dimensionality inherent in traditional vision–force fusion reinforcement learning methods. By introducing the SqueezeNet visual network to extract image feature information, fusing visual and force information, and then inputting it into reinforcement learning for training, the algorithm achieved rapid transfer to real environments through fine-tuning of the visual network. Ultimately, the study developed a reinforcement learning training scheme oriented toward robotic assembly tasks. The scheme controlled training costs while effectively completing the sim-to-real transfer from simulation to real assembly scenarios, and it provided support for the low-cost deployment of reinforcement learning technology in industrial assembly.

Future research will be directed toward three main aspects. First, efforts will focus on the generalization of robotic assembly skills. By integrating reinforcement learning with transfer learning, the aim is to achieve rapid adaptation to new assembly tasks with minimal training data. This will enhance cross-task generalization, enabling robots to efficiently handle diverse and previously unseen assembly scenarios. Second, research will seek to improve multimodal information fusion methods. Advanced feature extraction and adaptive fusion strategies will be developed to better integrate visual, force/torque, and proprioceptive information. This will help mitigate the curse of dimensionality and improve the robustness of decision-making in complex assembly environments. Third, pioneering work will explore the potential of Vision-Language-Action (VLA) models in robotic assembly. By leveraging large multimodal models capable of interpreting human instructions and linking perception with action planning, an embodied artificial intelligence framework will be established for end-to-end assembly. This will further enhance the flexibility, interpretability, and autonomy of industrial robotic systems, ultimately contributing to the development of more cognitive and autonomous robotic assembly systems.

# REFERENCES

[1] J. Peng, D. Wang, J. Zhao, et al., "Meta-learning enhanced adaptive robot control strategy for automated PCB assembly," J. Manuf. Syst., vol. 78, pp. 46–57, Feb. 2025.   
[2] B. Zi, K. Tang, Y. Li, et al., "Coating defect detection in intelligent manufacturing: advances, challenges, and future trends," Robot. Comput.-Integr. Manuf., vol. 97, p. 103079, Feb. 2026.   
[3] B. Wang, J. Zhang, and D. Wu, "Force–vision fusion fuzzy control for robotic batch precision assembly of flexibly absorbed pegs," Robot. Comput.-Integr. Manuf., vol. 92, p. 102861, Apr. 2025.   
[4] Q. Wang, Y. Liu, Z. Zhu, L. Zhang, and L. Wang, "A phased robotic assembly policy based on a PL-LSTM-SAC algorithm," J. Manuf. Syst., vol. 78, pp. 351–369, Feb. 2025.   
[5] C. Chi, Z. Xu, S. Feng, et al., "Diffusion policy: visuomotor policy learning via action diffusion," Int. J. Robot. Res., p. 02783649241273668, Oct. 2024.   
[6] B. Tang, M. A. Lin, I. Akinola, et al., "IndustReal: transferring contactrich assembly tasks from simulation to reality," in Proc. Robot.: Sci. Syst. XIX, July 2023.   
[7] J. Luo, C. Xu, F. Liu, et al., "FMB: a functional manipulation benchmark for generalizable robotic learning," Int. J. Robot. Res., vol. 44, no. 4, pp. 592–606, Apr. 2025.   
[8] X. Zhu, D. K. Jha, D. Romeres, et al., "Multi-level reasoning for robotic assembly: from sequence inference to contact selection," in Proc. 2024 IEEE Int. Conf. Robot. Autom. (ICRA), May 2024, pp. 816–823.   
[9] N. Jaquier, M. C. Welle, A. Gams, et al., "Transfer learning in robotics: an upcoming breakthrough? A review of promises and challenges," Int. J. Robot. Res., vol. 44, no. 3, pp. 465–485, Mar. 2025.   
[10] Z. Zhu, Y. Liu, L. Zhang, L. Wang, and T. Lin, "Simulation of robotic peg-in-hole assembly strategy based on DRL," J. Syst. Simul., vol. 36, no. 6, pp. 1414–1424, June 2024.   
[11] F. N. Iandola, S. Han, M. W. Moskewicz, et al., "SqueezeNet: AlexNetlevel accuracy with 50x fewer parameters and ${ < } 0 . 5 \mathrm { M B }$ model size," arXiv:1602.07360, Nov. 2016.   
[12] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, "Soft actor-critic: offpolicy maximum entropy deep reinforcement learning with a stochastic actor," in Proc. 35th Int. Conf. Mach. Learn., July 2018, pp. 1861–1870
# Autonomous Pick-and-Place using Excavator Based on Deep Reinforcement Learning

$1 ^ { \mathrm { s t } }$ Cendikia Ishmatuka Dept. of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia cendikia.i@mail.ugm.ac.id

$2 ^ { \mathrm { n d } }$ Indah Soesanti Dept. of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia indahsoesanti $@$ ugm.ac.id

$3 ^ { \mathrm { r d } }$ Ahmad Ataka Dept. of Electrical and Information Engineering Universitas Gadjah Mada Yogyakarta, Indonesia ahmad.ataka.ar@ugm.ac.id

Abstract—Excavator operation demands precise control because of the complicated nature of the tasks. Standard operation of excavator by human worker generally lacks effectiveness and efficiency which is vital in industrial processes. On the other hand, conventional control methods generally rely on the exact model of excavator which is difficult to obtain accurately. In this paper, we proposed an alternative strategy to control excavator using reinforcement learning in which the control policy is discovered through learning process. The Proximal Policy Optimization (PPO) is employed in this research to learn the policy. The results show that the proposed approach can effectively operate the excavator autonomously, especially in controlling the position and orientation of the bucket towards the desired point without prior knowledge of excavator’s kinematics. We have successfully implemented the proposed method to perform pick-and-place operation in the simulation scenario.

Index Terms—Excavator, Reinforcement Learning, Proximal Policy Optimization, Control

# I. INTRODUCTION

The use of heavy machinery, also known as earth-moving machines, is important in various industries such as mining, construction, and agriculture [1]–[3]. These machines are used for digging foundations, building roads, processing soil, and other tasks that require significant mechanical strength and capability that may be difficult or time-consuming for humans to accomplish. One of the most commonly used heavy machinery in industries is an excavator. However, traditional manual control of excavators by skillful operators could potentially lead to a harsh working environment, low efficiency, and high labor intensity [4]. Moreover, excavators are often used in hazardous conditions such as open-pit and toxic chemical mines, making the operator the weakest point in the control process due to their limited flexibility in working in all conditions [1].

Thus, over the past two decades, research has been conducted to develop smart and automatic construction equipment, particularly excavators, to improve production efficiency and prevent construction accidents [1], [4]. Recently, the machine learning paradigm of reinforcement learning has been considered a potential approach to facilitate and expand the capabilities of robotics in many fields. This approach provides more benefits than classical control methods, such as traditional inverse kinematics, which require significant efforts in modeling complex systems like excavators.

In this paper, we proposed the a reinforcment-learningbased control for excavator. We proposed the choice of observation space, reward function, and reinforcement learning model’s hyperparameter to train a control policy in simulation using the Proximal Policy Optimization (PPO) algorithm. The trained control policy controls the excavator’s joint velocity to move the bucket toward the desired position and orientation. We show that the trained controller performs well and follows the desired trajectory for pick-and-place use case.

In the following section, past literature will be reviewed. Then, we present detailed information about the excavator’s kinematics and Proximal Policy Optimization algorithm. And finally, we provide the system description and the experiment result in the last section.

# II. RELATED WORK

Over the decades, many solutions have been developed to perform automatic excavator control. One of the most popular solutions for an autonomous excavator is the model-free approach PID (Proportional-Integral-Derivative) control. Feng et al. [5] proposed a PID control for an excavator, using Improved Generation Algorithm (IGA) for parameter tuning. This paper [5] showed that the PID control with IGA parameter tuning successfully enhances tracking accuracy compared with two other methods (Standard Generation Algorithm and Ziegers-Nichols). However, due to vibration and other causes, the tracking deviations are still high. Another PID tuning algorithm was proposed by Ye et al. [6] using Improved Particle Swarm Optimization (IPSO) to find the best PID controller gains for a non-hydraulic excavator system. This paper [6] showed that the IPSO algorithm performs more effectively than the Phase-Margin and Standard Particle Swarm Optimization methods. The velocity and position hybrid control for an excavator provided quick positioning and low energy usage due to the possibility of completely opening the valve to decrease throttling loss [7]. Zhang et al. [7] used a hybrid control, where the system operates in velocity control mode if the position mistake is too large. But, if it is near the goal position, the system will switch to position control mode. On the other hand, Jud et al. [8] employed a hybrid control system depending on the excavator’s task. The control system uses inverse kinematics to follow the intended trajectory in free space. When it comes to the digging operation, the control system uses inverse dynamics. Lee and Kim [9] proposed a trajectory generation for each excavator’s joints using Virtual Motion Camouflage (VMC). This generated trajectory is used for obstacle avoidance and digging operation.

The kinematics and dynamics of the excavator are precise mathematical descriptions necessary for all of the solutions mentioned above. However, it isn’t easy to be obtained accurately. Thus, reinforcement learning is another possible approach that can be used for controlling the excavator without knowing the kinematics and dynamics of the system. Agarwal et al. [10] proposed a feedback mechanism as a reward for the reinforcement learning policy. The dynamics and safety distributions retrieved from the trajectory of the expert operators were used to create this feedback system. The reward mechanism uses the KL divergence of the distributions and the current action. A deep network PointNet++ model was developed by Lu et al. [3] to analyze the local (shape and surface properties of rigid bodies) and the global (layout and object arrangement) features of the rigid bodies in a clutter. This work [3] showed that the PointNet+ $^ { \cdot + }$ model is useful for reducing the training time while still achieving a good performance. Egli and Hutter, in their study [11], used a datadriven approach to train the reinforcement learning model and track the given trajectory. This paper [11] compared the reinforcement learning model trained using the Trust Region Policy Optimization algorithm and the inverse kinematicsbased control. More recently, Egli and Hutter in their research [12] which is the extension and modifications to their previous study [11], provided a general approach to develop a taskspace trajectory tracking controller system using a velocity tracking controller. This method [12] was trained using the Proximal Policy Optimization (PPO) algorithm, resulting in an accurate control system. Another control system trained using the PPO algorithm was provided by Egli et al. [13] to create an excavator controller for soil excavation that can easily adjust to the characteristics and properties of the soil.

In this paper, we proposed a reinforcement learning method for excavator control based on PPO with the following contributions:

• it proposes a list of observation regarding the state of the excavator, • it employs a new reward function considering position and orientation velocity error, where the target velocity is retrieved from proportional control.

![](images/fe47b1f03f6987a5a7c8ca3a73892d2d40a4ed0cb8d679d6a9347ea4349ee478.jpg)  
Fig. 1. Frame coordinates of an excavator.

We will implement the proposed method to perform pick-andplace use case in a simulation scenario.

# III. KINEMATICS MODELING OF AN EXCAVATOR

In this paper, we regard an excavator as a manipulator. Thus, this study does not include the undercarriage (drive wheel part). An excavator has five links: the undercarriage as the base link, the main body, the boom, the arm, and the bucket. In addition, excavators have four joints connecting one link to another. The frame coordinate of an excavator is shown in Fig. 1.

# A. Forward Kinematics

To know the position and orientation of the end effector given the configuration space of the joints, the Denavit-Hartenberg method (D-H) is used. The D-H method computes four parameters: the angle of the joint $\mathbf { \eta } ^ { ( \theta ) }$ , the twist $( \alpha )$ , which is the angle of the $z$ -axis of the end effector reconfigured to the axis of the joint, the distance between two joints on the same configuration of the $z$ -axis $( a )$ , and the distance between two joints on different configurations of the $z$ -axis $( d )$ [14]. Feng et al. [5] have described the D-H parameters for an excavator as shown in Table I. These D-H parameters are modified based on the coordinates frame of an excavator shown in Fig. 1.

By knowing these D-H parameters, we can find out the position and orientation of each link by using the homogeneous transformation defined as $^ { i - 1 } T _ { i }$ [14]:

$$
\begin{array} { r } { i - 1 _ { T _ { i } } = \left[ \begin{array} { c c c c c c } { \cos ( \theta _ { i } ) } & { - \cos ( \alpha _ { i } ) \sin ( \theta _ { i } ) } & { \sin ( \alpha _ { i } ) \sin ( \theta _ { i } ) } & { a _ { i } \cos ( \theta _ { i } ) } \\ { \sin ( \theta _ { i } ) } & { \cos ( \alpha _ { i } ) \cos ( \theta _ { i } ) } & { - \sin ( \alpha _ { i } ) \cos ( \theta _ { i } ) } & { a _ { i } \sin ( \theta _ { i } ) } \\ { 0 } & { \sin ( \alpha _ { i } ) } & { \cos ( \alpha _ { i } ) } & { d _ { i } } \\ { 0 } & { 0 } & { 0 } & { 1 } \end{array} \right] . } \end{array}
$$

Here, $^ { i - 1 } T _ { i }$ is the homogeneous transformation of $i$ -th link with respect to the $( i - 1 )$ -th link. According to the coordinate frame shown in figure 1 and the D-H parameters of an

TABLE I D-H PARAMETERS OF AN EXCAVATOR.   

<table><tr><td rowspan=1 colspan=1>Joint</td><td rowspan=1 colspan=1>ai</td><td rowspan=1 colspan=1>ai</td><td rowspan=1 colspan=1>di</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>a1</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>d1</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>a2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>d2</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>a3</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>03</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>a4</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>04</td></tr></table>

excavator, the bucket coordinate $O ( x , y , z )$ and the bucket orientation $\phi$ can be determined by [5]:

$$
\begin{array} { l } { x = c _ { 1 } [ a _ { 1 } + a _ { 2 } c _ { 2 } + a _ { 3 } c _ { 2 3 } + a _ { 4 } c _ { 2 3 4 } ] } \\ { y = s _ { 1 } [ a _ { 1 } + a _ { 2 } s _ { 2 } + a _ { 3 } s _ { 2 3 } + a _ { 4 } s _ { 2 3 4 } ] } \\ { z = d _ { 1 } + d _ { 2 } + a _ { 2 } s _ { 2 } + a _ { 3 } s _ { 2 3 } + a _ { 4 } s _ { 2 3 4 } } \\ { \phi = \theta _ { 2 } + \theta _ { 3 } + \theta _ { 4 } } \end{array}
$$

where $c _ { 1 } = \cos ( \theta _ { 1 } )$ , $c _ { 2 3 } = \cos ( \theta _ { 2 } + \theta _ { 3 } )$ , $s _ { 1 } = \sin ( \theta _ { 1 } )$ , and so on.

# B. Inverse Kinematics

Inverse kinematics is used to calculate the angle value of each joint, given the position and orientation of the bucket in the workspace. Taking into account the excavator’s posture, the only valid inverse kinematics solution for the excavator is the ”elbow-up” solution as shown in figure 1 [5], [9]. Given the bucket coordinates $O ( x , y , z )$ and orientation $\phi$ , the angles of each joint can be derived as follows [5], [9]:

$$
\begin{array} { l } { \displaystyle \theta _ { 1 } = \tan ^ { - 1 } \left( \frac { y } { x } \right) } \\ { \displaystyle \theta _ { 2 } = \alpha + \beta + \gamma } \\ { \displaystyle \theta _ { 3 } = \pi - \cos ^ { - 1 } \left( \frac { a _ { 2 } ^ { 2 } + a _ { 3 } ^ { 2 } - P R ^ { 2 } } { 2 a _ { 2 } a _ { 3 } } \right) } \\ { \displaystyle \theta _ { 4 } = \phi - \theta _ { 2 } - \theta _ { 3 } } \end{array}
$$

where $\alpha$ is the angle between PQ and PR, $\beta$ is the angle between PR and PO, and $\gamma$ is the angle between PO and the $x$ -coordinate of the base. The distance between $\mathrm { \bf P }$ and $\mathbf { R }$ can be determined from the following equation [5]:

$$
\begin{array} { r l } & { P R = \sqrt { ( x _ { q } - a _ { 1 } ) ^ { 2 } + y ^ { 2 } + ( z _ { q } - ( d _ { 1 } + d _ { 2 } ) ) ^ { 2 } } } \\ & { \ x _ { q } = x - a _ { 4 } \cos ( \phi ) } \\ & { \ z _ { q } = z - a _ { 4 } \sin ( \phi ) } \end{array}
$$

# IV. PROXIMAL POLICY OPTIMIZATION

Proximal policy optimization (PPO) is a deep reinforcement learning algorithm that belongs to the policy-based method. It focuses on finding the best policy $\pi ( a _ { t } | s _ { t } )$ representing the likelihood of an action $a _ { t }$ for a particular state $s _ { t }$ at time $t$ . It employs an actor-critic approach, where the actor estimates the policy while the critic measures how good the action being performed [15], [16].

The policy update (actor’s loss) is defined as [15], [16]:

$$
L ^ { C L I P } ( \theta ) = \hat { \mathbb { E } } _ { t } \big [ \operatorname* { m i n } \big ( r _ { t } ( \theta ) \hat { A } _ { t } , \ \mathrm { c l i p } ( r _ { t } ( \theta ) , 1 - \epsilon , 1 + \epsilon ) \hat { A } _ { t } \big ) \big ]
$$

where:

$$
r _ { t } ( \theta ) = \frac { \pi _ { \theta } ( a _ { t } | s _ { t } ) } { \pi _ { \theta _ { o l d } } ( a _ { t } | s _ { t } ) }
$$

indicates the likelihood ratio of the present policy $\pi _ { \boldsymbol { \theta } } \big ( a _ { t } | \boldsymbol { s } _ { t } \big )$ compared to the previous policy $\pi _ { \theta _ { o l d } } ( a _ { t } | s _ { t } ) . L ^ { C L I P } ( \theta )$ taking the minimum value of the unclipped term $( r _ { t } ( \theta ) \hat { A } _ { t } )$ and the clipped one $( \mathrm { c l i p } ( r _ { t } ( \theta ) , 1 - \epsilon , 1 + \epsilon ) \bar { A } _ { t } )$ [16]. The $r ( t )$ is clipped between $1 - \epsilon$ and $1 + \epsilon$ to prevent drastic policy changes where $\epsilon$ stands for a hyperparameter. $\hat { A } _ { t }$ is the advantages function that can be calculated using Generalized Advantage Estimate (GAE), formulated as follows [15]–[17].

$$
\hat { A } _ { t } ^ { G A E ( \gamma , \lambda ) } = \sum _ { l = 0 } ^ { \infty } ( \gamma \lambda ) ^ { l } \delta _ { t + l } ^ { V }
$$

where:

$$
\delta _ { t } = r _ { t } + \gamma V ( s _ { t + 1 } ) - V ( s _ { t } )
$$

Here, $\gamma , ~ \lambda , ~ r _ { t }$ , and $V ( s _ { t } )$ represent a discount factor, GAE hyperparameter, reward at time $t$ , and the value of state $s _ { t }$ . The advantages function tells the actor if the chosen action was significantly better or worse than the overall expected return [17].

The critic is used to evaluate action taken by the actor by minimizing the loss between the target value $\dot { V _ { t } ^ { t a r g e t } }$ and the estimated value $V _ { \omega } ( s _ { t } )$ , defined by [15], [16]:

$$
L _ { t } ^ { V F } = \hat { \mathbb { E } } _ { t } [ ( V _ { t } ^ { t a r g e t } - V _ { \omega } ( s _ { t } ) ) ^ { 2 } ]
$$

$$
\begin{array} { r l } { \mathrm { w h e r e } } & { { } V _ { t } ^ { t a r g e t } = \hat { A } _ { t } + V _ { \omega _ { o l d } } ( s _ { t } ) } \end{array}
$$

Hence, the overall objective which is approximately maximized after each iteration, is expressed by [15]:

$$
\boldsymbol { L } _ { t } ^ { C L I P + V F + S } ( \boldsymbol { \theta } ) = \hat { \mathbb { E } } _ { t } \Big [ \boldsymbol { L } ^ { C L I P } ( \boldsymbol { \theta } ) - c _ { 1 } \boldsymbol { L } _ { t } ^ { V F } + c _ { 2 } S [ \pi _ { \boldsymbol { \theta } } ] ( S _ { t } ) \Big ]
$$

where $S [ \phi _ { \theta } ] ( s _ { t } )$ is the entropy bonus, and $c _ { 1 } , c _ { 2 }$ are coefficients.

# V. SYSTEM DESCRIPTION

# A. Excavator Simulation

For the environment simulation, we used PyBullet [18] and OpenAI Gym [19]. PyBullet [18] is a physics simulation engine designed for robotics and machine learning researchers who need to simulate complex physical interactions in a 3D environment. This physics engine provides many useful functions, such as ’getLinkState’, ’getJointState’, etc that are used as a sensor for control feedback. While OpenAI Gym [19] is a powerful tool for developing RL environments and testing RL algorithms in a standardized and reproducible way.

# B. Observation Space and Action Space

A set of any possible observations that an RL agent may get from its environment is referred to as the observation space. The observation spaces given to the RL agent are the joint angles $\mathbf { \eta } ^ { ( \theta ) }$ , joint angular velocity $( { \dot { \theta } } )$ , bucket’s position in cartesian coordinates $( p )$ , bucket’s position error in cartesian coordinates $( p _ { e } )$ , actions given to the joint $\left( { { a } _ { t } } \right)$ , bucket’s linear velocity $( \dot { p } )$ , bucket’s desired linear velocity $( { \dot { p } } _ { d } )$ , bucket’s orientation $( \phi )$ , bucket’s orientation error $( \phi _ { e } )$ , bucket’s orientation angular velocity $( { \dot { \phi } } )$ , and bucket’s desired orientation angular velocity $( { \dot { \phi } } _ { d } )$ .

Action space is a set of all possible actions an agent can take in response to an observation from the environment. In this research, the action space taken by the RL agent is the excavator joint’s velocity $\overset { \cdot } { ( \theta ) }$ . We used a continuous action space with a maximum velocity 0.3 rad and a minimum velocity $- 0 . 3$ rad.

# C. Reward Function

The reward function represents the return or a feedback signal received by the RL agent for performing an action in a state at time $t$ . The reward $r _ { t }$ received by the agent at time $t$ is defined as:

$$
r _ { t } = r _ { t } ^ { \dot { p } } + r _ { t } ^ { \dot { \phi } } + r _ { t } ^ { r }
$$

where:

$$
\begin{array} { r l } & { r _ { t } ^ { \dot { p } } = 4 * \exp ( - \vert \vert \dot { p } _ { d } - \dot { p } \vert \vert _ { 2 } ) } \\ & { r _ { t } ^ { \dot { \phi } } = - 0 . 0 2 * ( \dot { \phi } _ { d } - \dot { \phi } ) ^ { 2 } } \\ & { r _ { t } ^ { r } = - 0 . 0 7 5 ( \vert \vert a _ { t } - a _ { t - 1 } \vert \vert _ { 2 } ) } \end{array}
$$

The first two terms, $r _ { t } ^ { \dot { \phi } }$ and $r _ { t } ^ { \dot { p } }$ , are used to encourage the agent to track the bucket’s desired orientation angular velocity $( \breve { \dot { \phi } } _ { d } )$ and bucket’s desired linear velocity $( { \dot { p } } _ { d } )$ . The first term uses exponential function to encourage the agent to track the desired linear velocity in a smooth manner. The second term does not use exponential since the error in angular velocity is not as sensitive as the error in linear velocity. The desired orientation velocity and the desired linear velocity are obtained from $\dot { \phi } _ { d } = K _ { p } * \dot { \phi } _ { e }$ and $\dot { p } _ { d } = K _ { p } * p _ { e }$ , respectively. The final term $\boldsymbol { r } _ { t } ^ { r }$ guarantees that the excavator’s arm moves smoothly by punishing significant changes in control actions $a _ { t }$ . We use the constant $K _ { p } = 5 . 0$ for all the experiments in the next section since it provides an appropriate trade-off between accuracy and stability. The weight values of the reward function are all retrieved from trial and error to ensure satisfactory training results.

# D. Algorithm

In this study, we use Proximal Policy Optimization (PPO) algorithm [15] provided by the Stable Baselines3 library [20] to train the control policy. We also adjust the PPO algorithm’s hyperparameters based on trial and error to achieve the best outcomes for RL agent training. Table II shows the list of hyperparameters used in the PPO algorithm.

# VI. EXPERIMENTAL RESULT

In the simulation, we will control the excavator’s bucket from one point to another, enabling it to follow a trajectory of pick-and-place task. Hence, we set several destination points consisting of target position and orientation pairs as target points reflecting the pick-and-place operation as shown in Table III. Here, $x _ { d } , y _ { d } , z _ { d }$ are the position targets and $\phi _ { d }$ is the orientation targets. These points are all located in the workspace of the excavator.

TABLE II PPO HYPERPARAMETERS   

<table><tr><td rowspan=1 colspan=1>Policy Hidden Layers</td><td rowspan=1 colspan=1>64x64,ReLU</td></tr><tr><td rowspan=1 colspan=1>Value Hidden Layers</td><td rowspan=1 colspan=1>64x64,ReLU</td></tr><tr><td rowspan=1 colspan=1>Discount Factor </td><td rowspan=1 colspan=1>0.99</td></tr><tr><td rowspan=1 colspan=1>GAE 入</td><td rowspan=1 colspan=1>0.95</td></tr><tr><td rowspan=1 colspan=1>Learning Rate</td><td rowspan=1 colspan=1>1×10-4</td></tr><tr><td rowspan=1 colspan=1>Mini Batch Size</td><td rowspan=1 colspan=1>1024</td></tr><tr><td rowspan=1 colspan=1>Clip Range e</td><td rowspan=1 colspan=1>0.2</td></tr><tr><td rowspan=1 colspan=1>Value Function Coefficient</td><td rowspan=1 colspan=1>0.5</td></tr><tr><td rowspan=1 colspan=1>EntropyCoefficient</td><td rowspan=1 colspan=1>0.0</td></tr></table>

![](images/6781431bb946cf959192dce3c2a9e10f14123eae15ad3c7aee1a3402f8568629.jpg)  
Fig. 2. RL Agent’s Training Result.

The reinforcement learning agent was trained for 5 million time steps and the training result is shown in Fig. 2. At the beginning of the training, the agent appears to struggle with optimizing its policy, as indicated by highly fluctuating rewards. However, eventually, the agent was able to learn an optimal policy and achieve convergence (i.e. the reward has not changed significantly) where it achieves maximum average episode length and reward.

After the model is trained, we validate the model performance using the following bucket’s target position and orientation: pd = [9.817, 0, 0.942] $m$ , $\phi _ { d } ~ = ~ - 1 . 8 4 1$ rad. The bucket’s initial position and orientation are set to be $p _ { 0 } \ = \ [ 8 . 2 7 , 0 , 4 . 4 8 ] \ m$ , $\phi _ { 0 } ~ = ~ - 0 . 7$ rad (see Fig. 3). The model can control the bucket’s position to the position target quickly and can reach a steady state after 1337 steps (see Fig. 3a) with a small root mean square position error of $x _ { R M S E } =$ $1 . 1 8 2 5 \times 1 0 ^ { - 2 } ~ m$ , $y _ { R M S E } = 6 . 0 7 7 3 \times 1 0 ^ { - 4 } \ m _ { \cdot }$ , $z _ { R M S E } =$ $2 . 9 4 9 5 \times 1 0 ^ { - 2 } \ m$ . In addition, the bucket’s orientation error also approaches 0 as the step increases with root mean square orientation error of $\phi _ { R M S E } = 4 . 8 9 8 8 \times 1 0 ^ { - 2 }$ rad (see Fig. 3b). Then from Fig. 3c, we can see that the angle value $\theta$ for each links is stable at $\theta _ { b o o m } = - 0 . 2 1 1 0$ rad, $\theta _ { a r m } =$ $0 . 5 5 2 0 ~ r a d$ , and $\theta _ { b u c k e t } = 1 . 5 6 3 9 ~ r a$ d. This means that the bucket’s orientation is given by:

TABLE III POSITION AND ORIENTATION TARGETS FOR PICK AND PLACE TASK AND THE MODEL VALIDATION RESULT.   

<table><tr><td rowspan=2 colspan=1>Indextarget</td><td rowspan=1 colspan=1>xd</td><td rowspan=1 colspan=1>yd</td><td rowspan=1 colspan=1>2d</td><td rowspan=1 colspan=1>d</td><td rowspan=1 colspan=1>XRMSE</td><td rowspan=1 colspan=1>YRMSE</td><td rowspan=1 colspan=1>ZRMSE</td><td rowspan=2 colspan=1>RMSE(rad)</td></tr><tr><td rowspan=1 colspan=1>(m)</td><td rowspan=1 colspan=1>(m)</td><td rowspan=1 colspan=1>(m)</td><td rowspan=1 colspan=1>(rad)</td><td rowspan=1 colspan=1>(m)</td><td rowspan=1 colspan=1>(m)</td><td rowspan=1 colspan=1>(m)</td></tr><tr><td rowspan=2 colspan=1>12</td><td rowspan=1 colspan=1>8.27</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>4.48</td><td rowspan=1 colspan=1>-0.7</td><td rowspan=1 colspan=1>0.012</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.026</td><td rowspan=2 colspan=1>0.3550.048</td></tr><tr><td rowspan=1 colspan=1>9.817</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.942</td><td rowspan=1 colspan=1>-1.841</td><td rowspan=1 colspan=1>0.011</td><td rowspan=1 colspan=1>0.001</td><td rowspan=1 colspan=1>0.029</td></tr><tr><td rowspan=2 colspan=1>34</td><td rowspan=1 colspan=1>8.22</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.75</td><td rowspan=1 colspan=1>-2.073</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>0.013</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>0.121</td></tr><tr><td rowspan=1 colspan=1>6.64</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>1.104</td><td rowspan=1 colspan=1>-2.966</td><td rowspan=1 colspan=1>0.013</td><td rowspan=1 colspan=1>0.019</td><td rowspan=1 colspan=1>0.018</td><td rowspan=1 colspan=1>0.073</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>6.64</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>2.08</td><td rowspan=1 colspan=1>-2.874</td><td rowspan=1 colspan=1>0.008</td><td rowspan=1 colspan=1>0.017</td><td rowspan=1 colspan=1>0.011</td><td rowspan=1 colspan=1>0.017</td></tr><tr><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>8.19</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>2.11</td><td rowspan=1 colspan=1>-1.292</td><td rowspan=1 colspan=1>0.011</td><td rowspan=1 colspan=1>0.012</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>0.338</td></tr></table>

![](images/b1e4413bd65e49767932d5bb692c8c054188d271f166f6c9d3127981da0181db.jpg)  
Fig. 3. Model validation result, where (a) shows position error each step, (b) shows orientation error each step, (c) shows the $\theta$ of each excavator’s link (boom, arm, and bucket) for each step, and (d) shows reward earned by the agent for each step.

$$
\begin{array} { l } { \phi = - ( \theta _ { b o o m } + \theta _ { a r m } + \theta _ { b u c k e t } ) } \\ { \phi = - ( - 0 . 2 1 1 0 ~ r a d + 0 . 5 5 2 0 ~ r a d + 1 . 5 6 3 9 ~ r a d ) } \\ { \phi = - 1 . 9 0 4 8 ~ r a d . } \end{array}
$$

Here, the value of $\phi$ is very close to the desired orientation value $\phi _ { d }$ of $- 1 . 8 4 1$ rad. The reward obtained by the RL agent converges to the maximum value even though it’s highly fluctuating (see Fig. 3d). This is normal because the reward term $r _ { t } ^ { \dot { \phi } }$ can be changed drastically even if there is a small change in the bucket’s orientation error. And all of the validation model results for the remaining position and orientation targets are summarized in Table III.

Finally, we test the model in a pick-and-place scenario where the controller has to follow a trajectory. We track the bucket’s position when performing a pick operation, shown in Fig. 4 and Fig 5. The video version of the movement can also be found here: https://bit.ly/PickNPlace. Thus, the experimental results show that the reinforcement learning model successfully controls the excavator to perform pickand-place operation.

# VII. CONCLUSION

In summary, this research implemented the reinforcement learning control for excavator based on PPO algorithm. The proposed method provides an advantage compared to traditional control methods, as it was able to adapt and learn an optimal policy through interactions with the environment wihtout relying on the model of the excavator. Specifically, the PPO algorithm effectively controlled the excavator bucket to move from one point to another along a trajectory and achieve convergence with maximum average episode length and reward.

The experimental results showed that the proposed approach could control the excavator in real-world scenarios, such as pick and place tasks, with high accuracy and efficiency. This work contributes to developing intelligent and autonomous excavator control systems and opens up new opportunities for further research in this area. In the future, comparison between reinforcement learning control and conventional control in real excavator system can be evaluated.

# REFERENCES

[1] O. M. U. Eraliev, K.-H. Lee, D.-Y. Shin, and C.-H. Lee, “Sensing, perception, decision, planning and action of autonomous excavators,” Automation in Construction, vol. 141, p. 104428, 9 2022.   
[2] A. Suhandi and N. Nazaruddin, “Modifikasi serta pengujian sistem control dan sistem swing model excavator,” Jurnal Online Mahasiswa Fakultas Teknik Universitas Riau, vol. 2, pp. 1–11, 2015.   
[3] Q. Lu, Y. Zhu, and L. Zhang, “Excavation reinforcement learning using geometric representation,” IEEE Robotics and Automation Letters, vol. 7, pp. 4472–4479, 4 2022.   
[4] D. Huo, J. Chen, H. Zhang, Y. Shi, and T. Wang, “Intelligent prediction for digging load of hydraulic excavators based on rbf neural network,” Measurement, vol. 206, p. 112210, 1 2023.   
[5] H. Feng, C.-B. Yin, W. wen Weng, W. Ma, J. jing Zhou, W. hua Jia, and Z. li Zhang, “Robotic excavator trajectory control using an improved ga based pid controller,” Mechanical Systems and Signal Processing, vol. 105, pp. 153–168, 5 2018.   
[6] Y. Ye, C.-B. Yin, Y. Gong, and J. jing Zhou, “Position control of nonlinear hydraulic system using an improved pso based pid controller,” Mechanical Systems and Signal Processing, vol. 83, pp. 241–259, 1 2017.   
[7] X. Zhang, S. Qiao, L. Quan, and L. Ge, “Velocity and position hybrid control for excavator boom based on independent metering system,” IEEE Access, vol. 7, pp. 71 999–72 011, 2019.   
[8] D. Jud, P. Leemann, S. Kerscher, and M. Hutter, “Autonomous free-form trenching using a walking excavator,” IEEE Robotics and Automation Letters, vol. 4, pp. 3208–3215, 10 2019.   
[9] B. Lee and H. Kim, “Trajectory generation for an automated excavator,” 2014 14th International Conference on Control, Automation and Systems (ICCAS 2014), pp. 716–719, 10 2014.   
[10] P. Agarwal, M. Teichmann, S. Andrews, and S. E. Kahou, “Automatic evaluation of excavator operators using learned reward functions,” 2022. [Online]. Available: https://arxiv.org/abs/2211.07941   
[11] P. Egli and M. Hutter, “Towards rl-based hydraulic excavator automation,” 2020 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), pp. 2692–2697, 10 2020.   
[12] ——, “A general approach for the automation of hydraulic excavator arms using reinforcement learning,” IEEE Robotics and Automation Letters, vol. 7, pp. 5679–5686, 4 2022.   
[13] P. Egli, D. Gaschen, S. Kerscher, D. Jud, and M. Hutter, “Soiladaptive excavation using reinforcement learning,” IEEE Robotics and Automation Letters, vol. 7, pp. 9778–9785, 10 2022.   
[14] T. H. Noventino, M. R. Rosa, and A. Z. Fuadi, “Pid control design and kinematic modelling of 3-dof robot manipulator,” in 2022 International Conference on Electrical Engineering, Computer and Information Technology (ICEECIT), 2022, pp. 88–94.   
[15] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, “Proximal policy optimization algorithms,” 2017. [Online]. Available: https://arxiv.org/abs/1707.06347   
[16] T. Tiong, I. Saad, K. T. K. Teo, and H. B. Lago, “Autonomous valet parking with asynchronous advantage actor-critic proximal policy optimization,” in 2022 IEEE 12th Annual Computing and Communication Workshop and Conference (CCWC). IEEE, Jan. 2022. [Online]. Available: https://doi.org/10.1109/ccwc54503.2022.9720881   
[17] T. Nguyen, “Generalized advantage estimate: Maths and code,” Towards Data Science, 2018. [Online]. Available: https://towardsdatascience. com/generalized-advantage-estimate-maths-and-code-b5d5bd3ce737   
[18] E. Coumans and Y. Bai, “Pybullet, a python module for physics simulation for games, robotics and machine learning,” http://pybullet.org, 2016–2019.   
[19] G. Brockman, V. Cheung, L. Pettersson, J. Schneider, J. Schulman, J. Tang, and W. Zaremba, “Openai gym,” 2016. [Online]. Available: https://arxiv.org/abs/1606.01540   
[20] A. Raffin, A. Hill, A. Gleave, A. Kanervisto, M. Ernestus, and N. Dormann, “Stable-baselines3: Reliable reinforcement learning implementations,” Journal of Machine Learning Research, vol. 22, no. 268, pp. 1–8, 2021. [Online]. Available: http://jmlr.org/papers/v22/ 20-1364.html

![](images/516dbab1ee9f20ac69650ef277742b118a8a9b6c5b148f3b8c2de25bfca70f78.jpg)  
Fig. 4. Excavator movement in PyBullet when performing the pick operation (a-d), swinging to the place target (e), and place operation (f).

![](images/c9da88ed6290dafafa3c22fa5153c6ff07833db018429b56c449e0533a5e229a.jpg)  
Fig. 5. Bucket’s position tracking when performing pick operation.
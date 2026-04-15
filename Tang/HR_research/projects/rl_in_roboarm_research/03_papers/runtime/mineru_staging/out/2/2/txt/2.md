# Human-Guided Reinforcement Learning With Sim-to-Real Transfer for Autonomous Navigation

Jingda Wu , Yanxin Zhou $\textcircled { 1 0 }$ , Haohan Yang , Zhiyu Huang , and Chen Lv , Senior Member, IEEE

Abstract—Reinforcement learning (RL) is a promising approach in unmanned ground vehicles (UGVs) applications, but limited computing resource makes it challenging to deploy a well-behaved RL strategy with sophisticated neural networks. Meanwhile, the training of RL on navigation tasks is difficult, which requires a carefully-designed reward function and a large number of interactions, yet RL navigation can still fail due to many corner cases. This shows the limited intelligence of current RL methods, thereby prompting us to rethink combining RL with human intelligence. In this paper, a human-guided RL framework is proposed to improve RL performance both during learning in the simulator and deployment in the real world. The framework allows humans to intervene in RL’s control progress and provide demonstrations as needed, thereby improving RL’s capabilities. An innovative human-guided RL algorithm is proposed that utilizes a series of mechanisms to improve the effectiveness of human guidance, including humanguided learning objective, prioritized human experience replay, and human intervention-based reward shaping. Our RL method is trained in simulation and then transferred to the real world, and we develop a denoised representation for domain adaptation to mitigate the simulation-to-real gap. Our method is validated through simulations and real-world experiments to navigate UGVs in diverse and dynamic environments based only on tiny neural networks and image inputs. Our method performs better in goalreaching and safety than existing learning- and model-based navigation approaches and is robust to changes in input features and ego kinetics. Furthermore, our method allows small-scale human demonstrations to be used to improve the trained RL agent and learn expected behaviors online.

Index Terms—Reinforcement learning, human guidance, navigation, sim-to-real transfer, unmanned ground vehicle.

# I. INTRODUCTION

T HE unmanned ground vehicle (UGV) has become animportant pathway for improving human life, due to its versatility in delivering goods [1], [2] and performing tasks in challenging or hazardous environments where humans and animals may struggle [3]. Typically, the UGV’s navigation system consists of a pipeline of modules: perception, planning, and control [4], where the planning module is responsible for generating trajectory so as to reach the goal point without colliding with other objects. Traditional planning approaches are commonly based on sampling [5] and optimization [6] techniques. However, these methods require that the surrounding environment be accessed and a map be established in advance. This mode has two limitations [7]: first, it reduces the work efficiency and impairs the applicability in mapless situations, and second, it is dependent on expensive sensors such as LiDAR, which contributes to the high cost.

The above-mentioned flaws have prompted intensive research into camera-only and data-driven navigation strategies. In this regard, numerous deep learning (DL) approaches are used to take various image inputs and output longitudinal and lateral actions to control the UGV [8], [9]. As a result, the map does not need to be established beforehand and the procedure is greatly simplified. Particularly, the deep reinforcement learning (RL)-based strategy holds promise, since RL agents can independently collect data and optimize their strategies through trial and error [10]. This allows the deep RL-based strategies to better resist the distributional shift problem than other DL methods, thus improving performance [11]. Despite this, there are still two major challenges in navigation strategies based on deep RL methods. First, RL algorithms are difficult to leverage prior knowledge, which makes obtaining the strategy (known as training) very computationally intensive. Moreover, RL agents are susceptible to being trapped in local optima when faced with complex or sparse-reward problems, which results in inadequate training outcomes [12]. Second, the runtime safety of the RL-based strategy remains a concern. RL cannot cope with hard constraints nor achieve absolute safety [13], and the risk increases when dealing with scenes that differ from the training ones. This means that the RL strategy is likely to fail when transferring from simulation to real (sim-to-real) or facing environment changes [14].

We propose a human-guided RL framework as a solution to tackle the above problems. First, in the training process, a human expert can override the RL agent and provide demonstrations to prevent the agent from trapping into local optima and enhance data quality. Thus, we can reduce the training cost and enhance the performance of the deep RL-based strategy. Second, when the RL agent is deployed in practice, a human expert can rescue the RL agent on-the-fly, which improves the runtime safety of the RL-based UGV. Our methodology also allows the RL agent to be fine-tuned based on these small-scale human demonstrations so that it can solve similar problems independently in the future, which is difficult with conventional RL algorithms. This way, we improve the practicality and adaptability of the navigation strategy. Using the proposed framework, we train an RL-based UGV navigation strategy and evaluate its performance in both simulation and real-world environments with dynamic obstacles. The experimental results reveal that our method outperforms various existing learning-based and model-based navigation strategies.

In summary, a human-guided RL method is developed to solve UGV navigation problems using only visual image inputs and its performance surpasses other existing methods. The major contributions of this paper are listed in the following.

1) We propose a human-guided RL framework for solving the low-cost navigation problem of UGVs in simulation and in the real world.   
2) We propose a novel human-guided RL algorithm that incorporates human prior knowledge in multiple ways and improves the agent’s learning ability.   
3) We validate the advantages of the proposed framework over state-of-the-art methods in real-world experiments and demonstrate the fine-tuning ability of our framework on the trained RL strategy.

The remainder is organized as follows. We present related work in Section II and elaborate on the proposed methodology in Section III. Then, we describe the experimental procedure in Section IV and provide results and analysis in Section V. Finally, we present major conclusions in Section VI.

# II. RELATED WORK

# A. Human-Guided RL

While RL can handle a wide range of problems, it often traps local optima in complex or sparse-reward tasks due to its lack of prior knowledge. Some studies attempted to mitigate this problem by designing potential-based reward-shaping methods [15], [16]. However, they require a case-by-case and elaborate design for each task, which limits their generalization ability. As humans have prior knowledge, there has been some work that involves human guidance in the learning process of RL, which can enhance its performance and allow it to address complex problems.

This field focuses on improving the utilization efficiency of human guidance on RL algorithms. Saunders et al. [17] used human-in-the-loop supervision to replace risky RL agent actions with safe human demonstrations, which successfully improved RL’s survival ability in playing Atari games. Wu et al. [18] proposed integrating human demonstrations into the dataset of the RL to enhance training performance, which increased the safety of autonomous cars. Hester et al. [19] augmented the priority of human demonstrations over typical RL data, and Gulcehre et al. [20] introduced an extra buffer to store human demonstrations, both of which enhanced the likelihood of utilizing human demonstrations, thereby improving the convergence performance of RL.

A more efficient scheme is enabling RL agents to imitate human behaviors. A hinge loss function [19] was added to the objective of RLs without an explicit policy function, which makes human demonstrations more valuable, and thus indirectly encourages RLs to clone human action. In RL algorithms with differentiable policy functions, the behavior cloning (BC) objective was added in order to benefit from human demonstrations more directly. In this regard, Vecerik et al. [21] proposed a deep deterministic policy gradient (DDPG) RL algorithm considering imitating human guidance, which was validated to be superior to the vanilla algorithm. Based on this, studies [22] and [23] collected human demonstrations and utilized human-guided RLs to address the dexterous control problems of robotic arms. Wang et al. [24] added a BC objective to the proximal policy optimization (PPO) RL algorithm, and utilized real-time human intervention to achieve safe control of an RL-led unmanned aerial vehicle. A human-in-the-loop RL was proposed in [25] to achieve autonomous vehicle control without needing reward functions. In [26], authors utilized a neural network model to provide human-like behaviors and enabled an imitation learning constraint on an actor-critic RL, which performs well in autonomous driving tasks in spare-reward traffic scenes. Moreover, RL with learning from imperfect human guidance has been achieved in [27] and [28] by evaluating the advantage of human guidance over the RL policy.

Overall, there is a trend of increasing efficiency on human guidance. Nonetheless, existing methods focus particularly on one part of the algorithm, such as objective function and data quality. Our method in this paper proposes a comprehensive framework to integrate various schemes developed in this paper for further improving the utility of human guidance and the performance of RL.

# B. RL for UGV Navigation

Research in this field is focused on improving information fusion and feature extraction from the perception end in order to improve the performance of RL-based navigations. Some earlier strategies do not take the goal point into account, but instead develop collision-avoidance strategies tailored to the terrain. Wu [29] et al. developed an RL navigation strategy that receives RGB images and guides lateral behaviors of UGVs to avoid collisions, and in their subsequent study [30], depth images, as well as differences between temporal sequential images, were used as inputs to further improve navigation. Martini [31] et al. developed a collision-free navigation strategy based on RL that takes the depth image as input and outputs speed and steering commands. This strategy allows autonomous navigation on a forest path in simulation. According to Guan [32] et al. the RL agent was fed drivable area segmented images and the associated navigation strategy was developed to avoid motorcycles, pedestrians, and roadblocks independently. Simulations and real-world tests have validated its effectiveness. Kahn [33] et al. developed an RL-based strategy, which uses recurrent neural networks to extract state information from temporal sequential grayscale images. The strategy has been validated with a real-world vehicle in an indoor environment to perform collision-free navigation tasks.

Navigation with goal-conditioning has been taken into account by some RL-based methods. Quiroga [34] et al. designed two strategies based on discrete-action and continuous-action RL algorithms, respectively. The navigation agent uses laser information to perceive environments and receives heuristic information to determine the goal point, and has been validated on moving robots in simulation. Similarly, with laser data as input, Jiang [35] et al. developed real-world RL navigation based on the twin delayed deep deterministic policy gradient (TD3) algorithm and assessed its effectiveness in dynamic environments. Lu [36] et al. further extracted spatial relationships of the objects from the image and established the graph based on the relationship. They utilized a graph neural network to extract information and an advantage actor-critic (A2C) algorithm to develop the UGV navigation strategy. Chai [37] et al. proposed a noisy priority experience replay mechanism to improve the RL performance and utilizes the developed algorithm for autonomous navigation. The performance has been validated in both simulation and real-world mobile robots. Wu [38] et al. obtained favorable goal-conditioned navigation abilities for the RL agent by combining a causal recurrent network and soft actor-critic (SAC) RL algorithm, where complex information can be extracted from time-sequential grayscale images. According to Zhu [39] et al. in RL navigation, the goal point is determined purely by visual information; for this reason, deeper networks, such as ResNet-60, have been used to extract more accurate information from the surroundings. Based on a feature extraction network proposed by Ding [14] et al. RL navigation performance is improved by simultaneously processing semantic segmented image and depth information.

Overall, RL-based navigation strategies are increasingly reliant on complex feature extraction methods and deeper neural network architectures to improve performance. This results in bloated strategies that are difficult to implement in embedded systems in real time. Furthermore, existing methods do not effectively address the inefficiency of the learning process and the poor safety of RL methods. In our method, we use human guidance to improve the RL performance, showing that simple networks and general image inputs are sufficient to accomplish favorable navigation results without stacking sophisticated tricks.

# III. METHODOLOGY

# A. Overview

The proposed RL navigation framework is illustrated in Fig. 1. An RL agent receiving semantic images and goal information is trained to navigate a vehicle in a complex simulation scenario with dynamic pedestrians and static obstacles. Due to a lack of prior knowledge, conventional interactions between the RL agent and the environment can result in suboptimal policies. Therefore, in the proposed framework, humans can intermittently supervise the RL training process and act via joysticks to guide the RL agent toward appropriate behaviors and avoid trapping into local optima. Humans gain full control of the system if they intervene, and the authority is returned to RL when they disengage from the system. In this context, a mixed interaction history is created (gradient line in the figure) that includes RL’s trial-and-error experience as well as human-guided experience. Within the framework, we propose a series of methods to enable seamless integration between human guidance and the RL agent, such that RL training performance and efficiency are significantly improved.

![](images/5576a63cefe9982b4e6e0ea4130aa741aef77ab383ba6b12ab79769206c3c343.jpg)  
Fig. 1. The overall framework of the proposed methodology. The RL agent is trained in simulation for navigation tasks, and humans can provide intermittent guidance (dotted red line). The interaction data with the environment under coupled actions is used for efficient RL training. A series of domain augmentation techniques are used for a better sim-to-real transfer. After training, an RL strategy is transferred to real-world navigation tasks, where humans can still take part if necessary, in case the RL is unable to operate occasionally due to the sim-to-real gap. Then, RL can be further improved through those human-involved interactions with the environment, allowing for fine-tuning.

After training for the above navigation task, the RL agent is transferred to a UGV and used in real-world navigation. While inputs and outputs are aligned in simulation and in real-world implementation, the scene features and ego kinetics are altered. A major objective is to enable the transferred RL agent to handle most tasks in the real world. Even so, the RL agent can still fail (i.e., cause a crash) in some corner-case scenarios due to sim-to-real gaps. Thus, the proposed framework allows humans to control the RL-driven UGV in the real world as well, wherein the RL strategy can be fine-tuned on-the-fly by learning from the demonstrations generated by human actions. In this way, the proposed navigation strategy can be adaptable to a wide range of conditions.

# B. Problem Formulation

The goal-oriented end-to-end navigation can be formulated as a Markov Decision Process (MDP), which is defined by a tuple $\{ { \mathcal S } , { \mathcal A } , { \mathcal P } , r \}$ . Given a time step $t$ , the agent receives a environment state variable $\mathbf { s } _ { t }$ from the state space $\boldsymbol { s }$ and outputs a control action $\mathbf { a } _ { t }$ from the action space $\mathcal { A }$ . In response to the action, the environment generates a reward signal $r _ { t } \in \mathbb { R } ^ { 1 }$ and follows the state transition dynamics $\mathcal { P }$ to transition to a new state $\mathbf { s } _ { t + 1 } \in S$ . In this context, the goal is to find a policy $\pi$ that at any time step $t$ , its action $\mathbf { a } _ { t } \sim \pi ( \cdot | \mathbf { s } _ { t } )$ can maximize the discounted cumulative reward $\textstyle \sum _ { t = 0 } ^ { \infty } \gamma ^ { t } \cdot r _ { t }$ ), where $\gamma \in ( 0 , 1 ]$ is the discount factor.

Accordingly, we describe the problem by defining the state space, action space, and reward function.

1) State Space: The state space $\boldsymbol { S }$ contains information about the surrounding environment and the ego agent, as well as information about the goal. This can be represented as

$$
\begin{array} { r } { \boldsymbol { S } = [ S ^ { \mathrm { e n v } } , S ^ { \mathrm { e g o } } , S ^ { \mathrm { g o a l } } ] , } \end{array}
$$

where $S ^ { \mathrm { e n v } }$ represents information extracted from a visual surrounding environment, $S ^ { \mathrm { e g o } }$ represents the inner information of the ego agent, including the velocity of the ego agent, and $S ^ { \mathrm { g o a l } }$ provides the goal-related features.

In specific, $S ^ { \mathrm { e n v } }$ is a latent representation collected from the encoder of an autoencoder network, which can decrease redundant and adversarial information. In this regard, the compressed RGB image collected from the front-view monocamera onboard iRGB is processed with semantic segmentation operations, as shown below

$$
\mathbf { i } = \Phi _ { \mathrm { s e g } } ( \mathbf { i } _ { \mathrm { R G B } } ; \theta _ { \mathrm { s e g } } ) ,
$$

where $\mathbf { i } \in \mathbb { R } ^ { H \times W }$ is the semantic image with the height $H$ and width $W$ pixels, $\Phi _ { \mathrm { s e g } } ( \cdot ; \theta _ { \mathrm { s e g } } )$ is the segmentation function with parameter $\theta _ { \mathrm { s e g } }$ .

The latent representation is then generated by convolution encoding three temporally consecutive images. Given a time step $t$ , this process is represented as

$$
\mathbf { z } _ { t } = \Phi _ { \mathrm { e n c } } \left( \left[ \mathbf { i } _ { t - 2 } , \mathbf { i } _ { t - 1 } , \mathbf { i } _ { t } \right] ; \theta _ { \mathrm { e } } \right) ,
$$

where $\mathbf { z } \in \mathbb { R } ^ { L }$ is the latent variable with size $L$ , $\Phi _ { \mathrm { e n c } } ( \cdot ; \theta _ { \mathrm { e } } )$ is the encoding function with parameter $\theta _ { \mathrm { e } }$ Φ (. Consequently, $S ^ { \mathrm { e n v } }$ is obtained by

$$
\begin{array} { r } { S ^ { \mathrm { e n v } } = [ { \bf z } ] . } \end{array}
$$

Then, $S ^ { \mathrm { e g o } }$ is represented as

$$
\begin{array} { r } { S ^ { \mathrm { e g o } } = \bigl [ v _ { \mathrm { e g o } } \bigr ] , } \end{array}
$$

$S ^ { \mathrm { g o a l } }$ indicates a local goal, and it can be represented as

$$
S ^ { \mathrm { g o a l } } = [ d , \alpha ] ,
$$

where $d$ and $\alpha$ are the normalized relative distance and angle to the goal position, respectively. Here we consider a 2-dimensional coordinate, and $d$ is calculated by

$$
d = \frac { \lVert \mathbf { p } _ { \mathrm { g o a l } } , \mathbf { p } _ { \mathrm { e g o } } \rVert _ { 2 } } { d _ { \operatorname* { m a x } } } ,
$$

where $\bf p _ { \mathrm { g o a l } }$ and $\mathbf { p } _ { \mathrm { e g o } }$ are the coordinate vector of the goal position and the current ego position, respectively, $\| \cdot \|$ is the L2 norm, and $d _ { \mathrm { m a x } }$ is the distance cap. $\alpha$ is calculated by

3) Reward Function: The reward function specifies what behaviors the ego agent should exhibit. The objective is to navigate to the goal position, avoid collisions, maximize driving efficiency, and maintain smooth lateral behavior.

First, the ego agent will receive an instant reward $r _ { \mathrm { g o a l } }$ when it reaches the goal position as

where $p \in [ - 1 , 1 ]$ is the pedal commander with a positive value [ 1 1]indicating acceleration and a negative value indicating deceleration, $\delta \in [ - 1 , 1 ]$ is the normalized steering commander wherein [ 1 1]positive and negative indicates leftward and rightward steering, respectively.

where $v _ { \mathrm { e g o } }$ is the overall velocity of the ego agent.

$$
r _ { \mathrm { g o a l } } = { \left\{ \begin{array} { l l } { C _ { 1 } } & { { \mathrm { i f ~ } } \mathrm { g o a l ~ r e a c h e s } } \\ { 0 } & { { \mathrm { o t h e r w i s e } } , } \end{array} \right. }
$$

Second, the ego agent will be punished by a large negative reward $r _ { \mathrm { f a i l } }$ when colliding with other objects as

$$
\alpha = \mathrm { w r a p T o P i } \left[ \arctan \left( \frac { \mathbf { p } _ { \mathrm { g o a l } , y } - \mathbf { p } _ { \mathrm { e g o } , y } } { \mathbf { p } _ { \mathrm { g o a l } , x } - \mathbf { p } _ { \mathrm { e g o } , x } } \right) \right] / \pi ,
$$

where wrapToPi represents an operation converting the calculated angle to $[ - \pi , \pi ]$ , and $x$ and $y$ represent the longitudinal [ ]and lateral axis of the coordinate, respectively.

$$
r _ { \mathrm { f a i l } } = { \left\{ \begin{array} { l l } { C _ { 2 } } & { { \mathrm { i f ~ c o l l i s i o n ~ h a p p e n s } } } \\ { 0 } & { { \mathrm { o t h e r w i s e } } , } \end{array} \right. }
$$

Third, the ego vehicle should reach its destination quickly, which encourages a higher speed. The corresponding reward $r _ { \mathrm { s p e e d } }$ is defined as

2) Action Space: The action space $\mathcal { A }$ contains pedal and steering commands that provide the ego agent with complete control. This can be represented as

$$
\begin{array} { r } { \mathcal { A } = [ p , \delta ] , } \end{array}
$$

$$
r _ { \mathrm { s p e e d } } = \omega _ { 1 } \cdot v _ { \mathrm { e g o } } ,
$$

where $\omega _ { 1 }$ is the weight.

In the end, a larger lateral operation brings a greater negative reward $r _ { \mathrm { l a t } }$ as

$$
r _ { \mathrm { l a t } } = \omega _ { 2 } \cdot | \delta | \cdot ( 1 + v _ { \mathrm { e g o } } ) ,
$$

where $\omega _ { 2 }$ is the weight. Here $r _ { \mathrm { l a t } }$ increases with speed since the lateral acceleration is linked to the speed, considering the vehicle kinetics.

The overall reward function is established by lumping the above four sub-terms as

$$
r = r _ { \mathrm { g o a l } } + r _ { \mathrm { f a i l } } + r _ { \mathrm { s p e e d } } + r _ { \mathrm { l a t } } .
$$

Apparently, a solution exists if $r _ { \mathrm { g o a l } }$ is activated, and a failure occurs if $r _ { \mathrm { f a i l } }$ is activated.

# C. Human-Guided RL Algorithm

RL is the tool to solve the formulated problem. Human guidance mitigates the risk of suboptimal policies generated by RL algorithms due to their sample inefficiency and inability to draw from prior knowledge. In this section, we present four ways of incorporating human guidance into the off-policy RL architecture. Our purpose is to integrate all these human guidance methods and create a Multiple Human-guided (Multi-Hug) RL algorithm to solve the problem.

1) Exploration Mechanism: RL explores the environment by adding random noise to its policy. In the case of a human participating in the training process of the RL, the human could take over and demonstrate some behaviors according to his or her prior knowledge, thereby augmenting the RL exploration process and improving training data quality.

In this context, the behavior policy $\pi ^ { b }$ of RL in the training process can be represented as

$$
\pi ^ { b } ( \cdot | \mathbf { s } _ { t } ) = ( \mathbf { I } - \mathbf { M } _ { t } ) \mathbf { a } _ { t } ^ { R L } + \mathbf { M } _ { t } \mathbf { a } _ { t } ^ { \mathcal { H } } ,
$$

where $\mathbf { M } \in \mathbb { R } ^ { \mathrm { d i m } ( \mathcal { A } ) \times \mathrm { d i m } ( \mathcal { A } ) }$ is a demonstration mask: it equals to an identical matrix $\mathbf { I }$ when human demonstration happens and a zero matrix in the non-demonstrated step, $\mathbf { a } _ { t } ^ { \mathcal { H } }$ represents the human’s action, and $\mathbf { a } _ { t } ^ { R L }$ is the RL’s action, defined by

$$
\mathbf { a } _ { t } ^ { R L } \sim \pi ( \cdot | \mathbf { s } _ { t } ; \phi ) ,
$$

where $\pi ( \cdot | \phi )$ represents the RL policy function with parameter $\phi$ ( ). Hereinafter, the parameter symbol $\phi$ will be omitted for brevity if there is no ambiguity.

By using the above behavior policy, the interaction between the agent and environment generates a tuple $\zeta$

$$
\begin{array} { r } { \zeta _ { t } = \{ \mathbf { s } _ { t } , \mathbf { a } _ { t } , \mathbf { M } _ { t } , r _ { t } , \mathbf { s } _ { t + 1 } \} . } \end{array}
$$

The tuple is then stored in the experience replay buffer that contains the training data. It is noted that $\mathbf { a } _ { t }$ refers to $\mathbf { a } _ { t } ^ { \mathcal { H } }$ when ${ \bf M } _ { t } = { \bf I }$ .

=2) Reward Shaping: Reward shaping is effective to address the suboptimal issue for MDP with sparse reward. An observer of the RL training process can view the moment the human takes over, i.e., the intervention moment, as negative feedback, since the agent is likely approaching failure or a local optimum at this moment. The intervention event $\mathcal { T }$ is identified by

$$
\mathcal { T } _ { t } = \left[ ( \mathbf { M } _ { t } = \mathbf { I } ) \wedge ( \mathbf { M } _ { t - 1 } = \mathbf { 0 } ) \right] ,
$$

where $\wedge$ is the logic ”and” symbol, indicating only the first step of a series of consecutive demonstrations is considered. Then, an intervention-based reward shaping term is defined as

$$
r _ { t } ^ { \mathrm { s h a p e } } = { \left\{ \begin{array} { l l } { C _ { 2 } } & { { \mathrm { i f ~ } } { \mathcal { T } } _ { t } = 1 } \\ { 0 } & { { \mathrm { o t h e r w i s e } } , } \end{array} \right. }
$$

which indicates that intervention-triggered states will be punished with a negative value equal to failure. This term is added to the original reward function when it is used.

3) Prioritized Experience Replay: The prioritized experience replay (PER) mechanism can have a significant impact on RL performance by increasing data utilization efficiency. An intuitive idea is that human guidance with high value can be prioritized based on the advantage of human demonstration over RL action. Assigning general priority to all tuples in PER is typically done by using the temporal difference (TD) error. Considering human guidance, the $Q$ value difference between human demonstration and RL action can be used to endow an additional level of priority to the tuple of experiences involving human demonstration.

In the conventional PER, the priority of a specific tuple $\zeta _ { i }$ is defined as

$$
\rho _ { i } = | \Delta _ { i } ^ { \mathrm { T D } } | + \varepsilon ,
$$

where $\varepsilon \in \mathbb { R } ^ { + }$ is a small positive constant to guarantee the value larger than zero, and the TD error $\Delta ^ { \mathrm { T D } }$ is defined based on value function $Q ( \cdot ; \theta )$

$$
\begin{array} { r } { \Delta _ { i } ^ { \mathrm { T D } } = r _ { i } + \gamma \cdot Q ( \mathbf { s } _ { i + 1 } , \pi ( \cdot | \mathbf { s } _ { i + 1 } ) ; \theta ) - Q ( \mathbf { s } _ { i } , \mathbf { a } _ { i } ; \theta ) , } \end{array}
$$

where $\theta$ represents the parameter of the value function. Hereinafter, symbol $\theta$ will be omitted if there is no ambiguity.

Based on this, in the human guidance-based PER method, the new priority $\hat { \rho } _ { i }$ is defined as

$$
\hat { \rho } _ { i } \equiv \rho _ { i } + ( \mathbf { M } _ { i } = \mathbf { I } ) \cdot \exp \left[ Q ( \mathbf { s } _ { i } , \mathbf { a } _ { i } ) - Q ( \mathbf { s } _ { i } , \pi ( \cdot | \mathbf { s } _ { i } ) ) \right] ,
$$

where exponential $Q$ value difference is called $Q$ -advantage, which indicates the advantage measure of the human action over the RL action when human demonstration exists.

As a result, the retrieving probability of the tuple $\zeta _ { i }$ is calculated by the following probability density function $p$ :

$$
p ( i ) = \frac { { \hat { \rho _ { i } } } ^ { \beta } } { \sum _ { k } { \hat { \rho _ { k } } } ^ { \beta } } ,
$$

where $\beta \in [ 0 , 1 ]$ is the scaling coefficient, and $k$ represents any [0 1]tuple in the buffer.

4) Learning Objective: When human demonstrations are available, it is reasonable to enable the RL agent to mimic human behavior. Hence, a behavior-cloning (BC) objective can be additionally added to the original learning objective of maximizing the $Q$ value.

By using a neural network as an approximator of the policy function, we define the objective ${ \mathcal { L } } ^ { \pi }$ as follows:

$$
\begin{array} { r } { \mathcal { L } ^ { \pi } ( \phi ) = \mathbb { E } _ { \zeta _ { i } } \left[ - Q ( \mathbf { s } _ { i } , \mathbf { a } _ { i } ^ { R L } ) + \boldsymbol { \omega } _ { i } \cdot \mathrm { s i m } ( \mathbf { a } _ { i } ^ { R L } , \mathbf { a } _ { i } ^ { \mathcal { H } } ) \right] , } \end{array}
$$

where $\omega$ is the weight of BC objective, and $\mathrm { s i m } ( \cdot )$ is the similarity ( )measure of two variables. In particular, the weight $\omega$ is calculated by the $Q$ -advantage instead of a constant as

$$
\omega _ { i } = \left\{ \begin{array} { l l } { \exp \left[ Q ( \mathbf { s } _ { i } , \mathbf { a } _ { i } ) - Q ( \mathbf { s } _ { i } , \pi ( \cdot | \mathbf { s } _ { i } ) ) \right] } & { \mathrm { i f } \mathbf { M } _ { i } = \mathbf { I } } \\ { 0 } & { \mathrm { o t h e r w i s e } , } \end{array} \right.
$$

and the similarity function can be varied according to the form of the variables. Without loss of generality, we consider a nondeterministic RL policy and a deterministic human action. Then the similarity is calculated by

$$
\begin{array} { r } { \sin ( \mathbf { a } _ { i } ^ { R L } , \mathbf { a } _ { i } ^ { \mathcal { H } } ) = \mathrm { N L L } _ { \mathrm { G a u s s i a n } } \left( \pi ( \cdot | \mathbf { s } _ { i } ; \boldsymbol { \phi } ) , \mathbf { a } _ { i } ^ { \mathcal { H } } \right) , } \end{array}
$$

where NLLGaussian represents the Gaussian negative log likelihood. In practice, the variance of the deterministic human action is assumed to be the same as the variance of the RL policy, in order to make the calculation tractable.

According to the above formulation, when a human demonstration is provided at the relevant experience tuple, the RL policy function will imitate the demonstration in addition to its original objective, i.e., maximizing $Q$ value. Furthermore, the importance of imitating human behavior is determined by the advantage of human demonstrations over RL actions.

5) Integration: Multi-Hug RL takes advantage of human guidance through the combination of the four mechanisms above. The overall algorithm procedure is described in Algorithm 1. It is noted that the foundation, namely the actorcritic RL algorithm, is omitted in this paper since it has been extensively studied.

Algorithm 1: Multi-Hug RL   

<table><tr><td>empty buffer D</td><td>policy network π(:lΦ),value network Q(·|0),</td><td>Input:maximum episode number E,batch size N,</td></tr><tr><td>forepisode=1 toE do</td><td></td><td></td></tr><tr><td></td><td>Reset environment state and set time step t = 1;</td><td></td></tr><tr><td></td><td>while environment state is not terminal do</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td>if not human intervened then</td><td></td></tr><tr><td></td><td>Set at = a𝑅L in Eqn. (16) and Mt = 0;</td><td></td></tr><tr><td></td><td>Set at = a² and Mt = I;</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td>Obtain reward rt and new state St+1;</td><td></td></tr><tr><td>rt=rt+rt shape.</td><td>Add reward shaping term in Eqn.(19) by</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td>Add tuple St = {St,at,Mt,rt, St+1} into D</td><td></td></tr><tr><td>Sample N tuples from D;</td><td>with initial priority βt = maXk&lt;t βk;</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td>to Eqn. (22);</td><td>Update priority β of each tuple in D according</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td>Update value network parameter 0 ;</td><td></td></tr><tr><td></td><td>Calculate policy objective L&quot;() in Eqn. (24);</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td>Update policy network parameter Φ;</td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>

# D. Sim-to-Real Transfer Technique

Changing the ego agent’s masses while keeping invariant the propulsion system to simulate different kinetics enables the policy to cope with a wide range of ego states in $S ^ { \mathrm { e g o } }$ and goal-related states in $S ^ { \mathrm { g o a l } }$ . Different mount positions and FoVs of the camera contribute to the variety of the RGB image iRGB, and the random noise adds the variety of the semantic image i, all of which affects the visual environment-related state variables in $S ^ { \mathrm { e n v } }$ .

2) Denoising Representation: The visual state variable provides the most information out of all RL state variables in this study. Therefore, the distributional differences between the visual state variable in simulation and real-world environments are particularly processed in this subsection.

Despite the expectation of a perfectly accurate semantic segmentation in (2), real-world image processing techniques produce numerous noises due to semantic segmentation errors. For an RL policy to generalize effectively from simulation to the real world, it is crucial to capture and represent these realistic disturbances within the simulated environment. Therefore, noise injection has been provided as a DR technique, allowing RL to be trained under conditions that closely mirror real-world scenarios, and promoting a more robust policy.

The RL policy $\pi ( \phi )$ is obtained through a training process in ( )the simulation environment. In this section, we introduce two techniques used in RL training to enable better generalization of the trained RL policy to real-world deployment.

1) Diverse Parameter Settings: We set diverse parameters in simulation as a domain randomization (DR) technique to better adapt to the sim-to-real transfer. The basic idea of DR is to set a variety of simulation environments to cover the distribution in the real world so that the trained policy can be adapted to the sim-to-real transition.

To enhance the RL’s denoising ability in the noisy environment, a denoising autoencoder network, as inspired by Vincent et al. [40], is proposed to establish the convolution encoding module in (3) for generating a noise-reduced feature space. This not only reduces the impact of image noise on the RL policy’s decisions but also highlights the most relevant and informative features of the visual state variable, thus improving the policy’s decision-making capabilities.

We define the simulation environment as the source domain $e _ { \xi }$ and the real-world environment as the target domain $e _ { \mathrm { t a r } }$ . In the source domain $e _ { \xi }$ , a set of $N$ randomization parameters constitute one configuration $\xi \in \Xi$ , where $\Xi \subset \mathbb { R } ^ { N }$ denotes the Ξ Ξconfiguration space. In this context, the objective of DR is to optimize the RL policy $\pi ( \phi )$ as

$$
\phi ^ { \star } = \underset { \phi } { \arg \operatorname* { m i n } } \big ( \mathbb { E } _ { \xi \sim \Xi } \left[ \mathbb { E } _ { \pi _ { \phi } , \zeta \sim e _ { \xi } } [ \mathcal { L } ^ { \pi } ( \phi ) ] \right] ,
$$

where discrepancies between $e _ { \xi }$ and $e _ { \mathrm { t a r } }$ are modeled as variability in the eξ .

In this study, the considered configuration space $\Xi$ includes the following randomization parameters:

mass of the ego agent   
mount position of the camera   
field of view (FoV) of the camera   
random noise on the semantic segmented image

Specifically, the autoencoder network $\Phi _ { \mathrm { d e c } } \big ( \Phi _ { \mathrm { e n c } } ( \cdot ) \big )$ , which consists of an encoder module $\Phi _ { \mathrm { e n c } }$ Φ (Φ ( ))and a decoder module $\Phi _ { \mathrm { d e c } }$ Φ Φis trained in the simulation environment, and fed the input of noise-injected image i and the label of non-noise image i. To train the network, data tuples $\{ \hat { \bf i } , \hat { \bf i } \}$ are collected by implementing a continuous uniform random policy in a simulation environment with random initial conditions. Nominating the dataset as $\mathcal { D } _ { \mathrm { a e } }$ the training objective is shown as

$$
\begin{array} { r } { \mathcal { L } ^ { \mathrm { e n c } } = \mathbb { E } _ { \{ \hat { \mathbf { i } } , \mathbf { i } \} \sim \mathcal { D } _ { \mathrm { a c } } } \left[ \lVert \mathbf { i } - \Phi _ { \mathrm { d e c } } ( \Phi _ { \mathrm { e n c } } ( \hat { \mathbf { i } } ; \boldsymbol { \theta } _ { \mathrm { e } } ) ; \boldsymbol { \theta } _ { \mathrm { d } } ) \rVert _ { 2 } ^ { 2 } \right] , } \end{array}
$$

where $\theta _ { \mathrm { e } }$ and $\theta _ { \mathrm { d } }$ represent the parameter of the encoder and decoder modules, respectively.

Once the well-trained network can filter the noises in the semantic images, we take out the encoder module and freeze its parameter. Afterward, this encoder $\Phi _ { \mathrm { e n c } } ( \cdot )$ is able to extract Φ ( )the noise-free representation of the input. In this way, the RL agent can be adapted to both the non-noisy simulation domain and the noisy real-world domain.

# IV. EXPERIMENTAL VALIDATION

The proposed methodology leverages human prior knowledge to improve the RL’s performance in UGV navigation tasks. Thus, we conduct experiments with the following purpose in mind. First, we validate that human guidance for RL is more effective than other prior knowledge-incorporation methods (i.e., reward shaping) or no prior knowledge at all. Then, we demonstrate that the proposed Multi-Hug RL is superior to state-of-the-art human-guided RL methods in solving the task in this study. After that, we show the superiority of the proposed navigation strategy over existing approaches in simulation and in the real world. Finally, we illustrate the continual learning ability of our Multi-Hug RL agent through small-scale human online demonstrations.

![](images/7ddfce733cee94ad492d8f8e5855a30e57e712e770dfc973225dea906fee21cb.jpg)  
Fig. 2. Experimental platform illustration. (a) HUNTER UGV of which the operating system is Ubuntu 18.04 and a variety of functions are based on Robot Operating System (ROS). (b) Flowchart of the RL-based navigation task on the HUNTER UGV.

To perform the above validations, in this section, we provide detailed descriptions of the experimental platform, setting, and baseline methods used.

# A. Experimental Platform

Simulations are performed on a computer with a common keyboard. The computer with an AMD 3900X CPU and an NVIDIA RTX 3080 GPU supports real-time calculations. The simulation software is CARLA, and the algorithm and scripts are programmed using Python. The neural network models are established using the PyTorch framework.

Real-world experiments are based on the HUNTER unmanned mobile platform (Fig. 2) of the Agilex robot, whose kinetics model adopts Ackermann steering. The used onboard sensor is ZED2i stereo binocular camera which has a builtin Inertial Measurement Unit (IMU). The computing unit is NVIDIA’s JETSON Xavier NX developer kit, which can directly parse the well-trained neural network model. The UGV chassis is connected with the computing unit through the CAN to USB module, and after receiving the speed and angle information from the processor, it drives the rear wheels for motion control.

In this study, all involved navigation strategies use the camera sensor only to conduct the navigation task. The positioning information is calculated through visual SLAM. All image processing and RL inference functions are completed onboard.

# B. Human Guidance Mode

We design the human guidance mode to achieve seamless engagement and disengagement of the human role in the RL process. Humans have the same perception information as the RL agent, i.e., the semantic image, and the distance to the goal. Since humans are better at providing heuristic instructions than precise numerical values, the human-action input mode is designed to facilitate heuristic guidance from humans.

1) Simulation Training: Humans give instructions in a simulation environment by pressing keys on a keyboard. Four types of instructions can be sent, including speeding up, slowing down, turning left, and turning right. A human can press a key once to indicate their primary intention (e.g., turn left), while the length of the press holding indicates a more specific command, e.g., humans can press and hold if they are not satisfied with the left-turn degree at the moment, where a longer holding generates a larger command value. The growth rate of the press holding for the corresponding command is 0.2 per second, which is empirically determined. In this way, the heuristic intention from the human end is translated into a specific demonstration action that can be utilized by the RL algorithm. The above process is described in Table I.

TABLE I COMMANDS AND THEIR CORRESPONDING KEYS   

<table><tr><td>Command</td><td>Key set</td><td>Growth rate</td></tr><tr><td>Speed-up</td><td>WorKey_up</td><td></td></tr><tr><td>Slow-down</td><td>S or Key_down</td><td>0.2 s-1</td></tr><tr><td>Turn-left</td><td>A or Key_left</td><td></td></tr><tr><td>Turn-right</td><td>Dor Key_right</td><td></td></tr></table>

![](images/ac423f92174c34aa92c864eb4722315e8221a03f1392c61c7ea0852d9fa23a7a.jpg)  
Fig. 3. Flowchart for human guidance during fine-tuning.

We use the Pygame toolkit to communicate between the keyboard and the running procedure. When a human action is sent, it will override the RL action of this time step.

2) Physical Fine-Tuning: Human guidance in real-world implementation is achieved similarly to training in simulation. In comparison with simulation, however, there are more operations that need to be handled by the human due to a more complex communication between the human and UGV. As a result, the keyboard is replaced by a joystick for more efficient human operation. The joystick is connected to the host computer and a human observes the real-time semantic video feed from the onboard camera and the goal information to conduct remote operations. Data is transmitted between the host computer and UGV via 5G network. Three buttons are enabled on the joystick for claiming engagement, terminating engagement, restoring RL control, and pulling the joystick in four directions corresponding to the commands in Table I. The details are depicted in Fig. 3, and the application process can be found in the final part of our demo video.

# C. Baseline Methods

We use a series of baseline methods for comparatively evaluating our method. Inputs and outputs of all baselines are the same as those of the proposed method.

- SAC [41]: a state-of-the-art non-human guided RL algorithm, which has been extensively applied in autonomous driving problems. We train a SAC-based goal-conditioned navigation strategy, for comparatively evaluating the effectiveness of the proposed human guided RL method.

![](images/dac6b6432e1068a66e721c515d3dd651c11e3ce29821969687098d0340f2ed46.jpg)  
Fig. 4. The architecture of involved neural networks. (a) An encoder-decoder network is trained to filter the noise in input semantic images. (b) Policy network of the RL agent, where the well-trained encoder in (a) is used to generate denoised compact representations as the environmental information for RL.

$S A C +$ potential-based reward shaping $( S A C + P S )$ : an additional potential reward term [42] is conferred on the SAC-RL agent. At an arbitrary moment, we take the distance from the goal location, strong prior information, as an additional reward signal, which further encourages the RL agent to reach the goal. We train this baseline to investigate whether our human guidance is superior to conventional prior knowledge incorporation methods.

- $S A C { + } B C$ : a variant of the far-reaching human-guided RL algorithm $\mathrm { T D } 3 { + } \mathrm { B C }$ [43]. $\mathrm { T D } 3 { + } \mathrm { B C }$ is a deterministic RL model developed for offline RL, and it achieves good performance by adding a normalized BC objective to the original RL objective. We inherit its main principle and implement it based on the SAC algorithm to achieve a $\mathrm { S A C + B C }$ method, which represents the state-of-the-art human-guided RL method. Hence, we could use it for comparatively evaluating the advance of the proposed Multi-Hug RL algorithm.

TABLE II PARAMETER SETTINGS FOR UGV NAVIGATION BASED ON MULTI-HUG RL AND BASELINE RLS   

<table><tr><td>Parameter</td><td>Value</td></tr><tr><td>image statevariable size (H,W)</td><td>90,180</td></tr><tr><td>navigation distance cap dmax (m)</td><td>50</td></tr><tr><td>goal reaching threshold (dthres)</td><td>0.03</td></tr><tr><td>Reward term weight (Ci,C2,ω1,ω2)</td><td>10,-10,0.2,-0.1</td></tr><tr><td>discount factor y</td><td>0.99</td></tr><tr><td>minibatch size N</td><td>32</td></tr><tr><td>reply buffer size</td><td>5e5</td></tr><tr><td>priorityreplay factor β</td><td>0.6</td></tr></table>

- TEB [45]: a conventional model-based method for planning UGV routes to specific goal positions. Despite its optimality, TEB needs to scan its surroundings and establish a local map beforehand. In this study, we compare the proposed RL-based navigation, a map-free method, with TEB in multiple aspects of performance.

- $H A C O ^ { * }$ : $\mathrm { H A C O ^ { * } }$ : a variant of Human-AI Copilot Optimization (HACO) [25], which is a human guided offline RL algorithm that aims to minimize human intervention frequency by creating a cosine similarity-based intervention penalty term and an associated value function. We inherit its penalty mechanism, utilize SAC as the foundation, and modify it into a version suitable for online RL, designating it as $\mathrm { H A C O ^ { * } }$ for distinction.

$D Q f D ^ { * }$ : a variant of Deep Q-learning from Demonstrations (DQfD) [19], which is a human guided RL algorithm that encourages imitating human behaviors by adding a hinge loss to the Q value objective and ensuring the value of the human demonstration action to be always greater than other actions by at least a invariant gap. We inherit its value objective mechanism, and utilize SAC as the foundation to make it a continuous-action RL, designating it as DQfD\* for distinction.

- HG-DAgger [44]: a state-of-the-art imitation learning (IL) algorithm that can learn from human-in-the-loop demonstrations to mitigate the distributional shift problem and thus improve performance. We provide it to explore the superiority of human guided RL compared to the IL.

# D. Implementation Details

1) Neural Network: We implement Multi-Hug RL based on the SAC algorithm in solving the UGV navigation problem. Table II provides the experimental parameter setting. The policy and value functions, as well as the encoder are established using neural networks. Involved network structure and major parameters are depicted in Fig. 4. It is noted that the value network has a similar structure as the policy function, except that the action variable is added as an input and the output is replaced by a $Q$ value. Hence, the value network is not shown in Fig. 4 for brevity.

2) Simulation Scene: To train the RL-based strategy, we create a dynamic and highly random scenario in the simulator. Specifically, a rectangle-shaped enclosed area approximating $3 0 \times 5 0 \mathrm { ~ m ~ }$ with walls on all sides is used. As shown in Fig. 5, the spawn point (position and orientation) of the ego vehicle is randomly selected from the entire area, while the goal point (position) is then randomly generated within a ring area [5, 20] m from the spawn point. This range is intended to simulate a local navigating task. The obstacles around the ego vehicle consist of static objects and dynamic pedestrians. In particular, 40 pedestrians are spawned randomly in the area in each episode, with $70 \%$ moving at random speeds between [0.5, 1.5] $\mathrm { m / s }$ and the rest standing still. The moving pedestrians constantly move between opposing walls, and will stop if the ego vehicle is within $2 \textrm { m }$ and encroaches on their paths, i.e., the ego vehicle’s projection partially overlaps pedestrians’ routes. Overall, the ego vehicle is supposed to reach a specific goal position without colliding with any walls or obstacles.

![](images/e6f3a4e607ed629aab9c11cb140efe7b646ae57bd442b3f0004e3850c4d9d2a8.jpg)  
Fig. 5. Navigation task schematic diagram. (a) Scene definition in the simulation, where the ego vehicle spawn point is randomly selected from the enclosed area (light gray), while its goal position (star) is randomly generated from a ring (dark gray) around it. (b). Rendering scene in the simulation, where the ego vehicle should reach the goal (red point, visualized in the scene) without colliding with any static or movable objects.

![](images/cb0fbc58afce4470eaaf44312172ab6f00c797b15265e3b99b8a6cc3d4d18800.jpg)  
Fig. 6. Example semantic images collected from (a) simulator and (b) realworld onboard processing unit. For data augmentation, noises of mistakenly segmented rectangle-shaped areas are added to (a), which are similar to noises of real-world segmentation in (b).

We utilize the CARLA simulator to develop the virtual environment. The simulator’s camera sensor can directly output semantic segmented images, which contain three types of semantic information: drivable areas, pedestrians, and other non-drivable areas. Here we separate pedestrians alone since they are moving objects and need special attention. An example semantic image collected from the simulator is illustrated in Fig. 6(a), wherein the noise is set according to the previously mentioned DR technique. The other DR variables are as follows: for each training episode, the vehicle takes a random mass of 0.5 to 1.5 times its normal mass, the camera’s mounting height is randomly selected between $[ 0 . 5 , 1 . 1 ] \mathrm { m }$ , and the FoV is randomly selected between [90, 100, 110, 120] degree. The simulation adopts a fixed rendering frequency of $1 0 ~ \mathrm { H z }$ , whereas the RL agent working frequency is $5 \mathrm { H z }$ , meaning that a unit time step $t$ of MDP is $0 . 2 \ : \mathrm { s } .$ . The ego vehicle follows the Ackermann steering feature, and the maximum longitudinal speed of the ego vehicle is $1 \mathrm { m / s }$ , to fit a low-speed real-world scene.

3) Real-World Scene: In the real-world experiment, the RLled UGV performs a local navigation function on university scenes, and the task is to reach a nearby target area. There are static and moving objects around, as shown in Fig. 7, and the UGV must avoid colliding with anything. Moving objects include both real people and mobile platforms (other objectcarrying UGV). In qualitative experiments, human participants are employed to test the feasibility of the strategy. In quantitative experiments, we use two mobile platforms shown in Fig. 7(c) with controllable and accurate execution capability to play the role of moving objects, so that we can compare different strategies fairly. Specifically, the two mobile platforms travel round trips at a speed of $1 ~ \mathrm { m / s }$ in the area indicated in Fig. 7(c). The two start simultaneously with opposite orientations and have a $2 \mathrm { m }$ distance difference at initial.

![](images/a873b013946f82608036d5617acea1453e684f9baa3a4f96e40b940d3b5c921f.jpg)  
Fig. 7. Real-world navigation task schematic diagram. (a) Scene illustration. (b) Real people-involved scene illustration. (c) Mobile platform-involved scene illustration, which is used for quantitative evaluation.

The goal-related distance information can be obtained through techniques such as GPS (outdoor), and camera. In our case, we use visual SLAM based on a depth camera to accomplish this function. We utilize SegFormer [46], a well-developed tool to generate semantic segmented images after receiving real-time collected images. Semantic segmented objects are also categorized into three groups that are aligned with the simulation. A semantic image generated in this way can be seen in Fig. 6(b), in which there are segmentation noises as a result of driving vibrations, lighting conditions, and complex surrounding information. Receiving state information and making decisions occur at $5 \ \mathrm { H z }$ , in alignment with the simulation. The UGV kinetics and surrounding environment are different from those in simulation, which can better embody the generalization ability of the RL-based strategy.

# E. Evaluation Metrics

The UGV navigation strategy is evaluated in simulation and real-world experiments. This section describes the metrics used to evaluate navigation performance.

1) Simulation: RL training is executed in simulation, and we use the average reward of an episode to assess the comprehensive training performance. After that, a series of simulation episodes with randomly generated scene features are used to test the post-trained RL agent. To evaluate this process, we use safety rate, success rate, and reaching time. The safety rate and success rate are calculated based on the number of episodes without collisions and achieving the goal within the total episode number, respectively. The time required to reach the goal is calculated within the episodes where all agents are successful.

2) Real-World Experiment: The navigation strategy is deployed in two real-world scenes (static and dynamic). Despite eliminating the randomness of surrounding environments in both scenes, we conduct five trials for each strategy according to [47] to reduce aleatoric uncertainty. In addition to the metrics used for post-trained RL agents in simulation, we provide four metrics to further evaluate the trajectory planning performance within the successful episodes. 1) Average speed of a trial, which indicates mobility and efficiency. 2) Travel distance it takes to reach the goal, which evaluates the efficiency and smartness of the trajectory planning. 3) Average curvature of a trial, which measures the smartness of the trajectory planning. 4) Average angular acceleration of a trial, which assesses the trajectory’s lateral smoothness.

# V. RESULTS AND ANALYSIS

In this section, we first train and evaluate the proposed and baseline RL navigation strategies in simulation. Then, the wellbehaved strategies are transferred to our real-world UGV and a comprehensive comparison is performed. Finally, we test the fine-tuning feasibility of our human-guided RL strategy.

# A. Training and Autonomous Navigation in Simulation

1) Performance Evaluation of Multi-Hug RL: First, we evaluate the proposed Multi-Hug RL algorithm against other RL baselines. A fair comparison is achieved by performing each method five times using an identical random seed sequence, and by involving the human participant only in specified episodes. In specific, for human-involved RL methods, humans are only involved in episodes 100 to 200 in every 1,000 episodes. The training rewards are shown in Fig. 8. Vanilla SAC exhibits a slow upward curve due to lacking efficient exploratory mechanisms. In contrast, all RLs incorporating prior knowledge are more efficient. This confirms RL can benefit from prior knowledge. By utilizing human guidance efficiently, the proposed RL agent improves its policy rapidly, achieves the highest asymptotic performance, and enjoys the minimum performance variation. The $\mathrm { H A C O ^ { * } }$ baseline records the second-best results, trailed by $\mathrm { D Q f D ^ { * } }$ , $\mathrm { S A C + B C }$ , and $\mathrm { S A C { + P S } }$ . These results suggest that human guidance, owing to its directness and ability to convey more targeted prior information, can enhance learning efficiency more effectively than reward shaping in RL. Even so, $\mathrm { S A C + B C }$ and DQfD\* drop in the final stages, and their performance is highly variable across trials, showing that the direct combination of BC objective and RL can create instability. By comparison, the proposed method allows RL to learn differently based on human’s advantage over RL policy, which is less intrusive on mature RL policies. Moreover, our method uniquely amalgamates all human guidance mechanisms within RL, enabling a comprehensive superiority over HACO\*. As such, the proposed method excels over the existing human-guided RL on learning efficiency, asymptotic performance, and stability.

A comparison is made between the post-trained RL agents with respect to safety, success rate, and goal-reach time. In addition to RL, the human who provides guidance is also asked to perform this test for providing a benchmark. The performance of each candidate is assessed by navigating through different random scenes 50 times. The results are provided in Table III. The proposed RL agents, $\mathrm { D Q f D ^ { * } }$ , and $\mathrm { S A C + B C }$ are safe in all trials, but their ability to attain goals varies significantly. DQfD\* and $\mathrm { S A C + B C }$ are frequently trapped in situations where they cannot escape, causing them to stop permanently and be unable to accomplish their goals. In comparison, the other RL baselines obtain a higher goal-reaching performance but sacrifice safety to different extents. After that, the time efficiency within those successful episodes is evaluated. Since humans take longer to reach their goals, RL navigation can be considered more time-efficient but less safe. DQfD\* and $\mathrm { S A C + B C }$ rely heavily on human guidance, which results in their poorest time efficiency among RL candidates. By contrast, the proposed algorithm balances human guidance and the RL objective, combining safety with efficiency and achieving maximum performance. All the above results show the proposed human-guided RL method outperforms other baseline methods in simulations.

![](images/0a57f58b6f4582d6e4b7a9f4f5db24dc4153c4b6d96838d86d091209c3380982.jpg)  
Fig. 8. Training rewards of different RL methods: (a) proposed method, (b) $\mathrm { S A C + B C }$ , (c) $\mathrm { H A C O ^ { * } }$ , (d) $\mathrm { D Q f D ^ { * } }$ , (e) ${ \mathrm { S A C } } +$ potential-based reward shaping, and (f) vanilla SAC. The error bar refers to the standard deviation, same hereinafter.

TABLE III TASK COMPLETION RESULTS OF DIFFERENT STRATEGIES IN SIMULATION   

<table><tr><td></td><td>Safety rate (%)</td><td>Success rate (%)</td><td>Reaching time (s)</td></tr><tr><td>Proposed</td><td>100.0</td><td>98.0</td><td>9.4±2.9</td></tr><tr><td>SAC+BC</td><td>100.0</td><td>68.0</td><td>12.8±3.5</td></tr><tr><td>HACO*</td><td>94.0</td><td>90.0</td><td>10.5±3.3</td></tr><tr><td>DQfD*</td><td>100.0</td><td>76.0</td><td>13.1±2.9</td></tr><tr><td>SAC+PS</td><td>92.0</td><td>82.0</td><td>10.5±3.4</td></tr><tr><td>Vanilla SAC</td><td>92.0</td><td>82.0</td><td>10.4±3.5</td></tr><tr><td>Human</td><td>100.0</td><td>100.0</td><td>13.5±4.0</td></tr></table>

2) Ablation Study of Multi-Hug RL: Then, an ablation study is performed for investigating the contribution of each component of the Multi-Hug RL method. Among the four components in Section III-C, the human-involved exploration mechanism does not need to be ablated since it is the premise of human guidance existing in RL. Accordingly, three other components, human-guided reward shaping (H-RS), human-guided PER (H-PER), and human-guided learning objective (H-OB) are ablated separately in the training stage. Based on the same setup as in the foregoing section, five trials are conducted. The mean of the average rewards is compared, whereby the percentage of ablated candidates over the proposed method is calculated, as shown in Fig. 9. Throughout the training session, eliminating the H-RS can result in roughly $3 \% - 4 \%$ performance loss, showing its relatively small contribution. H-PER shows a remarkable effect in accelerating the learning progress of RL, with significant rewards degradation $( 2 0 \% - 3 0 \% )$ in the early stages without it, and around $8 \%$ loss of final scores without it. The H-OB has the greatest effect on the asymptotic performance of the Multi-Hug RL, with the agent achieving a $30 \%$ lower final reward without the proposed objective function. As shown above, each component contributes to the Multi-Hug RL’s learning ability.

TABLE IV TASK COMPLETION RESULTS OF DIFFERENT NAVIGATION STRATEGIES IN THE REAL-WORLD EXPERIMENTS   

<table><tr><td rowspan="2">Reaching time (s,↓)</td><td colspan="6">Scene 1: Static Obstacles</td><td colspan="6">Scene 2:Dynamic Obstacles</td></tr><tr><td>Trial 1</td><td>Trial 2</td><td>Trial 3</td><td>Trial 4</td><td>Trial5</td><td>Average</td><td>Trial 1</td><td>Trial 2</td><td>Trial 3</td><td>Trial 4</td><td>Trial5</td><td>Average</td></tr><tr><td>Proposed</td><td>14.9</td><td>14.3</td><td>14.5</td><td>14.7</td><td>14.3</td><td>14.5±0.3</td><td>15.1</td><td>15.5</td><td>15.2</td><td>15.3</td><td>15</td><td>15.2±0.2</td></tr><tr><td>SAC+BC</td><td>27.7</td><td>27.2</td><td>29.4</td><td>27.5</td><td>27.7</td><td>27.9±0.9</td><td>1</td><td></td><td></td><td></td><td>二</td><td></td></tr><tr><td>HACO*</td><td>18.0</td><td>17.4</td><td>19.5</td><td>21.0</td><td>18.9</td><td>19.0±1.3</td><td>18.9</td><td>19.9</td><td>19.7</td><td>20.1</td><td>18.8</td><td>19.5±0.5</td></tr><tr><td>DQfD*</td><td>27.1</td><td>27.1</td><td>26.5</td><td>28.3</td><td>27.5</td><td>27.3±0.6</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>一</td></tr><tr><td>Vanilla SAC</td><td>17.4</td><td>17</td><td>20.4</td><td>18.5</td><td>19.1</td><td>18.5±1.4</td><td>19.7</td><td>19.1</td><td>19.8</td><td>19.4</td><td>17.6</td><td>19.2±0.9</td></tr><tr><td>HG-DAgger</td><td>18.4</td><td>18.3</td><td>18</td><td>18.2</td><td>18.1</td><td>18.2±0.2</td><td>1</td><td>一</td><td>1</td><td></td><td>1</td><td></td></tr><tr><td>TEB</td><td>16.4</td><td>17.4</td><td>15.4</td><td>16</td><td>14.5</td><td>15.9±1.1</td><td>29.7</td><td>29.8</td><td>25.7</td><td>25.2</td><td>27.3</td><td>27.6±2.2</td></tr></table>

Note: Average performance is represented by the mean value and the standard deviation.In Scene 2, $\mathrm { D Q f D ^ { * } }$ and $\mathrm { S A C + B C }$ freeze in front of static objects in all trials,while HG-DAgger collides with dynamic objects in all trials.

![](images/d59be3d5a7cc4e828e3506a7352dc4945bd2c5fa36e41903a689f2c3daa0d19e.jpg)  
Fig. 9. Result of the ablation study, where the matrix number represents the rate of the average reward value of ablation candidates relative to the proposed method at the same training stage.

# B. Autonomous Navigation Performance in the Real World

The well-trained RL strategies in Section V-A are transferred to our UGV platform. We utilize the RL navigation strategies based on the proposed, $\mathrm { S A C + B C }$ , HACO\*, $\mathrm { D Q f D ^ { * } }$ , and Vanilla SAC approaches, as $\mathrm { S A C { + P S } }$ shows highly similar performance to the vanilla one after training. In addition, the imitation learning baseline, HG-DAgger, and the conventional model-based baseline, TEB, are also involved and evaluated comparatively. This evaluation aims to investigate the advantage of our method over existing learning-based (human-guided RL, vanilla RL, IL) and model-based approaches.

The qualitative assessments of the feasibility of our strategy is presented in parts 1-2 of the demo video, wherein the UGV can reach the goal in diverse environments (indoor and outdoor) with collision-avoidance around dynamic obstacles.

The quantitative experiments are performed in a static scene (Fig. 7(a)) and a dynamic scene (Fig. 7(c)). The maximum speed of the ego UGV is set as $0 . 6 \mathrm { m } / \mathrm { s }$ . The initial position and target area are manually set and invariant in two scenes, and the linear distance between them is approximately $6 . 5 \mathrm { m }$ . To determine the goal attainment capability of the candidates, we perform each of them five times, and the results are demonstrated in Table IV. All seven strategies are able to complete the navigation task in the scene with static obstacles, but their efficiency, as measured by the time taken to reach the goal, varies widely. The proposed strategy has the best planning performance in all trials by using the least amount of time to achieve the goal (with $p < 0 . 0 5$ 0 05in comparison with all other candidates). Model-based strategy TEB obtains the second best place, but its performance is fluctuating across trials. The uncertainty generated by simultaneous mapping and planning in the context of an unknown global map is partially to blame. HG-DAgger, $\mathrm { H A C O ^ { * } }$ , and Vanilla SAC have roughly the same time consumption on average, but the RL strategies are more diverse and IL is more stable. DQfD\* and $\mathrm { S A C + B C }$ score the lowest in all trials, contrasting with their simulation performance ranking. As for the dynamic scene, $\mathrm { D Q f D ^ { * } }$ , $\mathrm { S A C + B C }$ , and HG-DAgger fail to complete the task. In particular, $\mathrm { D Q f D ^ { * } }$ and $\mathrm { S A C + B C }$ are forced into a trap by dynamic objects and freeze in place in front of obstacles. While they hold safety, their planning performance is unsatisfactory. HG-DAgger collides with dynamic objects every time, which is probably caused by the shifting distribution. The proposed strategy defeats the other three counterparts and is followed by Vanilla SAC (with $p < 0 . 0 0 1$ on their performance differ-0 001ence). Compared to RL-based strategies, the performance of TEB markedly deteriorates in the presence of dynamic objects. This demonstrates that RL methods possess superior generalization capabilities. Overall, the dynamic-obstacle scene poses additional challenges that impair the conventional model-based method and invalidate the IL. Clearly, the RL does better at generalizing. Nevertheless, DQfD and $\mathrm { S A C + B C }$ , heavily reliant on imitating human policy, fail to perform effectively, and HACO\* displays inferior performance. These observations underscore our method’s particular advancement.

For a better understanding of the differences among strategies in goal-reaching ability, we provide multiple metrics to assess the comprehensive performance. The results of scene 1 with static obstacles are shown in Fig. 10. The average speed and travel distance in subfigures (a) and (b) together determine the navigation efficiency. Our strategy has the fastest speed among all strategies and a shorter distance compared to TEB, explaining its highest navigation efficiency. Despite the high speed, HACO\* and Vanilla SAC travel significantly longer distances than TEB, causing them to take longer. In comparison, $\mathrm { D Q f D ^ { * } }$ , $\mathrm { S A C + B C }$ , and HG-DAgger move much more slowly. Their heavy reliance on human demonstrations explains these results, which agree with the simulations in Table III. Apart from the distance metric that evaluates the planning ability, the average curvature demonstrated in Fig. 10(c) can be used to further describe the straightness of the travel trajectory. In addition, the average angular acceleration in subfigure (d) depicts the driving smoothness. The performance rankings of both metrics closely resemble those of the distance metric, in which $\mathrm { H A C O ^ { * } }$ and Vanilla SAC are validated to be remarkably radical and dynamic. We then evaluate the strategies in scene 2 with dynamic obstacles. In Fig. 11, DQfD\*, $\mathrm { S A C + B C }$ , and HG-DAgger are not included as they are unable to complete the task. Our strategy maintains the highest average speed among candidates, while minimizing travel distance and curvature compared to $\mathrm { H A C O ^ { * } }$ and Vanilla SAC, which rationalizes its favorable efficiency in Table IV. Its ability to plan lateral behavior is also demonstrated by a minimum angular acceleration. The model-based TEB greatly reduces its speed in this dynamic scene, which highlights the advantage of RL navigation.

![](images/16b4ab272f0db9d0e947d40ffee89c4d76a7eb1dcd2c6c508dd71fb3abc17ce5.jpg)  
Fig. 10. Comprehensive performance of different strategies in the real-world static scene. (a) Average speed of the episode. (b) Distance traveled until the goal is reached in the episode. (c) Average curvature of the episode. (d) Average angular acceleration (absolute value) of the episode.

Additionally, we test the generalization of our strategy in video part 3. With the sim-to-real transfer technique in Section III-D, our strategy can perform navigation when transferred to another UGV with different kinetics. Furthermore, it performs all functions in the moving-obstacle scene even with poorly segmented input images. The application of our strategy can therefore be extended to a wider range of situations.

![](images/b907fb740a2a07248f8d6ebee827d1ccfa3ed8f3ca374fa267dc14328cd49a62.jpg)  
Fig. 11. Comprehensive performance of different strategies in the real-world dynamic scene. (a) Average speed of the episode. (b) Distance traveled until the goal is reached in the episode. (c) Average curvature of the episode. (d) Average angular acceleration (absolute value) of the episode.

# C. Fine-Tuning in Untrained Scene by Human Guidance

Given that conventional RL methods rely on large-scale data to iteratively optimize their objectives (the long-term value estimation) and the high cost of trial-and-error in the real world, it is hard for the post-trained RL agent to targetily improve itself from a small amount of data. Our method, instead, has the potential to be efficiently fine-tuned due to the proposed learning mechanism. Hence, this section tests the feasibility of our Multi-Hug RL-based navigation in terms of fine-tuning using small-scale online human guidance.

The UGV is placed in a corner-case scenario where the obstacle type and visual features are beyond those of the training data set, which can make our RL strategy invalidated. Following the procedure in Section IV-B2, a human participant supervises the navigation task remotely and provides guidance when approaching crashes. Fig. 12 illustrates a typical moment in this process. As the RL-driven UGV approaches an obstacle table, a human takes over the control by manipulating the UGV with a joystick. Following escape from the risky situation, the RL is fine-tuned based on this small set of data (states and actions demonstrated by the human). Fig. 13 illustrates two consecutive episodes of RL navigation execution while under human guidance and after. In the first episode, the RL strategy produces the UGV trajectory as shown in light blue, with a tendency to move to the right front, as shown by the dotted arrows. To prevent UGV from colliding with the table, the human intervenes and takes control which generates the yellow trajectories in subfigure (a). Human interventions save the RL-driven UGV from failure twice in the first episode. As a result, the RL can independently perform the task safely in the second episode, as shown in subfigure (b), where the orange path illustrates the RL-driven trajectory. The detailed process is provided in part 4 of the demo video.

![](images/3889daa007aabce48b71d496ce24028fde60a690730f78376c1de4ef5ec026d8.jpg)  
Fig. 12. Illustration of a human-in-the-loop RL execution. (a) First-person view by the UGV’s onboard camera. (b) Third-person view where the human participant intervenes and provides guidance using the joystick. (c) Semantic image used for RL input. (d) Runtime trajectory of the RL-led UGV.

![](images/6884fb3751585e03e21dd65dbb13ab5ef1b844f57248b3d2a841bb90d5af1feb.jpg)  
Fig. 13. Multi-Hug RL-based UGV trajectories in the human fine-tuning scene. (a) The first trial in which a human-provided guidance twice to help RL avoid collisions in an untrained scenario. (b) Second trial in which RL achieves collision-free navigation independently.

In this experiment, our strategy exhibits good fine-tuning performance, which is promising for the real-life deployment of navigation strategies based on our RL method since it allows using little human guidance to overcome corner case problems. This fine-tuning ability is attributed to our proposed learning objective. In this way, our method can be applied to a wide range of applications such that the requirement for pure human remote control can be greatly reduced by RL, while RL’s safety and goal-achieving performance can be ensured by only a few human guidance sessions.

# VI. CONCLUSION

In this paper, we present a novel human-guided RL framework to address the navigation problem of UGVs. We utilize human demonstrations to improve RL data quality, and particularly propose and integrate three mechanisms: human-guided learning objective, prioritized human experience replay, and human intervention-based reward shaping, to maximize the utility of human guidance. Our method is trained for UGV navigation in a simulation and validated to significantly improve the performance and efficiency of RL, and evaluated as superior to existing RL methods involving prior knowledge. Our RL strategy has been successfully transferred to real-world UGVs, thanks to the use of sim-to-real transfer techniques. In qualitative experiments, we validate the navigational ability of our strategy in diverse environments with static and dynamic obstacles, and the robustness of the strategy when input features and ego vehicle dynamics greatly change. In quantitative experiments, we evaluate the advantage of our strategy over existing learning-based and model-based strategies with respect to feasibility, safety, and efficiency. A further contribution of this study is the validation of the effectiveness of online fine-tuning within our method, whereby small-scale human guidance can be used to targetily improve a post-trained RL agent in an online manner.

Our method can be applied to a wide range of applications such that the requirement for pure human remote control can be greatly reduced by RL, while RL’s safety and goal-achieving performance can be ensured by only a few human guidance sessions. Our study’s limitations include the suboptimal performance of the single-angle camera-based perception system, which can struggle with detecting low obstacles appearing suddenly in front of the UGV, leading to potential collisions. Another limitation is the dependency on human monitoring, which may be burdensome and lacks an automated solution for detecting RL failures, highlighting a crucial area for future research.

# REFERENCES

[1] P. Tokekar, J. V. Hook, D. Mulla, and V. Isler, “Sensor planning for a symbiotic UAV and UGV system for precision agriculture,” IEEE Trans. Robot., vol. 32, no. 6, pp. 1498–1511, Dec. 2016.   
[2] X. Wang et al., “Vision-language navigation policy learning and adaptation,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 43, no. 12, pp. 4205–4216, Dec. 2021.   
[3] J. Ni, J. Hu, and C. Xiang, “Robust control in diagonal move steer mode and experiment on an X-by-wire UGV,” IEEE/ASME Trans. Mechatronics, vol. 24, no. 2, pp. 572–584, Apr. 2019.   
[4] Y. Wu, Y. Li, W. Li, H. Li, and R. Lu, “Robust lidar-based localization scheme for unmanned ground vehicle via multisensor fusion,” IEEE Trans. Neural Netw. Learn. Syst., vol. 32, no. 12, pp. 5633–5643, Dec. 2021.   
[5] S. Karaman, M. R. Walter, A. Perez, E. Frazzoli, and S. Teller, “Anytime motion planning using the RRT\*,” in Proc. IEEE Int. Conf. Robot. Automat., 2011, pp. 1478–1483.   
[6] T. Mercy, R. Van Parys, and G. Pipeleers, “Spline-based motion planning for autonomous guided vehicles in a dynamic environment,” IEEE Trans. Control Syst. Technol., vol. 26, no. 6, pp. 2182–2189, Nov. 2018.   
[7] Y. Tang et al., “Perception and navigation in autonomous systems in the era of learning: A survey,” IEEE Trans. Neural Netw. Learn. Syst., early access, Apr. 28, 2022, doi: 10.1109/TNNLS.2022.3167688.   
[8] B. Lin, Y. Zhu, Y. Long, X. Liang, Q. Ye, and L. Lin, “Adversarial reinforced instruction attacker for robust vision-language navigation,” IEEE Trans. Pattern Anal. Mach. Intell., vol. 44, no. 10, pp. 7175–7189, Oct. 2022. [9] Z. Rao et al., “Visual navigation with multiple goals based on deep reinforcement learning,” IEEE Trans. Neural Netw. Learn. Syst., vol. 32, no. 12, pp. 5445–5455, Dec. 2021.   
[10] Z. Wei, Z. Quan, J. Wu, Y. Li, J. Pou, and H. Zhong, “Deep deterministic policy gradient-DRL enabled multiphysics-constrained fast charging of lithium-ion battery,” IEEE Trans. Ind. Electron., vol. 69, no. 3, pp. 2588–2598, Mar. 2022.   
[11] J. Wu, Z. Huang, and C. Lv, “Uncertainty-aware model-based reinforcement learning: Methodology and application in autonomous driving,” IEEE Trans. Intell. Veh., vol. 8, no. 1, pp. 194–203, Jan. 2023.   
[12] J. Wu, Z. Huang, Z. Hu, and C. Lv, “Toward human-in-the-loop AI: Enhancing deep reinforcement learning via real-time human guidance for autonomous driving,” Engineering, vol. 21, pp. 75–91, 2023.   
[13] S. Shalev-Shwartz, S. Shammah, and A. Shashua, “Safe, multi-agent, reinforcement learning for autonomous driving,” 2016, arXiv:1610.03295.   
[14] J. Ding et al., “Monocular camera-based complex obstacle avoidance via efficient deep reinforcement learning,” IEEE Trans. Circuits Syst. Video Technol., vol. 33, no. 2, pp. 756–770, Feb. 2023.   
[15] Y. Jiang, S. Bharadwaj, B. Wu, R. Shah, U. Topcu, and P. Stone, “Temporallogic-based reward shaping for continuing reinforcement learning tasks,” in Proc. AAAI Conf. Artif. Intell., 2021, pp. 7995–8003.   
[16] P. Mannion, S. Devlin, J. Duggan, and E. Howley, “Reward shaping for knowledge-based multi-objective multi-agent reinforcement learning,” Knowl. Eng. Rev., vol. 33, 2018, Art. no. e23.   
[17] W. Saunders, G. Sastry, A. Stuhlmuller, and O. Evans, “Trial without error: Towards safe reinforcement learning via human intervention,” in Proc. Int. Found. Auton. Agents Multiagent Syst., Richland, SC, 2018, pp. 2067–2069.   
[18] J. Wu, W. Huang, N. de Boer, Y. Mo, X. He, and C. Lv, “Safe decisionmaking for lane-change of autonomous vehicles via human demonstrationaided reinforcement learning,” in Proc. IEEE 25th Int. Conf. Intell. Transp. Syst., 2022, pp. 1228–1233.   
[19] T. Hester et al., “Deep Q-learning from demonstrations,” in Proc. AAAI Conf. Artif. Intell., 2018, Art. no. 394.   
[20] C. Gulcehre et al., “Making efficient use of demonstrations to solve hard exploration problems,” in Proc. Int. Conf. Learn. Representations, 2020, pp. 1–11.   
[21] M. Vecerik et al., “Leveraging demonstrations for deep reinforcement learning on robotics problems with sparse rewards,” 2017, arXiv:1707.08817.   
[22] A. Rajeswaran et al., “Learning complex dexterous manipulation with deep reinforcement learning and demonstrations,” 2017, arXiv:1709.10087.   
[23] A. Nair, B. McGrew, M. Andrychowicz, W. Zaremba, and P. Abbeel, “Overcoming exploration in reinforcement learning with demonstrations,” in Proc. IEEE Int. Conf. Robot. Automat., 2018, pp. 6292–6299.   
[24] F. Wang et al., “Intervention aided reinforcement learning for safe and practical policy optimization in navigation,” in Proc. Conf. Robot Learn., PMLR, 2018, pp. 410–421.   
[25] Q. Li, Z. Peng, and B. Zhou, “Efficient learning of safe driving policy via human-AI copilot optimization,” in Proc. Int. Conf. Learn. Representations, 2022, pp. 1–19.   
[26] Z. Huang, J. Wu, and C. Lv, “Efficient deep reinforcement learning with imitative expert priors for autonomous driving,” IEEE Trans. Neural Netw. Learn. Syst., early access, Jan. 26, 2022, doi: 10.1109/TNNLS.2022.3142822.   
[27] H. Liu, Z. Huang, J. Wu, and C. Lv, “Improved deep reinforcement learning with expert demonstrations for urban autonomous driving,” in Proc. IEEE Intell. Veh. Symp., 2022, pp. 921–928.   
[28] J. Wu, Z. Huang, W. Huang, and C. Lv, “Prioritized experience-based reinforcement learning with human guidance for autonomous driving,” IEEE Trans. Neural Netw. Learn. Syst., early access, Jun. 10, 2022, doi: 10.1109/TNNLS.2022.3177685.   
[29] K. Wu, M. Abolfazli Esfahani, S. Yuan, and H. Wang, “Learn to steer through deep reinforcement learning,” Sensors, vol. 18, no. 11, pp. 1–19, 2018.   
[30] K. Wu, H. Wang, M. Abolfazli Esfahani, and S. Yuan, “BND\*-DDQN: Learn to steer autonomously through deep reinforcement learning,” IEEE Trans. Cogn. Devel. Syst., vol. 13, no. 2, pp. 249–261, Jun. 2021.   
[31] M. Martini, S. Cerrato, F. Salvetti, S. Angarano, and M. Chiaberge, “Position-agnostic autonomous navigation in vineyards with deep reinforcement learning,” 2022, arXiv:2206.14155.   
[32] G. Wang, H. Niu, D. Zhu, J. Hu, X. Zhan, and G. Zhou, “ModEL: A modularized end-to-end reinforcement learning framework for autonomous driving,” 2021, arXiv:2110.11573.   
[33] G. Kahn, A. Villaflor, B. Ding, P. Abbeel, and S. Levine, “Self-supervised deep reinforcement learning with generalized computation graphs for robot navigation,” in Proc. IEEE Int. Conf. Robot. Automat., 2018, pp. 5129–5136.   
[34] F. Quiroga, G. Hermosilla, G. Farias, E. Fabregas, and G. Montenegro, “Position control of a mobile robot through deep reinforcement learning,” Appl. Sci., vol. 12, no. 14, pp. 1–17, 2022.   
[35] H. Jiang et al., “iTD3-CLN: Learn to navigate in dynamic scene through deep reinforcement learning,” Neurocomputing, vol. 503, pp. 118–128, 2022.   
[36] Y. Lu, Y. Chen, D. Zhao, and D. Li, “MGRL: Graph neural network based inference in a Markov network with reinforcement learning for visual navigation,” Neurocomputing, vol. 421, pp. 140–150, 2021.   
[37] R. Chai, H. Niu, J. Carrasco, F. Arvin, H. Yin, and B. Lennox, “Design and experimental validation of deep reinforcement learning-based fast trajectory planning and control for mobile robot in unknown environment,” IEEE Trans. Neural Netw. Learn. Syst., early access, Oct. 10, 2022, doi: 10.1109/TNNLS.2022.3209154.   
[38] K. Wu, H. Wang, M. A. Esfahani, and S. Yuan, “Learn to navigate autonomously through deep reinforcement learning,” IEEE Trans. Ind. Electron., vol. 69, no. 5, pp. 5342–5352, May 2022.   
[39] Y. Zhu et al., “Target-driven visual navigation in indoor scenes using deep reinforcement learning,” in Proc. IEEE Int. Conf. Robot. Automat., 2017, pp. 3357–3364.   
[40] P. Vincent, H. Larochelle, Y. Bengio, and P.-A. Manzagol, “Extracting and composing robust features with denoising autoencoders,” in Proc. 25th Int. Conf. Mach. Learn., New York, NY, USA, 2008, pp. 1096–1103.   
[41] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft actor-critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” in Proc. Int. Conf. Mach. Learn., PMLR, 2018, pp. 1861–1870.   
[42] A. Y. Ng, D. Harada, and S. Russell, “Policy invariance under reward transformations: Theory and application to reward shaping,” in Proc. 16th Int. Conf. Mach. Learn., 1999, pp. 278–287.   
[43] S. Fujimoto and S. S. Gu, “A minimalist approach to offline reinforcement learning,” in Proc. 35th Conf. Neural Inf. Process. Syst., 2021, pp. 20132– 20145.   
[44] M. Kelly, C. Sidrane, K. Driggs-Campbell, and M. J. Kochenderfer, “HG-DAgger: Interactive imitation learning with human experts,” in Proc. Int. Conf. Robot. Automat., 2019, pp. 8077–8083.   
[45] C. Rösmann, F. Hoffmann, and T. Bertram, “Integrated online trajectory planning and optimization in distinctive topologies,” Robot. Auton. Syst., vol. 88, pp. 142–153, 2017.   
[46] E. Xie, W. Wang, Z. Yu, A. Anandkumar, J. M. Alvarez, and P. Luo, “SegFormer: Simple and efficient design for semantic segmentation with transformers,” in Proc. Conf. Neural Inf. Process. Syst., 2021, pp. 12077– 12090.   
[47] B. Lakshminarayanan, A. Pritzel, and C. Blundell, “Simple and scalable predictive uncertainty estimation using deep ensembles,” in Proc. Adv. Neural Inf. Process. Syst., 2017, pp. 6405–6416.

![](images/7a36e1923f2936afd337d9bea2acad0e85da6b9d6bee146ac63df518d69f895c.jpg)

Jingda Wu received the BS degree in vehicle engineering, the MS degree in mechanical engineering from the Beijing Institute of Technology, Beijing, China, in 2016 and 2019, respectively, and the PhD degree from the School of Mechanical and Aerospace Engineering, Nanyang Technological University, Singapore. His research mainly focuses on human-inthe-loop reinforcement learning, behavioral planning of autonomous vehicles, and energy management of electrified vehicles.

![](images/3323e85ced60fd553285a8c3cc7b9a60cac08a103a8fe672c8fc5e4a3088da3e.jpg)

Yanxin Zhou received the BE degree from the Harbin Institute of Technology, Weihai, China, in 2019, and the MS degree from Nanyang Technology University, Singapore, in 2021. He is currently working toward the PhD degree with Mechanical and Aerospace Department, Nanyang Technology University, Singapore. His research interests include robotics, sensor fusion, simultaneous localization and mapping, and state estimation.

![](images/8f2b3b761e4c009bfe43a7e166302724f246270dbe194d5e9ba97e7d480573db.jpg)

Haohan Yang received the BS degree in mechanical engineering from the Dalian University of Technology, Dalian, China, in 2018, and the MS degree in vehicle engineering from Shanghai Jiao Tong University, Shanghai, China, in 2021. He is currently working toward the PhD degree with the School of Mechanical and Aerospace Engineering, Nanyang Technological University, Singapore. His current research interests include human-machine cooperative driving, driver monitoring, and human-in-the-loop AI.

![](images/56e1f03ce56f36c5389e169514ebd4cb5a82b49e6d7d0a145ed3a9d5a529dad4.jpg)

Chen Lv (Senior Member, IEEE) received the PhD degree from the Department of Automotive Engineering, Tsinghua University, China, in 2016. From 2014 to 2015, he was a joint PhD researcher with the EECS Dept., University of California, Berkeley. He is currently a Nangyang assistant professor with Nanyang Technology University, Singapore. His research focuses on advanced vehicles and humanmachine systems, where he has contributed more than 100 papers and obtained 12 granted patents in China. He serves as an associate editor for IEEE Transactions on Intelligent Transportation Systems, IEEE Transactions on Vehicular Technology, IEEE Transactions on Intelligent Vehicles, and a guest editor for IEEE Intelligent Transportation Systems Magazine, IEEE/ASME Transactions on Mechatronics, Applied Energy, etc. He received many awards and honors, selectively including the Highly Commended Paper Award of IMechE U.K., in 2012, Japan NSK Outstanding Mechanical Engineering Paper Award, in 2014, Tsinghua University Outstanding Doctoral Thesis Award, in 2016, IEEE IV Best Workshop/Special Session Paper Award, in 2018, Automotive Innovation Best Paper Award, in 2020, the winner of Waymo Open Dataset Challenges with CVPR 2021, and Machines Young Investigator Award, in 2022.

![](images/77c833e093d782a04cb8061372499cade142a2f149c3264adc00a3aade03eab4.jpg)

Zhiyu Huang received the BE degree from the School of Automobile Engineering, Chongqing University, Chongqing, China, in 2019. He is currently working toward the PhD degree with the School of Mechanical and Aerospace Engineering, Nanyang Technological University, Singapore. His current research interests include behavior prediction and decision-making with machine learning-based methods for autonomous driving.
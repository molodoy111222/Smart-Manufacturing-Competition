# Enhancing 3D Trajectory Tracking of Robotic Manipulator Using Sequential Deep Reinforcement Learning with Disturbance Rejection

Saikat Majumder and Soumya Ranjan Sahoo

Abstract-This paper addresses the problem of trajectory tracking for robotic manipulators in three-dimensional space. We use Deep Deterministic Policy Gradient (DDPG),a modelfree deep reinforcement learning technique,with a sequential training to significantly expedite the training process.The reward function is a key component in reinforcement learning. Ourproposed design is particularly tailored to handle external disturbances.This feature ensures robust performance and adaptability，which is crucial for real-world applications of robotic manipulators in dynamic environments.To evaluate the effectiveness and efficiency of our approach,we present comprehensive numerical simulation results.These results not only demonstrate the capability of our model to facilitate a faster training rate but also showcase a remarkable reduction in the tracking mean square error (MSE).

# I.INTRODUCTION

In recent years,Deep Reinforcement Learning (DRL) has emerged as a powerful and popular paradigm in the field of artificial intelligence and robotics. This cuting-edge approach has the remarkable ability to tackle complex tasks, making it a focal point of research and development. DRL represents the fusion of Reinforcement Learning (RL） and Artificial Neural Networks (ANNs),ushering in a new era of intelligent systems.A pivotal moment in the rise of DRL came when DeepMind,a renowned AI research organization, harnessed this technology to develop groundbreaking DRL agents [1]. These agents learned to master the Atari 2600, using only the raw pixel data from the game screen as input. Another prominent example of DRL's success is AlphaZero [2] that excels in strategic board games like chess, shogi, and go,rivaling and often surpassing human-level performance.

DRL is not confined to the virtual world of gaming; it extends its influence to real-world applications as well. One particular DRL technique, known as Deep Deterministic Policy Gradient (DDPG)，has proven to be invaluable in addressing the challenges of high-dimensional control spaces [3].This technique offers a promising avenue for devising control strategies for robotic manipulators,which play a pivotal role in various fields [4],[5],[6]. Robotic manipulators are extensively employed where they can perform laborious and often hazardous tasks that are unsuitable for humans. In each of these applications,precision in motion control is of paramount importance.

Traditional control methods, such as adaptive control [7],fuzzy control [8],and robust control [9],have been previously utilized for robotic manipulators. Traditional approaches to controlling robotic manipulators come with numerous limitations when dealing with unstructured scenarios,relying heavily on environmental models.When the environment undergoes alterations,it necessitates the reconstruction of both the manipulator's mathematical model and the environment itself [4]. To overcome these challenges and adapt to diverse and dynamic environments,researchers have turned to Reinforcement Learning (RL). This allows robotic manipulators to learn from their interactions with the environment, making them more adaptable and robust.

In recent research,several papers have addressed the challenging task of trajectory tracking in the context of robotic systems.Authors in [5] introduced an improved version of the Deep Deterministic Policy Gradients (DDPG) algorithm，known as Distributed DDPG,to enhance the trajectory tracking performance of SCARA robots. Similarly, in [10],trajectory tracking was demonstrated for a twolink robot manipulator. In [11], the researchers proposed a controller that combines traditional control laws with Deep Reinforcement Learning (DRL) techniques for a 3 degree-offreedom (DoF) manipulator. However, it's worth noting that none of the study considered external disturbances,which are often encountered in real-world applications.This leaves an open challenge for future research in the field of reinforcement learning for robotics control, where the integration of effective disturbance rejection strategies remains a critical area of investigation in conjunction to DRL.

In this paper, the goal is to create a control system based on DRL such that an $n$ -link robotic manipulator tracks a desired trajectory in 3-dimension even in the presence of bounded external disturbances.The following is the major summary of this paper:

· An adaptive control approach based on DDPG,which has adaptability and precise 3 dimensional trajectory tracking capacity,is proposed for manipulator system. This adaptive method takes into account the effect of nonlinearity,uncertainty and also time-varying external disturbances in the dynamic model. ·A reward function is proposed which ensures DDPG agent learns effectively and steadily. ·Networks are trained sequentially for fast learning. ·The efficacy of the proposed method is demonstrated by simulation results.

![](images/316a5d164eec72b7ea5bb39de0be3fe2631832214d00f7e90471919d64a3e122.jpg)  
Fig.1:Controller set up for Robotic Manipulator

II.CONTROL DESIGN FOR AN $n$ -LINK ROBOT MANIPULATOR

# A. Dynamic Model

The dynamics of an $n$ -link robotic manipulator is determined by the relationship between joint control input $( \tau \in$ $\mathbb { R } ^ { n }$ ),external disturbance $( \tau _ { d } \in \mathbb { R } ^ { n } )$ ，angular position ( $\theta \in$ $\mathbb { R } ^ { n } )$ ，angular velocity $( { \dot { \theta } } \in \mathbb { R } ^ { n } )$ ，and angular acceleration $( { \ddot { \theta } } \in \mathbb { R } ^ { n } )$ [12],as expressed in (1):

$$
\mathbf { M } ( \theta ) \ddot { \theta } + \mathbf { C } ( \theta , \dot { \theta } ) \dot { \theta } + \mathbf { G } ( \theta ) = \tau + \tau _ { d } .
$$

Here, $\mathbf { M } ( \theta ) \in \mathbb { R } ^ { n \times n }$ represents the manipulator mass matrix, $\mathbf { C } ( \theta , { \dot { \theta } } ) \in \mathbb { R } ^ { n \times n }$ accounts for centrifugal and Coriolis effects,and $\mathbf { G } ( \theta ) \in \mathrm { ~ \mathbb ~ { R } ~ } ^ { n }$ denotes the gravitational force. $\mathbf M ( \theta )$ is invertible due its symmetry and positive definiteness.So,(1) is reformulated as:

$$
\ddot { \theta } = \mathbf { M } ^ { - 1 } ( \theta ) \left[ - \mathbf { C } ( \theta , \dot { \theta } ) \dot { \theta } - \mathbf { G } ( \theta ) \mathbf { \theta } + \boldsymbol { \tau } + \boldsymbol { \tau } _ { d } \right]
$$

The assumptions made for this mathematical model are as follows:

A1: The robot arms are rigid and symmetric.   
A2: The center-of-gravity (CoG) of each robotic arm coincides with its centroid.   
A3:External disturbances are bounded.   
A4: The maximum torque exerted by the motor (actuator) at a joint is $\tau _ { \mathrm { m a x } }$

A DDPG Actor-Critic Network has been employed for the controller design of the robotic manipulator,as depicted in Figure 1. The training process uses a sequential approach. In the following sections,we elaborate on the DDPG learning law and our training method for the manipulator controller.

# B. DDPG learning law

The learning process of the DDPG algorithm, described in [3],involves training the Critic network,denoted by the action-value function $Q ( s , \tau \vert \phi ^ { Q } )$ ，using the Bellman equation similar to the Deep Q-Network (DQN) [1]. Let $s _ { k }$ represent the state vector at time step $k$ . Utilizing $s _ { k }$ and the control input $\tau _ { k } = \pi ( s _ { k } | \phi ^ { \pi } )$ at step $k$ ,the subsequent state $\left( { { s } _ { k + 1 } } \right)$ and the reward $r _ { k }$ are determined within each episode lasting from O to $T$ seconds.

$$
Q _ { k } ^ { d } = r _ { k } + \gamma Q ( s _ { k + 1 } , \tau _ { k + 1 } | \phi ^ { Q } )
$$

Here, $\gamma$ represents the discount factor ( $0 \leq \gamma \leq 1 $ ）， $r _ { k } =$ $r ( s _ { k } , \tau _ { k } )$ is the reward at step $k$ . The Critic-Network updates occur through gradient descent, minimizing the loss function, $L$ given in (4).

Critic-Network, is denoted as $Q ( s _ { k } , \tau _ { k } | \phi ^ { Q } )$ . The desired Qvalue at step $k$ is computed as:

After certain number of steps,the Actor-Critic network undergoes updates leveraging rewards and $\mathrm { Q }$ -values at each step. Consider $N _ { T }$ to be the total number of steps in an episode,where each time step size is of $T / N _ { T }$ seconds. The Q-value at step $k$ for $k \in \{ 0 , 1 , 2 . . . . N _ { T } \}$ ，derived from the

$$
L = \frac { 1 } { N } \sum _ { i = k } ^ { N } ( Q _ { k } ^ { d } - Q ( s _ { k } , \tau _ { k } | \phi ^ { Q } ) ) ^ { 2 } .
$$

Simultaneously, the Actor-Network updates are based on the expected return $J$ where, $J = E _ { r _ { k } , s _ { k } \sim g , \tau _ { k } \sim \pi } [ R _ { k } ]$ $( g$ signify-ing the environment) and $\begin{array} { r } { R _ { k } = \sum _ { i = k } ^ { N } \gamma ^ { ( i - k ) } r ( s _ { k } , \tau _ { k } ) } \end{array}$ The gradient for the update of the Actor-Network is given by

$$
\begin{array} { r l } & { \quad \nabla _ { \phi ^ { \pi } } J \approx E [ \nabla _ { \phi ^ { \pi } } Q ( s , \tau \vert \phi ^ { Q } ) \vert _ { s = s _ { k } , \tau = \pi ( s _ { k } \vert \phi ^ { \pi } ) } ] } \\ & { = E [ \nabla _ { \tau } Q ( s , \tau \vert \phi ^ { Q } ) \vert _ { s = s _ { k } , \tau = \pi ( s _ { k } ) } \nabla _ { \phi ^ { \pi } } \pi ( s \vert \phi ^ { \pi } ) \vert _ { s = s _ { k } } ] } \\ & { \approx \displaystyle \frac { 1 } { N } \sum _ { i = k } ^ { N } \nabla _ { \tau } Q ( s , \tau \vert \phi ^ { Q } ) \vert _ { s = s _ { k } , \tau = \pi ( s _ { k } ) } \nabla _ { \phi ^ { \pi } } \pi ( s \vert \phi ^ { \pi } ) \vert _ { s = s _ { k } } } \end{array}
$$

Furthermore, in [3] DDPG employs a target network similar to DQN，with the network parameters updated through exponential smoothing as follows:

$$
\begin{array} { r } { \phi ^ { Q ^ { \prime } }  \rho \phi ^ { Q } + ( 1 - \rho ) \phi ^ { Q ^ { \prime } } } \\ { \phi ^ { \pi ^ { \prime } }  \rho \phi ^ { \pi } + ( 1 - \rho ) \phi ^ { \pi ^ { \prime } } } \end{array}
$$

To ensure gradual and stable changes in the target network, the hyperparameter $\rho$ is set such that $0 < \rho < < 1$

# C. Proposed Training approach

In this paper, we adopt a dual Actor-Critic network strategy to enhance the training process. Instead of relying on a single Actor-Critic network for direct 3D space trajectory training,we employ two separate Actor-Critic networks.The primary actor-critic network focuses on generating control inputs for the joints required to track a 2D trajectory, while the secondary actor-critic network is responsible for extending the manipulator tracking into 3D space.

Initially,we train the Actor-Critic network for the 2D trajectory up to a certain level of proficiency. Subsequently, both networks undergo joint training for 3D trajectory.

Hyperparameters: soft update factor $\rho$ ,reward discount factor $\gamma$ ,actor learning rate $\eta ^ { \alpha }$ and critic learning rate $\eta ^ { c }$

Input:empty replay buffer $D _ { 1 } , D _ { 2 }$ ,initialize parameters $\sigma _ { 1 } , \sigma _ { 2 }$ of critic networks $Q _ { 1 } \big ( s _ { 1 } , \tau _ { 1 } \big | \sigma _ { 1 } \big )$ , $Q _ { 2 } ( s _ { 2 } , \tau _ { 2 } | \sigma _ { 2 } )$ and parameters $\phi _ { 1 }$ ， $\phi _ { 2 }$ of actor networks $\pi _ { 1 } ( s _ { 1 } | \phi _ { 1 } )$ ， $\pi _ { 2 } ( s | \phi _ { 2 } )$ Initialize target network $Q _ { 1 } ^ { \prime } , Q _ { 2 } ^ { \prime }$ ,and $\pi _ { 1 } ^ { \prime } , \pi _ { 2 } ^ { \prime }$ with weights $\sigma _ { 1 } ^ { \prime }  \sigma _ { 1 } , \sigma _ { 2 } ^ { \prime }  \sigma _ { 2 }$ and $\phi _ { 1 } ^ { \prime }  \phi _ { 1 } , \phi _ { 2 } ^ { \prime }  \phi _ { 2 }$ ,Initializearandom process $N _ { 1 }$ and $N _ { 2 }$ for action exploration.

# Procedure:

# Step 1: 2D trajectory

1:Receive initial observation state $s _ { 1 }$   
2:do   
3: for $\mathbf { t } = 1$ to Tdo   
$^ 4$ $a c t i o n _ { 1 } \tau _ { 1 } ^ { t } = \pi _ { 1 } ( s _ { 1 } ^ { t } | \phi _ { 1 } ^ { t } ) + N _ { 1 } ^ { t }$ $\tau _ { 1 } ^ { t }$ $r _ { 1 } ^ { t }$ $s _ { 1 } ^ { t + 1 }$   
6： $( s _ { 1 } ^ { t } , \tau _ { 1 } ^ { t } , r _ { 1 } ^ { t } , p ^ { t } , s _ { 1 } ^ { t + 1 } )$ $D _ { 1 }$ $Y _ { 1 } ^ { i } = r _ { 1 } ^ { t } + \bar { \gamma ( 1 - p ^ { t } ) } Q _ { 1 } ^ { \prime } ( s _ { 1 } ^ { \bar { t } + 1 } , \pi _ { 1 } ^ { \prime } ( s _ { 1 } ^ { t + 1 } | \phi _ { 1 } ^ { \prime } ) | \sigma _ { 1 } ^ { \prime } )$   
8: Critic network loss function: $L _ { 1 } ^ { c } = \frac { 1 } { N } \sum _ { i } ( Y _ { 1 } ^ { i } - Q ( s _ { 1 } ^ { i } , \tau _ { 1 } ^ { i } | \sigma _ { 1 } ) ) ^ { 2 }$

9: Update critic network with learning rate $\eta ^ { c }$ by minimizing the loss with gradient descent:

$$
\nabla _ { \sigma _ { 1 } } L _ { 1 } ^ { c } = \nabla _ { \sigma ^ { 1 } } [ { \textstyle \frac { 1 } { N } } \sum _ { i } ( Y ^ { i } - Q ( s _ { 1 } ^ { i } , \tau _ { 1 } ^ { i } | \sigma _ { 1 } ) ) ^ { 2 } ]
$$

10: Update the actor policy with learning rate $\eta ^ { \alpha }$ using the sampled policy gradient and minimizing actor loss functions with gradient descent:

$$
\begin{array} { l } { { \displaystyle \nabla _ { \phi _ { 1 } } L _ { 1 } ^ { a } = - \nabla _ { \phi _ { 1 } } J _ { 1 } } } \\ { { \mathrm { w h e r e , ~ } \nabla _ { \phi _ { 1 } } J _ { 1 } \approx } } \\ { { \displaystyle \frac { 1 } { N } \sum _ { i = k } ^ { N } \nabla _ { \tau } Q ( s , \tau | \sigma _ { 1 } ) \big \vert _ { s = s _ { 1 } ^ { i } , \tau = \pi _ { 1 } ( s _ { 1 } ^ { i } ) } \nabla _ { \phi _ { 1 } } \pi _ { 1 } ( s | \phi _ { 1 } ) \big \vert _ { s = s _ { 1 } ^ { i } } } } \end{array}
$$

l1:

Update the target networks:

$$
\begin{array} { r } { \bar { \phi _ { 1 } ^ { \prime } }  \rho \phi _ { 1 } + ( 1 - \rho ) \phi _ { 1 } ^ { \prime } } \\ { \sigma _ { 1 } ^ { \prime }  \rho \sigma _ { 1 } + ( 1 - \rho ) \sigma _ { 1 } ^ { \prime } } \end{array}
$$

12: end for

13: calculate absolute mean square error

14:while absolute mean square error $< 1$ cm

The trained policies $\pi _ { 1 }$ ，value functions $Q _ { 1 }$ ，and their updated target networks $\pi _ { 1 } ^ { \prime }$ and $Q _ { 1 } ^ { \prime }$ from Algorithm $I$ will be utilized as the initial configuration for step 2.

# Step 2: 3D trajectory

1:Receive initial observation state $s _ { 1 } , s _ { 2 }$   
2:do   
3: for $\mathbf { t } = 1$ to Tdo   
4: $a c t i o n _ { 1 } \tau _ { 1 } ^ { t } = \pi _ { 1 } ( s _ { 1 } ^ { t } | \phi _ { 1 } ^ { t } ) + N _ { 1 } ^ { t }$   
6: 5: Execute $a c t i o n _ { 2 } \tau _ { 2 } ^ { t } = \pi _ { 1 } ( s _ { 2 } ^ { t } | \phi _ { 2 } ^ { t } ) + N _ { 2 } ^ { t }$ $\tau _ { 1 } ^ { t } , \tau _ { 2 } ^ { t }$ Tibserereard $r _ { 1 } ^ { t } , r _ { 2 } ^ { t }$ , alculate aslt ero a   
7: 8: Store transtion $( s _ { 1 } ^ { t } , \tau _ { 1 } ^ { t } , r _ { 1 } ^ { t } , p ^ { t } , s _ { 1 } ^ { t + 1 } )$ $( s _ { 2 } ^ { t } , \tau _ { 2 } ^ { t } , r _ { 2 } ^ { t } , p ^ { t } , s _ { 2 } ^ { t + 1 } )$ $D _ { 1 }$ $D _ { 2 }$ ：   
10: 9: Set $Y _ { 1 } ^ { i } = r _ { 1 } ^ { t } + \gamma ( 1 - p ^ { t } ) Q _ { 1 } ^ { \prime } ( s _ { 1 } ^ { t + 1 } , \pi _ { 1 } ^ { \prime } ( s _ { 1 } ^ { t + 1 } | \phi _ { 1 } ^ { \prime } ) | \sigma _ { 1 } ^ { \prime } )$ $Y _ { 2 } ^ { i } = r _ { 2 } ^ { t } + \gamma ( 1 - p ^ { t } ) Q _ { 2 } ^ { \prime } ( s _ { 2 } ^ { t + 1 } , \pi _ { 2 } ^ { \prime } ( s _ { 2 } ^ { t + 1 } | \phi _ { 2 } ^ { \prime } ) | \sigma _ { 2 } ^ { \prime } )$   
11: Critic network loss function:   
$\begin{array} { r } { L _ { 1 } ^ { c } = \frac { 1 } { N } \sum _ { i } ( Y _ { 1 } ^ { i } - Q ( s _ { 1 } ^ { i } , \tau _ { 1 } ^ { i } | \sigma _ { 1 } ) ) ^ { 2 } } \\ { L _ { 2 } ^ { c } = \frac { 1 } { N } \sum _ { i } ( Y _ { 2 } ^ { i } - Q ( s _ { 2 } ^ { i } , \tau _ { 2 } ^ { i } | \sigma _ { 2 } ) ) ^ { 2 } } \end{array}$

12: Update critic network with learning rate $\eta ^ { c }$ by minimizing the loss with gradient descent:

$$
\begin{array} { c } { { \nabla _ { \sigma _ { 1 } } L _ { 1 } ^ { c } = \nabla _ { \sigma ^ { 1 } } [ { \frac { 1 } { N } } \sum _ { i } ( Y _ { 1 } ^ { i } - Q ( s _ { 1 } ^ { i } , \tau _ { 1 } ^ { i } | \sigma _ { 1 } ) ) ^ { 2 } ] } } \\ { { \nabla _ { \sigma _ { 2 } } L _ { 2 } ^ { c } = \nabla _ { \sigma ^ { 2 } } [ { \frac { 1 } { N } } \sum _ { i } ( Y _ { 2 } ^ { i } - Q ( s _ { 2 } ^ { i } , \tau _ { 2 } ^ { i } | \sigma _ { 2 } ) ) ^ { 2 } ] } } \end{array}
$$

13: Update the actor policy with learning rate $\eta ^ { \alpha }$ using the sampled policy gradient and minimizing actor loss functions with gradient descent:

$$
\begin{array} { r l r } {  { \nabla _ { \phi _ { 1 } } L _ { 1 } ^ { a } = - \bar { \nabla _ { \phi _ { 1 } } } J _ { 1 } } } \\ & { } & { \nabla _ { \phi _ { 2 } } L _ { 2 } ^ { a } = - \nabla _ { \phi _ { 2 } } J _ { 2 } } \\ & { } & { \mathrm { w h e r e } , \ \nabla _ { \phi _ { m } } J _ { m } \approx } \\ & { } & { \displaystyle \frac { 1 } { N } \sum _ { i = k } ^ { N } \nabla _ { \tau } Q ( s , \tau | \sigma _ { m } ) | _ { s = s _ { m } ^ { i } , \tau = \pi _ { m } ( s _ { m } ^ { i } ) } \nabla _ { \phi _ { m } } \pi _ { m } ( s | \phi _ { m } ) | _ { s = s _ { m } ^ { i } } } \end{array}
$$

Update the target networks:

$$
\begin{array} { r l } & { \phi _ { 1 } ^ { \prime }  \acute { \rho } \phi _ { 1 } + ( 1 - \rho ) \phi _ { 1 } ^ { \prime } } \\ & { \phi _ { 2 } ^ { \prime }  \rho \phi _ { 2 } + ( 1 - \rho ) \phi _ { 2 } ^ { \prime } } \\ & { \sigma _ { 1 } ^ { \prime }  \rho \sigma _ { 1 } + ( 1 - \rho ) \sigma _ { 1 } ^ { \prime } } \\ & { \sigma _ { 2 } ^ { \prime }  \rho \sigma _ { 2 } + ( 1 - \rho ) \sigma _ { 2 } ^ { \prime } } \end{array}
$$

15: end for

16: calculate absolute mean square error

17:while absolute mean square error $< 1 ~ \mathrm { m m }$

This sequential training method results in substantial improvements in stability and accelerates the convergence of the algorithm. For a more in-depth understanding of our proposed training approach,please refer to Algorithm 1 in the paper. In this algorithm, all parameters marked with“1” pertain to the Actor-Critic network responsible for the 2D trajectory,which is trained first. Subsequently,the parameters marked with “2” correspond to the Actor-Critic network that provides control input for the joints responsible for the 3D trajectory. Eventually, both actor-critic networks are trained simultaneously for the 3D trajectory,once the actor-critic network 1 has achieved a certain level of proficiency in the 2D trajectory.

# D. Design of reward function

The reward function serves as a motivational tool, guiding the agent by using a system of rewards and penalties to define correct and incorrect actions.Agents strive to optimize their cumulative rewards. In the recommended approach, the reward function at time step $k$ computes a numerical score by considering errors in angular position $( e _ { i } ^ { k } )$ ，angular velocity $( \dot { e } _ { i } ^ { k } )$ ， and angular acceleration $( \ddot { e } _ { i } ^ { k } )$ where $i = 1 , 2$ In this proposed approach,the reward function at time step $k$ is formulated as follows:

$$
\begin{array} { l } { E _ { i } = - a \vert \vert e _ { i } ^ { k } \vert \vert _ { 1 } - b \vert \vert \dot { e } _ { i } ^ { k } \vert \vert _ { 1 } - c \vert \vert \ddot { e } _ { i } ^ { k } \vert \vert _ { 1 } } \\ { r _ { 1 } ^ { k } = m a x ( E _ { 1 } , - 2 0 \alpha ) + m a x ( - d \vert \vert \int e _ { 1 } ^ { k } \vert \vert _ { 1 } , - 2 0 \alpha ) } \\ { r _ { 2 } ^ { k } = - f \vert \vert e _ { p } \vert \vert _ { 1 } - m a x ( - E _ { 2 } , - 2 0 \beta ) } \\ { \qquad + m a x ( - h \vert \vert \int e _ { 2 } ^ { k } \vert \vert _ { 1 } , - 2 0 \beta ) } \end{array}
$$

where $a , b , c , d , f , h$ are finite positive constants and $\alpha , \beta$ are the number of joints responsible for 2D and 3D trajectory tracking respectively. Increasing the reward, decreases the $e _ { i } ^ { k } , \dot { e } _ { i } ^ { k }$ and $\ddot { e } _ { i } ^ { k }$ at each time step $k$

![](images/f0c911e11ce8ab8a22078181437146b5297e4d461a68384dfec9d8d248ab5ffc.jpg)  
Fig. 2: Three link manipulator schematic diagram

On a simulated three-link robotic manipulator,we apply the suggested model. The dynamics of the three-link manipulator is explained in [12]. The angles of the three links in the manipulator are $\theta ~ = ~ [ \theta _ { 1 } ~ \theta _ { 2 } ~ \theta _ { 3 } ] ^ { T }$ ，and ${ \boldsymbol { \tau } } ~ = ~ [ \tau _ { 1 } ^ { \prime } ~ \tau _ { 2 } ^ { \prime } ~ \tau _ { 3 } ^ { \prime } ] ^ { \bar { \boldsymbol { T } } }$ are the torques applied to the three joints.In the suggested DRL model, state (s） refers to the error between desired and actual joint angle and velocity. We denote $s _ { 1 } = [ ( \theta _ { 2 } ^ { d } - \theta _ { 2 } ) \quad ( \theta _ { 3 } ^ { d } - \theta _ { 3 } ) \quad ( \Breve { \theta } _ { 2 } ^ { d } - \grave { \theta } _ { 2 } ) \quad ( \grave { \theta } _ { 3 } ^ { d } - \grave { \theta } _ { 3 } ) ]$ $\begin{array} { r l } { \dot { \theta } _ { 2 } ) \int ( \theta _ { 2 } ^ { d } - \theta _ { 2 } ) d t } & { { } \int ( \theta _ { 3 } ^ { d } - \theta _ { 3 } ) d t | ^ { T } } \end{array}$ as joint 2 and 3 are responsible for 2D trajectory tracking in vertical plane and $\begin{array} { r l } { s _ { 2 } \dot { \mathbf { \sigma } } = [ ( \theta _ { 1 } ^ { d } - \theta _ { 1 } ) } & { { } ( \dot { \theta } _ { 1 } ^ { \bar { d } } - \dot { \theta _ { 1 } } ) \quad \int ( \theta _ { 1 } ^ { \bar { d } } - \theta _ { 1 } ) d t ] ^ { T } } \end{array}$ Similarly, $\tau _ { 1 } = [ \tau _ { 2 } ^ { \prime } \tau _ { 3 } ^ { \prime } ]$ and $\tau _ { 2 } = [ \tau _ { 1 } ^ { \prime } ]$

Table I shows the list of physical parameters and their corresponding values of the three-link manipulator considered for this numerical simulation.

TABLE I: Physical parameter values of three-link Robotic Manipulator   

<table><tr><td>Symbol</td><td>Parameter</td><td>Value</td></tr><tr><td>l1</td><td>Length of the 1st link</td><td>0.04 m</td></tr><tr><td>12</td><td>Length of the 2nd link</td><td>0.17 m</td></tr><tr><td>13</td><td>Length of the 3rd link</td><td>0.132 m</td></tr><tr><td>g</td><td>Gravity acceleration</td><td>9.8 m/s2</td></tr><tr><td>m1</td><td>Mass of the 1st link</td><td>0.1kg</td></tr><tr><td>m2</td><td>Mass of the 2nd link</td><td>0.17 kg</td></tr><tr><td>m3</td><td>Mass of the 3rd link</td><td>0.1kg</td></tr><tr><td>r1</td><td>radius of the 1st link</td><td>0.039 m</td></tr><tr><td>r2</td><td>radius of the 2nd link</td><td>0.02m</td></tr><tr><td>r3</td><td>radius of the 3rd link</td><td>0.02 m</td></tr></table>

TABLE II: Parameter values for both the Actor-Critic Networks   

<table><tr><td>Symbol</td><td>Parameter</td><td>Value</td></tr><tr><td>Y</td><td>Discount factor</td><td>0.6</td></tr><tr><td>nc</td><td>Learning rate of Critic-network</td><td>10-4</td></tr><tr><td>na</td><td>Learning rate of each Actor- network</td><td>10-6</td></tr><tr><td>N</td><td>Number of hidden layers in Critic- Network</td><td>2</td></tr><tr><td>N</td><td>Number of hidden layers in each Actor-Network</td><td>2</td></tr><tr><td>N</td><td>Number of units in each hidden layerin Critic-Network</td><td>64</td></tr><tr><td>N</td><td>Number of units in each hidden layerin Actor-Network</td><td>64</td></tr><tr><td>p</td><td>Hyperparameter for updating tar- get network</td><td>0.01</td></tr></table>

The Actor-critic networks within the simulation have no prior knowledge of the dynamics and parameters of the threelink manipulator. Table II provides details of the parameters for the Actor-Critic model. Initial weights for both the Actor and Critic networks are randomly generated. The manipulator undergoes training in episodes，with constraints imposed on angular position，angular velocity,and acceleration to ensure they stay within the physical limits throughout the simulation.

# A. Analysis of 2D Trajectory Results

In Figure 3,we present the simulation outcomes for the initial phase,which entails tracking a 2D trajectory. During this initial phase,we train the first Actor-Critic network until it achieves a position mean square error of less than $1 \ \mathrm { c m }$ ,a milestone reached after 158 episodes.Each episode corresponds to the complete trajectory that the manipulator needs to follow in the X-Z plane,comprising 10oO points. The comparison between the desired and actual trajectories after training is illustrated in Figure 3a. Furthermore, Figures 3b and 3c show the evolution of position mean square error and episodic rewards over the course of the training episodes.

# B. Analysis of 3D Trajectory Results

In Figure 4,we present the simulation results for the second phase, which involves tracking a 3D trajectory. In this phase,we concurrently train both Actor-Critic networks until the position mean square error is reduced to less than $1 \ \mathrm { m m }$ ，a goal achieved after 458 episodes.Each episode corresponds to the complete trajectory that the manipulator needs to follow in 3D space, comprising 40o0 points. Figure 4a illustrates the comparison between the desired and actual trajectories after training.Additionally，Figures 4b depict the progression of position mean square error throughout the training episodes.Following training，we assessed the performance of our Actor-Critic network controller in tracking various trajectories,both in 2D and 3D,as depicted in Figure 6. The simulation results presented in Figure 5 depict the evaluation of mse for position across varying numbers of episodes during the training phase for both Actor-Critic networks，without employing sequential training. Notably, these results indicate that the mse for position does not exhibit a reduction, even after 5ooo episodes, suggesting that the networks fail to converge.

![](images/9bc6fddf6f8657dbc282f7d548f7fe4fb1e7b5e60c254df0c176f9cdfb54a18a.jpg)  
Fig. 3: Trajectory tracking in the vertical 2D plane

![](images/8713f71953ac90558c2d35e728aced7746d8dd8684c335b41d88074f09f27e33.jpg)  
Fig. 4: Trajectory tracking in the vertical 2D plan

![](images/fc753dac70297adeb03152449cd4c7be5087a5a10f507412234bcb178cdcb68a.jpg)  
Fig.5: position mean square error(mse) vs.no.of episodes without sequential learning

![](images/f366b78f342689622176f7f525f6ba06ecc69b8ceb4dc6bae49397bb23d58298.jpg)  
Fig. 6: Different trajectory tracking testing

![](images/369fd374d42bd6e5dce6a07e0db83e4759c23dfc778c8032a7a5d6360337af2f.jpg)  
  
Fig.7: Trajectory tracking after impulse disturbance

![](images/870961805b094cb60cd354b4a6399c11df6ba933c3a9a91c56c86c58dc7d4e03.jpg)  
Fig. 8: Trajectory tracking after constant disturbance

# C.Analysis of 3D Trajectory Tracking Under External Disturbance

Figure 8 depicts the outcomes of a trajectory tracking simulation when subjected to an abrupt external disturbance. During the initial rotation of the manipulator,a torque of 1 $\mathrm { N m }$ is exerted on the end-effector from the 50Oth to the 550th point along the trajectory. The impact of this disturbance is illustrated in Figure 7a,where the error shows an initial increase but gradually diminishes during the subsequent rotation. Figure 7b portrays the error assessment concerning the number of points,revealing that the mean square error falls below 1mm after the disturbance subsides.

Next,Figure 8a displays the results of a simulation involving a continuous external force.In this scenario,a torque of $0 . 5 N m$ is consistently applied to the manipulator's end-effector throughout the trajectory tracking process. As depicted in Figure 8a,the error exhibits an initial increase in response to the constant disturbance but gradually decreases over time. The error evaluation in Figure 8b,concerning the number of points, indicates that the mean square error decreases to approximately $1 . 1 m m$

![](images/40e3457776c127919eb17eae8f669eb5a4d39ff012aad7b9a9233e5b728ca88c.jpg)  
Fig. 9: Trajectory tracking in 3D space in various frequency

![](images/433dbf82efa89cc95767fe0adb2373544f44a734599701f3b62605ab31203100.jpg)  
Fig.10: Position mean square error(mse) vs. no. of cycle in one rotation

D. Analysis of 3D Trajectory Tracking at Various Frequencies

In Figure 9,we showcase simulation results illustrating the performance of 3D trajectory tracking at different frequencies. The Actor-Critic network controller undergoes training by following a 3D trajectory spanning five complete cycles. The visual representations in the figures demonstrate that the manipulator,when controlled by our designed controller, can successfully track as many as 16 cycles within a single rotation.The graph in Figure 1O displays how the error varies with different numbers of cycles per rotation.

# IV. CONCLUSIONS

This paper delves into the challenge of managing robotic manipulator systems across various environments characterized by unknown parameters. It presents an optimal control strategy achieved through the application of a neural network. This network model comprises two distinct subnetworks:an actor network,responsible for acquiring the optimal control strategy by maximizing the performance index,and a critic network,which approximates the performance index. We employ a sequential training approach with two Actor-Critic models to expedite the learning process.

The adaptability of the network model to the unfamiliar physical properties and dynamics of robotic manipulators in diverse environments stems from its learning capabilities. The effectiveness of this approach is demonstrated through simulations involving a three-link manipulator.

# REFERENCES

[1]V.Mnih,K.Kavukcuoglu,D.Silver,A.Graves,I.Antonoglou, D.Wierstra,and M.Riedmiller,“Playing atari with deep reinforcement learning,”arXiv preprint arXiv:1312.5602,2013.   
[2] D. Silver, T.Hubert,J. Schrittwieser,I. Antonoglou,M. Lai,A.Guez, M.Lanctot,L. Sifre,D.Kumaran,T.Graepel,et al.,“A general reinforcement learning algorithm that masters chess,shogi,and go through self-play,”Science,vol.362,no.6419,pp.1140-1144,2018.   
[3]T.P. Lilicrap,J.J.Hunt,A.Pritzel,N.Heess,T.Erez,Y. Tassa, D.Silver,and D.Wierstra,“Continuous control with deep reinforcement learning,”arXiv preprint arXiv:1509.02971,2015.   
[4] R.Dong,J. Du,Y.Liu,A.A. Heidari,and H. Chen,“An enhanced deep deterministic policy gradient algorithm for intelligent control of robotic arms,’Frontiers in Neuroinformatics,vol.17,p.1096053, 2023.   
[5] Y.Hu and B.Si,“A reinforcement learning neural network for robotic manipulator control,”Neural computation,vol. 30,no.7,pp.1983- 2004,2018.   
[6] S.Zhang,C. Sun,Z.Feng,and G.Hu,“Trajectory-tracking control of robotic systems via deep reinforcement learning,”in 2O19 IEEE International Conference on Cybernetics and Intelligent Systems (CIS) and IEEE Conference on Robotics,Automation and Mechatronics (RAM).IEEE,2019,Pp.386-391.   
[7]J.M. Martin-Sänchez,J.M. Lemos,and J.Rodellar,“Survey of industrial optimized adaptive control,'International Journal ofAdaptive Control and Signal Processing,vol.26,no.10,pp.881-9i8,2012.   
[8] R.-E.Precup and H.Hellendoorn,“A survey on industrial applications of fuzzy control" Computers in industry,vol.62,no.3,pp.213-226, 2011.   
[9] M.W. Spong,“On the robust control of robot manipulators,”IEEE Transactions on automatic control,vol.37,no.11,pp.1782-1786, 1992.   
10] E.Bejar and A.Moran,“Predictive control of a robot manipulator with deep reinforcement learning,'in 2021 7th International Conference on Control,Automation and Robotics (ICCAR),2021,pp.127-130.   
11] A.Liu,B. Zhang,W.Chen,Y.Luo,S.Fang,O.Zhang,Z.Liu, Z.Wang，and J.Liu,“Reinforcement learning based control for uncertain robotic manipulator trajectory tracking,”in 2O22 China Automation Congress (CAC),2022, pp.2740-2745.   
12] H. Sadegh and H. Zarabadipour,“Modeling,simulation and position control of 3dof articulated manipulator,”Indonesian Journal ofElectrical Engineering and Informatics,vol.2,no.3,pp.132-140,2014.
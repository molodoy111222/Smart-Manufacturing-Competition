# Hovering Control of Full-scaled Helicopter Based on Deep Reinforcement Learning

Yushen Chen Department of Aerospace Engineering Harbin Institute of Technology Harbin, China 13668273823@163.com

Bifeng Zhang\*   
Strategic Assessments and Consultation   
Institute   
Academy of Military   
Beijing, China   
zbf601@163.com

Dengyu Yin Chengdu Aircraft Design and Research Institute Chengdu, China 413304046@qq.com

Chengchao Bai Department of Aerospace Engineering Harbin Institute of Technology Harbin, China baichengchao@hit.edu.cn

Hongxing Zheng Department of Aerospace Engineering Harbin Institute of Technology Harbin, China zhenghongxing_hit@aliyun.com

Jifeng Guo Department of Aerospace Engineering Harbin Institute of Technology Harbin, China guojifeng@hit.edu.cn

Abstract—The control of helicopters, especially full-scaled helicopters, is widely regarded as a challenging problem because of its highly nonlinear dynamics. This paper describes a trial to hover the full-scaled helicopter via the deep reinforcement learning (DRL) method. Unlike previous related works, we train the controller in a model-free way. First, a nonlinear six degreesof-freedom (DOF) dynamics model of the full-scaled UH-60 Black Hawk helicopter is established with mechanism modeling and flight experimental data. With the dynamics model, we build a numeric simulation environment for training. Then, the interactions between the controller and the environment, including the observation, the reward function, and the action space are designed. The Twin Delayed Deep Deterministic Policy Gradient (TD3) algorithm is applied to train the hovering controller, which takes around 6000 episodes to converge. Finally, the trained controller is tested by hovering experiments and further, a trajectory tracking task is carried out to validate the position control performance.

# Keywords—helicopter control, deep reinforcement learning, model-free

# I. INTRODUCTION

As a type of aircraft with the ability of vertical take-off and landing, helicopters are widely used in civil and military scenarios including low-altitude operations, transportation, agriculture, and rescue. Due to the sophisticated structure and rotor system, the dynamics of helicopters are more complex compared to aircraft with conventional configurations such as fixed wings, resulting in difficulty in the control of helicopters, especially those full-scale ones.

Helicopter control has been widely studied, and various control methods such as PID[1][2], LQR[3][4], ${ \mathrm { H } } \infty [ 5 ] [ 6 ]$ , feedback linearization[7][8], sliding mode control[9][10] have been applied to helicopters. One of the most important factors making it difficult to control helicopters is the strong nonlinearity of dynamics. In recent years, with the breakthrough in machine learning, deep neural networks can fit the nonlinear function with arbitrary accuracy. While DRL combines the nonlinear fitting ability of deep learning with the sequential decision-making ability of reinforcement learning. Through interactive training of controllers, DRL has been successfully applied in the control of complex systems such as Go[11] and robot motion[12].

In fact, there are successful applications of reinforcement learning to helicopter control already. In [13], $\mathrm { N g }$ et al got the dynamics model of the Yamaha R-50 through locallyweighted regression and then learned a hovering controller by the PEGASUS algorithm. The result was impressive that the trained controller kept the helicopter flying more stable than a human pilot. Furthermore, the controller was modified to fly competition maneuvers with fair accuracy. Based on the same approach, the research team learned a controller for helicopter inverted hovering[14], aerobatic flight[15], and autorotation[16], pushing the state-of-the-art in autonomous helicopter aerobatics flight control.

Since the AUTONOMOUS HELICOPTER project of Stanford University in the 2000s, there has been new progress in DRL in recent years, such as model-free learning frameworks which combine deep neural networks. In [17], the authors trained the controller of the Quanser helicopter platform with the model-free Actor-Critic method. It’s noticeable that the Quanser is a table-mount helicopter platform with a 3DOF helicopter and its dynamics are quite different from the conventional helicopters that could fly. And in [18], the researchers designed a robust adaptive helicopter attitude controller based on the RL method. The controller is trained online by interacting with the Trex-450 small unmanned helicopter which is fixed on the testbed with a joint ball.

Though there are applications of DRL to helicopter control, few are related to full-scale helicopters. The nonlinearity of the dynamics of full-scaled helicopters is more severe due to the flexibility of the rotor blades with large scales, and helicopters are highly unstable at low speeds, making the control of full-scale helicopters at hovering or at low speeds even more difficult.

So in this paper, we tried to solve the control of a full-scale helicopter with model-free reinforcement learning. In Section II, the dynamics of full-scaled helicopter UH-60 is established and the DRL basis involved in this paper is briefly introduced. Section III is about the DRL implementation design including reward, observation, and action space. Simulation results including training and test are carried out in Section IV. Finally, conclusions are presented in Section V.

# II. PRELIMINARIES AND PROBLEM FORMULATION

In this section, we formulate the helicopter control problem in the form of DRL. First, to establish the interaction environment from which the agent collects experience, we model the nonlinear six DOF dynamics of the UH-60 helicopter. Then, the basis of DRL and the algorithm used in this paper are given.

# A. Simulation Model of UH60 Full-scaled Helicopter

In NASA’s document [20] and [21], a nonlinear, total force and moment mathematical model of the UH60 full scaled helicopter is established, which provide detailed information on force and moment coefficient on large flight envelop. So we adopt it to build our simulation environment for DRL training and validation.

![](images/cec2d73edb715271cf37eece9ac9e71cc59fb49521547d42033f8c2072ade05d.jpg)  
Fig. 1. Coordinates definitions

The definitions of coordinates is shown in Fig. 1. The simulation model takes 4 channels of control input: lateral cyclic pitch $\delta _ { a }$ , longitudinal cyclic pitch $\delta _ { b }$ , collective pitch $\delta _ { c }$ , and pedal movement $\delta _ { { } _ { r } }$ , and output velocity $V _ { \mathrm { E } }$ and position $\pmb { R } _ { \mathrm { E } }$ in North-East-Down(NED), attitude rate $\pmb { \omega }$ and angle $\Theta = [ \psi , \theta , \phi ]$ , where $\psi , \theta$ and $\phi$ are Euler angle from NED to helicopter body frame in ZYX rotation sequence[19].

# B. Reinforcement Learning basis

As shown in Fig. 2, reinforcement learning (RL) is a datadriven algorithm, which learns to optimize strategy through interaction with the environment.

![](images/e07d99028d0fc883c303005b972291a63c9677df2061a6bb1acc87fa4139ea95.jpg)  
Fig. 2. Interaction diagram of helicopter hovering control based on reinforcement learning

At time step $t$ , the controller gets an observation of the helicopter state $s _ { t }$ and reward $r _ { t }$ from the environment, then takes an action $a _ { t }$ according to the policy $a _ { t } = \pi ( s _ { t } )$ . Then environment transfers to the next state $s _ { t + 1 }$ based on the helicopter dynamics and returns the updated state $s _ { t + 1 }$ and reward $r _ { t + 1 }$ . The goal of reinforcement learning is to maximize the accumulated reward of an episode:

$$
G _ { t } = R _ { t + 1 } + \gamma R _ { t + 2 } + \gamma ^ { 2 } R _ { t + 3 } + . . . = \sum _ { k = 1 } \gamma ^ { k - 1 } R _ { t + k }
$$

where $\gamma \in ( 0 , 1 )$ is the discount factor.

There are many different DRL frameworks, while TD3 exhibits outstanding performance in most scenarios. TD3 takes three critical tricks to make the training process more stable, including Clipped Double-Q Learning, Target Policy Smoothing, and Delayed Policy Updates. So we adopt TD3 in this paper to train our DRL controller.

# III. HELICOPTER HOVERING CONTROL WITH DRL

In section II, we establish the helicopter dynamics, which corresponds to the transfer model of the environment, in this section the interaction between the agent and environment including reward, observation, and action space are designed to implement the DRL.

# A. Observation Space

The observation should include the helicopter flight states related to the control objective. In this paper, the goal is to keep the helicopter hovering around a fixed point, so it’s intuitive to include position deviation relative to the desired point, velocity, and attitude in the observation.

Given desired position $\pmb { R } _ { \mathrm { E } } ^ { \mathrm { d } } = [ R _ { \mathrm { E x } } ^ { \mathrm { d } } , R _ { \mathrm { E y } } ^ { \mathrm { d } } , R _ { \mathrm { E z } } ^ { \mathrm { d } } ] ^ { \mathrm { T } }$ in NED frame, and helicopter position is integrated by velocity in NED

$$
\pmb { R } _ { \mathrm { E } } = \int _ { t _ { \mathrm { 0 } } } ^ { t } { \pmb { V } } _ { \mathrm { E } } \mathrm { d } t + \pmb { R } _ { \mathrm { E 0 } }
$$

then we get position deviation

$$
\delta { R } _ { \mathrm { E } } = { R } _ { \mathrm { E } } ^ { \mathrm { d } } - { R } _ { \mathrm { E } }
$$

If the position deviation is represented in the NED frame, the controller needs to learn the transformation between the NED frame and the body frame, increasing the training difficulty. Therefore, the position deviation got in NED is transferred to the body frame

$$
\delta { R } _ { \mathrm { B } } = C _ { \mathrm { E } } ^ { \mathrm { B } } \cdot \delta { R } _ { \mathrm { E } }
$$

For the same consideration, the observation adopts the velocity represented in the helicopter body frame $V _ { \mathrm { B } } = \left[ u , \nu , w \right] ^ { \mathrm { T } }$ .

To sum up, the observation vector for hover control is

$$
\pmb { o } = [ \delta R _ { \mathrm { B } } / k _ { R } , V _ { \mathrm { B } } / k _ { V } , \phi , \theta , p , q , r , \sin ( \phi ) , \cos ( \phi ) , \sin ( \theta ) , \cos ( \theta ) ] ^ { \mathrm { T } }
$$

where $k _ { R }$ and $k _ { \scriptscriptstyle V }$ are constant, scaling the position deviation and velocity respectively to the same magnitude as the attitude angle and attitude angular rate. In addition to pitch angle, roll angle, and angular velocity, the sine and cosine values of pitch angle and roll angle are included to reduce the complexity of the model to be learned, making it easier to converge.

# B. Reward Setting

Since the goal of DRL is to maximize the cumulative reward per episode, reward is the only criterion for evaluating the performance of the controller. Therefore, the design of the reward function should be consistent with the control goal-- hovering. The critical feature of hovering is that the position holds near the desired point while the velocity and attitude adjust moderately to eliminate the position error, so the reward function is designed to include the following four parts:

1)Position control reward: The goal of the hovering control is to maintain the three-axis position of the helicopter near the desired point, so there should be reward terms related to position deviation

$$
r _ { \mathrm { p o s } } = \alpha _ { \mathrm { p o s } } \left\| \delta \pmb { R } _ { \mathrm { B } } \right\| ^ { 2 }
$$

where $\alpha _ { \mathrm { { p o s } } }$ is the position reward coefficient. Due to the characteristic of the quadratic function, the gradient of the reward function drops significantly when the deviation is close to zero, making it hard to optimize the strategy. So an additional reward term is added

$$
r _ { \mathrm { p o s \_ e x t r a } } = \alpha _ { \mathrm { p o s \_ e x t r a } } ( \delta R _ { \mathrm { s a t } } ^ { \textit { } 2 } - \delta R _ { \mathrm { c } } ^ { \textit { } 2 } )
$$

where $\alpha _ { \mathrm { { p o s \_ \mathrm { e x t r a } } } }$ is the additional position reward coefficient, and its absolute value is greater than $\alpha _ { \mathrm { { p o s } } }$ to increase the gradient of the reward function near small position deviation; $\delta R _ { \mathrm { s a t } }$ is the position deviation after magnitude limitation

$$
\delta R _ { \mathrm { s a t } } = \left\{ \begin{array} { c c } { \delta R _ { \mathrm { c } } } & { \left\| \delta R _ { \mathrm { B } } \right\| > \delta R _ { \mathrm { c } } } \\ { \left\| \delta R _ { \mathrm { B } } \right\| } & { e l s e } \end{array} \right.
$$

where $\delta R _ { \mathrm { c } }$ is the upper limitation of $\delta R _ { \mathrm { s a t } }$ . Thus $r _ { \mathrm { p o s \ e x t r a } }$ does not affect reward in large deviation and is only efficient within small deviation range.

2)Dynamic constraint reward: To avoid drastic deviation correcting behavior, rewards related to velocity and attitude angular rate are introduced.

$$
\begin{array} { r } { r _ { \mathrm { v e l } } = \alpha _ { \mathrm { v e l } } ( u ^ { 2 } + \nu ^ { 2 } + w ^ { 2 } ) \qquad } \\ { r _ { \mathrm { a t t \ r a t e } } = \alpha _ { \mathrm { a t t \ r a t e } } ( p ^ { 2 } + q ^ { 2 } + r ^ { 2 } ) } \end{array}
$$

where $\alpha _ { \mathrm { v e l } }$ and $\alpha _ { \mathrm { a t t \_ r a t e } }$ are the penalty reward coefficients for velocity and attitude angular rate, both of which are negative. The introduction of dynamic constraint reward function terms can avoid excessive velocity and attitude rate during the transition process.

3)State constraint reward: During the training process, it’s inevitable that the helicopter drifts too far from the desired point. To avoid such ineffective explorations, the episode should be terminated when the position deviation or attitude angle is too large. But the previous position control reward and dynamic constraint reward are both negative, which means that further exploration will bring more negative rewards. If we just terminate the episode when the deviation exceeds the range without punishment, helicopter is prone to exceed the state constraint range. Therefore, it is necessary to introduce negative rewards to induce the agent to exploring.

$$
r _ { \mathrm { b o u n d } } = \beta \cdot n _ { \mathrm { t o t a l } } \cdot ( \lVert \delta R _ { \mathrm { B } } \rVert > \delta R _ { \mathrm { m a x } } \ o r \ \lvert \theta \rvert > \theta _ { \mathrm { m a x } } \ o r \ \lvert \phi \rvert > \phi _ { \mathrm { m a x } } )
$$

where $\delta R _ { \operatorname* { m a x } }$ , $\theta _ { \mathrm { m a x } }$ , and $\phi _ { \mathrm { m a x } }$ are the boundary values for position deviation, pitch angle, and roll angle respectively. $\beta$ is the constraint reward coefficient, which is negative and satisfies $\left| \beta \right| > \left| \alpha _ { \mathrm { p o s } } \delta R _ { \mathrm { m a x } } ^ { \mathrm { ~ \alpha ~ } ^ { 2 } } + \alpha _ { \mathrm { y a w } } \pi ^ { 2 } \right|$ . And $n _ { \mathrm { t o t a l } } = \left[ t _ { f } / T \right]$ is the max steps in one episode, $t _ { f }$ is the maximum simulation time of one episode, $T$ is the step time of a single interaction step, and $[ \cdot ]$ is the rounding operation.

4)Constant reward: Notice that the rewards $r _ { \mathrm { p o s } } \ , \ r _ { \mathrm { p o s \ e x t r a } }$ , $r _ { \mathrm { a t t \_ r a t e } } , r _ { \mathrm { v e l } } , r _ { \mathrm { b o u n d } }$ are all negative, so we introduced a constant positive reward $\chi$ to encourage the agent to explore more

$$
r _ { c o n s t a n t } = \chi
$$

To compensate for penalties, the value of $\chi$ should be according to the magnitude of the sum of the other reward terms.

Finally the overall reward is as follows

$$
r = r _ { \mathrm { p o s } } + r _ { \mathrm { p o s \ e x t r a } } + r _ { \mathrm { v e l } } + r _ { \mathrm { a t t \ r a t e } } + r _ { \mathrm { b o u n d } } + r _ { \mathrm { c o n s t a n t } }
$$

It’s noticeable that the reward function of the above form is an intuitive solution, and the parameters should be carefully chosen to achieve the goal of hovering while avoiding violent maneuvers.

# C. Action Space

Since the output of the policy network is bounded to $a _ { i } \in ( - 1 , 1 )$ after going through the Tanh activation function, we use a linear mapping to get the helicopter control input including lateral cyclic pitch $\delta _ { a }$ , longitudinal cyclic pitch $\delta _ { b }$ , collective pitch $\delta _ { c }$ , and pedal movement $\delta _ { { } _ { r } }$

$$
\begin{array} { l } { \displaystyle \delta _ { a } = \frac { ( \delta _ { _ { a \mathrm { m a x } } } - \delta _ { _ { a \mathrm { m i n } } } ) } { 2 } a _ { 1 } + \frac { ( \delta _ { _ { a \mathrm { m a x } } } + \delta _ { _ { a \mathrm { m i n } } } ) } { 2 } } \\ { \displaystyle \delta _ { b } = \frac { ( \delta _ { b _ { \mathrm { m a x } } } - \delta _ { b _ { \mathrm { m i n } } } ) } { 2 } a _ { 2 } + \frac { ( \delta _ { b _ { \mathrm { m a x } } } + \delta _ { b _ { \mathrm { m i n } } } ) } { 2 } } \\ { \displaystyle \delta _ { r } = \frac { ( \delta _ { r _ { \mathrm { m a x } } } - \delta _ { r _ { \mathrm { m i n } } } ) } { 2 } a _ { 3 } + \frac { ( \delta _ { r _ { \mathrm { m a x } } } + \delta _ { r _ { \mathrm { m i n } } } ) } { 2 } } \\ { \displaystyle \delta _ { c } = \frac { ( \delta _ { c \mathrm { m a x } } - \delta _ { c \mathrm { m i n } } ) } { 2 } a _ { 4 } + \frac { ( \delta _ { c \mathrm { m a x } } + \delta _ { c \mathrm { m i n } } ) } { 2 } } \end{array}
$$

where $\delta _ { a \operatorname* { m a x } } , \delta _ { a \operatorname* { m i n } } , \delta _ { b \operatorname* { m a x } } , \delta _ { b \operatorname* { m i n } } , \delta _ { r \operatorname* { m a x } } , \delta _ { r \operatorname* { m i n } } , \delta _ { c \operatorname* { m a x } }$ and $\delta _ { c \operatorname* { m i n } }$ are the upperad lower bounds f $\delta _ { a } , \delta _ { b } , \delta _ { c }$ and $\delta _ { { } _ { r } }$ respectively.

# IV. SIMULATION RESULTS

In this section, the training environments for helicopter flight control is setup and the simulation experiments are carried out to validate the proposed method.

# A. Simulation Settings

The policy network and value function network structure are shown in Fig. 3 and Fig. 4 respectively. Both the policy network and value function network include a three-layered hidden network with 200 nodes in each layer, and the activation function is Tanh.

![](images/ba196e6b5f770dffd0ebf48d1b6cab8ae2fe6d9c123db060b045c4896ea2aedb.jpg)  
Fig. 3. Policy network architecture

![](images/447ebc3a1a171f6d0a8ab777e2c23214231569f1c370e8b00aebe78a1a677924.jpg)  
Fig. 4. Value function network architecture

Parameters settings including reward coefficients, lower and upper bounds of control output, and DRL training hyperparameters are shown in TABLE I.

TABLE I. PARAMETERS SETTING   

<table><tr><td>Parameters</td><td>value</td><td>Parameters</td><td>value</td></tr><tr><td>a pos</td><td>-0.0013</td><td></td><td>0.508</td></tr><tr><td>αpos_extra</td><td>-0.8</td><td>Smin</td><td>-1.778</td></tr><tr><td>8R</td><td>2m</td><td>Sbmax</td><td>0.762</td></tr><tr><td>SRmax</td><td>15m</td><td>8bmin</td><td>-3.81</td></tr><tr><td>αvel</td><td>-0.0003</td><td>δ_max</td><td>12.7</td></tr><tr><td>αattrate</td><td>-0.2189</td><td>8min</td><td>0</td></tr><tr><td>β</td><td>-5</td><td>Scmax</td><td>5.588</td></tr><tr><td>0max</td><td>π/6 rad</td><td>Smin</td><td>3.556</td></tr><tr><td>max</td><td>π/6 rad</td><td>t</td><td>15s</td></tr><tr><td>SRx0</td><td>10 m</td><td>T</td><td>0.05s</td></tr><tr><td>8Ry</td><td>4m</td><td>X</td><td>1.6</td></tr><tr><td>SR0</td><td>4m</td><td>01</td><td>0.01</td></tr><tr><td>l</td><td>0.001</td><td>Y</td><td>0.995</td></tr><tr><td>lre</td><td>0.001</td><td>p</td><td>0.995</td></tr><tr><td>|D|</td><td>8.105</td><td></td><td></td></tr></table>

At the beginning of every episode, the helicopter is reset to the same hovering state where the initial position is $\pmb { R } _ { \mathrm { E 0 } }$ , while the desired point is randomly initialized within a certain range

$$
\pmb { R } _ { \mathrm { E } } ^ { \mathrm { d } } = \pmb { R } _ { \mathrm { E 0 } } + \delta \pmb { R } _ { \mathrm { E } }
$$

where $\delta { \pmb R } _ { \mathrm { E } } = [ \delta R _ { \mathrm { E x } } , \delta R _ { \mathrm { E y } } , \delta R _ { \mathrm { E z } } ] ^ { \mathrm { T } }$ is the initial position deviation, and deviation on each axis satisfies

$$
\begin{array} { r l } & { \delta R _ { \mathrm { { E x } } } ^ { \mathrm { { d } } } \in [ - \delta R _ { x 0 } , \delta R _ { x 0 } ] } \\ & { \delta R _ { \mathrm { { E y } } } ^ { \mathrm { { d } } } \in [ - \delta R _ { y 0 } , \delta R _ { y 0 } ] } \\ & { \delta R _ { \mathrm { { E z } } } ^ { \mathrm { { d } } } \in [ - \delta R _ { z 0 } , \delta R _ { z 0 } ] } \end{array}
$$

where $\delta R _ { x 0 } , \delta R _ { y 0 }$ and $\delta R _ { z 0 }$ are the deviation bounds on the $\mathbf { X }$ -axis, y-axis, and $\mathbf { Z }$ -axis of the NED frame.

# B. Simulation Results

The training environment is deployed in corresponds with the design and parameters setting.

The feature of training convergence is that the average reward increases to a level that exhibits good performance and stabilizes at it. Given the parameters setting in TABLE I, we can get an expectation of the average accumulative reward of one episode, which is estimated to be above 900 if the position error decreases exponentially starting from $\delta R _ { \operatorname* { m a x } }$

So when the average reward gradually stabilizes around 1000, larger than the expected 900, after 6000 episodes of training, we stopped training and saved the weights of the policy network.

The reward curve during the training process is shown in Fig. 5. The light red represents the cumulative reward of each episode, and the dark red solid line represents the average cumulative reward per episode. It’s obvious from the curves that the hovering control performance improved significantly near 1000 and 2000 rounds.

![](images/585a0524573beb53bf3f918600e815a7f7cfc45ab2be4da8b65a5c4328b9f047.jpg)  
Fig. 5. Reward curves

![](images/80ffe202e37bd663dce0d329f6196fff1efd753d198bfeb8f121e5e05e9bf763.jpg)  
Fig. 6. Trajectories of hovering tests

![](images/64e94b5f46a382e4d1ff9bacb05e4598622d10c65abaf2ac418d6b0f03d07b38.jpg)  
Fig. 7. Distribution of final position deviation in 1000 Experiments

Then we validated the trained policy through 1000 hovering tests. It’s obvious from the trajectories in Fig. 6 that the helicopter controlled by the trained policy gradually moves to the desired point. The final position deviation is shown in Fig. 7, which is close to the desired point.

Besides, to provide a more intuitive demonstration of the magnitude deviation, the distribution of the absolute deviation and its component on the x y z axis of the NED frame is given in Fig. 8 (a), (b), (c), and (d) respectively, which illustrates that the deviation is less than $0 . 7 \mathrm { m }$ .

![](images/5d678889ce9ef5fbb5bd062b21ce62b45b0d556efc999baf82c44aafa8d02290.jpg)  
Fig. 8. Deviation distribution

As described above, though the desired point is randomly initialized, the desired position does not change in one episode. Therefore, we carried out a circle-tracking task to test the policy’s ability to track low-speed dynamic targets. Since the trained controller tries to eliminate position error, we guide the helicopter by changing the desired point dynamically according to the helicopter’s instantaneous position:

$$
{ \left[ \begin{array} { l } { x _ { \mathrm { d } } } \\ { y _ { \mathrm { d } } } \end{array} \right] } = { \left[ \begin{array} { l } { x } \\ { y } \end{array} \right] } + { \left[ \begin{array} { l } { \Delta x } \\ { \Delta y } \end{array} \right] }
$$

where $\Delta x$ and $\Delta y$ is got through a trajectory tracking guidance law.

![](images/71aaa808942d1539bdca5acec276b5357e8162ce43ec9f6c426d5bcf0b8f3f46.jpg)  
(a) Circle tracking trajectory projection in xy plane

![](images/b2ff4e84ca15383d2936a42c0e66501e80fea081ffcf70c5059409035631a213.jpg)  
Fig. 9. Circle tracking test results

And the test results are as shown in Fig. 9, the helicopter tracked the circle with an average tracking error of $0 . 8 2 \mathrm { m }$ in the horizontal plane.

# V. CONCLUSION

This paper aims to hover the full-scaled helicopter via model-free deep reinforcement learning (DRL). Through dynamics modeling and interaction design, the numeric training environment is established. Then the training is carried out and then stops after 6000 episodes of training where the average reward of one episode converges. The resulting controller is tested by 1000 hovering experiments, in which the position is randomly initialized in a cuboid of $2 0 ^ { * } 8 ^ { * } 8 \mathrm { m }$ near the desired hovering position. The helicopter can hover steadily near the desired position with an error of less than $0 . 7 \mathrm { m }$ . Besides, a circle-tracking task is carried out and the controller’s ability to track low-speed dynamic targets is validated successfully.

# REFERENCES

[1] B. Godbolt, N. I. Vitzilaios, and A. F. Lynch, “Experimental validation of a helicopter autopilot design using model-based PID control,” Journal of Intelligent & Robotic Systems, vol. 70, no. 1, pp. 385-399, April 2013.   
[2] L. A. Sandino, M. Bejar, K. Kondak, and A. Ollero, “Advances in modeling and control of tethered unmanned helicopters to enhance hovering performance,” Journal of Intelligent & Robotic Systems, vol. 73, pp. 3-18, January 2014.   
[3] H. Liu, G. Lu, and Y. Zhong, “Robust LQR attitude control of a 3-DOF laboratory helicopter for aggressive maneuvers,” IEEE Transactions on Industrial Electronics, vol. 60, no. 10, pp. 4627-4636, October 2013.   
[4] P. Masajedi and A. Ghanbarzadeh, “Optimal controller designing based on linear quadratic regulator technique for an unmanned helicopter at hover with the presence of wind disturbance,” International Journal of Dynamics and Control, vol. 1, no. 3, pp. 214- 222, September 2013.   
[5] I. B. Tijani, R. Akmeliawati, A. Legowo, A. Budiyono, and A. G. Abdul Muthalif, $^ { 6 6 } \mathrm { H } \infty$ robust controller for autonomous helicopter hovering control,” Aircraft Engineering & Aerospace Technology, vol. 87, no. 4, pp. 330-344, October 2011.   
[6] D. Y. Jeong, T. Kang, H. R. Dharmayanda, and A. Budiyono, “Hinfinity attitude control system design for a small-scale autonomous helicopter with nonlinear dynamics and uncertainties,” Journal of Aerospace Engineering, vol. 25, no. 4, pp. 501-518, October 2012.   
[7] M. Pavel, P. Shanthakumaran, O. Stroosma, Q.Chu, M.Wolfe, and H. Cazemier, “Development of advanced flight control laws for the AH-64 apache helicopter-sketches from the work of TU Delft-Boeing project in SIMONA simulator,” The American Heli-copter Society 72th Annual Forum, West Palm Beach, USA, May 2016, pp. 1-15.   
[8] H. B. Chen and S. G. Zhang, “Robust dynamic inversion flight control law design,” The 2nd International Symposium on Systems and Control in Aerospace and Astronautics, Shenzhen, China, December 2008, pp. 1-6.   
[9] D. Z. Xu, B. Jiang, and P. Shi, “Global robust tracking control of nonaffine nonlinear systems with application to yaw control of UAV helicopter,” International Journal of Control Automation & Systems, vol. 11, no. 5, pp. 957-965, October 2013.   
[10] B. Xian, J. Guo, Z. Yao, and Z. Bo, “Sliding mode tracking control for miniature unmanned helicopters,” Chinese Journal of Aeronautics, vol. 28, no. 1, pp. 277-284, January 2015.   
[11] D. Silver, A. Huang, C. J. Maddison, et al., “Mastering the game of Go with deep neural networks and tree search,” nature, vol. 529, no. 7587, pp. 484-489, January 2016.   
[12] F. Dimeas, and N. Aspragathos, “Reinforcement learning of variable admittance control for human-robot co-manipulation,” 2015 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), Hamburg, Germany, December 2015, pp. 1011-1016.   
[13] H. Kim, M. Jordan, S. Sastry, and A. Y. Ng, “Autonomous helicopter flight via reinforcement learning,” Advances in neural information processing systems, vol. 16, pp. 1-8, 2003.   
[14] A. Y. Ng, A. Coates, M. Diel, et al., “Autonomous inverted helicopter flight via reinforcement learning,” Experimental robotics IX: The 9th international symposium on experimental robotics, Berlin, Germany, January 2006, pp. 363-372.   
[15] P. Abbeel, A. Coates, M. Quigley, and A. Y. Ng, “An application of reinforcement learning to aerobatic helicopter flight,” Advances in neural information processing systems, pp. 1-8, 2006.   
[16] P. Abbeel, A. Coates, T. Hunter, and A. Y. Ng, “Autonomous autorotation of an RC helicopter,” Experimental Robotics: The Eleventh International Symposium. March 2009, vol. 54, pp. 385-394.   
[17] S. Xue, Z. Li, and L. Yang, “Training a model-free reinforcement learning controller for a 3-degree-of-freedom helicopter under multiple constraints,” Measurement and Control, vol. 52, no. 7-8, pp. 844-854, 2019.   
[18] B. Xian, X. Zhang, H. Zhang, and X. Gu, “Robust adaptive control for a small unmanned helicopter using reinforcement learning,” IEEE Transactions on Neural Networks and Learning Systems, vol. 33, no. 12, pp. 7589-7597, June 2021.   
[19] Y. Chen, L. Xia, J. Guo J, and C Bai, "Large Envelope Flight Control of Helicopter via Model Following Control Integrated with Gain Scheduling." International Conference on Autonomous Unmanned Systems, China ,Xi’an, September 2022, pp. 3738-3750.   
[20] P. D. Talbot, B. E. Tinling, W. A. Decker, and R. T. Chen, “A mathematical model of a single main rotor helicopter for piloted simulation,” NASA technical memorandum, no. 84281, September 1982.   
[21] K. B. Hilbert, “A mathematical model of the UH-60 helicopter,” NASA technical memorandum, no. 85890, April 1984.
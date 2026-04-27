# Active Disturbance Rejection Regulation Control Strategy of Microgrid Load Side Interface Converter Based on TD3 Algorithm

Youjie Ma, Xiangzhen Li\*, Xuesong Zhou Tianjin Key Laboratory of New Energy Power Conversion ， Transmission and Intelligent Control Tianjin University of Technology Binshui Xidao Extension 391,Tianjin 300384,China 1500965258@qq.com \*corresponding author

Abstract - As a new power system structure, microgrid can effectively integrate renewable energy and improve energy utilization efficiency and power quality. In this paper, a linear active disturbance rejection control strategy based on TD3 algorithm is proposed to solve the problem that the DC-DC converter on the load side of microgrid is prone to fluctuation of output voltage caused by disturbance.Through the introduction of deep reinforcement learning strategy, the parameters of the ADRC controller were self-tuning, so that the microgrid could operate stably.The dynamic response characteristics and stability of the system under different operating conditions are compared by simulation. The results show that the stability and disturbance resistance of the control system using TD3-LADRC are better than those of the traditional PI double closed-loop control and LADRC control.

Index Terms - Microgrid; DC-DC converter; Deep reinforcement learning; Linear active disturbance rejection control.

# I. INTRODUCTION

With the continuous development of the new power system, renewable energy such as wind and water are gradually added to the power generation end of the power system, which enhances the uncertainty of the system. As a new power system structure, microgrid can effectively integrate renewable energy, improve energy utilization efficiency and power quality, and enhance the flexibility and toughness of the power system. It is one of the important ways to achieve the goal of "double carbon". However, the control of DC-DC converters at the load side of microgrid faces many challenges, such as system parameter change, load disturbance, network interference, etc. These uncertainties will affect the dynamic performance and stability of bidirectional interface converters, and even lead to system failure. Therefore, it is particularly important to apply a voltage control strategy with strong immunity and robustness to the load side interface converter.

The traditional PID control strategy based on target error control has strong dependence on the model and slow response to the nonlinear model, that is, it is easy to destabilize the nonlinear model with uncertain disturbance[1]. Literature [2] uses a traditional PI double closed-loop DC-DC controller, but there is still a large overshoot in the transient state. In literature [3], based on the traditional PI control, fal function is introduced into the current loop to adjust the error feedback coefficient in real time to enhance the robustness of the system, but the parameters are difficult to adjust. Under this background, the Active Disturbance Rejection Control (ADRC) technology proposed by Mr. Han in [4] has been widely concerned in the control field because of its extremely high disturbance rejection and low dependence on the model. The core of the controller is to use the extended state observer to estimate the state and total disturbance information of the system in real time, but it is difficult to adjust too many parameters. In reference [5], Professor Gao linearized the nonlinear active disturbance rejection controller on the basis of reference [4], and introduced the concept of bandwidth commonly used in the control field into the controller parameter design, simplifying the difficulty of controller design, but the specific design method was not given in the literature. The Twin Delayed Deep Deterministic Policy Gradient (TD3) algorithm in deep reinforcement learning is capable of acquiring the optimal strategy through continuous trial and error and environment optimization, eliminating the need for manual parameter calculation. Therefore, this paper integrates the TD3 algorithm with the LADRC control strategy, which possesses the following characteristics: 1) Optimization ability of reinforcement learning: TD3 algorithm can learn the optimal strategy through continuous trial and error and optimization in the environment. Combining TD3 algorithm with LADRC parameters can make the control system more intelligent and more adaptable.2) Adaptability and robustness: TD3 algorithm has a certain adaptive ability, and can maintain a certain performance in the case of environmental changes or inaccurate models. Combined with LADRC parameter design, the adaptive and robust of the control system can be further enhanced, so that it can better adapt to complex working environment.3) Performance optimization: The TD3 algorithm can find the optimal strategy in the continuous action space, so that the control system can achieve better performance results when designing LADRC parameters.

Therefore, TD3 algorithm was selected as the deep reinforcement learning algorithm to tune the parameters of

LADRC in this paper. The effectiveness of TD3-LADRC under different working conditions is verified by comparing the control process of three controllers with the same parameter interface converter.

# II. CONTROLLED OBJECT AND TRADITIONAL ACTIVE DISTURBANCE REJECTION CONTROL STRATEGY

# A. Pv Microgrid DC-DC Converter Model

Microgrid is mainly composed of distributed generation unit, power electronic converter, energy storage unit and load. The BUCK converter between DC bus and DC load is studied in this paper. The structure of the microgrid is shown in Figure 1:

![](images/8d648900e26c4bd348866618208a35b8e40129444c5bb9d71d9bf83b2c38fa1e.jpg)  
Fig. 1 Microgrid system

B. DC-DC converter model

The topology of BUCK converter is shown in Figure 2, which is mainly composed of electronic switch S, diode Q, inductor L, capacitor C, resistor R and other components. Due to the presence of nonlinear components such as diodes and IGBTs, the circuit is a nonlinear circuit. Define $\mathrm { v g }$ and $\mathrm { V o }$ as input and output voltages, a switching cycle time as Ts, duty cycle as D, and $\mathrm { D } ^ { \prime } { = } 1 { - } \mathrm { D }$ .

![](images/c361713dd561546cbf00142e6ddc084e3df6325f984119208551369f0a356716.jpg)  
Fig. 2 Topology of BUCK converter

When using the state space average method to build a small signal model, we must first know that BUCK circuit has two operating states[6]:

1, MOSFET conduction, the current through the right loop, inductive charging;

2, MOSFET cut-off, inductance to continue the current, will produce reverse electromotive force.

When MOSFET is on, it can be seen from Figure 3 that its state space expression as shown in (1):

![](images/62dedbece7170109d119456c2abcbcb2a4fb059fbc1ffbf965584315d52e973b.jpg)  
Fig. 3 Topology diagram of buck converter when mosfet is on

When the MOSFET is turned off, it can be seen from Figure 4 that its state space expression as shown in (2):

$$
\begin{array} { r } { \{ [ \begin{array} { l } { \dot { i } _ { \mathrm { L } } } \\ { \dot { \nu } _ { o } } \end{array} ] = [ \begin{array} { l l } { 0 } & { - 1 / \mathrm { L } } \\ { 1 / \mathrm { C } } & { - 1 / \mathrm { C R } } \end{array} ] [ \begin{array} { l } { i _ { \mathrm { L } } } \\ { \nu _ { o } } \end{array} ] + [ \begin{array} { l } { 0 } \\ { 0 } \end{array} ] \nu _ { g }  } \\ {  \nu = [ \boldsymbol { 0 } & { 1 } ] [ \begin{array} { l } { i _ { \mathrm { L } } } \\ { \nu _ { o } } \end{array} ] } \end{array}
$$

![](images/69779f34751c10fea4fdc06e97c03e6655b909867bff1326b77945098632b2a6.jpg)  
Fig. 4 Topology diagram of buck converter with mosfet cut-off

The state space equation of the circuit obtained by the state space averaging method is as follows:

$$
\begin{array} { r } { \{ [ \begin{array} { l } { \dot { i } _ { \mathrm { L } } } \\ { \dot { \nu } _ { o } } \end{array} ] = [ \begin{array} { c c } { 0 } & { - 1 / \mathrm { L } } \\ { 1 / \mathrm { C } } & { - 1 / \mathrm { C R } } \end{array} ] [ \begin{array} { l } { i _ { \mathrm { L } } } \\ { \nu _ { o } } \end{array} ] + [ \begin{array} { c } { D / L } \\ { 0 } \end{array} ] \nu _ { g }  } \\ {  \boldsymbol { y } = [ \boldsymbol { 0 } & { 1 } ] [ \begin{array} { l } { i _ { \mathrm { L } } } \\ { \nu _ { o } } \end{array} ] } \end{array}
$$

The transfer function of the DC-DC converter obtained by small signal analysis is as follows:

$$
\left\{ \begin{array} { l l } { \displaystyle G _ { i d } \left( s \right) = \frac { V _ { g } \mathbf { C } s + V _ { g } \mathbf { \Omega } / \mathbf { \Omega } \mathbf { R } } { \mathbf { L } \mathbf { C } s ^ { 2 } + \mathbf { L } s / \mathbf { R } + 1 } } \\ { \displaystyle G _ { v i } \left( s \right) = \frac { \mathbf { R } } { \mathbf { R } \mathbf { C } s + 1 } } \\ { \displaystyle G _ { v d } \left( s \right) = \frac { V _ { g } \mathbf { C } s + V _ { g } \mathbf { \Omega } / \mathbf { \Omega } \mathbf { R } } { \mathbf { L } \mathbf { C } s ^ { 2 } + \mathbf { L } s / \mathbf { \Omega } \mathbf { R } + 1 } } \end{array} \right.
$$

C. Linear active disturbance rejection controller

The linear active disturbance rejection controller is mainly composed of linear extended state observer (LESO) and linear state error feedback control (LSEFC).

For the second-order controlled object represented above, second-order LADRC is selected for control. The control block diagram is shown in Figure 5.

![](images/a23809bb5f625ee8991916d40b09ee885b4388c35d752e6b319873d86f1dacec.jpg)  
Fig. 4 Structure diagram of second-order LADRC controller

The differential equation of the second-order controlled object model is generally expressed as:

$$
\ddot { y } = g ( w , y , t ) + b _ { 0 } u + ( b - b _ { 0 } u ) = f + b _ { 0 } u
$$

$\omega$ represents the external disturbance of the controlled object, $y$ represents the output of the system, $t$ represents the time-varying system, and $g ( x )$ represents the coupling relationship between the three. Usually $b$ cannot be completely estimated, and only a small fraction of the $b _ { 0 }$ control gain can be obtained.

All the equations of the ill-estimated gain part of the control quantity and the coupling part of the controlled object are regarded as a disturbance, and f derivability is assumed to be established, so that the state space expression can be listed as shown in (6) :

$$
\dot { x } = \mathrm { A } x + \mathrm { B } u + \mathrm { E } h
$$

Where,

$$
\begin{array} { r } { \mathrm { A } = \left[ \begin{array} { l l l } { 0 } & { 1 } & { 0 } \\ { 0 } & { 0 } & { 1 } \\ { 0 } & { 0 } & { 0 } \end{array} \right] , \mathrm { B } = \left[ \begin{array} { l } { 0 } \\ { b _ { \scriptscriptstyle 0 } } \\ { 0 } \end{array} \right] , C = \left[ 1 \quad 0 \quad 0 \right] . } \end{array}
$$

So the expanded state observer is designed as follows:

$$
\dot { z } = \mathbf { A } z + \mathbf { B } u + L ( y - z _ { 1 } )
$$

Where, $\begin{array} { r l } { \boldsymbol { L } = \left[ l _ { 1 } \quad l _ { 2 } \quad l _ { 3 } \right] ^ { \mathrm { T } } } \end{array}$

The pole is assigned at $- \omega _ { 0 }$ by the bandwidth method, and

$$
L = \left[ l _ { 1 } = 3 \omega _ { 0 } l _ { 2 } = { \omega _ { 0 } } ^ { 2 } l _ { 3 } = { \omega _ { 0 } } ^ { 3 } \right] ^ { \mathrm { T } } \mathrm { ~ i s ~ o b t a i n e }
$$

Meanwhile, the linear control rate of LADRC is shown in (8) :

$$
\left\{ \begin{array} { l } { { u } _ { 1 } ( t ) = k p \big ( r ( t ) - z _ { 1 } ( t ) \big ) } \\ { { \quad u } _ { 2 } ( t ) = - k d \cdot z _ { 2 } ( t ) } \\ { { u } _ { 0 } ( t ) = { u } _ { 1 } ( t ) + { u } _ { 2 } ( t ) } \end{array} \right.
$$

The pole is assigned at by the bandwidth method, and

$$
\left[ k p = \omega _ { c } ^ { \mathrm { ~ 2 ~ } } k d = 2 \omega _ { c } \right] ^ { \mathrm { T } }
$$

# III. TD3-LADRC CONTROL POLICY

# A. Reinforcement learning framework for control systems

The deep reinforcement learning TD3 algorithm is implemented based on the actor-critic (AC) architecture. The agent makes the most appropriate action according to the current state through interaction with the environment, and then achieves the optimal action selection through continuous trial and error. Its schematic diagram is shown in Figure 5:

![](images/8ac6fa3f07efca20953c7be981e1f5248e4fa904359ff94eb590976ec812eb50.jpg)  
Fig. 5 Reinforcement learning agent interacts with the environment TD3-LADRC

The purpose of TD3-LADRC control design is to realize the self-tuning of LADRC parameters. TD3 algorithm has six neural networks composed of actor network and critic network[7]: 1) The actor network has the actor network $\mu ( S | \varphi ^ { \mu } )$ and the target-actor network $\mu ^ { \prime } \big ( S \big | \varphi ^ { \mu ^ { \prime } } \big )$ . 2) The critic network has the critic1 network $Q _ { 1 } \left( S , A \vert \theta ^ { Q 1 } \right)$ and the critic2 network $Q _ { 2 } \left( S , A \vert \theta ^ { Q 2 } \right)$ , and the target-critic1 network ( ) 11 , Q Q S A θ ′′ and the target-critic2 network $\rho _ { 2 } ^ { ' } \big ( S , A \big | \theta ^ { Q 2 ^ { \prime } } \big )$ , where the parameters are $\varphi , \theta _ { 1 } , \theta _ { 2 }$ and $\varphi ^ { \prime } , \theta _ { 1 } ^ { ' } , \theta _ { 2 } ^ { ' }$ , respectively. $S$ is the system state vector, and $A$ is the action vector. Selecting the minimum value of two critic networks can avoid the problem of excessive $\mathrm { Q }$ estimation in DDPG algorithm. After continuous evaluation of the actor network by the network of critics, LADRC can finally automatically adjust a better result than the other two control methods. The following is the learning procedure and flowchart of TD3-LADRC:

![](images/1df79a605a98b12ab46bed480e7595900b8524bd951f03d23b2e234d1cb25de3.jpg)  
Fig. 6 TD3-LADRC flow chart

(1).Initialize the network and parameters: Initializing the Actor network (for learning the policy) and the two Critic networks (for evaluating the quality of the policy), which differ, TD3 adopts A two-critic structure with initial values of $\varphi , \theta _ { \mathrm { 1 } }$ and $\theta _ { 2 }$ , respectively. $\varphi , \theta _ { \mathrm { 1 } }$ and $\theta _ { 2 }$ are assigned to $\varphi ^ { \prime } , \theta _ { 1 } ^ { ' }$ and ${ \theta } _ { 2 } ^ { ' }$ completes the initialization of the Target network to stabilize the training.

(2).Initialize the state-action experience Replay Buffer: Interact with the environment using the current strategy (Actor network) to collect a certain number of experience trajectories. Experience includes information such as state, action, reward, and the next state, i.e. $\left( S , A , R , S ^ { \prime } \right)$ . The purpose of experiential replay is to eliminate the correlation of movements in order to achieve better training results.

(3).Update the Critic network: For each empirical trajectory $\left( S , A , R , S ^ { \prime } \right)$ , calculate the $\mathrm { Q }$ value (or expectation of $\mathrm { Q }$ value) for the next state using the target network. Calculate the next action as shown in the formula.

$$
\boldsymbol { A } ^ { \prime } = \boldsymbol { \mu } ^ { \prime } \big ( \boldsymbol { S } ^ { \prime } \big | \varphi ^ { \boldsymbol { \mu } ^ { \prime } } \big )
$$

At the same time, add a noise to the next action in the iterative process to increase the search range, as follows:

$$
\begin{array} { l } { \displaystyle \int _ { } ^ { \prime } = { \mathcal { A } } ^ { \prime } + \varepsilon } \\ { \displaystyle \left. \varepsilon \sim c l i p \big ( N \big ( 0 , \sigma \big ) , - c , c \big ) \right. } \end{array}
$$

And the minimum value of Q1 and Q2 will be selected when two critics estimate Q. As follows:

$$
\begin{array} { r } { y = R + \gamma \mathrm { m i n } _ { i = 1 , 2 } Q _ { i } ^ { ' } \left( S ^ { ' } , A ^ { ' } \middle | \theta _ { i } ^ { \mathcal { Q } ^ { \prime } } \right) } \end{array}
$$

Use these target Q values and the Q values of the current Critic network to calculate the TD Error of the return. Update the parameters of the dual Critic network according to the TD error.

$$
L _ { c i } = \left( \mathcal { Q } _ { i } \left( S , A \middle | \theta ^ { \mathcal { Q } i } \right) - y \right) ^ { 2 } \left( i = 1 , 2 \right)
$$

(4).Updating the Actor network: Using the estimate of the Critic network, calculate the gradient of the Actor network. Update the parameters of the Actor network using the gradient ascending method to increase the $\mathrm { Q }$ value. Therefore, you do not need to select the minimum Q value here, just select one at random. In this case, select the critic2 network. The output corresponding to the Actor network and Critic network is as follows:

$$
{ \cal A } _ { n e w } = \mu \big ( { \cal S } \big | \varphi ^ { \mu } \big )
$$

$$
q _ { n e w } = \mathcal { Q } _ { 2 } \left( S , A \middle | \theta ^ { \mathcal { Q } 2 } \right)
$$

(5).Soft update of the target network: Update the parameters of the target network at a certain learning rate (usually very small, such as 0.005), which helps stabilize the training process. As follows:

$$
\varphi ^ { \prime } = \tau \varphi + \left( 1 - \tau \right) \varphi ^ { \prime }
$$

$$
\boldsymbol { \theta } _ { i } ^ { ' } = \tau \boldsymbol { \theta } _ { i } + \left( 1 - \tau \right) \boldsymbol { \theta } _ { i } ^ { ' } \left( i = 1 , 2 \right)
$$

(6).Repeat Steps 2-5: Repeat the above steps several times until the preset training rounds are reached or the stop condition is reached

(7).Policy evaluation: Use a trained Actor network to interact with the environment and evaluate the performance of the algorithm

In the actual training process, reinforcement learning (RL) module in simulink is used to complete the construction of Actor and Critic network. Select the corresponding state space according to the actual system. The input of the state space includes the error between the actual output voltage and the reference voltage, the differential of the error, and the error between the actual output voltage and the estimated value of LESO; The output is the actual output voltage.

Thus, a complete TD3-LADRC module is finally built. And the control diagram of TD3-LADRC control DC-DC converter is shown in Figure 7.

![](images/4315cf2c9a98fe0b45277365799e16b5028e32248c1128901530d109ae6249a8.jpg)  
Fig. 7 TD3-LADRC control DC-DC converter control diagram

# IV. SIMULATION EXPERIMENT AND COMPARATIVE ANALYSIS

The DC-DC converter shown in Table I is controlled by double closed-loop PI, LADRC and improved TD3-LADRC respectively. TD3-LADRC is set according to the deep reinforcement learning algorithm, and the parameters of LADRC and double closed loop PI controller are designed by bandwidth method and loop method, respectively.

TABLE I SIMULATION PARAMETER   

<table><tr><td rowspan=1 colspan=1>Parametertype</td><td rowspan=1 colspan=1>Parametervalue</td><td rowspan=1 colspan=1>Parametertype</td><td rowspan=1 colspan=1>Parametervalue</td></tr><tr><td rowspan=1 colspan=1>Referencevoltage/V</td><td rowspan=1 colspan=1>12</td><td rowspan=1 colspan=1>Loadresistance/ohm</td><td rowspan=1 colspan=1>0.08</td></tr><tr><td rowspan=1 colspan=1>Switchingfrequency/kHz</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>Outputcapacitance/HF</td><td rowspan=1 colspan=1>300</td></tr><tr><td rowspan=1 colspan=1>Bus voltage/V</td><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>Continuousinductance/μH</td><td rowspan=1 colspan=1>400</td></tr></table>

# A. Tracking performance

![](images/44b771c99b9624a40df31d7dbc64d1bd82ec9fb7901a4a6473bbdd2152fb17dd.jpg)  
Fig. 8 TD3-LADRC Tracking performance comparison

It can be seen from Figure 8 that, compared with the other two control methods, TD3-LADRC completes the tracking of the target voltage in 0.15s. Compared with the target voltage tracked by LADRC in 0.23s and the double closed-loop PI controller in 0.35s, the tracking performance of TD3-LADRC is significantly improved.

B. Power side disturbance resistance comparison

![](images/2b6339950586c80e2ca98f0fc6a01ee48f41a5ce48dff8f04b8af943fc4b84e8.jpg)  
Fig. 9 Bus voltage surges $2 0 \%$

![](images/674ab3e4894d21c5c4cd80ac6ae9ea0fb355c1ad573d6bd41f78b947a9c2b5f3.jpg)  
Fig. 10 Bus voltage plummets $2 0 \%$

C. Comparison of disturbance immunity on load side

![](images/bd9f886381eb59e2a4606932218c3e5bdfe0ec72ef23b8d0d0eb4454b85e246b.jpg)  
Fig. 11 Load surge $2 0 \%$

![](images/73ca73d66c03448d95d6f9862c993c472d8a609279505c684416ac70d85939d0.jpg)  
Fig. 12 Load plunge $2 0 \%$

A power surge of $20 \%$ and a power drop of $20 \%$ are introduced on the power side to observe the effect of disturbance immunity.It can be seen from Figs. 9 and 10 that, whether the power surge is $20 \%$ or the power plunge is $20 \%$ , TD3-LADRC has better control effect than LADRC and traditional double closed-loop PI control method. Its adjustment time of voltage recovery time is shorter, and the recovery amplitude has smaller fluctuation, which can bring smaller shock to the grid. Similarly, TD3-LADRC has the same effect for the load surge of $20 \%$ and the load drop of $20 \%$ on the load side. Compared with the other two control methods, TD3-LADRC has better control effect in terms of immunity.

# V. CONCLUSION

DC-DC converters in photovoltaic microgrids will play an increasingly important role in the development of distributed energy in the future. However, in the process of microgrid operation, there are some problems, such as charge sudden change, bus power fluctuation and modeling error inside converter, which affect the stability of microgrid operation. Therefore, a TD3-LADRC control strategy is proposed to improve the dynamic performance of photovoltaic microgrids. The improved control strategy adaptively adjusts LADRC parameters by introducing deep reinforcement learning, which solves the difficult problem of LADRC parameter adjustment. From the performance analysis and experimental results, it can be seen that the TD3-LADRC controlled microgrid system has better anti-interference ability and robust performance than the traditional active disturbance rejection controller and double closed-loop PI. Obviously, compared with LADRC double closed-loop PI control strategy, TD3-LADRC is more suitable for photovoltaic microgrid operation scenarios with multivariate, strong coupling, serious unknown disturbance and inaccuracy of system parameters, so it has good engineering application potential. Hope this paper can provide more ideas for the application of various energy storage microgrids.

# REFERENCES

[1] W. Deng, B. Zhang and D. Qiu, “Research on accurate Linearization of State feedback and Nonlinear PID Control of Current Continuous Boost Converter,” Proceedings of the CSEE, vol. 24, no. 8, pp. 48-53, Aug. 2004.   
[2] G. Lin, Y. Huang, “Non-isolated high step-up three-port DC-DC converter,” Electric Machines and Control, vol. 27, no. 2, pp. 98-111, Feb. 2023.   
[3] Q. Zhang, M. Niu and Y. Liu, “Seamless switching strategy of adaptive charge and discharge for bidirectional DC/DC converter with storage energy,” Electrical Measurement & Instrumentation, vol. 60, no. 2, pp. 186-195, Feb. 2023.   
[4] J. Han, “Active Disturbance Rejection Control Technology,” Frontier Science, no. 1, pp. 24-31, Mar. 2007.   
[5] Z. Gao, “Scaling and bandwidth-parameterization based controller tuning,” in ACC, Denver, Colorado, 2003, pp. 4989-4996.   
[6] R. D. Middlebrook, S. ĆUK, “A general unified approach to modelling switching-converter power stages.” International Journal of Electronics Theoretical and Experimental, vol. 42, no. 6, pp. 521-550, Jan. 2007.   
[7] X. Song, R. Yu and W. Mao, “Optimization study of power control algorithm of heat pipe stack based on TD3 algorithm,” Ship Electronic Engineering, vol. 43, no. 8, pp. 104-109, Aug. 2023
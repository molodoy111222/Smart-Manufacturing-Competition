# A Novel Optimal PI Controller Based DC/DC Boost Converter Application

Mehran Jelodari Mamghani   
Electrical and Computer   
Engineering   
Semnan University   
Semnan, Semnan Province, Iran   
mehranjelodari@semnan.ac.ir   
Sam Teymoori   
Jack Baskin School of   
Engineering   
University of California, Santa   
Cruz   
Santa Cruz, CA, USA   
steymoor@ucsc.edu   
Naser Eskandarian   
Electrical and Computer   
Engineering   
Semnan University   
Semnan, Semnan Province, Iran   
neskandarian@semnan.ac.ir   
Sanaz Sabzevari   
Robotic, Perception and Learning   
KTH Royal Institute of   
Technology   
Stockholm, Sweden   
sanazsab@kth.se

Abstract— DC/DC boost converters have become ubiquitous in recent years as the use of renewable energy resources has increased. This is due to the simplicity with which they can be implemented. However, it is vital to employ regulatory techniques to stabilize the voltage term of DC/DC boost converters by increasing their robustness and fast response to system dynamics. This paper tends to present a newly developed optimal controller to achieve trajectory tracking for regulating the output of a DC/DC boost converter using the twin-delayed deep deterministic policy gradient (TD3) reinforcement-learning algorithm. In the proposed control scheme, the Proportional-Integral (PI) controller's feedback is considered the adjustable controller coefficients, which will be adaptively designed by the twin-delayed deep deterministic policy gradient (TD3) algorithm. Simulation outcomes have confirmed the effectiveness of the proposed control.

Keywords— DC/DC Boost Converter, PI Controllers, Deep Reinforcement Learning, Twin-Delayed Deep Deterministic Policy Gradient (TD3), Voltage Regulation

# I. INTRODUCTION

Since the last decade, many applications are using DC-DC converters due to its simplicity [1], including renewable energy supplies, electric vehicles, and aerospace equipment. DC/DC converters are applied to provide the desired output voltage in most such energy supply cases [1]–[4]. Although Employing the DC/DC converters provides constant power loads, but it can result in instability of system such as Macro Grids (MGs) [5]. Many researchers have studied control methods to tackle the instability problem. [5-6]. However, common control techniques have some limitation in some power converters such as boost, buck-boost, and fly-back because of the non-minimum phase issue [6].

Many research studies have recently focused on the DC/DC converter regulation challenges [7-21]. In [7] a strategy control, which has introduced an active compensator by applying the Trans shape impedance in a voltage source converter, has been proposed. In addition, to improve the stability of the DC MGs, a state feedback controller has been developed in [8] where the authors presented a Takagi-Sugeno (TS) fuzzy model combined with a quadratic D-stability theory to increase efficient performance and stability in the non-linear DC MG. Researching the system nonlinearities is obliged to design the non-linear control strategies to achieve the accurate model of the system, however, it is inoperative. To overcome the issues mentioned above, the authors of [9] developed a Model-Free Control (MFC) algorithm to predict the un-modeled dynamics and system uncertainties. Using the evolutionary algorithms often used in controller design contributes to optimal performance. To achieve the optimal performance of the intelligent controllers, evolutionary algorithms (e.g. genetic algorithms) are often adopted to adjust the design and operation coefficients of the intelligent controllers in a heuristic manner. However, the main drawbacks of employing these techniques are the lack of ability to learn from the monitored procedure data, securing the system stability, and optimal accomplishment merely within a specific interval. This study aims to develop a tuning PI controller using the twin-delayed deep deterministic policy gradient (TD3) reinforcement learning algorithm to achieve optimal tracking, which contributes to regulating the output voltage of the DC/DC boost converter. To see the performance of the proposed method, the result has been compared with Ziegler–Nichols’s method which is a heuristic method of tuning a PID controller [10]. The comparison can determine how well the proposed method can tune a PID controller

# II. DESINGING THE CONTROLLER

To design the controller, first we need to define the model of boost converter. The boost converter circuit topology is shown in Fig. 1.

![](images/57f5b5144a7b79f42dd0e127e08f5cac8ff92182c24bc5ad952db9ee2686640f.jpg)  
Fig. 1. Schematic diagram of a boost converter [11].

The average state-space model of the system under certain assumptions is given by [11].

$$
\begin{array} { r } { L \frac { d i } { d t } = v _ { i n } - ( 1 - d ) v _ { o } } \\ { C \frac { d v _ { o } } { d t } = \ ( 1 - d ) i _ { L } - \frac { v _ { o } } { R } } \end{array}
$$

where $i$ and $v _ { o } \ \in \mathbb { R } > 0$ defines the inductor current and the output voltage, respectively, $v _ { i n } \in \mathbb { R } > 0$ signifies the input

voltage, and $d \in [ 0 , \ 1 ]$ denotes the duty ratio of the control switch signal.

# A. Designing TD3 controller

Based on the model, a TD3-based PI scheme is proposed in this work, which is designed to address the aforementioned mentioned issues. A simple feedback PI controller is determined to reach the initial desired control specifications. Then, for the optimal setting of the predesigned feedback controller, an adaptively based controller coefficient tuning approach is extended by using the learning ability of TD3.

# B. Twin-delayed deep deterministic policy gradient (TD3)

For tuning TD3 has been suggested in this research. In A resistor–inductor (RL) structure, a task can be determined by Markov Decision Process (MDP) specified by a quintuple $\{ S , A ,$ , $r , p , \gamma \}$ , where $S \epsilon \mathbb { R } n$ indicates the state space, $A \in \mathbb { R } m$ indicates the action space, $r \colon S \times A \to \mathbb { R }$ indicates the reward function, $p$ : $S \times A \times S \to [ 0 , 1 ]$ indicates the transition function which represents the probability of transferring a new state $s t { + } 1$ , emitting a reward $r$ under executing action  on the state $^ { s t }$ , and $\gamma \epsilon \left[ 0 1 \right]$ indicates the discount factor. With an initial state $^ { s t }$ , which is an absolute set, the RL is aimed to maximize the obtained rewards $\textstyle \mathrm { E } [ \sum _ { \mathrm { t } = 0 } ^ { \infty } \gamma ^ { \mathrm { t } } \mathbf { r } _ { \mathrm { t } } ]$ .

An actor-critic RL agent calculates an optimal policy that optimizes the long-term reward and acts on the environment continuously. Such an agent is defined as a twin-delayed deep deterministic policy gradient agent [12]. The TD3 algorithm, as a development of the DDPG algorithm, resolves DDPG function overestimation using learning two Q-values in a time and during policy updating advantages from the minimum value function and adds noise to target action can explore the environment more. TD3 supports these function approximations:

The actor () observes the system’s states (or observations) and correspondingly acts on the environment in a way that maximizes the long-term reward.   
To increase the stability of the optimization process, the agent $\mu ^ { \prime } ( S )$ regularly updates the target actor parameters by the received values.   
State set $S$ and action set $A$ input to the critics, then give the related expectation of the long-term reward.   
The third procedure is periodically done in a determined time to update the target critics. It is remarkable that to produce the estimation of the policy and value function, both () and $\mu ^ { \prime } ( S )$ have the same structure. The Critics' corresponding targets must be the same as them, although they should follow the same structures. Fig. 2 depicts a sketch of the TD3 algorithm.

![](images/4288bf5588032de164a7db43145bf668991d2fdc20cbded10ea94a126ad16b2c.jpg)  
Fig. 2. Flowchart of the TD3 algorithm [12].

# III. FEEDBACK CONTROLLER COEFFICIENT TUNER BASED ON TD3

To adjust the feedback controller coefficients of the control, as an adaptive mechanism tuner TD3 algorithm, is applied and using the advantages of the online learning of the RL. The feedback controller (α-PI) coefficients are remarked as the design control objective, and the TD3 tuner regulates them through online learning of Actor-Critic NNs. The schematic of the proposed adaptive PI control scheme based on the TD3 tuner is shown in Fig. 3.

![](images/4c037b68de5342c1f3d23b3ca6c0da8735d4dbd56f14acac18b06701dc74c9b1.jpg)  
Fig. 3. Self-adaptive control scheme based on the TD3 algorithm.

TD3 produces the regulatory commands $d k _ { s p } ( t ) ~ d k _ { s i } ( t )$ (Kp and $\mathrm { K i } / \mathrm { s }$ in Fig. 3.) to tune the feedback controller coefficients by employing the Actor and Critic NNs. Hence, a feedback controller with $\mathfrak { a }$ -PI structure is designed as $k _ { s p } ( t +$ $1 ) = k _ { s p } ( t ) + d k _ { s p } ( t )$ and $k _ { s i } ( t + 1 ) = k _ { s i } ( t ) + d k _ { s i } ( t )$ . Usually, these control coefficients are non-zero.

The TD3 agent trains the coefficients of Actor and Critic NNs to reduce the output voltage error $( e )$ , the error between the reference voltage of the converter $( v _ { r e f } )$ with its real value $( v _ { o } )$ . The voltage output $( v _ { o } )$ , the output voltage error (,, and their derivative $( \dot { e } )$ $\begin{array} { r } { \mathbf { \rho } ) , s t a t e = \left\{ v _ { o } , e , \left( \frac { d e } { d t } \right) \right\} } \end{array}$ and the feedbacks in time step $t$ from the boost converter are selected. The reward signal  in the TD3 algorithm is set as rt= 1abs(e ) t o compensate for the output voltage. The TD3 agent based on the immediate reward $r _ { t }$ evaluates how good the undertaken actions $[ d k _ { s p } ( t ) d k _ { s i } ( t ) ]$ .

The action (regulatory signals) is applied to the environment (converter) to eliminate the disturbances that occurred during the operation of the power electronic system, which causes the system to experience the transition to a new state and to release a feedback signal $\left( r _ { t } \right)$ .

# IV. NEURAL NETWORK

Different type of neural network has been used in may researches from computer system to power systems [21-23]. In this research, Critic NN has been used which is built with two hidden layers (HLs) fully connected with 50 neurons while two HLs with 150 and 50 neurons are used in the Actor (Fig. 4). For all HLs in the NNs, the rectified linear unit (ReLU) is adopted as a non-linear mapping function. The rest of the parameters for the TD3 algorithm configuration are arranged as shown in table I.

![](images/d3e307da08810c0b79ad22ae031e454ff17860dd486acf826906790caf3e9edc.jpg)  
Fig. 4. Feed-Forward NNs as couple Actor-Critic [13].

# V. SIMULATION RESULTS

TABLE I. PARAMETERS OF THE TD3 TUNER   

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>TD3 training episode length</td><td rowspan=1 colspan=1>250 ts</td></tr><tr><td rowspan=1 colspan=1>Batch size</td><td rowspan=1 colspan=1>800 eps</td></tr><tr><td rowspan=1 colspan=1>Learning rate of Critic NN</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>Learning rate of Actor NN</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>Discount factor</td><td rowspan=1 colspan=1>0.9</td></tr><tr><td rowspan=1 colspan=1>Learning rate</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>Number of MC cycles</td><td rowspan=1 colspan=1>5000</td></tr></table>

For this study, to validate the efficiency of the proposed method, the TD3-based control technique is applied to the DC/DC Boost Converter, according to Fig. 3. Next step, the tuned PI based on the proposed algorithm and Ziegler-Nichols has been compared. The result of this comparison can be seen in Fig. 5, 6, and 7. The specifications of the DC-DC Boost Converter and PI parameters are presented in Table II.

TABLE II. SPECIFICATIONS OF THE DC-DC BOOST CONVERTER & PI PARAMETERS   

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>the input voltage, E</td><td rowspan=1 colspan=1>24v</td></tr><tr><td rowspan=1 colspan=1>The reference output voltage, Vref</td><td rowspan=1 colspan=1>60v</td></tr><tr><td rowspan=1 colspan=1>P (PI-RL-BASED)</td><td rowspan=1 colspan=1>1.275</td></tr><tr><td rowspan=1 colspan=1>I (PI- RL-BASED )</td><td rowspan=1 colspan=1>9.878</td></tr><tr><td rowspan=1 colspan=1>P (PI-ZIEGLER-NICHOLS-BASED)</td><td rowspan=1 colspan=1>1.598</td></tr><tr><td rowspan=1 colspan=1>I(PI -ZIEGLER-NICHOLS-BASED)</td><td rowspan=1 colspan=1>2.489</td></tr><tr><td rowspan=1 colspan=1>Capacitance, C</td><td rowspan=1 colspan=1>50e-6</td></tr><tr><td rowspan=1 colspan=1>Inductance, L</td><td rowspan=1 colspan=1>8.64e-5</td></tr></table>

Fig. 5. shows the comparison of output voltage in both tuned methods. To see the difference, we need to zoom on Fig 5. (a). Fig. 5. (b) shows the zoomed version. We can see that the proposed method passes the transient voltage less than 0.5 second and Ziegler-Nichols’s method still has not completely follows the desired output after 2 second.

![](images/f3f0e412429ea7983884bc857db96840623e50c1bd340642e77298941502dd09.jpg)  
Fig. 5. (a) Comparison of the closed-loop output voltage of the PI tuner RL-Based and PI tuner Based Ziegler-Nichols. (b)Transient traces of the simulated model-based output voltage.

Beside voltage, current is another important factor to determine the stability of the proposed method. Fig. 6 shows how the proposed method output current looks like. We can see that the output current is stable and follows the desired output with fast response and short transient time.

![](images/3d393c757a3940e65535b9c8755de7592fa00f63cd140be6426a2711d867c35d.jpg)  
Fig. 6. The closed-loop output Current of the converter system

Fig. 7 shows the zoomed voltage of our proposed method. By seeing the change in the voltage peaks in zoomed version, we can see that the change in voltage is around 0.004 volt which compare to $6 0 \mathrm { v }$ is very low. The small amount of deviation from $6 0 \mathrm { v }$ shows that proposed model has high accuracy.

![](images/ab4d17225488d57eb4dd0075d02ac07119435a59fea951974e51f19895e504b7.jpg)  
Fig. 7. Closed-loop output voltage during the steady-state

# VI. CONCLUSION

The results compare the suggested algorithm with a conventional PI Ziegler-Nichols Tuning [10]. As shown in the outcome of the Fig. 5, 6, and 7, the proposed TD3 algorithm can stabilize the system in more favorable conditions of tracking the desired output in a set value than the conventional PI method and has a faster response to system dynamics.

# REFERENCES

[1] W. Jiang, S. H. Chincholkar, and C.-Y. Chan, "Investigation of a voltagemode controller for a dc-dc multilevel boost converter," IEEE Transactions on Circuits and Systems II: Express Briefs, vol. 65, no. 7, pp. 908-912, 2017.   
[2] F. Guo, C. Wen, J. Mao, J. Chen, and Y.-D. Song, "Distributed cooperative secondary control for voltage unbalance compensation in an islanded microgrid," IEEE Transactions on Industrial Informatics, vol. 11, no. 5, pp. 1078-1088, 2015.   
[3] T. A. Theunisse, J. Chai, R. G. Sanfelice, and W. M. H. Heemels, "Robust global stabilization of the DC-DC boost converter via hybrid control," IEEE Transactions on Circuits and Systems I: Regular Papers, vol. 62, no. 4, pp. 1052-1061, 2015.   
[4] L. Yang, B. Wu, X. Zhang, K. Smedley, and G.-P. Li, "Dynamic modeling and analysis of constant on-time variable frequency one-cycle control for switched-capacitor converters," IEEE Transactions on Circuits and Systems I: Regular Papers, vol. 64, no. 3, pp. 630-641, 2017.   
[5] Cui C, Yan N, Zhang C. An Intelligent Control Strategy for buck DC-DC Converter via Deep Reinforcement Learning. arXiv preprint arXiv:2008.04542. 2020 Aug 11.   
[6] Andalibi M, Hajihosseini M, Gheisarnejad M, Boudjadar J, Khooban MH, Dragicevic T. A New Nonlinear Controller for Multilevel DC/DC Boost Converter. In2020 IEEE 11th International Symposium on Power Electronics for Distributed Generation Systems (PEDG) 2020 (pp. 276- 280). IEEE.   
[7] A. A. A. Radwan and Y. A.-R. I. Mohamed, "Linear active stabilization of converter-dominated DC microgrids," IEEE Transactions on Smart Grid, vol. 3, no. 1, pp. 203-216, 2011.   
[8] Azarm V, Hajihosseini M, Farjah E, Ghanbari T. A suitable controller for load sharing between paralleled inverters of an islanded microgrid. In2017 Iranian Conference on Electrical Engineering (ICEE) 2017 May 2 (pp. 1400-1405). IEEE.   
[9] M. Fliess and C. Join, "Model-free control and intelligent PID controllers: towards a possible trivialization of nonlinear control?" arXiv preprint arXiv:0904.0322, 2009.   
[10] Ziegler, J.G & Nichols, N. B. (1942). "Optimum settings for automatic controllers". Transactions of the ASME. 64: 759–768.   
[11] Verma AK, Singh G. Circuit Averaging for Boost Converter Involving Generation of Pseudo-Random Carrier Modulation via PSIM. Volume 3 Issue 7–July 2014.:23.   
[12] https://towardsdatascience.com   
[13] M. Hajihosseini, M. Andalibi, M. Gheisarnejad, H. Farsizadeh, and M.- H. Khooban, "DC/DC power converter control-based deep machine learning techniques: Real-time implementation," IEEE Transactions on Power Electronics, vol. 35, pp. 9971-9977, 2020.   
[14] R. Rahimi, S. Habibi, M. Ferdowsi and P. Shamsi, "A Two-Phase Interleaved High-Voltage Gain DC-DC Converter with Coupled Inductor and Built-in Transformer for Photovoltaic Applications," IECON 2021 – 47th Annual Conference of the IEEE Industrial Electronics Society, 2021, pp. 1-6, doi: 10.1109/IECON48115.2021.9589100.   
[15] Habibi, S.; Rahimi, R.; Ferdowsi, M.; Shamsi, P. DC Bus Voltage Selection for a Grid-Connected Low-Voltage DC Residential Nanogrid Using Real Data with Modified Load Profiles. Energies 2021, 14, 7001. https://doi.org/10.3390/en14217001   
[16] R. Rahimi, S. Habibi, P. Shamsi and M. Ferdowsi, "A Three-Winding Coupled Inductor-Based Dual-Switch High Step-Up DC-DC Converter for Photovoltaic Systems," in IEEE Journal of Emerging and Selected Topics in Industrial Electronics, doi: 10.1109/JESTIE.2022.3151554.   
[17] P. Zolfi, S. Vahid and A. EL-Refaie, "A Novel Non-Isolated Multi-Port DC-DC Converter for Hybrid Streetcar Application," IECON 2021 – 47th Annual Conference of the IEEE Industrial Electronics Society, 2021, pp. 1-7, doi: 10.1109/IECON48115.2021.9589573.   
[18] H. Niakan, A. P. Sirat and B. Parkhideh, "Current Distribution Monitoring of Paralleled GaN HEMTs," 2020 IEEE Energy Conversion Congress and Exposition (ECCE), 2020, pp. 2865-2870, doi: 10.1109/ECCE44975.2020.9235770.   
[19] S. Vahid and A. EL-Refaie, "A Novel Semi-Isolated Three-Port dc-dc Power Converter with Soft Switching Technique for Hybrid Energy Storage Applications," 2021 22nd IEEE International Conference on Industrial Technology (ICIT), 2021, pp. 278-284, doi: 10.1109/ICIT46573.2021.9453694.   
[20] P. Zolfi, S. Vahid and A. EL-Refaie, "A Novel Three-Port DC-DC Converter for Integration of PV and Storage in Zonal DC Microgrids," 2021 22nd IEEE International Conference on Industrial Technology (ICIT), 2021, pp. 285-291, doi: 10.1109/ICIT46573.2021.9453479.   
[21] M. Andalibi, M. Hajihosseini, S. Teymoori, M. Kargar and M. Gheisarnejad, "A Time-Varying Deep Reinforcement Model Predictive

Control for DC Power Converter Systems," 2021 IEEE 12th International Symposium on Power Electronics for Distributed Generation Systems (PEDG), 2021, pp. 1-6, doi: 10.1109/PEDG51384.2021.9494214.

[22] Najmeh Mashhadi, Abolfazl Zargari Khuzani, Morteza Heidari, Donya Khaledyan, Sam Teymoori, "Applying a new feature fusion method to classify breast lesions," Proc. SPIE 11597, Medical Imaging 2021: Computer-Aided Diagnosis, 1159711 (15 February 2021); https://doi.org/10.1117/12.2582753

[23] Saeed Kargar, Faisal Nawab. Challenges and future directions for Energy, Latency, and Lifetime Improvements in NVMs, 02 April 2022, PREPRINT (Version 1) available at Research Square [https://doi.org/10.21203/rs.3.rs-1507900/v1]
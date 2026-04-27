# Adaptive Control Method of UAV Intelligent Rudder Based on Hybrid Genetic Algorithm

Qi Sunl,Haitao Xu2\*

1.Antai CollegeofEconomics&Management,ShanghaiJiao Tong University,Shanghai2Ooo3o,China E-mail: sunqi19860726@foxmail.com

2.DepartmentofElectrical Engineeringand Computer Science,Cleveland State University,Cleveland,USA E-mail:xhtmay@163.com

Abstract:This paper proposesacontrol strategy basedon fuzzy GAalgorithm forUnmannedAerial Vehicle (UAV)course control.The control process is very complicated becauseof the strong nonlinearity and randomness ofsystem dynamics.Therefore,thispaper applies different control strategies to solve these problems.Different from previous studies,this paper visualizes the effect of UAVcourse control through track changes.Through the proportional model toachieve the designof thecontrol scheme,the trajectory tracking ofUAVis simulated.Then the advantagesand disadvantages ofdifferent schemes areanalyzed.In addition,thefeasibilityofhybrid geneticcontrolalgorithmisverified.Thisresearchexperiment shows that thecombinationofintelligent technologyand conventionalcontrolleris advantageous todeal witha complex system.The traditional control theorysystemisperfect,but itsperformance ispoor.The limitationof traditionalcontroltheory is improvedby technology cooperation GA basedonthe traditionalcontrollergain scheduling control to make adaptive adjustment.

Key Words: hybrid genetic algorithm; UAV;automatic course control; adaptive optimization

# 1INTRODUCTION

The design and optimization of the automatic control system isacomplex problem to be solved in UAV intelligent heading control system. Nonlinear hydrodynamics and external uncertainty disturbance should be considered when UAVcruises.There is a strong coupling between multiple statevariables,which make the mathematical model of UAV intelligent heading control system very complex.The traditional conventional control scheme is usually based on linear analysis model[1].The route planning problem based on waypoint usually adopts the combination of straight line segment and the circular arc.Although this route planning method can make the planned route smoother,it also increases the communication burden and flight control operation burden.At the same time,thiskind ofmethod design ignores the complexity of the system inside and outside.Therefore,first of all,fuzzy logic controller(FLC) isa nonlinear controller.It is feasible to describe the mathematical model of UAV intelligent heading control by nonlinear fuzzy logic system.Secondly,air cruise is in a constantlychanging environment,and if the traditional control method is not robust enough, cruise performance of UAVwill beaffected[2].Finally,research of flight control strategy focuses on the design level of traditional control such as inertial satellite (GPS） navigation system[3]. Combined with the combination of multiple intelligent algorithms[4,5],thedesignofUAVheadingcontrol strategy ismore flexible.

In this paper, the adaptive control algorithm of gain scheduling strategyisused to solve the uncertainty of systembehavior change.Based on genetic algorithm [6],a nonlinear multiple input multiple output (MIMO) system is designed.In this paper,an adaptive control algorithm suitable forany UAV heading control is proposed.With the help of gain scheduling (GS),PID controller and the genetic algorithm(GA), thewhole process(GS-PID-GA) hybrid optimization is carried out for different operating points.

# 2SYSTEM BEHAVIOR DESCRIPTION

Artificial Intelligence technology isvery useful in UAV autopilot and course guidance.It has been proved that the intelligent controlleris very effectivein dealingwith the nonlinearity and uncertainty in UAV applications[7-9]. TrajectorytrackingofUAV system involves thedesign of control lawto make UAVachieve and follow theexpected reference target.

In the study of system behavior, the characteristics of trajectories are selected as scheduling variables,and the genetic algorithm is used to optimize the gain scheduling controller,which makes it possible to optimize the control lawat different operating points.The intelligent controller based on fuzzy logic has beenwidely used in different fields,such as the research of Dong etal.[1O] on UAV control.Aimingatthepath planningproblem ofUAVin complex environment,a fuzzy virtual force method is proposed,and a comprehensive mathematical model of UAV path planning based on virtual force (VF）is established,and the corresponding optimization solution method under given index is given.Hu etal.[11] proposed a fuzzy multi-objective path planning method based on distributed predictive control to solve the problem of cooperative search and tracking ofunknown ground moving targetsby multiple UAVsin the urban environment. Garcia-Aunon etal.[12] realized the control of UAVand made it flyalong thepredetermined trajectory,fuzzy logic to select the parameters of the control law. It is proved that the fuzzy tuning law is not onlya goodand feasible solution, butalso suitable for arbitrary trajectory,which is more universal.The global performance of the first mock exam is better than that of the same method.Compared with the existing research, the design offuzzy rulesin thispaper is more concise,but it is more effective in positioning accuracy.The effect ofUAVcourse control isvisualized through track changes.

$$
M _ { R B ( 3 \times 3 ) } = \left[ \begin{array} { c c c } { { m } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { m } } & { { m x _ { G } } } \\ { { 0 } } & { { m x _ { G } } } & { { I _ { Z } } } \end{array} \right]
$$

$m$ is the mass of the UAV, $m x _ { G }$ isthe $x$ -axis coordinate of the center of gravity,and $I _ { z }$ is the moment of inertia about the $Z$ -axis.

$$
\begin{array} { r } { C _ { R B ( 3 \times 3 ) } ( \nu ) = \left[ \begin{array} { c c c } { 0 } & { 0 } & { - m \big ( x _ { G } r + \nu \big ) } \\ { 0 } & { 0 } & { m u } \\ { m \big ( x _ { G } r + \nu \big ) } & { - m u } & { 0 } \end{array} \right] } \\ { \tau _ { R B ( 3 \times 3 ) } = \left[ X \begin{array} { c c c } { Y } & { N } \end{array} \right] ^ { T } } \end{array}
$$

In conclusion,the mathematical model of UAV isas follows:

# 2.1UAVMODELING

The rigid body motion equation and fluid dynamics equation of UAV are given by the complex differential equation of6 degrees of freedom. Six degrees of freedom referto the six forms of motion in Cartesian rectangular coordinate system,which moves along three axes and rotatesaround three axes,which are called six degrees of freedom[13-15] inFig.1.

![](images/56783d1a9e1ae2ab739c6fcf145d03605aa8b096c91e414749a1649c5066b68a.jpg)  
Fig1.Rotation axis and translation axis of UAV

$$
\begin{array} { r } { \left\{ X = m ( \dot { u } - \nu r - x _ { G } r ^ { 2 } ) \right. \qquad } \\ { \left. Y = m ( \dot { u } - u r + x _ { G } \dot { r } ^ { 2 } ) \right. \qquad } \\ { \left. N = I _ { z } \dot { r } + m x _ { G } ( u r + \dot { \nu } ) \right. } \end{array}
$$

The path vector is expressed as $P _ { d } = [ x _ { d } , y _ { d } , \psi _ { d } ]$ ,which is generated by the speed $u _ { d }$ and $r _ { d }$ controlled by the autopilot.Fig.2isa schematic diagram of the horizontal planeof theUAV,where $\psi _ { d }$ represents the heading angle and $\delta$ represents the position of the rudder.

![](images/56762c0e893473331b6e7edec8a6a335f117cb0bd14c92565a29f70cdbbc9586.jpg)  
Fig.2 UAV's horizontal plane

Themotion equation of UAV asa rigidbody can be obtained by Newton'ssecond law.It isassumed that the UAVis stablein longitudinal and lateral directions,and its amplitude is small,and the dynamic characteristics of roll are ignored.When the UAV cruises at constant surge speed, the linear parameters of steering dynamicsare as follows:

$$
\begin{array} { r } { M \dot { \nu } + C ( \nu ) \nu = \tau } \end{array}
$$

$M$ is the inertia matrix; $C ( \nu )$ is the matrix of Coriolis Force and Centrifugal Force, $\boldsymbol { \nu } = \left[ u , \nu , w , p , q , r \right] ^ { T }$ ，the angularvelocitylinearvectorofrigidbody $\tau = \left[ X , Y , Z , K , M , N \right] ^ { T }$ ， $\tau \in \boldsymbol { R } ^ { 3 \times 3 }$ is the momentum vector, that is,the control vector.Equation(1) can be simplified to Equation (2),where the subscript RB refers to the rigid body.Inertia matrixand Coriolismatrix are the formula(3) and formula (4), respectively.

$$
M _ { R B ( 3 \times 3 ) } \dot { \nu } + C _ { R B ( 3 \times 3 ) } ( \nu ) \nu = \tau _ { R B ( 3 \times 1 ) }
$$

The transfer function of yaw rate $r$ ofUAV is expressed as $G _ { \scriptscriptstyle W } = \frac { r } { \delta } ( s )$ . The transfer function of UAV swing speed is $G _ { \nu } = \frac { \nu } { \delta } ( s ) .$

# 2.2AUTOMATICCOURSECONTROL

In order to analyze the system response under different control strategies,trajectory operations with different shapes,such as circular,zigzag,straight line and special turn,are carried out. The simulation control process is shown in Fig.3．The heading angle $\psi _ { d }$ isgenerated, corresponding to a specific trajectory.The output of the function block is the input signal of the control system. Therefore,the error vector is calculated as the set point signal,and the desired heading angle is obtained.The difference between the expected heading angle and the actual heading angle altitude of UAV is calculated as $e ( t ) = \psi _ { d } \left( t \right) - \psi ( t )$

![](images/d0e6d1a4c899982ae3b405bcaf455a46b85de934991b5a1bb1c20f02c0a300a5.jpg)  
Fig3.Scene diagram of intelligent rudder automatic course control

# 3HYBRIDGENETICALGORITHMDESIGN

The design of hybrid genetic algorithmmakes UAVachieve the desired reference target as much as possible.The solution of the goal depends on the configuration parameters,i.e.chromosome coding,fitness function, selection, crossover or mutation type.The variables to be optimized are three gains of PID controller:proportional gain $K _ { p }$ ,integral gain $K _ { i }$ and derivative gain $K _ { d }$ (Fig.4). The purpose of optimization is to reduce overshoot and enhance the fast response to disturbance.

![](images/85e2b340d6760111ea3c4132d039dbb5463f2de79aa379de226426cc0a5f70ed.jpg)  
Fig 4.Scene diagram of intelligent rudder automatic course control

In order to analyze the system response under different control strategies,the parameter simulation is compared from three perspectives of smooth shape, zigzag shape and specific rotation.

Table1 shows the GS values of three different trajectories,includinga smooth trajectory，sharp turn trajectoryand zigzag trajectory.GS values of the three typical trajectoriesare selected and the PID parametersare optimized by geneticalgorithm.Trajectory type1 provides afast and good response to smooth headingchanges,such as asmooth sinusoidal trajectory.The parameters of type 2 belong to a sharp turn trajectory,and need faster response in asharp turn.Finally,Type3controllerisoptimized for fast Z-shaped trajectory.

The results show thatthe gain scheduling control strategy improves the efficiency of controlactionand provides better trajectory tracking.More importantly,the control structure is simple,so the response speed is fast enough to be applied in real-time applications,and the controller canbe adjusted offline.

Tablel.GS values of different trajectories   

<table><tr><td rowspan=1 colspan=1>Track Type</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>Kd</td></tr><tr><td rowspan=1 colspan=1>Smooth</td><td rowspan=1 colspan=1>4.9988</td><td rowspan=1 colspan=1>3.4687</td><td rowspan=1 colspan=1>4.9953</td></tr></table>

<table><tr><td rowspan=1 colspan=1>A sharpturn</td><td rowspan=1 colspan=1>4.9965</td><td rowspan=1 colspan=1>2.1672</td><td rowspan=1 colspan=1>1.9766</td></tr><tr><td rowspan=1 colspan=1>Z-shaped</td><td rowspan=1 colspan=1>4.9826</td><td rowspan=1 colspan=1>0.0126</td><td rowspan=1 colspan=1>4.8865s</td></tr></table>

# 4FUZZYLOGIC CONTROLLERS

The design of fuzzy logic controller applied to unmanned aerialvehicle is shown in Fig.5.

![](images/2bd9b41b7d1c94bda404df5526847fe176d66d0d9b2e484036c1bbab193d3e6c.jpg)  
Fig 5.Intelligent fuzzy controlprocess

The intelligent fuzzy control design process realizes the rudderangle ofUAVBased on fuzzyPID controller,so that theUAV can follow the expected trajectory.The integral action is given by the poles added to the transfer function of the system. The controller is defined as Mamdani fuzzy system with two inputs and one output.Among them, the inputvariable $e \left( t \right)$ is the error of heading angle of unmanned aerial vehicle,and the difference between the observed headingangle and the real heading angle.The output variable isrudder angle.

# 5SIMULATION EXPERIMENT

The simulation experiment is carried out by Matlab-Simulink. The set cruise speed is $1 5 \mathrm { m / s }$ The response of the proposed controller is compared under different conditions.

Asshowing in Fig.6,a sinusoidal trajectory is used, corresponding to a smooth small angle change.The trajectoryisexecuted byeach controller and the corresponding control signal. It can be seen that there are some ripples inPID control,but the course turning is very small,so the rudder angle changes,and this effect isnot significant for the UAV movement.

![](images/5e0729ffcc5e07099a7d5e7f121fbe0c50f75d274fba33a517e195ed12228210.jpg)  
Fig6.System response angle and time parameters of sinusoidal trajectory

Figure 7 shows the system response when the UAV travels ina straight line until the test turns.The inputsignal isarudderangle,whichvariesfrom $0 ^ { \circ }$ to $2 4 ^ { \circ }$ and maintains the speed of $1 5 \mathrm { m / s }$ .The gain effect of PID is obviously insufficient.For other controllers,it takes about 20 seconds tocompletea turn.In thiscase,theFLC achieves the best performance,because the FLC has the minimum overshoot and the shortest response time.Evenduring the straight-line period,the FLC shows the stationarity of the error and all the control actions are within the feasible range.

Figure 8 shows the system response for a $4 0 ^ { \circ } / 4 0 ^ { \circ }$ Z-maneuver with a cruise speed of $1 5 \mathrm { m / s }$

![](images/6439fcff855cf0b2f9beb63cd1cf219b4615e347ea76b80a7f2d6c5a20fb2e9f.jpg)  
Fig 7.Systemresponse angle and time parameters of linear trajectory $^ +$ $2 4 ^ { \circ }$ turn

![](images/4588fb5e55349d410af6661d07edced3f86577a2050c556b4c97e51d0f74cf7e.jpg)  
Fig8.Response angle and time parameters of zigzag Z-shaped trajectory $4 0 ^ { \circ } \ / 4 0 ^ { \circ }$ system

# 6CONCLUSION

disadvantages of different schemes are analyzed,and the feasibility of hybrid genetic control algorithmis verified.

In this paper,a control strategy based on fuzzyand genetic algorithm is proposed for UAV course control.The control process isvery complicated because of the strong nonlinearity and randomness of the system dynamics. Therefore,this paper proposes and applies different control strategies to solve these problems.Different from previous studies,thispaper visualizes the effect ofUAV course control through track changes. Through the proportional model to achieve the design of the control scheme,the trajectory tracking ofUAVissimulated,theadvantagesand

Aiming at the uncertainty and nonlinearity of the system, afuzzy controller (FLC) is designed,which has faster response to different reference values of rudder angle.More importantly,asanonlinear control, it gives the smoothest control action.Thispaper also implementsagain scheduling PID control strategy based on genetic algorithm (GS-PID-GA).The controller is suitable for the operating conditions ofUAVwith different trajectories.Specifically, different trajectories are used as scheduling variables to forma part of the system operation. Therefore,genetic evolution technology is used to optimize the controller. This method has strongadaptability,and the control parameters can be calculated off-line and applied in real time,so the calculation cost is low.Therefore,the adaptive linear parameter change technique is more efficient.

The research of model and experiment shows that the combination of intelligent technology and conventional controllerisa good method to deal witha complex system. The traditional control theory system isperfect,but its performance ispoor.The limitation of traditional control theoryis improvedby technology cooperation.In this paper, the geneticalgorithmbased onthe traditional controller gain scheduling control to make adaptive adjustment.

# REFERENCES

[1] Zhu G,ChenH,LiA,etal.Fullydiscrete energystable   
scheme foraphase-field moving contact line model with variable   
densities and viscosities[J].Applied Mathematical Modelling,   
2020,83:614-639. [2]Bayrak ZU,KayaU,OksuztepeE.Investigation ofPEMFC   
performance for cruising hybrid powered fixed-wing electric   
UAVin different temperatures[J].International Journal of   
HydrogenEnergy,2020,45(11):7036-7045. [3]LiuY,NoguchiN,LiangL.Developmentofapostioning   
system using UAV-based computer vision for an airboat   
navigation in paddy field[J].Computers and Electronics in   
Agriculture,2019,162:126-133. [4]SunQ,JiangL W,Xu HT.Expectation-maximization   
algorithm of Gaussian mixture model for vehicle-commodity   
matching in logistics supply chain[J].Complexity,2021,Article   
ID9305890,DOI:https://doi.0rg/10.1155/2021/9305890. [5] SunQ,JiangLW,XuHT.ADouble-layer Combination   
Algorithm for Real-time Information Sharing Network Design   
Problem [J].Complexity，2021，ArticleID 4856593,DOI:   
https://doi.0rg/10.1155/2021/4856593. [6]Mousavi S,AfghahF,AshdownJD,etal.Use of A   
Quantum Genetic Algorithm for Coalition Formationin   
Large-scale UAV Networks[J].Ad Hoc Networks,2018.   
https://doi.org/10.1016/j.adhoc.2018.11.008 [7] ChenJ,SunR,Zhu B.Disturbance observer-based control   
forsmall nonlinear UAV systems with transient performance   
constraint[J]．Aerospace Science and Technology,2020,105:   
106028. [8]Maria Eusebia Guerrero-Sanchez,Lozano R,GarciaPC,et   
al.Nonlinear Control Strategies fora UAVCarryingaLoad with   
SwingAttenuation[J].AppliedMathematicalModelling,   
2021.https://doi.org/10.1016/j.apm.2020.09.027 [9]MostafaE,LiFU,ArafaII,etal.AsolutionofUAV   
localization problem using an interacting multiple nonlinear fuzzy   
adaptive $\mathrm { ~ H ~ } \infty$ models filter algorithm[J].Chinese Journal of   
Aeronautics,2019,32(04):212-224. [10] Dong Z,ZhangR,Chen Z, ZhouR.Study on UAVPath   
Planning Approach Based on Fuzzy Virtual Force[J].Chinese   
Journal of Aeronautics,2010(3):341-350. [11]HuC,Zhang Z,YangN,etal.Fuzzymultiobjective   
cooperative surveillance of multipleUAVsbased on distributed   
predictive control for unknown ground moving target in urban   
environment[J]. Aerospace science and technology,2019,84(1):   
329-338. [12] Garcia-AunonP,Santos PenasM,Manuel DLCGJ.   
Parameter selection based on fuzzy logic to improve UAV   
path-following algorithms[J].Journal of Applied Logic,2016,   
24(pt.b):62-75. [13]Sandeepkumar R,Mohan R.Flatness-based model predictive control of six degree of freedom fixed-wing UAV[C]. AIR2019:AdvancesinRobotics 2019.   
[14]LanG,BuY,LiangJ,etal.Actionsynchronizationbetween human and UAV robotic arms for remote operation[C].2016 IEEE International Conference on Mechatronics and Automation. IEEE,2016.   
[15] GryteK,MathisenSH,JohansenTA,etal.Non-linear ModelPredictive Control forLongitudinal andLateral Guidance ofa Small Fixed-Wing UAV inPrecision Deep StallLanding[C]. AIAA SciTech.2016.
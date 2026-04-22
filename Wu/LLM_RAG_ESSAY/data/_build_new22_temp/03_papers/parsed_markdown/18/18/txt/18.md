# PID Gain Scheduling for 3D Trajectory Tracking of a Quadrotor with Rotating and Extendable Arms

Yasser Bouzid Saddam Hocine Derrouaoui Complex Systems ControlandSimulators (CSCS)Laboratory Complex Systems Controland Simulators(CSCs)Laboratory Ecole Militaire Polytechnique EcoleMilitaire Polytechnique Bordj el Bahri 16046,Algeria Bordj el Bahri 16046,Algeria yasseremp@gmail.com derrouaouish @ gmail.com

Mohamed Guiatni Complex Systems Control and Simulators (CSCs) Laboratory EcoleMilitaire Polytechnique Bordj el Bahri 16046,Algeria mohamed.guiatni@gmail.com

Abstract-Quadrotors with rotating and extendable arms,are anew type of transformabledrones,which areappeared more recently.According to the assigned paths or missions,they can adapttheir variable geometriesby folding or extending their armsusing some mechanical mechanisms.These latter are based on motors and servomotors distributed in different ways on the quadrotor prototype.The goal of this manuscript isto design and apply a control strategy based on Gains Scheduling usinga conventional Proportional Integral Derivative (PID) controller,where itsvariable gainsare well determined foreach aerial morphology.This strategytakes into accountthe variable dynamic of the proposed structureand calculates the quadrotor geometric changes.

Index Terms-Rotatingand extendable arms,PID,gain schduling.

# I.INTRODUCTION

During the last years,an increasing number of research laboratories have beenworking on transformable UAVs.These new drones have proven their effectiveness in different missions including mapping,transport, inspection,surveillance, exploration and search and rescue operations.They present manyadvantages such as,high agility and maneuverability, high flight autonomy,flexibilityand transformable mechanical structure [1].

Rotating arm drones,concern the UAVs that have the capabilities to rotate their arms in different ways,either vertically orhorizontally[2],[3],[7]-[12].

In [15],a conventional PID was use to control the attitude ofanew mini UAV. In reference [16],the authors have exploited the same regulator to control a multirotor that can rotate its body in flight.However, the experiment tests have shown that the drone can lose the roll control when its four armsare aligned.To improve the flight autonomy and flyin more crowded environments,Tuna et al.[17] have presented a specific design of a small foldable drone.Bucki et al.[5], have stabilized the attitude of a quadrotor usingaLinear Quadratic Regulator (LQR).Keeping the same context,a new structure ofa foldable drone has been analyzed in research [4].In work[6],a new transformable quadrotor was proposed and controlled.To increase the collision resilience,a miniature foldable UAV has been designed more recently in [7].Only the design and simplified model were presented in this article. A transformable quadrotor that can extend its four arms was designed by Wallace et al.in [13].The proposed structure issupposed symmetrical to facilitate the control strategy. Another quadrotor was stabilized by researchers in work [18] usinga classical PID.To improve the structure conception of the conventional drones,Rizon et al. [19] have designed an adaptive prototype of a quadrotor UAV.However, the dynamic model does not consider the changes of the inertia and CoG when the aerial configuration varies.

Following our previous research works [2] [21],the main contribution of this manuscript is to propose a simple control strategy for a quadrotor with rotating and extendable arms. This strategy is based on Gains Scheduling using a conventional PID controller to determine the adequate gains for each flight configuration.In addition,all the variables parameters related to the geometric structure are calculated instantly in the control loop.

# A.Design Description

The transformable quadrotor combines the designs and advantages of two other transformable quadrotors as shown in Figures1 and 2.We can exploit it as:a foldable drone where it can change only the angles $\alpha _ { i } ( t ) | _ { i = 1 , \ldots , 4 }$ between the arms or as a morphing drone where it can change only the arm lengths $\mathrm { d } _ { i } ( t ) | _ { i = 1 , \dots , 4 }$ and in the third case we can use the two types at the same time.

By changing the angular velocities of the rotors $\Omega _ { i } | _ { i = 1 , \dots , 4 }$ or arms positions,the drone can produce different movements of attitude and translation (see Figure 1).

The different dimensions and parameters of the designed structure are deducted from the Computer Assisted Design (CAD)under the SolidWorks software [21].

![](images/68cbec67dc236285a5a68f14b1ca34bf792d8336029bc5d7d44106a121a56b74.jpg)  
Fig.1． Quadrotor design

# B.Dynamic Modeling

The relation between the moments $\tau ^ { m }$ and external forces $f ^ { m }$ and velocities is presented as:

$$
\begin{array} { r l } { \overbrace { \phantom { \left. \sum _ { 3 \times 3 } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \right. } } ^ { \substack { \left. \ m \Im _ { 3 \times 3 } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \right. } } } & { \phantom { \left. \sum _ { 3 \times 3 } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \right] } \left[ \begin{array} { l } { \dot { A } ^ { m } } \\ { \dot { \varsigma } } \end{array} \right] } \\ & { \phantom { \left. \sum _ { 3 \times 3 } \left( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) \right) \right] } + \left[ \begin{array} { c } { \varsigma \times \mathfrak { m } A ^ { m } } \\ { \varsigma \times \Im ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \varsigma } \end{array} \right] = \left[ \begin{array} { l } { f ^ { m } } \\ { \tau ^ { m } } \end{array} \right] } \end{array}
$$

The design,modeling and mathematical symbols are detailedinreferences [14][21] [20].

# III. CONTROL

Our quadrotor UAV is considered as a series of configurations,where each configuration is defined by its own parameters as: $\mathrm { C o G }$ ,inertia,controllergains $K _ { P j } , K _ { I j } , K _ { D j }$ ， arm angles $\alpha _ { i } ( t )$ and arm lengths $\mathrm { d } _ { i } ( t )$ .These parameters are variables depending on the change in the shape of the flight. Inaddition,our control strategy is based on Gains Scheduling using conventional PID controllers as:

$$
\begin{array} { r l } & { u _ { j } = K _ { P j } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) e _ { j } + K _ { I j } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \int _ { 0 } ^ { t } e _ { j } d t } \\ { } & { } \\ & { + K _ { D j } ( \alpha _ { i } ( t ) , \mathrm { d } _ { i } ( t ) ) \dot { e } _ { j } } \end{array}
$$

![](images/23388e76cfba000b14d2c9b3b2936c62623ae987e9c74d1d490ae4b014918935.jpg)  
Fig.2.Schematic of the studied quadrotor.

where $e _ { j }$ is the tracking error. $K _ { P j } , K _ { I j }$ and $K _ { D j }$ are variable gains:proportional, integral and derivative respectively. $j , i { = } 1 , . . , 4$

![](images/ff0760125d747a2ea7fc22d07decf0b25373a2fa48e8bcf765dbe195eae83985.jpg)  
Fig.3．Control architecture.

To assign the adequate controller gains for each shape,we have exploited an adaptation switch mechanism as shown in Figure 3.This mechanism works when it receives $\mathrm { C o G }$ ,inertia, angles $\alpha _ { i } ( t )$ and lengths $\mathrm { d } _ { i } ( t )$ of the desired morphology to switch towards the appropriate gains.

The rotation of the servomotors attched to the main body causesa variation of the arms byangles $\alpha _ { i }$ ,while the rotation of the servomotors atached to the primary arms by angles $\gamma _ { i }$ generates an extension of the secondary arms by distances $d _ { i }$ These changes are sent to the adaptation mechanism block and to others blocks (see Figure 3).

# IV.SIMULATIONRESULTS

In this scenario,the quadrotor UAV goes through five waypoints (see Figure 4),and at each point it changes its morphology.

![](images/4724231a9f5fae8896872c11e8d5c8a6c0f49d1b26dd39f711254bfaa2358126.jpg)  
Fig.4.Evolution of 3D trajectory and $\psi$ angle.

![](images/5fb935bab08faf81cf9fd73691e3ba7918b2b4db721b115b81e66f01ea472bed.jpg)  
Fig.5.Evolution of errors.

# A.Analysis and interpretation of results

Based on Figure 4,we can note that the evolution curves follow the reference trajectories with some overshoots,which isobserved in Figure 5.Furthermore,the altitude $z$ follows the desired value $z _ { d }$ with a small overshoot of $0 . 3 m$ atthe start. It starts from $z = 0$ up to $2 m$ (see Figure 4),where its control signal $u _ { 1 }$ is at its maximum in the beginning(see Figure 6).

![](images/add2c003d5d1236a3c936d8028e1df57948d181c0b559bce903c3fbeaf6b4847.jpg)  
Fig. 6.Evolution of control signals.

The change of $u _ { 2 }$ and $u _ { 3 }$ is due to the change of the shape during flight and the trajectories $y _ { d }$ and $x _ { d }$ .For theyaw angle $\psi$ ,there isa small variation in the response of the system as displayed inFigure 4.Thisis illustrated by the slow value of the error in Figure 5and by the very low values of the $u _ { 4 }$ control in Figure 6.

The simulations carried out have shown that,the control strategy has given acceptable results against the variations of the aerial morphology of the transformable quadrotor.

# V. CONCLUSION

In this manuscript,we have introduced a control strategy based on Gains Scheduling using a classc PID.This strategy has been applied to a new transformable drone,which changes its aerial morphology.Furthermore,all variable parameters were calculated instantly in the control loop.From the obtained results，we can conclude that，the proposed control strategy hasachieved its objective.

# REFERENCES

[1]S.H. Derrouaoui,Y.Bouzid,M. Guiatni,and I. Dib,“A comprehensive review on reconfigurable drones:Classification,characteristics,design and control technologies,” Unmanned Systems,pp.1-27,2021.   
[2] S.H.Derrouaoui,Y.Bouzid,M.Guiatni,H. Kada,I.Dib,and N. Moudjari,“Backstepping controller applied toa foldable quadrotor for 3d trajectory tracking,”in Proc.17th Int.Conf.Informatics in Control, Automation and Robotics,vol.1,2020,pp.537-544.   
[3]S.H.Derrouaoui,Y.Bouzid,M.Guiatni,I.Dib and N.Moudjari, “Design and modeling of unconventional quadrotors,”in 2O20 28th MediterraneanConf.Controlandutomation(ED)(EEE,2), 721-726.   
[4]Y.Bai and S.Gururajan,‘Evaluation of a baseline controller for autonomous“figure-8”flightsofamorphinggeometryquadcopter: Flight performance,Drones,vol.3,no.3,p.70,2019.   
[5]N.BuckiandM.W.Mueller,“Designandcontrol ofapassively morphingquadcopter”in2019 International ConferenceonRobotics and Automation (ICRA).IEEE,2019,pp.9116-9122.   
[6]D.Pastor,J.Izraelevitz,P.Nadan,A.Bouman,J.Burdick,and B. Kennedy,“Designof a balistically-launched foldablemultirotor,”in 2019IEEE/RSJ International Conference on Intelligent Robotsand Systems (IROS),2019,pp.5212-5218.   
[7]L.Dilaveroglu and O.Ozcan,“Minicore:Aminiature,foldable,collision resilient quadcopter,in 2O20 3rd IEEE International ConferenceonSoft Robotics(Roboft).IEEE,220,p.176181   
[8]H.Hedayati,R.Suzukil，D.Leithinger,and D.Szafir,“Pufferbot: Actuated expandable structuresforaerial robots,”in 2O2O IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). IEEE,2020.   
[9]H.Ma,B.Song,Y.Pei,and Z.Chen,“Efficiency change of control surface ofabiomimetic wing morphinguavIEEE Access,vol.8,pp 45627-45640,2020.   
[10]S.H.Derrouaoui,Y.Bouzid,M.Guiatni,“Towardsanew design with genericmodelingand adaptivecontrol of a transformable quadrotor,” The Aeronautical Journal,pp.1-31,2021.   
[11]L.Y.Matloff,“Birdsofafeather:Designing feathered morphing wings forsoft aerial robots,Ph.D.dissertation,StanfordUniversity,2020.   
[12]L.M.Sanchez-Rivera,R.Lozano,andA.Arias-Montano,“Transition flightdynamicsofa dual tilt-winguav\*,”in202OInternationalConference on Unmanned Aircraft Systems (ICUAS),2020,pp.862-866.   
[13]D.A.Walace,“Dynamicsand controlofaquadrotorwithactive geometric morphing,”Ph.D.dissertation,Washington University,2016.   
[14]S.H.Derrouaoui,Y.Bouzid,M.Guiatni,“PSO Based Optimal Gain Scheduling BacksteppingFlight Controller Design for a Transformable Quadrotor”Journal of Intelligent&Robotic Systems,vol.102,no.3, pp.1-25,2021.   
[15]A.Desbiez,F.Expert,M.Boyron,J.Diperi,S.Violet,andF.Ruffier, “X-morf:A crash-separable quadrotor thatmorfsitsx-geometryin flight,”in 2O17Workshop on Research,Educationand Development of Unmanned Aerial Systems (RED-UAS).IEEE,2017,pp.222-227.   
[16]V.ReeAyecs basedapproach,softrobotics,vol.5,no.5,pp.541-553,2018.   
[17]T.Tuna,S.E.Ovur,E.Gokbel,andT.Kumbasar,“Folly:A selffoldable andself deployable autonomousquadcopter,”in 2018 6th International Conference on Control Engineering and Information Technology (CEIT).IEEE,2018,pp.1-6.   
[18]Y.Kamil,D.Hazry,K.Wan,Z.M.Razlan,andS.AB,“Designanew model ofunmanned aerial vehicle quadrotor usingthevariationin the length of thearm,”in The 2Ol7 International ConferenceonArtificial LifeandRobotics(ICAROB2017)，2017,pp.723-726.   
[19]M.Rizon,C.Ang,M.I.Solihin,Z.M.Razlan,H.Desa,S.A.Bakar, W.Khairunizam,andZ.Ibrahim,“Effects ofvariablearm length onuav control systems,Journal of Robotics,Networkingand Artificial Life, vol.7,no.2,pp.91-97,2020.   
[20]S.H. Derrouaoui,Y.Bouzid,M.Guiatni,“NonlinearRobust Control of aNewReconfigurable UnmannedAerial Vehicle,”Journal of Robotics, vol.10,no.2,pp.76,01.   
[21]S.H. Derrouaoui,M.Guiatni,Y.Bouzid,I.Dib,and N.Moudjari, “Dynamic modelingofa transformablequadrotor,in 2O20International Conference on UnmannedAircraft Systems(ICUAS).IEEE,2020,pp 1711710
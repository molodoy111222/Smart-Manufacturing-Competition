# Cascaded Steering Control Paradigm for the Lateral Automation of Heavy Commercial Vehicles

Tao $\mathrm { { X u } } ^ { \mathbb { P } }$ , Yulong $\operatorname { L i u } ^ { \mathbb { \oplus } }$ , Xuanhao $\mathrm { C a o } ^ { \mathbb { P } }$ , and Xuewu Ji

Abstract— The nonlinearity and complexity of the lateral dynamics of heavy commercial vehicles (HCVs) and their steering subsystems usually pose considerable challenges in realizing automatic lateral control for HCVs. In this article, a novel cascade control paradigm is presented for the automatic lateral guidance control of HCVs, which is equipped with an electrohydraulic coupling power steering (EHCPS) system. The objective is to propose a control framework for the satisfactory trajectory tracking performance of HCVs. This control framework consists of an outer vehicle chassis dynamics controller and an inner steering controller, which are implemented to mitigate the issues associated with the trajectory tracking process due to the intrinsic parameter-varying nonlinearity of the vehicle lateral dynamics model and the steering tracking process caused by the complex mapping relationship between the steering wheel angle input and front wheel angle output, respectively. Using the linear parameter-varying (LPV) technique as a general framework, an outer loop controller is designed to produce the desired front wheel angle, which features a gain scheduling mechanism to cope with the time-varying longitudinal velocity. Based on the analysis of the simplified physical model of the EHCPS system, a feedforward set-point scheduling inner loop controller with sliding-mode observer (SMO) is proposed to ensure good tracking performance of the front wheel angle for the steering subsystem. Through experimentation, conducted on the hardware-in-theloop (HIL) test platform for HCV automatic lateral control, the feasibility and effectiveness of the proposed cascade steering control paradigm are demonstrated.

Index Terms— Automated heavy commercial vehicle (HCV), hardware-in-the-loop (HIL) implementation, lateral control, steering actuator control.

# NOMENCLATURE

Notation Definition   
A p Side area of the piston.   
$b _ { s }$ Suspension damping.   
$C _ { f }$ and $C _ { r }$ Cornering stiffness of the front and rear axle. $e _ { y }$ Lateral error with respect to the reference trajectory.

Manuscript received June 26, 2021; revised September 6, 2021 and November 6, 2021; accepted December 1, 2021. Date of publication December 8, 2021; date of current version April 20, 2022. This work was supported in part by the National Natural Science Foundation of China under Grant 51975311 and in part by the Key Laboratory of Transportation Industry of Automotive Transportation Safety Enhancement Technology, Chang’an University, under Grant 300102220501. (Corresponding authors: Yulong Liu; Xuewu Ji.)

Tao Xu, Yulong Liu, and Xuewu Ji are with the State Key Laboratory of Automotive Safety and Energy, Tsinghua University, Beijing 100084, China (e-mail: ustb_xt $@$ 163.com; liuyl16 $@$ mails.tsinghua.edu.cn; jixw $@$ mail.tsinghua.edu.cn). Xuanhao Cao is with the Department of Control Science and Engineering, Jilin University, Changchun 130022, China (e-mail: caoxh $1 9 @$ mails.jlu.edu.cn).

$e _ { y L }$ Lateral offset from the centerline of lookahead point.   
$e _ { \psi }$ Yaw angle error with respect to the reference trajectory.   
$F _ { y f }$ Front lateral tire force.   
$F _ { y r }$ Rear lateral tire force.   
$f _ { v r }$ Equivalent damping coefficient between the screw and sector gear.   
$f _ { f r }$ Nonlinear friction existing in the power steering unit.   
$f _ { v s }$ and $f _ { s f }$ Damping coefficient and column friction of steering actuator assembly.   
$I _ { x x }$ Moments of the inertia of roll.   
$I _ { x z }$ Moments of the inertia of yaw-roll.   
$I _ { z z }$ Moments of the inertia of yaw.   
$i _ { g s }$ Drive ratio of the wheel train system.   
$i _ { s g }$ Reduction ratio between the screw and sector gear.   
$J _ { r }$ Equivalent inertia between the screw and sector gear.   
$J _ { s }$ Equivalent inertia of steering actuator assembly.   
$k _ { s }$ Stiffness of suspension.   
$k _ { t }$ Stiffness of TB2.   
$k _ { u s }$ Stiffness of unsprung mass.   
$L _ { c }$ Length of the cylinder.   
$L _ { p }$ Lookahead distance of the vision system.   
$m$ Vehicle mass.   
$m _ { s }$ Mass of the sprung.   
$m _ { u }$ Mass of the unsprung mass.   
$P _ { L }$ and $P _ { R }$ Pressures in the left and right chambers of the hydraulic system.   
$Q _ { l e }$ Leakage flow through the piston–cylinder interface.   
Rsg Radius of the sector gear.   
$T _ { p }$ Steering resistance moment.   
CAN Controller area network.   
DLC Double lane change.   
EHCPS Electrohydraulic coupling power steering.   
HIL Hardware-in-the-loop.   
HPS Hydraulic power steering.   
HCVs Heavy commercial vehicles.   
IAE Integral of the absolute-value of error.   
$T _ { s a }$ Tire self-aligning moment.   
$u _ { v }$ Front wheel angle.   
$\upsilon _ { y }$ Vehicle lateral velocity.   
$\upsilon _ { x }$ Vehicle longitudinal speed. Wε Road disturbance model.   
$W _ { u }$ Steering control input.   
WeyL Performance weights on the lateral error.   
WeyL Performance weights on the lateral error.   
Weψ Performance weights on the yaw angle error.   
$a _ { y }$ Vehicle lateral acceleration.   
$\beta _ { B }$ Bulk modulus.   
$\delta _ { f } ^ { d }$ Desired front wheel angle.   
$\delta _ { f } ^ { r }$ Real front wheel angle.   
$\delta _ { f }$ Front wheel angle.   
$\theta _ { s } ^ { d }$ Desired steering wheel angle.   
$\theta _ { g }$ Sector gear angle.   
$\theta _ { s }$ Real steering wheel angle.   
$\varepsilon _ { d }$ Angular velocity of road coordinate system.   
$\rho _ { r }$ Road curvature.   
$\rho _ { 1 } , . . . , . \nonumber$ Gains of SMO.   
$\tau _ { s }$ Motor torque input.   
$\tau _ { t }$ Coupled torsion torque generated by TB2.   
$\tau _ { p }$ Reaction torque applied to the sector gear.   
$\phi$ Vehicle roll angle.   
$\phi _ { . } u$ Unsprung mass roll angle.   
$\psi$ Vehicle yaw rate.Vehicle roll rate.   
$\dot { \phi }$ ωχ External disturbance.   
$\Delta P$ Different pressure of the cylinder chamber.   
˜. State estimation error.   
State estimation value.   
ITAE Integral of the time-multiplied absolute-valu of error.   
LPV Linear parameter-varying.   
LTI Linear time-invariant.   
LMI Linear matrix inequality.   
MPC Model predictive control.   
SMO Sliding-mode observer.   
TB2 Torsion bar 2.

# I. INTRODUCTION

F OR the past three decades, significant research aboutautomated driving technology has been conducted by both academia and industry [1], [2]. In comparison to passenger cars, the advantages of automated driving, such as enhanced safety and reduced operational costs, are apparent for HCVs [3], [4]. Furthermore, HCVs generally run in nonpublic areas, which makes automated driving easier to operate and test [5]. Therefore, although research on the automated driving of HCVs commenced after that on passenger cars [6], it is believed that HCVs may become fully automated prior to passenger cars. A key aspect of a successfully automated HCV system is its advanced vehicle control technology, which includes longitudinal and lateral automatic controls. This article proposes an automatic lateral control design for HCV automated driving.

The active application of the desired steering action is the premise for HCV lateral automation. Furthermore, for modern intelligent HCVs, a common solution for autonomous steering is to integrate an electromechanical actuator into their conventional HPS system to construct an EHCPS system [7], which is shown in Fig. 1. The dynamics of such a steering subsystem are nonlinear and complex; in addition, the lateral dynamics of the vehicle chassis are also nonlinear and complex [8]. Therefore, the design of a lateral controller for automated HCVs, equipped with an EHCPS subsystem, is important research in this field.

![](images/8a5c9a41dc264fe37c845e8a377533f85f59ee4b2e80cca62ae2a3fe55bf42b2.jpg)  
Fig. 1. EHCPS system [9].

Generally, the development of a vehicle automatic lateral control strategy aims to reach the best tradeoff between the following control objectives: trajectory tracking performance (how centered the vehicle is in the lane), robustness against vehicle parameters and the environment, steering actuator action (bandwidth issue), and ride comfort (smooth lateral motion) [10]–[15]. The challenges affecting HCV lateral automation mainly lie in these aspects: 1) inherent nonlinearities in the vehicle lateral dynamic model, such as vehicle longitudinal velocity (when it is considered as an independent state of the model); 2) uncertainties in vehicle model parameters and external disturbances, such as tires’ timevarying cornering stiffness and crosswind [16]; and 3) the nonlinearity and complexity of the dynamics of the active steering subsystem.

Several studies have documented the different control techniques for addressing the abovementioned issues in the design of HCV lateral controllers. In recent years, some nonlinear control strategies capable of handling the nonlinearities of the vehicle lateral dynamic model have been proposed, such as adaptive robust control [17], sliding mode control [18], and nonlinear MPC [19], [20]. The multivariable backstepping technique [21], model reference adaptive control [22], adaptive control of thought-rational [23], and the fuzzy-PID control methods [24] are also developed for the lateral stability control of HCVs. By describing system uncertain dynamics (such as the nonlinear cornering stiffness characteristics of the tire model) as bounded by a known function, an HCV automatic steering controller based on the Lyapunov stability theory is proposed to regulate the path tracking error to zero [17]. In a previous study [20], a decentralized MPC control scheme was used to drive the tractor–trailer system along the desired trajectory, ensuring high control accuracy and robustness against neglected subsystem interactions and environmental disturbances. However, it is difficult to explicitly incorporate the steering smoothness and ride comfort criteria in the design of these nonlinear control strategies. Furthermore, typical nonlinear strategies usually take the form of state feedback, which hinders implementation if the required accuracy of all states cannot be guaranteed [25].

To reach a tradeoff between the tracking performance, ride comfort, and the smoothness of the steering input in the frequency domain, various linear controllers have been proposed to realize the automatic steering control of HCVs [25]–[28]. Furthermore, to reach a tradeoff between the path tracking accuracy and steering control smoothness, both $H _ { \infty }$ optimization-based linear controllers and linear gain scheduling controllers have been proposed in a previous study [26]. In a recent paper [27], based on the $\mu$ -synthesis control theory, a linear robust $H _ { \infty }$ output feedback control scheme is designed for a tractor–trailer vehicle’s lateral automation. The main advantage of using linear control strategies is that the lateral dynamics of HCVs are close to linear during normal highway operation [14]. However, these controllers are synthesized on the assumption that the vehicle velocity is fixed, irrespective of the fact that the vehicle lateral dynamics are strongly dependent on vehicle velocity [29], [30]. It is known that the position response of the vehicle to the steering input varies significantly with the longitudinal driving velocity of HCVs, which changes within a wide range [14]. The vehicle lateral dynamics are strongly dependent on the time-varying velocity no matter for the passenger cars or HCVs [30]–[32]. The studies for the vehicle with constant longitudinal driving velocity have a limited application perspective.

The aforementioned literature review reveals that most research on HCV lateral automation has focused solely on the lateral dynamics’ control of the vehicle chassis. In other words, the behavior of steering subsystem dynamics has largely been neglected when designing vehicle lateral controllers. However, the steering subsystem is a critical component when implementing HCV lateral automation [33], [34]. Generally, the front wheel angle is regarded to be a direct factor affecting vehicle lateral dynamics. The actual control input, however, is the command signal to the steering actuator/motor of the steering subsystem, which is generated by the vehicle lateral controller. Therefore, the dynamic behavior of the steering subsystem must be accounted for, along with the lateral dynamics of the vehicle chassis, when designing an HCV lateral control system.

To further understand the issues affecting HCV automatic lateral control illustrated above, a cascade steering control framework is discussed in this article. Three contributions are made as follows.

1) The cascade steering control framework comprising an inner steering controller and an outer vehicle chassis dynamics controller is proposed to deal with the difficulty of the unified steering controller design for HCVs with EHCPS system due to its significant nonlinearity and complexity.

2) In the outer vehicle chassis dynamics controller, the LPV control technique is developed to cope with the timevarying longitudinal velocity and minimizes the influences of the external disturbance on the vehicle lateral control and trajectory tracking the performance of HCVs.

3) In the inner steering controller, the feedforward set-point scheduling control scheme with SMO is proposed to realize the good tracking performance of front wheel angle in the

![](images/95519ad44a1674312fcd0410abb98025b7a207454f9c53ef1c4adefd40e9dd80.jpg)  
Fig. 2. 5-DoF HCV chassis dynamics model.

EHCPS system for the further trajectory tracking performance improvements of HCVs.

Finally, HIL implementation is carried out to validate the effectiveness of the cascade steering control paradigm for HCV lateral automation.

The rest of this article is organized as follows. The HCV lateral dynamics model and the simplified physical model of the EHCPS system are established in Section II. In Section III, a cascade steering control framework consisting of an outer LPV control scheme and an inner feedforward set-point scheduling control scheme is presented. The HIL implementation results for the proposed control paradigm are given in Section IV. Finally, conclusions are drawn in Section V.

# II. VEHICLE LATERAL DYNAMICS AND STEERING SUBSYSTEM MODEL

In Section II-A1, a trajectory tracking control model for HCVs is presented as a preparation for the following outer loop LPV controller synthesis. Next, a simplified physical model of the steering subsystem is derived to analyze the control characteristics of the EHCPS system.

# A. HCV Trajectory Tracking Control Model

To facilitate the design of the outer loop controller, a fivedegree-of-freedom (5-DoF) HCV dynamics is modeled first. As shown in Fig. 2, by considering the longitudinal velocity as a nonnegative system parameter instead of a system state, and by assuming a small front wheel angle in this model, the LPV model of vehicle chassis dynamics considered in this article can be given as

$$
\begin{array} { c } { { \displaystyle \frac { d } { d t } x _ { \upsilon } = \big [ H ^ { - 1 } J \big ] x _ { \upsilon } + \big [ H ^ { - 1 } F \big ] u _ { \upsilon } } } \\ { { y _ { \upsilon } = \left[ \begin{array} { l l l l l } { { 0 } } & { { 1 } } & { { 0 } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { 0 } } & { { 0 } } & { { 1 } } & { { 0 } } \end{array} \right] x _ { \upsilon } } } \end{array}
$$

where $x _ { v }$ and $y _ { v }$ are the system states and measurement outputs, respectively. As depicted in Fig. 2, the states of the vehicle chassis model are vehicle lateral velocity $( v _ { y } )$ , vehicle yaw rate $( \dot { \psi } )$ , body roll angle $( \phi )$ , body roll rate $( \dot { \phi } )$ , unsprung mass roll angle $( \phi _ { u } )$ , and the input to the system is front wheel angle $\left( \boldsymbol { u } _ { \boldsymbol { v } } \right)$ . The measurement outputs of this system are the vehicle yaw rate and body roll rate, as given in a previous study [35]. These measurement outputs can be obtained as part of the standard sensors, which are already used in vehicle dynamic control systems. Matrices $H \in \mathbb { R } ^ { 5 \times 5 }$ and $J \in \mathbb { R } ^ { 5 \times 5 }$ and vector $F \in \mathbb { R } ^ { 5 }$ are given as follows:

![](images/5707599b8615235453778a137f747924c39d119c9e915bf4ee72037749cf884d.jpg)  
Fig. 3. Lateral position and yaw angle error between the vehicle and the road.

$$
\begin{array} { r l } &  H = [ \begin{array} { c c c c c } { \boldsymbol { \mathfrak { a } } } & { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \mathfrak { a } } , \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \mathfrak { q } } } \\ { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \bar { q } } } & { - \boldsymbol { \mathfrak { p } } _ { L } } & { \boldsymbol { \mathfrak { q } } } \\ { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \hat { q } } } & { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \hat { q } } } & { \boldsymbol { \mathfrak { q } } } \\ { - \boldsymbol { \mathfrak { a } } \boldsymbol { \hat { \textbf { \delta } } } } & { - \boldsymbol { \mathfrak { a } } _ { L } \cdot \boldsymbol { \mathfrak { a } } } & { \boldsymbol { \hat { q } } } & { \boldsymbol { \mathcal { I } } _ { L } \cdot ( \mathbf { 1 } - \mathbf { a } _ { L } \boldsymbol { \hat { \textbf { \delta } } } \boldsymbol { \mathfrak { q } } , \mathbf { \hat { \xi } } - \boldsymbol { \hat { b } } _ { L } ) } \\ { - \boldsymbol { \mathfrak { a } } _ { R } \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \mathfrak { q } } } & { \boldsymbol { \bar { \textbf { \delta } } } } & { - \boldsymbol { \hat { b } } _ { L } } \\ { \boldsymbol { \mathcal { I } } _ { R } } & { \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \mathfrak { \textbf { \delta } } } } & { \boldsymbol { \mathfrak { \textbf { \delta } } } } \\ { \boldsymbol { \mathcal { I } } _ { 0 } } & { \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \hat { \textbf { \delta } } } } & { \boldsymbol { \mathfrak { \textbf { \otimes } } } } & { \boldsymbol { \mathfrak { \hat { q } } } } \\  [ \begin{array} { c c c c c }  \mathbf { \hat { F } } _  \end{array} \end{array} \end{array}
$$

where the geometric parameters, such as $l _ { f } , l _ { r } , r , h$ , and $h _ { u }$ , associated with the HCV model are illustrated in Fig. 2.

For trajectory tracking control, equations that can capture the evolution of trajectory tracking error due to the vehicle motion and changes in road trajectory should be derived. As shown in Fig. 3, the lateral offset from the centerline of lookahead point $e _ { \mathrm { y L } }$ and the yaw angle error with respect to the road $e _ { \psi }$ are considered in this article. The derivation of these two trajectory tracking control errors can be represented as

$$
\begin{array} { r l } & { { \dot { e } } _ { \mathrm { y L } } = { \dot { e } } _ { y } + L _ { p } \big ( { \dot { \psi } } - { \dot { \varepsilon } } _ { d } \big ) = \upsilon _ { y } + \upsilon _ { x } e _ { \psi } + L _ { p } { \dot { \psi } } - L _ { p } { \dot { \varepsilon } } _ { d } } \\ & { { \dot { e } } _ { \psi } = { \dot { \psi } } - { \dot { \varepsilon } } _ { d } } \end{array}
$$

where $\dot { \varepsilon } _ { d } = \upsilon _ { x } \rho _ { r }$ is the angular velocity of the road coordinate system. In this study, the desired angular velocity of the road is treated as an external disturbance [25].

Combining trajectory tracking error dynamics [see (3)] with vehicle chassis dynamics [see (1)], the trajectory tracking control model of HCV can be obtained as

$$
\begin{array} { r } { \dot { \chi } = A _ { \chi } \chi + B _ { 1 \chi } u _ { \chi } + B _ { 2 \chi } w _ { \chi } } \\ { y _ { \chi } = C _ { \chi } \chi } \end{array}
$$

![](images/402066e041bbb3f7c5ab11fc34105bb2948c913d46db6f9e04c4dd15311ffc27.jpg)  
Fig. 4. Schematic of the EHCPS system.

where

$$
\begin{array} { r l } & { \boldsymbol A _ { \chi } = [ \begin{array} { c c c } { \boldsymbol H ^ { - 1 } { \boldsymbol J } } & { 0 } & { 0 } \\ { \sigma _ { 1 } } & { 0 } & { \upsilon _ { x } } \\ { \sigma _ { 2 } } & { 0 } & { 0 } \end{array} ] , \quad \boldsymbol B _ { 1 \chi } = [ \begin{array} { c } { \boldsymbol H ^ { - 1 } { \boldsymbol F } } \\ { 0 } \\ { 0 } \end{array} ] } \\ & { \boldsymbol B _ { 2 \chi } = [ \begin{array} { c } { 0 _ { 5 \times 1 } } \\ { - { \boldsymbol L } _ { p } } \\ { - 1 } \end{array} ] , \quad \boldsymbol C _ { \chi } = [ \begin{array} { c c c c c c c } { 0 } & { 1 } & { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 1 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { 0 } & { 1 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { 0 } & { 0 } & { 1 } \end{array} ] } \\ & { \boldsymbol \chi = [ \begin{array} { c c c c c c } { \boldsymbol x _ { \upsilon } ^ { T } } & { e _ { \mathrm { y L } } } & { e _ { \boldsymbol \psi } \} ^ { T } , } & { \boldsymbol y _ { \chi } = [ \begin{array} { c c c c c c } { \boldsymbol y _ { \upsilon } ^ { T } } & { e _ { \mathrm { y L } } } & { e _ { \boldsymbol y } } & { e _ { \boldsymbol y } } & { \boldsymbol J } \\ { 1 } & { \boldsymbol L _ { p } } & { 0 } & { 0 } & { 0 } \end{array} ] , \quad \sigma _ { 2 } = [ 0 } & { 1 } & { 0 } & { 0 } \end{array} ] } \end{array}
$$

with control input $u _ { \chi } = \delta _ { f }$ and external disturbance $w _ { \chi } = \dot { \varepsilon } _ { d }$ . Note that the matrix $A _ { \chi }$ depends on velocity ${ \boldsymbol { v } } _ { x }$ , making this control model an LPV.

Remark 1: Considering the fact that longitudinal velocity significantly affects HCV lateral dynamics, the variations in longitudinal velocity should be considered when modeling vehicle chassis dynamics. One method to do this involves establishing a coupled longitudinal and lateral model by regarding the longitudinal velocity as a state. Another approach is to decouple the lateral and longitudinal dynamics by assuming longitudinal velocity as a parameter affecting the lateral dynamics. The latter approach is adopted in this study.

# B. Steering Subsystem Model

In this section, to analyze the structure and control characteristics of the steering subsystem, a physical model of the EHCPS system is established. Fig. 4 shows a schematic of the EHCPS system, which shows that the steering subsystem has two main components: the steering actuator assembly and the HPS unit.

Remark 2: The EHCPS steering subsystem should support two driving modes, namely, human driving and automated driving. In the human driving mode, to detect the hand torque on the steering wheel applied by a human driver, a torsion bar (denoted as torsion bar 1 in Fig. 4) is required to connect the steering column and reduction gear, which makes the steering column and reduction gear become two independent rigid bodies, as shown in Fig. 4. However, in the automated driving mode considered in this article, the steering column and reduction gear can be combined into one rigid body.

As shown in Fig. 4, the steering actuator assembly comprises the steering wheel, steering column, reduction gear, and a power motor driving the steering wheel. TB2 in Fig. 4 is a component of the HPS unit: it connects the steering actuator assembly to the screw of the HPS unit and operates the servovalve (rotary distributor) of the hydraulic circuit. In this way, the oil flow to one chamber is restricted, and the flow path to the other chamber is opened. This results in a pressure difference across the piston. Furthermore, the rotation motion of the screw is converted into the translation motion of the piston in the cylinder. The piston has teeth at the bottom to actuate the sector gear, which is the output of the power steering unit. The total torque transmitted to the sector gear, thus, comprises the HPS torque in addition to the torque produced by TB2. The resulting sector gear torque is used to resist the reaction force generated by the steering resistance moment. As shown in Fig. 4, the interface between the power steering unit and the front wheel is the wheel train subsystem, which usually consists of a pitman arm, drag link, wheel level, and so on. In our study, we ignore the dynamics of the wheel train subsystem and regard the kinematics of the wheel train as a linear proportional system. Therefore, the relationship between sector gear angle $\theta _ { g }$ and front wheel angle $\delta _ { f }$ can be described as

$$
\theta _ { g } = i _ { \mathrm { g s } } \delta _ { f } .
$$

The physical models associated with each of these parts are given as follows.

1) The equation of motion for the steering actuator assembly is given by

$$
J _ { s } \ddot { \theta } _ { s } + f _ { \mathrm { v s } } \dot { \theta } _ { s } + f _ { \mathrm { s f } } + \tau _ { t } = \tau _ { s } .
$$

The TB2 torque is given by

$$
\tau _ { t } = k _ { t } a _ { t } .
$$

The TB2 angle $\alpha _ { t }$ is defined as

$$
\begin{array} { r } { \alpha _ { t } = \theta _ { s } - i _ { \mathrm { s g } } \theta _ { g } = \theta _ { s } - i _ { \mathrm { s g } } i _ { \mathrm { g s } } \delta _ { f } . } \end{array}
$$

It should be noted that the deformation angle of TB2 is generally limited to a specific value determined by the mechanical position limiter.

2) The dynamics of the HPS unit can be described as

$$
J _ { r } { \ddot { \theta } } _ { g } + f _ { \mathrm { v r } } { \dot { \theta } } _ { g } + f _ { \mathrm { f r } } = i _ { \mathrm { s g } } \tau _ { t } + F _ { \mathrm { h p s } } R _ { \mathrm { s g } } - \tau _ { p }
$$

where $F _ { \mathrm { h p s } }$ is the assisting force generated by the pressure difference $\Delta p$ in the chambers on the two sides of the piston

$$
F _ { \mathrm { h p s } } = A _ { p } \Delta p = A _ { p } ( P _ { L } - P _ { R } ) .
$$

As shown in Fig. 4, the hydraulic circuit of the power steering unit consists of a symmetric Wheatstone bridge that is fed by a fixed displacement pump. Based on the mass

conservation principle, and supposing that the servovalve is symmetrical, the pressure derivatives for each chamber can be given as

$$
\begin{array} { r l } & { \frac { d p _ { L } } { d t } = \frac { \beta _ { B } } { A _ { p } \left( \frac { L _ { c } } { 2 } + R _ { \mathrm { s g } } \theta _ { g } \right) } \big ( Q _ { \mathrm { i n } } - Q _ { \mathrm { l e } } - A _ { p } R _ { \mathrm { s g } } \dot { \theta } _ { g } \big ) } \\ & { \frac { d p _ { R } } { d t } = \frac { \beta _ { B } } { A _ { p } \left( \frac { L _ { c } } { 2 } - R _ { \mathrm { s g } } \theta _ { g } \right) } \big ( - Q _ { \mathrm { i n } } + Q _ { \mathrm { l e } } + A _ { p } R _ { \mathrm { s g } } \dot { \theta } _ { g } \big ) . } \end{array}
$$

With the assumption of laminar flow, $Q _ { \mathrm { l e } }$ can be written as a linear function of the differential pressure $\Delta p$ of the cylinder chamber, i.e., $Q _ { \mathrm { l e } } ~ = ~ K _ { \mathrm { l e } } \Delta p$ . Upon deflection of the TB2, the servovalve is actuated, and additional flow $Q _ { \mathrm { i n } }$ will be injected into one chamber of the cylinder. In general, $Q _ { \mathrm { i n } }$ is a function of $\Delta p$ and the TB2 angle $\alpha _ { t }$ , i.e., $Q _ { \mathrm { i n } } =$ $f ( \Delta p , \alpha _ { t } ) \alpha _ { t }$ . Similar to the idea in [36], the simplified form of $f ( \Delta p , \ a _ { t } )$ is described as

$$
f ( \Delta p ) = C _ { n } \sqrt { \Delta p } .
$$

Therefore, we assume that $Q _ { \mathrm { i n } }$ is affine with respect to TB2 angle $\alpha _ { t }$ .

Finally, based on (11), the derivative of the pressure difference across the piston can be given as

$$
\begin{array} { l } { \displaystyle \frac { d } { d t } \Delta p = \frac { d } { d t } ( p _ { L } - p _ { R } ) } \\ { = \beta _ { B } \lambda \big ( \theta _ { g } \big ) \Big ( C _ { n } \sqrt { \Delta p } \alpha _ { t } - K _ { \mathrm { l e } } \Delta p - A _ { p } R _ { \mathrm { s g } } \dot { \theta } _ { g } \Big ) } \\ { \lambda \big ( \theta _ { g } \big ) = \frac { L _ { c } } { A _ { p } \left[ \left( \frac { L _ { c } } { 2 } \right) ^ { 2 } - \left( R _ { \mathrm { s g } } \theta _ { g } \right) ^ { 2 } \right] } . } \end{array}
$$

Therefore, the dynamic model of the steering subsystem is given by (6)–(13).

# III. CASCADE STEERING CONTROL SYSTEM DESIGN

The objective of lateral control for automated HCVs is to maintain the desired trajectory by applying appropriate steering action. As discussed in Section II, the HCV lateral control system has two subsystems, namely, the vehicle chassis that is the primary subsystem, and EHCPS that is the secondary subsystem. For such coupled control systems, which have significant nonlinearity and complexity, it is difficult to design a lateral controller using a model with the combined dynamics of the vehicle chassis and the EHCPS system. The solution proposed in this article is a cascade steering control framework, which is shown in Fig. 5. An outer loop vehicle chassis dynamic control law is proposed to produce the desired front wheel angle; an inner loop steering subsystem controller is designed to dynamically track the front wheel angle sent from the outer loop controller.

# A. Inner Loop Controller

The control objective of the inner loop controller can be described as follows: for a desired front wheel angle $\delta _ { f } ^ { d }$ , find a control law for $\tau _ { s }$ such that $| \delta _ { f } ^ { d } - \delta _ { f } ^ { r } |$ is as small as possible, while the transient behavior of the real front wheel angle $\delta _ { f } ^ { r }$ is sufficiently fast with little overshoot. The linear feedback control strategy provides a feasible solution for achieving this control objective; however, the noise and the drift in the measurement of the front wheel angle led to difficulties in designing this linear feedback controller. Furthermore, from the perspective of implementation, the virtually noise-free measurement of steering wheel angle $\theta _ { s }$ makes its feedback control a more practical approach. Thus, the regulation of $\delta _ { f } ^ { r }$ to $\delta _ { f } ^ { d }$ can be accomplished if the relationship between the desired front wheel angle $\delta _ { f } ^ { d }$ and the desired steering wheel angle $\theta _ { s } ^ { d }$ is understood.

![](images/971c5524e47e4dad1a29882a134ed2dd48a8c29a27b411a15a9da7777d20fad9.jpg)  
Fig. 5. Cascade steering control structure for HCV lateral automation.

As shown in (8), the difference between the front wheel angle $\delta _ { f }$ and the steering wheel angle $\theta _ { s }$ mainly arises from TB2 angle $\alpha _ { t }$ . However, as the signal-to-noise ratio (SNR) of the measured front wheel angle is too low, this signal cannot be obtained directly by standard sensors. The deflection of TB2 should be compensated when the steering wheel angle $\theta _ { s }$ is designed as the feedback parameter to control the front wheel angle in the inner loop controller. From (13), by approximating $\lambda ( \theta _ { g } )$ as a constant value $\lambda _ { 0 }$ (since $( R _ { \mathrm { s g } } \theta _ { g } ) ^ { 2 }$ is small in comparison to the other terms), the stationary relationship between $\alpha _ { t }$ and $\Delta p$ can be obtained as

objective of the inner loop controller mentioned above, the knowledge of $F _ { \mathrm { y f } }$ is required. However, for both technical and economic reasons, tire forces cannot be measured directly in a standard vehicle. Therefore, $F _ { \mathrm { y f } }$ must be observed or estimated.

The main considerations when designing the estimator for $F _ { \mathrm { y f } }$ include the following: 1) time execution should be sufficiently short for real-time applications and 2) robustness against the uncertainty of tire structure parameters as well as road friction variation. In this article, similar to the estimation method introduced in the past [37], based on the simplified single-track vehicle dynamic model, the SMO is proposed to address these issues. By ignoring vehicle roll dynamics, the well-known single-track dynamic model is given as

$$
\begin{array} { l } { m a _ { y } = F _ { \mathrm { { y f } } } + F _ { \mathrm { { y r } } } } \\ { \qquad \cdots \ddot { \psi } = F _ { \mathrm { { y f } } } l _ { f } - F _ { \mathrm { { y r } } } l _ { r } . } \end{array}
$$

To construct the SMO, the evolution of $F _ { \mathrm { y f } }$ and $F _ { \mathrm { y r } }$ should be modeled first

$$
C _ { n } \sqrt { \Delta p } \alpha _ { t } - K _ { \mathrm { l e } } \Delta p = 0 .
$$

Although differential pressure $\Delta p$ cannot be measured directly using standard sensors commonly installed on steering subsystems, according to the analysis of the working principle of the EHCPS system mentioned above, it can be naturally deduced that $\Delta p$ is strongly dependent on the reaction torque $\tau _ { p }$ applied to the sector gear. More specifically, based on (9), by ignoring nonlinear friction $f _ { \mathrm { f r } }$ in the power steering unit, the steady-state behavior of the HPS unit can be described as

$$
i _ { \mathrm { s g } } k _ { t } \alpha _ { t } + A _ { p } R _ { \mathrm { s g } } \Delta p = \tau _ { p } .
$$

By substituting the functional relationship between $\alpha _ { t }$ and $\Delta p$ given in (14) into (15), we obtain

$$
A _ { p } R _ { \mathrm { s g } } \bigg ( \frac { C _ { n } } { K _ { \mathrm { l e } } } \bigg ) ^ { 2 } \mathrm { s g n } ( \Delta p ) \alpha _ { t } ^ { 2 } + i _ { \mathrm { s g } } k _ { t } \alpha _ { t } = \tau _ { p }
$$

where $\operatorname { s g n } ( )$ is the sign function. Equation (16) describes the functional relationship between $\alpha _ { t }$ and $\tau _ { p }$ . Therefore, if $\tau _ { p }$ can be measured or estimated in real time, the corresponding $\alpha _ { t }$ can be computed from (16); subsequently, based on the concept of the compensation of $\alpha _ { t }$ , we can regulate $\delta _ { f } ^ { r }$ to $\delta _ { f } ^ { d }$ using the measured steering wheel angle $\theta _ { s }$ .

In this article, the wheel train subsystem is represented as a linear proportional system. Therefore, the proportional relationship between $\tau _ { p }$ and steering resistance moment $T _ { p }$ holds. In highway automation, $T _ { p }$ primarily arises due to tire self-aligning moment $T _ { \mathrm { s a } }$ , which is strongly dependent on the front lateral tire force $F _ { \mathrm { y f } }$ . Therefore, to realize the control

$$
\dot { F } _ { \mathrm { y f } } = \dot { F } _ { \mathrm { y r } } = 0 .
$$

This question does not mean that the variables $F _ { \mathrm { y f } }$ and $F _ { \mathrm { y r } }$ would not vary during the estimation process. They only provide the additional degrees of freedom to minimize the difference between measurements and the outputs of the observer.

Vector $\hat { x } _ { o } = \hat { [ \dot { \psi } } , \hat { F } _ { \mathrm { y f } } , \hat { F } _ { \mathrm { y r } } ] ^ { T } \in \mathbb { R } _ { . } ^ { 3 }$ represents the estimation states; considering the fact that $\psi$ and ${ \bf a } _ { y }$ can be obtained directly from standard sensors commonly installed in vehicles, the measurement output vector of the estimation algorithm is denoted as $\hat { y } _ { o } = \hat { \dot { \psi } } , \hat { a } _ { y } ] ^ { T } \in \mathbb { R } ^ { 2 }$ . Therefore, the SMO-based lateral tire force estimation is proposed as

$$
\begin{array} { r l r } { \dot { \hat { \psi } } = \displaystyle \frac { 1 } { I _ { z z } } \big ( \hat { F } _ { \mathrm { y f } } l _ { f } - \hat { F } _ { \mathrm { y r } } l _ { r } \big ) + \rho _ { 1 } \mathrm { s g n } \Big ( \dot { \psi } - \hat { \hat { \psi } } \Big ) + \rho _ { 2 } \mathrm { s g n } \big ( a _ { \mathrm { y } } - \hat { a } _ { \mathrm { y } } \big ) } & \\ { \dot { \hat { F } } _ { \mathrm { y f } } = \rho _ { 3 } \mathrm { s g n } \Big ( \dot { \psi } - \hat { \hat { \psi } } \Big ) + \rho _ { 4 } \mathrm { s g n } \big ( a _ { \mathrm { y } } - \hat { a } _ { \mathrm { y } } \big ) } & \\ { \dot { \hat { F } } _ { \mathrm { y r } } = \rho _ { 5 } \mathrm { s g n } \Big ( \dot { \psi } - \hat { \hat { \psi } } \Big ) + \rho _ { 6 } \mathrm { s g n } \big ( a _ { \mathrm { y } } - \hat { a } _ { \mathrm { y } } \big ) } & { ( 1 9 ) } \end{array}
$$

where $\rho _ { 1 }$ , $\rho _ { 2 } , \ldots , \rho _ { 6 }$ are the observer gains. By defining the observer error vector as $\begin{array} { r c l } { \tilde { x } _ { o } } & { = } & { \overline { { [ \dot { \psi } , \tilde { F } _ { \mathrm { y f } } , \dot { \tilde { F } } _ { \mathrm { y r } } ] } } ^ { T } = } \end{array}$ $[ \overset { \cdot } { \psi } - \overset { \widehat { \ast } } { \psi } , F _ { \mathrm { y f } } - \hat { F } _ { \mathrm { y f } } , F _ { \mathrm { y r } } - \hat { F } _ { \mathrm { y r } } ] ^ { T } \in \mathbb { R } ^ { 3 }$ , based on (17)–(19), the evolution of $\tilde { x } _ { o }$ can be obtained as

$$
\begin{array} { r l r } { \dot { \tilde { \psi } } = \displaystyle \frac { 1 } { I _ { z z } } \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) - \rho _ { 1 } \mathrm { s g n } \Big ( \tilde { \psi } \Big ) - \rho _ { 2 } \mathrm { s g n } \big ( \tilde { a } _ { y } \big ) } & { } & \\ { \dot { \tilde { F } } _ { \mathrm { y f } } = - \rho _ { 3 } \mathrm { s g n } \Big ( \tilde { \tilde { \psi } } \Big ) - \rho _ { 4 } \mathrm { s g n } \big ( \tilde { a } _ { y } \big ) } & { } & \\ { \dot { \tilde { F } } _ { \mathrm { y r } } = - \rho _ { 5 } \mathrm { s g n } \Big ( \tilde { \tilde { \psi } } \Big ) - \rho _ { 6 } \mathrm { s g n } \big ( \tilde { a } _ { y } \big ) . } & { } & \end{array}
$$

![](images/758cb72029523c985aa925c20b41a17e49197b94fba4ab5a96424459f0674ac8.jpg)  
Fig. 6. Block diagram for the inner loop controller.

Therefore, the aim of designing the SMO for $F _ { \mathrm { y f } }$ is to set gains $\rho _ { 1 }$ , $\rho _ { 2 }$ , …, $\rho _ { 6 }$ , which can make the state estimation error $\tilde { x } _ { o }$ converge toward zero. Proposition 1 gives the constraints of these gains that should be satisfied to guarantee the convergence of the SMO.

Proposition 1: If the observer gains $\rho _ { 1 }$ , $\rho _ { 2 } , \ldots , \rho _ { 6 }$ are selected such that

$$
\begin{array} { l } { \displaystyle \rho _ { 1 } > \left. \frac { 1 } { I _ { z z } } \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) \right. + \vert \rho _ { 2 } \vert } \\ { \displaystyle \rho _ { 3 } = - \rho _ { 5 } > 0 } \\ { \displaystyle \rho _ { 4 } = \frac { l _ { r } } { l _ { f } } \rho _ { 6 } > 0 } \end{array}
$$

the error of state estimation $\tilde { x } _ { o }$ will asymptotically converge to zero.

Proof: See the Appendix.

The principle of choosing observer gains given in Proposition 1 is a sufficient condition to ensure the convergence of the SMO. In this article, based on the TruckSim simulation platform, the values of these gains are iteratively tuned to ensure that the estimation states $\hat { x } _ { o }$ quickly converge to real states $x _ { o }$ . The final observed gains are selected as $\rho _ { 1 } = 2 . 7$ $\rho _ { 2 } = 0$ , $\rho _ { 3 } = 8 0 0 \ 0 0 0$ , $\rho _ { 4 } = 8 7 ~ 0 0 0$ , and $\rho _ { 6 } = 1 6 4 ~ 2 0 8$ . Furthermore, to avoid the chattering caused by the sgn() function in the SMO, the “sigmoid function” is used in this study [38]. Based on the estimated value of $F _ { \mathrm { y f } }$ , given the desired front wheel angle $\delta _ { f } ^ { d }$ , the corresponding desired steering wheel angle $\theta _ { s } ^ { d }$ can be calculated. Then, the classical PID control method can be adopted to regulate the real steering wheel angle $\theta _ { s }$ to the desired value. A block diagram to show the procedure of the complete inner loop controller is shown in Fig. 6.

# B. Outer Loop Controller

The design objective for the outer loop controller is to implement a control law for the front wheel angle that: 1) keeps the vehicle centered with respect to the lane boundaries using some measurement outputs that can be obtained directly from available sensors installed on the vehicle; 2) restricts the high-frequency movement of the automatic steering actuator; and 3) handles variations in the velocity of vehicle lateral dynamics and achieves adequate tracking performance over a velocity range. In this article, the LPV design technique is adopted to realize the control objective of the outer loop controller.

To synthesize the LPV controller, the ${ \mathcal { H } } _ { \infty }$ control performance tuning approach is used. To this end, the generalized control plant formed using the HCV automatic path tracking system and various performance weighting functions, as indicated in Fig. 7 by $\textstyle \sum _ { g }$ , is presented and illustrated first.

![](images/3735e4dd88de40d2be79fcb0329b6d6cfb1822a984f8919a1e3b078fd20af097.jpg)  
Fig. 7. Generalized control plant model.

To include some control requirements and practical constraints in the LPV controller synthesis, disturbance models, performance specifications, and steering actuator frequency limitations are added to the HCV automated path tracking system, as shown in Fig. 7. The frequency shaping technique is used to design these weighting functions.

1) Disturbance Modeling: As shown in (3) and (4), the desired angular velocity due to road curvature $\dot { \varepsilon } _ { d }$ is considered to be the dominant external disturbance. This disturbance model is assumed to have the characteristics of a low-pass filter because the road curvature does not change frequently, and the HCV lateral bandwidth is generally low. Therefore, the following disturbance model can be used to approximate the permissible disturbances:

$$
W _ { { \dot { \varepsilon } } _ { d } } = G _ { d } \frac { 1 } { s + \omega ^ { 2 } }
$$

where $G _ { d } = 0 . 1$ and $\omega = \pi$ . Thus, all allowable $\mathcal { L } _ { 2 }$ signals $( \dot { \varepsilon } _ { d } ^ { N } )$ are filtered by $W _ { \dot { \varepsilon } _ { d } }$ and result in signal $\dot { \varepsilon } _ { d }$ , which models low-frequency disturbances.

2) Weighting Function of Lateral Error at the Preview Point: HCV lateral dynamics are slow, that is, the lateral bandwidth of HCVs is generally less than $1 \ \mathrm { H z }$ due to its large vehicle weight to lateral force ratio. Therefore, the high-frequency component of lateral error measurement can be regarded as noise. Therefore, the penalty on the lateral error at the preview point is set to be high only at the low-frequency portions of lateral error measurement

$$
W _ { e _ { \mathrm { y L } } } = \frac { 1 } { G _ { e 1 } } \frac { s G _ { e 1 } + 2 \pi f _ { 1 } } { s + 2 \pi f _ { 1 } }
$$

where $G _ { e 1 } = 0 . 5$ is the attenuation level for low frequencies and $f _ { 1 } = 0 . 5 \ : \mathrm { H z }$ is the cutoff frequency of the low-pass filter. This penalty can limit the lateral error at the preview point to within $0 . 5 \mathrm { ~ m ~ }$ at frequencies lower than $0 . 5 \ \mathrm { H z }$ .

3) Penalty on Yaw Angle Error: Similar to the design requirements regarding weight functions for lateral error at the preview point, the weighting function of the yaw angle error still only needs to penalize the low-frequency portion of the yaw angle error measurement, as follows:

$$
W _ { e _ { \psi } } = \frac { 1 } { G _ { e 2 } } \frac { s G _ { e 2 } + 2 \pi f _ { 2 } } { s + 2 \pi f _ { 2 } }
$$

where $G _ { e 2 } = 0 . 1 7 5$ and $f _ { 2 } = 0 . 7 ~ \mathrm { H z }$ ; in this case, the yaw angle tracking error can be maintained to within $1 0 ^ { \circ }$ when frequencies lower than $0 . 7 \ \mathrm { H z }$ .

4) Penalty on the Steering Control Input: The basic design principle of the steering control weight function is to restrict the high-frequency portion of the steering control command because: 1) the steering system may not effectively respond to the high-frequency chatter and 2) high-frequency chatter may damage the steering system. The following transfer function is designed to reflect the above considerations:

$$
W _ { u } = \lambda G _ { u } { \frac { s + 2 \pi f _ { 3 } } { s + 2 \lambda \pi f _ { 3 } } }
$$

where $G _ { u } = 1 0$ , $f _ { 3 } = 1 . 5 ~ \mathrm { H z }$ is the steering actuator cutoff frequency, and $\lambda = 7$ . This penalty allows for a maximum front wheel angle of $4 . 0 ^ { \circ }$ at frequencies lower than $1 . 5 \ \mathrm { H z }$ .

Based on the vehicle trajectory tracking control model given in (4) and the various weighting functions given above, the generalized control plant depicted in Fig. 7 is an LPV system, and the time-varying parameter vector is $\eta ~ = ~ [ \eta _ { 1 } \dot { \eta _ { 2 } } ] ^ { T } ~ =$ $[ \upsilon _ { x } 1 / \upsilon _ { x } ] ^ { T }$ . The generalized LPV control plant can be formulated as

$$
\sum _ { g } : \left\{ \begin{array} { l } { \dot { x } _ { g } = A ( \eta ) x _ { g } + B _ { 1 } w + B _ { 2 } u } \\ { z _ { g } = C _ { 1 } x _ { g } + D _ { 1 1 } w + D _ { 1 2 } u } \\ { y _ { g } = C _ { 2 } x _ { g } + D _ { 2 1 } w } \end{array} \right.
$$

where $x _ { g } \in \mathbb { R } ^ { n }$ includes the state variables of the trajectory tracking system and the weighting functions; $w \in \mathbb { R } ^ { n _ { w } }$ is the normalized exogenous disturbance; $u ~ \in ~ \mathbb { R } ^ { n _ { u } }$ represents the control input; $z _ { g } \in \mathbb { R } ^ { n _ { z } }$ is the weighted controlled output; and $y _ { g } \in \mathbb { R } ^ { n _ { y } }$ is the measurement output. Correspondingly, $A \ \in$ $\mathbb { R } ^ { n \times n }$ , $B _ { 1 } \in \mathbb { R } ^ { n \times n _ { w } }$ , $B _ { 2 } \ \in \mathbb { R } ^ { n \times n _ { u } }$ , $C _ { 1 } \in \mathbb { R } ^ { n _ { z } \times n }$ , $D _ { 1 1 } \in \mathbb { R } ^ { n _ { z } \times n _ { w } }$ , $D _ { 1 2 } \in \mathbb { R } ^ { n _ { z } \times n _ { u } }$ , $C _ { 2 } \in \mathbb R ^ { n _ { y } \times n }$ , and $D _ { 2 1 } \in \mathbb { R } ^ { n _ { y } \times n _ { w } }$ . In this article, $n = 1 1$ , $n _ { w } = 1$ , $n _ { u } = 1$ , $n _ { z } = 3$ , and $n _ { y } = 4$ .

Based on the generalized control plant $\textstyle \sum _ { g }$ illustrated above, the specific LMI-based $\mathrm { L P V } / \mathcal { H } _ { \infty }$ controller (see Fig. 7), scheduled using time-varying parameter vector $\eta$ , can be designed to ensure: 1) the closed-loop system is quadratically stable over $\textstyle \sum _ { g }$ and 2) the $\mathcal { L } _ { 2 }$ -induced norm of the operator mapping $\boldsymbol { w }$ into $z _ { g }$ is bounded by $\gamma$ for all possible trajectories $\eta$ . To this end, the following output-feedback controller structure is proposed in this article:

and

$$
\begin{array} { r l } {  { ( \frac { A _ { c l } \big | \big | \big | \begin{array} { l } { B _ { c l } } \\ { C _ { c l } \big | \big | \big | \begin{array} { l } { D _ { c l } } \end{array} ) } } \quad } & { } \\ & { = ( \frac { A + B _ { 2 } D _ { c } C _ { 2 } } { C _ { 1 } + D _ { 1 2 } D _ { c } C _ { 2 } } \quad \quad B _ { 2 } C _ { c } \ \middle | \quad B _ { 1 } + B _ { 2 } D _ { c } D _ { 2 1 } } \\ { \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad } \\ { \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad } \end{array} ) . } \end{array}
$$

To facilitate the following $\mathrm { L P V } / \mathcal { H } _ { \infty }$ controller synthesis, Theorem 1 is introduced. Before this, some notations and definitions should be given first for simplification.

Notation $I$ :

$$
\begin{array} { r } { \mathfrak { M } ( \eta ) : = \left( \begin{array} { l l } { A _ { c l } ( \eta ) } & { B _ { c l } ( \eta ) } \\ { C _ { c l } ( \eta ) } & { D _ { c l } ( \eta ) } \end{array} \right) } \end{array}
$$

denotes a closed-loop LPV control system.

Definition $I$ (Polytopic LPV System): An LPV system can be represented by state-space matrices $A _ { c l } ( \eta ) , B _ { c l } ( \eta ) , C _ { c l } ( \eta )$ , and $D _ { c l } ( \eta )$ , which depends affinely on $\eta$ , and the parameter vector $\eta$ varies within a fixed polytope $\Theta$ composed of vertices $\eta _ { 1 }$ $1 , \ \eta _ { 2 } , \ldots , \eta _ { p }$ .

Definition 2 (Quadratic ${ \mathcal { H } } _ { \infty }$ Performance): The LPV system $\operatorname { \mathcal { M } } ( \eta )$ has quadratic ${ \mathcal { H } } _ { \infty }$ performance $\gamma$ if and only if there exists a single matrix $X _ { c l } \succ 0$ such that

$$
\begin{array} { r l } & { \check { \zeta } _ { [ A _ { c l } , B _ { c l } , C _ { c l } , D _ { c l } ] } ( X _ { c l } , \gamma ) } \\ & { \mathrel { \phantom { = } } \left( \begin{array} { c c c } { A _ { c l } ^ { T } X _ { c l } + X _ { c l } A _ { c l } } & { X _ { c l } B _ { c l } } & { C _ { c l } ^ { T } } \\ { B _ { c l } ^ { T } X _ { c l } ^ { T } } & { - \gamma I } & { D _ { c l } ^ { T } } \\ { C _ { c l } } & { D _ { c l } } & { - \gamma I } \end{array} \right) \prec 0 } \end{array}
$$

where $I$ is an identity matrix.

Using the abovementioned notations and definitions, Theorem 1 can be formalized as follows:

Theorem 1: Consider a polytopic closed-loop LPV control system $\operatorname { \mathcal { M } } ( \eta )$ . The following statements are equivalent.

1) There exists an LPV controller guaranteeing the LPV closed-loop system’s stability with quadratic ${ \mathcal { H } } _ { \infty }$ performance γ;

2) There exists a single matrix $X _ { c l } \succ 0$ and $k$ th-order LTI controller at each vertex of the polytope

$$
K _ { i } : = { \left( \begin{array} { l l } { A _ { c i } } & { B _ { c i } } \\ { C _ { c i } } & { D _ { c i } } \end{array} \right) }
$$

satisfying the system of matrix inequalities

$$
K ( \eta ) : \left\{ \dot { x } _ { c } = A _ { c } ( \eta ) x _ { c } + B _ { c } ( \eta ) y _ { g } \right.
$$

where $x _ { c } \in \mathbb { R } ^ { k }$ is the controller state and $k$ is the controller order. Using the notation

$$
K ( \eta ) : = \left( \begin{array} { l l } { A _ { c } ( \eta ) } & { B _ { c } ( \eta ) } \\ { C _ { c } ( \eta ) } & { D _ { c } ( \eta ) } \end{array} \right)
$$

the closed-loop LPV control system can be given as

$$
\left\{ { \dot { x } } _ { c l } = A _ { c l } ( \eta ) x _ { c l } + B _ { c l } ( \eta ) w \right.
$$

where

$$
\begin{array} { r } { \check { \xi } _ { [ A _ { c l } ( \rho _ { i } ) , B _ { c l } ( \rho _ { i } ) , C _ { c l } ( \rho _ { i } ) , D _ { c l } ( \rho _ { i } ) ] } ( X _ { c l } , \gamma ) \prec 0 , i = 1 , 2 , \ldots , p } \end{array}
$$

where $p$ is the number of vertices of the polytope.

Then, the LPV controller is the convex combination of these LTI controllers and can be given as

$$
K \left( \eta \right) : = \sum _ { i = 1 } ^ { p } \varepsilon _ { i } K _ { i } = \sum _ { i = 1 } ^ { p } \varepsilon _ { i } \left( \begin{array} { c c } { { A _ { c i } } } & { { B _ { c i } } } \\ { { C _ { c i } } } & { { D _ { c i } } } \end{array} \right)
$$

where $( \varepsilon _ { 1 } , \dots , \varepsilon _ { p } )$ is any solution to the convex decomposition problem

$$
x _ { c l } = \left[ x _ { g } x _ { c } \right] ^ { T }
$$

$$
\begin{array} { c } { \displaystyle \eta = \sum _ { i = 1 } ^ { p } \varepsilon _ { i } \eta _ { i } } \\ { \mathrm { ~ w i t h ~ } \varepsilon _ { i } \geq 0 \mathrm { ~ a n d ~ } \sum _ { i = 1 } ^ { p } \varepsilon _ { i } = 1 . } \end{array}
$$

Authorized licensed use limited to: TONGJI UNIVERSITY. Downloaded on April 21,2026 at 01:01:20 UTC from IEEE Xplore. Restrictions apply.

From the vehicle system’s perspective, it is reasonable to assume that the time-varying parameters $\eta _ { 1 }$ and $\eta _ { 2 }$ are bounded as

$$
\eta _ { 1 } ( t ) \in \big [ \underline { { \eta } } _ { 1 } \quad \bar { \eta } _ { 1 } \big ] , \quad \eta _ { 2 } ( t ) \in \big [ \underline { { \eta } } _ { 2 } \quad \bar { \eta } _ { 2 } \big ]
$$

where the symbols $\because$ and $\mathbf { \partial ^ { 6 6 } } \mathbf { \partial } \times \mathbf { \partial }$ denote the minimum and maximum values, respectively.

According to (34), the LPV closed-loop control system considered in this article is a polytopic LPV system, as illustrated in Definition 1. Therefore, based on item 2) in Theorem 1, the critical component of LPV controller synthesis is to calculate a single Lyapunov matrix $X _ { c l } \succ 0$ and LTI controllers $K _ { i }$ , which satisfy the system of matrix inequalities in (31). Proposition 2 gives the exact solution of the Lyapunov matrix $X _ { c l } \succ 0$ and LTI controllers $K _ { i }$ in (32).

Proposition 2: Considering the polytopic LPV closed-loop control system, a stabilizing LPV controller can be designed to minimize the induced $\mathcal { L } _ { 2 }$ norm from normalized exogenous disturbance $\boldsymbol { w }$ to the weighted controlled output $z _ { g }$ . To this end, the following ${ \mathcal { H } } _ { \infty }$ optimal problem should be solved first:

$$
\begin{array} { r } { \gamma ^ { * } = \operatorname* { m i n } _ { \eta \in P _ { p } , X ( \eta ) \succ 0 , Y ( \eta ) \succ 0 , \gamma \succ 0 } \gamma } \\ { \mathrm { s . t . ~ L M I s } _ { \eta _ { i } } , i = 1 , 2 , . . . , p } \end{array}
$$

where $P _ { p } \in \mathbb { R } ^ { p _ { s } }$ is the parameter space in which $\eta$ lies, and $X$ and $Y$ are certain symmetric matrices. The set of $\mathrm { L M I s } _ { \eta _ { i } }$ in (35) can be given as, (36a) and (36b), as shown at the bottom of the next page, where $( ^ { * } )$ is the symmetric term in the matrix.

Based on the solutions of (36a) and (36b), the LTI controller at each vertex of the polytope can be obtained as

$$
\begin{array} { r l } & { D _ { c i } = \tilde { D } ( \eta _ { i } ) } \\ & { C _ { c i } = \left[ \tilde { C } ( \eta _ { i } ) - D _ { c i } C _ { 2 } X \right] \left( M ^ { - 1 } \right) ^ { T } } \\ & { B _ { c i } = \left( N ^ { - 1 } \right) ^ { T } \left[ \tilde { B } ( \eta _ { i } ) - Y B _ { 2 } D _ { c i } \right] } \\ & { A _ { c i } = N ^ { - 1 } \bigg \{ \begin{array} { l r } { \tilde { A } ( \eta _ { i } ) - N B _ { c i } C _ { 2 } X - Y B _ { 2 } C _ { c i } M ^ { T } } \\ { - Y [ A ( \eta _ { i } ) + B _ { 2 } D _ { c i } C _ { 2 } ] X } \end{array} \bigg \} \left( M ^ { - 1 } \right) ^ { T } } \\ & { I N ^ { T } = I - X Y , i = 1 , 2 . . . , p . } \end{array}
$$

Proof: First, decompose matrix $X _ { c l }$ as

$$
\begin{array}{c} X _ { c l } = \binom { Y } { N ^ { T } } \quad \stackrel { N } { * } \end{array}
$$

and

$$
X _ { c l } ^ { - 1 } = \binom { X } { M ^ { T } * } M
$$

then, by defining

$$
\Omega _ { 1 } = \left( \begin{array} { c c } { { X } } & { { I } } \\ { { M ^ { T } } } & { { 0 } } \end{array} \right)
$$

and

$$
\Omega _ { 2 } = \left( \begin{array} { c c } { { I } } & { { Y } } \\ { { 0 } } & { { N ^ { T } } } \end{array} \right) , X _ { c l } \Omega _ { 1 } = \Omega _ { 2 }
$$

holds; next, premultiply and postmultiply the specific matrices to (31) in Theorem 1. The new matrix inequality system can be given as, (38), as shown at the bottom of the next page.

By substituting $A _ { c l } ( \eta _ { i } ) , B _ { c l } ( \eta _ { i } ) , C _ { c l } ( \eta _ { i } )$ , and $D _ { c l } ( \eta _ { i } )$ , defined in (29), into (38), defining $\tilde { D } ( \eta _ { i } ) ~ = ~ D _ { \mathrm { c i } } , \tilde { C } ( \eta _ { i } ) ~ =$

![](images/0b2e09eb6f5844c3b9ae5371d25df3cb23c0a0fcdc61d25c4df7d80e981f514a.jpg)  
Fig. 8. Illustration of the vertex number reduction.

$D _ { \mathrm { c i } } C _ { 2 } X + C _ { \mathrm { c i } } M ^ { T }$ and $\begin{array} { r l } { \tilde { B } ( \eta _ { i } ) = N B _ { \mathrm { c i } } + Y B _ { 2 } D _ { \mathrm { c i } } , \tilde { A } ( \eta _ { i } ) } & { { } = } \end{array}$ $N A _ { \mathrm { c i } } M ^ { T } + N B _ { \mathrm { c i } } C _ { 2 } X + Y B _ { 2 } C _ { \mathrm { c i } } M ^ { T } + Y ( A + B _ { 2 } D _ { \mathrm { c i } } C _ { 2 } ) X$ ; and after several algebraic operations, (36)–(38) in Proposition 2 can be obtained. This completes the proof.

Remark 3: As can be seen in Fig. 8, if $\eta _ { 1 }$ and $\eta _ { 2 }$ are two independent variables, the polytope $\Theta$ mentioned in Definition 1 should be the entire domain of rectangular $P _ { 1 } P _ { 2 } P _ { 3 } P _ { 4 }$ , which may be too conservative due to the fact that these two time-varying parameters only evolve on the curve of $P _ { 1 } R _ { p } P _ { 4 }$ . Therefore, to reduce the conservativeness of the controller design, following a similar concept in a previous study [33], the triangle $P _ { 1 } P _ { 4 } P _ { 5 }$ composed of the vertices $P _ { 1 }$ , $P _ { 4 }$ , and $P _ { 5 }$ is selected as the polytope in this article.

The coordinates of point $P _ { 5 }$ in Fig. 8 can be given as

$$
x _ { P _ { 5 } } = \frac { 2 \eta _ { \mathrm { m i n } } \eta _ { \mathrm { m a x } } } { \left( \eta _ { \mathrm { m i n } } + \eta _ { \mathrm { m a x } } \right) } , \quad y _ { P _ { 5 } } = \frac { 2 } { \left( \eta _ { \mathrm { m i n } } + \eta _ { \mathrm { m a x } } \right) } .
$$

Let $R _ { p }$ be an arbitrary point on the curve $P _ { 1 } R _ { p } P _ { 4 }$ and $R _ { s }$ be the intersection point of line $P _ { 1 } P _ { 4 }$ and line $P _ { 5 } R _ { p }$ . By defining $C O _ { j }$ as the coordinates of point $j$ and $S _ { j k }$ as the length of the line $j k$ , we have

$$
\begin{array} { r l r } { C O _ { R _ { p } } } & { = \frac { S _ { R _ { p } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } C O _ { P _ { 5 } } + \frac { S _ { P _ { 5 } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } C O _ { R _ { s } } } & \\ & { = \frac { S _ { R _ { p } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } C O _ { P _ { 5 } } + \frac { S _ { P _ { 5 } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } \bigg ( \frac { S _ { P _ { 1 } R _ { s } } } { S _ { P _ { 1 } P _ { 4 } } } C O _ { P _ { 6 } } + \frac { S _ { P _ { 4 } R _ { s } } } { S _ { P _ { 1 } P _ { 4 } } } C O _ { P _ { 1 } } \bigg ) } & \\ & { = \mu _ { 1 } C O _ { P _ { 1 } } + \mu _ { 2 } C O _ { P _ { 4 } } + \mu _ { 3 } C O _ { P _ { 5 } } } & { ( 4 0 } \end{array}
$$

where

$$
\mu _ { 1 } = \frac { S _ { P _ { 5 } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } \frac { S _ { P _ { 4 } R _ { s } } } { S _ { P _ { 1 } P _ { 4 } } } , \mu _ { 2 } = \frac { S _ { P _ { 5 } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } \frac { S _ { P _ { 1 } R _ { s } } } { S _ { P _ { 1 } P _ { 4 } } } , \mu _ { 3 } = \frac { S _ { R _ { p } R _ { s } } } { S _ { P _ { 5 } R _ { s } } } .
$$

It is important to note that $\textstyle \sum _ { i = 1 } ^ { 3 } \mu _ { i } = 1$ ; therefore, $( \mu _ { 1 } , \mu _ { 2 } , \mu _ { 3 } )$ is one of the solutions to the convex decomposition problem illustrated in (33).

As illustrated in Theorem 1, once the LTI controllers at each vertex of the polytope are obtained, the LPV controller can be represented as the convex combination of these LTI controllers. Therefore, based on Proposition 2 and (32) and (33) in Theorem 1, the final LPV controller can be represented as

$$
K ( \eta ) = \mu _ { 1 } K ( P _ { 1 } ) + \mu _ { 2 } K ( P _ { 4 } ) + \mu _ { 3 } K ( P _ { 5 } )
$$

where $K ( P _ { 1 } ) , \ K ( P _ { 4 } )$ , and $K ( P _ { 5 } )$ are the LTI controllers obtained at three vertices of the triangle $P _ { 1 } P _ { 4 } P _ { 5 }$ .

In this article, the vehicle minimum and maximum longitudinal velocity are set as 30 and $8 0 ~ \mathrm { k m / h }$ , respectively.

![](images/2a97b3cc54e0a274f8c6f036adf69a8b85b30e3022a30c7d9e1bb02ec8c69baa.jpg)  
Fig. 9. LPV synthesis results: transfer functions between control input $u$ and $e _ { \mathrm { y L } }$ at the minimum and maximum longitudinal velocities.

Using the YALMIP parser and SeDuMi solver [39], the solution to the $\gamma$ -optimization problem [see (35)] and LMIs [see (36) and (37)] can be obtained $( \gamma ^ { * } = 0 . 5 7 7 6 )$ ). $\gamma ^ { * } \leq 1$ indicates that all the performance specifications can be satisfied. Fig. 9 shows some synthesis results of the LPV controller, namely, the transfer functions between control input $u$ and $e _ { \mathrm { y L } }$ at the minimum and maximum longitudinal velocities.

Remark 4: As shown in Fig. 9, at high velocities, the proposed LPV control strategy can introduce phase lead action at mid-frequencies. This is advantageous for designing a trajectory tracking controller for HCVs. In addition, at low frequencies and mid-frequencies, the LPV controller has a higher gain at low velocities in comparison to higher velocities, which can effectively compensate for the lower gain of the lateral position response of HCVs to the steering input at low velocities.

# IV. HIL IMPLEMENTATION

In this section, in order to validate the effectiveness of the proposed cascade steering control scheme for automated HCVs in real time, an HIL test for the proposed control scheme is implemented. The configuration of the HIL test platform is shown in Fig. 10.

This HIL test platform mainly consists of four parts: 1) the EHCPS system for automated HCVs; 2) the steering resistance torque simulator driven by the Panasonic motor; 3) the Micro-AutoBox embedded computer (dSPACE); and 4) the NI/PXI real-time hardware test system. In the real application, the driving controller of the Panasonic motor receives the signal of desired steering resistance from the vehicle-road system and controls the motor to generate the actual steering resistance, which is measured by the torque sensor. The actual steering resistance is regulated by the driving controller with the reference of desired values and realizes the force feedback to guarantee the correctness of the HIL test platform. Moreover, the Panasonic motor is connected to the EHCPS system by a gear reducer. The active steering forces generated by the EHCPS are used to overcome the steering resistance and produce the actual front wheel angle under the guidance of desired values passed from the controller system. Finally, the actual steering wheel angle is also passed from the controller system to the vehicle-road system to achieve the vehicle lateral control and produce the signal of desired steering resistance. So far, the HIL test platform completes the closed-loop control. The proposed cascade steering control strategy is built in a MATLAB/Simulink environment and encoded into the Micro-AutoBox. The NI/PXI real-time test hardware runs the HCV dynamic model and the road environment. The steering wheel angle tracking control algorithm of the EHCPS system is run on an NXP/Freescale SPC5604P 32-bit microcontroller unit (MCU). Information interchange, such as vehicle states and

![](images/63f0c5a0130a102269a444dbee842629e6bbd89754d92f07c335eaaed1a25791.jpg)  
Fig. 10. HCV automated lateral control HIL test platform.

<table><tr><td>[A(ni)X+ XAT (yi) + B2C(ni)+CT (ni)BT （*）T AT(ni)+ A(ni)+CDT(ni)B AT(ni)Y + YA(ni)+ B(ni)C2+C BT (ni)</td></tr><tr><td>BT+DDT（ni）B DBT(ni）+BTYT C1XT +D12C(ni) C1 +DTD(ni)C</td></tr><tr><td>（*）T （*）T</td></tr><tr><td>（*）T （）T &lt;0，i=1,2,...,p (3</td></tr><tr><td>-21 （*）T</td></tr><tr><td>D11 + D12D(ni)D21 -21</td></tr><tr><td>X I Y0 1 Y</td></tr></table>

$$
\mathrm { d i a g } \bigl ( \Omega _ { 1 } ^ { T } \quad I \qquad I \bigr ) \Bigl [ \xi _ { [ A _ { d } ( \eta _ { i } ) , B _ { d } ( \eta _ { i } ) , C _ { d } ( \eta _ { i } ) , D _ { d } ( \eta _ { i } ) ] } ( X _ { c l } , \gamma ) \Bigr ] \mathrm { d i a g } \bigl ( \Omega _ { 2 } ^ { T } \quad I \quad I \bigr ) \prec 0 , \ i = 1 , 2 , \ldots , p .
$$

![](images/44e86037b7845a34a711e97bdd0d050225308f4848f5deccd3f6731706cfe13d.jpg)  
Fig. 11. HIL test implementation results for the inner loop controller during the fishhook maneuver. (a) Front wheel angle tracking performance. (b) Motor current. (c) Estimation performance of front lateral tire force with SMO. (d) Estimation performance of the deflection of TB2.

steering control input, between these hardware platforms can be realized using a CAN and the CAN baud rate of 500 kbit/s in the HIL test platform.

# A. HIL Test for the Inner Loop Controller

To verify the effectiveness of the proposed cascade steering control scheme, the control performance of the inner loop control strategy should be evaluated first. As shown in Fig. 11(a), the steering command during a fishhook maneuver is adopted to validate the control performance of the inner loop control strategy in this article. Fig. 11(a) shows a comparison of the front wheel angle tracking performance between the proposed feedforward set-point scheduling inner loop control strategy illustrated in Section III-A (denoted as controller $\mathrm { I L \_ A } )$ ) and the conventional control method (denoted as controller IL_B). In controller IL_B, the deflection of TB2 is neglected. In other words, we explicitly assume that controlling $\theta _ { s }$ is equivalent to controlling $i _ { \mathrm { s g } } i _ { \mathrm { g s } } \delta _ { f }$ . To facilitate a fair comparison with controller IL_A, the control parameters of the steering wheel angle tracking in controller IL_B are identical to those used in controller $\mathrm { I L \_ A }$ .

As shown in Fig. 11(a), a significant steady-state error occurs in front wheel angle tracking when using controller IL_B. It should be noted that this static angle tracking error cannot be corrected by integral action of the control strategy since the suitable reference steering wheel angle $\theta _ { s } ^ { d }$ cannot be exactly found for the control framework of controller $\mathrm { I L } _ { - } \mathrm { B }$ . On the other hand, based on the idea of compensating TB2 angle $\alpha _ { t }$ , this static error can be corrected effectively using controller IL_A. Furthermore, in comparison to controller IL_B, controller IL_A can make the front wheel angle response faster and smoother. Overall, in comparison to controller IL_B, both steady and transient performance of front wheel angle tracking responses are improved significantly when using controller IL_A. Fig. 11(b) shows the comparison of motor current with different controllers. From this figure, one can observe that controller $\mathrm { I L \_ A }$ can make the motor produce torque in advance, and the amplitude of torque output of controller IL_A is larger than that produced by controller IL_B, which can ensure the rapidity and accuracy of the tracking performance of front wheel angle. Based on the SMO observer designed in this article, the comparisons of estimation results and measured data of front lateral tire force in front wheel angle and the deflection of TB2 are shown in Fig. 11(c) and (d), respectively. As shown in Fig. 11(c), the designed SMO method has a high accuracy and convergence speed when estimating the front lateral tire force. Accordingly, the estimation of the deflection of TB2 can track the real values well, which is imperative for the implementation of the proposed inner loop controller.

TABLE I TRANSIENT PERFORMANCE COMPARISON FOR DIFFERENT CONTROL METHODS   

<table><tr><td rowspan=1 colspan=1>Maneuver</td><td rowspan=1 colspan=1>Controller</td><td rowspan=1 colspan=1>IAE</td><td rowspan=1 colspan=1>ITAE</td></tr><tr><td rowspan=2 colspan=1>Fishhook Maneuver</td><td rowspan=1 colspan=1>IL_A</td><td rowspan=1 colspan=1>0.9305</td><td rowspan=1 colspan=1>3.752</td></tr><tr><td rowspan=1 colspan=1>IL_B</td><td rowspan=1 colspan=1>4.004</td><td rowspan=1 colspan=1>21.56</td></tr><tr><td rowspan=2 colspan=1>Sine Maneuver</td><td rowspan=1 colspan=1>IL_A</td><td rowspan=1 colspan=1>2.256</td><td rowspan=1 colspan=1>19.39</td></tr><tr><td rowspan=1 colspan=1>IL_B</td><td rowspan=1 colspan=1>6.48</td><td rowspan=1 colspan=1>57.68</td></tr></table>

In order to further verify the effectiveness of the proposed inner loop control strategy, the steering command during the sine maneuver with increased longitudinal velocity is adopted to make the HIL test, which is shown in Fig. 12.

Fig. 12 can further verify the effectiveness of the proposed control method and its robustness to external uncertain inputs. Fig. 12(a) shows the time-varying velocity input and the tracking process of front wheel angle. From this figure, one can observe that controller IL_A can guarantee the accuracy and rapidity performance during the front wheel angle tracking process, even when the vehicle velocity increases gradually.

![](images/9b610950750dfadb42e9fb5dbbcfffeca86624f130367a1dc0fb52d1456685e6.jpg)  
Fig. 12. HIL test implementation results for the inner loop controller during sine maneuver with increased longitudinal velocity. (a) Front wheel angle tracking performance. (b) Motor current. (c) Estimation performance of front lateral tire force with SMO. (d) Estimation performance of the deflection of TB2.

![](images/5abf02c2d36cbe2078302bd9919af0378eab3710948713c2aea6152a103e2c67.jpg)  
Fig. 13. Input of HIL test implementation. (a) Road profile of the target trajectory. (b) Velocity profile of the vehicle.

The reason for achieving the good tracking performance of controller IL_A is that the SMO has good robustness to the uncertain parameters of the system model, which can ensure the accuracy estimation performance for the front lateral tire force, as shown in Fig. 12(c). Fig. 12(d) shows the comparison of the estimated and actual deflection of TB2, which can further verify the effectiveness of the SMO method.

Moreover, in order to quantitatively justify the advantage of controller $\mathrm { I L \_ A }$ in terms of the transient performance improvement of the front wheel angle tracking process, two performance indexes are used to make the comparisons.

1) The IAE [40], a direct and simple performance index, can be used to evaluate the response performance of the control method

$$
\mathrm { I A E } = \int _ { 0 } ^ { t _ { \mathrm { l i m } } } { \lvert \mathrm { e r r o r } \lvert d t }
$$

where error means the error between the actual front wheel angle and its reference, error $= \delta _ { f } ^ { d } - \delta _ { f } ^ { r }$ , and $t _ { \mathrm { l i m } }$ represents the total running time.

2) The ITAE [40] can be used to address the settling time and overshoot of the transient response simultaneously, which is shown as

$$
\mathrm { I T A E } = \int _ { 0 } ^ { t _ { \mathrm { l i m } } } t { \lvert { \bf e } \mathrm { r r o r } \rvert } d t .
$$

The comparisons of the performance indexes for the different control methods under fishhook and sine maneuvers are shown in Table I. From this table, we can see that the system response has smaller IAE and ITAE by using controller IL_A than that using controller IL_B, which means the system has smaller overshoots and faster response. This quantitatively demonstrates the superior transient performance improvement of the proposed method over the conventional control method.

In conclusion, the proposed inner loop control strategy (denoted as Controller IL_A) can not only ensure the stable, accurate, and rapid tracking performance for the front wheel angle but also has good robustness to the uncertain parameters of the system model. That is the key factor of lateral control with high performance for HCVs.

# B. HIL Test for the Outer Loop Controller

The final control objective is to make the HCV track the reference trajectory. Based on the outer loop LPV control strategy and the inner loop feedforward set-point scheduling control strategy, the control performance of the proposed cascade steering control paradigm for HCV lateral automation will be evaluated. In this article, the DLC driving scenario with time-varying longitudinal velocity is considered to verify the effectiveness of the proposed control scheme; the reference trajectory and the longitudinal velocity during DLC are shown in Fig. 13(a) and (b), respectively. The velocity during DLC is set to between 50 and $7 5 ~ \mathrm { k m / h }$ .

![](images/33e2c841076f132cdccff412151fc00c6fedfc6e72a5e23ac05f418a4457d598.jpg)  
Fig. 14. HIL test implementation results for the outer loop controller. (a) Lateral tracking error comparison. (b) Yaw angle error comparison. (c) Steering wheel angle control measurement comparison. (d) Front lateral tire force comparison.

Based on the HIL test platform, multiple performance indexes for the vehicle trajectory tracking of the proposed cascade steering control strategy (denoted as controller A) in a DLC driving scenario are shown in Fig. 14 (for brevity, only some representative performance indexes are presented here). In addition, the conventional control scheme (denoted as controller B) for HCV lateral automation is used to facilitate comparison. In controller B, the LPV control strategy is adopted as the outer loop controller, and the controller IL_B mentioned previously is adopted as the inner loop controller. In comparison to controller A, the dynamic behavior of the steering subsystem is neglected in controller B. Moreover, in order to verify the effectiveness of the proposed LPV control strategy, the standard $H \infty$ approach based on the $\mu$ synthesis is carried out to design the outer loop controller when the controller $\mathrm { I L \_ A }$ mentioned previously is adopted as the inner loop controller (the control scheme is denoted as controller C). As for this controller C, the modeling and weight functions proposed in this article are used to design the outer loop controller, and the vehicle velocity is taken as the uncertainty disturbance to realize the adaptive of the outer loop controller to this time-varying parameter, which can improve the fairness of the comparison with the controller A based on the LPV control strategy.

Fig. 14(a) and (b) shows the comparison of the lateral position error and the yaw angle error of different controllers. As can be seen in these figures, controllers A, B, and C can all obtain satisfactory trajectory tracking performance with acceptable lateral error and yaw angle error (the maximum lateral and yaw angle errors are less than $0 . 4 \mathrm { ~ m ~ }$ and $3 . 5 ^ { \circ }$ , respectively). The proposed outer loop controllers with the LPV control strategy and the $H \infty$ approach allow the vehicle to complete the DLC driving task with satisfactory performance when the longitudinal velocity is time-varying. Controller B can also complete the DLC task because the static error of the front wheel angle tracking in the inner loop controller can be eventually corrected in the outer loop controller.

In Fig. 14(a) and (b), it can be seen that the peak values of lateral error and yaw angle error for controller A are reduced by $43 \%$ and $3 5 \%$ compared to those of controller B and by $47 \%$ and $33 \%$ compared to those of controller C, respectively. The steering wheel angles (in degrees) measured during HIL implementation for controllers A, B, and C are shown in Fig. 14(c). It can be seen that, compared with controllers B and C, controller A has a larger steering wheel angle. This could be because, in contrast to controller B, the deflection of TB2 in the steering subsystem is considered explicitly in controller A; in contrast to controller B, the influence of the time-varying longitudinal velocity on the vehicle tracking process is also considered explicitly in controller A. Moreover, the lateral position, yaw angle, and steering wheel angle responses for controller A are smoother than those for controller B and controller C. Fig. 14(d) shows the estimation results of the front lateral tire force in controller A. Overall, HIL implementation results show that controllers A, B, and C can all accomplish the DLC task. It should be noted that controller A with the proposed LPV strategy provides better trajectory tracking performance, with a lower level of lateral error and yaw angle error, and smoother lateral position, yaw angle, and steering wheel angle responses.

# V. CONCLUSION

In this article, a novel cascade steering control framework consisting of an outer vehicle lateral dynamics controller and an inner steering subsystem controller is developed for HCV lateral automation. The outer loop controller based on the LPV control technique is proposed to mitigate the issues arising from the intrinsic parameter-varying nonlinearity of the vehicle lateral dynamics model with respect to the longitudinal velocity and minimize the influence of the external disturbance on the trajectory tracking the performance of HCVs.

The feedforward set-point scheduling control scheme with SMO is also designed to realize the good tracking performance of the front wheel angle in the EHCPS system for the further trajectory tracking performance improvements of the HCV. Finally, the HIL test platform is used to verify the effectiveness of the proposed control scheme for HCV. The following conclusions can be drawn.

1) In comparison to controller IL_B, controller IL_A (proposed in this article) can significantly improve the steady and transient-state performance of front wheel angle tracking responses;

2) The outer loop LPV controller designed in this article can obtain satisfactory trajectory tracking performance when the longitudinal velocity is time-varying;

3) Controller A (proposed in this article) can provide a better trajectory tracking performance, with a lower level of lateral error and yaw angle error, and smoother lateral position, yaw angle, and steering wheel angle responses in comparison to controllers B and C.

In future works, the more complete control-oriented LPV control model depending especially on vehicle cornering stiffness will be considered in the outer loop controller to further improve vehicle lateral control performance. What is more, the field test with the real vehicle will be used to verify the effectiveness of the proposed control paradigm.

# APPENDIX

This appendix provides proof of Proposition 1. Considering the following differentiable positive-definite Lyapunov function:

$$
\begin{array} { r l r } {  { V ( \tilde { x } _ { o } ) = \frac { 1 } { 2 } \tilde { \psi } ^ { 2 } + \frac { 1 } { 2 } \big ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \big ) ^ { 2 } + \frac { 1 } { 2 } \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) ^ { 2 } } } \\ & { } & { = \Phi _ { 1 } + \Phi _ { 2 } + \Phi _ { 3 } . \qquad ( } \end{array}
$$

It is well known that, if the derivative of $V ( \tilde { x } _ { 0 } )$ is negative, then the $V ( \tilde { x } _ { 0 } )$ will converge to zero. This means that $\tilde { \dot { \psi } } {  } ~ 0 , ( \tilde { F } _ { \mathrm { y f } } { + } \tilde { F } _ { \mathrm { y r } } )  0 , ( \tilde { F } _ { \mathrm { y f } } l _ { f } { - } \tilde { F } _ { \mathrm { y r } } l _ { r } )  0$ , and consequence: $\psi  \psi$ and convergence $( \tilde { F } _ { \mathrm { v f } } + \tilde { F } _ { \mathrm { y r } } )  0$ imply two possibilities at the switch surface: 1) $\tilde { F } _ { \mathrm { y f } } \to 0$ and $\tilde { F } _ { \mathrm { v r } }  0$ , and then, $\hat { F } _ { \mathrm { y f } } \to F _ { \mathrm { y f } }$ and $\hat { F } _ { \mathrm { y r } }  F _ { \mathrm { y r } } ; \hat { 2 }$ ) $\tilde { F } _ { \mathrm { y f } }  - \tilde { F } _ { \mathrm { y f } }$ , and then, the convergence $( \tilde { F } _ { \mathrm { y f } } l _ { f } { - } \tilde { F } _ { \mathrm { y r } } l _ { r } ) \dot { {  } } 0$ implies $\tilde { F } _ { \mathrm { y r } } ( \boldsymbol { l } _ { f } + \boldsymbol { l } _ { r } )  0$ ; this entails the convergence $\hat { F } _ { \mathrm { y f } } \to F _ { \mathrm { y f } }$ and $\hat { F } _ { \mathrm { y r } } \to F _ { \mathrm { y r } }$ . Based on the analysis above, if the derivative of $V ( \tilde { x } _ { 0 } )$ is negative, then the estimation states $\hat { x } _ { o }$ will converge to real states $x _ { o }$ , and the derivative of $V ( \tilde { x } _ { 0 } )$ is given as

$$
\dot { V } ( \tilde { x } _ { o } ) = \dot { \Phi } _ { 1 } + \dot { \Phi } _ { 2 } + \dot { \Phi } _ { 3 } .
$$

The derivative of $\Phi _ { 1 }$ can be given as

$$
\begin{array} { r l } & { \dot { \Phi } _ { 1 } = \dot { \tilde { \psi } } \dot { \tilde { \psi } } } \\ & { \quad = \tilde { \dot { \psi } } \Bigg [ \cfrac { 1 } { I _ { z z } } \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) - \rho _ { 1 } \mathrm { s g n } \Big ( \tilde { \dot { \psi } } \Big ) } \\ & { \qquad - \rho _ { 2 } \mathrm { s g n } \big ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \big ) \Bigg ] . } \end{array}
$$

Based on (21a) in Proposition 1 and triangle inequality

$$
\dot { \Phi } _ { 1 } < - \tilde { \dot { \psi } } \mathrm { s g n } \Big ( \tilde { \dot { \psi } } \Big ) < 0 .
$$

In (21a), $\rho _ { 2 }$ is set as 0; then, at the switching surface $\tilde { \dot { \psi } } = 0$ , this result implies

$$
\mathrm { s g n } \Big ( \tilde { \dot { \psi } } \Big ) = \frac { 1 } { \rho _ { 1 } I _ { z z } } \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) .
$$

The derivative of $\Phi _ { 2 }$ can be given as

$$
\begin{array} { r l } & { \dot { \Phi } _ { 2 } = \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) \Bigl ( \dot { \tilde { F } } _ { \mathrm { y f } } + \dot { \tilde { F } } _ { \mathrm { y r } } \Bigr ) } \\ & { \qquad = - \mathrm { s g n } \Bigl ( \dot { \tilde { \psi } } \Bigr ) \bigl [ \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) ( \rho _ { 3 } + \rho _ { 5 } ) \bigr ] } \\ & { \qquad - \mathrm { s g n } \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) \bigl [ \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) ( \rho _ { 4 } + \rho _ { 6 } ) \bigr ] . } \end{array}
$$

Substituting (21b) and (21c) in Proposition 1 into (A-6) yields

$$
\dot { \Phi } _ { 2 } = - \mathrm { s g n } \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) \biggl ( 1 + \frac { l _ { r } } { l _ { f } } \biggr ) \rho _ { 6 } \bigl ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \bigr ) < 0 .
$$

Besides, the derivative of $\Phi _ { 3 }$ can be given as

$$
\begin{array} { r l } & { \dot { \Phi } _ { 3 } = \left( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \right) \left( \dot { \tilde { F } } _ { \mathrm { y f } } l _ { f } - \dot { \tilde { F } } _ { \mathrm { y r } } l _ { r } \right) } \\ & { \quad = \left( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \right) \left[ \left( - l _ { f } \rho _ { 3 } + l _ { r } \rho _ { 5 } \right) \mathrm { s g n } { \left( \tilde { \dot { \psi } } \right) } \right. } \\ & { \quad \quad \left. + \left( - l _ { f } \rho _ { 4 } + l _ { r } \rho _ { 6 } \right) \mathrm { s g n } { \left( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \right) } \right] . } \end{array}
$$

Applying results in (A-5) and choosing $\rho _ { 3 } = - \rho _ { 5 }$ , as given in (21c) in Proposition 1, (A-8) becomes

$$
\begin{array} { r l } & { \dot { \Phi } _ { 3 } = \left( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \right) \bigg [ \frac { \rho _ { 5 } } { \rho _ { 1 } I _ { z z } } \big ( l _ { f } + l _ { r } \big ) \left( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \right) } \\ & { ~ + \left( - l _ { f } \rho _ { 4 } + l _ { r } \rho _ { 6 } \right) \mathrm { s g n } \big ( \tilde { F } _ { \mathrm { y f } } + \tilde { F } _ { \mathrm { y r } } \big ) \bigg ] . } \end{array}
$$

Then, substituting (21c) in Proposition 1 into (A-9) yields

$$
\dot { \Phi } _ { 3 } = \frac { \rho _ { 5 } } { \rho _ { 1 } I _ { z z } } \big ( l _ { f } + l _ { r } \big ) \big ( \tilde { F } _ { \mathrm { y f } } l _ { f } - \tilde { F } _ { \mathrm { y r } } l _ { r } \big ) ^ { 2 } < 0 .
$$

Based on the illustration mentioned above, the derivative of the Lyapunov function $\dot { V } ( \tilde { x } _ { 0 } )$ is negative definite based on the selected gain values of SMO. Therefore, the error of state estimation $\tilde { x } _ { o }$ will asymptotically converge zero. This completes the proof.

# VI. CONFLICT OF INTEREST

The authors declare that they have no conflict of interest.

# REFERENCES

[1] U. Montanaro, S. Dixit, S. Fallah, M. A. Dianati Stevens, D. Oxtoby, and A. Mouzakitis, “Towards connected autonomous driving: Review of use-cases,” Vehicle Syst. Dyn., vol. 57, no. 6, pp. 779–814, 2019.   
[2] K. P. Divakarla, A. Emadi, and S. Razavi, “A cognitive advanced driver assistance systems architecture for autonomous-capable electrified vehicles,” IEEE Trans. Transp. Electrific., vol. 5, no. 1, pp. 48–58, Mar. 2019.   
[3] V. Turri, B. Besselink, and K. H. Johansson, “Cooperative look-ahead control for fuel-efficient and safe heavy-duty vehicle platooning,” IEEE Trans. Control Syst. Technol., vol. 25, no. 1, pp. 12–28, Jan. 2017.   
[4] B. Besselink and K. H. Johansson, “String stability and a delay-based spacing policy for vehicle platoons subject to disturbances,” IEEE Trans. Autom. Control, vol. 62, no. 9, pp. 4376–4391, Sep. 2017.   
[5] A. Alam, B. Besselink, V. Turri, J. Martensson, and K. H. Johansson, “Heavy-duty vehicle platooning for sustainable freight transportation: A cooperative method to enhance safety and efficiency,” IEEE Control Syst. Mag., vol. 35, no. 6, pp. 34–56, Dec. 2015.   
[6] S. Tsugawa, S. Jeschke, and S. E. Shladover, “A review of truck platooning projects for energy savings,” IEEE Trans. Intell. Veh., vol. 1, no. 1, pp. 68–77, Mar. 2016. effect of a hybrid electric-power steering system for commercial vehicles,” Proc. Inst. Mech. Eng., D, J. Automobile Eng., vol. 233, no. 6, pp. 1632–1648, 2019. [8] A. S. Trigell, M. Rothhämel, J. Pauwelussen, and K. Kural, “Advanced vehicle dynamics of heavy trucks with the perspective of road safety,” Vehicle Syst. Dyn., vol. 55, no. 10, pp. 1572–1617, Oct. 2017. [9] The Steering Products of ZF for Trucks. Accessed: Jan. 21, 2021. [Online]. Available: https://www.zf.com/corporate/en_de/products/ product_range/commercial_vehicles/trucks_css_reax_gege_ mounted.shtml [10] X. Cao, Y. Tian, X. Ji, and B. Qiu, “Fault-tolerant controller design for path following of the autonomous vehicle under the faults in braking actuators,” IEEE Trans. Transp. Electrific., vol. 7, no. 4, pp. 2530–2540, Dec. 2021. [11] N. R. Kapania and J. C. Gerdes, “Design of a feedback-feedforward steering controller for accurate path tracking and stability at the limits of handling,” Veh. Syst. Dyn., vol. 53, no. 12, pp. 1687–1704, Dec. 2015. [12] M. Kati, H. Koroglu, and J. Fredriksson, “Robust lateral control of longcombination vehicles under moments of inertia and tyre cornering stiffness uncertainties,” Vehicle Syst. Dyn., vol. 57, no. 12, pp. 1847–1873, 2019. [13] S. Li, H. Chen, R. Li, Z. Liu, Z. Wang, and Z. Xin, “Predictive lateral control to stabilise highly automated vehicles at tire-road friction limits,” Vehicle Syst. Dyn., vol. 58, no. 5, pp. 768–786, 2020. [14] P. Hingwe, H.-S. Tan, A. K. Packard, and M. Tomizuka, “Linear parameter varying controller for automated lane guidance: Experimental study on tractor-trailers,” IEEE Trans. Control Syst. Technol., vol. 10, no. 6, pp. 793–806, Nov. 2002. [15] X. Ji, Y. Liu, X. He, K. Yang, X. Na, C. Lv, and Y. Liu, “Interactive control paradigm-based robust lateral stability controller design for autonomous automobile path tracking with uncertain disturbance: A dynamic game approach,” IEEE Trans. Veh. Technol., vol. 67, no. 8, pp. 6906–6920, Aug. 2018. [16] A. Latif, N. Chalhoub, and V. Pilipchuk, “Control of the nonlinear dynamics of a truck and trailer combination,” Nonlinear Dyn., vol. 99, pp. 2505–2526, Jan. 2020. [17] M. Tai and M. Tomizuka, “Robust lateral control of heavy-duty vehicles for automated highway systems,” in Proc. 14th Triennial World Congr., Beijing, China, 1999, pp. 3671–3675. [18] C. Hwang, C. Yang, and J. Hung, “Path tracking of an autonomous ground vehicle with different payloads by hierarchical improved fuzzy dynamic sliding-mode control,” IEEE Trans. Fuzzy Syst., vol. 26, no. 2, pp. 899–914, Apr. 2018. [19] Y. Zhang, A. Khajepour, E. Hashemi, Y. Qin, and Y. Huang, “Reconfigurable model predictive control for articulated vehicle stability with   
pp. 308–317, Mar. 2020.[20] E. Kayacan, W. Saeys, H. Ramon, C. Belta, and J. M. Peschel, unmanned ground vehicle,” IEEE/ASME Trans. Mechatronics, vol. 23, no. 5, pp. 2023–2030, Oct. 2018. [21] C. Chen and M. Tomizuka, “Lateral control of commercial heavy vehicles,” Vehicle Syst. Dyn., vol. 33, no. 6, pp. 391–420, Jun. 2000. [22] L.-K. Chen and Y.-A. Shieh, “Jackknife prevention for articulated vehicles using model reference adaptive control,” Proc. Inst. Mech. Eng., D, J. Automobile Eng., vol. 225, no. 1, pp. 28–42, Jan. 2011. [23] S. Cao, Y. Qin, L. Zhao, and M. Shen, “Modeling the development of vehicle lateral control skills in a cognitive architecture,” Transp. Res. F: Traffic Psychol. Behav., vol. 32, pp. 1–10, Jul. 2015. [24] M. Abroshan, M. Taiebat, A. Goodarzi, and A. Khajepour, “Automatic steering control in tractor semi-trailer vehicles for low-speed maneuverability enhancement,” Proc. Inst. Mech. Eng., K, J. Multi-Body Dyn., vol. 231, no. 1, pp. 83–102, 2017. [25] Y. Liu, X. Ji, K. Yang, X. He, X. Na, and Y. Liu, “Finite-time optimized robust control with adaptive state estimation algorithm for autonomous heavy vehicle,” Mech. Syst. Signal Process., vol. 139, May 2020, Art. no. 106616. [26] P. Hingwe, J. Wang, M. Tai, and M. Tomizuka, “Lateral control of heavy vehicles for automated systems: Final report for MOU 313,” Univ. California, Berkeley, CA, USA, PATH Res. Rep. UCB-ITS-PRR-2003- 10. [27] A. Mary, A. Mathew, and J. Jacob, “A robust H-infinity control approach of uncertain tractor trailer system,” IETE J. Res., vol. 59, no. 1, pp. 38–47, 2014.   
[28] M. Tai and M. Tomizuka, “Nonlinear robust loop shaping controller design for automated lane guidance of heavy vehicles,” in Proc. Amer. Control Conf. (ACC), Chicago, IL, USA, Jun. 2000, pp. 2028–2032. [29] A.-T. Nguyen, P. Chevrel, and F. Claveau, “LPV static output feedback for constrained direct tilt control of narrow tilting vehicles,” IEEE Trans.   
[30] H. Zhang, X. Zhang, and J. Wang, “Robust gain-scheduling energyto-peak control of vehicle lateral dynamics stabilisation,” Vehicle Syst. Dyn., vol. 52, no. 3, pp. 309–340, 2014.   
[31] R. E. Benton and D. Smith, “A static-output-feedback design procedure for robust emergency lateral control of a highway vehicle,” IEEE Trans. Control Syst. Technol., vol. 13, no. 4, pp. 618–623, Jul. 2005.   
[32] X. Huang, H. Zhang, G. Zhang, and J. Wang, “Robust weighted gainscheduling $H _ { \infty }$ vehicle lateral motion control with considerations of steering system backlash-type hysteresis,” IEEE Trans. Control Syst. Technol., vol. 22, no. 5, pp. 1740–1753, Sep. 2014.   
[33] J. Loof, I. Besselink, and H. Nijmeijer, “Implementation and validation of a three degrees of freedom steering-system model in a full vehicle model,” Vehicle Syst. Dyn., vol. 57, no. 1, pp. 86–107, Jan. 2019.   
[34] M. Tai, P. Hingwe, and M. Tomizuka, “Modeling and control of steering system of heavy vehicles for automated highway systems,” IEEE/ASME Trans. Mechatronics, vol. 9, no. 4, pp. 609–618, Dec. 2004.   
[35] H. Imine and M. Djemai, “Switched control for reducing impact of vertical forces on road and heavy-vehicle rollover avoidance,” IEEE Trans. Veh. Technol., vol. 65, no. 6, pp. 4044–4052, Jun. 2016.   
[36] X. Clarys, C. Canudas-de-Wit, and H. Béchart, “Modeling and control of steering actuator for heavy duty vehicles,” in Proc. Eur. Control Conf. (ECC), Karlsruhe, Germany, Aug./Sep. 1999, pp. 1399–1404.   
[37] G. Baffet, A. Charara, and D. Lechner, “Estimation of vehicle sideslip, tire force and wheel cornering stiffness,” Control Eng. Pract., vol. 17, no. 11, pp. 1255–1264, 2009.   
[38] Z. Ma, X. Ji, and Y. J. Zhang Yang, “State estimation in roll dynamics for commercial vehicles,” Vehicle Syst. Dyn., vol. 55, pp. 313–337, 2017.   
[39] M. Doumiati et al., “Integrated vehicle dynamics control via coordination of active front steering and rear braking,” Eur. J. Control, vol. 19, no. 2, pp. 121–143, 2013.   
[40] S. Mobayen and V. J. Majd, “Robust tracking control method based on composite nonlinear feedback technique for linear systems with timevarying uncertain parameters and disturbances,” Nonlinear Dyn., vol. 70, no. 1, pp. 171–180, Oct. 2012.

![](images/948b770ffe4e82d9f889b17657a861328762150056e2504b9c9207bb1ae5e9a3.jpg)

Tao Xu received the B.S. degree in vehicle engineering from the Shandong University of Science and Technology, Qingdao, Shandong, China, in 2013, and the Ph.D. degree in mechanical engineering from the University of Science and Technology Beijing, Beijing, China, in 2019.

He is currently a Post-Doctoral Researcher in vehicle engineering with Tsinghua University, Beijing. His research interests include heavy vehicle design and control, and vehicle dynamics and control.

Yulong Liu received the B.S. degree from the Hefei University of Technology, Hefei, China, in 2016, and the Ph.D. degree in mechanical engineering from the State Key Laboratory of Automotive Safety and Energy, Tsinghua University, Beijing, China, in 2021.

![](images/286e3a1341a2b3bb7133b16a94be871597351748294c946049a48fdea6916730.jpg)

His research interests include vehicle electronics, automated heavy vehicle dynamics and control, and driver-vehicle shared control.

Xuanhao Cao received the B.S. degree from Jilin University, Changchun, China, in 2017, where he is currently pursuing the Ph.D. degree in control science and engineering.

His main research interests are intelligent vehicle modeling and control.

![](images/0041c21cf36963ac45734f377e521b4cbfb30f71a22cb56998ae592acc21d597.jpg)

Xuewu Ji received the B.S., M.S., and Ph.D. degrees in automotive engineering from the College of Automotive Engineering, Jilin University, Changchun, China, in 1987, 1990, and 1994, respectively.

![](images/b07bb3724bc66f9289b69d47673528b07e321120ec9a052f87e51a326137e672.jpg)

He is currently an Associate Professor with the State Key Laboratory of Automotive Safety and Energy, Tsinghua University, Beijing, China. His research interests include vehicle dynamics and control, and advanced steering system technology.

Dr. Ji received the National Science and Technology Progress Award for his achievements in the
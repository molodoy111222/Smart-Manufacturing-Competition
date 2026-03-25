# Adaptive Control of Unmanned Surface Vehicles in Dynamic Marine Environments with Time-Varying Parameter Estimation

Sami SOUISSI Research Laboratory of Marine Technology & Naval Systems Manzel Borguiba Bizerte, Tunisia sami.souissi76@gmail.com

Chiheb ZAOUI Research Laboratory of Marine Technology & Naval Systems Manzel Borguiba Bizerte, Tunisia chiheb.zaoui@gmail.com

Saber HACHICHA Research Laboratory of Marine Technology & Naval Systems Manzel Borguiba Bizerte, Tunisia hachicha.saber@gmail.com

Mohamed BOUKATTAYA   
Laboratory of Sciences and   
Techniques of Automatic control &   
computer engineering (Lab-STA)   
National school of engineering of sfax,   
University of sfax Tunisia   
mohamed.boukattaya@gmail.com

Abstract— This paper addresses the trajectory tracking of an Unmanned Surface Vehicle (USV) using a double-loop adaptive technique to handle unknown ocean currents and disturbances. An outer loop estimates ocean current velocity using a back stepping approach, while an inner loop compensates for disturbances and unknown dynamic parameters through adaptation laws. The designed inner loop generates an enhanced thrust for each USV propeller, facilitating the convergence of the real and virtual velocities of the USV. Lyapunov stability theory is used for formulating the control stability analysis and computation of the adaptation laws for the overall system. Simulations on the Cyber Ship II model demonstrate the controller’s ability to accurately track the desired trajectory. The results of these simulations provide evidence that the proposed controller performs successfully in achieving the desired trajectory tracking objectives.

Keywords: Unmanned surface vehicle (USV), kinematic control, backstepping approach, adaptive dynamic control, ocean current estimator, dynamic regressor, adaption laws, Lyapunov stability.

# I. INTRODUCTION

In light of the growing demand and extensive applicability of autonomous unmanned surface vehicles (USVs) for carrying out challenging missions in remote marine environments, including resource exploration, offshore surveillance, marine rescue, and oceanographic research [1-2]. Numerous companies, universities and ocean engineering communities, have dedicated their efforts to designing and enhancing advanced control systems to address the fundamental control challenges associated with USVs. As a result, the control issues concerning USVs have undergone extensive study and can be classified into the following types: position stabilization [3], path following [4], and trajectory tracking control [5-6]. In position stabilization missions, the primary objective is to keep the USV at a given destination point with a desired orientation, effectively minimizing both location and orientation errors. In path following tasks, the USV aims to traverse and navigate along a predetermined geometric reference path without considering specific time constraints. Conversely, motion control involves directing the USV to converge and accurately track a time-varying parameterized curve. this particular control problem has attracted considerable attention from diverse researchers due to its practical importance in achieving various control missions, as highlighted in [7]. It is important to highlight that the achievement of the marine activities mentioned above heavily relies on the automation capabilities, as well as the high maneuverability and control of the USV. In the same context it is important to know that the motion of the USV is often influenced by various lumped disturbances, including uncertainties, unmodeled dynamics induced by external factors, and environmental disturbances such as marine perturbations and ocean currents. These disturbances consistently affect the USV and can potentially compromise its stability. However, a significant challenge in the design of controllers for USVs lies in effectively addressing and mitigating the impact of uncertainty factors [8]. Over the past few decades, extensive research has focused on developing various nonlinear control strategies for USVs. The formulation of these control laws involves the utilization of techniques like model transformations and Lyapunov stability theory. The incorporation of the backstepping technique with other methodologies has demonstrated promise in efficiently addressing these factors, thereby enhancing the effectiveness of tracking control for USVs. In [9] The authors developed a controller using Lyapunov’s direct method and the backstepping technique to estimate in real-time the unknown parameters related to environmental disturbances and system uncertainties, enabling an under actuated ship to follow a prescribed path. In [10] an efficient neural network controller, incorporating an inner-outer loop control structure, is proposed to address trajectory-tracking control for a fully actuated USV under marine disturbances with unknown vehicle dynamics. In the outer loop, the backstepping-based kinematic controller generates a velocity control signal to ensure the convergence of the USV’s global tracking error. Simultaneously, the inner loop employs a neural network (NN) approach to produce a control torque, driving the actual USV velocity to match the desired velocity set by the outer loop. In [11], an adaptive neural tracking controller based on the backstepping method, incorporating a neural network and a neural shunting model with an auxiliary dynamic system, was designed. This controller is developed to handle unmodeled dynamics and external disturbances in the trajectory tracking control of a podded propulsion USV. Another solution to overcome the effects of the lumped disturbances acting on the USV is observer -based control, this technique has been used and integrated with various control methods to precisely approximate and compensate the effects of these uncertainties [12]. In [13], a terminal sliding mode observer-based approach was proposed to address the formation control problem of multiple surface vessels under external disturbances. The designed observer effectively estimates and compensates for marine perturbations within a finite time. In [14], an alternative approach is proposed to estimate and compensate for the unknown ocean currents acting on the USV. This method integrates a bio-inspired neural dynamics framework, which combines a motion planner with a Neurodynamics-based tracker and a current observer. The designed tracking controller provides an ocean currents estimation law and a compensation control law to guarantee a perfect tracking of the desired trajectory. The stability of this approach is rigorously demonstrated using Lyapunov stability theory. Sliding mode control (SMC) is another technique commonly used to address motion control challenges in USVs. Moreover, various control strategies have been integrated into this technique to achieve high accuracy in estimating uncertainties and disturbances, as well as in addressing the tracking control problem of USVs [15]. In this paper, the proposed approach employs an inner-outer loop control structure, integrating kinematic control with backstepping control and adaptive dynamic control. In the external control loop, a model for estimating ocean currents is designed, and adaptive update rules are established to dynamically predict the unmeasured components of the ocean current velocity on the fly. The inner loop of the control approach is designed based on the dynamic model of the USV. Adaptive laws are formulated to estimate the disturbance torque and the uncertain parameters of the system. Utilizing the information from the virtual velocity signal $\upsilon _ { c }$ obtained from the ocean currents estimator in the outer loop, the dynamic controller generates a control torque input. This control torque enables the USV to converge in realtime velocity to the desired virtual velocity already established by the outer loop. The proposed control method in this work offers several significant contributions, which are detailed as follows:

(i) In this study, we introduce an ocean currents estimator designed to establish accurate update laws for real-time computation of the unmeasured velocity components, and of ocean currents. Unlike previous works [14-15], our developed ocean currents estimator is versatile enough to handle all types of ocean currents.

(ii) By employing the regressor dynamics formulation, we propose a unified approach that allows adaptive updating laws to estimate both unknown dynamic parameters and external disturbances online.

Consequently, we can obtain estimates of external torque disturbances solely based on the USV's position and velocity information, eliminating the need to install a torque sensor in its navigation system.

This paper presents a comprehensive analysis of the USV's navigation in the presence of ocean currents and marine disturbances. In Section 2, we analyze the USV's behavior under these challenging environmental conditions. In Section 3, we define the problem statement, present the results of the adaptive controller, analyze the stability of the control system, and assess the convergence of the tracking errors. To demonstrate the effectiveness of the proposed controller, we perform numerical simulations in Section 4. Finally, Section 5 presents the conclusions of the study and outlines potential directions for future research.

# II. MODELING AND CONTROL OBJECTIVE

# A. Kikinematic and Dynamic Models

Describing the USV's motion with precision necessitates the definition of two reference coordinate frames that align with the conventions of the nautical environment [16]. Figure 1 depicts the designed frames. The first reference frame, denoted as $\mathfrak { R } _ { \ e } ( O _ { e } , X _ { e } , Y _ { e } , Z _ { e } )$ , is the inertial-fixed frame with its origin $O _ { e }$ fixed at a specific point. The $O _ { e } X _ { e }$ − axis points to the north, and the $O _ { e } Y _ { e }$ − axis points to the east. The second reference frame, denoted as $\mathfrak { R } _ { \ b } ( O _ { b } , X _ { b } , Y _ { b } , Z _ { b } )$ , is the body reference frame. Conventionally, its origin $O _ { b }$ is set along the centerline of the USV's body and on the water plane.

The $O _ { b } X _ { b }$ − axis is directed forward toward the bow, the $O _ { e } Y _ { e }$ − axis extends toward starboard, and the $O _ { b } Z _ { b } -$ axis points downward. In the general case, a marine vehicle's complete configuration requires consideration of six independent degrees of freedom (DOF) to determine its position and orientation. However, for most USVs, movements in three degrees of freedom roll, pitch, and heave are minimal and can be considered negligible. Therefore, the motion of the USV is assumed to be primarily planar, and only three degrees of freedom, namely surge, sway, and yaw, are considered when developing the control law [17]. Hence, the marine vessel's position-orientation is expressed as $\eta = \left[ x \quad y \quad \psi \right] ^ { T } \in \Re ^ { 3 \times 1 }$ where $\scriptstyle ( x , \ y )$ an $\psi$ are respectively the absolute position and the heading angle of the marine vessel referred to $X _ { e } - \mathrm { a n d } Y _ { e } -$ axis. Furthermore, the velocity of the marine ship in the bodyfixed reference frame $\Re _ { \textit { b } }$ can be represented by the vector $ { \boldsymbol \upsilon } = \left[ {  { \boldsymbol \mu } } _ { \mathrm { ~  ~ { ~ \boldsymbol ~ \nu ~ } ~ } } \ r \right] ^ { T } \in \mathfrak { R } ^ { 3 \times 1 }$ , where $u$ and $\nu$ represent the surge and sway velocities, and $r$ denotes the yaw velocity.

The general kinematic model of the USV is described by the ordinary differential equation.

$$
\begin{array} { r } { \dot { \eta } = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { c } { u } \\ { \nu } \\ { r } \end{array} \right] = R ( \psi ) \upsilon } \end{array}
$$

$R \left( \psi \right) \in \Re ^ { 3 \times 3 }$ represents the yaw rotation matrix and satisfies the following relationships

$$
\begin{array} { r l } & { \left\| R ( \psi ) \right\| = 1 ; R ^ { - 1 } \left( \psi \right) = R ^ { T } \left( \psi \right) ; \dot { R } \left( \psi \right) = R ( \psi ) S \left( r \right) ; } \\ & { \mathrm { w h e r e } S \left( r \right) = \left[ \begin{array} { l l l } { 0 } & { - r } & { 0 } \\ { r } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } \end{array} \right] . } \end{array}
$$

Considering the impact of unknown marine currents, equation (Eq. 1) is expressed in the following form:

$$
\dot { \eta } = R \left( \psi \right) \upsilon + \nu _ { _ c }
$$

In this study, the ocean currents are considered to be timevarying. As a result, the vector $\nu _ { c }$ representing these currents takes the following form: $\nu _ { c } = \left[ \nu _ { c x } \quad \nu _ { c y } \quad 0 \right] ^ { T } \in \Re ^ { 3 \times 1 }$ Where $\nu _ { c x }$ and $\nu _ { c y }$ correspond to the active components of the velocity vector of the ocean current.

![](images/3f07879e71c0786ab729f0c2180ec455ea23627338c5744f988a8581a4f558e2.jpg)  
Fig. 1. The USV frames and Coordinate systems.

The kinematic equation (Eq. 3) governing the motion of the USV is derived from the following system of equations:

$$
\dot { \eta } = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { c c c } { u } \\ { \nu } \\ { r } \end{array} \right] + \left[ \begin{array} { c c c } { \nu _ { c x } } \\ { \nu _ { c y } } \\ { 0 } \end{array} \right]
$$

The trajectory that the virtual USV aims to follow can be represented by the following equation.

$$
\left\{ \begin{array} { l l } { \dot { x } _ { d } = \cos \psi _ { d } . u _ { d } - \sin \psi _ { d } . \nu _ { d } } \\ { \dot { y } _ { d } = \sin \psi _ { d } . u _ { d } + \cos \psi _ { d } . \nu _ { d } } \\ { \dot { \psi } _ { d } = r _ { d } } \end{array} \right.
$$

$\eta _ { d } = \left[ x _ { d } \quad y _ { d } \quad \psi _ { d } \right] ^ { T } \in \mathfrak { R } ^ { 3 \times 1 } \quad \mathrm { ~ a n d ~ } \quad \upsilon _ { d } = \left[ u _ { d } \quad \nu _ { d } \quad r _ { d } \right] ^ { T } \in \mathfrak { R } ^ { 3 \times 1 }$ are the desired posture and velocity vectors respectively. Equation (5) can be expressed in the following form:

$$
\left\{ \begin{array} { l } { { u _ { d } = \dot { x } _ { d } \cos \psi _ { d } + \dot { y } _ { d } \sin \psi _ { d } } } \\ { { \nu _ { d } = \dot { y } _ { d } \cos \psi _ { d } - \dot { x } _ { d } \sin \psi _ { d } } } \\ { { r _ { d } = \dot { \psi } _ { d } } } \end{array} \right.
$$

The dynamic model of the fully actuated USV is given by:

$$
M \ddot { \eta } + C ( \upsilon ) \dot { \eta } + D ( \upsilon ) \dot { \eta } = \tau + \tau _ { d }
$$

Where the inertia matrix $M$ , is a $3 \mathrm { x } 3$ matrix belonging to $\Re ^ { 3 \times 3 }$ , incorporates both the rigid-body mass $M _ { R B } \in \mathfrak { R } ^ { 3 \times 3 }$ and the hydrodynamic added mass $M _ { \mathit { A } } ; \mathit { C } ( \nu ) \in \Re ^ { 3 \times 3 }$ is the matrix representing Coriolis and centripetal forces, which can be divided into two components $C _ { _ { R B } } ( \upsilon )$ and $C _ { A } \left( \upsilon \right)$ ; $D ( \upsilon ) \in \mathfrak { R } ^ { 3 \times 3 }$ is the damping matrix, obtained by adding the contribution of both linear damping forces $D _ { \phantom { } _ { L } }$ and the nonlinear forces $D _ { \scriptscriptstyle { N L } }$ . The general form and expressions of these matrices are given as follows:

$$
\begin{array} { r l } { M = M _ { _ { R B } } + M _ { _ { A } } = \left[ \begin{array} { c c c } { m _ { _ { 1 1 } } } & { 0 } & { 0 } \\ { 0 } & { m _ { _ { 2 2 } } } & { m _ { _ { 2 3 } } } \\ { 0 } & { m _ { _ { 2 3 } } } & { m _ { _ { 3 3 } } } \end{array} \right] ; } & { { } } \\ { C ( \nu ) = C _ { _ { R B } } ( \nu ) + C _ { _ { A } } ( \nu ) = \left[ \begin{array} { c c c } { 0 } & { 0 } & { c _ { _ { 1 3 } } ( \nu ) } \\ { 0 } & { 0 } & { c _ { _ { 2 3 } } ( \nu ) } \\ { - c _ { _ { 1 3 } } ( \nu ) } & { - c _ { _ { 2 3 } } ( \nu ) } & { 0 } \end{array} \right] } & { { } } \end{array}
$$

$$
c _ { 1 3 } \left( \upsilon \right) = - m _ { 2 2 } \nu - m _ { 2 3 } r \qquad \mathrm { a n d } \qquad c _ { 2 3 } \left( \upsilon \right) = m _ { 1 1 } u
$$

$$
D \left( \upsilon \right) = D _ { \cal L } + D _ { \scriptscriptstyle { N L } } \left( \upsilon \right) = \left[ \begin{array} { c c c } { { d _ { 1 1 } \left( u \right) } } & { { 0 } } & { { 0 \nonumber } } \\ { { 0 } } & { { d _ { 2 2 } \left( \upsilon , r \right) d _ { 2 3 } \left( \upsilon , r \right) } } \\ { { 0 } } & { { d _ { 3 2 } \left( \upsilon , r \right) d _ { 3 3 } \left( \upsilon , r \right) \nonumber } } \end{array} \right]
$$

In (8) - (10):

$$
\begin{array} { r l r } & { m _ { 2 2 } = m - { Y _ { \nu } } \ ; \ m _ { 2 3 } = m . \ x _ { G } - { Y _ { \cdot } } \ ; \ m _ { 3 2 } = m . \ x _ { G } - N _ { \nu } ; \quad m _ { 3 3 } = I _ { z } - N _ { \nu } } \\ & { \ d _ { 1 1 } \left( u \right) = - { ( X _ { u } + X _ { | u | \nu } \left| \nu \right| ) } \ ; \qquad \ d _ { 2 2 } \left( \nu , r \right) = - { ( Y _ { \nu } + { Y _ { | r | \nu } } \left| r \right| } + Y _ { \nu \nu } \left| \nu \right| ) ; } \\ & { d _ { 2 3 } \left( \nu , r \right) = - { ( Y _ { r } + Y _ { | r | r } \left| r \right| } + Y _ { | \nu | r } \left| \nu \right| ) ; \ d _ { 3 2 } \left( \nu , r \right) = - { ( N _ { \nu } + N _ { | r | \nu } \left| r \right| } + Y _ { | \nu | \nu } \left| \nu \right| ) } \\ & { d _ { 3 2 } \left( \nu , r \right) = - { ( N _ { \nu } + N _ { | r | \nu } \left| r \right| } + Y _ { | \nu | \nu } \left| \nu \right| ) ; \quad \ d _ { 3 3 } \left( \nu , r \right) = - { ( N _ { r } + Y _ { | r | r } \left| r \right| } + N _ { | \nu | r } \left| \nu \right| ) } \end{array}
$$

Where $m$ is the USV's mass, $I _ { z }$ is the inertia moment of the USV, $x _ { G }$ is the center of gravity coordinate for the USV. $X _ { \dot { u } } , Y _ { \dot { \nu } } , Y _ { \dot { r } } , N _ { \dot { r } }$ and $N _ { \dot { \nu } }$ are the added masses. $X _ { u } ~ , ~ Y _ { \nu } ~ , ~ Y _ { r }$ , $N _ { \nu } , N _ { r }$ $, N _ { r } \ , \ X _ { u | u | } \ , \ Y _ { v | v | } \ , \ Y _ { | v | r } , Y _ { | r | v } \ , \ Y _ { r | r | } \ , \ N _ { v | v | } \ , \ N _ { | r | v }$ and $N _ { r | r | }$ are the damping coefficients. For further details about the hydrodynamic parameters, the reader can refer to [16].

$\boldsymbol { \tau } = \left[ \tau _ { u } \quad \tau _ { \nu } \quad \tau _ { r } \right] ^ { T } \in \mathfrak { R } ^ { n \times 1 }$ represents the control forces and moments within the body-fixed coordinate system, which are produced by actuators or control mechanisms.

$\begin{array} { r l } { \boldsymbol { \tau } _ { d } = \left[ \boldsymbol { d } _ { \boldsymbol { u } } ^ { } \quad \boldsymbol { d } _ { \boldsymbol { \nu } } ^ { } \quad \boldsymbol { d } _ { \boldsymbol { r } } ^ { } \right] ^ { T } \in \Re ^ { n \times 1 } } \end{array}$ is the vector that characterizes external disturbance forces and moments within the same coordinate system.

The dynamic model of the fully actuated USV fulfills the following properties:

Property 1: The inertia matrix is described as symmetric, positive-definite, and non-singular.

Furthermore, it satisfies the following inequality.

$$
m _ { \operatorname* { m i n } } \left\| \zeta \right\| ^ { 2 } \leq \zeta ^ { T } M \zeta \leq m _ { \operatorname* { m a x } } \left\| \zeta \right\| ^ { 2 } ; \forall \xi \in \mathfrak { R } ^ { n \times 1 }
$$

Where mmin and mmax are known positive scalar constants.

Property 2: $\dot { M } - 2 C ( \upsilon )$ is antisymmetric and fulfills the subsequent equation:

$$
X ^ { T } \left( { \dot { M } } \ - 2 C ( \upsilon ) \right) X = 0 ; \ \forall X \in \ \mathfrak { R } ^ { n \times 1 }
$$

Property 3: The hydrodynamic damping matrix $D ( \upsilon )$ is asymmetrical and strictly positive.

Property 4: In order to create a robust adaptive control scheme to modeling errors, it is essential to express the dynamics of the system in a linear manner, using the dynamic formulation of the regressor as presented in the following equation:

$$
M \dot { \boldsymbol { \upsilon } } + C \big ( \boldsymbol { \upsilon } \big ) \boldsymbol { \upsilon } + D \big ( \boldsymbol { \upsilon } \big ) \boldsymbol { \upsilon } = \boldsymbol { Y } \big ( \boldsymbol { \upsilon } , \dot { \boldsymbol { \upsilon } } \big ) \Theta
$$

Where $\Theta \in \Re ^ { p \times 1 }$ represents the vector of uncertain parameters associated with a system. It includes properties such as mass, moment of inertia, friction coefficients, and other characteristics of the system. $Y \left( \upsilon , \dot { \upsilon } \right) \in \Re ^ { n \times p }$ is the dynamic regressor matrix. The variable $\operatorname { \prime p } ^ { \phantom { \prime } }$ signifies the number of parameters in the dynamics of USVs.

# B. Position-Tracking Error Dynamics

The position tracking errors can be defined in the fixed terrestrial reference as follows:

$$
e _ { \eta } = \eta _ { d } - \eta = { \left[ e _ { x } \atop e _ { y } \right] } = { \left[ \begin{array} { l } { x _ { d } - x } \\ { y _ { d } - y } \\ { \psi _ { d } - \psi } \end{array} \right] }
$$

The equivalent tracking error is given as follows:

$$
\eta _ { e } = { \left[ \begin{array} { l } { x _ { e } } \\ { y _ { e } } \\ { \psi _ { e } } \end{array} \right] } = { \left[ \begin{array} { l l l } { \cos \psi } & { \sin \psi } & { 0 } \\ { - \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] } { \left[ \begin{array} { l } { e _ { x } } \\ { e _ { y } } \\ { e _ { \psi } } \end{array} \right] } = R ^ { T } ( \psi ) ~ e _ { \eta }
$$

From Equation (4) and Equation (5), the time derivatives of the equivalent tracking error $\dot { \eta } _ { e }$ can be expressed as follows:

$$
\left\{ \begin{array} { l l } { \dot { x } _ { e } = r y _ { e } + u _ { d } \cos \psi _ { e } - \nu _ { d } \sin \psi _ { e } - u - \nu _ { c x } \cos \psi - \nu _ { c y } \sin \psi } \\ { \dot { y } _ { e } = - r x _ { e } + u _ { d } \sin \psi _ { e } + \nu _ { d } \cos \psi _ { e } - \nu + \nu _ { c x } \sin \psi - \nu _ { c y } \cos \psi } \\ { \dot { \psi } _ { e } = r _ { d } - r } \end{array} \right.
$$

# III. ANALYSIS OF PROPOSED CONTROLLER

In this section, we adopt a mixed control strategy including two distinct loops: an external kinematic loop and an internal dynamic loop. In the outer-loop, an ocean current estimator is constructed based on the kinematic model of the USV with the backstepping technique, to develop suitable update laws for the unknown ocean current velocities, enabling their estimation, and to generate a virtual velocity $\upsilon _ { c }$ that ensures accurate position tracking of the USV. While the inner loop is established based on the dynamic model, it generates the control torque required to drive the actual velocity of the USV to converge with the virtual velocity previously developed by the outer loop. Using property 4, the nonlinear vehicle dynamics parameters are estimated and the time-varying external disturbances are compensated.

# A. Kinematic controller

The primary goal of this section is to estimate the unmeasured components of the ocean current velocity, thus creating a virtual velocity $\upsilon _ { c }$ that allows the USV to follow the desired position. In the outer-loop control structure, an ocean current estimator is developed by combining the back stepping technique with Lyapunov stability theory. The following assumptions are necessary for the controller's development

Assumption 1 [17,18] The component of the velocity vector of the USV $\nu$ along the $Y _ { b } -$ axis is constrained by an unknown positive real value, so that su $\| \nu ( t ) \| \leq S _ { w }$ .

Assumption 2 [17,18] The lumped of the external disturbances $d _ { i } \left( i = u , ~ \nu , ~ r \right)$ are limited by positive real value $d _ { i \mathrm { \ m a x } } \ ;$ i.e., $\left\| d _ { i } \right\| \le d _ { i { \mathrm { ~ m a x } } }$ ,where $d _ { i \operatorname* { m a x } } \big ( i = u , ~ \nu , ~ r \big )$ are positive constants with unspecified values.

Assumption 3 [17,18] The velocity of the ocean currents is considered time-varying and is bounded by a positive limit $\nu _ { c \mathrm { \ m a x } } \sim 0$ . Such that $\left. \nu _ { c } \right. = \sqrt { \nu _ { c x } ^ { 2 } + \nu _ { c y } ^ { 2 } } \leq \nu _ { c \mathrm { \ m a x } }$ .

Assumption 4 [19] The desired posture $\boldsymbol { \eta _ { d } } = \left[ \boldsymbol { x _ { d } } \quad \boldsymbol { y _ { d } } \quad \boldsymbol { \psi _ { d } } \right] ^ { T }$ and its first derivative are smooth and time-varying bounded; i.e., for all $t \succ 0$ , there exist positive constants $\rho _ { _ i }$ , $i = 1$ , 2 such that $\left\| \eta _ { d } \right\| \le \rho _ { 1 }$ and $\left\| \dot { \eta } _ { d } \right\| \leq \rho _ { 2 }$

Assumption 5 All unknown variables, including the components of current velocities $\nu _ { c x } \mathrm { ~ , ~ } \nu _ { c y }$ , the components of the vector of uncertainties of the USV parameters $\Theta$ , as well as the components of the vector of external disturbances $\tau _ { d }$ which will subsequently be estimated and compensated by the estimation laws , are assumed to be constant or to have slow variations. So that $\left( { \dot { \ast } } \right) = 0$ .

# 1) Design of Kinematic Controller

To guarantee the tracking of the USV position, a stability analysis of the outer loop controller is conducted using the following Lyapunov candidate function:

$$
V = \frac { 1 } { 2 } { \eta _ { e } } ^ { T } . \eta _ { e } + \frac { 1 } { 2 k _ { c x } } \tilde { \nu } _ { c x } ^ { 2 } + \frac { 1 } { 2 k _ { c y } } \tilde { \nu } _ { c y } ^ { 2 }
$$

Where $k _ { c x }$ and $k _ { c y }$ are positive constant. $\tilde { \nu } _ { _ { c x } } = \nu _ { _ { c x } } - \hat { \nu } _ { _ { c x } }$ and $\tilde { \nu } _ { { } _ { c y } } = \nu _ { { } _ { c y } } - \hat { \nu } _ { { } _ { c y } }$ are the estimation errors of the ocean current velocities.

The first time derivative of Lyapunov candidate function can be written as follows:

$$
\dot { V } = x _ { e } \dot { x } _ { e } + y _ { e } \dot { y } _ { e } + \psi _ { e } \dot { \psi } _ { e } + \frac { 1 } { k _ { c x } } \tilde { \nu } _ { c x } \dot { \tilde { V } } _ { c x } + \frac { 1 } { k _ { c y } } \tilde { \nu } _ { c y } \dot { \tilde { V } } _ { c y }
$$

When we replace (17) into the above equation, we obtain:

$$
\begin{array} { l } { \dot { V } = x _ { e } \left( u _ { d } \cos \psi _ { e } - \nu _ { d } \sin \psi _ { e } - u - \hat { \nu } _ { c x } \cos \psi - \hat { \nu } _ { c y } \sin \psi \right) } \\ { + \tilde { \nu } _ { c x } ( - x _ { e } \cos \psi + y _ { e } \sin \psi + \displaystyle { \frac { 1 } { k _ { c x } } } \dot { \tilde { \nu } } _ { c x } ) } \\ { + y _ { e } \left( u _ { d } \sin \psi _ { e } + \nu _ { d } \cos \psi _ { e } - \nu + \hat { \nu } _ { c x } \sin \psi - \hat { \nu } _ { c y } \cos \psi \right) } \\ { + \tilde { \nu } _ { c y } ( - x _ { e } \sin \psi - y _ { e } \cos \psi + \displaystyle { \frac { 1 } { k _ { c y } } } \dot { \tilde { \nu } } _ { c y } ) + \psi _ { e } \left( r _ { d } - r \right) } \end{array}
$$

Now, considering the adaptive kinematic control law:

$$
\boldsymbol { \upsilon } _ { c } = \left[ \begin{array} { c } { u _ { c } } \\ { \nu _ { c } } \\ { r _ { c } } \end{array} \right] = \left[ \begin{array} { c } { k _ { 1 } x _ { e } + u _ { d } \cos \psi _ { e } - \nu _ { d } \sin \psi _ { e } - \hat { \nu } _ { c x } \cos \psi - \hat { \nu } _ { c y } \sin \psi } \\ { k _ { 2 } y _ { e } + u _ { d } \sin \psi _ { e } + \nu _ { d } \cos \psi _ { e } + \hat { \nu } _ { c x } \sin \psi - \hat { \nu } _ { c y } \cos \psi } \\ { k _ { 3 } \psi _ { e } + r _ { d } } \end{array} \right]
$$

where $k _ { 1 } , k _ { 2 }$ and $k _ { 3 }$ are positive constant.

The update laws governing the unknown current velocities is given by:

$$
\begin{array} { r } { \left\{ \dot { \hat { V } } _ { c x } = k _ { c x } ( - x _ { e } \cos \psi + y _ { e } \sin \psi ) \right. } \\ { \left. \dot { \hat { V } } _ { c y } = k _ { c y } \left( - x _ { e } \sin \psi - y _ { e } \cos \psi \right) \right. } \end{array}
$$

Finally, the expression of time derivative of $V$ is reduced to:

$$
\dot { V } = - k _ { 1 } x _ { e } ^ { 2 } - k _ { 2 } y _ { e } ^ { 2 } - k _ { 3 } \psi _ { e } ^ { 2 }
$$

Based on the above equations, it is clear that $V \geq 0$ and $\dot { V } \leq 0$ . Hence, according to the Lyapunov criteria, we can assert that the Lyapunov function $V$ a monotonically decreasing function within the closed-loop system and remains bounded bellows by zero. According to hypothesis 4, based on the boundedness of the desired posture $\eta _ { d }$ , we can assume two significant assertions based on the corresponding equations. Similarly, by examining Eq. (5), we can conclude that the components of the desired velocity vectors $u _ { d } ~ , ~ \nu _ { d }$ and $r _ { d }$ are also bounded. Likewise, based on assumption (3) and given that the actual ocean currents $\nu _ { c x }$ and $\nu _ { c y }$ , as well as the estimation errors $\tilde { \nu } _ { c x }$ and $\tilde { \nu } _ { { } _ { c y } }$ , are bounded, it can be inferred that the estimated ocean currents $\hat { \nu } _ { c x }$ and $\hat { \nu } _ { c y }$ are bounded. Based on this above analysis, using Eq.(16) it is possible to verify the boundedness of the second temporal derivative of $\ddot { V }$ , and thus, we can see that $\dot { V }$ is uniformly continuous. We can conclude that $\operatorname* { l i m } _ { t  \infty } \dot { V } ( t ) = 0 . \mathrm { S o } \operatorname* { l i m } _ { t  \infty } x _ { e } ( t ) = 0 , \operatorname* { l i m } _ { t  \infty } y _ { e } ( t ) = 0$ and $\operatorname* { l i m } _ { t  \infty } \psi _ { e } ( t ) = 0$ .

# B. Dynamic controller

The objective of this section is to evaluate in real time the external disturbances and the parametric uncertainties of the system in order to compensate them. The designed controller generates a control torque input $\tau$ able to conduct the actual vehicle with real-time velocity $\upsilon$ to converge to the virtual velocity $\upsilon _ { c }$ already developed by the outer loop, To ensure the velocity tracking error converges to zero, it is regulated as follows: $e _ { \upsilon } ( t ) = \upsilon _ { c } ( t ) - \upsilon ( t )$

The appropriate control input $\tau$ is given as follows:

$$
\tau = M \dot { \upsilon } _ { c } + C \big ( \upsilon \big ) \upsilon _ { c } + D \big ( \upsilon \big ) \upsilon + K _ { p } e _ { \upsilon } - \hat { \tau } _ { d }
$$

Where $K _ { p } > 0$ is a diagonal positive definite matrix,

Using the property 4, the Eq. (23) can be written as follows:

$$
\tau = Y ( \nu , \upsilon _ { c } , \dot { \upsilon } _ { c } ) \ \hat { \Theta } + K e _ { \upsilon } - \ \hat { \tau } _ { d }
$$

Where $\hat { \Theta } \in \mathfrak { R } ^ { 9 \times 1 }$ represents the estimated vector of the parameter uncertainties of the USV, and is given by:

$$
\Theta = \left[ m _ { 1 1 } \quad m _ { 2 2 } \quad m _ { 2 3 } \quad m _ { 3 3 } \quad d _ { 1 1 } \quad d _ { 2 2 } \quad d _ { 2 3 } \quad d _ { 3 2 } \quad d _ { 3 3 } \right] ^ { T }
$$

$Y \left( \nu , \nu _ { { c } } , \dot { \nu } _ { { c } } \right) \in \mathfrak { R } ^ { 3 \times 9 }$ is the dynamic regressor matrix. The terms of the regressor matrix are calculated as following : $Y _ { i \textit { j } } = \frac { \partial Y _ { i } } { \partial \theta _ { \boldsymbol { J } } }$

$$
Y _ { i } = \sum _ { j = 1 } ^ { 3 } \textit { \textbf { m } } _ { i j } \cdot \frac { \partial \textit { \textbf { \textit { v } } _ { c \textit { j } } } } { \partial t } + \sum _ { j = 1 } ^ { 3 } \textit { \textbf { c } } _ { i j } \cdot \textit { \textbf { \textit { v } } _ { c \textit { j } } } + \sum _ { j = 1 } ^ { 3 } \textit { \textbf { d } } _ { i j } . \textit { \textbf { \textit { v } } _ { c \textit { j } } }
$$

The dynamic behavior of the closed loop system is given by:

$$
M \ \dot { e } _ { \upsilon } + C \ e _ { \upsilon } + K \ e _ { \upsilon } = \ \tilde { \tau } _ { d } - Y ( \upsilon , \upsilon _ { c } , \dot { \upsilon } _ { c } ) \ \tilde { \Theta }
$$

Where $\tilde { \Theta } = \Theta - \hat { \Theta }$ defines the parameter estimation error and $\tilde { \tau } _ { d } = \tau _ { d } - \hat { \tau } _ { d }$ represents the errors in the estimation of the external disturbances forces.

To prove the stability of the proposed dynamic control law Eq. (27), we will choose the Lyapunov candidate function $V$ :

$$
{ \boldsymbol { V } } = { \frac { 1 } { 2 } } { \boldsymbol { e } } _ { \upsilon } ^ { \ T } { \boldsymbol { M } } \ { \boldsymbol { e } } _ { \upsilon } + { \frac { 1 } { 2 } } { \tilde { \boldsymbol { p } } } ^ { T } \ \Gamma \ { \boldsymbol { \tilde { p } } } + { \frac { 1 } { 2 } } \ { \tilde { \tau } } _ { d } ^ { T } \ K _ { d } \ { \boldsymbol { \tilde { \tau } } } _ { d }
$$

Where $K _ { d }$ and $\Gamma$ are diagonal positive definite matrices.

The time derivative of Eq. (28) is computed as:

$$
\dot { V } = e _ { \upsilon } ^ { \ T } M \ \dot { e } _ { \upsilon } + \frac { 1 } { 2 } e _ { \upsilon } ^ { T } \dot { M } \ e _ { \upsilon } + \tilde { \Theta } ^ { T } \ \Gamma \ \dot { \tilde { \Theta } } + \tilde { \tau } _ { d } ^ { T } \ K _ { d } \ \dot { \tilde { \tau } _ { d } }
$$

By using the fact that the matrices $K _ { d }$ and $\Gamma$ are diagonal, it is easy to prove ${ \tilde { \tau } _ { d } } ^ { T } K _ { d } \dot { \tilde { \tau } } _ { d } = \dot { \tilde { \tau } } _ { d } ^ { T } K _ { d } \tilde { \tau } _ { d } = K _ { d } \dot { \tilde { \tau } } _ { d } ^ { T } \tilde { \tau } _ { d }$ and $\tilde { \Theta } ^ { T } \ \Gamma \ \dot { \tilde { \Theta } } = \dot { \tilde { \Theta } } ^ { T } \ \Gamma \ \tilde { \Theta }$ , Then $\dot { V }$ can be expressed as:

$$
\dot { V } = - e _ { \upsilon } ^ { T } K _ { p } ~ e _ { \upsilon } + ( e _ { \upsilon } ^ { \ T } + K _ { d } ~ \dot { \tilde { \tau } } _ { d } ^ { T } ) . \tilde { \tau } _ { d } + ( - e _ { \upsilon } ^ { \ T } Y + \dot { \tilde { \Theta } } ^ { T } ~ \Gamma ) . \tilde { \Theta }
$$

To ensure $\dot { V } \leq 0$ we must considered the following system:

$$
\left\{ \begin{array} { l } { { \dot { \tilde { \tau } } _ { d } = - { e _ { \upsilon } } ^ { T } ( { K _ { d } } ^ { - 1 } ) ^ { T } } } \\ { { \dot { \tilde { \Theta } } ~ = ~ ( \Gamma ^ { - 1 } ) ^ { T } Y ^ { T } e _ { \upsilon } } } \end{array} \right.
$$

If we choose the law of adaptation of external disturbances forces as follows:

$$
\dot { \hat { \tau } } _ { d } = e _ { \upsilon } ( K _ { d } ^ { \phantom { } - 1 } ) ^ { T }
$$

And the following parametric adaptation law:

$$
\dot { \hat { \Theta } } \ = \ ( \Gamma ^ { - 1 } ) ^ { T } Y ^ { T } e _ { \upsilon }
$$

Then, Eq. (30) simplifies to $\dot { V } = - e _ { \upsilon } ^ { T } K ~ e _ { \upsilon } < ~ 0$ . We can deduce that $V \geq 0$ and $\dot { V } \leq 0$ . Hence we can further conclude that $V$ is globally uniformly ultimately bordered and converges to a finite limit $l$ and verifies the following condition holds $0 \leq l \leq V \leq V \left( 0 \right) < \infty$ .

The architecture of the proposed controller is shown in Fig. 2.

![](images/05968148333786d1fa7f406360b08129137ae3236146e0d551b80e3a6c1d6477.jpg)  
Fig. 2. Block diagram of the proposed controller

This section presents a computer simulation using a planar model of the experimental marine vehicle, Cyber Ship II [20]. The simulation aims to track a specific desired trajectory, defined as follows:

$$
\eta _ { d } = \left[ 0 . 5 . \left[ ( 2 0 + \cos ( \frac { 3 6 } { 5 0 } t ) ) . ( \cos ( \frac { 6 } { 5 0 } t ) ) \right] \right]
$$

The initial location of the marine vehicle is set to: $\eta ( 0 ) = \left[ 1 0 \ m \quad 0 \ m \quad \pi / 3 \ r d \right] ^ { T } .$

The disturbance vector is selected similar to [22]:

$$
d ( t ) = \left[ 1 + 0 . 1 \sin ( 0 . 2 t ) + 0 . 3 \sin ( 0 . 4 t ) + 0 . 3 \cos ( 0 . 2 t ) \right]
$$

The USV is subjected to unknown time varying ocean currents are given as:

$$
\nu _ { c } ( t ) = \left[ 1 . 5 \sin ( 0 . 4 t ) 1 . 5 \cos ( 0 . 4 t ) 0 \right] ^ { T }
$$

The proposed adaptive controller uses control gains set to : $\mathbf { k } _ { 1 } = \mathbf { k } _ { 2 } = \mathbf { k } _ { 3 } = 1 0$ ; ${ \bf k } _ { \mathrm { c x } } { = } { \bf k } _ { \mathrm { c y } } { = } 1 5$ ; ${ \mathrm { K } } { = } 3 0 0$ ; $\Gamma = \ 5 0 0 . \ I _ { 9 \times 9 }$ and $k _ { d } = ~ 3 0 0 . ~ I _ { 3 \times 1 }$ . The simulation runs for 118 seconds to evaluate the controller's performance, with tracking performance and control inputs shown in Figures 3 through 8.

![](images/1a06aa5112adcd5408ef74ef58f31686b49b77c07bf39d299ba64d4073063ccc.jpg)  
Figures 3, 4, and 5 illustrate the USV's trajectory tracking control, time responses, and tracking errors, respectively. These figures demonstrate that the designed controller enables the USV to follow the desired trajectory with high precision.

![](images/794aff61aecbad7a6028462432c37704fba398a2eb17814d86acebbf3567fe91.jpg)  
Fig.3. Position tracking of the Fully- actuated USV   
Fig. 4. Temporal variation of the trajectories.the USV

![](images/4f9b8d2206b070c8524000987df193cac40051d924f257093f509e47ec417411.jpg)  
Fig.5. The posture tracking errors of the fully-actuated USV

![](images/a8ab1badf860bcbe4112c76b2ead6f29efeca69b4d5b326c8285b326ffd8b911.jpg)  
Figure 6 shows that the USV's actual velocities converge to the commanded velocities set by the adaptive kinematic controller.   
Fig. 6. Control velocities

Also, the estimation of the ocean currents governed by the proposed estimation law (21) are illustrated in Fig.7. Moreover, the time responses of control inputs efforts produced by the proposed controller (24) are shown in Fig. 8.

![](images/e70e1a37e0c73719a4fe7f9809c62e9d210ab8d3941c4f17a5e9662bbf3894b8.jpg)  
Fig. 7. The estimation result of the ocean currents

![](images/1ef05fa95ed6d9400978fff32f7d1af292ef37d5979c8a661731b40114a7dbb6.jpg)  
Fig. 8. Curves of the adaptive control input efforts.

# V. CONCLUSIONS

This paper presents an adaptive double-loop controller for trajectory tracking of an unmanned surface vehicle, addressing dynamic uncertainties, external disturbances, and ocean currents. The control scheme includes update laws to estimate and compensate for unknown parameters and disturbances. Stability is proven using Lyapunov theory, and simulation results validate the controller's robustness.

# REFERENCES

[1] Edoardo I. Sarda\*, Huajin Qu, and Karl D. von Ellenrieder " Stationkeeping control of an unmanned surface vehicle exposed to current and wind disturbances ", Ocean Engineering, vol. 127, pp. 305–324, 2016.   
[2] He, W., Yin, Z., Sun, C.Y.. "Adaptive neural network control of a marine vessel with constraints using the asymmetric barrier Lyapunov function". IEEE Trans. Cybern. 47 (7), 1641–1651, 2017.   
[3] Zhang, J., Yu, S. and Yan, Y. "Fixed-time extended state observer based trajectory tracking and point stabilization control for marine vessels with uncertainties and disturbances"Ocean Engineering, vol.186, pp.106–109, 2019. [4] Yingjie Deng a, Xianku Zhang a,\*, Namkyun ${ \mathrm { I m ~ b } } , ^ { * * }$ , Guoqing Zhang a, Qiang Zhang c " Event-triggered robust fuzzy path following control for underactuated ships with input saturation", Ocean Engineering, vol.186, pp. 106–122, 2019.   
[5] Sami Souissi, Mohamed Boukattaya , Tarak Damak and Samir Nejim," Adaptive control for fully-actuated autonomous surface vehicle with uncertain model and unknown ocean currents", Ocean Engineering, vol. 217, pp.108– 147, 2020.   
[6] Z. Shen, Q. Wang, Sheng. Dong, and H. Yu, "Dynamic surface control for tracking of unmanned surface vessel with prescribed performance and asymmetric time-varying full state constraints", Ocean Engineering, vol. 253, 111319, 2022.   
[7] S. He, S.-L. Dai, and F. Luo, "Asymptotic trajectory tracking control with guaranteed transient behavior for MSV with uncertain dynamics and external disturbances,'' IEEE Trans. Ind. Electron., vol. 66, no. 5, pp. 3712-3730, May 2019.   
[8] Fu, M., Wang, T., Wang, C. "Fixed-time trajectory tracking control of a full state constrained marine surface vehicle with model uncertainties and external disturbances". Int. J. Control Autom. Syst, vol. 13, pp. 1331–1345, 2019. [9] K.D. Do, Z.P. Jiang, J. Pan, "Robust adaptive path following of underactuated ships ", Automatica, vol.40, pp. 929–944, 2004.   
[10] C. Pan, X. Lai, S. Yang, and M. Wu, "An efficient neural network approach to tracking control of an autonomous surface vehicle with unknown dynamics", Expert Systems with Applications, vol. 40, pp. 1629–1635, 2013. [11] Mu, D.; Wang, G.; Fan, Y, "Tracking control of podded propulsion unmanned surface vehicle with unknown dynamics and disturbance under input saturation". Int. J. Control Autom. Syst. 2018, 16, 1905–1915.   
[12] J. Du, T. X. Hu, M. Krstic and Y. Sun, "Robust dynamic positioning of ships with disturbances under input saturation ", Automatica, vol.73, pp. 207– 214, 2016.   
[13] Bing Xiao, Xuebo Yang, and Xing Huo, "A Novel Disturbance Estimation Scheme for Formation Control of Ocean Surface Vessels", IEEE Transactions on industrial electronics, 2016.   
[14] Chan-gzhong Pan, Xuzhi Lai, Simon X. Yang and Min Wu, "A bioinspired neural dynamics based approach to tracking control of autonomous surface vehicles subject to unknown ocean currents", Neural Computing and Applications, vol. 26, pp. 1929–1938, 2015.   
[15] W. Caharija, K. Pattersen, A.Sorensen, M. Candeloro, and J. Gravdahl, "Relative velocity control and integral line of sight for path following of autonomous surface vessels: Merging intuition with theory", Journal of Engineering for the Marine of Environment, vol. 228 (2), pp. 180–1191, 2014. [16] Fossen, T., 2011. Handbook of Marine Craft Hydrodynamics and Motion Control. Wiley Online Library.   
[17] Chengju Zhang, Cong Wang, and Jinqiang Wang "Neural network adaptive position tracking control of underactuated autonomous surface vehicle", Journal of mechanical Science and Technology, vol. 34, pp. 855–865, 2020.   
[18] K. Shojaei, Line-of-sight target tracking control of underactuated autonomous underwater vehicles, Ocean Engineering, vol. 133, pp. 244-252, 2017.   
[19] F. Y. Bi , Y. J. Wei, J. Z. Zhang and W. Cao, "Position tracking control of underactuated autonomous underwater vehicles in the presence of unknown ocean currents", IET Control Theory and Applications, vol.4 ,(11) pp. 2369- 2380, 2010.   
[20] Dai. SL. He. S and Lin. H, "Transverse function with prescribed performance guarantees for underactuated marine surface vehicles". International Journal of Robust and Nonlinear Control, vol.29 (3), pp. 1577– 1596, 2019.
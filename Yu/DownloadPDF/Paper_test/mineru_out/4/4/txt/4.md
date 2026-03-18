# Backstepping Sliding Mode Control of Underactuated Unmanned Surface Vehicle Based on Finite Time Observer

Jianniang Qiu1, Yanjuan Wu1\* , Qing $L i ^ { 1 }$ Tianjin Key Laboratory for Control Theory & Applications in Complicated Systems Tianjin Key Laboratory of New Energy Power Conversion, Transmission and Intelligent Control Tianjin University of Technology Binshui Xidao 391, Tianjin, China Wuyanjuan12 $@$ 126.com \*Corresponding author

Abstract - Addressing the challenge of the unmanned ship's susceptibility to external environmental disturbances and the impact of model parameter uncertainty on its control system is paramount. Herein, leveraging the motion characteristics of the unmanned vessel, we establish both its kinematic and dynamic models for a three-degree-of-freedom underactuated system. A finite-time observer-based backstepping sliding mode control approach is crafted to anticipate model uncertainties and environmental perturbations. Incorporating the LOS (line-ofsight) guidance law into the controller design aims to mitigate controller input chatter and enhance convergence speed and tracking precision. Furthermore, a first-order filter signal is employed as a substitute for the virtual control law, thereby circumventing differential explosions triggered by its derivative. Validation of the control algorithm's feasibility and practicality is achieved through rigorous simulation experiments.

Index Terms - Underactuated unmanned vehicle;Finite time observer; Controller design; LOS line of sight guidance law; Virtual control law.

# I. INTRODUCTION

The unmanned vehicle represents an intelligent platform capable of autonomous navigation on water. Eliminating the need for human intervention, it not only conserves equipment space but also exhibits superior flexibility. The vehicle's autonomy allows for seamless operation, enhancing its efficiency and adaptability in various scenarios[1]. Therefore, its application has been extended to both military and civilian domains. In the military aspect, unmanned vehicles are widely used to carry out high-risk and covert missions, as well as to cooperate with other military units, such as land forces, large warships and aircraft. They can participate in important tasks such as anti-mine operations, anti-submarine warfare, maritime reconnaissance and target search. In the civilian field, unmanned craft is gradually becoming an ideal choice to replace manpower, which is used to carry out heavy and highrisk tasks, which effectively reduces the cost of manpower. In many fields, such as aquaculture, water quality monitoring, surface garbage cleaning, water search and rescue and communication relay, unmanned craft are being actively developed to achieve the goal of accomplishing diversified tasks independently.

The trajectory tracking control methodologies employed in unmanned craft encompass a multitude of approaches, including but not limited to, the backstepping design technique, adaptive control strategies, sliding mode control mechanisms, fuzzy logic control methods, and neural networkbased control algorithms. In reference [2], the drift angle predicted by the observer is introduced into the LOS guidance method to compensate the lateral error caused by the drift angle, and the course tracking is realized by neural network and sliding mode control, but there is a deviation when simplifying the three-degree-of-freedom motion model. In reference [3], in order to solve the problem of uncertainty of model parameters, a controller is designed by combining backstepping method with Lyapunov stability principle. A controller based on event trigger is designed in reference [4]. The input of the controller will be adjusted only when certain event trigger conditions are satisfied, which reduces the execution frequency of the controller. In reference [5], A robust controller has been designed through the integration of the backstepping methodology with sliding mode control techniques. Rather than utilizing position state tracking, the design prioritizes speed state tracking for enhanced precision. Furthermore, the incorporation of an integral link within the controller architecture serves to augment the system's stability, ensuring reliable and consistent performance. In reference [6], Addressing the complexities arising from asymmetric water surface scenarios faced by unmanned craft, we utilize the radial basis function neural network's capability to model and predict external disturbances that are otherwise unknown. By capitalizing on its adaptive learning characteristics, we effectively approximate these disturbances. Subsequently, the backstepping technique is integrated with the observer's predictive data to fashion a robust controller. Through careful fine-tuning of the control parameters, the system's tracking error is optimized for convergence, bolstering its performance and ensuring stability under challenging conditions. In reference [7], in order to solve the problem of parameter uncertainty, controller gain perturbation and external disturbance of nonlinear uncertain robot, a nonlinear variable parameter sliding mode non-fragile state feedback controller with $\textrm { H } _ { \infty }$ disturbance suppression is designed based on compound potential force sliding mode surface and Lyapunov stability theory. In reference [8], A nonsingular integral sliding mode attitude control approach is introduced, grounded in a finite-time extended observer, specifically tailored to address the issues of model parameter uncertainty and external disturbances encountered by four-rotor Unmanned Aerial Vehicles . This methodology ensures robust performance in the presence of such complexities, enhancing the overall stability and controllability of the UAV.

In this paper, we focus on addressing the challenges posed by external environmental disturbances and parameter uncertainty within the unmanned ship model, as these factors significantly impact the effectiveness and reliability of unmanned ship control., a backstepping sliding mode control strategy is designed based on finite time observer to predict model uncertainty and environmental disturbance.

# II. THREE-DEGREE-OF-FREEDOM MODELING OF UNDERACTUATED UNMANNED VEHICLE

Unmanned craft possess six degrees of freedom, encompassing heave, sway, surge, roll, pitch, and yaw. Given the notable difference in disturbance levels, where shallow waters exhibit reduced interference compared to the open ocean, the control strategy for the USV can be simplified to focus exclusively on horizontal plane motion. This prioritizes control over the forward (surge), lateral (sway), and rotational (yaw) directions. Consequently, the complex six-degree-offreedom model is reduced to a more tractable three-degree-offreedom representation, facilitating efficient and robust control strategies tailored for shallow water environments.

The ship motion parameters involved in this paper are in line with the symbol system recommended by the Association of Shipbuilding and Marine Engineers and the International Pool Conference [9].

![](images/125fd8817d766a86120736cde29e4c93672d94efc147677b65c15c2918dec29f.jpg)

Fig.1 Three-degree-of-freedom motion description of unmanned vehicle By leveraging the mutual transformation between the geodetic coordinate system and the hull coordinate system, the motion of the unmanned ship can be accurately represented through a three-degree-of-freedom motion equation. The resulting kinematic equations are as follows:

$$
\dot { \eta } = J ( \psi ) V = \left[ \begin{array} { c c c } { { \cos ( \psi ) } } & { { - \sin ( \psi ) } } & { { 0 } } \\ { { \sin ( \psi ) } } & { { \cos ( \psi ) } } & { { 0 } } \\ { { 0 } } & { { 0 } } & { { 1 } } \end{array} \right] \left[ \begin{array} { l } { { u } } \\ { { \nu } } \\ { { r } } \end{array} \right]
$$

In the form, posture vector matrix $\eta = \left[ x \quad y \quad \psi \right] ^ { T }$ velocity vector ma $\operatorname { t r i x } V = \left[ u \quad \nu \quad r \right] ^ { T } .$

The unmanned ship model selected in this paper is the front-rear symmetry and left-right symmetry model, and the dynamic model of the unmanned vehicle can be written as follows:

$$
\begin{array} { r l } & { M \dot { V } + C ( V ) V + D ( V ) V + d = \tau } \\ & { M = \left[ \begin{array} { c c c } { m _ { 1 1 } } & { 0 } & { 0 } \\ { 0 } & { m _ { 2 2 } } & { 0 } \\ { 0 } & { 0 } & { m _ { 3 3 } } \end{array} \right] , D ( V ) = \left[ \begin{array} { c c c } { d _ { 1 1 } } & { 0 } & { 0 } \\ { 0 } & { d _ { 2 2 } } & { 0 } \\ { 0 } & { 0 } & { d _ { 3 3 } } \end{array} \right] , } \\ & { C ( V ) = \left[ \begin{array} { c c c } { 0 } & { 0 } & { - m _ { 2 2 } \nu } \\ { 0 } & { 0 } & { m _ { 1 1 } u } \\ { m _ { 2 2 } \nu } & { - m _ { 1 1 } u } & { 0 } \end{array} \right] , \tau = \left[ \tau _ { u } , \tau _ { v } , \tau _ { r } \right] ^ { T } . } \end{array}
$$

Within the context of unmanned surface vehicle (USV) control, the additional mass matrix is represented by $M$ , the centripetal force matrix is denoted as $C ( V )$ , and the hydrodynamic damping parameter matrix is designated as $D ( V )$ . Notably, the focus of this paper centers on the underactuated surface USV, which inherently lacks lateral propulsion, thus resulting in $\tau _ { \nu } { = } 0$ . Additionally, the variable d represents the disturbances induced by external environmental factors such as wind, waves, currents, and other pertinent factors and $\boldsymbol { d } = \left[ d _ { 1 } , d _ { 2 } , d _ { 3 } \right] ^ { T }$ .

# III. IMPROVED BACKSTEPPING SLIDING MODE CONTROL

# A. Traditional backstepping sliding mode control

The backstepping design approach, alternately referred to as the inversion technique, is often employed alongside the Lyapunov adaptive law to satisfy the desired dynamic and static characteristics of the overall system. Central to the backstepping design methodology is the decomposition of intricate nonlinear systems into subsystems, each having an order no greater than that of the original system. Commencing with the highest-order subsystem, we design Lyapunov functions and virtual control variables to guarantee subsystem stability. Subsequently, the design of the control law for the entire system is incrementally deferred, ultimately enabling the achievement of the system's desired performance indices.[10]- [11]. Each step of the subsystem decomposed by the system is constructed into a function so that each function has appropriate asymptotic characteristics. Therefore, as long as the error is stabilized, the original system can be stabilized.

Sliding mode control (SMC) represents a robust variable structure control methodology. Its core lies in the design of a sliding surface, ensuring that the system attains this surface in finite time. SMC exhibits discontinuity, resulting in a control system structure that dynamically varies over time, thereby enhancing the system's response speed. Pre-designed based on specific requirements, the sliding mode structure exhibits resilience against parameter variations and disturbances, conferring strong robustness to the system. When applied to nonlinear systems, SMC eliminates the need for intricate linearization, simplifying control implementation. However, the discontinuous switching nature of SMC may introduce chattering into the system. Under ideal conditions, accurate state measurement can mitigate the effects of this switching behavior, though it's crucial to carefully consider its implications in practical applications.

The crucial step in implementing backstepping sliding mode control lies in the design and optimization of the control law. Leveraging the sliding surface and the backstepping control strategy, an apt control law is crafted to facilitate a swift and precise response of the system to directives. Concurrently, it is imperative to optimize the control law to enhance the system's performance and robustness, thereby ensuring optimal operation under various conditions.

B. Design and Analysis of finite time disturbance Observer

The design and analysis of a finite-time disturbance observer is a crucial aspect in control systems engineering. This observer serves the purpose of estimating and compensating for disturbances that arise within a limited time frame, thereby enhancing the system's performance and robustness. The design process involves carefully selecting appropriate algorithms and parameters to ensure accurate and timely estimation of disturbances. Furthermore, a thorough analysis is conducted to assess the observer's performance in various scenarios, including its sensitivity to noise and its ability to handle unexpected disturbances. By meticulously designing and analyzing the finite-time disturbance observer, control engineers can significantly improve the overall performance of their systems.

In practical applications, obtaining an accurate system model poses a challenge due to parameter uncertainties. To streamline the observer design process, formula (2) can be reformulated as presented below:

$$
M \dot { V } = \tau + \zeta
$$

$\zeta = \left[ \zeta _ { 1 } , \zeta _ { 2 } , \zeta _ { 3 } \right] ^ { T } = f + d$ is an unknown dynamic parameter composed of model uncertainty and environmental disturbance. $\boldsymbol { f } = \left[ f _ { 1 } , f _ { 2 } , f _ { 3 } \right] ^ { T } , d = \left[ d _ { 1 } , d _ { 2 } , d _ { 3 } \right] ^ { T } ,$ .

Define observation errors:

$$
e = \hat { V } - V
$$

Where, $\boldsymbol { e } = \left[ e _ { 1 } , e _ { 2 } , e _ { 3 } \right] ^ { T }$ , $\boldsymbol { V } = \left[ \hat { u } , \hat { \nu } , \hat { r } \right] ^ { T } , \hat { u } , \hat { \nu } , \hat { r }$ are the estimated values of $u , \nu , r$ respectively.

The dynamic equation of $\hat { V }$ can be expressed as follows:

$$
\dot { \hat { V } } = M ^ { - 1 } \tau - K _ { o 1 } S _ { g } \left| e \right| ^ { \alpha _ { 1 d } } - K _ { o 2 } S _ { g } \left| e \right| ^ { \alpha _ { 2 d } } + \hat { \zeta }
$$

Where, $K _ { o 1 } , K _ { o 2 } \in R ^ { 3 \times 3 }$ are matrices that exhibit positive definiteness. $\alpha _ { 1 d }$ and $\alpha _ { 2 d }$ are positive constant. And $\begin{array} { l l } { { S _ { g } = d i a g \left\{ s i g n ( e _ { 1 } ) , s i g n ( e _ { 2 } ) , s i g n ( e _ { 3 } ) \right\} ~ , ~ \alpha _ { _ { 1 d } } < 1 } } \\ { { \alpha _ { _ { 2 d } } > 1 . \hat { \zeta } ~ \mathrm { i s ~ t h e ~ e s t i m a t e ~ o f } ~ \zeta ~ . } } \end{array}$ ,

Suppose that there is a positive constant $\zeta ^ { * }$ satisfying $\left| \dot { \zeta } \right| \leq \zeta ^ { * }$ and $\left\| \zeta ^ { * } \right\| \leq L _ { 1 }$ , where $L _ { 1 }$ is a known constant.

The finite time observer estimates the uncertainty and environmental disturbance of the model, and reconstructs the speed information. The disturbance observer is designed as follows:

$$
\dot { \hat { \zeta } } = - ( K _ { o 3 } + K _ { o 4 } ) s i g n ( \tilde { \zeta } )
$$

$$
\widetilde { \zeta } = \dot { e } + K _ { o 1 } s i g n ( e ) \left| e \right| ^ { \alpha _ { 1 d } } + K _ { o 2 } s i g n ( e ) \left| e \right| ^ { \alpha _ { 2 d } }
$$

Where, $K _ { o 3 }$ is positive definite matrix. $K _ { o 4 }$ matrix satisfies $\lambda _ { \operatorname* { m i n } } ( K _ { o 4 } ) > L _ { 1 }$ and $\hat { \zeta } ( 0 ) = 0$ . The variable $e$ attains convergence towards zero within a finite time period.

It is proved that: first of all, the derivative of $e$ can be obtained:

$$
\dot { e } = \dot { \hat { V } } - \dot { V } = - K _ { o 1 } S _ { g } \left| e \right| ^ { \alpha _ { 1 d } } - K _ { o 2 } S _ { g } \left| e \right| ^ { \alpha _ { 2 d } } + \hat { \zeta } - \zeta
$$

The derivatives of combinations (6), (7), (8) and $\tilde { \zeta }$ can be written as follows:

$$
\dot { \tilde { \zeta } } = \dot { \hat { \zeta } } - \dot { \zeta } = - ( K _ { o 3 } + K _ { o 4 } ) s i g n ( \tilde { \zeta } ) - \dot { \zeta }
$$

Consider defining the Lyapunov function in the following manner:

$$
V _ { o } = \frac { 1 } { 2 } \tilde { \zeta } ^ { T } \tilde { \zeta }
$$

$V _ { o }$ derivation of time is:

$$
\begin{array} { r l } & { \dot { V _ { o } } = \tilde { \xi } ^ { T } \left[ - ( K _ { o 3 } + K _ { o 4 } ) s i g n ( \tilde { \zeta } ) - \zeta \right] } \\ & { \quad \leq ( L _ { 1 } - \lambda _ { \operatorname* { m i n } } ( K _ { o 4 } ) ) ( \left| \tilde { \zeta } _ { 1 } \right| + \left| \tilde { \zeta } _ { 2 } \right| + \left| \tilde { \zeta } _ { 3 } \right| ) } \\ & { \qquad - \lambda _ { \operatorname* { m i n } } ( K _ { o 3 } ) ( \left| \tilde { \zeta } _ { 1 } \right| + \left| \tilde { \zeta } _ { 2 } \right| + \left| \tilde { \zeta } _ { 3 } \right| ) } \end{array}
$$

From $\lambda _ { \operatorname* { m i n } } ( K _ { o 4 } ) > L _ { 1 }$ , it can be concluded that:

$$
\widetilde { \zeta } ^ { T } \dot { \widetilde { \zeta } } \leq - \lambda _ { \operatorname* { m i n } } ( K _ { o 3 } ) ( \left| \widetilde { \zeta } _ { 1 } \right| + \left| \widetilde { \zeta } _ { 2 } \right| + \left| \widetilde { \zeta } _ { 3 } \right| )
$$

The error associated with the observer can achieve convergence towards zero within a finite time frame. According to formula (8):

$$
\dot { e } = - K _ { o 1 } S _ { g } \left. e \right. ^ { \alpha _ { 1 d } } - K _ { o 2 } S _ { g } \left. e \right. ^ { \alpha _ { 2 d } }
$$

According to Lemma 1, when $e = 0$ , the equilibrium point of equation (13) is stable in finite time.

# C. Controller design

To streamline the controller design process, the kinematics formula pertaining to the USV is reformulated as follows:

$$
\dot { p } = R z
$$

$$
\begin{array} { r } { R = \left[ \begin{array} { l l } { \cos ( \psi ) } & { - \sin ( \psi ) } \\ { \sin ( \psi ) } & { \cos ( \psi ) } \end{array} \right] , p = \left[ x , y \right] ^ { T } , } \end{array}
$$

$$
z = \left[ u , \nu \right] ^ { T } .
$$

Step 1: define the error function as:

$$
p _ { e } = \left[ p _ { e 1 } , p _ { e 2 } \right] ^ { T } = R ^ { T } ( p - p _ { 0 } )
$$

To ensure stability in the position error, the virtual input for formula (15) is chosen as $\beta = \left[ \beta _ { 1 } , \beta _ { 2 } \right] ^ { T }$ ， subsequently allowing the establishment of the kinematics control law $\beta$ as follows:

$$
\beta = - K _ { 1 } p _ { e } + R ^ { T } R _ { 0 } z _ { 0 }
$$

Where, ${ \cal K } _ { 1 } \in { \cal R } ^ { 2 \times 2 }$ is a diagonal matrix. ${ z } _ { 0 } = \big [ u _ { 0 } , \nu _ { 0 } \big ] ^ { T }$ .

Step 2: define the heading error as:

$$
\psi _ { e } = \psi - \psi _ { a }
$$

Where $\psi _ { a }$ is the LOS guidance law, which is expressed as:

$$
\begin{array} { r l } & { \psi _ { a } = \psi _ { 0 } - f } \\ & { \quad = \psi _ { 0 } - ( a \tan ( \nu / u _ { 0 } ) - a \tan ( p _ { e 2 } / \Delta ) ) } \end{array}
$$

$\Delta$ indicates forward-looking distance. To enhance the system's tracking capabilities and mitigate the chattering associated with sliding mode control, one should consider refining the control strategy. The heading error is not directly defined by the expected heading angle $\psi _ { 0 }$ , but the LOS guidance law is designed.

In order to stabilize the heading angle error, $\beta _ { 3 }$ is taken as the virtual angular velocity control law:

$$
\beta _ { 3 } = - k _ { 2 } \psi _ { e } + r _ { 0 } + \dot { f }
$$

Where $k _ { 2 }$ is a positive constant.

Provided that the speed attains convergence to the prescribed virtual speed control law, and similarly, the angular velocity converges to the designated virtual angular velocity control law, both these virtual control laws jointly guarantee the convergence of pose error, thus ensuring the stability of the overall system.

Step 3: define the speed error as follows:

$$
\begin{array} { c } { { u _ { e } = u - \overline { { { \beta } } } _ { 1 } } } \\ { { \nu _ { e } = \nu - \overline { { { \beta } } } _ { 2 } - \operatorname { t a n h } ( \alpha ) } } \\ { { r _ { e } = r - \overline { { { \beta } } } _ { 3 } } } \end{array}
$$

Where $\alpha$ is used to deal with under-driven additional control problems and input saturation problems.

$\overline { { \beta } } _ { h } ( h = 1 , 2 , 3 )$ is the signal from filter $l _ { h } \dot { \overline { { { \beta } } } } _ { h } + \overline { { { \beta } } } _ { h } = \beta _ { h } \cdot l _ { h }$ is a positive constant.

In this phase, the speed error does not directly employ the virtual control law. Instead, it adopts the concept of dynamic surface control, utilizing the virtual control law to obtain a signal through a first-order filter. By adopting this approach, the need for deriving the virtual control law is eliminated, preventing differential explosion and mitigating the chattering phenomenon associated with the control input.

Step 4: To stabilize the velocity error signal effectively, a sliding mode proportional-integral (PI) control law $S _ { u }$ and $S _ { r }$ is proposed, which is formulated as follows:

$$
S _ { u } = u _ { e } + k _ { u } m _ { 1 1 } ^ { - 1 } \int _ { 0 } ^ { t } u _ { e } d _ { t } + m _ { 1 1 } ^ { - 1 } \int _ { 0 } ^ { t } p _ { e } ^ { T } p _ { e } d _ { t }
$$

$$
S _ { r } = r _ { e } + k _ { r } m _ { 3 3 } ^ { - 1 } { \int _ { 0 } ^ { t } } r _ { e } d t + m _ { 3 3 } ^ { - 1 } { \int _ { 0 } ^ { t } } \psi _ { e } d t
$$

In the formula, $k _ { u }$ and $k _ { r }$ are positive constants. The decoupling of forward and heading is realized to a certain extent through the design formulas (23) and (24).

To address the challenge of underactuation, a specified update rate is assigned to the auxiliary control law.

$$
\dot { \alpha } _ { 2 } = \cosh ^ { 2 } ( \alpha _ { 2 } ) ( \hat { \zeta } _ { 2 } / m _ { 2 2 } + k _ { 4 } \nu _ { e } - \dot { \overline { { { \beta } } } } _ { 2 } + p _ { e 2 } )
$$

Step 5: To ensure the stabilization of the velocity error, the dynamic control law is constructed as detailed below:

$$
\begin{array} { r } { \tau _ { u } = - k _ { u } u _ { e } + m _ { 1 1 } \dot { \overline { { \beta } } } _ { 1 } - \hat { \zeta } _ { 1 } - p _ { e } ^ { T } p _ { e } - k _ { 3 } S _ { u } } \\ { \tau _ { r } = - k _ { r } r _ { e } + m _ { 3 3 } \dot { \overline { { \beta } } } _ { 3 } - 2 \psi _ { e } - \hat { \zeta } _ { 3 } - k _ { s } S _ { r } } \end{array}
$$

$k _ { 3 }$ and $k _ { 5 }$ are positive constants.

Theorem 1: all error signals in the closed-loop system are bounded.

Proof: the Lyapunov function is given:

$$
V = \frac { 1 } { 2 } p _ { e } ^ { T } p _ { e } + \frac { 1 } { 2 } \psi _ { e } ^ { 2 } + \frac { 1 } { 2 } m _ { 1 1 } S _ { u } ^ { 2 } + \frac { 1 } { 2 } \nu _ { e } ^ { 2 } + \frac { 1 } { 2 } m _ { 3 3 } S _ { r } ^ { 2 } + \sum _ { h = 1 } ^ { 3 } \omega _ { h } ^ { 2 }
$$

Where, $\omega _ { h } , h = 1 , 2 , 3$ is the difference between $\overline { { \beta } } _ { h }$ and $\beta _ { h } .$

Upon derivation of the preceding variables, it is observed that all error signals within the closed-loop system exhibit bounded behavior, ensuring convergence of the tracking error to a neighborhood proximate to zero.

# IV. SIMULATION ANALYSIS

Upon completion of the control strategy design, experiments and simulations are imperative to validate its efficacy. These enable us to observe the dynamic characteristics of the system, assess whether the control strategy facilitates rapid and accurate convergence to the equilibrium point, and evaluate the robustness and resilience of the system against disturbances and jamming.

To validate the backstepping sliding mode trajectory tracking control strategy put forth in this study, the algorithm was subjected to verification using Matlab. The pertinent initial states for the Unmanned Surface Vehicle (USV) are as follows: $\left[ u , \nu , r \right] ^ { T } = \left[ 0 m / s , 0 m / s , 0 r a d / s \right] ^ { T }$ , $\left[ \boldsymbol { x } , \boldsymbol { y } , \psi \right] ^ { T } = \left[ 0 m , 0 . 2 m , 0 r a d \right] ^ { T } .$

In this experiment, white noise is introduced to simulate the external environmental disturbance of the water surface, and the traditional backstepping sliding mode control strategy is selected for comparison.

The parameters of the observer are:

$$
K _ { o 1 } = K _ { o 2 } = \left[ \begin{array} { c c c } { { 3 0 } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { 3 0 } } & { { 0 } } \\ { { 0 } } & { { 0 } } & { { 3 0 } } \end{array} \right] , \alpha _ { 1 d } = 0 . 0 5 , \alpha _ { 2 d } = 6 .
$$

The controller parameters are:

$$
K _ { 1 } = \left[ \begin{array} { c c } { { 0 . 1 } } & { { 0 } } \\ { { 0 } } & { { 0 . 1 } } \end{array} \right] , k _ { 2 } = 0 . 2 \ , k _ { 3 } = k _ { 4 } = 4 \ , k _ { 5 } = 1 0 \ ,
$$

$$
\Delta = 0 . 4 , l _ { h } = 0 . 1 , k _ { u } = 3 3 , k _ { r } = 3 2 .
$$

The simulation outcomes, depicted in the adjoining figure, illustrate that the backstepping sliding mode control method devised in this study effectively facilitates precise trajectory tracking for the Unmanned Surface Vehicle (USV) even amidst unknown environmental disturbances.

Through data analysis of the following figure, the following results can be obtained. The time taken for the tracking error to be reduced in the improved method presented in this article is 1.71s, representing a $7 0 . 8 7 \%$ reduction compared to the $5 . 8 7 \mathrm { s }$ required for the traditional backstepping sliding mode control. The average steady-state tracking error has also been reduced from $0 . 0 4 1 9 \mathrm { m }$ to $0 . 0 1 8 \mathrm { m }$ , a decrease of $5 7 . 0 4 \%$ .

![](images/83ba78ad7e2332ac95d21fe2c00f4e95b840288782a8a525a6878a80b83003cc.jpg)  
Fig.2 Trajectory of unmanned craft

![](images/aac13b9200d5df3cf29b0c3dc9d70e9cd1a842a219e3b2dda484eaa888826411.jpg)  
Fig.3 Tracking error

![](images/39a5c3418773a0766a2c6213fbbadb74c565b84aa661bf2946e9e7938b8e6308.jpg)  
Fig.4 Variation curve of actual disturbance and observed disturbance value

While theoretically capable of ensuring system stability and convergence, traditional backstepping sliding mode control methods may struggle to deliver expected performance in practical applications due to uncertainties in system parameters, unmodeled dynamics, and external disturbances. From figure 2 and figure 3, we can see that the traditional backstepping sliding mode control algorithm shows a large chattering in the tracking error. And it can be seen that the real value changes relatively violently, which is in line with the changing trend of interference in the real environment, while the estimated value is relatively smooth, which is determined by the structure of the observer.

The traditional backstepping sliding mode control lacks an adequate guidance law, leading to ineffective convergence of the tracking error when the underactuated ship follows a linear trajectory. Instead, the error jitters near zero, inducing jitter in the control input, as evident in Figure 3. The approach outlined in this section addresses this limitation by incorporating the LOS guidance law. This ensures that the tracking error converges stably to a neighborhood close to zero, thereby mitigating control input jitter.

By virtue of its capability to precisely estimate system states within a finite time frame, the finite-time observer offers controllers real-time and accurate data, thereby enhancing control precision and responsiveness. This accurate state estimation is then harnessed by the backstepping sliding mode control, which utilizes these estimations to achieve highperformance control. The integration of these two techniques enables the system to maintain robust control performance under complex environments and significant disturbances. As can be seen from the figure, under the influence of unknown environmental disturbances, the backstepping sliding mode control method designed in this chapter enables the USV to accurately track the desired trajectory.It can stabilize the tracking error within $0 . 0 5 \mathrm { m }$ within 1 second, achieving rapid convergence. The enhanced algorithm presented in this paper exhibits superior dynamic and steady-state performance.

# V. CONCLUSION

In this study, we develop a finite-time disturbance observer specifically tailored for the three-degree-of-freedom model of underactuated unmanned craft. This observer accounts for the inherent uncertainties in model parameters and ensures that the observation of external disturbances converges within a finite timeframe. For controller design, an observer-controller framework is adopted, incorporating the LOS guidance law to mitigate the chattering effects associate with sliding mode control. To address the differential explosion typically encountered in the backstepping method, we introduce a first-order filter signal as a substitute for the virtual control law, thus eliminating the need for its derivation. By carefully designing the sliding surface, we achieve a certain level of decoupling between forward and heading motions, thereby enhancing control precision.

The methodology introduced in this work surpasses traditional approaches in terms of control precision, response agility, and robustness. By leveraging accurate finite-time state estimation, it adeptly handles system parameter uncertainties and external disturbances. Experimental and simulation data validate its superior stability and tracking accuracy, particularly in complex environments and under strong interference.

# ACKNOWLEDGEMNT

This work was supported by the Science and Technology Plan Project of Tianjin under Grant 18ZXYENC00100, and the Science and Technology Plan Project of Tianjin under Grant 22ZYCGSN00190.

# REFERENCES

[1] Jinjing Pu, Han Liu, Yunhua Jiang, Jian Huang, Guangshen Kuang, Xiaolong Li. Summary of the present situation and development trend of unmanned ship [J]. Marine Information, 2020 and 35 (01): 6-11.   
[2] Hongwei He, Zaojian Zou, Zhihua Zeng. Adaptive neural network sliding mode path following control for underactuated surface ships [J]. Journal of Shanghai Jiaotong University, 2020, 54 (9): 890,897.   
[3] Aguiar A P, Pascoal A M. Dynamic positioning and way-point tracking of underactuated AUVs in the presence of ocean currents[J]. International Journal of Control, 2007, 80(7): 1092-1108.   
[4] Jiao J, Wang G. Event triggered trajectory tracking control approach for fully actuated surface vessel[J]. Neurocomputing, 2016, 182: 267-273.   
[5] Dong Z, Wan L, Li Y, et al. Trajectory tracking control of underactuated USV based on modified backstepping approach[J]. International Journal of Naval Architecture and Ocean Engineering, 2015, 7(5): 817-832.   
[6] Zheng Z, Jin C, Zhu M, et al. Trajectory tracking control for a marine surface vessel with asymmetric saturation actuators[J]. Robotics and Autonomous Systems, 2017, 97: 83-91.   
[7] Shubo Liu, Zhi Li, Zhaoyu Lai, etc. Nonlinear uncertain robot compound sliding mode non-fragile H _ 0 bit / force control [J]. Modular Machine tool and automatic Machining Technology, 2023 (11): 100-106.   
[8] Wenxing Zhu, Lihui Wang, Bailing Tian. Integral sliding mode control method for quad rotor UAV based on finite time observer [J]. Chinese Journal of Inertial Technology, 2023, 31 (12): 12441253.   
[9] Xianku Zhang, Xinle Jia. Ship motion control. Beijing: national Defense Industry Press, 2006.   
[10] Junhua Yang, Jie Wu, Yueming Hu. Principle of backstepping method and its application in nonlinear robust control [J]. Control and decision, 2002 (S1): 641-647-653.   
[11] Fanfan Li, Fengbin Dong, Ao Wu, Jinbo Wang. Application of backstepping method in multi-input and multi-output inverter system [J]. Journal of Shaanxi University of Technology (Natural Science Edition), 2020, 36 (03): 33-39.
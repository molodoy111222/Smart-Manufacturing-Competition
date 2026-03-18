# Finite-Time Prescribed Performance Trajectory Tracking Control of MSVs with An Improved Disturbance Observer

Yi Nie1, Zixuan Zheng1, Zhipeng Shen $^ { 1 , * }$ , Ning Zhang2, Haomiao Yu1 $^ { 1 }$ CollegeofMarineElectricalEngineering, DalianMaritimeUniversity, Dalian116026, P. R. China 2CollegeofF oreignLanguages, DalianMaritimeUniversity, Dalian116026, P. R. China E-mail: shenbert@dlmu.edu.cn

Abstract: In order to achieve finite-time (FT) control for trajectory tracking of marine surface vehicles, a control scheme based on an improved nonlinear disturbance observer (INDO) and prescribed performance is proposed. Firstly, an INDO is designed using state estimation error feedback, and an adaptive law is employed to estimate the upper bound of its error, accurately estimating and compensating for unknown disturbances. Secondly, a non-logarithmic performance function is introduced to simplify computations effectively, enabling prescribed performance control for trajectory tracking. Finally, combining FT auxiliary functions with dynamic auxiliary functions, the negative impacts resulting from nonlinear saturation factors have been successfully mitigated. The effectiveness and superiority of the proposed control scheme are validated through simulation comparisons.

Key Words: Prescribed Performance, Finite-Time, Input Saturation, Disturbance Observer, Trajectory Tracking Control

# 1 Introduction

Due to increasing demands for ocean exploration and resource transportation, research on the trajectory tracking control of marine surface vessels (MSVs) is strategically significant [1]. This study focuses on formulating control laws ensuring internal stability of the vessel system for precise trajectory tracking. Designing controllers for MSVs is challenging, with uncertainties in model parameters, complex and powerful ocean disturbances, and incomplete kinematic constraints that designers must address when designing trajectory tracking controllers for MSVs.

[2] designs a controller to mitigate the impact of UED on the system using a traditional nonlinear disturbance observer (NDO). [3] introduces a controller based on an improved nonlinear disturbance observer (INDO) and power convergence law. DO-based control strategies can significantly mitigate the adverse effects caused by UED on the control system. Moreover, the structure of DOs typically includes a known deterministic part of the controlled object’s model. The drawback of the DOs in the cited literature is the slow convergence of the estimation error for UED, and they mostly focus on achieving Lyapunov asymptotic stability. In practice, due to the poor transition characteristics of MSVs, using asymptotic convergence trajectory control may lead to inaccurate trajectory tracking. Especially during navigation in narrow channels with finite water depths, MSVs heading control requires high responsiveness. Therefore, achieving expectations in finite-time (FT) frames has high practical value.

To address this issue, the concept of FT stability is introduced by [4]. The fundamental idea behind FT control is to ensure system stability while achieving the fastest convergence rate of the closed-loop system in an exponential fashion. The mentioned literature achieves some success in improving the steady-state control accuracy of MSVs for trajectory tracking. However, these studies do not comprehensively consider both the transient and steady-state performance of MSVs trajectory tracking errors. Therefore, the integration of FT control with prescribed performance control (PPC) is a necessary approach to further enhance the system’s performance.

PPC as presented in [5] aims to converge the tracking error to an arbitrarily small predetermined region. The fundamental concept is to ensure the stability of the system while also addressing both transient and steady-state behavior. Handling performance constraints typically involves two approaches: one is unconstrained controller design, and the other entails introducing a barrier Lyapunov function (BLF). In the context of spacecraft attitude tracking, [6] devises a FT PPC scheme. Additionally, [7] proposes an adaptive controller for a MSV system, achieving FT PPC. However, traditional PPC shows output limitations because tracking errors can only converge to a small finite set and cannot reach zero. In addition, using logarithmic functions may lead to issues related to computational complexity.

To address these challenges, a straightforward nonlogarithmic performance function (NPF) was introduced in [8]. [9] building upon the NPF from [8], an asymmetric BLF was employed to transform a constrained system with unequal constraints into a system with equal constraints. In [10], the combination of a Tan-type BLF and dynamic surface control was utilized to achieve convergence of tracking errors within a FT. In [11], a fuzzy time-tolerant Control scheme was introduced, incorporating a BLF based on transient error to ensure both transient and steady-state performance. However, ensuring the piecewise continuity of the BLF, as well as the continuity and differentiability of the Lyapunov function, inevitably adds complexity to the control algorithm. Therefore, it is necessary to combine computationally efficient PPC with an IDO to bolster the robustness of the system.

Taking inspiration from the above literature, we propose a finite-time prescribed performance control scheme combining FT auxiliary functions with dynamic auxiliary functions (FTPPCAF) based on INDO. The main content is as follows:

• To enhance the MSV system’s capability in estimating time-varying disturbances, we have devised a novel

INDO for accurate estimation and compensation of UED, eliminating the need for prior knowledge of system disturbances.   
To further conserve computational resources, we implemented PPC through a NLF.   
• In order to compensate for the adverse effects caused by nonlinear saturation factors, we combine FT auxiliary function with dynamic auxiliary function to develop FTPPCAF control scheme.

The remaining sections are outlined as follows: Section 2 introduces the dynamic model and background knowledge of MSVs. Section 3 proposes the FTPPCAF scheme based on INDO and conducts stability analysis. Section 4 provides comparative simulation results, demonstrating the effectiveness and superiority of the proposed scheme. Finally, Section 5 concludes the paper.

# 2 Problem Statement

# 2.1 Models of MSVs

A 3-DOF kinematic model for MSVs has been established, as shown in formula (1)

$$
\left\{ \begin{array} { l } { \dot { \eta } = J \left( \varphi \right) v } \\ { M \dot { v } = f \left( v \right) + \tau + \omega } \end{array} \right.
$$

where, $f ( v ) \ = \ - C ( v ) v \ - \ D v$ . $\eta ~ = ~ \left[ x , y , \psi \right] ^ { T }$ and $\eta _ { d } = \left[ x _ { d } , y _ { d } , \psi _ { d } \right] ^ { T }$ represent the actual and desired position information of the MSVs, respectively. $J \left( { \varphi } \right)$ is the coordinate transformation matrix, C is Coriolis term, $\mathrm { D }$ is the damping matrix, ${ \boldsymbol { \tau } } = \left[ \tau _ { u } , \tau _ { v } , \tau _ { r } \right] ^ { T }$ is the system control input, $\omega$ represents UED, and $\| \dot { \boldsymbol { \omega } } \left( t \right) \| \le E _ { d } < \infty$ .

# 2.2 Preliminary knowledge

Lemma 1 [12] For any real number $\vartheta _ { I } > 0 , \vartheta _ { 2 } > 0 , 0 <$ $\gamma < 1$ , assuming that there is a positive definite function $V \left( x \right)$ satisfied $\dot { V } ( x ) + \vartheta _ { I } V ( x ) + \vartheta _ { 2 } V ^ { \gamma } ( x ) \leq 0$ , then the stable time can be estimated by T ≤ 1ϑ (1 γ) $\begin{array} { r } { T \le \frac { I } { \vartheta _ { I } ( I - \gamma ) } \ln \frac { \vartheta _ { I } V ^ { 1 - \gamma } ( x ) + \vartheta _ { 2 } } { \vartheta _ { 2 } } } \end{array}$ .

Lemma 2 [13] The error performance function can be expressed in the following form:

$$
F = \{ ( t , e _ { i } ) | - \delta _ { \operatorname* { m i n } } \varpi _ { i } ( t ) < e _ { i } ( t ) < \delta _ { \operatorname* { m a x } } \varpi _ { i } ( t ) \}
$$

where, $i = ( 1 , 2 , 3 )$ , $x _ { 1 }$ is the trajectory tracking error, $\lambda _ { 1 }$ is one of the auxiliary vectors of auxiliary system.

$$
x _ { 1 } = \eta - \eta _ { d } - \lambda _ { 1 }
$$

The expression of conventional performance function is:

$$
\varpi ( t ) = ( \varpi _ { 0 } - \varpi _ { \infty } ) e ^ { - k _ { i } t } + \varpi _ { \infty }
$$

In this way, the corresponding constraints on the transient and steady-state performance of trajectory tracking errors can be simultaneously achieved.

# 2.3 Dynamic auxiliary functions design

In practical marine engineering, it is usually challenging to achieve a large control law value due to the limitation of actuators. To address the input saturation issue, a adaptive auxiliary system is devised as follows:

$\lambda _ { 1 }$ and $\lambda _ { 2 }$ are auxiliary vectors. $q _ { 1 }$ and $q _ { 1 }$ are positive definite parameter vectors, and it is necessary to assure they are large enough. Actual control input $\tau _ { a }$ can be described as

$$
\tau _ { a } = \left\{ \begin{array} { l l } { \tau _ { a } ^ { + } , \tau > \tau _ { a } ^ { + } > 0 } \\ { \tau , \tau _ { a } ^ { - } \leq \tau < \tau _ { a } ^ { + } ( i = 1 , 2 , 3 ) } \\ { \tau _ { a } ^ { - } , \tau < \tau _ { a } ^ { - } < 0 } \end{array} \right.
$$

where, $\tau _ { a } ^ { + }$ and $\tau _ { a } ^ { - }$ are respectively the maximum and minimum control moment provided by MSVs system. $\tau =$ $\left[ \tau _ { u } , \tau _ { v } , \tau _ { r } \right] ^ { T }$ and ${ \tau _ { a } } = [ \bar { \tau _ { a u } } , \tau _ { a v } , \tau _ { a r } ] ^ { T }$ are the control inputs before and after the restriction respectively.

# 3 Controller design and stability analysis

This paper proposes an FTPPCAF method, divided into two components: a kinematic controller and a dynamic controller. Firstly, we design an INDO with state error feedback based on the NDO to accurately estimate and compensate for UED. Secondly, in accordance with the defined PPF, the trajectory tracking errors of MSVs are transformed using a NPL. The introduction of the transformed error allows for unconstrained control instead of the original error. Finally, combining FT auxiliary functions and dynamic auxiliary functions, the control law is designed.

# 3.1 Design of INDO

For the general first-order nonlinear system in [14]:

$$
M \dot { \boldsymbol { v } } = \boldsymbol { f } ( \boldsymbol { v } ) + \boldsymbol { \tau } + \boldsymbol { \omega }
$$

The general structure of the NDO takes the following form:

$$
\left\{ \begin{array} { l } { { \hat { \omega } = \alpha + K M v } } \\ { { \dot { \alpha } = - K \alpha - K \left[ f \left( v \right) + \tau + K M v \right] } } \end{array} \right.
$$

where, $\hat { \omega } = \left[ \hat { \omega } _ { 1 } \quad \hat { \omega } _ { 2 } \quad \hat { \omega } _ { 3 } \right] ^ { T } \in R ^ { 3 }$ is the vector composed of the UED value. $K \in R ^ { \vec { 3 } \times 3 }$ is the designed diagonal matrix with positive definite parameters. $\alpha$ is the intermediate auxiliary state vector of the NDO.

In order to improve the estimation ability of NDO for time-varying disturbance, INDO is designed based on the state error feedback. $\hat { v }$ is defined as the estimated value of the state variable $\upsilon$ , and its estimated error is $\tilde { v } = v - \hat { v }$ . The design INDO form is as follows:

$$
\left\{ \begin{array} { l } { \dot { \omega } = \alpha + I M v } \\ { \dot { \alpha } = - I \alpha - I \left[ f \left( v \right) + \tau + I M v \right] + G M \tilde { v } } \\ { M ( \hat { v } ) ^ { \prime } = f \left( v \right) + \tau + \hat { \omega } } \end{array} \right.
$$

where, $G$ is a design parameter. And the derivative of disturbance estimation error and velocity estimation error are expressed as:

$$
\left\{ \begin{array} { l } { ( \tilde { \omega } ) ^ { \prime } = \dot { \omega } - I \tilde { \omega } - G M \tilde { v } } \\ { M ( \tilde { v } ) ^ { \prime } = M \dot { v } - M ( \hat { v } ) ^ { \prime } = \tilde { \omega } } \end{array} \right.
$$

Applying Laplace transformation to the above equation, we can obtain the transfer function where the interference is the input and the estimation error is the output as follows:

$$
\left\{ \begin{array} { l } { \dot { \lambda } _ { 1 } = - q _ { 1 } \lambda _ { 1 } + J \left( \varphi \right) \lambda _ { 2 } } \\ { \dot { \lambda } _ { 2 } = - q _ { 2 } M ^ { - 1 } \lambda _ { 1 } + M ^ { - 1 } \tau _ { \Delta } } \end{array} \right.
$$

$$
G _ { \omega } ^ { \tilde { \omega } } \left( s \right) = \frac { s ^ { 2 } } { s ^ { 2 } + l s + k }
$$

It can be obtained that when $\omega$ is a time variable, if its second derivative $\ddot { \omega }$ exists and is bounded, then the estimation error is bounded, and its boundary is

$$
| \tilde { \omega } | < \frac { 1 } { k } | \ddot { \omega } | _ { \mathrm { m a x } }
$$

When $\omega$ is constant or the slope input, the estimation error $\tilde { \omega }$ can converge to 0. Therefore, the design parameters of INDO should satisfy: $l > 0$ , $k > 0$ . Compared with traditional NDO, INDO can estimate time-varying disturbance better.

# 3.2 Controller design

Step 1: To transform the constraint problem related to the trajectory tracking position error $x _ { 1 }$ into a bounded problem concerning the new error variable $H _ { 1 }$ , it is essential to define the upper and lower bounds for the PPF as follows:

$$
\left\{ \begin{array} { l } { \Omega _ { 1 } \left( t \right) = + \hbar _ { \operatorname* { m a x } } \varpi _ { i } \left( t \right) } \\ { \Omega _ { 2 } \left( t \right) = - \hbar _ { \operatorname* { m i n } } \varpi _ { i } \left( t \right) } \end{array} \right.
$$

Then, a suitable nonlinear error conversion function is designed as follows:

$$
H _ { 1 } = f \left( x _ { 1 } , \Omega _ { 1 } , \Omega _ { 2 } \right) = \frac { x _ { 1 } } { \left( \Omega _ { 1 } - x _ { 1 } \right) \left( x _ { 2 } + \Omega _ { 2 } \right) }
$$

In this context, $H _ { 1 }$ represents the updated error variable following the application of the error conversion function. Equation (14) fulfills the following three conditions:

• $H _ { 1 } \ = \ f ( x _ { 1 } , \Omega _ { 1 } , \Omega _ { 2 } )$ is a strictly monotonically decreasing function of time $t$ .   
· $e = 0$ if and only if $H _ { 1 } = 0$ .   
• When the trajectory tracking error is closer to the upper and lower bound of the PPF (13), the error variable undergoes a transformation such that, after conversion, it tends to approach infinity.

Lemma 3 [15] A logarithmic performance function has been utilized to constrain the system tracking error variable within the PPF. However, the complexity arises from the requirement to utilize the corresponding logarithmic inverse function in the error conversion process, potentially causing computational challenges and the singularity problem in the designed control law.

The derivative of formula (14) can be obtained:

$$
\begin{array} { r } { \dot { x } _ { 1 } \left( \Omega _ { 1 } - x _ { 1 } \right) \left( x _ { 1 } + \Omega _ { 2 } \right) - \hphantom { x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x } } \\ { \dot { H } _ { 1 } = \frac { x _ { 1 } } { \hphantom { x x x x x x x x x x x x x x x x } + \left( \Omega _ { 1 } - x _ { 1 } \right) ^ { 2 } \left( x _ { 1 } + \Omega _ { 2 } \right) } \hphantom { x x x x x x x x x x x x x } } \\ { \dot { H } _ { 1 } = \frac { x _ { 1 } } { \hphantom { x x x x x x x x x x x } \left( \Omega _ { 1 } - x _ { 1 } \right) ^ { 2 } \left( x _ { 1 } + \Omega _ { 2 } \right) ^ { 2 } } } \end{array}
$$

$$
\dot { H } _ { 1 } = \Im \dot { x } _ { 1 } + \xi
$$

where,

$$
\Im = \frac { x _ { 1 } ^ { 2 } + \Omega _ { 1 } \Omega _ { 2 } } { \left( \Omega _ { 1 } - x _ { 1 } \right) ^ { 2 } \left( x _ { 1 } + \Omega _ { 2 } \right) ^ { 2 } }
$$

$$
\xi = \frac { - x _ { 1 } ^ { 2 } \left( \dot { \Omega } _ { 1 } - \dot { \Omega } _ { 2 } \right) - x _ { 1 } \left( \dot { \Omega } _ { 2 } \Omega _ { 1 } + \Omega _ { 2 } \dot { \Omega } _ { 1 } \right) } { \left( \Omega _ { 1 } - x _ { 1 } \right) ^ { 2 } \left( x _ { 1 } + \Omega _ { 2 } \right) ^ { 2 } }
$$

Among them, $\mathfrak { T } = d i a g \left( \mathfrak { T } _ { 1 } , \mathfrak { T } _ { 2 } , \mathfrak { T } _ { 3 } \right)$ , $\boldsymbol { \xi } = \left[ \xi _ { 1 } , \xi _ { 2 } , \xi _ { 3 } \right] ^ { T }$

Design the virtual control law $\beta \in R ^ { 3 }$ as follows:

$$
\beta = J ^ { T } \left( \varphi \right) \mathbb { S } ^ { - 1 } \left( - P _ { 1 } H _ { 1 } - \xi - \mathbb { S } q _ { 1 } \lambda _ { 1 } + \mathbb { S } \dot { \eta } _ { d } - z \Theta _ { 1 } \right)
$$

where, $Z > 0$ is a positive definite diagonal matrix, $Z =$ d $\dot { \boldsymbol { a } } g \left( z _ { 1 } , z _ { 2 } , z _ { 3 } \right)$ . $\Theta _ { 1 }$ is the introduced differentiable function $\Theta _ { 1 } = \left[ \Theta _ { 1 1 } , \Theta _ { 1 2 } , \Theta _ { 1 3 } \right] ^ { T }$ , which is used to achieve finite time convergence of trajectory tracking error.

$$
\Theta _ { j } = \left\{ \begin{array} { l l } { s i g n \left( h _ { 1 j } \right) \big | h _ { 1 j } \big | ^ { 2 \sigma - 1 } , \big | h _ { 1 j } \big | \ge \mu _ { j } } \\ { \left[ \left( 3 - 2 \sigma \right) \mu _ { j } ^ { 2 \sigma - 2 } \right] h _ { 1 j } - } \\ { \left[ \left( 2 - 2 \sigma \right) \mu _ { j } ^ { 2 \sigma - 3 } \right] h _ { 1 j } ^ { 2 } , \big | h _ { 1 j } \big | < \mu _ { j } } \end{array} \right.
$$

$\sigma$ is a design parameter, $0 ~ < ~ \sigma ~ < ~ 1$ . $\mu _ { j } > 0$ is a small normal number.Substituting (19) into (15), we obtain

$$
\dot { H } _ { 1 } = - P _ { 1 } H _ { 1 } + J \left( \varphi \right) \Im S - Z \Theta
$$

Redefine $v _ { d }$ as a first-order low-pass filter for dynamic surface control (DSC).

$$
\left\{ \begin{array} { l l } { T _ { d } \dot { v } _ { d } + \dot { v } _ { d } = \beta } \\ { \dot { v } _ { d } \left( 0 \right) = \beta \left( 0 \right) } \end{array} \right.
$$

In the given expression, $T _ { d }$ represents a time constant, and $\beta$ stands for the defined virtual control law. The substitution of $\dot { v } _ { d }$ for $\dot { \boldsymbol { \beta } }$ is employed to circumvent computational complexities, such as differential explosion, which may arise when directly deriving $\beta$ and its derivatives in conventional backstepping methods. The error in filtering, denoted as $Y$ and generated by the Dynamic State Correction (DSC), is defined as follows:

$$
Y = v _ { d } - \beta
$$

By combining the earlier expressions (22) and (23), the time derivative of $Y$ can be derived as:

$$
\left\{ \begin{array} { l l } { \dot { Y } = - \frac { 1 } { T _ { d } } Y + \kappa } \\ { \kappa = - \dot { \beta } } \end{array} \right.
$$

Step 2: Transform the trajectory tracking velocity error into a new error variable $H _ { 2 }$ , defining the error vector $H _ { 2 }$ .

$$
H _ { 2 } = v - v _ { d } - \lambda _ { 2 }
$$

Nevertheless, the presence of DO errors may impact the control effectiveness. To mitigate this, an adaptive law is incorporated to estimate the boundary of DO error, thereby reducing chattering and enhancing control accuracy. Consequently, the expression is formulated as follows:

$$
\begin{array} { r } { ( \hat { \zeta } ) ^ { \prime } = \pi \left[ \Xi \left( H _ { 2 } \right) H _ { 2 } - O \left( \hat { \zeta } - \zeta ^ { 0 } \right) \right] } \end{array}
$$

In formula (26), let $\pi ~ = ~ \mathrm { d i a g } \left( \pi _ { 1 } , \pi _ { 2 } , \pi _ { 3 } \right)$ and $O \ =$ $\mathrm { d i a g } \left( O _ { 1 } , O _ { 2 } , O _ { 3 } \right)$ be the designed diagonal matrix with positive definite parameters. Also, $\zeta ^ { 0 } = \left[ \zeta _ { 1 } ^ { 0 } , \zeta _ { 2 } ^ { 0 } , \zeta _ { 3 } ^ { 0 } \right] ^ { T } \in R ^ { 3 }$ serves as a initial value for $\hat { \zeta } = \left[ \hat { \zeta } _ { 1 } , \hat { \zeta } _ { 2 } , \hat { \zeta } _ { 3 } \right] ^ { T } \in R ^ { 3 }$ , which is the vector consisting of the estimated upper bound of the unknown uncertainty term, in this case, the upper bound of the DO error.

$$
\Xi \left( H _ { 2 } \right) = d i a g \left( \operatorname { t a n h } \frac { h _ { 2 1 } } { \wp _ { 1 } } , \operatorname { t a n h } \frac { h _ { 2 2 } } { \wp _ { 2 } } , \operatorname { t a n h } \frac { h _ { 2 3 } } { \wp _ { 3 } } \right)
$$

$\wp _ { i }$ is the design positive constant. And an adaptive law is designed to estimate the boundary vector of the DO error. Therefore, the optimal control law is as follows:

$$
\begin{array} { c } { { \tau = - P _ { 2 } H _ { 2 } - Z _ { 2 } \Theta - \Xi \left( H _ { 2 } \right) \hat { \zeta } } } \\ { { - J ^ { T } \left( \varphi \right) \Im H _ { 1 } - q _ { 2 } \lambda _ { 2 } - \hat { \omega } + M \dot { v } _ { d } } } \end{array}
$$

Lemma 4 The previously designed $_ { D O }$ serves the purpose of estimating and compensating for disturbances. However, the presence of $_ { D O }$ errors can impact the control effectiveness. Hence, the adaptive law in formula (28) is incorporated to estimate the upper bound of disturbance observation. The inclusion of the hyperbolic tangent function aims to mitigate chattering and enhance control accuracy.

# 3.3 Stability analysis

For the closed-loop trajectory tracking control system defined by equations (1), (5), (19), (26), and (28), our consideration involves the following Lyapunov function:

$$
V = \frac { 1 } { 2 } H _ { 1 } ^ { T } H _ { 1 } + \frac { 1 } { 2 } H _ { 2 } ^ { T } M H _ { 2 } + \frac { 1 } { 2 } Y ^ { T } Y + \frac { 1 } { 2 } \tilde { \zeta } ^ { T } \pi ^ { - 1 } \tilde { \zeta }
$$

By differentiating the equation above, we can derive:

$$
\begin{array} { r l } & { - \mathcal { R } [ \tilde { \mathcal { R } } _ { 1 } , \mathcal { R } _ { 2 } , \mathcal { R } _ { 3 } ^ { \nu } , \mathcal { R } _ { 3 } ^ { \nu } , \mathcal { R } _ { 3 } ^ { \nu } , \mathcal { R } _ { 3 } ^ { \nu } , \mathcal { R } _ { 3 } ^ { \nu } , \mathcal { R } _ { 4 } ^ { \nu } , \mathcal { R } _ { 5 } ^ { \nu } , \mathcal { R } _ { 6 } ^ { \nu } , \mathcal { R } _ { 6 } ^ { \nu } , \mathcal { R } _ { 7 } ^ { \nu } , } \\ & { - \mathcal { R } _ { 1 } \mathcal { R } _ { 1 } \mathcal { R } _ { 1 } ^ { \nu } , \mathcal { R } _ { 2 } \mathcal { R } _ { 6 } ^ { \nu } , \mathcal { R } _ { 7 } ^ { \nu } , \mathcal { R } _ { 8 } ^ { \nu } , \mathcal { R } _ { 7 } ^ { \nu } , } \\ & { - \mathcal { R } _ { 2 } \mathcal { R } _ { 1 } ^ { \nu } , \mathcal { R } _ { 2 } ^ { \nu } , \mathcal { R } _ { 8 } ^ { \nu } , \mathcal { R } _ { 7 } ^ { \nu } , } \\ & { \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad } \quad  \\ & & { \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad } \\ & & { \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad } \\ & &  \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \quad \end{array}
$$

Let $\begin{array} { r } { \frac { 1 } { T _ { d } } = \frac { 1 } { 2 } \| R \| ^ { 2 } + \ell } \end{array}$ , we can obtain,

$$
\dot { V } \le - \iota _ { 1 } V - \iota _ { 2 } V ^ { \gamma }
$$

where, $\iota _ { 1 } \ = \ \operatorname* { m i n } \left\{ 2 \lambda _ { \operatorname* { m i n } } \left( P _ { 1 } \right) , 2 \lambda _ { \operatorname* { m i n } } \left( P _ { 2 } \right) , 2 \lambda _ { \operatorname* { m i n } } \left( \pi , \ell \right) \right\}$ . $\iota _ { 2 } \ = \ \operatorname* { m i n } \left\{ 2 \lambda _ { \operatorname* { m i n } } \left( Z _ { 1 } \right) , 2 \lambda _ { \operatorname* { m i n } } \left( Z _ { 2 } \right) \right\}$ . And $\lambda _ { \mathrm { m i n } } \left( \cdot \right)$ is the smallest eigenvalue of the matrix.

According to (30) and Lemma 1, it can be obtained that, in finite time, it can converge to the tiny domain near the zero with radius $\mu _ { j }$ , and time $T$ is

$$
T \leq \frac { 1 } { \iota _ { 1 } \left( 1 - \gamma \right) } I n \frac { \iota _ { 1 } V ^ { 1 - \gamma } \left( 0 \right) - \iota _ { 2 } } { \iota _ { 2 } }
$$

# 4 Simulation results and discussions

This study conducted simulation experiments using the supply ship mentioned in [16] as the experimental subject. Table 1 lists the model parameters and design parameters. Other simulation parameters are given as the following Table 2.

Table 1: Model Parameters   

<table><tr><td rowspan=1 colspan=1>symbol</td><td rowspan=1 colspan=1>value</td><td rowspan=1 colspan=1>symbol</td><td rowspan=1 colspan=1>value</td></tr><tr><td rowspan=1 colspan=1>M11</td><td rowspan=1 colspan=1>5.3122 × 106</td><td rowspan=1 colspan=1>C32</td><td rowspan=1 colspan=1>8.2831r</td></tr><tr><td rowspan=1 colspan=1>M22</td><td rowspan=1 colspan=1>8.2831× 106</td><td rowspan=1 colspan=1>D11</td><td rowspan=1 colspan=1>5.0242×104</td></tr><tr><td rowspan=1 colspan=1>M33</td><td rowspan=1 colspan=1>3.7454×109</td><td rowspan=1 colspan=1>D22</td><td rowspan=1 colspan=1>2.7229×105</td></tr><tr><td rowspan=1 colspan=1>C13</td><td rowspan=1 colspan=1>-8.2831v</td><td rowspan=1 colspan=1>D23</td><td rowspan=1 colspan=1>4.3933×106</td></tr><tr><td rowspan=1 colspan=1>C23</td><td rowspan=1 colspan=1>5.3122u</td><td rowspan=1 colspan=1>D32</td><td rowspan=1 colspan=1>-4.3933×106</td></tr><tr><td rowspan=1 colspan=1>C31</td><td rowspan=1 colspan=1>8.2831r</td><td rowspan=1 colspan=1>D33</td><td rowspan=1 colspan=1>4.1894×108</td></tr></table>

The control objective is to track the desired trajectory, $\begin{array} { r l r } { x _ { d } } & { { } = } & { 5 0 + 6 t } \end{array}$ , $\begin{array} { r c l } { y _ { d } } & { = } & { 3 5 0 \sin ( 0 . 0 2 t ) } \end{array}$ , $\begin{array} { r l } { \psi _ { d } } & { { } = } \end{array}$ arctan $( 7 \cos ( 0 . 0 2 t ) / 6 )$ , $\eta _ { d } ( 0 ) = [ 1 0 m , 0 m , \pi / 4 ]$ , $v _ { d } ( 0 ) =$ $[ 0 , 0 , 0 ] m / s$ . To demonstrate the advantages of the developed INDO, this paper compares it with control algorithms based on NDO, where all parameters remain unchanged except for the design of disturbance observers. To test the effectiveness of the proposed FTPPCAF scheme, trajectory tracking experiments were conducted in two sets of UED simulation cases.

Table 2: Controller Parameters   

<table><tr><td rowspan=1 colspan=1>parameter</td><td rowspan=1 colspan=1>value</td></tr><tr><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>diag{2,2,2}</td></tr><tr><td rowspan=1 colspan=1>I</td><td rowspan=1 colspan=1>diag{20,20,20}</td></tr><tr><td rowspan=1 colspan=1>G</td><td rowspan=1 colspan=1>diag{100,100,100}</td></tr><tr><td rowspan=1 colspan=1>q1</td><td rowspan=1 colspan=1>diag{5,50,5}</td></tr><tr><td rowspan=1 colspan=1>q2</td><td rowspan=1 colspan=1>diag{10,10,10}</td></tr><tr><td rowspan=1 colspan=1>Tu</td><td rowspan=1 colspan=1>[-1 × 10,9 × 104](kN)</td></tr><tr><td rowspan=1 colspan=1>Tu</td><td rowspan=1 colspan=1>[-1.5 × 107,1 × 105](kN)</td></tr><tr><td rowspan=1 colspan=1>Tr</td><td rowspan=1 colspan=1>[-1 × 10°,1 × 104](kN)</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>diag{8 × 10-5,1 × 10-5,0.9 × 10-5}</td></tr><tr><td rowspan=1 colspan=1>T</td><td rowspan=1 colspan=1>diag{1.1× 10,1.1 × 10,9 ×10²}</td></tr><tr><td rowspan=1 colspan=1>P1</td><td rowspan=1 colspan=1>diag{0.3,0.4,0.3}</td></tr><tr><td rowspan=1 colspan=1>P</td><td rowspan=1 colspan=1>diag{1×104,3 ×10,2 ×10}</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0.75</td></tr><tr><td rowspan=1 colspan=1>P1</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>0.1</td></tr><tr><td rowspan=1 colspan=1>Z1</td><td rowspan=1 colspan=1>diag{5,5,5}</td></tr><tr><td rowspan=1 colspan=1>Z2</td><td rowspan=1 colspan=1>diag{5,5,0.5}</td></tr><tr><td rowspan=1 colspan=1>Td</td><td rowspan=1 colspan=1>0.3</td></tr><tr><td rowspan=1 colspan=1>S</td><td rowspan=1 colspan=1>0.1</td></tr><tr><td rowspan=1 colspan=1>S</td><td rowspan=1 colspan=1>0.1</td></tr><tr><td rowspan=1 colspan=1>S</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>Tc</td><td rowspan=1 colspan=1>diag(10,10,10)</td></tr><tr><td rowspan=1 colspan=1>R</td><td rowspan=1 colspan=1>diag(5×104,5×104,5×10)</td></tr></table>

# 4.1 Description of two case studies

Case Study 1 simulates UED using a first-order Markov process $\dot { \omega } = - T _ { c } ^ { - 1 } \omega + R n$ . Meanwhile, introducing fluctuation factors into the simulation environment will significantly enhance the effectiveness and persuasiveness of the simulation. In Case Study 2, we use the Torsethaugen bimodal spectrum to simulate ocean waves, as illustrated in

![](images/cb1eb7e9f06643a344949e05640c258b6a83aa267643b5c022932fd3a1427388.jpg)  
  
Fig. 1: Wavefront simulation curves

# 4.2 Simulation comparative analysis

The simulation results are presented in Fig. 2 to Fig. 6 illustrates the actual MSV trajectories under two simulated sea conditions, comparing the reference trajectory with two control strategies. It is noticeable that both strategies enable the MSV to track the preset reference trajectory after a brief initial turn. This is because the initial position of the reference trajectory differs from that of the actual trajectory at certain times.

The blue line indicates the preset reference trajectory, with the purple dotted line and green dashed line depicting the NDO-FTPPC scheme using traditional disturbance observers for Disturbance Cases One and Two, respectively. The yellow dotted line and red dashed line show the tracking curves for the improved disturbance observer INDO-FTPPC under various sea conditions. Three distinct observations can be made from the enlarged views: first, the INDO control strategy outperforms the NDO control scheme at sharp turns; second, the INDO curve exhibits superior tracking capabilities where the expected trajectory curvature is relatively gradual; third, under Disturbance Case One, the tracking performance is superior to that of Disturbance Case Two, but the INDO control scheme’s performance is not as good as that of the NDO control scheme, indicating that INDO possesses improved self-regulation and disturbance estimation capabilities.

![](images/d3383849ca4a7d6348642b3c77d092077f7b6c175fda84193040dd72796ba7e7.jpg)  
Fig. 2: Actual and reference trajectories

Fig. 3 shows the system control input. Fig. 4 illustrates the output tracking error curves for both control schemes, with the blue solid line indicating the symmetric time-varying constraint boundary. It is evident that the FTPPC control scheme, developed using INDO, successfully meets symmetric time-varying constraints on the ship’s output tracking error, and exhibits a faster convergence rate as highlighted in the enlarged local graph. Once the tracking is stable, the error is significantly reduced compared to that under the NDO control scheme.

Fig. 5 illustrates the interference estimation error of INDO. The adaptive rate, when appropriately parameterized, demonstrates strong capabilities for estimating and compensating for the upper bound of disturbance observation errors. Fig. 6 compares the UED under two sea conditions with the disturbance observations obtained under each control scheme, demonstrating that the INDO-FTPPC scheme effectively estimates and precisely compensates for UED across varying sea conditions, with enhanced accuracy and without drift errors.

![](images/211170af789bea67593967e13d0b25a1a6d9223fbe0d851593d3cbc6082b8725.jpg)  
Fig. 3: System control input

![](images/bcd8bcdf86120225cda868d9b7b21edd6023f291e7113d3b3429b8751ce8ff6e.jpg)  
Fig. 4: Output tracking errors of vessels

![](images/a72edba5a746400154402dcb431445b8be8ba2ec86e66f94ad660c319c36ad02.jpg)  
Fig. 5: INDO error and upper bound estimation

# 5 Conclusion

This paper aims at the MSVs with prescribed performance under the influence of input constraints, UED and model uncertainties. In this paper, a MSV trajectory tracking control scheme based on INDO-FTPPCAF algorithm is proposed for FT trajectory tracking problem. Firstly, a three-degreeof-freedom MSV motion model for trajectory tracking control design is given by reasonable simplification. Secondly,

![](images/6d48045d37c7e792a1e100eb0e7dcd6e2bc79eb14d4dd8bfc2c541160e7c1dad.jpg)  
Fig. 6: UED and observations

time control for robotic manipulators with terminal sliding mode, Automatica, 41(11): 1957–1964, 2005.   
[13] C. Bechlioulis, G. Rovithakis, Robust adaptive control of feedback linearizable MIMO nonlinear systems with prescribed performance, IEEE T. Automat. Contr., 53(9): 2090–2099, 2008.   
[14] J. Du, X. Hu, and H. Liu, Adaptive robust output feedback control for a marine dynamic positioning system based on a high-gain observer, IEEE Trans. Neural Netw. Learn Syst., 26(11): 2775–2786, 2015.   
[15] Y. Wang, H. Wang, M. Li, D. Wang, and M. Fu, Adaptive fuzzy controller design for dynamic positioning ship integrating prescribed performance, Ocean Eng., 219: 107956, 2021.   
[16] T. Fossen, S. Sagatun, and A. Sørensen, Identification of dynamically positioned ships, Control Eng. Prac., 4: 369–376, 1996.

INDO method based on state feedback is used to estimate and compensate UED. In addition, the performance function is introduced to convert the track tracking error of the MSV by the non-logarithmic error conversion function, so that the transient and steady performance of the MSV can meet the preset requirements. Through theoretical analysis, the proposed control scheme can guarantee the tracking error of the closed-loop system FTS. The simulation results verify the effectiveness of the INDO-FTPPC strategy.

# References

[1] L. Zhou, Z. Shen, Y. Nie, and H. Yu, Event-triggered adaptive dynamic programming for optimal tracking control of unmanned surface vessel with input constraints, T. I. Meas. Control, 45(15): 2835-2847, 2023.   
[2] Z. Shen, X. Zhang, Recursive sliding-mode dynamic surface adaptive control for ship trajectory tracking with nonlinear gains, Acta Automatica, 44(10): 1833–1841, 2018.   
[3] C. Li, X. Meng,and J. Wang, Design of aircraft tracking controller based on disturbance observer, J Syst Eng Electron, 44(8): 2593–2600, 2022.   
[4] F. Amato, M. Ariola, and P. Dorato, Finite-time control of linear systems subject to parametric uncertainties and disturbances, Automatica, 37(9): 1459–1463, 2001.   
[5] C. Bechlioulis, G. Rovithakis, Prescribed performance adaptive control of SISO feedback linearizable systems with disturbances, IEEE, 1035–1040, 2008.   
[6] S. Gao, X. Liu, Y. Jing, and G. Dimirovski, A novel finite-time prescribed performance control scheme for spacecraft attitude tracking, Aerosp. Sci. Technol., 118: 107044, 2021.   
[7] M. Fu, L. Wang, Adaptive finite-time event-triggered control of marine surface vehicles with prescribed performance and output constraints, Ocean Eng., 238: 109712, 2021.   
[8] Z. Shen, Q. Wang, S. Dong, and H. Yu, Dynamic surface control for tracking of unmanned surface vessel with prescribed performance and asymmetric time-varying full state constraints, Ocean Eng., 253: 111319, 2022.   
[9] J. Lin, H. Liu, and X. Tian, Neural network-based prescribed performance adaptive finite-time formation control of multiple underactuated surface vessels with collision avoidance, J Franklin I, 359(11): 5174–5205, 2022.   
[10] S. Gao, X. Liu, Y. Jing, and G. Dimirovski, A novel finitetime prescribed performance control scheme for spacecraft attitude tracking, Aerosp. Sci. Technol., 118: 107044, 2021.   
[11] W. Wu, Y. Zhang, W. Zhang, and W. Xie, Distributed finitetime performance-prescribed time-varying formation control of autonomous surface vehicles with saturated inputs, Ocean Eng., 266: 112866, 2022.   
[12] S. Yu, X. Yu, B. Shirinzadeh, and Z. Man, Continuous finite-
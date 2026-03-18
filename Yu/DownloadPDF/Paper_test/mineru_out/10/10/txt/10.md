# Cooperative Trajectory Tracking Control for USV-AUV Based Integral Terminal Sliding Mode Control

Ruilin Hu   
School of Marine Engineering   
Jimei University   
Xiamen, China   
hrlxds01@163.com   
Defeng Wu\*   
School of Marine Engineering   
Jimei University   
Xiamen, China   
defeng@jmu.edu.cn   
Zheng You   
School of Marine Engineering   
Jimei University   
Xiamen, China   
youzheng@jmu.edu.cn

Abstract—This paper addresses the cooperative control of surface-underwater heterogeneous systems comprising an unmanned surface vehicle (USV) and an autonomous underwater vehicle (AUV) under unknown environmental disturbances. An integral terminal sliding mode controller is designed to enhance convergence speed and steady-state performance. Meanwhile, a disturbance observer is constructed to estimate external disturbances, thereby improving control precision and system robustness. Numerical simulations demonstrate that the proposed cooperative system control strategy achieves finite-time convergence and maintains robustness against disturbances.

Index Terms—Integral terminal sliding mode control (ITSMC), unmanned surface vehicle (USV), autonomous underwater vehicle (AUV), heterogeneous cooperative control, trajectory tracking.

# I. INTRODUCTION

In recent years, the increasing demand for marine resource exploration and environmental monitoring has driven the rapid development of unmanned marine systems. Among them, unmanned surface vehicle (USV) and autonomous underwater vehicle (AUV), as key platforms, have demonstrated important roles in complex tasks such as underwater mapping, disaster response, and ecological investigation [1]. However, a single USV or AUV suffers from inherent shortcomings such as limited operational range, insufficient sensor coverage, and susceptibility to ocean dynamic perturbations. To address these issues, heterogeneous cooperative systems combining USV and AUV have attracted much attention for enhancing mission efficiency and reliability in complex ocean environments due to their complementary advantages [2].

Sliding mode control (SMC), valued for its robustness against uncertainties and disturbances, is extensively applied in multi unmanned marine systems [3]. Conventional SMC only guarantees that tracking errors asymptotically approach equilibrium. To achieve finite-time convergence of the tracking error and enhance the convergence properties of dynamical systems, terminal SMC (TSMC) was subsequently proposed. The authors in [4] proposed a nonsingular fast fuzzy TSMC for multiple AUVs, integrating fuzzy logic rules and an enhanced sliding surface to improve convergence and robustness against disturbances.

The TSMC enhances convergence speed and improves robustness to uncertainties, but its primary limitation is the singularity issue. As a new form of singular-free TSMC, Integral TSMC (ITSMC) not only guarantees the convergence of tracking errors within a finite time but also enhances the robustness of the state reaching phase, enabling rapid trajectory tracking and high-precision control [5]. When USV and AUV cooperatively perform trajectory tracking, ITSMC method can drive the cooperative system to rapidly approach the desired trajectory under complex ocean disturbances, while maintaining tracking errors within a small range, thus improving operational reliability in complex marine environments.

Based on the above discussion. An ITSMC approach is put forward to deal with the USV-AUV cooperative trajectory tracking problem, achieving finite-time convergence and disturbance robustness of the system.

# II. PROBLEM FORMULATION

In this paper, the motion of the USV on the horizontal plane is considered, and a 3-DOF model expression is given as follows [6]:

$$
\dot { \eta } _ { u } = J \left( \psi _ { u } \right) \nu _ { u }
$$

$$
M _ { u } \dot { \nu } _ { u } + C _ { u } \left( \nu _ { u } \right) \nu _ { u } + D _ { u } \left( \nu _ { u } \right) \nu _ { u } = \tau _ { u } + d _ { u }
$$

where $\eta _ { u } \ = \ [ x _ { u } , y _ { u } , \psi _ { u } ] ^ { T } \ \in \ \mathbb { R } ^ { 3 }$ denotes the position vector of USV in the earth-fixed frame. The velocity vector $\nu _ { u } = [ u _ { u } , v _ { u } , r _ { u } ] ^ { T } \in \mathbb { R } ^ { 3 }$ represents the motion components of USV in the body-fixed frame, specifically the surge velocity $u _ { u }$ , sway velocity $v _ { u }$ , and yaw velocity $r _ { u }$ . Similarly, the control vector $\tau _ { u } ~ = ~ [ \tau _ { u 1 } , \tau _ { u 2 } , \tau _ { u 3 } ] ^ { T } ~ \in ~ \mathbb { R } ^ { 3 }$ , including the surge force $\tau _ { u 1 }$ , sway force $\tau _ { u 2 }$ , and yaw moment $\tau _ { u 3 }$ . $d _ { u } = [ d _ { u 1 } , d _ { u 2 } , d _ { u 3 } ] ^ { T } \in \mathbb { R } ^ { 3 }$ denotes the unknown external disturbances of the USV under the body-fixed frame. Meanwhile, $J ( \psi _ { u } )$ denotes the rotational matrix. $M _ { u } \in \mathbb { R } ^ { 3 \times 3 }$ is the positive-definite and symmetric inertia matrix. $C _ { u } ( \nu _ { u } ) \in \mathbb { R } ^ { 3 \times 3 }$ is the Coriolis and centripetal matrix. $D _ { u } ( \nu _ { u } ) \in \mathbb { R } ^ { 3 \times 3 }$ is the damping matrix. Detailed expressions are given by [6].

The motion of the AUV in 3D space is considered, a 4-DOF model is given as follows [7]:

$$
\dot { \eta } _ { a } = J \left( \psi _ { a } \right) \nu _ { a }
$$

$$
M _ { a } \dot { \nu } _ { a } + C _ { a } \left( \nu _ { a } \right) \nu _ { a } + D _ { a } \left( \nu _ { a } \right) \nu _ { a } + g \left( \eta _ { a } \right) = \tau _ { a } + d _ { a }
$$

where $\eta _ { a } = [ x _ { a } , y _ { a } , z _ { a } , \psi _ { a } ] ^ { T } \in \mathbb { R } ^ { 4 }$ denotes the position vector of AUV in the earth-fixed frame. The velocity vector $\nu _ { a } =$ $[ u _ { a } , v _ { a } , w _ { a } , r _ { a } ] ^ { T } \in \mathbb { R } ^ { 4 }$ represents the motion components of AUV in the body-fixed frame, specifically the surge velocity $u _ { a }$ , sway velocity $v _ { a }$ , heave velocity $w _ { a }$ and yaw velocity $r _ { a }$ . Similarly, the control vector $\tau _ { a } = [ \tau _ { a 1 } , \tau _ { a 2 } , \tau _ { a 3 } , \tau _ { a 4 } ] ^ { T } \in \mathbb { R } ^ { 4 }$ including the surge force $\tau _ { a 1 }$ , sway force $\tau _ { a 2 }$ , heave force $\tau _ { a 3 }$ and yaw moment $\tau _ { a 4 }$ . $d _ { a } = [ d _ { a 1 } , d _ { a 2 } , d _ { a 3 } , d _ { a 4 } ] ^ { T } \in \mathbb { R } ^ { 4 }$ denotes the unknown external disturbances of the AUV under the body-fixed frame. Meanwhile, $J ( \psi _ { a } )$ denotes the rotational matrix. $M _ { a } ~ \in ~ \mathbb { R } ^ { 4 \times 4 }$ is the positive-definite and symmetric inertia matrix. $C _ { a } ( \nu _ { a } ) \in \mathbb { R } ^ { 4 \times 4 }$ is the Coriolis and centripetal matrix. $D _ { a } ( \nu _ { a } ) \in \mathbb { R } ^ { 4 \times 4 }$ is the damping matrix. $g \left( \eta _ { a } \right)$ denotes the restoring force and moments generated by gravitation/buoyancy. Detailed expressions are given by [7].

As depicted in Fig. 1, the heterogeneous cooperation between the USV and AUV employs a leader-follower model, where the USV acts as the leader and the AUV as the follower. The communication architecture of the AUV system is characterised by a fixed, directed topology, such that only the AUV is able to access the state of the USV. Define the tracking errors for the USV and AUV respectively as follows:

$$
e _ { u } = \eta _ { u } - \eta _ { d u } = { \left[ \begin{array} { l } { x _ { u } - x _ { d u } } \\ { y _ { u } - y _ { d u } } \\ { \psi _ { u } - \psi _ { d u } } \end{array} \right] }
$$

$$
e _ { a } = \eta _ { a } - \eta _ { d a } = \left[ \begin{array} { c } { { x _ { a } - x _ { d a } } } \\ { { y _ { a } - y _ { d a } } } \\ { { \psi _ { a } - \psi _ { d a } } } \\ { { z _ { a } - z _ { d a } } } \end{array} \right]
$$

where $\eta _ { d u }$ is the reference trajectory of USV, and $\eta _ { d a } = \eta _ { u }$ is the reference trajectory of AUV. Since the USV has three degrees of freedom, it is assumed that the depth information of the USV is zero. For the AUV, the depth information $z _ { d a }$ can be set by the operator.

Assumption $^ { l }$ [8]: The external environmental disturbances $d _ { u }$ and $d _ { a }$ affecting USV and AUV are unknown and timevarying yet bounded. Moreover, their first-order derivatives are also bounded.

Assumption 2 [9]: The desired trajectory $\eta _ { d }$ of USV and AUV are smoothly differentiable and bounded, with bounded first-order $\dot { \eta } _ { d }$ and second-order ${ \ddot { \eta } } _ { d }$

![](images/6735a8c60743e2308bd7a8d0ffc23301326881013e962919fe8c87477f2eb8f7.jpg)  
Fig. 1. Cooperative trajectory tracking of USV-AUV.

# III. MAIN RESULTS

For the nonlinear dynamics of USV-AUV system and unknown external disturbances, an ITSMC method is designed for USV-AUV cooperative control, enabling the USV-AUV system to achieve fast and accurate cooperative trajectory tracking. Simultaneously, a disturbance observer is adopted to cope with external unknown environmental disturbances.

# A. Disturbance observer design

In this section, a disturbance observer is introduced to estimate unknown environmental disturbances. The detailed design of the disturbance observer for the USV is as follows:

$$
\begin{array} { l } { \displaystyle \int \hat { d } _ { u } = \beta _ { u } + K _ { u 0 } M _ { u } \nu _ { u } } \\ { \displaystyle \dot { \beta } _ { u } = - K _ { u 0 } \beta _ { u } - K _ { u 0 } G _ { u } } \end{array}
$$

where the vector $\hat { d } _ { u } ~ = ~ \left[ \hat { d } _ { u 1 } , \hat { d } _ { u 2 } , \hat { d } _ { u 3 } \right] ^ { T } ~ \in ~ \mathbb { R } ^ { 3 }$ represents the estimated disturbance values derived from the observer. Additionally, $K _ { u 0 } \in \mathbb { R } ^ { 3 \times 3 }$ denotes a diagonal matrix that is uniformly positive definite and must be appropriately configured.

In (7), $G _ { u }$ is defined as:

$$
G _ { u } = - C ( \nu _ { u } ) \nu _ { u } - D ( \nu _ { u } ) \nu _ { u } + \tau _ { u } + K _ { u 0 } M _ { u } \nu _ { u } .
$$

Similarly, the design of the disturbance observer for the AUV is as follows:

$$
\begin{array} { l } { { \displaystyle \int \hat { d } _ { a } = \beta _ { a } + K _ { a 0 } M _ { a } \nu _ { a } } } \\ { { \displaystyle \dot { \beta } _ { a } = - K _ { a 0 } \beta _ { a } - K _ { a 0 } G _ { a } } } \end{array}
$$

where the vector $\begin{array} { r } { \hat { d } _ { a } = \left[ \hat { d } _ { a 1 } , \hat { d } _ { a 2 } , \hat { d } _ { a 3 } , \hat { d } _ { a 4 } \right] ^ { T } \in \mathbb { R } ^ { 4 } } \\ { . } \end{array}$ represents the estimated disturbance values derived from the observer. Additionally, $K _ { a 0 } \in \mathbb { R } ^ { 4 \times 4 }$ denotes a diagonal matrix that is uniformly positive definite and must be appropriately configured.

In (9), $G _ { a }$ is defined as:

$$
G _ { a } = - C ( \nu _ { a } ) \nu _ { a } - D ( \nu _ { a } ) \nu _ { a } - g ( \eta _ { a } ) + \tau _ { a } + K _ { a 0 } M _ { a } \nu _ { a } .
$$

Choosing suitable parameters can improve the robustness of the disturbance observer. A detailed proof can be found in [10].

# B. ITSMC design

This section outlines the ITSMC method design process. The design of ITSMC controllers typically involves two primary phases: initially constructing an appropriate sliding mode surface, followed by the derivation process that establishes both equivalent control law and switching control law.

The first step is to design the ITSMC surface as follows:

$$
s _ { u } = \dot { e } _ { u } + \alpha _ { u } e _ { u } + \beta _ { u } e _ { I u }
$$

where $\alpha _ { u }$ and $\beta _ { u }$ are the control parameters. $e _ { I u }$ is designed as follows:

$$
\dot { e } _ { I u } = \mathrm { s i g n } ( e _ { u } ) | e _ { u } | ^ { q _ { u } / p _ { u } }
$$

where the parameters $p _ { u }$ and $q _ { u }$ are chosen as positive odd integers, with the constraint that $p _ { u } > q _ { u } > 0$ . Additionally, the initial condition is defined as $e _ { I u } ( 0 ) ~ = ~ - ( { \dot { e } } _ { u } ( 0 ) ~ +$ $\alpha _ { u } e _ { u } ( 0 ) ) / \beta _ { u }$ .

The time derivative of (11) follows as:

$$
\dot { s } _ { u } = \ddot { e } _ { u } + \alpha _ { u } \dot { e } _ { u } + \beta _ { u } \dot { e } _ { I u } .
$$

The second step is setting $\dot { s } _ { u }$ to 0 and ignore external disturbances, the equivalent control law $\tau _ { e q u }$ is obtained as follows:

$$
\tau _ { e q u } = M _ { u } J ^ { - 1 } \left( \psi _ { u } \right) \left( \ddot { \eta } _ { d u } - \Gamma _ { u } - \alpha _ { u } \dot { e } _ { u } - \beta _ { u } \dot { e } _ { I u } \right)
$$

where $\Gamma _ { u }$ is defined as:

$$
\Gamma _ { u } = \dot { J } \left( \psi _ { u } \right) \nu _ { u } - J \left( \psi _ { u } \right) M _ { u } ^ { - 1 } \left( C _ { u } \left( \nu _ { u } \right) + D _ { u } \left( \nu _ { u } \right) \right) \nu _ { u } .
$$

To fulfill the ideal stability and convergence requirements, enhancing system robustness against uncertainties, a discontinuous switching control input is introduced. $\tau _ { s u }$ is designed as follows:

$$
\begin{array} { l } { \tau _ { s u } = M _ { u } J ^ { - 1 } ( \psi _ { u } ) \left( \frac { - 2 k _ { 1 u } } { 1 + e _ { u } ^ { - c _ { 1 u } ( | s _ { u } | - 1 ) } } | s _ { u } | ^ { \lambda _ { 1 u } } \mathrm { s i g n } ( s _ { u } ) \right. } \\ { \displaystyle \left. + \frac { - 2 k _ { 2 u } e _ { u } ^ { - c _ { 2 u } ( | s _ { u } | - 1 ) } } { 1 + e _ { u } ^ { - c _ { 2 u } ( | s _ { u } | - 1 ) } } | s _ { u } | ^ { \lambda _ { 2 u } } \mathrm { s i g n } ( s _ { u } ) \right) } \end{array}
$$

where $k _ { 1 u } > 0$ , $k _ { 2 u } > 0$ , $c _ { 1 u } > 0$ and $c _ { 2 u } > 0$ . Meanwhile, $\lambda _ { 1 u } > 1$ and $0 < \lambda _ { 2 u } < 1$ .

Finally, the necessary control input $\tau _ { u }$ for the system is derived by combining the $\hat { d } _ { u }$ obtained from the observer in (7), the equivalent control input $\tau _ { e q u }$ from (14), and the switching control input $\tau _ { s u }$ from (16). The expression for $\tau _ { u }$ is as follows:

$$
\tau _ { u } = \tau _ { e q u } + \tau _ { s u } - \hat { d } _ { u } .
$$

The design process of the AUV controller will not be discussed in further detail due to parallels in design methodology and system. The equivalent control input $\tau _ { e q a }$ is obtained as follows:

$$
\tau _ { e q a } = M _ { a } J ^ { - 1 } \left( \psi _ { a } \right) \left( \ddot { \eta } _ { d a } - \Gamma _ { a } - \alpha _ { a } \dot { e } _ { a } - \beta _ { a } \dot { e } _ { I a } \right)
$$

where $\Gamma _ { a }$ is defined as:

$$
\Gamma _ { a } = \dot { J } \left( \psi _ { a } \right) \nu _ { a } - J \left( \psi _ { a } \right) M _ { a } ^ { - 1 } \left( C _ { a } \left( \nu _ { a } \right) + D _ { a } \left( \nu _ { a } \right) \right) \nu _ { a }
$$

The switching control input $\tau _ { s a }$ is as follows:

$$
\begin{array} { l } { { \tau _ { s a } = M _ { a } J ^ { - 1 } ( \psi _ { a } ) \left( \displaystyle \frac { - 2 k _ { 1 a } } { 1 + e _ { a } ^ { - c _ { 1 a } ( | s _ { a } | - 1 ) } } | s _ { a } | ^ { \lambda _ { 1 a } } \mathrm { s i g n } ( s _ { a } ) \right. } } \\ { { \displaystyle \qquad + \left. \frac { - 2 k _ { 2 a } e _ { a } ^ { - c _ { 2 a } ( | s _ { a } | - 1 ) } } { 1 + e _ { a } ^ { - c _ { 2 a } ( | s _ { a } | - 1 ) } } | s _ { a } | ^ { \lambda _ { 2 a } } \mathrm { s i g n } ( s _ { a } ) \right) } } \end{array}
$$

where $k _ { 1 a } > 0$ , $k _ { 2 a } > 0$ , $c _ { 1 a } > 0$ and $c _ { 2 a } > 0$ . Meanwhile, $\lambda _ { 1 a } > 1$ and $0 < \lambda _ { 2 a } < 1$ .

Finally, the necessary control input $\tau _ { a }$ for the system is derived by combining the $\hat { d } _ { a }$ obtained from the observer in (9), the equivalent control input $\tau _ { e q a }$ from (18), and the switching control input $\tau _ { s a }$ from (20). The expression for $\tau _ { a }$ is as follows:

$$
\tau _ { a } = \tau _ { e q a } + \tau _ { s a } - \hat { d } _ { a } .
$$

Theorem $I$ : Consider the USV-AUV hybrid system, the tracking error $e _ { u }$ defined in (5) achieves finite-time convergence to zero via the control law $\tau _ { u }$ in (17).

Proof : Because the control inputs and systems of the USV and AUV are similar, only the proof for the USV is provided below, and the proof for the AUV is omitted.

Define the Lyapunov function $\begin{array} { r } { V = \frac { 1 } { 2 } s _ { u } ^ { T } s _ { u } } \end{array}$ and the derivative of $V$ as:

$$
\dot { V } = s _ { u } ^ { T } \dot { s } _ { u } = s _ { u 1 } \dot { s } _ { u 1 } + s _ { u 2 } \dot { s } _ { u 2 } + s _ { u 3 } \dot { s } _ { u 3 } .
$$

Differentiating of (1), $\dot { \eta _ { u } }$ can be obtained:

$$
\ddot { \eta } _ { u } = \dot { J } \left( \psi _ { u } \right) \nu _ { u } + J \left( \psi _ { u } \right) \dot { \nu } _ { u } .
$$

Substituting (2) into (23) yields:

$$
\begin{array} { r l } & { \ddot { \eta } _ { u } = \dot { J } ( \psi _ { u } ) \nu _ { u } + J ( \psi _ { u } ) M _ { u } ^ { - 1 } \Big ( \tau _ { u } + d _ { u } } \\ & { \qquad - C _ { u } ( \nu _ { u } ) \nu _ { u } - D _ { u } ( \nu _ { u } ) \nu _ { u } \Big ) } \\ & { \qquad = \dot { J } ( \psi _ { u } ) \nu _ { u } - J ( \psi _ { u } ) M _ { u } ^ { - 1 } \Big ( C _ { u } ( \nu _ { u } ) \nu _ { u } } \\ & { \qquad + D _ { u } ( \nu _ { u } ) \nu _ { u } \Big ) + J ( \psi _ { u } ) M _ { u } ^ { - 1 } ( \tau _ { u } + d _ { u } ) } \\ & { \qquad = \Gamma _ { u } + J ( \psi _ { u } ) M _ { u } ^ { - 1 } ( \tau _ { u } + d _ { u } ) . } \end{array}
$$

Substituting (14) and (16) into (17) yields:

$$
\begin{array} { l } { \displaystyle \tau _ { u } = M _ { u } J ^ { - 1 } ( \psi _ { u } ) \bigg ( \ddot { \eta } _ { d u } - \Gamma _ { u } - \alpha _ { u } \dot { e } _ { u } - \beta _ { u } \dot { e } _ { I u } } \\ { \displaystyle \qquad + \frac { - 2 k _ { 1 u } } { 1 + e _ { u } ^ { - c _ { 1 u } ( | s _ { u } | - 1 ) } } | s _ { u } | ^ { \lambda _ { 1 u } } \mathrm { s i g n } ( s _ { u } ) } \\ { \displaystyle \qquad + \frac { - 2 k _ { 2 u } e _ { u } ^ { - c _ { 2 u } ( | s _ { u } | - 1 ) } } { 1 + e _ { u } ^ { - c _ { 2 u } ( | s _ { u } | - 1 ) } } | s _ { u } | ^ { \lambda _ { 2 u } } \mathrm { s i g n } ( s _ { u } ) \bigg ) - \hat { d } _ { u } . } \end{array}
$$

Subsequently, based on (24) and (25), $\dot { s } _ { u }$ can be represented as:

$$
\begin{array} { r l } & { \hat { \xi } _ { u _ { 1 } } = \Gamma _ { u _ { 2 } } + J ( \psi _ { u _ { 3 } } ) \hat { \mathcal { A } } _ { u _ { 1 } } ^ { u _ { 1 } } \overline { { \gamma } } _ { u _ { 2 } } + \alpha _ { u _ { 3 } } + \beta _ { u _ { 4 } } \alpha _ { u _ { 5 } } + \beta _ { u _ { 6 } } \delta _ { u _ { 7 } u _ { 6 } } } \\ & { \quad = \Gamma _ { u _ { 4 } } + J ( \psi _ { u _ { 3 } } ) \hat { \mathcal { A } } _ { u _ { 1 } } ^ { u _ { 1 } } \overline { { \gamma } } _ { u _ { 2 } } ^ { u _ { 2 } } \left( \overline { { \psi } } _ { u _ { 3 } } \overline { { \gamma } } ^ { u _ { 1 } } + \Gamma _ { u _ { 4 } } ^ { u _ { 2 } } - \Gamma _ { u _ { 3 } } ^ { u _ { 3 } } \right. } \\ & { \quad \quad \quad - \alpha _ { u _ { 6 } } \delta _ { u _ { 7 } } \delta _ { u _ { 7 } } \overline { { \psi } } _ { u _ { 1 } } ^ { u _ { 1 } } + \frac { - 2 \beta _ { 1 1 } \alpha _ { u _ { 6 } } } { 1 + \epsilon _ { 2 } \epsilon _ { 3 } ^ { u _ { 1 } - 1 / ( 1 0 , u _ { 1 } - 1 ) } } | \psi _ { u _ { 1 } } | ^ { 3 } u _ { 1 } ^ { 1 / 3 } \mathrm { s i g n } ( \psi _ { u _ { 3 } } ) } \\ &  \quad \quad \quad + \frac { - 2 \beta _ { 2 2 } \alpha _ { u _ { 7 } } \overline { { \psi } } _ { u _ { 2 } } ^ { u _ { 2 } } \alpha _ { u _ { 1 } } \left( | u _ { 1 } - 1 \right) } { 1 + \epsilon _ { 3 } \epsilon _ { u _ { 1 } } \alpha _ { u _ { 1 } } \left( | u _ { 1 } - 1 \right) } | \psi _ { u _ { 1 } } | ^ { 3 } \mathrm { s i g n } ( \psi _ { u _ { 3 } } ) \end{array}
$$

where $\widetilde { d } _ { u }$ is defined as:

$$
\widetilde { d } _ { u } = \ J \left( \psi _ { u } \right) M _ { u } ^ { - 1 } ( d _ { u } - \hat { d } _ { u } ) .
$$

Finally, substituting (11) and (26) into (22) yields:

$$
\begin{array} { r l } { \left. \mathbf { x } ^ { \prime } - \mathbf { x } ^ { \prime } \right. _ { \mathbf { x } ^ { \prime } } } & { = \delta _ { x , 0 } ^ { \prime } , } \\ { = \delta _ { x , 1 } ^ { \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } } \\ & { = \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } } \\ & { \phantom { = } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } \delta _ { x , 0 } ^ { \prime \prime } } \\ & { \phantom { = } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { y , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } } \\ & { = \left( - \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } - \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \right) \delta _ { x , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } } \\ & { \phantom { = } - \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial y } \delta _ { x , 0 } ^ { \prime \prime } \Delta \mathbf { y } _ { 0 , 0 } ^ { \prime \prime } } \\ &  \phantom { = } - \frac { \partial } { \partial x } \delta _ { x , 0 } ^ { \prime \prime } \frac { \partial } { \partial x } \delta _ { x , 0 } ^  \prime \ \end{array}
$$

Through proving the stability and error convergence of the control method, the effectiveness of the ITSMC algorithm and its robust performance under external disturbances are fully demonstrated.

Remark 1: The parameters $\alpha _ { i }$ and $\beta _ { i }$ are crucial for determining the speed of system error convergence. A larger value of $\alpha _ { i }$ will slow down the system convergence rate. In contrast, a larger value of $\beta _ { i }$ will increase the oscillation frequency during the error convergence process. Increasing the values of $k _ { 1 i }$ and $k _ { 2 i }$ can enhance the control accuracy of the system and accelerate convergence, but it may also lead to increased chatter. $c _ { 1 i }$ and $c _ { 2 i }$ are vital parameters of the reaching law, where larger values result in faster convergence. Here $i \in \{ u , a \}$ . Therefore, the design of these parameters must balance fast response with engineering feasibility.

# IV. SIMULATION RESULTS

To assess the effectiveness of the proposed control method, this section presents numerical simulations. The parameters for the USV were derived from the work of [6], while those for the AUV were sourced from [11].

In the simulation, a curve was selected as the reference trajectory for USV-AUV cooperative control, denoted as $\eta _ { d }$ .

$$
\left\{ \begin{array} { l } { { x _ { d } = 0 . 2 5 t } } \\ { { y _ { d } = \sin { \left( 0 . 2 5 t \right) } + 0 . 2 5 t } } \\ { { \psi _ { d } = 0 . 0 1 t } } \end{array} \right. \ .
$$

Particularly, the reference depth of the AUV is $z _ { d } = - 2$ . The disturbance for the USV is set as follows:

$$
\begin{array}{c} \mathbf { d } _ { u } = \left[ - 0 . 9 + 2 \sin \left( 0 . 0 2 t \right) + 1 . 5 \sin \left( 0 . 1 t \right) \right.  \\ { \left. - 0 . 9 + 2 \sin \left( 0 . 0 2 t - \frac { \pi } { 6 } \right) + 1 . 5 \sin \left( 0 . 3 t \right) \right] . } \end{array}
$$

The disturbance for the AUV is set as follows:

$$
\mathbf { d } _ { a } = \left[ \begin{array} { c } { - 1 0 + 5 \sin \left( 0 . 2 t \right) + 2 \cos \left( 0 . 1 t \right) } \\ { 8 + 5 \sin \left( 0 . 2 t \right) + 2 \cos \left( 0 . 0 5 t \right) } \\ { 5 + 2 \sin \left( 0 . 1 t \right) + \cos \left( 0 . 0 5 t \right) } \\ { 5 + \sin \left( 0 . 1 t \right) + 2 \cos \left( 0 . 2 t \right) } \end{array} \right] .
$$

The controller parameters for the USV-AUV can be found in the following: $q _ { u } \ = \ 3$ , $p _ { u } ~ = ~ 5$ , $k _ { 1 u } ~ = ~ 5 \times 1 0 ^ { - 3 }$ , $k _ { 2 u } = 5 \times 1 0 ^ { - 3 }$ , $\alpha _ { u } = 1$ , $\beta _ { u } = 2$ , $c _ { 1 u } = 1 . 2$ , $c _ { 2 u } = 1 . 4$ $\lambda _ { 1 u } = 1 . 0 2$ , $\lambda _ { 2 u } = 0 . 9$ , $K _ { u 0 } = \mathrm { d i a g } \{ 2 , 2 , 2 \}$ . $q _ { a } = 3$ , $p _ { a } = 5$ $k _ { 1 a } = 5 \times 1 0 ^ { - 3 }$ , $k _ { 2 a } = 5 \times 1 0 ^ { - 3 }$ , $\alpha _ { a } = 1$ , $\beta _ { a } = 2$ , $c _ { 1 a } = 1 . 2$ $c _ { 2 a } = 1 . 4$ , $\lambda _ { 1 a } = 1 . 0 2$ , $\lambda _ { 2 a } = 0 . 9 , K _ { a 0 } = \mathrm { d i a g } \{ 2 , 2 , 2 , 2 \}$ . The initial state of USV-AUV are as follows: $\eta _ { u } ( 0 ) \ =$ $[ 0 . 5 , 0 . 5 , \pi / 5 ] ^ { T }$ , $\nu _ { u } ( 0 ) = [ 0 , 0 , 0 ] ^ { T }$ , $\eta _ { a } ( 0 ) = [ 1 , 1 , \pi / 3 , 0 ] ^ { T }$ , $\nu _ { a } ( 0 ) = [ 0 , 0 , 0 , 0 ] ^ { T }$ , $\hat { d } _ { u } ( 0 ) \bar { = } [ 0 , \bar { 0 } , 0 ] ^ { T }$ , $\hat { d } _ { a } ( 0 ) = [ 0 , 0 , 0 , 0 ] ^ { T }$ . The simulation results are shown in Figs. 2–8.

Figs. 2-3 show the cooperative trajectories for USV-AUV system in 2D plane and 3D space. The figure distinctly indicates that proposed control methods successfully drive the USV-AUV system to complete the formation cooperative task. The tracking errors of the USV and AUV across proposed method are contrasted in Fig. 4 and Fig. 6, respectively. under unknown disturbances, USV-AUV under ITSM control have great trajectory tracking performance and strong robustness. The control inputs of the USV and AUV across proposed method are contrasted in Fig. 5 and Fig. 7, respectively. the control inputs are smooth with slow variation and without obvious chattering.

![](images/0de09577c6cfc9547456ef137cd5002f9529a520785d2db4f202ce93424b5899.jpg)  
Fig. 2. Trajectory tracking of USV-AUV in 2D plane.

![](images/407cc9e7dd2636fc82af186ac1021e4cb5e9e0a194bd074fd69eea7222a0c556.jpg)  
Fig. 5. Control inputs of USV.

![](images/edd2fd5e4bf7aa9aaf11dcdd1285cf22e1f4001f4499b4c37db9239bf9c26fdb.jpg)  
Fig. 3. Trajectory tracking of USV-AUV in 3D space.

![](images/7f76e0d681246eb636270c1d640f769188a96dc4d8eba308b156de501d0c978b.jpg)  
Fig. 6. Tracking errors of AUV.

![](images/18152a2b0fb867b8be626adea4c882746cac1dcca6c7265c98af0b3808f1a0e9.jpg)  
Fig. 4. Tracking errors of USV.

![](images/0e4efa9d670d10c96a035bd5cd4b4e812bfcbca03eea5279b838df30a8ff9ba7.jpg)  
Fig. 7. Control inputs of AUV.

# V. CONCLUSION

This study presents a cooperative control framework for surface-underwater heterogeneous systems composed of an USV and an AUV under unknown environmental disturbances. By ITSMC with a disturbance observer, a robust cooperative control strategy is proposed to address the challenges of finitetime convergence, steady-state precision, and disturbance rejection. The ITSMC-based controller ensures rapid trajectory tracking and improved steady-state performance, while the disturbance observer effectively estimates and compensates for environmental disturbances, thereby enhancing system robustness. Numerical simulations validate the proposed method, demonstrating its capability to achieve finite-time convergence and maintain high control accuracy even under external disturbances.

# REFERENCES

[1] S. Gao, Z. Peng, L. Liu, et al., ”Fixed-Time Resilient Edge-Triggered Estimation and Control of Surface Vehicles for Cooperative Target Tracking Under Attacks,” IEEE Trans. Intell. Veh., vol. 8, no. 1, pp. 547-556, 2023.   
[2] Q. Zhang, S. Zhang, Y. Liu, et al., “Adaptive terminal sliding mode control for USV-ROVs formation under deceptive attacks,” Front. Mar. Sci., vol. 11, 2024.   
[3] P. Luo, D. Wu, K. Yuan, et al., “Observer-based adaptive integral terminal sliding mode formation control for a vessel train with obstacle avoidance,” Ocean Eng., vol. 283, pp. 115075, 2023.   
[4] H. Qin, J. Si, N. Wang, et al., “Disturbance estimator-based nonsingular fast fuzzy terminal sliding-mode formation control of autonomous underwater vehicles,” Int. J. Fuzzy Syst., vol. 25, pp. 395-406, 2023.   
[5] Y. Wang, C. Liu, “Distributed finite-time adaptive fault-tolerant formation–containment control for USVs with dynamic event-triggered mechanism.” Ocean Eng., vol. 280, pp. 114524, 2023.   
[6] R. Skjetne, T. I. Fossen, P. V. Kokotovic, “Adaptive maneuvering, ´ with experiments, for a model ship in a marine control laboratory,” Automatica, vol. 41, no. 2, pp. 289-298, 2005.   
[7] B. Abdurahman, A. Savvaris, A. Tsourdos, “Switching LOS guidance with speed allocation and vertical course control for path-following of unmanned underwater vehicles under ocean current disturbances,” Ocean Eng., vol. 182, pp. 412-426, 2019.   
[8] J. X. Zhang, T. Yang, T. Chai, “Neural network control of underactuated surface vehicles with prescribed trajectory tracking performance,” IEEE Trans. Neural Netw. Learn. Syst., vol. 35, no. 6, pp. 8026-8039, 2024.   
[9] J. Qin, J. Du, J. Li, “Adaptive finite-time trajectory tracking eventtriggered control scheme for underactuated surface vessels subject to input saturation,” IEEE Trans. Intell. Transp. Syst., vol. 24, no. 8, pp. 8809-8819, 2023.   
[10] K. D. Do, “Practical control of underactuated ships,” Ocean Eng., vol. 37, no. 13, pp. 1111-1119, 2010.   
[11] T. T. J. Prestero, “Verification of a six-degree of freedom simulation model for the REMUS autonomous underwater vehicle.” Ph.D. dissertation, Mass. Inst. Technol., 2001.
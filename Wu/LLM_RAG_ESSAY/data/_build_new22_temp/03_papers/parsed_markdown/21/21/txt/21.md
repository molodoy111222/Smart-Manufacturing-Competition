# High speed driving with the Affine in the Force Input model

Marco Baur and Luca Bascetta

Abstract-The AFI model is an effective representation of vehicle lateral dynamics,particularly suitable to design linear model-based trajectory tracking controllers.As already observed in the literature,however, controllers designed on the AFI model are affected at high speed by poorly damped yaw rate oscillations, that severely hamper passenger riding comfort and safety. This paper proposes a system-theoretical analysis that explains the cause of these oscillations,and opens the way to the design of an advanced gain-scheduling controller that keeps a constant desired damping ratio independently of vehicle velocity.This controller can be used as an ADAS to increase the safety and comfort of a human driven vehicle, oras the inner loop of a cascaded control architecture in an autonomous vehicle.Simulations demonstrate the effectiveness and robustness of the proposal in damping yaw rate oscillations during_a critical manoeuvre, like double-lane-change, performed at different velocities.

# I.INTRODUCTION

To be safer than their human counterpart,autonomous driving systems must be able of controlling a vehicle up to its handling limits, exploiting all the grip made available by tyreground interaction,in order to avoid obstacles and track the road,especially in emergency situations. The design of such a controller, however, is not an easy task:non-linearities of vehicle dynamics and tyre-ground interaction, arising during the execution of aggressive manoeuvres,and the presence of multiple inputs and outputs,hamper the design of an automatic path-tracking controller. They considerably limit the range of control techniques that can be used,and represent a challenge on the real-time feasibility of the control algorithm when limited computational resources are available.

An obvious way to avoid the aforementioned issues is to adopt a linear model of vehicle dynamics.However, as classical linear single-track models cannot correctly reproduce vehicle dynamics up to the limits of handling,a different approach,called Affine in the Force Input (AFI） model, was introduced in [1]. The AFI model is formulated taking as control input the front tyre lateral force in place of the steering angle. As a result，vehicle lateral dynamics are described by a linear model and a linear bound on the maximum available control action,i.e., the maximum available lateral force,can be introduced.For this reason the AFI model has been used in the literature to design linear path tracking controllers able of exploiting all the grip made available by tyre-ground interaction.Examples of these approaches are reported in [1],[2],where the AFI model was introduced together with an MPC-based linear controller to assists the driver in controlling a vehicle at its limits of handling,and in [3],where the approach was extended to consider obstacle avoidance constraints; in [4], where the AFI model is used to compute a feed-forward control action to autonomously follow a reference path while travelling at high speed; in [5],[6],where an MPC-based autonomous path tracking controller has been designed and experimentally tested; in [7],where a path tracking controller based on model inversion has been developed; and in [8], where the AFI model has been used to design a flatnessbased path tracking controller.

![](images/d125ae9142fbe32405e6405880cc441b79aaf2fa6ff2f1d842989c68bbbe880a.jpg)  
Fig. 1: Trajectory tracking controller architecture, where $x _ { \mathrm { G } }$ ， $y _ { \mathrm { G } }$ $( x _ { \mathrm { G } } ^ { \mathrm { r e f } } , ~ y _ { \mathrm { G } } ^ { \mathrm { r e f } } )$ represent vehicle center of gravity (desired) position with respect to a world reference frame; $\psi , ~ \dot { \psi }$ represent vehicle heading and yaw rate,respectively.

With the adoption of the AFI model, tyre lateral force non-linearity is extracted out of vehicle lateral dynamics. Indeed, once a suitable value of $F _ { y } ^ { f }$ is computed, front tyre lateral model has to be inverted in order to calculate the steering angle [1],the only control variable that can be actuated on a vehicle (Fig.1). This transformation, however, entails significant yaw rate oscillations arising when the vehicle is travelling at high speed,i.e.,at velocities between 100 and $1 4 0 \mathrm { K m / h }$ ，whose damping decreases as vehicle velocity increases,as it has been observed,e.g.，in [8], [4]. Furthermore,the only attempt to explain the reason of these oscillations was done in [4],[9],ascribing it to the complexity of tyre lateral force model at large velocities, or to a reduction of tyre damping occurring at high speed. However, simulations performed on a nonlinear single-track model based on Fiala tyre lateral force model, that does not include tyre stiffness and damping,reveal the presence of yaw rate oscillations when directly controlling the front lateral force. In conclusion, no convincing explanation of the causes of these oscillations,and no viable solution to reduce their detrimental effects, has been proposed so far in the literature.

This paper introduces a system-theoretical analysis that allows to clarify the cause, that is inherent to the AFI transformation, of the yaw rate oscillations.As a result,a pole placement controller, based on advanced gain-scheduling techniques [1O], to dampen these dynamics is proposed,as the inner loop of a cascaded control architecture (Fig. 1). This regulator keeps a constant damping ratio independently of vehicle velocity,and allows the outer loop to online select the desired damping ratio and/or the percentage of control effort the damping controller can exploit. As a consequence, the proposed controller can effectively support the design of newly devised trajectory tracking controllers,based on the AFI model,or the application of existing ones,solving the high speed yaw rate oscillation problem.

A simulation case study demonstrates the effectiveness and robustness of the proposal in damping yaw rate oscillations during a critical manoeuvre, like double-lane-change,performed at different velocities.

# II. THE AFI MODEL

The AFI model is represented by the following equations [1]

$$
\begin{array} { l l r } { \displaystyle \dot { \beta } = \left( - \frac { C _ { \alpha } ^ { r } } { m V _ { x } } \right) \beta + \left( \frac { C _ { \alpha } ^ { r } b } { m V _ { x } ^ { 2 } } - 1 \right) r + \left( \frac { 1 } { m V _ { x } } \right) F _ { y } ^ { f } } & \\ { \dot { r } = \left( \frac { b C _ { \alpha } ^ { r } } { J _ { z } } \right) \beta + \left( - \frac { b ^ { 2 } C _ { \alpha } ^ { r } } { J _ { z } V _ { x } } \right) r + \left( \frac { a } { J _ { z } } \right) F _ { y } ^ { f } } & \end{array}
$$

where:

· $\beta$ and $r$ , are vehicle sideslip and yaw rate, respectively;   
： $\dot { F } _ { y } ^ { f }$ , is front tyre lateral force;   
· $V _ { x }$ , is longitudinal vehicle velocity;   
· $C _ { \alpha } ^ { r }$ , is rear tyre cornering stiffness;   
· $m$ and $J _ { z }$ ,are vehicle mass and yaw inertia, respectively;   
· $a$ and $^ b$ , are the distances of the center of gravity from front and rear wheels, respectively.

Under the following assumptions:

· small front tyre steering angle; · constant or slowly varying longitudinal speed $V _ { x }$ ； · linear rear tyre lateral force model, i.e. $F _ { y } ^ { r } \simeq - C _ { \alpha } ^ { r } \alpha ^ { r }$ ， where $\alpha ^ { r }$ is the rear tyre slip angle;

the AFI model is a Linear Parameter-Varying (LPV) dynamical system,whose matrices depend on parameter $V _ { x }$

# A．AN INTERPRETATIONOFYAWRATEOSCILLATIONS

Consider again the AFI model in (1),assuming $V _ { x }$ asa constant or slowly-varying parameter leads to the design of a controller whose control variable is the front tyre lateral force $F _ { y } ^ { f }$ . As this is not a physical input of the vehicle, however, in order to implement such a controller one needs to convert the lateral force into a steering angle. Under the assumptions of small vehicle sideslip and front tyre slip angles,a linear tyre model can be used for the front tyre as well,and the steering angle $\delta$ can be related to the front tyre lateral force $F _ { y } ^ { f }$ using the following relation

$$
\begin{array} { l } { { \delta = \displaystyle \frac { 1 } { C _ { \alpha } ^ { f } } F _ { y } ^ { f } + \beta + \frac { a } { V _ { x } } r = \frac { 1 } { C _ { \alpha } ^ { f } } F _ { y } ^ { f } + \left[ 1 \quad \frac { a } { V _ { x } } \right] \left[ \beta \right] } } \\ { { \mathrm { } } } \\ { { = \tilde { F } _ { y } ^ { f } + { \bf K } _ { A F I } \left[ \beta \right] } } \end{array}
$$

where $C _ { \alpha } ^ { f }$ is the front tyre cornering stifness. Equation (2) reveals that the linear single-track model

$$
\begin{array} { r l } & { \dot { \beta } = - \left( \frac { C _ { \alpha } ^ { f } + C _ { \alpha } ^ { r } } { m V _ { x } } \right) \beta + \left( \frac { - C _ { \alpha } ^ { f } a + C _ { \alpha } ^ { r } b } { m V _ { x } ^ { 2 } } - 1 \right) r + \left( \frac { C _ { \alpha } ^ { f } } { m V _ { x } } \right) \delta } \\ & { \dot { r } = \left( \frac { - C _ { \alpha } ^ { f } a + C _ { \alpha } ^ { r } b } { J _ { z } } \right) \beta - \left( \frac { C _ { \alpha } ^ { f } a ^ { 2 } + C _ { \alpha } ^ { r } b ^ { 2 } } { J _ { z } V _ { x } } \right) r + \left( \frac { C _ { \alpha } ^ { f } a } { J _ { z } } \right) \delta } \end{array}
$$

can be transformed into the AFI model with input $\tilde { F } _ { y } ^ { f }$ by way of a constant state feedback with gain ${ \bf K } _ { A F I }$

The state matrix of the closed-loop system，obtained adding to the single-track model (3) relation (2), is

$$
\mathbf { A } = \left[ \begin{array} { l l } { - \displaystyle \frac { C _ { \alpha } ^ { r } } { m V _ { x } } } & { \displaystyle \frac { C _ { \alpha } ^ { r } b } { m V _ { x } ^ { 2 } } - 1 } \\ { \displaystyle \frac { C _ { \alpha } ^ { r } b } { J _ { z } } } & { - \displaystyle \frac { C _ { \alpha } ^ { r } b ^ { 2 } } { J _ { z } V _ { x } } } \end{array} \right]
$$

whose characteristic polynomial is

$$
\chi \left( \lambda \right) = \lambda ^ { 2 } + \frac { C _ { \alpha } ^ { r } } { V _ { x } } \left( \frac { b ^ { 2 } } { J _ { z } } + \frac { 1 } { m } \right) \lambda + \frac { C _ { \alpha } ^ { r } b } { J _ { z } } 
$$

The closed-loop system is thus characterised by complex conjugate poles if

$$
V _ { x } > \bar { V } _ { x } = \sqrt { \frac { C _ { \alpha } ^ { r } } { 4 } \left( \frac { b ^ { 3 } } { J _ { z } } + \frac { 2 b } { m } + \frac { J _ { z } } { b m ^ { 2 } } \right) }
$$

whose damping ratio is given by

$$
\xi = \frac { 1 } { V _ { x } } \frac { \displaystyle \frac { b ^ { 2 } C _ { \alpha } ^ { r } } { J _ { z } } + \frac { C _ { \alpha } ^ { r } } { m } } { 2 \sqrt { \frac { C _ { \alpha } ^ { r } b } { J _ { z } } } }
$$

Equations (4) and (5) reveal that the closed-loop system is characterised by complex poles for a longitudinal velocity higher than $\hat { V } _ { x }$ , and that damping ratio decreases as longitudinal velocity increases.

In order to show the relevance of this phenomenon,a Sedan car, whose parameters are reported in Table I, has been taken as an example.Fig.2 shows a comparison between pole damping ratio of single-track model (3） and of AFI model (1). It is apparent that,for longitudinal velocities greater than $8 . 2 9 \mathrm { { m } / \mathrm { { s } - \mathrm { { a } } } }$ rather low velocity - damping ratio of the AFI model quickly decreases, being less than half the damping ratio associated to the corresponding single-track model for velocities greater than $2 0 \mathrm { m / s }$ - again a not so high velocity.

# III. A CONTROLLER TO INCREASE YAW DAMPING

The interpretation given in Section II-A reveals that, in order to solve the issue reported in [8],[4],opening the way to exploit the advantages of the AFI model to setup a linear trajectory tracking controller, a further loop to increase the damping ratio of the closed-loop poles is required. Furthermore, in order to keep a constant safety and comfort level, this controller has to ensure the same damping ratio independently of vehicle longitudinal velocity.

![](images/db811dfe23e6e2578030297dcd289fc63b1e0be6a14d531b0a118ee9a710b1cf.jpg)  
Fig. 2: Damping ratio comparison between single-track (blue line) and AFI model (red line) of a Sedan car.

TABLE I: Vehicle parameters   

<table><tr><td colspan="4">Sedan car</td><td colspan="2">Scaled car</td></tr><tr><td>m</td><td>Kg</td><td>1659</td><td>m</td><td>Kg</td><td>1.9</td></tr><tr><td>J</td><td>Kgm²</td><td>2817</td><td>J</td><td>Kgm²</td><td>0.029</td></tr><tr><td>a</td><td>m</td><td>1.22</td><td>a</td><td>m</td><td>0.1368</td></tr><tr><td>b</td><td>m</td><td>1.48</td><td>b</td><td>m</td><td>0.1232</td></tr><tr><td>μ</td><td></td><td>0.7</td><td>μ</td><td></td><td>0.385</td></tr><tr><td>C</td><td>N/rad</td><td>86781</td><td>C</td><td>N/rad</td><td>50.13</td></tr><tr><td>C</td><td>N/rad</td><td>75515</td><td>C</td><td>N/rad</td><td>122.05</td></tr></table>

Finally, it must be noticed that $F _ { y } ^ { f }$ is the only available input of the AFI model,and should be thus shared between the damping and the trajectory tracking controllers.As a consequence, one should guarantee that the desired damping ratio and the desired tracking error can be achieved at the same time,without exceeding the maximum lateral force, or that the achievement of the desired damping ratio is prioritized with respect to the desired tracking error, or viceversa.

Consider as an example,but without any loss of generality, a MPC-based trajectory tracking controller; any other design tool that allows to explicitly introduce an adaptive bound on the control effort can be considered,as well. In order to manage the distribution of the control effort between the two loops,a manual or automatic supervision system - that decides if tracking or comfort should be prioritized, i.e.,the percentage of the maximum available lateral force assigned to the trajectory tracking controller and to the damping controller- is necessary. Furthermore, the damping controller, besides guaranteeing the desired level of damping independently of the value of the longitudinal vehicle velocity, should be able to adaptively change the control effort and the desired damping ratio.

A suitable model-based design tool, that allows to satisfy all those requirements in the case of an LPV system, is the advanced gain-scheduling technique introduce in [10].

# A.CONTROLPROBLEMFORMULATION

To formulate the control problem according to [10], the AFI model has to be first rewritten in LPV form.

Defining the state, input and output vectors as

$$
\mathbf { x } = \left[ \beta \quad r \right] ^ { T } \qquad \quad u = F _ { y } ^ { f } \qquad \mathbf { y } = \mathbf { x }
$$

model (1) can be rewritten in LPV form as

$$
{ \begin{array} { l } { { \dot { \mathbf { x } } } = \mathbf { A } \left( \theta \right) \mathbf { x } + \mathbf { B } \left( \theta \right) u } \\ { \mathbf { y } = \mathbf { C } \left( \theta \right) \mathbf { x } } \end{array} }
$$

where $\theta = V _ { x }$ ，and

$$
\mathbf { A } \left( \theta \right) = \left[ \begin{array} { c c } { - \displaystyle \frac { C _ { \alpha } ^ { r } } { m V _ { x } } } & { \displaystyle \frac { b C _ { \alpha } ^ { r } } { m V _ { x } ^ { 2 } } - 1 } \\ { \displaystyle \frac { b C _ { \alpha } ^ { r } } { J _ { z } } } & { \displaystyle - \frac { b ^ { 2 } C _ { \alpha } ^ { r } } { J _ { z } V _ { x } } } \end{array} \right] \quad \mathbf { B } \left( \theta \right) = \left[ \begin{array} { c c } { 1 } \\ { m V _ { x } } \\ { a } \\ { \displaystyle \frac { \overline { { J _ { z } } } } { J _ { z } } } \end{array} \right] \quad \mathbf { C } \left( \theta \right) = \mathbf { I } _ { 2 }
$$

where $\mathbf { I } _ { 2 }$ is an identity matrix of size 2.

In order to support the design requirements previously mentioned, two performance channels have two be added. The first one is used to introduce an $H _ { \infty }$ constraint, that allows to enforce a lower bound on pole damping, the second one to limit the control effort by way of a generalized $H _ { 2 }$ constraint on tyre lateral force.Moreover,considering that the bounds on damping and control effort can be changed during the execution of a vehicle manoeuvre, two additional gains,whose values are part of the parameter vector,are introduced on the performance channels.

First of all, vector $\pmb \theta$ must be extended as follows

$$
\pmb { \theta } = \left[ V _ { x } \quad \gamma _ { u } \quad \gamma _ { \xi } \right] ^ { T }
$$

and the following performance outputs are introduced

$$
z _ { \xi } = \gamma _ { \xi } x _ { 2 } \qquad z _ { u } = \gamma _ { u } u
$$

The plant model can be now rewritten as

$$
\begin{array} { r l } & { \dot { \mathbf { x } } = \mathbf { A } \left( \pmb { \theta } \right) \mathbf { x } + \mathbf { B } _ { w } \left( \pmb { \theta } \right) w + \mathbf { B } _ { u } \left( \pmb { \theta } \right) u } \\ & { \mathbf { y } = \mathbf { C } \left( \pmb { \theta } \right) \mathbf { x } } \\ & { \mathbf { z } = \mathbf { C } _ { z } \left( \pmb { \theta } \right) \mathbf { x } + \mathbf { D } _ { z u } \left( \pmb { \theta } \right) u } \end{array}
$$

where $\mathbf { z } = \left[ z _ { \xi } \quad z _ { u } \right] ^ { T }$ ， $\mathbf { B } _ { w } \left( \pmb { \theta } \right) = \mathbf { B } _ { u } \left( \pmb { \theta } \right) = \mathbf { B } \left( \pmb { \theta } \right)$ and

$$
\mathbf { C } _ { z } \left( \pmb { \theta } \right) = \left[ \begin{array} { c c } { 0 } & { \gamma _ { \xi } } \\ { 0 } & { 0 } \end{array} \right] \qquad \mathbf { D } _ { z u } \left( \pmb { \theta } \right) = \left[ \begin{array} { c c } { 0 } \\ { \gamma _ { u } } \end{array} \right]
$$

Moreover, to adopt the design approach in [1O],matrices $\mathbf { A } \left( \pmb { \theta } \right)$ and $\mathbf { B } \left( \pmb { \theta } \right)$ are rewritten in an affine form as

$$
\mathbf { A } \left( \pmb { \theta } \right) = \mathbf { A } _ { 0 } + \sum _ { j = 1 } ^ { 4 } \mathbf { A } _ { j } \rho _ { j } \left( \pmb { \theta } \right) \qquad \mathbf { B } \left( \pmb { \theta } \right) = \mathbf { B } _ { 0 } + \sum _ { j = 1 } ^ { 4 } \mathbf { B } _ { j } \rho _ { j } \left( \pmb { \theta } \right)
$$

where

$$
\begin{array} { r l r } { \mathbf { A } _ { 0 } = \left[ \begin{array} { l l } { 0 } & { - 1 } \\ { \displaystyle \frac { b C _ { \sigma } ^ { \prime } } { Z _ { z } } } & { 0 } \end{array} \right] } & { \quad \mathbf { A } _ { 1 } = \left[ \begin{array} { l l } { - \frac { C _ { \sigma } ^ { \prime } } { m } } & { 0 } \\ { \displaystyle \frac { b ^ { 2 } } { m } } & { - \frac { b ^ { 2 } C _ { \sigma } ^ { \prime } } { Z _ { z } } } \end{array} \right] } & \\ { \mathbf { A } _ { 2 } = \left[ \begin{array} { l l } { 0 } & { \displaystyle \frac { b C _ { \sigma } ^ { \prime } } { m } } \\ { 0 } & { 0 } \end{array} \right] } & { \quad \mathbf { A } _ { 3 } = \mathbf { 0 } _ { 2 , 2 } \quad \mathbf { A } _ { 4 } = \mathbf { 0 } _ { 2 , 3 } } \\ { \mathbf { B } _ { 0 } = \left[ \begin{array} { l l } { 0 } \\ { \displaystyle \frac { b ^ { 2 } } { Z _ { z } } } & { \quad \mathbf { B } _ { 1 } = \left[ \frac { 1 } { m } \right] } \\ { \displaystyle \frac { b ^ { 2 } } { Z _ { z } } = \Phi _ { 2 , 1 } } & { \quad \mathbf { B } _ { 3 } = \mathbf { 0 } _ { 2 , 1 } \quad \mathbf { B } _ { 4 } = \mathbf { 0 } _ { 2 , 1 } } \end{array} \right] } & \end{array}
$$

and the nonlinear function $\rho$ is given by

$$
\rho _ { 1 } \left( \pmb { \theta } \right) = \frac { 1 } { V _ { x } } \quad \rho _ { 2 } \left( \pmb { \theta } \right) = \frac { 1 } { V _ { x } ^ { 2 } } \quad \rho _ { 3 } \left( \pmb { \theta } \right) = \gamma _ { u } \quad \rho _ { 4 } \left( \pmb { \theta } \right) = \gamma _ { \xi }
$$

Note also that suitable upper and lower bounds on each parameter $\theta _ { i }$ , and on the corresponding rate of variation $\dot { \theta } _ { i }$ ， can be introduced according to the specific application.

The design problem can be thus formulated as a stabilization problem with $H _ { \infty }$ constraint on $z _ { \xi }$ and generalized $H _ { 2 }$ constraint on $z _ { u }$ ，and solved as an LMI synthesis problem according to [1O]. The result is a dynamic LPV controller, with state-space equations (Fig. 3)

$$
\begin{array} { r } { \dot { \mathbf { x } } _ { c } = \mathbf { A } _ { c } \left( \pmb { \theta } \right) \mathbf { x } _ { c } + \mathbf { B } _ { c } \left( \pmb { \theta } \right) \mathbf { y } } \\ { { \boldsymbol { u } } = \mathbf { C } _ { c } \left( \pmb { \theta } \right) \mathbf { x } _ { c } + \mathbf { D } _ { c } \left( \pmb { \theta } \right) \mathbf { y } } \end{array}
$$

where $\mathbf { X } _ { C }$ is the controller state vector, $\mathbf { A } _ { c } , \mathbf { B } _ { c } , \mathbf { C } _ { c }$ ，and $\mathbf { D } _ { c }$ have the same structure of the plant matrices

$$
\begin{array} { l l } { { { \bf { A } } _ { c } } \left( \pmb { \theta } \right) = { { \bf { A } } _ { c _ { 0 } } } + \displaystyle \sum _ { j = 1 } ^ { 4 } { { { \bf { A } } _ { c _ { j } } } { \rho _ { j } } \left( \pmb { \theta } \right) } } & { { { \bf { B } } _ { c } \left( \pmb { \theta } \right) } = { { \bf { B } } _ { c _ { 0 } } } + \displaystyle \sum _ { j = 1 } ^ { 4 } { { { \bf { B } } _ { c _ { j } } } { \rho _ { j } } \left( \pmb { \theta } \right) } } \\ { { { \bf { C } } _ { c } } \left( \pmb { \theta } \right) = { { \bf { C } } _ { c _ { 0 } } } + \displaystyle \sum _ { j = 1 } ^ { 4 } { { { \bf { C } } _ { c _ { j } } } { \rho _ { j } } \left( \pmb { \theta } \right) } } & { { { \bf { D } } _ { c } \left( \pmb { \theta } \right) } = { { \bf { D } } _ { c _ { 0 } } } + \displaystyle \sum _ { j = 1 } ^ { 4 } { { { \bf { B } } _ { c _ { j } } } { \rho _ { j } } \left( \pmb { \theta } \right) } } \end{array}
$$

where ${ \bf A } _ { c _ { j } } , { \bf B } _ { c _ { j } } , { \bf C } _ { c _ { j } } , { \bf D } _ { c _ { j } }$ for $j = 0 \dots 4$ are the results of the LMI synthesis problem.

![](images/410a6ff78c992245815efc7833163407e6a682ecff877bbd99e4a61ce2339cb9.jpg)  
Fig. 3: Damping controller architecture.

# B.TUNINGREMARKS

Assuming that $V _ { x } > \bar { V } _ { x }$ ,system (1) is characterized by two complex poles,and transfer function $T _ { z _ { \xi } , w } \left( s \right)$ can be written as

$$
T _ { z _ { \xi } , w } \left( s \right) = \gamma _ { \xi } \frac { \displaystyle \frac { a } { J _ { z } } s + C _ { \alpha } ^ { r } \frac { a + b } { m J _ { z } V _ { x } } } { s ^ { 2 } + 2 \xi _ { c } \omega _ { n _ { c } } s + \omega _ { n _ { c } } ^ { 2 } }
$$

where

$$
\omega _ { n _ { c } } = \sqrt { \frac { b C _ { \alpha } ^ { r } } { J _ { z } } } \qquad \xi _ { c } = \frac { C _ { \alpha } ^ { r } } { 2 } \frac { J _ { z } + m b ^ { 2 } } { m J _ { z } V _ { x } } \sqrt { \frac { J _ { z } } { b C _ { \alpha } ^ { r } } }
$$

and, for low damping ratios, its $H _ { \infty }$ norm can be approximated with

$$
\left. T _ { z _ { \xi } , w } \left( s \right) \right. _ { \infty } = \frac { \gamma _ { \xi } } { 2 \xi _ { c } } \sqrt { \left( \frac { a + b } { b m V _ { x } } \right) ^ { 2 } + \frac { a ^ { 2 } } { b C _ { \alpha } ^ { r } J _ { z } } }
$$

Consider_a controller designed in such a way that $\left\| T _ { z _ { \xi } , w } \left( s \right) \right\| _ { \infty } \leq \bar { \gamma } _ { H _ { \infty } }$ in order to guarantee a desired damping ratio $\bar { \xi } _ { c }$ , independently of the vehicle longitudinal velocity,

parameter $\gamma _ { \xi }$ has to be selected according to the following relation

$$
\gamma _ { \xi } \leq \frac { 2 \bar { \gamma } _ { H _ { \infty } } \bar { \xi } _ { c } } { \sqrt { \left( \displaystyle \frac { a + b } { b m V _ { x } } \right) ^ { 2 } + \displaystyle \frac { a ^ { 2 } } { b C _ { \alpha } ^ { r } J _ { z } } } }
$$

# IV. CASE STUDY

The aim of this Section is to show a case study demonstrating the effectiveness of the proposed control technique to act as the inner loop of a cascaded control architecture (Fig.1), increasing the damping of the poles of the AFI model. In this way,the propose technique can support and ease the development of an outer loop based on a high performance linear trajectory tracking controller. On the contrary, showing the performance of the overall control system, including the trajectory tracking controller,is outside the scope of this manuscript,and will be the topic of future works.

# A.VEHICLE SIMULATOR

In order to have an accurate and realistic simulation,able to consider standard driving conditions and driving at the limits of handling, the following nonlinear single-track model has been considered

$$
\begin{array} { r l } & { J _ { z } \dot { r } = a F _ { y } ^ { f } \cos ( \delta ) - b F _ { y } ^ { r } } \\ & { m \dot { V } _ { y } = F _ { y } ^ { f } \cos ( \delta ) + F _ { y } ^ { r } - m r V _ { x } } \\ & { ~ a _ { y } = \dot { V } _ { y } + r V _ { x } } \end{array}
$$

where $V _ { y }$ and $a _ { y }$ are lateral velocity and acceleration, respectively,and lateral tyre forces are described by Fiala model [9]

$$
F _ { y } ^ { * } = \left\{ \begin{array} { l l } { C _ { \alpha } ^ { * } z ^ { * } \left( - 1 + \frac { \left| z ^ { * } \right| } { z _ { s l } ^ { * } } - \frac { { z ^ { * } } ^ { 2 } } { 3 { z _ { s l } ^ { * } } ^ { 2 } } \right) } & { \left| z ^ { * } \right| < z _ { s l } ^ { * } } \\ { - \mu F _ { z } ^ { * } \operatorname { s g n } \left( \alpha ^ { * } \right) } & { \left| z ^ { * } \right| \geq z _ { s l } ^ { * } } \end{array} \right.
$$

where $\mu$ is tyre-ground friction coefficient,

$$
z ^ { * } = \tan \left( \alpha ^ { * } \right) \qquad z _ { s l } ^ { * } = \frac { 3 \mu F _ { z } ^ { * } } { C _ { \alpha } ^ { * } }
$$

(\*\*"’ stands for front or rear tyre, slip angles $\alpha ^ { * }$ are given by

$$
\alpha ^ { f } = \arctan \left( \frac { V _ { y } + a r } { V _ { x } } \right) - \delta \qquad \alpha ^ { r } = \arctan \left( \frac { V _ { y } - b r } { V _ { x } } \right)
$$

and the normal load is distributed between front and rear tyres according to the position of the center of gravity,as follows

$$
F _ { z } ^ { f } = m g \frac { b } { a + b } F _ { z } ^ { r } = m g \frac { a } { a + b }
$$

where $g$ is the gravity acceleration.

Finally,the vehicle Cartesian position $( x _ { \mathrm { G } } , y _ { \mathrm { G } } )$ is described by the following nonlinear dynamic model

$$
\begin{array} { r l } & { \dot { x } _ { \mathrm { G } } = V _ { x } \cos ( \psi ) - V _ { y } \sin ( \psi ) } \\ & { \dot { y } _ { \mathrm { G } } = V _ { x } \sin ( \psi ) + V _ { y } \cos ( \psi ) } \end{array}
$$

where $\psi$ is the vehicle heading.

The vehicle here considered to test the damping controller is a 1:1O scaled model of a RWD car, characterised by the physical parameters reported in Table I. This vehicle,inspired by the ones used by ETH and Georgia Institute of Technology researchers [11],[12],has been already adopted in [13] to validate an autonomous drifting controller. Furthermore, according to the the Buckingham-Pi theorem[14], the scaled vehicle can be put in dynamic similitude with a Sedan car with dimensional scaling factor 4,i.e., a velocity of $1 \mathrm { m / s }$ for the scaled car corresponds to $4 \mathrm { m / s }$ for the Sedan car.

Fig.4 shows how the damping ratio of AFI model changes with respect to the longitudinal velocity for the scaled vehicle.

![](images/c2e4d93dbdc711082e7e4829787bad8ab1b71dfa76204ce507b56b9866c6606b.jpg)  
Fig. 4: Damping ratio of the poles of AFI model.

# B.CONTROLLER DESIGN

In order to design the damping controller introduced in Section III,an LMI optimization problem has been solved using Matlab? Robust Control Toolbox.

According to the definition of $\pmb \theta$ in (6),a three dimensional grid has been considered,where $V _ { x } ~ \in ~ [ 0 . 1 , 1 1 ]$ ， $\gamma _ { u } \in$ [0.01,5], and $\gamma _ { \xi } \in [ 0 . 1 , 2 ]$ ,divided into 20,5,and 5 equally spaced intervals,respectively,and $\dot { V } _ { x } ~ \in ~ [ - 3 . 5 , 3 . 5 ]$ ， $\dot { \gamma } _ { u } ~ \in$ $[ - 0 . 0 1 , 0 . 0 1 ]$ ，and $\dot { \gamma } _ { \xi } \in [ - 0 . 1 , 0 . 1 ]$

Furthermore, the design problem has been solved considering one constant and one parameter-dependent unknown (see[1O] for further details)，settng a threshold for the generalized $H _ { 2 }$ norm equal to 10oo and optimizing the $H _ { \infty }$ norm.

![](images/73e4ec6e6e5cf278236204d5b6b699457690303a40434070c7052249028badf5.jpg)  
Fig. 5: Open loop $F _ { y } ^ { f }$ command and related vehicle trajectory for different vehicle velocities.

![](images/269b861b90b582c68782d7acb0163970d0634de48aafe317820f882ba2dcf212.jpg)  
Fig. 6:Yaw rate for different vehicle velocities.

![](images/6a8359bf0726671295577c1167852676b1df8a2928a329091347ae185b151be8.jpg)  
Fig.7: Control signal for different vehicle velocities.

# C.SIMULATION RESULTS

The first set of simulations aims at showing the effectiveness of the proposed controller in keeping a constant damping ratio of O.7 during a double-lane-change manoeuvre (Fig.5） performed at five different velocities,from 7 to $1 1 \mathrm { m / s }$ ，and keeping a constant $\gamma _ { u } = 1$

All the figures are characterised by the same color code. Colours blue，green,red,cyan,and black correspond to a simulation characterized by a vehicle velocity of 7,8,9,10, and $1 1 \mathrm { m / s }$ ,respectively.

The performance of the proposed controller in damping the oscillations,independently of vehicle velocity,is evident from the comparison between the car yaw rate achieved without (Fig.6a) or with (Fig.6b) damping controller. In particular, one can easily note the variability of the damping factor with velocity when no controller is used,compared to the independence of this parameter when the controller is adopted.Finally, Fig.7 shows the control variable in the five simulations at different velocities,demonstrating that the control effort required by the damping controller is correctly limited by the generalized $H _ { 2 }$ constraint.

![](images/e3c06109c4edf17b91ca5ddb685e3f16eaee3ea928328dd1e319456bf28f6969.jpg)  
Fig.8: Robustness with respect to changes in the center of gravity position, vehicle mass,and tyre parameters.

Considering that the design of the damping controller is based on the vehicle model, a robustness analysis is in order. First of all,note that though the AFI model is based on a tyre-ground linear interaction model, the simulator used to validate the controller uses a realistic Fiala tyre model.

Furthermore, Fig. 8 compares the time history of the yaw rate of three simulations in which the values of the simulator parameters are different with respect to the ones used to design the controller (red lines),to the yaw rate achieved using the nominal parameters (black lines). In particular,a variation of $2 5 \%$ in the position of the center of gravity (Fig. 8a) and in the vehicle mass (Fig.8b),and a variation of $5 0 \%$ in the friction coefficient $\mu$ and of $2 5 \%$ in both cornering stiffnesses (Fig. 8c） have been considered. The three simulations demonstrate that the proposed controller is robust with respect to significant changes in the parameters that are more relevant in determining the vehicle lateral dynamics.

# V. CONCLUSIONS

Though the AFI model represents a promising approach to the design of trajectory tracking controllers for standard driving and driving at the limits of handling,its practical application is severely hampered by the presence of yaw rate oscillations,whose damping decreases as the velocity increases.This paper introduces a system-theoretical analysis that explains the reason of those oscillations,and proposes the adoption of a cascaded control architecture where an inner damping controller, designed using the advanced gain-scheduling technique, is added to the outer trajectory tracking one.Simulation results show the effectiveness of the proposal in terms of performance in damping the oscillations and robustness with respect to parameter variations.

# ACKNOWLEDGMENT

The authors would like to thank former students F.Madona and J. Riesco Velasco for their valuable work on this project.

# REFERENCES

[1]C.E.Beal and J.C.Gerdes,“A method for incorporating nonlinear tire behavior into model predictive control for vehicle stability,”in Dynamic Systems and Control Conference,2010,pp.157-164.   
[2] 一,“Model predictive control for vehicle stabilization at the limits of handling,” Transactions on Control Systems Technology,vol.21, no.4,pp. 1258-1269,2012.   
[3] S.M. Erlien,J. Funke,and J.C.Gerdes,“Incorporating non-linear tire dynamics into a convex approach to shared steering control,”in American Control Conference,2014,pp.3468-3473.   
[4]K.Kritayakirana and J. C. Gerdes,“Using the centre of percussion to design a steering controller for an autonomous race car,”Vehicle System Dynamics,vol.50, no.sup1,pp.33-51,2012.   
[5]J.Funke,M.Brown,S.M.Erlien,and J.C.Gerdes,“Collision avoidanceand stabilization for autonomousvehicles inemergency scenarios,Transactions on Control Systems Technology,vol.25,no.4, pp.1204-1216,2016.   
[6] M.Brown,J.Funke,S.Erlien,and J.C.Gerdes,“Safe driving envelopes for path tracking in autonomous vehicles,” Control Engineering Practice,vol.61,pp.307-316,2017.   
[7] C.Massera Filho and D.F. Wolf,“Dynamic inversion-based control for front wheel drive autonomous ground vehicles near the limits of handling,”in International Conference on Intelligent Transportation Systems,2014,pp.2138-2143.   
[8] S.C. Peters,E.Frazzoli,and K. Iagnemma,“Differential flatness ofa front-steered vehicle with tire force control,”in International Conference on Intellgent Robots and Systems,2011, pp.298-304.   
[9] N. Kapania and J. Gerdes,“Design of a feedback-feedforward steering controller for accurate path tracking and stability at the limits of handling,”Vehicle System Dynamics,vol.53,no.i2,pp.1687-1704, 2015.   
10] P.Apkarian and R.J.Adams,“Advanced gain-scheduling techniques for uncertain systems,” Transactions on Control Systems Technology, vol. 6,no.1, pp.21-32,1998.   
11] A.Liniger,A. Domahidi,and M. Morari,“Optimization-based autonomous racing of 1:43 scale RC cars,”Optimal Control Applications and Methods,vol.36,no.5,pp.628-647,2015.   
12] G.Williams,P.Drews,B.Goldfain,J.M.Rehg,and E.A. Theodorou, “Aggressive driving with model predictive_path integral control,” in InterationalConferenceonRoboticsandAutomation6p. 1433-1440.   
13] L. Bascetta and M. Baur, “An experimentally validated lqr approach to autonomous drifting stabilization”in European Control Conference, 2019, pp.732-737.   
14] S. Brennan and A. Alleyne,“Using a scale testbed: controller design and evaluation,”IEEE Control Syst.Mag.,vol.21,no.3,pp.15-26, 2001.
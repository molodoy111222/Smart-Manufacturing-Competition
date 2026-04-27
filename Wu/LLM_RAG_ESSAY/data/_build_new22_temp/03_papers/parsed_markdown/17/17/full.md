# Gain-Scheduled Robust Recursive Lateral Control for Autonomous Ground Vehicles Subject to Polytopic Uncertainties

Jose Nuno A. D. Bueno ´ 1, Kaio D. T. Rocha1 and Marco H. Terra1

Abstract— This paper addresses the lateral control problem for autonomous ground vehicles. In order to better capture the behavior of lateral dynamics, the model is subject to polytopic uncertainties based on different road and load conditions. These uncertainties can potentially degrade the performance of the system and, as a consequence, endanger passengers, pedestrians and surrounding vehicles. It is crucial, then, that the controller handles these parametric deviations to preserve safety and stability. To this end, a robust recursive control algorithm computes a set of feedback gains that minimizes the trajectory tracking error state. Meanwhile, a gain-scheduling strategy interchanges among these recursive gains at each instant. A numerical simulation is also provided to illustrate the effectiveness of the proposed method.

# I. INTRODUCTION

Autonomous ground vehicles have the potential to significantly improve the safety of passengers, other surrounding vehicles, pedestrians, as well as their own [1]. On top of that, these autonomous systems can optimize traffic and fuel consumption, which are essential factors in logistic operations [2], [3].

One aspect of autonomous navigation is lateral control, which has the role of ensuring that the vehicle follows a desired reference trajectory. Robust control systems are thus fundamental to fulfill the safety requirements even when the vehicle is subject to disturbances and parametric uncertainties. In the last few decades, different control techniques have been investigated and employed in autonomous vehicles to perform lateral control, which is still an ongoing challenge among numerous others in the field. These strategies include adaptive control [4], $H _ { \infty }$ control [5], model predictive control [6], and fuzzy control [7], to cite a few instances. Other valuable discussions can also be found in [8], [9], [10], and [11].

The presence of parametric uncertainties in the lateral model is particularly hard to deal with. In fact, even slight deviations from nominal values might considerably degrade performance and, in extreme cases, drive the system poles onto unstable regions. In this scenario, when polytopic uncertainties are taken into account, gain-scheduled control is particularly convenient [12], [13]. This methodology uses a switching law to select, from a set of available feedback gains, the most adequate one at each instant. Certain conditions should be satisfied in order to ensure closed-loop stability when the system changes from one feedback gain to another. Thus, some gain switching strategies make use of actual system states and Lyapunov functions [14], [15].

In this sense, this paper aims to solve the lateral gainscheduled control problem for autonomous vehicles subject to polytopic uncertainties in the dynamics model. The design is based on the robust recursive regulator presented in [16], originally developed to address norm-bounded parametric uncertainties with a certain structure. The method is built upon the regularized least-squares with uncertainties optimization problem and does not require tuning of any auxiliary parameters during operation, which makes it suitable for online applications. The regulator is also able to maintain stability even when the uncertainty region changes over time. The contribution of this work consists of adapting the robust recursive regulator of [16], enabling it to perform lateral control of an autonomous ground vehicle whose model is subject to polytopic uncertainties. A continuous-time statespace model of the vehicle lateral dynamics is presented and discretized so as to fit the framework of [16]. In order to handle the entire region of uncertainties, the aforementioned robust regulator is applied to subsystems defined by each vertex of the polytope, resulting in multiple state feedback gains. A switching law based on [17] then selects the most adequate gain at each iteration while maintaining asymptotic stability of the vehicle lateral dynamics.

The remainder of the paper is organized as follows. Section II formulates the lateral control problem and discusses the underlying model uncertainties. Section III introduces the robust recursive regulator and the gain-scheduling strategy. In Section IV, numerical results illustrate the application of the proposed method. Finally, Section V concludes the paper.

Notation: Let $\mathbb { R }$ be the set of real numbers, $\mathbb { R } ^ { n }$ the set of $n$ -dimensional vectors with elements in $\mathbb { R }$ , and $\mathbb { R } ^ { \times m }$ the set of $n \times m$ real matrices. The superscript $T$ denotes transposition. $I _ { n }$ is the $n \times n$ identity matrix. Let $P$ be a real symmetric matrix, then $P > 0$ $P \geq 0$ ) means that $P$ is positive (semi)definite. The weighted squared Euclidean norm of $x$ is denoted by $\| x \| _ { P } ^ { 2 } = x ^ { T } P x$ . Whenever convenient, we adopt the notation $\bar { X ^ { T } } P ( \bullet ) = X ^ { T } P X$ .

# II. PROBLEM FORMULATION

This paper deals with the lateral control problem of an autonomous ground vehicle whose model is subject to polytopic uncertainties. Consider the following linear parameter varying (LPV) model of the vehicle lateral dynamics, defined in terms of errors with respect to a reference trajectory [18], [19]:

![](images/abde199eb5a88b4f37c63ddcafaedf6c0120039da2020f9c485d7f7204dc25ff.jpg)  
Fig. 1. Vehicle bicycle model with respect to a reference path.

$$
{ \dot { x } } ( t ) = A ( t ) x ( t ) + B ( t ) u ( t ) ,
$$

where

$$
A ( t ) = \left[ \begin{array} { c c c c } { a _ { 1 1 } } & { a _ { 1 2 } } & { 0 } & { 0 } \\ { a _ { 2 1 } } & { a _ { 2 2 } } & { 0 } & { 0 } \\ { 1 } & { 0 } & { 0 } & { a _ { 3 4 } } \\ { 0 } & { 1 } & { 0 } & { 0 } \end{array} \right] , B ( t ) = \left[ \begin{array} { c c c c } { b _ { 1 1 } } \\ { b _ { 2 1 } } \\ { 0 } \\ { 0 } \end{array} \right] ,
$$

$$
\begin{array} { l } { \displaystyle a _ { 1 1 } = - \frac { 2 } { M v _ { x } } ( C _ { f } ( t ) + C _ { r } ( t ) ) , ~ a _ { 3 4 } = v _ { x } } \\ { \displaystyle a _ { 2 1 } = - \frac { 2 } { I _ { z } ( t ) v _ { x } } ( a C _ { f } ( t ) - b C _ { r } ( t ) ) , ~ b _ { 1 1 } = \frac { 2 C _ { f } ( t ) } { m } , } \\ { \displaystyle a _ { 1 2 } = - v _ { x } - \frac { 2 } { M v _ { x } } ( a C _ { f } ( t ) - b C _ { r } ( t ) ) , ~ b _ { 2 1 } = \frac { 2 a C _ { f } ( t ) } { I _ { z } ( t ) } , } \\ { \displaystyle a _ { 2 2 } = - \frac { 2 } { I _ { z } ( t ) v _ { x } } ( a ^ { 2 } C _ { f } ( t ) + b ^ { 2 } C _ { r } ( t ) ) , } \end{array}
$$

with error state vector $\boldsymbol { x } ( t ) ~ = ~ \left[ e _ { v _ { y } } ~ \boldsymbol { e } _ { r } ~ \boldsymbol { e } _ { y } ~ \boldsymbol { e } _ { \psi } \right] ^ { T }$ , in which $e _ { v _ { y } }$ is the lateral velocity error, $e _ { r }$ the yaw rate error, $e _ { y }$ the lateral displacement, and $e _ { \psi }$ the yaw angle error. The control input is $u ( t ) = \delta ( t ) - \delta _ { \mathrm { r e f } } ( t )$ , where $\delta ( t )$ is the actual vehicle steering angle and $\delta _ { \mathrm { r e f } } ( t )$ is the reference steering angle. The longitudinal velocity of the vehicle is denoted as $v _ { x }$ . Figure 1 depicts the bicycle model of a vehicle and a reference path, showing these variables. Table I further lists the nominal values and descriptions of the remaining parameters in model (1).

Notice that the lateral dynamics model (1) is defined in the continuous-time domain. However, the approach adopted in this paper focuses on discrete-time linear systems. Therefore, model (1) is first discretized via the zero-order hold method, assuming the general form

$$
x _ { i + 1 } = F _ { i } x _ { i } + G _ { i } u _ { i } ,
$$

TABLE I VEHICLE NOMINAL DATA. SOURCE: [20].   

<table><tr><td>Parameter</td><td>Value</td><td>Description</td></tr><tr><td>M</td><td>1724 kg</td><td>vehicle mass</td></tr><tr><td>a</td><td>1.35 m</td><td>distance between front axis and C.G.</td></tr><tr><td>b</td><td>1.15 m</td><td>distance between rear axis and C.G.</td></tr><tr><td>Ux</td><td>16.67 m/s</td><td>vehicle longitudinal velocity</td></tr><tr><td>Iznom</td><td>3400 Nm</td><td>vehicle yaw moment of inertia</td></tr><tr><td>Cfnom</td><td>120000 N/rad</td><td>front cornering stiffness</td></tr><tr><td>Crnom</td><td>175000 N/rad</td><td>rear cornering stiffness</td></tr></table>

for $i = 0 , \ldots , N$ , where $x _ { i } = x ( i T _ { s } )$ , $u _ { i } ~ = ~ u ( i T _ { s } )$ , and so on, in which $T _ { s }$ is the sampling period. This discretized model is considered from this point onward.

In order to have a more representative model, assume that, at each time instant $i$ , the stiffness coefficients may vary according to the road condition (dry/wet) and belong to the intervals

$$
\begin{array} { r } { C _ { f _ { i } } \in [ C _ { f _ { \operatorname* { m i n } } } , C _ { f _ { \operatorname* { m a x } } } ] , } \\ { C _ { r _ { i } } \in [ C _ { r _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m a x } } } ] , } \end{array}
$$

while different loads (number of passengers, luggage, fuel level, etc) impose the yaw moment of inertia to be within

$$
I _ { z _ { i } } \in [ I _ { z _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m a x } } } ] .
$$

Then, $F _ { i } : = F ( C _ { f _ { i } } , C _ { r _ { i } } , I _ { z _ { i } } )$ and $G _ { i } : = G ( C _ { f _ { i } } , C _ { r _ { i } } , I _ { z _ { i } } )$ . With the intervals given in (3)–(4), it is possible to reformulate the LPV system (2) in a polytopic form. Consider the pair $\mathcal { D } _ { i } : = ( F _ { i } , G _ { i } ) \in \mathfrak { D }$ , such that

$$
\begin{array} { c l } { { \displaystyle \mathfrak { D } = \left\{ { \mathcal D } _ { i } \ \Big | F _ { i } = \sum _ { j = 1 } ^ { V } \alpha _ { i , j } F ^ { j } , \ G _ { i } = \sum _ { j = 1 } ^ { V } \alpha _ { i , j } G ^ { j } ; \right. } } \\ { { \displaystyle \left. \alpha _ { i , j } \geq 0 , \ \sum _ { j = 1 } ^ { V } \alpha _ { i , j } = 1 \right\} } . } \end{array}
$$

Furthermore, define $\mathcal { D } ^ { j } : = ( F ^ { j } , G ^ { j } )$ , $j = 1 , \dotsc , V$ as the vertices of the polytope $\mathfrak { D }$ , which are obtained from the eight possible combinations between the limit values of $C _ { f _ { i } } , C _ { r _ { i } }$ , and $I _ { z _ { i } }$ in (3)–(4), as follows:

$$
\begin{array} { r l } & { \mathcal { D } ^ { 1 } = \big ( F ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m i n } } } , J _ { z _ { \operatorname* { m i n } } } ) , G ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m i n } } } ) \big ) , } \\ & { \mathcal { D } ^ { 2 } = \big ( F ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m a x } } } , I _ { z _ { \operatorname* { m i n } } } ) , G ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m a x } } } , I _ { z _ { \operatorname* { m i n } } } ) \big ) , } \\ & { \mathcal { D } ^ { 3 } = \big ( F ( C _ { f _ { \operatorname* { m a x } } } , C _ { r _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m i n } } } ) , G ( C _ { f _ { \operatorname* { m a x } } } , C _ { r _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m i n } } } ) \big ) , } \\ & { \mathcal { D } ^ { 4 } = \big ( F ( C _ { f _ { \operatorname* { m a x } } } , C _ { r _ { \operatorname* { m a x } } } , I _ { z _ { \operatorname* { m i n } } } ) , G ( C _ { f _ { \operatorname* { m a x } } } , C _ { r _ { \operatorname* { m a x } } } , I _ { z _ { \operatorname* { m i n } } } ) \big ) , } \\ & { \mathcal { D } ^ { 5 } = \big ( F ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m a x } } } ) , G ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m i n } } } , I _ { z _ { \operatorname* { m a x } } } ) \big ) , } \\ &  \mathcal { D } ^ { 6 } = \big ( F ( C _ { f _ { \operatorname* { m i n } } } , C _ { r _ { \operatorname* { m a x } } } , I _  z _  \operatorname*  \end{array}
$$

$$
J _ { i } ^ { \mu } \left( x _ { i + 1 } , u _ { i } , \delta F _ { i } , \delta G _ { i } \right) = \left[ \begin{array} { c c } { x _ { i + 1 } } \\ { u _ { i } } \end{array} \right] ^ { T } \left[ \begin{array} { c c } { P _ { i + 1 } } & { 0 } \\ { 0 } & { R _ { i } } \end{array} \right] \left[ \begin{array} { c } { x _ { i + 1 } } \\ { u _ { i } } \end{array} \right] + \left\{ \left[ \begin{array} { c c } { 0 } & { 0 } \\ { I _ { n } } & { - G _ { i } - \delta G _ { i } } \end{array} \right] \left[ \begin{array} { c } { x _ { i + 1 } } \\ { u _ { i } } \end{array} \right] - \left[ \begin{array} { c } { - I _ { n } } \\ { F _ { i } + \delta F _ { i } } \end{array} \right] x _ { i } \right\} ^ { T } \left[ \begin{array} { c } { Q _ { i } } \\ { 0 } \end{array} \right]
$$

Therefore, the polytope $\mathfrak { D }$ can be alternatively represented as

$$
\mathfrak { D } = \left\{ \mathcal { D } _ { i } = \sum _ { j = 1 } ^ { 8 } \alpha _ { i , j } \mathcal { D } ^ { j } , \ \alpha _ { i , j } \ge 0 , \ \sum _ { j = 1 } ^ { 8 } \alpha _ { i , j } = 1 \right\} .
$$

The goal is thus to perform gain-scheduled steering control based on model (2) subject to the polytopic uncertainties defined in (5)–(6).

# III. CONTROL SYSTEM DESIGN

This section presents the Robust Recursive Linear Quadratic Regulator (RLQR, for short) and the gainscheduling policy applied in this work in order to solve the vehicle lateral control problem.

# A. Robust Recursive Linear Quadratic Regulator

In [16], the authors proposed the RLQR for the following discrete-time system subject to parametric uncertainties:

$$
\begin{array} { c } { { x _ { i + 1 } = ( F _ { i } + \delta F _ { i } ) x _ { i } + ( G _ { i } + \delta G _ { i } ) u _ { i } , } } \\ { { { } } } \\ { { x _ { 0 } = \mathrm { c o n s t a n t } , } } \end{array}
$$

for $i ~ = ~ 0 , \ldots , N$ , where $x _ { i } ~ \in ~ \mathbb { R } ^ { n }$ is the state vector, $u _ { i } \in \mathbb { R } ^ { m }$ is the control input, $F _ { i } \in \mathbb { R } ^ { n \times n }$ and $G _ { i } \in \mathbb { R } ^ { n \times m }$ are known nominal parameter matrices, and $\delta F _ { i }$ and $\delta G _ { i }$ represent norm-bounded uncertainties of the form

$$
\left[ \delta F _ { i } \quad \delta G _ { i } \right] = H _ { i } \Delta _ { i } \left[ E _ { F _ { i } } \quad E _ { G _ { i } } \right] ,
$$

in which $H _ { i } \in \mathbb { R } ^ { n \times p }$ , $E _ { F _ { i } } \in \mathbb { R } ^ { l \times n }$ and $E _ { G _ { i } } \in \mathbb { R } ^ { l \times m }$ are known matrices and $\Delta _ { i } \in \mathbb { R } ^ { p \times l }$ is an arbitrary contraction matrix, such that $| | \Delta _ { i } | | \leq 1$ .

The RLQR is then obtained by recursively solving the following one-step min-max optimization problem [16]:

$$
\operatorname* { m i n } _ { x _ { i + 1 } , u _ { i } } \operatorname* { m a x } _ { \delta F _ { i } , \delta G _ { i } } J _ { i } ^ { \mu } ( x _ { i + 1 } , u _ { i } , \delta F _ { i } , \delta G _ { i } ) ,
$$

where $J _ { i } ^ { \mu } ( x _ { i + 1 } , u _ { i } , \delta F _ { i } , \delta G _ { i } )$ is the cost function shown in (10), for $i = N , \ldots , 0$ , in which $\mu > 0$ is a fixed parameter, $P _ { N + 1 } > 0$ is initially given, and $Q _ { i } > 0$ and $R _ { i } > 0$ are given weighting matrices. The next lemma states the solution to problem (9)–(10).

Lemma $3 . 1 ~ ( ~ I I 6 J )$ : For $i \ = \ N , \ldots , 0$ , given a fixed parameter $\mu ~ > ~ 0$ and $P _ { N + 1 } ~ > ~ 0$ , the solution to the optimization problem (9)–(10), as well as the resulting cost are recursively given by

$$
\left[ \begin{array} { c c c } { { x _ { i + 1 } ^ { * } } } & { { } } \\ { { u _ { i } ^ { * } } } \\ { { J _ { i } ^ { \mu } ( x _ { i + 1 } ^ { * } , u _ { i } ^ { * } ) } } \end{array} \right] = \left[ \begin{array} { c c c } { { I _ { n } } } & { { 0 } } & { { 0 } } \\ { { 0 } } & { { I _ { m } } } & { { 0 } } \\ { { 0 } } & { { 0 } } & { { x _ { i } ^ { * T } } } \end{array} \right] \left[ \begin{array} { c c c } { { L _ { i } ^ { \mu } } } \\ { { K _ { i } ^ { \mu } } } \\ { { P _ { i } ^ { \mu } } } \end{array} \right] x _ { i } ^ { * } ,
$$

where $L _ { i } ^ { \mu } , K _ { i } ^ { \mu }$ , and $P _ { i } ^ { \mu }$ are obtained from

$$
\begin{array} { r } { \left[ \begin{array} { c } { L _ { i } ^ { \mu } } \\ {  { L _ { i } ^ { \mu } } } \\ {  { L _ { i } ^ { \mu } } } \\ {  { P ^ { \mu } } } \end{array} \right] = \left[ \begin{array} { c c c c c } { 0 } & { 0 } & { 0 } & { I _ { n } } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { I _ { m } } \\ { 0 } & { - I _ { n } } & {  {  { F _ { i } ^ { T } } } } & { 0 } & { 0 } \end{array} \right] \times \qquad \mathrm { ( I ) } } \\ { \left[ \begin{array} { c } { P _ { i + 1 } ^ { \mu } \mathrm { ) ^ { - 1 } } } & { 0 } & { 0 } & { I _ { n } } & { 0 } \\ { 0 } & { R _ { i } ^ { - 1 } } & { 0 } & { 0 } & { 0 } & { I _ { m } } \\ { 0 } & { 0 } & { Q _ { i } ^ { - 1 } } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & {  {  { \sum _ { i } } } \left( \mu , \dot { \lambda } _ { i } \right) } & {  { \mathscr { T } } - \mathscr { G } _ { i } } \\ { I _ { n } } & { 0 } & { 0 } & {  { \mathscr { T } } ^ { T } } & { 0 } & { 0 } \\ { 0 } & { I _ { m } } & { 0 } & { -  { \mathscr { G } _ { i } ^ { T } } } & { 0 } & { 0 } \end{array} \right] ^ { - 1 } \left[ \begin{array} { c } { 0 } \\ { 0 } \\ { 0 } \\ { - I _ { n } } \\ {  { \mathscr { F } } _ { i } } \\ { 0 } \end{array} \right] , } \end{array}
$$

with

$$
\begin{array} { r l } & { \Sigma _ { i } ( \mu , \hat { \lambda } _ { i } ) = \left[ { \mu ^ { - 1 } } { I _ { n } } - { { \hat { \lambda } _ { i } ^ { - 1 } } } { I _ { i } } { H _ { i } ^ { T } } \qquad 0 \right. } \\ & { \left. \qquad \quad { { \hat { \lambda } _ { i } ^ { - 1 } } } { I _ { l } } \right] , } \\ & { \mathcal { F } _ { i } = \left[ { \mathit { F } _ { i } } \right] , \mathcal { G } _ { i } = \left[ { \mathit { G } _ { i } } \right] , \mathcal { T } = \left[ { \mathit { I } _ { n } } \right] , } \\ & { \hat { \lambda } _ { i } = \beta \mu \left. { H _ { i } ^ { T } } { H _ { i } } \right. , \beta > 1 , H _ { i } = { I _ { n } } . } \end{array}
$$

Proof: See [16].

Remark 3.1: When $\mu \to + \infty$ , we have that $\hat { \lambda } _ { i } \to + \infty$ , such that $\Sigma _ { i } ( \mu , \hat { \lambda } _ { i } ) \to \dot { 0 }$ . In this case, if the inverse of the central matrix block in (12) exists, the solution is optimal. A more in-depth discussion about this matter is presented in [21].

Remark 3.2: Lemma 3.1 gives a control law of the form $u _ { i } = K _ { i } ^ { \mu } x _ { i }$ , which, when placed into (7), yields the closedloop system equation

$$
x _ { i + 1 } = { \mathcal { A } } _ { i } x _ { i } ,
$$

where $\begin{array} { r } { A _ { i } = ( F _ { i } + \delta F _ { i } ) + ( G _ { i } + \delta G _ { i } ) K _ { i } ^ { \mu } . } \end{array}$ .

Remark 3.3: Convergence of the solution presented in (11)–(12) implies that $x _ { i } \to 0$ after $i \leq N$ steps. Furthermore, it can be shown that the sequence $\{ P _ { i } ^ { \mu } \}$ is monotonic increasing and converges to the solution of an algebraic Riccati equation. Therefore, $V ( x _ { i } ) = x _ { i } ^ { T } P _ { i } ^ { \mu } x _ { i }$ is a candidate Lyapunov function [16], [22].

Recall from (6) that the system parametric uncertainties can be modeled as matrices varying within a polytope composed of eight vertices. We can further consider that each of these vertices represents a subsystem to be controlled using the RLQR. Hence, at each time step $i$ , it is necessary to determine a set $\mathcal { K } _ { i } ^ { \mu } = \{ K _ { i } ^ { \mu , 1 } , . . . , K _ { i } ^ { \mu , 8 } \}$ , where $K _ { i } ^ { \mu , j }$ is the control gain obtained for the subsystem defined by vertex $\mathcal { D } ^ { j }$ . The appropriate gain is then selected by means of a switching law $\xi _ { i }$ , to be presented later.

Considering each subsystem defined by vertex $\begin{array} { r l } { { \mathcal { D } } ^ { j } } & { { } = } \end{array}$ $( F ^ { j } , G ^ { j } )$ , as listed in (6), the matrices of model (7)–(8) can

be mapped to

$$
\begin{array} { r l } & { \quad F _ { i } \gets F ( C _ { f _ { \mathrm { n o m } } } , C _ { r _ { \mathrm { n o m } } } , I _ { z _ { \mathrm { n o m } } } ) , } \\ & { \quad G _ { i } \gets G ( C _ { f _ { \mathrm { n o m } } } , C _ { r _ { \mathrm { n o m } } } , I _ { z _ { \mathrm { n o m } } } ) , } \\ & { \quad \quad H _ { i } \gets I _ { n } , ~ \Delta _ { i } \gets \alpha _ { i , j } , } \\ & { \quad E _ { F _ { i } } \gets F ^ { j } - F ( C _ { f _ { \mathrm { n o m } } } , C _ { r _ { \mathrm { n o m } } } , I _ { z _ { \mathrm { n o m } } } ) , } \\ & { \quad E _ { G _ { i } } \gets G ^ { j } - G ( C _ { f _ { \mathrm { n o m } } } , C _ { r _ { \mathrm { n o m } } } , I _ { z _ { \mathrm { n o m } } } ) , } \end{array}
$$

where $\{ C _ { f _ { \mathrm { n o m } } } , C _ { r _ { \mathrm { n o m } } } , I _ { z _ { \mathrm { n o m } } } \}$ are the nominal values of $\{ C _ { f _ { i } } , C _ { r _ { i } } , I _ { z _ { i } } \}$ , shown in Table I. The application of Lemma 3.1 on each subsystem is then straightforward. Moreover, consider $P _ { i } ^ { \mu , j }$ as the matrix $P _ { i } ^ { \mu }$ obtained for the subsystem defined by vertex $\mathcal { D } ^ { j }$ . As stated in Remark 3.3, the resulting matrices $\bar { P _ { i } ^ { \mu , j } } > 0$ compose, for each subsystem, a Lyapunov function of the form

$$
V ^ { j } ( x _ { i } ) = x _ { i } ^ { T } P _ { i } ^ { \mu , j } x _ { i } .
$$

The next section describes the adopted gain-scheduling policy and how it relates to the robust recursive regulator.

# B. Gain-scheduled control

In this paper, the gain-scheduling control problem consists of finding a feedback controller $u _ { i } = K ( \xi _ { i } ) x _ { i }$ to stabilize a system subject to polytopic uncertainties. One way found in the literature to achieve this goal is defining a set of LMIs, one for each vertex, whose solution yields a set $\kappa _ { i }$ of feedback gains. Then, a switching strategy selects the most adequate gain $K ( \xi _ { i } ) \in \mathbb { K } _ { i }$ , according to some defined criteria [14]. On the other hand, this work addresses the problem by exploring the recursiveness of the RLQR and the positiveness of $P _ { i } ^ { \mu }$ from (11).

Consider the set of positive definite matrices $\{ P _ { i } ^ { \mu , 1 } , . . . , P _ { i } ^ { \mu , 8 } \}$ and control gains $\{ K _ { i } ^ { \mu , 1 } , . . . , K _ { i } ^ { \mu , 8 } \}$ obtained via the RLQR for each subsystem defined by $\mathcal { D } ^ { j }$ , for $j = 1 , \dotsc , 8$ , as explained at the end of Section III-A. The gain $K ( \xi _ { i } ) = K _ { i } ^ { \bar { \mu } , \xi _ { i } }$ , selected according to the switching law

$$
\xi _ { i } = \arg \operatorname* { m i n } _ { \substack { j \in \{ 1 , \dots , V \} } } x _ { i } ^ { T } P _ { i } ^ { \mu , j } x _ { i } ,
$$

thus stabilizes the closed-loop system [17]. In fact, the choice of (14) is endorsed by the use of similar switching strategies presented in [15], [23], [24] and references therein.

# IV. NUMERICAL RESULTS AND DISCUSSION

In order to validate the proposed control scheme, the RLQR presented in Lemma 3.1 and the switching law (14) are employed to control a vehicle that should perform a double lane-change maneuver as the one depicted in Fig. 2. Additionally, system performance should be guaranteed despite the changes in uncertain parameters within a polytope.

The definition of the vertices aims to be representative of situations such as different road conditions and loads. The following intervals for (3)–(4) are thus considered to determine the extreme matrices $\{ \mathcal { D } ^ { 1 } , . . . , \mathcal { D } ^ { 8 } \}$ , according to (5)–(6):

![](images/837f4cd807a7fbc141412ecab6b857aa045a40935414d2704f33ecd2297634c5.jpg)  
Fig. 2. Double lane-change reference trajectory.

$$
\begin{array} { l } { C _ { f _ { i } } \in [ 6 0 0 0 0 , 1 2 0 0 0 0 ] \ \mathrm { N / r a d } , } \\ { C _ { r _ { i } } \in [ 8 7 5 0 0 , 1 7 5 0 0 0 ] \ \mathrm { N / r a d } , } \\ { I _ { z _ { i } } \in [ 2 8 9 0 , 3 7 4 0 ] \ \mathrm { N m } . } \end{array}
$$

The parameters employed in Lemma 3.1 to obtain the feedback gains are $\mu = 1 0 ^ { 8 }$ , $P _ { N + 1 } = 5 \cdot 1 0 ^ { 7 } I _ { 4 }$ , $Q _ { i } = I _ { 4 }$ , $R _ { i } = 5 \cdot 1 0 ^ { 7 }$ , and $\beta = 1 . 0 1$ . The gains $K _ { i } ^ { \mu , j }$ computed with Lemma 3.1 for each subsystem defined by $\mathcal { D } ^ { j }$ , $j = 1 , \dots , 8$ , converge to

$$
\begin{array} { r l } { K ^ { \mu , 1 } = [ 0 . 0 4 0 0  } & { - 0 . 0 8 7 5 } \\ { K ^ { \mu , 2 } = [ 0 . 0 2 1 2  } & { - 0 . 0 1 8 3 } \\ { K ^ { \mu , 3 } = [ 0 . 0 4 6 5 } & { - 0 . 1 1 7 9 } \\ { K ^ { \mu , 4 } = [ 0 . 0 0 3 7 } & { - 0 . 0 1 9 7 } & { - 0 . 0 0 0 2 } & { - 0 . 1 1 9 7 ] , } \\ { K ^ { \mu , 5 } = [ 0 . 0 2 4 5 } & { - 0 . 0 5 5 9 } & { - 0 . 0 0 0 1 } & { - 0 . 0 5 7 8 ] , } \\ { K ^ { \mu , 6 } = [ 0 . 0 1 9 4 } & { - 0 . 0 0 6 9 } & { - 0 . 0 0 0 1 } & { - 0 . 0 8 6 6 6 } ] ,  \\ { K ^ { \mu , 7 } = [ 0 . 0 1 5 9 } & { - 0 . 0 8 0 0 } & { - 0 . 0 0 0 1 } & { - 0 . 0 7 6 7 ] , } \\ { K ^ { \mu , 8 } = [ 0 . 0 0 0 7 } & { - 0 . 0 2 2 3 } & { - 0 . 0 0 0 2 } & { - 0 . 1 2 5 5 ] . } \end{array}
$$

The vehicle lateral model (1) with parameters in Table I is discretized via the zero-order hold method with a sampling period $T _ { s } ~ = ~ 0 . 1$ second. In order to better evaluate the performance of the proposed method, a set of 1000 Monte Carlo experiments were performed, each with a time horizon N = 400 (40 seconds runs). In each run, coefficients αi,j were randomly initialized and changed to new random values at $t = 2 0$ seconds. Therefore, $\left\{ \delta F _ { i } , \delta G _ { i } \right\}$ also change during operation.

The initial condition is $x _ { 0 } ~ = ~ \left[ 0 ~ 0 ~ 0 . 6 0 ~ - 0 . 0 9 \right] ^ { T }$ , meaning that the vehicle is initially away from the reference trajectory, which enforces the need for a control action. Figures 3 and 4 show the lateral components of position and velocity tracking errors along with yaw and yaw rate errors, averaged among all experiments. Fig. 5 depicts the reference steering angle required to perform the maneuver, as well as the actual vehicle steering angle. Fig. 6 presents the resulting global trajectory when the vehicle performs the double-lane change with the gain-scheduled RLQR.

In addition, a standard linear quadratic regulator (LQR) was employed for the sake of comparison. The design was carried out based on nominal parameter matrices and the weighting matrices were the same as the ones adopted for the robust case, namely $Q _ { i } = I _ { 4 }$ and $R _ { i } = 5 \cdot 1 0 ^ { 7 }$ . The resulting standard LQR state feedback gain was then

![](images/06baea4d5af7775a5af04017133385bb9aa4f2073707128f5a53883153d43dc1.jpg)  
Fig. 3. Lateral position and velocity errors.

![](images/20f1b14a10baf8e38cc0a70fa4fd1d0694a50f8148578f0a8be9b812331a62db.jpg)  
Fig. 4. Yaw angle and yaw rate errors.

![](images/8dda5445f4e3df9a72928e3076777c9500f2d4facaaf9bcd997f52859ca7a716.jpg)  
Fig. 5. Steering angle.

![](images/404f11fdf09fc9c055ab65f7d6a24b9c8f3c2bd8eba237e34c9eb768a25b8664.jpg)  
Fig. 6. Double-lane change maneuver with the gain-scheduled RLQR.

$$
K _ { \mathrm { s t d } } = \left[ 0 . 2 4 9 2 \quad - 0 . 1 2 7 2 \quad 7 . 0 6 7 2 \quad 2 . 9 9 0 2 \right] .
$$

However, the standard LQR was not able to stabilize the system and the vehicle drifted away from the reference after a few seconds. Fig. 7 shows the maximum spectral radius $r _ { \sigma } ( \mathcal { A } _ { i } )$ of the closed-loop system at each experiment, where $\mathcal { A } _ { i } = ( F _ { i } + \delta F _ { i } ) + ( G _ { i } + \delta G _ { i } ) K _ { \mathrm { s t d } }$ (the spectral radius is the greatest absolute value among the eigenvalues of the closedloop system matrix). Note that there is always at least one unstable eigenvalue $( r _ { \sigma } ( \mathcal { A } _ { i } ) > 1 )$ in each experiment with the standard LQR, while the maximum absolute value among the eigenvalues achieved with the converged gain-scheduled RLQR gains was 0.9968.

![](images/675257787898f06b45a6a44c2461b329aa775f1a4b03b2cb2784a093c46d0edc.jpg)  
Fig. 7. Spectral radii of the closed-loop system with the standard LQR for 1000 experiments with $\alpha _ { i , j }$ chosen randomly.

# V. CONCLUSIONS

This paper adressed the lateral control problem for an autonomous ground vehicle model subject to polytopic uncertainties. The presented approach benefits from the recursiveness of the RLQR and defines a control gain for each vertex of the polytope. Then, a gain-scheduling control strategy based on Lyapunov functions selects the most adequate gain at each iteration. To validate the effectiveness of the presented procedure, the regulator was applied to a vehicle performing a double lane-change maneuver while undergoing different road and load conditions. Results showed that the gain-scheduled RLQR was able to stabilize the system even in the presence of uncertainties, whereas the standard LQR failed to do so. This highlights the importance of taking such uncertainties into consideration when performing vehicle lateral control. Future works intend to concentrate on the mathematical proofs of convergence and closed-loop stability of the proposed method.

# REFERENCES

[1] D. J. Fagnant and K. Kockelman, “Preparing a nation for autonomous vehicles: opportunities, barriers and policy recommendations,” Trans-

portation Research Part A: Policy and Practice, vol. 77, pp. 167 – 181, 2015.   
[2] C. Massera Filho, M. H. Terra, and D. F. Wolf, “Safe optimization of highway traffic with robust model predictive control-based cooperative adaptive cruise control,” IEEE Transactions on Intelligent Transportation Systems, vol. 18, no. 11, pp. 3193–3203, 2017.   
[3] K. A. Q. Caldas and V. Grassi, “Eco-cruise NMPC control for autonomous vehicles,” in 2019 19th International Conference on Advanced Robotics (ICAR), 2019, pp. 356–361.   
[4] X. Ji, X. He, C. Lv, Y. Liu, and J. Wu, “Adaptive-neural-networkbased robust lateral motion control for autonomous vehicle at driving limits,” Control Engineering Practice, vol. 76, pp. 41 – 53, 2018.   
[5] J. Ni, J. Hu, and C. Xiang, “Robust path following control at driving/handling limits of an autonomous electric racecar,” IEEE Transactions on Vehicular Technology, vol. 68, no. 6, pp. 5518–5526, 2019.   
[6] J. Yu, X. Guo, X. Pei, Z. Chen, M. Zhu, and B. Gong, “Robust model predictive control for path tracking of autonomous vehicle,” in WCX SAE World Congress Experience. SAE International, apr 2019.   
[7] H. Xue, Z. Zhang, M. Wu, and P. Chen, “Fuzzy controller for autonomous vehicle based on rough sets,” IEEE Access, vol. 7, pp. 147 350–147 361, 2019.   
[8] F. M. Barbosa, L. B. Marcos, M. M. da Silva, M. H. Terra, and V. Grassi, “Robust path-following control for articulated heavy-duty vehicles,” Control Engineering Practice, vol. 85, pp. 246 – 256, 2019.   
[9] M. Mondek and M. Hromcˇ´ık, “Linear analysis of lateral vehicle dynamics,” in 2017 21st International Conference on Process Control (PC), 2017, pp. 240–246.   
[10] B. Paden, M. Cˇ ap, S. Z. Yong, D. Yershov, and E. Frazzoli, “A ´ survey of motion planning and control techniques for self-driving urban vehicles,” IEEE Transactions on Intelligent Vehicles, vol. 1, no. 1, pp. 33–55, 2016.   
[11] P. Falcone, F. Borrelli, J. Asgari, H. E. Tseng, and D. Hrovat, “Predictive active steering control for autonomous vehicle systems,” IEEE Transactions on Control Systems Technology, vol. 15, no. 3, pp. 566–580, 2007.   
[12] J. Zhang, W. Sun, and Z. Feng, “Vehicle yaw stability control via $\mathcal { H } _ { \infty }$ gain scheduling,” Mechanical Systems and Signal Processing, vol. 106, pp. 62 – 75, 2018.   
[13] A.-T. Nguyen, P. Chevrel, and F. Claveau, “Gain-scheduled static output feedback control for saturated LPV systems with bounded parameter variations,” Automatica, vol. 89, pp. 420 – 424, 2018.   
[14] G. S. Deaecto, J. C. Geromel, and J. Daafouz, “Dynamic output feedback $\mathcal { H } _ { \infty }$ control of switched linear systems,” Automatica, vol. 47, no. 8, pp. 1713 – 1720, 2011.   
[15] G. S. Deaecto and J. C. Geromel, $\mathrm { \Omega } ^ { \ast \mathrm { \omega } } \mathcal { H } _ { \infty }$ state feedback switched control for discrete time-varying polytopic systems,” International Journal of Control, vol. 86, no. 4, pp. 591–598, 2013.   
[16] M. H. Terra, J. P. Cerri, and J. Y. Ishihara, “Optimal robust linear quadratic regulator for systems subject to uncertainties,” IEEE Trans. Autom. Control, vol. 59, no. 9, pp. 2586–2591, Sept. 2014.   
[17] J. C. Geromel and P. Colaneri, “Stability and stabilization of discrete time switched systems,” International Journal of Control, vol. 79, no. 7, pp. 719–728, 2006.   
[18] J. Bosche and A. El Hajjaji, “An output feedback controller design for lateral vehicle dynamic,” IFAC Proceedings Volumes, vol. 41, no. 2, pp. 5670 – 5675, 2008, 17th IFAC World Congress.   
[19] R. Rajamani, Vehicle Dynamics and Control, 2nd ed., ser. Mechanical Engineering Series. Springer US, 2012.   
[20] C. Massera Filho and D. F. Wolf, “Dynamic inversion-based control for front wheel drive autonomous ground vehicles near the limits of handling,” in 17th International IEEE Conference on Intelligent Transportation Systems (ITSC), 2014, pp. 2138–2143.   
[21] C. M. S. Mokhtar S. Bazaraa, Hanif D. Sherali, Nonlinear Programming: Theory and Algorithms, 3rd ed. Wiley-Interscience, 2006.   
[22] I. R. Petersen and C. V. Hollot, “A Riccati equation approach to the stabilization of uncertain linear systems,” Automatica, vol. 22, no. 4, pp. 397 – 411, 1986.   
[23] H. R. Daiha and G. S. Deaecto, $\mathbf { \ddot { \tau } } ^ { 2 } \mathbf { \dot { \tau } } \mathcal { H } _ { 2 }$ static output feedback switching function design based on a time-varying Lyapunov function approach,” International Journal of Control, vol. 0, no. 0, pp. 1–8, 2019.   
[24] J. Li and J. Zhao, $\^ { 6 4 } \mathcal { H } _ { \infty }$ output tracking control for discrete-time switched systems based on switching method,” Circuits, Systems, and Signal Processing, vol. 32, pp. 2487 – 2502, 2013.
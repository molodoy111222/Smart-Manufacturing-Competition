# A Neuro-Fuzzy Model for Online Optimal Tuning of PID Controllers in Industrial System Applications to the Mining Sector

José Pinheiro de Moura , João Viana da Fonseca Neto, and Patrícia Helena Moraes Rêgo

Abstract—This paper develops a model for optimal and online tuning of PID controllers and evaluates its performance. The proposed model is based on computational intelligence approaches and can be used in industrial plant operating processes. The proposed tuning model is called PID-neuro-fuzzy model, a formulation based on a structured artificial neural network and fuzzy rules. The neural network is used to perform an optimal adjustment of PID controller gains to ensure the operating point of the system required to reduce the time of accommodation and the steady-state error. A fuzzy system is incorporated into a real-time gain-scheduling scheme to compensate for the possible variations in plant parameters. The performance of the proposed model is evaluated based on its ability to deal with uncertainties and disturbances in the process. The efficiency of the model is investigated through computational simulations in five plants of two industrial processes in the mining sector: 1) solid bulk unloading processes by car dumper and 2) solid bulk resumption process by bucket wheel reclaimers. In conclusion, the main advantage of the proposed model is its adaptability in relation to variations in plant parameters during the operational process.

Index Terms—Artificial neural network (NN), computational intelligence (CI), fuzzy system, online tuning, proportional, derivative and integral (PID) controllers, steady-state error.

# I. INTRODUCTION

P ROPORTIONAL, derivative, and integral (PID) controllersare commonly used to control industrial systems owing to their simple structure, robust nature, and easy implementation [1], [2]. Furthermore, they have several important functions such as the ability to reduce steady-state error through integral action and the possibility of being anticipatory through derivative action [3]. This latter action is also helps improve transient performance and stability.

A good controller should also have parameters that will adapt themselves automatically to the actual process dynamics [24], [25]. According to [26], PID controllers can be divided into two main categories—fixed-gain controllers and adaptive controllers. Fixed-gain controllers are simple, but might not always control systems with variant parameters efficiently, which may require frequent online retuning. The Ziegler–Nichols tuning method is the most popular example of this category [23]. In contrast, adaptive controllers have their parameters continuously adjusted to accommodate changes in the plant parameters.

Recently, fuzzy adaptive control and neural network (NN) control have received considerable attention. A few important results have been achieved in [10] and [11], and adaptive backstepping control designs have been extensively investigated for the nonlinearity property. In [12]–[15], the authors proposed adaptive methods of backstepping control design for nonlinear multiple input multiple output (MIMO) systems [17]. In [18], the authors present a method for gain tuning of fuzzy PID controllers for real-time implementation, where the plant’s dynamics are locally approximated by a linear model and the parameters are recursively updated. PID-neuro-fuzzy model, compared to the models presented in the papers above, besides the advantages presented by their respective authors, such as speed in achieving the objectives of controls and maintaining the trajectories reached within the specifications of the projects and robustness, also has the advantage of being optimal in achieving the control goal by following the specified parameters imposed by the designer—of being adaptive in the sense of online self-tuning through fuzzy rules in addition to being robust with respect to resistance to brute perturbations suffered in its parameters recovering the parameters.

Methods related to that proposed herein can be verified from papers of conference proceedings and journals. It is observed that journal papers primarily focus on the development of methods and the conference proceeding papers present their applications in various sectors of contemporary society, highlighting their relevance in the context of research and development (R&D). The applications of these methods were emphasized as it is understood that each plant is characterized by its modus operandi. In this way, expert knowledge can be represented or modeled by fuzzy algorithms.

For the purpose of providing context to our research, we present and describe the content of papers cited in the previous paragraph. The present paper aims to develop a model for the optimal tuning of the PID controller using a structured artificial NN (S-ANN) and fuzzy rules in the online adjustment of the gains in terms of variations in plant parameters. This model is called

PID-neuro-fuzzy, and is applied to five plants of the following two industrial processes of the mining sector: 1) discharge processes of bulk solids by car dumper (CD) and 2) resumption process of bulk solids by bucket well reclaimer (BWR). Plants in the mining industry are very complex, and the use of highperformance controllers is not common. The PID-neuro-fuzzy model is an innovative proposal for these applications and provides solutions to problems that consider different realistic aspects, such as the ability to follow the reference input, disturbance rejection, parametric uncertainties, and adaptability.

The application of the PID-neuro-fuzzy model in industrial processes in the mining sector is motivated by the fact that these processes are automated and implemented in programmable logic controllers (PLCs), which already incorporate a PID controller programming module and fuzzy programming in their structure [40]. In addition, S-ANN exhibits high performance and relatively low computational cost. Thus, the implementation of the proposed model in real plants is feasible. Such an adjustment model is based on the actual plant data collected during the operational process by a plant information management system (PIMS) [39]. PIMS is a software in which the sensors are registered to the records of events that occur in real time [44].

The performance evaluation and validity of the PID-neurofuzzy model are demonstrated in this paper through extensive computational simulations. The simulated results show that the computational intelligence (CI) methods provide better performance in terms of optimality, steady-state error stability, disturbance rejection, and adaptability in the evaluated plants when compared to conventional tuning methods, such as PID controllers tuned by the second Ziegler–Nichols method and the PID-fuzzy controller proposed by Zhao and Tomizuka in “Fuzzy gain scheduling of PID controllers” [26].

The contribution of the present paper involves the development of algorithms for the optimal and online tuning of PID controllers by combining CI (S-ANN and fuzzy logic) techniques and the assemblage of the propagation matrix. This matrix is obtained from the internal product operation between the controller gain vector and the numerator coefficients of the transfer function of the plants under study, enabling the efficient control of industrial dynamic systems while requiring low computational cost. Furthermore, in this context, it contributes to the control strategy and to the solution of the problem via the S-ANN algorithm.

In addition, this paper is relevant in the context of application, because the proposed model will innovate industrial processes of high operational complexity, such as mining processes.

The rest of this paper is organized as follows. In Section II, the plants of the operational processes are described. In Section III, a mathematical formulation of the PID-neuro-fuzzy model is presented. Section IV describes the design of the evaluated controller models. In Section V, the experimental results that evaluate the performance of the proposed model are shown, and finally, Section V concludes this paper.

# II. DESCRIPTION OF THE PLANTS

It was necessary to estimate the plant models by using the reference data of the electrical current intensity (I) of the drive motors of the CD feeders and bucket wheels (BW) of the BWR, and relate them with the load flows measured by the scales. Thus, the estimated models were generated [44]. The state-space models were designed based on real data of the plants, using the subspace method (least-squares) and the search algorithm Numerical algorithms for Subspace State Space System Identification (N4SID) [42], [43]. From these models, the transfer functions of the plants were obtained. CD and BWR are briefly described below.

![](images/4721fdbb1e6bbb80c26a6f3c6db785dd91018269861a03a886f6c9329f0249ec.jpg)  
Fig. 1. Car dumper.

![](images/11f701a0b533c78d80cece4cdf7eced6e880ca0709f79beab74261b5bb3e98b0.jpg)  
Fig. 2. Block diagram of the CD operational process.

# A. Operational Process of CDs

This process is carried out by CD, which are equipment used for wagon downloading of solid bulk. They are rotators turning around their own axis up to $1 8 0 ^ { \circ }$ , discharging one or two wagons with 110 tons each at every rotation movement [40]. The wagons have mobile couplings at the end points, allowing their rotating movement during discharge, their decoupling not being necessary, as shown in Fig. 1.

The process of wagon discharge occurs in two simultaneous events. Event 1 corresponds to the variation in the electric current intensity of the drive motors of the feeders. Event 2 corresponds to the feeders’ rotation speed, that is, varying the electric current intensity of the drive motors of the feeders interferes with their rotation speed variation and vice-versa. A block diagram of the two process events is illustrated in Fig. 2.

# B. Operational Process of Reclaimers

The ore resumption process consists of taking up the stored material in stacks and transporting it through conveyor belts for shipment. The BWRs have a nominal capacity of $8 0 0 0 ~ \mathrm { { t / h } }$ , and the operational routes, which are composed of BWRs, conveyor belts (CTs), and ship loaders (SL), have a nominal capacity of transporting up to $1 6 0 0 0 ~ \mathrm { { t / h } }$ . Thus, two BWRs can perform simultaneous resumption for a $1 6 0 0 0 ~ \mathrm { { t / h } }$ route or a BWR can perform the resumption for a route of $8 0 0 0 ~ \mathrm { { t / h } }$ [44]. As shown in Fig. 3, a BWR to the left and the wheel of buckets to the right are highlighted, which are devices that attack the stack to perform the ore resumption.

![](images/ff43844faea64e64ab612ed19cdfefabc7557c5ab9e7443d4d8732d491185e51.jpg)  
Fig. 3. Bucket wheel reclaimer.

![](images/8899c9f674362ef48bec0120a621fa3f85be9f083c8e6029d57be449a12d7863.jpg)  
Fig. 4. Block diagram of the ore resumption process.

The three main events that occur during a plant’s operational process are presented in the block diagram of Fig. 4. The translation step is the first event to occur, followed by the events of BWR lance rotation and BW rotation. The events of the BW rotation speed and translation step size are not controlled, and the only controlled event is the speed of BWR lance rotation in the desired flow search. The event of the translational step varies from 0 to $1 \textrm { m }$ and occurs isolated from other events, that is, at the beginning of each stage. A layer to be retaken requires several translation steps, which are the stages. These occur first, and after each stage, the events of BW rotation and lance rotation occur simultaneously.

# C. Models of the Plants

The plant models are conceived through real data collected during their operational process by the PIMS, where the input signal of the plants is the electric current intensity of the motors of the feeder drives for the plants of the operational process of VV and the electric current intensity of the drive motor of the bucket wheel for the plants of the RP operational process [40], [44]. The plants are represented in mathematical models through their transfer functions and are divided into two groups.

![](images/6be4e21ebdeecaa671d23f62d77af44fd858a234776d461cd4111aadf62fe71f.jpg)  
Fig. 5. Block diagram of Plant-I.

![](images/f598275d342a1b2b72a8803854e32e524671a39a97070acc6ca5c9be3ca5c0e8.jpg)  
Fig. 6. Block diagram of Plant-II.

1) Group 1—Made up of primary plants, which include:

a) wagon discharge operational process by one dumper with one feeder;   
b) ore resumption process by one BWR;   
c) wagon discharge operational process by one dumper with two feeders.

2) Group 2—Made up of the secondary plants, which are formed by combinations of the primary plants, which include

a) wagon discharge simultaneous operational process by one dumper with one feeder with the solid bulk resumption operational process per BWR;   
b) solid bulk resumption simultaneous operational process by two BWRs.

# D. Plants

Plant I refers to the wagon discharge process of dumpers with a 4000-t/h capacity having only one feeder, as illustrated by the block diagram of Fig. 5. Here, $G ^ { P _ { I } } ( s )$ is the transfer function of one CD with one feeder, which is given by

$$
G ^ { P _ { I } } ( s ) = G _ { 1 } ^ { C D } ( s ) .
$$

Plant II refers to the operational process of a bulk BWR with a 8000-t/h capacity, as illustrated by the block diagram of Fig. 6. Here, $G ^ { P _ { I I } } ( s )$ is the transfer function of one BWR, which is given by

$$
G ^ { P _ { I I } } ( s ) = G ^ { \mathrm { B W R } } ( s ) .
$$

Plant III refers to the wagon discharge process by one car dump with $8 0 0 0 ~ \mathrm { { t / h } }$ capacity, having two feeders, as illustrated by the block diagram of Fig. 7. Plant III is of fourth order and its transfer function is obtained from the transfer functions of each feeder, associated in parallel

$$
G ^ { P _ { I I I } } \left( s \right) = G _ { 1 } ^ { C D } \left( s \right) + G _ { 2 } ^ { C D } \left( s \right)
$$

![](images/18f9d1055ac472a664009bcdfa8281e63ebf2b9069ffdad6526be13b8b6b1cc6.jpg)  
Fig. 7. Block diagram of Plant-III.

![](images/2736a77fe560e019e7dd55cca6e27a29ef621116093f969213645dd5b84feba4.jpg)  
Fig. 8. Block diagram of Plant-IV.

![](images/9a029677bf9c11572e1bc690cd8718ca210ec8d646422b9a183512ad5f3eab09.jpg)  
Fig. 9. Block diagram of Plant-V.

where $G _ { 1 } ^ { C D }$ is the transfer function of feeder 1 and $G _ { 2 } ^ { C D }$ is the 1transfer function of the feeder 2.

Plant IV refers to the wagon discharge process by one dumper with a 4000-t/h capacity simultaneously with the operational process of an ore BWR with a capacity of $8 0 0 0 \mathrm { { t / h } }$ , as illustrated by the block diagram of Fig. 8. This is a fifth-order plant and its transfer function is obtained from those of Plants I and II, associated in parallel

$$
G ^ { P _ { I V } } \left( s \right) = G ^ { P _ { I } } \left( s \right) + G ^ { P _ { I I } } \left( s \right) .
$$

Plant $\mathrm { v }$ refers to the ore BWR process by two simultaneous BWRs with a capacity of $8 0 0 0 ~ \mathrm { { t / h } }$ each, as illustrated by the block diagram of Fig. 9. The transfer function of Plant $\mathrm { v }$ i s given by

$$
G ^ { P _ { V } } \left( s \right) = G ^ { P _ { I I } } \left( s \right) + G ^ { P _ { I I } } \left( s \right) .
$$

III. FORMULATION OF THE FUZZY-NEURO PID MODEL

The control tuning problem of PID controller formulation and neural, fuzzy, and neuro-fuzzy model developments are presented in this section.

# A. PID Control Tuning Problem Formulation

The formulation of the tuning problem is established from the system of equations that represents the actions of the PID controller in the plant dynamics, from the viewpoint that the internal product of the gains and coefficients of the characteristic polynomial is the mechanism for adjusting the gains.

Let an $n$ -order model with $m$ zeros be given by

$$
G _ { p } \left( s \right) = \frac { N _ { p } ( s ) } { D _ { p } ( s ) } = \frac { b _ { 0 } s ^ { m } + b _ { 1 } s ^ { m - 1 } + \cdot \cdot \cdot + b _ { m - 1 } s + b _ { m } } { s ^ { n } + a _ { 1 } s ^ { n - 1 } + \cdot \cdot \cdot + a _ { n - 1 } s + a _ { n } } .
$$

The three-term PID controller associated with the transfer function of (6) is given by

$$
G _ { c } \left( s \right) = \frac { N _ { c } ( s ) } { D _ { c } ( s ) } = \frac { K _ { D } s ^ { 2 } + K _ { P } s + K _ { I } } { s } .
$$

The polynomial of zeros of the closed-loop control system has order $m + m ^ { \mathrm { p i d } }$ , where $m$ is the polynomial order of the plant zeros and $m ^ { \mathrm { p i d } }$ is the order of the PID controller $m ^ { \mathrm { p i d } }$ , with $m ^ { \mathrm { p i d } } = 0 , 1 , 2$ . If $m ^ { \mathrm { p i d } } = 0$ , one has only the gain $K _ { P }$ , if $m ^ { \mathrm { p i d } } = 1$ , one has the gains $K _ { I }$ and $K _ { P }$ , and if $m ^ { \mathrm { p i d } } = 2$ , one has three gains [44]. From (6) and (7), the polynomial of zeros of the closed-loop control system for the PID controller is given by

$$
N ^ { C L } ( s ) = \sum _ { j = 0 } ^ { m + m ^ { \mathrm { p i d } } } ( b _ { j } K _ { D } + b _ { j - 1 } K _ { P } + b _ { j - 2 } K _ { I } ) s ^ { m + m ^ { \mathrm { p i d } } - j } .
$$

Similarly from (8), one obtains the closed-loop denominator polynomial, which is given by

$$
D ^ { C L } \left( s \right) = s ^ { n + n _ { D - p i d } } + \sum _ { i = 0 } ^ { n + n _ { D - p i d } - 1 } ( b _ { i } K _ { D } + b _ { i - 1 } K _ { P }
$$

where $n _ { D - \mathrm { p i d } } = 0$ or 1. When $n _ { D - \mathrm { p i d } } = 0$ , the PID controller structure has the terms derivative and proportional. When $n _ { D - \mathrm { p i d } } = 1$ , the structure of the PID controller has an integrator term that increases the order of the system by one, starting with the following three terms—proportional, derivative, and integrative.

The equationing of the problem is given in the form of an internal product that weighs the coefficients of the polynomial of zeros in the closed-loop and additive to the dynamics of the closed-loop transfer function.

From (9), an equation system that has the vector $K ^ { \mathrm { p i d } }$ as unknown and $a _ { i } ^ { s }$ as the design specification, $i = 1$ , 2, . . . , $n + 1$ is assembled. In the matrix form, such an equation system is represented by

$$
a _ { i } + \left. { K ^ { \mathrm { p i d } } , \bar { b } _ { i } } \right. = a _ { i } ^ { s }
$$

where

$$
K ^ { \mathrm { p i d } } = \left[ K _ { D } ~ K _ { P } ~ K _ { I } \right] ^ { T }
$$

and

$$
\bar { b } _ { i } = \left[ \begin{array} { c } { { b _ { i } } } \\ { { b _ { i - 1 } } } \\ { { b _ { i - 2 } } } \end{array} \right] .
$$

In a compact form, this equation system can be written as

$$
\bar { B } K ^ { \mathrm { p i d } } = \bar { a }
$$

where $\begin{array} { r } { \bar { B } = \left[ \begin{array} { l l l l } { b _ { 0 } } & { 0 } & { 0 } \\ { b _ { 1 } } & { b _ { 0 } } & { 0 } \\ { b _ { 2 } } & { b _ { 1 } } & { b _ { 0 } } \\ { b _ { 3 } } & { b _ { 2 } } & { b _ { 1 } } \\ { . . . } & { . . . } & { . . . } \\ { b _ { m } } & { b _ { m - 1 } } & { b _ { m - 2 } } \\ { 0 } & { b _ { m } } & { b _ { m - 1 } } \\ { 0 } & { 0 } & { b _ { m } } \end{array} \right] } \end{array}$

$\bar { a } = [ ^ { a _ { 1 } ^ { e } a _ { 2 } ^ { e } \cdot \cdot \cdot a _ { i } ^ { e } \cdot \cdot \cdot a _ { n } ^ { e } a _ { n + 1 } ^ { e } } ] ^ { T }$ , with $a _ { i } ^ { e } = a _ { i } ^ { s } - a _ { i }$

# B. PID-Neuro Model

S-ANN is formulated to act directly on the adjustments of the coefficient $a _ { i }$ and indirectly on the coefficient $b _ { i }$ of the transfer function $G _ { p } \left( s \right)$ of the plant, determining the gain parameters $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ (proportional, integral, and derivative, respectively).

![](images/9226dabce3ad3359216939042918d91bdb0cbd94b7dd48c73ddea6d9b10de59c.jpg)  
Fig. 10. Structured artificial NN topology.

The structured NN is developed from (10) in order to determine the gain vector $K ^ { \mathrm { p i d } }$ that meets the design specifications. Equation (10) indicates that the procedure includes calculating the elements of the vector $K ^ { \mathrm { p i d } }$ that must meet the new parameters $a _ { i } ^ { s }$ of the observator transfer function.

Solving the equation system, where the number of equations is greater than the number of unknowns $( n > m$ ), through the least-squares method, one has

Replacing the gradient of (17) with that of (18), one obtains a training rule equation that governs the computation of the gain vector $K ^ { \mathrm { p i d } }$ for the new parameters $\bar { a }$ of the characteristic polynomial

$$
\frac { d K ^ { \mathrm { p i d } } } { d t } = - \mu \left( \mathbb { A } K ^ { \mathrm { p i d } } - \mathbb { B } \bar { a } \right)
$$

where $\mathbb { A } = \hat { B } ^ { T } \hat { B } \hat { B } ^ { T } \hat { B }$ and $\mathbb { B } = \bar { B } ^ { T } \bar { B } \bar { B } ^ { T }$ .

The training algorithm of (19) determines the parameters $a$ of the closed-loop transfer function, ensuring that the gains $K ^ { \mathrm { p i d } }$ are optimal. The topology of S-ANN is illustrated in Fig. 10, where the S-ANN inputs are the components of the error vector $\bar { a }$ and S-ANN outputs are those of the gain vector $K ^ { \mathrm { p i d } }$ associated with (13).

The strategies for tuning the gains of the PID controller by an S-ANN are implemented such that the training algorithm of the S-ANN determines the gains of the PID controller for changes in the dynamic behavior of the plant. The gradient error of (18) is calculated as follows:

$$
\operatorname* { m i n } _ { 0 < K ^ { \mathrm { p i d } } < \infty } \left\| e \left( K ^ { \mathrm { p i d } } \right) \right\| _ { 2 } ^ { 2 }
$$

where $e \left( K ^ { \mathrm { p i d } } \right)$ is an error function given by

$$
e \left( { K } ^ { \mathrm { p i d } } \right) = \bar { B } ^ { T } \bar { B } K ^ { \mathrm { p i d } } - \bar { B } ^ { T } \bar { a } .
$$

To minimize the error of the optimization structure given by (14), the error cost function is assembled from the Euclidean norm of (15), given by

$$
\mathcal { E } ( K ^ { \mathrm { p i d } } ) = \frac { 1 } { 2 } \left. \bar { B } ^ { T } \bar { B } K ^ { \mathrm { p i d } } - \bar { B } ^ { T } \bar { a } \right. _ { 2 } ^ { 2 } .
$$

Inspired by the steepest descent method, the solution of this problem, which is given by the S-ANN training rule [45], is given by

$$
\frac { d K ^ { \mathrm { p i d } } } { d t } = - \mu \nabla \mathcal { E } \left( K ^ { \mathrm { p i d } } \right) .
$$

The gradient $\nabla \mathcal { E } \left( K ^ { \mathrm { p i d } } \right)$ of (17), which is obtained from the derivatives of (16), is given by

$$
\nabla \mathcal { E } \left( K ^ { \mathrm { p i d } } \right) = \bar { B } ^ { T } \bar { B } \left( \bar { B } ^ { T } \bar { B } K ^ { \mathrm { p i d } } - \bar { B } ^ { T } \bar { a } \right) .
$$

$$
\varepsilon ( { \cal K } ^ { \mathrm { p i d } } ) = \bar { B } ^ { T } \bar { B } { \cal K } ^ { \mathrm { p i d } } - \bar { B } ^ { T } \bar { b } _ { i } .
$$

The control system algorithm related to Fig. 10 is divided into six modules for better understanding, as presented in the $\mathrm { P I D } _ { S - \mathrm { A N N } }$ algorithm.

# C. PID-Fuzzy Model

Classical fuzzy inference methods may not work to their full potential because the given knowledge base may not cover the entire domain of the problem, as the requirements of fuzzy systems may change over time [27], [46]. In this paper, the parameters of the gain vector $K ^ { \mathrm { p i d } }$ are scheduled by fuzzy rules during the operational process according to the plant parametric variations so as to guarantee that the stability of the control system is maintained independent of the changes in its requirements [47], [48].

The PID-fuzzy controller model presented here was proposed by Zhao and Tomizuka [26]. This model was customized to the operational processes of the evaluated plants. The PID-fuzzy control design uses a fuzzy rule-based system for tuning the PID controller by scheduling the gains online. The fuzzy system assumes the values $K _ { P }$ , $K _ { D }$ , and $K _ { I }$ determined by S-ANN, and the PID-fuzzy controller inputs are the error $e ( t )$ and its derivative $\dot { e } ( t )$ and the outputs are $K _ { P } ^ { \prime }$ , $K _ { D } ^ { \prime }$ , and $K _ { I } ^ { \prime }$ , where $K _ { P } ^ { \prime }$ and $K _ { D } ^ { \prime }$ are the normalized gains in the range of 0–1 determined through a linear transformation, and $\alpha$ is a parameter used to calculate the gain $K _ { I } ^ { \prime }$ . For convenience, $K _ { P }$ and $K _ { D }$ are normalized into the range between zero and one by the following linear transformation.

21End -Iterative Process   

<table><tr><td rowspan=1 colspan=2>PIDS-ANN ALGORITHM11-Module O - Setup (Initial Conditions)2Learning Rate-η←3&gt; Parameters of the Transfer Function-[bi,ai]←[]</td></tr><tr><td rowspan=1 colspan=2>4 Iterative Process5 fori←0:N6      do</td></tr><tr><td rowspan=1 colspan=1>7</td><td rowspan=3 colspan=1>-Module 1 - Sensors&gt;a)readings-u and y[y,x]←readxy(x,y,pxy)</td></tr><tr><td rowspan=1 colspan=1>8</td></tr><tr><td rowspan=1 colspan=1>9</td></tr><tr><td rowspan=1 colspan=1>10</td><td rowspan=2 colspan=1>- Module 2-RLS Estimator of Plant Parametersb(i)← num3p(1,i)a(i)← den3p(i,i);</td></tr><tr><td rowspan=2 colspan=1>111213</td></tr><tr><td rowspan=1 colspan=1>13</td><td rowspan=2 colspan=1>- Module 3 - Design Specifications[V,Vwn]←[par1,...,par3]</td></tr><tr><td rowspan=1 colspan=1>14</td></tr><tr><td rowspan=1 colspan=1>15</td><td rowspan=2 colspan=1>- Module 4-Coefficient Comparator[△(ab)]←[(ai,bi),(a,bi),parab]</td></tr><tr><td rowspan=1 colspan=1>16</td></tr><tr><td rowspan=1 colspan=1>1718</td><td rowspan=1 colspan=1>√- Module 5- Adaptive and Optimal Tuning[KPid]←fANN(Kp,K1,KD,△(ab))</td></tr><tr><td rowspan=1 colspan=1>19</td><td rowspan=2 colspan=1>- Module 6 -Gain Transfer Scheme KPID[PIDcont]←Kpid</td></tr><tr><td rowspan=1 colspan=1>20</td></tr><tr><td rowspan=1 colspan=1>21</td><td></td></tr></table>

The fuzzy sets $C _ { i }$ and $D _ { i }$ may be either big or small, and are characterized by the membership functions, where the grade of the membership functions $\mu$ and the variable $x$ is $K _ { P } ^ { \prime }$ or $K _ { D } ^ { \prime }$ and they have the relation $\begin{array} { r } { \mu _ { \operatorname { S M A L L } } ( x ) = - \frac { 1 } { 4 } \ln x } \end{array}$ or $x _ { \mathrm { S M A L L } } ( \mu ) =$ $e ^ { - 4 \mu }$ for small and $\begin{array} { r } { \mu _ { \mathrm { B I G } } ( x ) = - \frac { 1 } { 4 } \ln ( 1 - x ) } \end{array}$ or $x _ { \mathrm { B I G } } ( \mu ) = 1 -$ $e ^ { - 4 \mu }$ for big.

That is, the PID controller should have a small proportional gain, a large derivative gain, and a small integral gain. Thus, the following fuzzy rule is taken:

if $e ( k )$ is ZO and $\Delta e ( k )$ is NB; then, $K _ { P } ^ { \prime }$ is small, $K _ { D } ^ { \prime }$ is big, and $\alpha = 5$ .

The truth value of the $i$ th rule $\mu _ { i }$ is obtained by the product of the MF values in the antecedent part of the rule

$$
\mu _ { i } = \mu _ { A _ { i } } [ e ( k ) ] \cdot \mu _ { B _ { i } } [ \Delta e ( k ) ]
$$

where $\mu _ { A _ { i } }$ is the MF value of the fuzzy set $A _ { i }$ , given a value of $e ( k )$ , and $\mu _ { B _ { i } }$ is the MF value of the fuzzy set $B _ { i }$ , given a value of $\Delta e ( k )$ .

By using the membership functions, one has the following condition [49]:

$$
\sum _ { i = 1 } ^ { m } \mu _ { i } = 1 .
$$

TABLE I TUNING RULES FOR THE OUTPUTS $K _ { P } ^ { \prime }$ AND $K _ { D } ^ { \prime }$ FROM THE INPUTS $e ( t )$ AND $\dot { e } \left( t \right)$   

<table><tr><td rowspan=1 colspan=1>(t)e(t)</td><td rowspan=1 colspan=1>NB</td><td rowspan=1 colspan=1>NM</td><td rowspan=1 colspan=1>NS</td><td rowspan=1 colspan=1>Z0</td><td rowspan=1 colspan=1>PS</td><td rowspan=1 colspan=1>PM</td><td rowspan=1 colspan=1>PB</td></tr><tr><td rowspan=1 colspan=1>NB</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td></tr><tr><td rowspan=1 colspan=1>NM</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td></tr><tr><td rowspan=1 colspan=1>NS</td><td rowspan=1 colspan=1>s/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td></tr><tr><td rowspan=1 colspan=1>Z0</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td></tr><tr><td rowspan=1 colspan=1>PS</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/G</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>S/B</td></tr><tr><td rowspan=1 colspan=1>PM</td><td rowspan=1 colspan=1>S/B</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>S/B</td></tr><tr><td rowspan=1 colspan=1>PB</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/S</td><td rowspan=1 colspan=1>B/B</td><td rowspan=1 colspan=1>B/b</td></tr></table>

TABLE II TUNING RULES FOR $_ \alpha$ FROM THE INPUTS $e ( t )$ AND $\dot { e } \left( t \right)$   

<table><tr><td rowspan=1 colspan=1>e(t)e(t)</td><td rowspan=1 colspan=1>NB</td><td rowspan=1 colspan=1>NM</td><td rowspan=1 colspan=1>NS</td><td rowspan=1 colspan=1>ZO</td><td rowspan=1 colspan=1>PS</td><td rowspan=1 colspan=1>PM</td><td rowspan=1 colspan=1>PB</td></tr><tr><td rowspan=1 colspan=1>NB</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>NM</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td></tr><tr><td rowspan=1 colspan=1>NS</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>4</td></tr><tr><td rowspan=1 colspan=1>ZO</td><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>5</td></tr><tr><td rowspan=1 colspan=1>PS</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>4</td></tr><tr><td rowspan=1 colspan=1>PM</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>3</td></tr><tr><td rowspan=1 colspan=1>PB</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>2</td></tr></table>

Then, the defuzzification yields the following:

$$
K _ { P } ^ { \prime } = \sum _ { i = 1 } ^ { m } \mu _ { i } K _ { P , i } ^ { \prime }
$$

$$
K _ { D } ^ { \prime } = \sum _ { i = 1 } ^ { m } \mu _ { i } K _ { D , i } ^ { \prime }
$$

$$
\alpha = \sum _ { i = 1 } ^ { m } \mu _ { i } \alpha _ { i } .
$$

Here, $K _ { P , i } ^ { \prime }$ is the value of $K _ { p } ^ { \prime }$ corresponding to grade $\mu _ { i }$ for the ith rule and $K _ { D , i } ^ { \prime }$ is obtained similarly [26].

The parameters $K _ { P } ^ { \prime } , K _ { D } ^ { \prime }$ , and $K _ { I } ^ { \prime }$ are determined from a set of rules fuzzy. The fuzzy logic model comprises a fuzzy inference system of the Mamdani type with two inputs, which are the error $e ( t )$ and its derivative ${ \dot { e } } ( t )$ , and three outputs: $K _ { P } ^ { \prime }$ , $K _ { I } ^ { \prime }$ , and $K _ { D } ^ { \prime }$ . These are the online parameters of the PID controller.

The fuzzy PID controller has seven linguistic terms, where 49 rules are used, as can be observed in Table I, where system errors and PID controller gains are related. The membership function adopted is that of Mamdani, implemented with the minimum operator, and the defuzzification method adopted is the center of the gravity method, which assures a smooth and continuous control surface.

# D. PID-Neuro-Fuzzy Model

In this section, the proposed PID-neuro-fuzzy model is presented. In recent years, intelligent industrial systems and consumer electronics have been widely and intensely developed, incorporating fuzzy logic, NN, and neuro-fuzzy technology. Fuzzy control is very useful for designing and controlling complex systems whose mathematical model cannot be easily obtained. In this case, the IF–THEN-type fuzzy rules are used to express the skillful operator experience and to control the expert knowledge. This linguistic approach of the fuzzy theory allows the fusion of symbol processing and numerical computation. On the other hand, the artificial NN provides versatile functions such as pattern recognition, identification, and prediction of nonlinear systems, as well as diagnosis and control [50], [51].

![](images/4fcdd7bdfff360991ceeeaf9d18385ddb1d15cb08c31c1ed8327ae8f69a9dd07.jpg)  
Fig. 11. Topology of the PID-neuro-fuzzy model.

In general, the methodology of the control system proposed in this paper is presented in the form of a block diagram. The control system topology for optimal online tuning of the controller gain parameters via S-ANN is illustrated in Fig. 11, where $a _ { i }$ is the reference value, $a _ { i } ^ { e }$ is the ith component of the error vector $\bar { a }$ , $K ^ { \mathrm { p i d } }$ is the PID controller gain vector, $U ( s )$ is the plant input, $G ( s )$ is the plant transfer function, $G ( s )$ is the specified plant transfer function, S-ANN is the structured artificial NN, and $a _ { i } ^ { s }$ are the specified transfer function parameters. In addition, $W ( s )$ is the disturbance in the plant parameters; the fuzzy block is the controller based on fuzzy rules having the error $e _ { i }$ and its derivative ${ \dot { e } } _ { i }$ as inputs and the gain vector $K ^ { \mathrm { p i d } }$ as the output; $Y _ { m } ( s )$ is the output measured by the sensors; and $Y ( s )$ is the plant output.

The design of the PID controller with optimal gains determined by an S-ANN in conjunction with the fuzzy gain scheduling control, proposed in this paper, was developed to act as follows—the proportional action adjusts the controller output according to the variation in the error, the integral action eliminates the steady-state offset, and the future behavior is anticipated by the derivative action.

# IV. COMPUTATIONAL EXPERIMENTS

In this section, we present the computational experiments that were executed in the MATLAB software with real data of the operational processes that are associated with the plants presented in Section III.

# A. Setup

The experiments are initiated by identifying the mathematical models of the plants. Then, the gains $K ^ { \mathrm { p i d } }$ are determined by the second Ziegler–Nichols method. An analysis of the influence of the coefficients $a _ { i }$ of the transfer function in the three terms of the PID controller is performed, and the new parameters $a _ { i } ^ { s }$ are specified. After that, an S-ANN is designed for each plant to determine the coefficients $a _ { i } ^ { c }$ , resulting in the gain vector $K ^ { \mathrm { p i d } }$ . Then, the fuzzy controller performs online scheduling of the gains $K ^ { \mathrm { p i d } }$ , which were determined by the second method of Ziegler–Nichols and by S-ANN. Following that, the parameters $a _ { i }$ of the transfer functions were altered and regenerated by S-ANN through the pole placement. Finally, the comparative analyses of the performances of the controllers presented in this paper are carried out.

TABLE III METHOD USED TO DETERMINE THE GAINS OF THE PROPOSED CONTROLLERS   

<table><tr><td rowspan=1 colspan=1>Plant</td><td rowspan=1 colspan=1>2nd Method</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>KD</td></tr><tr><td rowspan=2 colspan=1>I</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>0.4334</td><td rowspan=1 colspan=1>2.3723 ×10-2</td><td rowspan=1 colspan=1>0.7232</td></tr><tr><td rowspan=1 colspan=1>S-ANN</td><td rowspan=1 colspan=1>8.6581</td><td rowspan=1 colspan=1>4.8104</td><td rowspan=1 colspan=1>19.1234</td></tr></table>

# B. Simulation Results

This section shows the individual results of the five plants evaluated in this paper, with the parameters of the gain vector $K ^ { \mathrm { p i d } }$ initially determined by the second Ziegler–Nichols method and by the S-ANN algorithm, indicating the root locus and zeros of the open- and closed-loop transfer functions. Furthermore, the results are presented under three aspects. First, the plant behavior is evaluated with respect to the following reference value and error behavior. Second, the rejection to sudden disturbances inserted in the plant is analyzed, and finally, the adaptability to the variations occurring in the parameters $a _ { i } ^ { s }$ of the transfer functions of the plants is assessed.

1) Plant $I .$ : Plant I is a second-order system represented by the transfer function associated with (1), which is given by

$$
G ^ { P _ { I } } ( s ) = \frac { 0 . 4 3 8 s + 0 , 0 3 8 6 1 } { s ^ { 2 } + 0 . 0 8 6 0 9 6 s + 0 . 0 4 2 1 5 } .
$$

Table III shows the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method and by the structured NN, which generated the closed-loop transfer functions.

With the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method, the closed-loop transfer function for Plant I, which is given by

$$
G _ { Z N } ^ { P _ { I } } = \frac { 0 . 2 8 9 1 s ^ { 3 } + 0 . 0 4 4 4 s ^ { 2 } + 0 . 0 1 2 7 s + 0 . 0 0 1 0 } { 1 . 2 8 9 1 s ^ { 3 } + 0 . 1 3 0 5 6 s ^ { 2 } + 0 . 0 5 4 9 s ^ { 1 } + 0 . 0 0 1 0 }
$$

and with the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by S-ANN, the closed-loop transfer function for Plant I is given by

$$
G _ { S - \mathrm { A N N } } ^ { P _ { I } } = \frac { 0 . 1 8 9 8 s ^ { 3 } + 0 . 0 2 7 1 s ^ { 2 } + 0 . 3 1 7 7 s + 0 . 0 2 7 9 } { 1 . 1 8 9 8 s ^ { 3 } + 0 . 1 1 3 2 s ^ { 2 } + 0 . 3 5 9 8 s + 0 . 0 2 7 9 } .
$$

2) Plant $\boldsymbol { { I I } }$ : Plant $\mathrm { I I }$ is a third-order system and its transfer function, associated with (2), is given by

$$
G ^ { P _ { I I } } ( s ) = \frac { 0 . 1 8 1 2 s + 0 . 0 8 7 1 } { s ^ { 3 } + 0 . 3 5 5 3 s ^ { 2 } + 0 . 1 1 1 7 s + 0 . 0 1 5 6 7 } .
$$

Table IV shows the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method and by the S-ANN that generated the new transfer functions.

TABLE IV METHOD USED TO DETERMINE THE GAINS OF THE PROPOSED CONTROLLERS   

<table><tr><td rowspan=1 colspan=1>Plant</td><td rowspan=1 colspan=1>2nd Method</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K1</td><td rowspan=1 colspan=1>KD</td></tr><tr><td rowspan=2 colspan=1>II</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>1.9867</td><td rowspan=1 colspan=1>0.123×10-2</td><td rowspan=1 colspan=1>0.343</td></tr><tr><td rowspan=1 colspan=1>S-ANN</td><td rowspan=1 colspan=1>0.09960</td><td rowspan=1 colspan=1>0.33</td><td rowspan=1 colspan=1>0.0252</td></tr></table>

TABLE V METHOD USED TO DETERMINE THE GAINS OF THE PROPOSED CONTROLLERS   

<table><tr><td rowspan=1 colspan=1>Planta</td><td rowspan=1 colspan=1>2nd Method</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K1</td><td rowspan=1 colspan=1>KD</td></tr><tr><td rowspan=2 colspan=1>III</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>0.9867</td><td rowspan=1 colspan=1>0.123×10-2</td><td rowspan=1 colspan=1>0.553</td></tr><tr><td rowspan=1 colspan=1>S-ANN</td><td rowspan=1 colspan=1>0.67</td><td rowspan=1 colspan=1>0.3×10-2</td><td rowspan=1 colspan=1>0.0343</td></tr></table>

With the gains $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method, the closed-loop transfer function for Plant $\mathrm { I I }$ is given by

$$
{ \underset { Z N } { P _ { I I } } } = { \frac { { \binom { 0 . 1 2 1 4 s ^ { 3 } + 0 . 6 5 6 3 s ^ { 2 } } { + 0 . 2 9 3 6 s + 0 . 0 0 3 0 } } } { { \left( { s ^ { 4 } + 0 . 4 7 6 7 s ^ { 3 } + 0 . 7 6 8 0 s ^ { 2 } } \right) } } }
$$

and with the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the S-ANN, the closed-loop transfer function for Plant $\mathrm { I I }$ is given by

$$
G _ { S - \mathrm { A N N } } ^ { P _ { I I } } = \frac { \binom { 0 . 1 3 2 9 s ^ { 3 } + 0 . 0 6 9 8 s ^ { 2 } } { + 0 . 0 0 7 4 s + 0 . 0 0 2 2 } } { \left( \frac { 1 s ^ { 4 } + 0 . 4 8 8 2 s ^ { 3 } + 0 . 1 8 1 5 s ^ { 2 } } { + 0 . 0 2 3 1 s + 0 . 0 0 2 2 } \right) } .
$$

3) Plant III: Plant $\mathrm { I I I }$ is of fourth order and is obtained from the transfer functions of (32) and (33) of feeders 1 and 2 associated with (3)

$$
\begin{array} { c l l } { { G _ { 1 } ^ { C D } ( s ) = \displaystyle \frac { 0 . 4 3 8 s + 0 . 0 3 8 6 1 } { s ^ { 2 } + 0 . 0 8 6 0 9 s 6 s + 0 . 0 4 2 1 5 } } } & { { } } \\ { { G _ { 2 } ^ { C D } ( s ) = \displaystyle \frac { 0 . 5 2 1 s s + 0 . 0 4 7 1 5 } { s ^ { 2 } + 0 . 0 9 0 6 s 6 s + 0 . 2 9 6 4 } . } } & { { } } \end{array}
$$

Replacing (32) and (33) with (3), one obtains

$$
G ^ { P _ { I I I } } \left( s \right) = \frac { \left( \begin{array} { c } { { 0 . 9 5 9 s ^ { 3 } + 0 . 1 6 9 8 s ^ { 2 } } } \\ { { + 0 . 1 5 9 3 s + 0 . 0 1 3 3 1 } } \end{array} \right) } { \left( s ^ { 4 } + 0 . 1 7 6 7 s ^ { 3 } + 0 . 3 4 6 3 s ^ { 2 } \right) } .
$$

Table $\mathrm { v }$ shows the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method and by the S-ANN that generated the new transfer functions.

With the gains $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method, the closed-loop transfer function for Plant III is given by

$$
G _ { Z N } ^ { P _ { I I I } } = \frac { \left( \begin{array} { l } { 0 . 9 4 6 2 s ^ { 5 } + 0 . 1 7 9 3 s ^ { 4 } + 0 . 6 8 9 6 s ^ { 3 } } \\ { + 0 . 1 0 9 0 s ^ { 2 } + 0 . 0 8 8 3 s + 0 . 0 0 7 4 } \end{array} \right) } { \left( \begin{array} { l } { 1 . 9 4 6 2 s ^ { 5 } + 0 . 3 5 6 0 s ^ { 4 } + 1 . 0 3 5 9 s ^ { 3 } } \\ { + 0 . 1 3 8 3 s ^ { 2 } + 0 . 1 0 0 8 s + 0 . 0 0 7 4 } \end{array} \right) }
$$

TABLE VI METHOD USED TO DETERMINE THE GAINS OF THE PROPOSED CONTROLLERS   

<table><tr><td rowspan=1 colspan=1>Plant</td><td rowspan=1 colspan=1>2ndMethod</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K1</td><td rowspan=1 colspan=1>KD</td></tr><tr><td rowspan=2 colspan=1>IV</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>1.5867</td><td rowspan=1 colspan=1>0.23×10-2</td><td rowspan=1 colspan=1>0.0123</td></tr><tr><td rowspan=1 colspan=1>S-ANN</td><td rowspan=1 colspan=1>0.67</td><td rowspan=1 colspan=1>0.3×10-2</td><td rowspan=1 colspan=1>0.0343</td></tr></table>

and with the gains $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ determined by the S-ANN, the closed-loop transfer function for Plant III is given by

$$
G _ { S - \mathrm { A N N } } ^ { P _ { I I I } } = \frac { \left( \begin{array} { l } { { 0 . 6 4 2 5 s ^ { 5 } + 0 . 1 1 6 6 s ^ { 4 } + 0 1 4 0 1 s ^ { 3 } } } \\ { { + 0 . 0 1 5 2 s ^ { 2 } + 0 . 0 0 5 5 s + 0 . 0 0 0 5 } } \end{array} \right) } { \left( \begin{array} { l } { { 1 . 6 4 2 5 s ^ { 5 } + 0 . 2 9 3 3 s ^ { 4 } + 0 . 4 8 6 4 s ^ { 3 } } } \\ { { + 0 . 0 4 4 5 s ^ { 2 } + 0 . 0 1 8 0 s + 0 . 0 0 0 5 } } \end{array} \right) } .
$$

4) Plant $I V .$ : Replacing (26) and (29) with (4), one obtains the transfer function of Plant IV, which is given by

$$
G ^ { P _ { I V } } \left( s \right) = \frac { { \left( { 0 . 4 3 8 s ^ { 4 } + 0 . 4 5 2 2 s ^ { 3 } + 0 . 1 3 3 1 s ^ { 2 } } \right)}  } { { + 0 . 0 2 9 2 4 s + 0 . 0 0 1 4 8 1 } } . 
$$

Table VI shows the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method and by the S-ANN that generated the new transfer functions.

With the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method, the closed-loop transfer function for Plant IV is given by

$$
G _ { Z N } ^ { P _ { I V } } = \frac { \left( \begin{array} { c } { { 0 . 6 9 5 0 s ^ { 6 } + 0 1 6 8 s ^ { 5 } + 0 . 4 9 2 9 s ^ { 4 } } } \\ { { + 0 . 1 5 4 2 s ^ { 3 } + 0 . 0 1 0 8 s ^ { 2 } } } \\ { { + 0 . 0 0 1 2 s + 0 . 0 0 0 1 } } \end{array} \right) } { \left( \begin{array} { c } { { 1 . 6 9 5 0 s ^ { 6 } + 1 . 8 6 3 0 s ^ { 5 } + 0 . 9 7 8 5 s ^ { 4 } } } \\ { { + 0 . 2 8 2 3 s ^ { 3 } + 0 . 0 2 9 0 s ^ { 2 } } } \\ { { + 0 . 0 0 1 9 s + 0 . 0 0 0 5 } } \end{array} \right) }
$$

and with the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by S-ANN, the closed-loop transfer function for Plant IV is given by

$$
G _ { S - \mathrm { A N N } } ^ { P _ { I V } } = \frac { \left( \begin{array} { c } { 0 . 2 9 3 5 s ^ { 6 } + 0 . 2 6 1 3 s ^ { 5 } + 0 . 2 2 1 7 s ^ { 4 } } \\ { + 0 . 0 7 7 0 s ^ { 3 } + 0 . 0 1 3 7 s ^ { 2 } } \\ { + 0 . 0 0 3 2 s + 0 . 0 0 0 1 } \end{array} \right) } { \left( \begin{array} { c } { 1 . 2 9 3 5 s ^ { 6 } + 1 . 5 0 7 5 s ^ { 5 } + 0 . 7 0 7 3 s ^ { 4 } } \\ { + 0 . 2 0 5 1 s ^ { 3 } + 0 . 0 3 1 9 s ^ { 2 } } \\ { + 0 . 0 0 3 9 s + 0 . 0 0 0 1 } \end{array} \right) } .
$$

5) Plant $V .$ : The transfer function of Plant $\mathrm { v }$ is obtained by substituting (29) into (5)

$$
G ^ { P _ { V } } ( s ) = \frac { \left( { 0 . 3 6 2 4 s ^ { 4 } + 0 . 3 1 3 8 3 s ^ { 3 } + 0 . 1 0 7 6 s ^ { 2 } } \right) } { { + 0 . 0 2 5 1 3 7 s + 0 . 0 0 2 7 2 9 7 } } .
$$

TABLE VII METHOD USED TO DETERMINE THE GAINS OF THE PROPOSED CONTROLLERS   

<table><tr><td rowspan=1 colspan=1>Plant</td><td rowspan=1 colspan=1>2nd Method</td><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>K1</td><td rowspan=1 colspan=1>KD</td></tr><tr><td rowspan=2 colspan=1>V</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>0.47</td><td rowspan=1 colspan=1>0.298×10-2</td><td rowspan=1 colspan=1>0.0526</td></tr><tr><td rowspan=1 colspan=1>S-ANN</td><td rowspan=1 colspan=1>0.656</td><td rowspan=1 colspan=1>0.33244×10-3</td><td rowspan=1 colspan=1>0.0343</td></tr></table>

Table VII shows the gains $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method and by the S-ANN that generated the new transfer functions.

With the gains $K _ { P }$ , $K _ { I }$ , and $K _ { D }$ determined by the second Ziegler–Nichols method, the closed-loop transfer function for Plant $\mathrm { v }$ is given by

$$
G _ { Z N } ^ { P } = \frac { \left( \begin{array} { c } { { 0 . 2 1 2 6 s ^ { 6 } + 0 . 1 8 4 8 s ^ { 5 } + 0 . 0 7 8 8 s ^ { 4 } } } \\ { { + 0 . 0 2 7 9 s ^ { 3 } + 0 . 0 0 6 1 s ^ { 2 } } } \\ { { + 0 . 0 0 1 0 s + 0 . 0 0 0 1 } } \end{array} \right) } { \left( \begin{array} { c } { { 1 s ^ { 7 } + 0 . 9 8 3 2 s ^ { 6 } + 0 . 5 5 6 8 s ^ { 5 } + 0 . 1 9 6 2 s ^ { 4 } } } \\ { { + 0 . 0 5 2 5 s ^ { 3 } + 0 . 0 0 9 6 s ^ { 2 } } } \\ { { + 0 . 0 0 1 2 s + 0 . 0 0 0 1 } } \end{array} \right) }
$$

and with the gains $K _ { P } , K _ { I }$ , and $K _ { D }$ determined by the S-ANN, the closed-loop transfer function for Plant $\mathrm { v }$ is given by

$$
G _ { S - \mathrm { A N N } } ^ { P _ { V } } = \frac { \left( \begin{array} { c } { 0 . 2 0 6 6 s ^ { 6 } + 0 . 1 7 9 6 s ^ { 5 } + 0 . 0 7 8 0 s ^ { 4 } } \\ { + 0 . 0 2 8 4 s ^ { 3 } + 0 . 0 0 6 4 s ^ { 2 } } \\ { + 0 . 0 0 1 1 s + 0 . 0 0 0 2 } \end{array} \right) } { \left( \begin{array} { c } { s ^ { 7 } + 0 . 9 7 7 2 s ^ { 6 } + 0 . 5 5 1 5 s ^ { 5 } } \\ { + 0 . 1 9 5 4 s ^ { 4 } + 0 . 0 5 3 0 s ^ { 3 } + 0 . 0 0 9 9 s ^ { 2 } } \\ { + 0 . 0 0 1 3 s + 0 . 0 0 0 2 } \end{array} \right) } .
$$

6) Reference Value Following: The behavior of the plants for the three controller models is evaluated in relation with the control target range, and following the reference value, from the formation of the coefficients $a _ { i }$ of the plants by means of the desired poles, these poles directly impact on the dynamics of the system, i.e., inferring in the values of the figures of merits, such as overshoot, rise time, and stationary error. As shown in Figs. 12–16, where the system with the PID-neuro-fuzzy controller presents the smallest rise time, smallest overshoot, time to hit the control target, and steady-state error, presented in the same figure, where in the upper part, one has the behavior of the control variables in continuous lines and in the lower part, we have the error in dashed lines. Figs. 12–16 are obtained from (26), (29), (34), (37), and (40).

7) Disturbance Rejection: To evaluate the rejection of disturbance signals in the plants during the operational process, a disturbance signal of $80 \%$ of the reference value was inserted at $1 0 \mathrm { s }$ intervals, as shown in Figs. 17–21. The controller resulting from the PID-neuro-fuzzy model achieved the best performance, that is, after the disturbance signal is applied, the controller keeps the plant stabilized with small oscillations around the reference value, demonstrating its rejection to sudden disturbances in plant parameters.

8) Evaluation Adaptability: The proposed model is evaluated with respect to the adaptability to the parametric variations in the parameters $a _ { i }$ of the transfer functions and compared with the results of the PID-ZN and PID-fuzzy controllers in the three primary plants (Group I) of orders 2, 3, and 4 , respectively, of the operating processes of the mining industry. The same procedure can be used for the secondary plants (Group II). For the evaluation of adaptability, the transfer functions have their parameters $a _ { i }$ changed and then, simulations are conducted with the new transfer functions.

![](images/265d53de4a72dcae73535edb5225939b96d17d33bef363a61823fad38651288d.jpg)  
Fig. 12. Reference signal following behavior for Plant I with PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behavior of their respective errors.

![](images/1fbfc230e7e02934a4b1768f6c6674aea404bb28d6510fb1052609f06df4ddcd.jpg)  
Fig. 13. Reference signal following behavior for Plant II with PID-neurofuzzy, PID-fuzzy, and PID-ZN controllers and the behavior of their respective errors.

![](images/c75408833ecb4e15419bf04d199e809ab601ba0bcd17940a62b27104ce4c7a29.jpg)  
Fig. 14. Reference signal following behavior for Plant III with PID-neurofuzzy, PID-fuzzy, and PID-ZN controllers and the behavior of their respective errors.

![](images/09f52ce7ca8864c973d3aa7f7700f814344507376b5f873d1c3a4fbb0cdea31a.jpg)  
Fig. 15. Reference signal following behavior for Plant IV with PID-neurofuzzy, PID-fuzzy, and PID-ZN controllers and the behavior of their respective errors.

![](images/1d626dad917e1ecdee7f397e437d1c4973d5393ef255228964a83ca4e6b86ca5.jpg)  
Fig. 16. Reference signal following behavior for Plant $\mathrm { v }$ with PID-neurofuzzy, PID-fuzzy, and PID-ZN controllers and the behavior of their respective errors.

![](images/6c84a185585c414f28c9e25c25bfd4f1ed5bb86274d960c35d4148451b5233fc.jpg)  
Fig. 17. Plant I behavior with respect to the rejection of disturbance signal of $80 \%$ for the PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behaviors of their respective errors.

![](images/a29c7fb0fb7a514ee82973e9c708ccafbd507620b9ce16decd296d529b593dd4.jpg)  
Fig. 18. Plant II behavior with respect to the rejection of disturbance signal of $80 \%$ for the PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behaviors of their respective errors.

![](images/0d7bc33bc7eddb9354f3510762fcd93f90b00d8ff401158035ba4a9e815cb2c5.jpg)  
Fig. 19. Plant III behavior with respect to the rejection of disturbance signal of $80 \%$ for the PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behaviors of their respective errors.

![](images/aefddc4911c1b3007b51b0ad0f12fc3294f45ac6aeffe4a54e0a0dbf8d66f332.jpg)  
Fig. 20. Plant IV behavior with respect to the rejection of disturbance signal of $80 \%$ for the PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behaviors of their respective errors.

![](images/274bb9f802373fb590eda8a2d12cb7124425d096bd7267754d8102614d0e5a8c.jpg)  
Fig. 21. Plant V behavior with respect to the rejection of disturbance signal of $80 \%$ for the PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers and the behaviors of their respective errors.

First case—Plant I represented by the transfer function given by (26) is evaluated. A sudden disturbance was added in the parameters $a _ { i }$ of the plant generating the new transfer function, given by

$$
G _ { \mathrm { N e w } } ^ { P _ { I } } = \frac { 0 . 4 3 8 s + 0 . 0 3 8 6 1 } { s ^ { 2 } + 1 . 0 8 6 0 9 s + 1 . 0 4 2 1 5 } .
$$

The original transfer function of Plant I is regenerated by S-ANN, according to the general expression

$$
G ^ { P _ { I } } ( s ) = K G _ { \mathrm { N e w } } ^ { P _ { I } } ( s ) = G _ { \mathrm { R e g } } ^ { P _ { I } } ( s )
$$

$G ^ { P _ { I } } ( s )$ is the original transfer function of t new transfer function of Plant I, and $G _ { \mathrm { N e w } } ^ { P _ { I } } ( s )$ $G _ { \mathrm { R e g } } ^ { \dot { P _ { I } } } ( s )$ is the regenerated transfer function of Plant I.

Second case—Plant $\mathrm { I I }$ represented by the transfer function given by (29) is evaluated. Similar to the first case, a sudden disturbance was added in the parameters $a _ { i }$ of the plant, generating the new transfer function, given by

$$
G _ { \mathrm { N e w } } ^ { P _ { I I } } ( s ) = \frac { 0 . 1 8 1 2 s + 0 . 0 8 7 1 } { s ^ { 3 } + 1 . 3 5 5 3 s ^ { 2 } + 1 . 1 1 1 7 s + 1 . 0 1 5 6 7 } .
$$

The original transfer function of Plant $\mathrm { I I }$ is regenerated by S-ANN, according to the general expression

$$
G ^ { P _ { I I } } ( s ) = K G _ { \mathrm { N e w } } ^ { P _ { I I } } ( s ) = G _ { \mathrm { R e g } } ^ { P _ { I I } } ( s )
$$

TABLE VIII SPECIFIED PARAMETERS $a _ { i } ^ { s }$   

<table><tr><td rowspan=1 colspan=1>品</td><td rowspan=1 colspan=1>GP1</td><td rowspan=1 colspan=1>GP11</td><td rowspan=1 colspan=1>GP111</td></tr><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>0.8609</td><td rowspan=1 colspan=1>0.3553</td><td rowspan=1 colspan=1>0.1767</td></tr><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>0.04215</td><td rowspan=1 colspan=1>0.1117</td><td rowspan=1 colspan=1>0.3463</td></tr><tr><td rowspan=1 colspan=1>号</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.01567</td><td rowspan=1 colspan=1>0.0293</td></tr><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.0125</td></tr></table>

TABLE IX NEW PARAMETERS $a _ { i } ^ { N }$   

<table><tr><td rowspan=1 colspan=1>aN</td><td rowspan=1 colspan=1>GNer</td><td rowspan=1 colspan=1>GPeu</td><td rowspan=1 colspan=1>GP</td></tr><tr><td rowspan=1 colspan=1>aN</td><td rowspan=1 colspan=1>1.8609</td><td rowspan=1 colspan=1>1.3553</td><td rowspan=1 colspan=1>1.1767</td></tr><tr><td rowspan=1 colspan=1>N</td><td rowspan=1 colspan=1>1.04215</td><td rowspan=1 colspan=1>1.1117</td><td rowspan=1 colspan=1>1.3463</td></tr><tr><td rowspan=1 colspan=1>aN</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>1.01567</td><td rowspan=1 colspan=1>1.0293</td></tr><tr><td rowspan=1 colspan=1>aN</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.0125</td></tr></table>

where $G ^ { P _ { I I } } ( s )$ is the original transfer function of the plant, $G _ { \mathrm { N e w } } ^ { P _ { I I } } ( s )$ is the new plant transfer function of Plant II, Neand $G _ { \mathrm { R e g } } ^ { P _ { I I } } ( s )$ is the regenerated transfer function of Plant II.

RegThird case—Plant III represented by the transfer function given by (34) is evaluated taking into account the sudden disturbance in its parameters $a _ { i }$ , except in the parameter $a _ { 4 }$ , generating the new transfer function, given by

$$
G _ { \mathrm { N e w } } ^ { P _ { I I I } } = \frac { \left( \begin{array} { c } { { 0 . 9 5 6 s ^ { 3 } + 0 . 1 6 9 s ^ { 2 } } } \\ { { + 0 . 1 5 9 3 s + 0 . 0 1 3 3 1 } } \end{array} \right) } { \left( s ^ { 4 } + 1 . 1 7 6 7 s ^ { 3 } + 0 . 3 4 6 3 s ^ { 2 } \right) } .
$$

Note: The parameter $a _ { 4 }$ da (47) was kept constant, due to the 4instability caused by the addition of one in its value, not allowing a good graphical representation of the behavior of the new Plant III $G _ { \mathrm { N e w } } ^ { \tilde { P _ { I I I } } } ( s )$ PID-fuzzy controllers in the same figure.

The original transfer function of Plant III is regenerated by S-ANN, according to the general expression

$$
G ^ { P _ { I I I } } ( s ) = K G _ { \mathrm { N e w } } ^ { P _ { I I I } } ( s ) = G _ { \mathrm { R e g } } ^ { P _ { I I I } } ( s )
$$

where $G ^ { P _ { I I I } } \left( s \right)$ is the original transfer function of the plant, $G _ { \mathrm { N e w } } ^ { P _ { I I I } } ( s )$ is the new plant transfer function of Plant III, New and GPIII ( is the regenerated transfer function of Plant III.

RegThe specified parameters $a _ { i } ^ { s }$ of the transfer functions of the primary plants (CD with one feeder and BWR and CD with two feeders) are presented in Table VIII.

In Table IX, the coefficients $a _ { i } ^ { N }$ that have suffered a sudden disturbance in the specified parameters $a _ { i } ^ { s }$ of the transfer functions of the presented plants are highlighted in red.

We observe the adaptability to the parametric variations in the evaluated plants of the proposed tuning model, in comparison with Table VIII, where all parameters $a _ { i } ^ { s }$ , shown in bold, suffered sudden disturbances and had their parameters regenerate $a _ { i } ^ { R }$ by the algorithm S-ANN returning the original configuration, as highlighted in blue as shown in Table X.

TABLE X REGENERATED PARAMETERS $a _ { i } ^ { R }$   

<table><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>GRe</td><td rowspan=1 colspan=1>GP</td><td rowspan=1 colspan=1>GP</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.8609</td><td rowspan=1 colspan=1>0.3553</td><td rowspan=1 colspan=1>0.1786</td></tr><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>0.04215</td><td rowspan=1 colspan=1>0.1126</td><td rowspan=1 colspan=1>0.3462</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.01587</td><td rowspan=1 colspan=1>0.0291</td></tr><tr><td rowspan=1 colspan=1>aR</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.0125</td></tr></table>

![](images/fac6e3141b5b9120d52c3ee9aab2d4d3067b160b78d214ffe1e1388cacaf8171.jpg)  
Fig. 22. Plant-I adaptability in terms of following the reference for PID-neurofuzzy, PID-fuzzy, and PID-ZN controllers after abrupt changes in the coefficients $a _ { i }$ of the transfer function as measured in the first case.

![](images/af3db795d0c04ffe013e0920a2bf3e0a0a66c3076c03c638a0251861b3a8aa2f.jpg)  
Fig. 23. Plant-II adaptability in terms of following the reference for PIDneuro-fuzzy, PID-fuzzy, and PID-ZN controllers after abrupt changes in the coefficients $a _ { i }$ of the transfer function as measured in the second case.

The behaviors of Plants I, II, and III for the three models of controllers presented here are illustrated in Figs. 22–24. The behaviors with the functions of original transfers of the plant are represented by solid lines, and those of the plants with the transfer functions with their changed parameters $a _ { i }$ are represented by dashed lines. For better understanding, the result with the new transfer functions is delayed by $5 \mathrm { ~ s ~ }$ . As can be seen, the proposed model allocates poles to maintain the desired operating point, faithfully following the same behavior before changes in the parameters $a _ { i }$ of the transfer functions, whereas PID-ZN and PID-fuzzy do not adapt to these changes suffered in parameters $a _ { i }$ of the transfer functions, taking a long time to enter in a state error.

![](images/90eb41ab944c1529be2d6391295e72d8f42460534f0f5797a599b838b549b3f7.jpg)  
Fig. 24. Plant-III adaptability in terms of following the reference for PID-neuro-fuzzy, PID-fuzzy, and PID-ZN controllers after abrupt changes in the coefficients $a _ { i }$ of the transfer function as measured in the third case.

# V. CONCLUSION

Through the experiments conducted in this paper, it was observed that our proposed PID-neuro-fuzzy controller model exhibited good performance, obtaining the smallest overshoots, shortest rise times, and lower settling time. This good performance of the proposed model is achieved through the S-ANN algorithm, which imposes the specified parameters. If there are parametric variations in the plants, these parameters were selfadjusted online by fuzzy rules. Also, the proposed controller presented good results for perturbation rejections in the plant.

Even with high perturbation signals inserted in the plants, the system did not lose stability, presenting small oscillations around the reference point, without reaching a significant loss of the trajectories. In addition, the proposed controller obtained the lowest errors for all evaluated plants and adapted better to the parametric variations caused by the simulated disturbance in the operational process of the plants.

The optimal tuning of the PID controller with the vector gains $K ^ { \mathrm { p i d } }$ determined by the S-ANN algorithm are combined with the fuzzy rules to perform online adjustments of these gains, achieving satisfactory performance that meets the design specifications of the five plants evaluated.

In this context, the parameters specified by the designer have been regenerated after the occurrence of sudden disturbance, guaranteeing the desired point of operation. Therefore, it is concluded that the proposed methodology is feasible and can be implemented because the gains are determined by an S-ANN and the adjustments are made online by fuzzy rules. The analyzed plants have their operational processes automated and implemented in industrial PLCs, which already come with PID and fuzzy control modules built into their structures.

The continuity of this proposal is to develop the S-ANN algorithm combined with the fuzzy rules, in addition to determining and adjusting the PID controller gains based on the parametric variations of the plants, to include new approaches for systems embedded in PLCs or dedicated platforms for the control of the process of bulk recovery by BWR, making it feasible to implement it in real plants.

# ACKNOWLEDGMENT

The authors would like to thank PPGEE of the Federal University of Maranhão (UFMA) for the technical/scientific and practical lessons. The authors would also like to thank FAPEMA for encouraging high-level research in the State of Maranhão. The authors would also like to thank the Department of Physics of the State University of Maranhão (UEMA) for making this research feasible. The authors would also like to thank CAPES for promoting and supporting advanced research, which contributed to this paper. The authors would finally like to thank the Vale S.A. Company for providing its specialists for practical guidance for the execution of the experiments.

# REFERENCES

[1] O. Garpinger, “Analysis and design of software-based optimal PID controllers,” Ph.D. dissertation, Dept. Autom. Control, Lund Inst. Technol., Lund Univ., Lund, Sweden, 2015.   
[2] S. Yordanova, M. Slavov, and B. Gueorguiev, “Parallel distributed compensation for improvement of level control in carbonization column for soda production,” Control Eng. Pract., vol. 71, pp. 53–60, 2018. [3] A. Khosravi, R. N. N. Koury, L. Machado, and J. J. G. Pabon, “Prediction of wind speed and wind direction using artificial neural network, support vector regression and adaptive neuro-fuzzy inference system,” Sustain. Energy Technol. Assessments, vol. 25, pp. 146–160, 2018.   
[4] K. J. Aström and T. Hägglund, ˚ Advanced PID Control. Research Triangle Park, NC, USA: Instrum. Soc. Amer., 2005.   
[5] K. J. Aström and T. Hägglund, “The future of PID control,” ˚ IFAC Proc., vol. 33, no. 4, pp. 19–30, 2000.   
[6] K. J. Aström and T. Hägglund, ˚ PID Controllers: Theory, Design, and Tuning, 3rd ed. Research Triangle Park, NC, USA: Instrum. Soc. Amer., 1995.   
[7] Y. Li, K. H. Ang, and G. C. Y. Chong, “PID control system analysis and design,” IEEE Control Syst., vol. 26, no. 1, pp. 32–41, Feb. 2006.   
[8] A. O’Dwyer, Handbook of PI and PID Controller Tuning Rules. London, U.K.: Imperial College Press, 2009.   
[9] A. Webb, S. Davies, and D. Lester, “Spiking neural PID controllers,” in Proc. Int. Conf. Neural Inf. Process., 2011, pp. 259–267.   
[10] H.-N. Wu and W. Zi-Peng, “Observer-based $H _ { \infty }$ sampled-data fuzzy control for a class of nonlinear parabolic PDE systems,” IEEE Trans. Fuzzy Syst., vol. 26, no. 2, pp. 454–473, Apr. 2018, doi: 10.1109/TFUZZ.2017.2686337.   
[11] P. Shi, F. B. Li, L. G. Wu, and C. C. Lim, “Neural network-based passive filtering for delayed neutral-type semi-Markovian jump systems,” IEEE Trans. Neural Netw. Learn. Syst., vol. 28, no. 9, pp. 2101–2114, Sep. 2017.   
[12] M. Chen, S. S. Ge, and B. V. E. How, “Robust adaptive neural network control for a class of uncertain MIMO nonlinear systems with input nonlinearities,” IEEE Trans. Neural Netw., vol. 21, no. 5, pp. 796–812, May 2010.   
[13] S. C. Tong, S. Sui, and Y. M. Li, “Fuzzy adaptive output feedback control of MIMO nonlinear systems with partial tracking errors constrained,” IEEE Trans. Fuzzy Syst., vol. 23, no. 4, pp. 729–742, Aug. 2015.   
[14] S. C. Tong, Y. M. Li, and P. Shi, “Observer-based adaptive fuzzy backstepping output feedback control of uncertain MIMO pure-feedback nonlinear systems,” IEEE Trans. Fuzzy Syst., vol. 20, no. 4, pp. 771–785, Aug. 2012.   
[15] Y. M. Li, S. C. Tong, and T. S. Li, “Hybrid fuzzy adaptive output feedback control design for uncertain MIMO nonlinear systems with timevarying delays and input saturation,” IEEE Trans. Fuzzy Syst., vol. 24, no. 4, pp. 841–853, Aug. 2016.   
[16] Y. M. Li and S. C. Tong, “Command-filtered-based fuzzy adaptive control design for MIMO switched nonstrict-feedback nonlinear systems,” IEEE Trans. Fuzzy Syst., vol. 25, no. 3, pp. 668–681, Jun. 2017.   
[17] Y. Li, K. Sun, and S. Tong, “Adaptive fuzzy robust fault-tolerant optimal control for nonlinear large-scale systems,” IEEE Trans. Fuzzy Syst., vol. 26, no. 5, pp. 2899–2914, Oct. 2018.   
[18] P. Gil, C. Lucena, A. Cardoso, and L. B. Palma, “Gain tuning of fuzzy PID controllers for MIMO systems: A performance-driven approach,” IEEE Trans. Fuzzy Syst., vol. 23, no. 4, pp. 757–768, Aug. 2015.   
[19] S. Dettori, V. Iannino, V. Colla, and A. Signorini, “An adaptive fuzzy logicbased approach to PID control of steam turbines in solar applications,” J. Appl. Energy, vol. 227, pp. 655–664, 2018.   
[20] H. Huang et al., “Modified Smith fuzzy PID temperature control in an oil-replenishing device for deep-sea hydraulic system,” J. Ocean Eng., vol. 149, pp. 14–22, 2018.   
[21] K. Premkumar and B. V. Manikandan, “Fuzzy PID supervised online ANFIS based speed controller for brushless dc motor,” J. Neurocomput., vol. 157, pp. 76–90, 2015.   
[22] G. L. Demidova, D. V. Lukichev, and A. Yu. Kuzin, “A genetic approach for auto-tuning of adaptive fuzzy PID control of a telescope’s tracking system,” J. Procedia Comput. Sci., vol. 150, pp. 495–502, 2019.   
[23] J. G. Ziegler and N. B. Nichols, “Optimum settings for automatic controllers,” Trans. Am. Soc. Mech. Eng., vol. 64, no. 11, pp. 759–768, 1942.   
[24] Y.-J. Liu, D.-J. Li, and S. Tong, “Adaptive output feedback control for a class of nonlinear systems with full-state constraints,” Int. J. Control, vol. 87, no. 2, pp. 281–290, 2014.   
[25] Y.-J. Liu, M. Gong, S. Tong, C. L. P. Chen, and D.-J. Li, “Adaptive fuzzy output feedback control for a class of nonlinear systems with full-state constraints,” IEEE Trans. Fuzzy Syst., vol. 26, no. 5, pp. 2607–2617, Oct. 2018.   
[26] Z.-Y. Zhao, M. Tomizuka, and S. Isaka, “Fuzzy gain scheduling of PID controllers,” IEEE Trans. Syst., Man, Cybern., vol. 23, no. 5, pp. 1392– 1398, Sep./Oct. 1993.   
[27] S. Singh and R. Mitra, “Comparative analysis of robustness of optimally offline tuned PID controller and fuzzy supervised PID controller,” in Proc. Recent Adv. Eng. Comput. Sci., 2014, pp. 1–6.   
[28] A. Dehghani and H. Khodadadi, “Designing a neuro-fuzzy PID controller based on smith predictor for heating system,” in Proc. Int. Conf. Control, Autom. Syst., 2017, pp. 15–20.   
[29] A. H. Haghiabi, A. Parsaie, and S. Ememgholizadeh, “Prediction of discharge coefficient of triangular labyrinth weirs using adaptive neuro fuzzy inference system,” Alexandria Eng. J., vol. 55, no. 3, pp. 1773–1782, 2018.   
[30] V. Chopra, S. K. Singla, and L. Dewan, “Comparative analysis of tuning a PID controller using intelligent methods,” Acta Polytechnica Hungarica, vol. 11, no. 8, pp. 235–249, 2014.   
[31] J. Li, Q. Zhang, X.-G. Yan, and S. Spurgeon, “Observer-based fuzzy integral sliding mode control for nonlinear descriptor systems,” IEEE Trans. Fuzzy Syst., vol. 26, no. 5, pp. 2818–2832, Oct. 2018.   
[32] G. Bosque, I. del Campo, and J. Echanobe, “Fuzzy systems, neural networks and neuro-fuzzy systems: A vision on their hardware implementation and platforms over two decades,” Eng. Appl. Artif. Intell., vol. 32, pp. 283–331, 2014.   
[33] H. Hong et al., “Flood susceptibility assessment in Hengfeng area coupling adaptive neuro-fuzzy inference system with genetic algorithm and differential evolution,” Sci. Total Environ., vol. 621, pp. 1124–1141, 2018.   
[34] L. Li and D. Jia, “Research on air conditioning system of subway station based on fuzzy PID control,” in Proc. Int. Conf. Inf. Sci. Control Eng., 2017, pp. 1131–1134.   
[35] F. G. Rossomando and C. M. Soria, “Design and implementation of adaptive neural PID for non linear dynamics in mobile robots,” IEEE Latin Am. Trans., vol. 13, no. 4, pp. 913–918, Apr. 2015.   
[36] J.-C. Jeng, “A model-free direct synthesis method for PI/PID controller design based on disturbance rejection,” Chemometrics Intell. Lab. Syst., vol. 14, pp. 14–29, 2015.   
[37] Q. Chu, T. Liu, and Y. Wang, “Research on excitation controller based on the adaptive fuzzy PID technique,” in Proc. 5th Int. Conf. Intell. Human-Mach. Syst. Cybern., 2013, vol. 1, pp. 297–300.   
[38] S. Kar, S. Das, and P. K. Ghosh, “Applications of neuro fuzzy systems: A brief review and future outline,” Appl. Soft Comput., vol. 15, pp. 243–259, 2014.   
[39] J. P. Moura, P. H. M. Rego, and J. V. F. Neto, “Online discrete-time LQR controller design with integral action for bulk bucket wheel reclaimer operational processes via action-dependent heuristic dynamic programming,” ISA Trans., vol. 90, pp. 294–310, 2019, doi: 10.1016/j.isatra.2019.01.010   
[40] J. P. Moura and J. V. da Fonseca Neto, “Fuzzy controller in the cargo control wagons dump,” in Proc. IEEE Conf. Evolving Adaptive Intell. Syst., 2016, pp. 10–16.   
[41] H. Mirzaee, B. Naderi, and S. H. R. Pasandideh, “A preemptive fuzzy goal programming model for generalized supplier selection and order allocation with incremental discount,” Comput. Ind. Eng., vol. 122, pp. 292–302, 2018.   
[42] P. V. Overschee and B. de Moor, Subspace Identification for Linear Systems: Theory–Implementation–Applications. New York, NY, USA: Springer, 1996.   
[43] T. C. S. Wibowo and N. Saad, “MIMO model of an interacting series process for robust MPC via system identification,” ISA Trans., vol. 49, pp. 335–347, 2010.   
[44] J. P. de Moura, J. V. da Fonseca Neto, and P. H. M. Rêgo, “Models for optimal online tuning based on computational intelligence of PID controllers applied to operational processes of bulk BWR,” J. Control, Autom. Elect. Syst., vol. 30, no. 2, pp. 148–159, Apr. 2019.   
[45] F. M. Ham and I. Kostanic, Principles of Neurocomputing for Science and Engineering. New York, NY, USA: McGraw-Hill, 2000.   
[46] N. Naik, R. Diao, and Q. Shen, “Dynamic fuzzy rule interpolation and its application to intrusion detection,” IEEE Trans. Fuzzy Syst., vol. 26, no. 4, pp. 1878–1892, Aug. 2018.   
[47] T. Lei, X. Jia, Y. Zhang, L. He, H. Meng, and A. K. Nandi, “Significantly fast and robust fuzzy C-means clustering algorithm based on morphological reconstruction and membership filtering,” IEEE Trans. Fuzzy Syst., vol. 26, no. 5, pp. 3027–3041, Oct. 2018.   
[48] S. Dettori, V. Iannino, V. Colla, and A. Signorini, “An adaptive fuzzy logicbased approach to PID control of steam turbines in solar applications,” J. Appl. Energy, vol. 227, pp. 655–664, 2018.   
[49] Z.-Y. Zhao, M. Tomizuka, S. Sagara, “A fuzzy tuner for fuzzy logic controllers,” in Proc. IEEE Am. Control Conf., 1992, pp. 2268–2272.   
[50] R. Katayama, Y. Kajitani, K. Kuwata, and Y. Nishida, “Developing tools and methods for applications incorporating neuro, fuzzy and chaos technology,” Comput. Ind. Eng., vol. 24, no. 4, pp. 579–592, 1993.   
[51] Y. Deng, Z. Ren, Y. Kong, F. Bao, and Q. Dai, “A hierarchical fused fuzzy deep neural network for data classification,” IEEE Trans. Fuzzy Syst., vol. 25, no. 4, pp. 1006–1012, Aug. 2017.   
[52] Y. Tao et al., “Fuzzy PID control method of deburring industrial robots,” IOS Press J. Intell. Fuzzy Syst., vol. 29, no. 6, pp. 2447–2455, 2015.

![](images/f3caa2077b559651cf22ed007b963ef7fd6564b15275098ec6e6b8370816e54c.jpg)

José Pinheiro de Moura received the Degree (technical course) in mechanics from the Federal Technical School of Piauí—IFPI, Piauí, Brazil, in 1984, the Degree in Industrial Chemistry from the Federal University of Maranhão—UFMA, São Luís, Brazil, in 1998, the Full Degree in Sciences in chemistry from the State University of Maranhão—UFMA, São Luís, in 2001, and the master’s degree and Ph.D. degrees in electrical engineering from the Automation and Control UFMA in 2003 and 2019, respectively.

He is currently a Professor of Physics with the State University of Maranhão—UEMA in 2009, a high school chemistry teacher with the State Secretary of Maranhão—SEDUC in 2004, and a master engineer with Vale Company S.A., Rio de Janeiro, Brazil, in 1985. His research interests include artificial intelligence, expert systems, fuzzy logic, neural networks, adaptive control, optimal control, PID controllers, and adaptive dynamic programming.

João Viana da Fonseca Neto received the degree and master’s degree in electrical engineering from the Federal University of Paraíba, João Pessoa, Brazil, in 1982 and 1986, respectively, and the Ph.D. degree in electrical engineering from the State University of Campinas, Campinas, Brazil, in 2000.

![](images/a4af0c071034b5301b7ba00ea00eae0c1a6557f3caacbdcdbedbfbf88fd719db.jpg)

He is an Associate Professor with the Federal University of Maranhão, São Luís, Brazil. His research interests include computational intelligence, focusing on the fusion of artificial neural network approaches, evolutionary computation, and fuzzy logic.

Patrícia Helena Moraes Rêgo received the B.Sc. degree in mathematics and the M.S. and Ph.D. degrees in electrical engineering from the Federal University of Maranhão, São Luís, Brazil, in 1999, 2007, and 2014, respectively.

![](images/52ea781f617d082778c73c2e9d5af0721e6760a49032082c225938ab83d56ff2.jpg)

She is a Lecturer with the Mathematics and Computing Department, State University of Maranhão, São Luís. Currently, she takes part in the Electrical Engineering Post-Graduate Program of the Federal University of Maranhão and the Post-Graduate Program in Computer Engineering and Systems of the State University of Maranhão. Her research interests include the area of industrial automation and control.
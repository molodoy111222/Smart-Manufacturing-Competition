# A Longitudinal Fuzzy Variable Parameter Model Based on Sector Nonlinearity

Caiying Yang1, Yuesheng $\mathrm { Y e ^ { 1 } }$ , Qingnan Huang1, Ziying Zeng1, Hongyang Zhang1 1. School of Mathematics and Systems Science, Guangdong Polytechnic Normal University, Guangzhou 510665, P. R. China E-mail: zhanghongyang $@$ gpnu.edu.cn

Abstract: We study a longitudinal fuzzy variable parameter model of Mars probe using sector nonlinearity. Compared with the traditional longitudinal dynamic model, we overcome the shortcoming of the sharp increase in the number of fuzzy rules when the traditional T-S fuzzy model describes time-varying system and reduce the complexity of the model by means of linearization. Then we design a full state feedback and a dynamical output feedback gain-scheduling controllers based on the quadratic Lyapunov stability theorem for the Mars probe’s entry phase. Finally, the simulation results from Matlab are used to demonstrate the superiority of the model.

Key Words: Fuzzy variable parameter model, Sector nonlinearity, Gain-scheduling controller

# 1 Introduction

Mars entry, descent, and landing are fraught with systems engineering challenges[1, 2]. One of the challenges is a Mars entry accurate dynamics modeling which has larger uncertainties in physical and aerodynamic parameters of entry vehicles after a long-time flight. The dynamics model of Mars’ entry into the atmosphere is the prerequisite and foundation for subsequent work, and the accuracy of modeling will not only affect the correctness of the simulation results, but also the accuracy and safety of landing. The main difficulty of Mars entry accurate dynamics modeling comes from the fact that there is very little observable information about the upper atmosphere of Mars and the large uncertainties in the relevant aerodynamic parameters after a long flight. The proposed of fuzzy control theory provides an effective theoretical support for establishing an accurate dynamics model, but most of the current research focuses on fuzzy systems with linear time-invariant subsystems, which are relatively limited when considering the time-varying characteristics of the system. The limitations[3] emanate from (a) “rule explosion” issue and (b) “approximate” description of time-varying properties. As Mars environment has significant time-varying characteristics, it is necessary to introduce time-varying parameters as condition variables into fuzzy rules, which is bound to increase the number of fuzzy rules. Besides, the introduction of time-varying parameters will bring more conservatism because the T-S fuzzy model is an approximate description of the original nonlinear dynamics.

Mars atmospheric entry trajectory planning is one of the key technologies for future Mars landing missions, which is essentially solving an optimal control problem with complex states and boundary constraints. Previous generations have done a lot of work in this area, such as pseudo-spectral methods[4], trajectory optimization method[5], novel Terminal Sliding Mode Control[6], and achieved good results. In general, Mars atmospheric entry guidance methods can be divided into two categories, reference-trajectory tracking guidance[7] and prediction-correction guidance[8]. In the former approach, the optimal reference trajectory is planned in advance based on specific performance metrics and constraints, and then a controller is designed to track the trajectory. In the latter approach, the error between the predicted state variables and the desired terminal state is used as feedback to continuously adjust the tracking error.

To solve the above proposed modeling problem, we have the idea of using sector nonlinearity[9] in longitudinal fuzzy variable parameter model construction which is reasonable as variables of physical systems are always bounded. This method is important for practical applications because it always leads to the reduction of the number of model rules, which reduces the effort for analysis and design of control systems. The main work of this paper is to solve the problem of sharp increase in the number of fuzzy rules and large conservativeness of the system when the traditional T-S fuzzy model is introduced with time-varying parameters. This work will be present by a Mars entry accurate dynamics modeling. Based on the Mars atmospheric entry guidance methods, reference-trajectory tracking guidance and prediction-correction guidance, a full state feedback gainscheduling controller and a dynamical output feedback gainscheduling controller based on the Mars entry dynamics model will be designed. The numerical simulation work by Matlab provides the scientific guarantee for our work.

The paper is organized as follows: Section2 establishes the longitudinal fuzzy variable parameter model by sector nonlinearity. Section3 analyzes the stability of the system based on the quadratic Lyapunov stability theorem. Section4 designs parameter-dependent full-state feedback and dynamic output feedback gain-scheduling controllers. Section5 presents the simulation results of the system. Section6 summarizes the conclusions of this paper.

# 2 Modeling

# 2.1 Longitudinal dynamic model of Mars probe

The longitudinal dynamic model of Mars probe[10] is:

$$
\left\{ \begin{array} { l } { { \dot { r } = v \sin \gamma , } } \\ { { \dot { v } = - \displaystyle \frac { D ^ { * } } { \mathrm { m } } - \mathrm { g } \sin \gamma , } } \\ { { \dot { \gamma } = \displaystyle \frac { L ^ { * } } { \mathrm { m } v } \cos \phi - \left( \displaystyle \frac { \mathrm { g } } { v } - \displaystyle \frac { v } { r } \right) \cos \gamma . } } \end{array} \right.
$$

where $r$ denotes the distance between Mars probe and Mars rcentroid; $v$ denotes the speed of the probe and $\gamma$ is the flight path angle (in radians); m is the mass of the probe; $\mathrm { g }$ is the gravity constant of Mars; $\phi$ is bank angle of the probe (in radians); $D ^ { * }$ is aerodynamic drag and $L ^ { * }$ is aerodynamic lift. $D ^ { * }$ Dand $L ^ { * }$ Lcan be measured online according to the D Lfollowing formulas:

$$
D ^ { * } = \frac { \mathrm { C _ { D } s } \rho v ^ { 2 } } { 2 } , L ^ { * } = \frac { \mathrm { C _ { L } s } \rho v ^ { 2 } } { 2 } ,
$$

where $\mathrm { C _ { D } = 1 . 3 4 }$ is drag coefficient; $\mathrm { C _ { L } = 0 . 3 2 }$ is lift co-.efficient; s is reference area of Mars probe; $\rho$ .is atmospheric ρdensity of Mars. Because the Mars atmospheric density is unstable and the velocity of the probe changes at any time, $D ^ { * }$ and $L ^ { * }$ is time-varying.

# 2.2 Longitudinal fuzzy variable parameter model Define:

$$
\begin{array} { r } { x _ { 1 } = \displaystyle \frac { r } { \mathrm { r _ { 0 } } } , \quad x _ { 2 } = \displaystyle \frac { v } { \sqrt { \mathrm { g r _ { 0 } } } } , \quad x _ { 3 } = \gamma , } \\ { D = \displaystyle \frac { D ^ { * } ( v , \rho ) } { x _ { 2 } \mathrm { m g } } , \quad L = \frac { L ^ { * } ( v , \rho ) } { x _ { 2 } \mathrm { m g } } , \quad u = \cos \phi . } \end{array}
$$

where $\mathrm { r _ { 0 } }$ is Mars radius. We get the following dimensionless model:

$$
\left\{ \begin{array} { l l } { \dot { x } _ { 1 } = x _ { 2 } \sin x _ { 3 } , } \\ { \dot { x } _ { 2 } = - D x _ { 2 } - \sin x _ { 3 } , } \\ { \dot { x } _ { 3 } = L u - \frac { x _ { 1 } - x _ { 2 } ^ { 2 } } { x _ { 1 } ^ { 2 } x _ { 2 } } \cos x _ { 3 } x _ { 1 } . } \end{array} \right.
$$

define:

$$
z _ { 1 } = \sin x _ { 3 } , z _ { 2 } = \sin x _ { 3 } , z _ { 3 } = { \frac { x _ { 1 } - x _ { 2 } ^ { 2 } } { x _ { 1 } ^ { 2 } x _ { 2 } } } \cos x _ { 3 } ,
$$

where $x _ { 1 } \in ( r _ { 1 } , r _ { 2 } ) , x _ { 2 } \in ( v _ { 1 } , v _ { 2 } ) , x _ { 3 } \in ( - \alpha , \alpha ) , ( 0 \leq \alpha <$ $\frac { \pi } { 2 }$ x r , r , x v , v , x). The model(2) can be written as:

$$
\left\{ \begin{array} { l l } { \dot { x } _ { 1 } = z _ { 1 } x _ { 2 } , } \\ { \dot { x } _ { 2 } = - D x _ { 2 } - z _ { 2 } , } \\ { \dot { x } _ { 3 } = L u - z _ { 3 } x _ { 1 } , } \end{array} \right.
$$

replace $z _ { 1 } \sim z _ { 3 }$ with T-S fuzzy model[11–14] representaz ztion. Since max $z _ { 1 } = a _ { 1 }$ and min $z _ { 1 } = a _ { 2 }$ , $z _ { 1 }$ can be written as

$$
z _ { 1 } = \sum _ { l = 1 } ^ { 2 } M _ { l } ( z _ { 1 } ) a _ { l } .
$$

The membership functions, $M _ { 1 } ( z _ { 1 } )$ and $M _ { 2 } ( z _ { 1 } )$ , are obtained from the property of $M _ { 1 } ( z _ { 1 } ) + M _ { 2 } ( z _ { 1 } ) = 1$ . Fig.1 M z Mshows the membership functions, that is,

$$
M _ { 1 } ( z _ { 1 } ) = \frac { z _ { 1 } - a _ { 2 } } { a _ { 1 } - a _ { 2 } } , M _ { 2 } ( z _ { 1 } ) = \frac { a _ { 1 } - z _ { 1 } } { a _ { 1 } - a _ { 2 } } .
$$

![](images/0e40db414ba6f6892005008ad2d7b15faf1d15b16ed3e9fb755fdf7c639ec334.jpg)  
Fig. 1: Membership functions of $z _ { 1 }$ .

![](images/57d43f8f02e89ecf4a57f782f0d735cb413232fc766a88467b37c1d59bb16bc2.jpg)  
Fig. 2: sin $x _ { 3 }$ and its sector.

Fig.2 shows $z _ { 2 } ~ = ~ \sin x _ { 3 }$ and its local sector, we can find the sector $\left[ b _ { 2 } , b _ { 1 } \right]$ xthat consists of two lines $b _ { 1 } x _ { 3 }$ and $b _ { 2 } x _ { 3 }$ , b , bwhere the slopes are $b _ { 1 } = 1$ and $b _ { 2 } = { \frac { \sin \alpha } { \alpha } }$ b x b xsin α . Therefore, we represent $z _ { 2 }$ as follows:

$$
z _ { 2 } = \sum _ { m = 1 } ^ { 2 } N _ { m } ( z _ { 2 } ) b _ { m } x _ { 3 } .
$$

The membership functions, $N _ { 1 } ( z _ { 2 } )$ and $N _ { 2 } ( z _ { 2 } )$ , are obtained from the property of $N _ { 1 } ( z _ { 2 } ) + N _ { 2 } ( z _ { 2 } ) = 1$ . Fig.3 N z Nshows the membership functions, that is,

$$
\begin{array} { r l } & { N _ { 1 } ( z _ { 2 } ) = \left\{ \begin{array} { l l } { 1 , } & { z _ { 2 } = 0 , } \\ { \frac { z _ { 2 } - b _ { 2 } \arcsin ( z _ { 2 } ) } { ( b _ { 1 } - b _ { 2 } ) \arcsin ( z _ { 2 } ) } , } & { \mathrm { o t h e r w i s e } , } \end{array} \right. } \\ & { N _ { 2 } ( z _ { 2 } ) = \left\{ \begin{array} { l l } { 0 , } & { z _ { 2 } = 0 , } \\ { \frac { b _ { 1 } a r c s i n ( z _ { 2 } ) - z _ { 2 } } { ( b _ { 1 } - b _ { 2 } ) a r c s i n ( z _ { 2 } ) } , } & { \mathrm { o t h e r w i s e } . } \end{array} \right. } \end{array}
$$

![](images/ab046d8e207ebedcca026543ddeea68bb77371a2d881cf1649bb9bb20468ce4b.jpg)  
Fig. 3: Membership functions of $z _ { 2 }$ .

![](images/782b0c642f30c53504cbdded7282abad039a1d5d819da9a6101eefc0f684fae6.jpg)  
Fig. 4: Membership functions of $z _ { 3 }$ .

Consider $z _ { 3 }$ , since max $z _ { 3 } ~ = ~ c _ { 1 }$ and $\operatorname* { m i n } z _ { 3 } = c _ { 2 }$ , we replace $z _ { 3 }$ z zin the same way as the $z _ { 1 }$ case:

$$
z _ { 3 } = \sum _ { n = 1 } ^ { 2 } Q _ { n } ( z _ { 3 } ) c _ { n } .
$$

The membership functions, $Q _ { 1 } ( z _ { 3 } )$ and $Q _ { 2 } ( z _ { 3 } )$ , are obtained from the property of $Q _ { 1 } ( z _ { 3 } ) + Q _ { 2 } ( z _ { 3 } ) = 1$ . Fig.4 Q z Qshows the membership functions, that is,

$$
Q _ { 1 } ( z _ { 3 } ) = \frac { z _ { 3 } - c _ { 2 } } { c _ { 1 } - c _ { 2 } } , Q _ { 2 } ( z _ { 3 } ) = \frac { c _ { 1 } - z _ { 3 } } { c _ { 1 } - c _ { 2 } } .
$$

From (4) to (6), we construct the following longitudinal T-S fuzzy model for Mars probe.

$$
\begin{array} { l } { \displaystyle \left[ \begin{array} { l } { \overline { { x } } _ { 1 } } \\ { \overline { { x } } _ { 2 } } \\ { \overline { { x } } _ { 3 } } \end{array} \right] = \sum _ { l = 1 } ^ { 2 } \sum _ { m = 1 } ^ { 2 } \sum _ { n = 1 } ^ { 2 } M _ { l } ( z _ { 1 } ) N _ { m } ( z _ { 2 } ) Q _ { n } ( z _ { 3 } ) } \\ { \displaystyle \times \left\{ \left[ \begin{array} { l l l } { 0 } & { a _ { l } } & { 0 } \\ { 0 } & { - D } & { - b _ { m } } \\ { - c _ { n } } & { 0 } & { 0 } \end{array} \right] \left[ \begin{array} { l } { x _ { 1 } } \\ { x _ { 2 } } \\ { x _ { 3 } } \end{array} \right] + \left[ \begin{array} { l } { 0 } \\ { D } \\ { L } \end{array} \right] u \right\} } \\ { \displaystyle = \sum _ { l = 1 } ^ { 2 } \sum _ { m = 1 } ^ { 2 } \sum _ { n = 1 } ^ { 2 } M _ { l } ( z _ { 1 } ) N _ { m } ( z _ { 2 } ) Q _ { n } ( z _ { 3 } ) } \\ { \displaystyle \times \left\{ A _ { l m n } x + B _ { l m n } u \right\} } \end{array}
$$

Select Mars atmosphere density as a time-varying parameter. The summations in (7) can be aggregated as one summation:

$$
\stackrel { \cdot } { x } = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left\{ A _ { i } ( \rho ) x + B _ { i } ( \rho ) u \right\} ,
$$

where

$$
\left\{ \begin{array} { l l } { \ h _ { i } ( z ) = \sum _ { l = 1 } ^ { 2 } \sum _ { m = 1 } ^ { 2 } \sum _ { n = 1 } ^ { 2 } M _ { l } ( z _ { 1 } ) N _ { m } ( z _ { 2 } ) Q _ { n } ( z _ { 3 } ) , } \\ { A _ { i } ( \rho ) = A _ { l m n } ( \rho ) , } \\ { B _ { i } ( \rho ) = B _ { l m n } ( \rho ) , } \\ { i = n + 2 ( m - 1 ) + 4 ( l - 1 ) . } \end{array} \right.
$$

The longitudinal dynamic model of Mars probe is transformed into the following fuzzy variable parameter model

$$
\left\{ \begin{array} { l } { \dot { x } = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left\{ A _ { i } ( \rho ) x + B _ { i } ( \rho ) u \right\} , } \\ { y = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left\{ C _ { i } ( \rho ) x + D _ { i } ( \rho ) u \right\} , } \end{array} \right.
$$

where, $z = \left[ z _ { 1 } , z _ { 2 } , z _ { 3 } \right] ^ { T }$ is premise variable; $x$ is the state vector; $u \in R$ , z , zis the input vector; $y$ xis the output vector; $A _ { i } ( \rho ) , B _ { i } ( \rho ) , C _ { i } ( \rho )$ and $D _ { i } ( \rho )$ yare function matrices with A ρ , B ρ , C ρproper dimension; $\rho ( t )$ D ρis a bounded time-varying parameρ tter that can be measured online. Fuzzy variable parameter model(9) has 8 rules:

# Rule i:

If $z _ { 1 } \in F _ { i 1 }$ , $z _ { 2 } \in F _ { i 2 }$ , $z _ { 3 } \in F _ { i 3 }$ , then

$$
\left\{ \begin{array} { l } { \dot { x } = A _ { i } ( \rho ) x + B _ { i } ( \rho ) u , } \\ { y = C _ { i } ( \rho ) x + D _ { i } ( \rho ) u . } \end{array} \right.
$$

Where, $z _ { 1 } , z _ { 2 } , z _ { 3 }$ are premise variables,

$$
A _ { i } ( \rho ) = A _ { l m n } ( \rho ) = \left[ \begin{array} { c c c } { { 0 } } & { { a _ { l } } } & { { 0 } } \\ { { 0 } } & { { - D ( \rho ) } } & { { - b _ { m } } } \\ { { - c _ { n } } } & { { 0 } } & { { 0 } } \end{array} \right] ,
$$

$$
B _ { 1 } ( \rho ) = B _ { 2 } ( \rho ) = \ldots = B _ { 8 } ( \rho ) = { \left[ \begin{array} { l } { 0 } \\ { 0 } \\ { L ( \rho ) } \end{array} \right] } .
$$

L ρThe corresponding generalized form of the fuzzy variable parameter system (9) is as follow :

$$
\left\{ \begin{array} { l l } { \dot { x } = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left( A _ { i } ( \rho ) x + B _ { i } ^ { d } ( \rho ) d + B _ { i } ^ { u } ( \rho ) u \right) , } \\ { e = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left( C _ { i } ^ { e } ( \rho ) x + D _ { i } ^ { e d } ( \rho ) d + D _ { i } ^ { e u } ( \rho ) u \right) , } \\ { y = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) \left( C _ { i } ^ { y } ( \rho ) x + D _ { i } ^ { y d } ( \rho ) d \right) , } \end{array} \right.
$$

where, $d$ represents external interference; $e$ represents evalduation output; $y$ erepresents measurement output. Other parameters are the same as system (9).

# 3 Stability Analysis

The quadratic Lyapunov function is widely used in theoretical analysis and present system controller design because of its simple form[15–18]. In this section, the stability analysis of fuzzy variable parameter systems are obtained by using the quadratic Lyapunov stability theorem.

Without considering the input, output and interference of the system, we analyze the stability of the open-loop system:

$$
\dot { x } = \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) A _ { i } ( \rho ) x
$$

Theorem (3.1) can be readily obtained via the Lyapunov stability theory. According to convex optimization theory, Stephen Boyd[19] gave a solution with linear matrix inequality solvers in the case of polytopic parameter dependence. Based on this idea, the stability analysis results of a fuzzy variable parameter system with 16 linear matrix inequalities can be obtained.

Theorem 3.1 The continuous system (11) is globally asymptotically stable if there exists a common positive definite matrix $P ,$ for each $\rho \in \Omega ^ { v }$ , satisfying

$$
A _ { i } ^ { T } ( \rho ) P + P A _ { i } ( \rho ) < 0 , i = 1 , 2 , . . . , 8 ,
$$

where $\Omega ^ { v }$ represents a vertex set of convex set $\Omega$ .

Lyapunov stability theory has made a great contribution to the stability analysis of the system, but considering the complex environment of the Mars atmosphere, it is difficult to obtain a numerical solution for the system with the atmospheric density as a time-varying parameter, which poses a great challenge for the practical application of the theory. The emergence of convex optimization theory brings a powerful theoretical weapon to solve this difficult problem and brings great convenience to the simulation process of probe entry into the atmosphere, which makes the simulation process possible.

# 4 Controller Design

# 4.1 Full state feedback gain-scheduling controller

Consider the longitudinal fuzzy variable parameter model with the following form:

$$
\left\{ \begin{array} { l l } { \dot { x } = \displaystyle \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) [ A _ { i } ( \rho ) x + B _ { i } ^ { d } ( \rho ) d + B _ { i } ^ { u } ( \rho ) u ] , } \\ { e = \displaystyle \sum _ { i = 1 } ^ { 8 } h _ { i } ( z ) [ C _ { i } ^ { e } ( \rho ) x + D _ { i } ^ { e d } ( \rho ) d + D _ { i } ^ { e u } ( \rho ) u ] , } \end{array} \right.
$$

where, $u \in \textbf { R }$ is control input; $d \in \textbf { R }$ is interference input; $e \in \textbf { R }$ dis evaluation output. The function matrices $A _ { i } ( \rho ) , B _ { i } ^ { d } ( \rho ) , B _ { i } ^ { u } ( \rho ) , C _ { i } ^ { e } ( \rho ) , D _ { i } ^ { e d } ( \rho ) , D _ { i } ^ { e u } ( \rho )$ are affine A ρ , Bwith respect to $\rho$ , B ρ , C ρ , D ρ , D ρ, which satisfy the following requirements: $\begin{array} { r l } & { A _ { i } ( \rho ) \overset { \cdot } { = } A _ { i 0 } \overset { \cdot } { + } A _ { i 1 } \rho ; \quad B _ { i } ^ { d } ( \overset { \cdot } { \rho } ) = B _ { i 0 } ^ { d } + \bar { B _ { i 1 } ^ { d } } \rho ; \quad B _ { i } ^ { u } ( \rho ) = } \\ & { B _ { i 0 } ^ { u } + B _ { i 1 } ^ { u } \rho ; \quad C _ { i } ^ { e } ( \rho ) = C _ { i 0 } ^ { e } + C _ { i 1 } ^ { e } \rho ; } \\ & { D _ { i } ^ { e d } ( \rho ) = D _ { i 0 } ^ { e d } + D _ { i 1 } ^ { e d } \rho ; \quad D _ { i } ^ { e u } ( \rho ) = D _ { i 0 } ^ { e u } + D _ { i 1 } ^ { e u } \rho . } \end{array}$

We consider the following form of fuzzy controller:

$$
u = \sum _ { i = 1 } ^ { 8 } h _ { i } K _ { i } ( \rho ) x ,
$$

here, $K _ { i } ( \rho ) = \sum _ { j = 0 } ^ { 1 } K _ { i j } \rho _ { j }$ and $K _ { i } ^ { T } ( \rho ) \in \bf R ^ { 3 }$ . Substituting (14) into (13),we obtain:

$$
\begin{array} { r } { \left\{ \begin{array} { l } { \dot { x } = ( A _ { h \rho } + B _ { h \rho } ^ { d } K _ { h \rho } ) x + B _ { h \rho } ^ { d } d , } \\ { e = ( C _ { h \rho } ^ { e } + D _ { h \rho } ^ { e u } K _ { h \rho } ) x + D _ { h \rho } ^ { e d } d , } \end{array} \right. } \end{array}
$$

$$
A _ { h \rho } = A _ { 1 \rho } + \sum _ { i = 2 } ^ { 8 } h _ { i } \tilde { A } _ { i \rho } , \quad \tilde { A } _ { i \rho } = A _ { i \rho } - A _ { 1 \rho } .
$$

In reference[3], the author provides an idea for the design of states feedback controller. For (15), to ensure a relatively low conservativeness of the system, the quadratic terms $B _ { h \rho } ^ { d } K _ { h \rho }$ of $h$ and $\rho$ cannot be handled directly using tradi-B K h ρtional methods, we use Full block S-procedure theorem[20] twice to separate $h$ and $\rho$ respectively. There is such a theorem:

Theorem 4.1 For a positive confirmed scalar $\gamma ,$ if there exist a positive definite matrix ${ \cal P } \in \mathrm { { \bf ~ S } _ { + } ^ { 3 } }$ γ, a constant matrix $U _ { i j } ~ \in ~ { \bf R } ^ { 1 \times 3 }$ P, and two symmetric matrices $\begin{array} { r l } { \Pi _ { 1 } } & { { } = } \end{array}$ ΠT1,12 U\$Π1,11 Π1,12 Π1,22 , $\Pi _ { 2 } = { \left[ \begin{array} { l l } { \Pi _ { 2 , 1 1 } } & { \Pi _ { 2 , 1 2 } } \\ { } & { } \\ { \Pi _ { 2 , 1 2 } ^ { T } } & { \Pi _ { 2 , 2 2 } } \end{array} \right] }$ , for each $\rho \in \Omega ^ { v }$ satisfying

$$
\begin{array} { r } { \left[ \begin{array} { c c } { \Pi _ { 2 , 1 1 } + \Pi _ { 1 } } & { \Pi _ { 2 , 1 2 } } \\ { \Pi _ { 2 , 1 2 } ^ { T } } & { \Pi _ { 2 , 2 2 } } \end{array} \right] + \tilde { M } < 0 } \\ { \left[ \begin{array} { c c } { I _ { 5 } } \\ { H _ { i } \bigotimes I _ { 5 } } \end{array} \right] ^ { T } \left[ \begin{array} { c c } { \Pi _ { 1 , 1 1 } } & { \Pi _ { 1 , 1 2 } } \\ { \Pi _ { 1 , 1 2 } ^ { T } } & { \Pi _ { 1 , 2 2 } } \end{array} \right] \left[ \begin{array} { c c } { I _ { 5 } } \\ { H _ { i } \bigotimes I _ { 5 } } \end{array} \right] \geq 0 } \\ { \Pi _ { 1 , 2 2 } < 0 } \\ { \left[ \begin{array} { c c } { I _ { 4 0 } } \\ { \rho \bigotimes I _ { 4 0 } } \end{array} \right] ^ { T } \left[ \Pi _ { 2 , 1 1 } } & { \Pi _ { 2 , 1 2 } \right] \left[ \begin{array} { c c } { I _ { 4 0 } } \\ { \rho \bigotimes I _ { 4 0 } } \end{array} \right] \geq 0 } \end{array}
$$

where

$$
i = 1 , 2 , . . . 8 , j = 0 , 1 , X = P ^ { - 1 } ,
$$

$$
H = { \left[ \begin{array} { l } { h _ { 2 } } \\ { h _ { 3 } } \\ { \vdots } \\ { h _ { 8 } } \end{array} \right] } , H _ { 1 } = { \left[ \begin{array} { l } { 0 } \\ { 0 } \\ { \vdots } \\ { 0 } \end{array} \right] } , H _ { 2 } = { \left[ \begin{array} { l } { 1 } \\ { 0 } \\ { \vdots } \\ { 0 } \end{array} \right] } , \cdots , H _ { 8 } = { \left[ \begin{array} { l } { 0 } \\ { 0 } \\ { \vdots } \\ { 1 } \end{array} \right] } ,
$$

$$
\tilde { M } = \mathrm { H e } \left[ \begin{array} { c c c c c c c } { A _ { 1 0 } X } & { B _ { 1 0 } ^ { d } } & { 0 } & { \cdots } & { \tilde { A } _ { 8 1 } X } & { \tilde { B } _ { 8 1 } ^ { d } } & { 0 } \\ { 0 } & { \frac { - \gamma } { 2 } } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } \\ { C _ { 1 0 } ^ { e } X } & { D _ { 1 0 } ^ { d } } & { \frac { - \gamma } { 2 } } & { \cdots } & { \tilde { C } _ { 8 1 } ^ { e } X } & { \tilde { D } _ { 8 1 } ^ { d } } & { 0 } \\ { - \frac { \gamma } { 0 } - - \frac { \gamma } { 0 } - \frac { - \gamma } { 0 } - \cdots - \frac { \gamma } { 0 } - - \frac { - \gamma } { 0 } - \frac { - \gamma } { 0 } - \frac { - \gamma } { 0 } } & { 0 } & { 0 } \\ { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } \\ { 0 } & { 0 } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } \end{array} \right]
$$

$$
+ \mathrm { H e } \left[ \begin{array} { c c c c c c c } { B _ { 1 0 } ^ { u } U _ { 1 0 } } & { 0 } & { 0 } & { \cdots } & { B _ { 1 0 } ^ { u } \tilde { U } _ { 8 1 } } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } \\ { D _ { 1 0 } ^ { u } U _ { 1 0 } } & { 0 } & { 0 } & { \cdots } & { D _ { 1 0 } ^ { u } \tilde { U } _ { 8 1 } } & { 0 } & { 0 } \\ { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } \\ { \tilde { B } _ { 8 1 } ^ { u } U _ { 1 0 } } & { 0 } & { 0 } & { \cdots } & { \tilde { B } _ { 8 1 } ^ { u } \tilde { U } _ { 8 1 } } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } \\ { \tilde { D } _ { 8 1 } ^ { u } U _ { 1 0 } } & { 0 } & { 0 } & { \cdots } & { \tilde { D } _ { 8 1 } ^ { u } \tilde { U } _ { 8 1 } } & { 0 } & { 0 } \end{array} \right]
$$

Then system (15) can be controlled by the following state feedback gain-scheduling controller:

$$
u = \sum _ { i = 1 } ^ { 8 } h _ { i } \left( \sum _ { j = 0 } ^ { 1 } U _ { i j } P \rho _ { j } \right) x .
$$

The proof of this theory is the same as it in reference[3] , therefore it is omitted here. $U _ { i j }$ and $P$ can be obtained by solving the inequalities (16) $\sim$ P(20). Theorem (4.1) gives a design method for a full-state feedback controller that depends on the affiliation function $h$ and the time-varying parameter $\rho$ h. The online measurable parameter $\rho$ updates the gain of the controller in real time, so that the current parameters of the controller match the system.

# 4.2 Dynamical output feedback gain-scheduling controller

Considering the practical application of Mars probe, we design a dynamical output feedback gain-scheduling controller which only needs part of information about the system state in this section. Consider the longitudinal fuzzy variable parameter model with the following form:

$$
\left\{ \begin{array} { l l } { \dot { x } = A _ { h \rho } x + B _ { h \rho } ^ { d } d + B _ { h \rho } ^ { u } u , } \\ { e = C _ { h \rho } ^ { e } x + D _ { h \rho } ^ { e d } d + D _ { h \rho } ^ { e u } u , } \\ { y = C _ { h \rho } ^ { y } x + D _ { h \rho } ^ { y d } d , } \end{array} \right.
$$

where, $\boldsymbol { y } \in \mathbf { R } ^ { 3 }$ is the measurement output of the system, The y ∈function matrices $A _ { h \rho } , B _ { h \rho } ^ { d } , B _ { h \rho } ^ { u } , C _ { h \rho } ^ { e } , D _ { h \rho } ^ { e u } , D _ { h \rho } ^ { e d } , C _ { h \rho } ^ { y } , D _ { h \rho } ^ { y d }$ are affine with respect to $\rho$ . Other parameters are the same ρas (13). Based on the bounded real lemma[21] and the full block multipliers[20], the following form of dynamic output feedback controller can be designed:

$$
\left\{ \begin{array} { l l } { \Dot { x _ { c } } = A _ { c } x _ { c } + B _ { c } y , } \\ { { u } = C _ { c } x _ { c } + D _ { c } y , } \end{array} \right.
$$

where, $x _ { c } \in \mathbf { R } ^ { 3 }$ is the statement of controller. $A _ { c } , B _ { c } , C _ { c }$ and $D _ { c }$ x A , B , Care unknowed functions about membership function $H$ Dand time-varying parameter $\rho$ . In reference[3], the author provides an idea for the design of dynamical output feedback controller. We will design a dynamical output feedback gainscheduling controller with this idea. For (22), there is such a theorem:

Theorem 4.2 For a confirmed scalar $\gamma _ { i }$ , if there exist matrixing functions $\hat { A } ^ { c } \in \mathbf { R } ^ { \tilde { 3 } \times 3 } , \hat { B } ^ { c } \in \mathbf { R } ^ { 3 \times 3 } , \hat { C } ^ { c } \in \mathbf { R } ^ { 1 \times 3 }$ , constant matrix $\hat { D } ^ { c } \in { \bf R } ^ { 1 \times 3 }$ , B , C, positive definite matrices $X , Y \in$ $\mathbf { S } _ { + } ^ { 3 }$ and two symmetric matrices $\begin{array} { r l r } { \Pi _ { 1 } } & { { } = } & { \bigg [ \Pi _ { 1 , 1 1 } \quad \Pi _ { 1 , 1 2 } \bigg ] , } \\ { \Pi _ { 1 , 1 2 } } & { { } } & { \Pi _ { 1 , 2 2 } \bigg ] , } \end{array}$

$$
\begin{array} { r } { [ \begin{array} { c c } { [ \mathrm { I I } _ { 2 , 1 1 } + \mathrm { I I } _ { 1 } + \mathrm { I I } _ { 1 } , \mathrm { I I } _ { 2 , 1 2 } ] } \\ { \Pi _ { 2 , 1 2 } ^ { T } } & { \Pi _ { 2 , 2 2 } } \end{array} ] + \hat { M } < 0 } \\ { [ \begin{array} { c c } { [ \begin{array} { c c } { I _ { 8 } } \\ { I _ { 1 } } \end{array} ] ^ { T } [ \Pi _ { 1 , 1 1 } } & { \Pi _ { 1 , 1 2 } ] } \\ { [ \begin{array} { c c } { I _ { 1 } \otimes I _ { 8 } } \end{array} ] ^ { T } [ \Pi _ { 1 , 1 2 } } & { \Pi _ { 1 , 1 2 } ] } \end{array} ] ^ { T } [ \begin{array} { c } { I _ { 8 } } \\ { i \otimes \bar { M } _ { \beta } \bar { I } _ { 8 } } \end{array} ] \gtrsim 0 } \\ { [ \begin{array} { c c } { \Pi _ { 2 , 2 4 } } \\ { \rho \otimes \bar { I } _ { 6 4 } } \end{array} ] ^ { T } [ \Pi _ { 2 , 1 1 } } & { \Pi _ { 2 , 1 2 } ] ^ { T } [ \begin{array} { c } { [ \begin{array} { c } { I _ { 1 4 } } \\ { \bar { I } _ { 6 } \bar { 4 } } \end{array} ] } \\ { [ \begin{array} { c } { [ \begin{array} { c } { I _ { 2 } } \\ { 2 , 1 2 } \end{array} ] } \end{array} ] } \end{array} ] [ \begin{array} { c } { \hat { F } _ { 1 , 4 } } \\ { [ \begin{array} { c } { \hat { F } _ { 2 , 4 } } \\ { \hat { F } _ { 2 , 5 } } \end{array} ] } \end{array} ] \geq 0 } \\  [ \begin{array} { c c } { \Pi _ { 2 , 1 3 } } &  [ \begin{array} { c } { [ \begin{array} { c } { \mathrm { I I } _ { 2 , 1 3 } } \end{array} ] } \\  [ \beginarray \end{array} \end{array} \end{array}
$$

where $i = 1 , 2 , . . . 8$

# 5 Simulation

Select parameters $\begin{array} { l c l c c l } { { C ^ { * } } } & { { = } } & { { 1 . 3 4 ; D ^ { * } } } & { { = } } & { { 0 . 3 2 ; s } } & { { = } } & { { } } \end{array}$ $1 8 . 9 \mathrm { { m ^ { 2 } } ; \mathrm { { m } = 2 9 2 0 \mathrm { { k g } ; \mathrm { { g } = 3 . 7 1 \mathrm { { m } / \mathrm { { s } ^ { 2 } } } } } } }$ D . s. Combined with the . . /reference data, using convex optimization theory, there are 16 linear matrix inequalities in Formula (12).

The gain matrices required to design the controller (21) can be obtained by solving the linear matrix inequalities (16) ${ \sim } ( 2 0 )$ . As we know, the actual atmospheric density changes at all times, so it is more realistic to take the time-varying characteristics of atmospheric density into account. Substitute the controller (21) which has been solved into system (15), and get the result shown in Fig.5 and Fig.6. From the simulation results, it can be seen that the probe can reach the supersonic parachute opening altitude (about $1 1 \mathrm { k m }$ altitude) within 3 minutes and the speed can be reduced to 400 $\mathrm { m / s }$ , which provides enough advantage for the second stage of precision landing.

# 5.1 Simulation about full state feedback controller

$$
\begin{array} { r } { \hat { M } = \mathrm { H e } \left[ \begin{array} { c c c c c c c c c } { A _ { 1 0 } X } & { A _ { 1 0 } } & { B _ { 1 0 } ^ { d } } & { 0 } & { \cdots \tilde { A } _ { 8 1 } X } & { \tilde { A } _ { 8 1 } } & { \tilde { B } _ { 8 1 } ^ { d } } & { 0 } \\ { 0 } & { Y A _ { 1 0 } } & { Y B _ { 1 0 } ^ { d } } & { 0 } & { \cdots } & { 0 } & { Y \tilde { A } _ { 8 1 } Y \tilde { B } _ { 8 1 } ^ { d } } & { 0 } \\ { 0 } & { 0 } & { \frac { - 2 } { 2 } } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } & { 0 } \\ { C _ { 1 0 } ^ { e } X } & { C _ { 1 0 } ^ { e } } & { D _ { 1 0 } ^ { e d } } & { \frac { - 2 } { 2 } } & { \cdots } & { \tilde { C } _ { 8 1 } ^ { e } X } & { \tilde { C } _ { 8 1 } ^ { e } } & { \tilde { D } _ { 8 1 } ^ { e d } } & { 0 } \\ { 0 } & { 0 } & { 0 } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } & { 0 } \\ { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } & { \vdots } \\ { 0 } & { 0 } & { 0 } & { 0 } & { \cdots } & { 0 } & { 0 } & { 0 } & { 0 } \end{array} \right] } \end{array}
$$

$$
\begin{array} { r }  \{ \begin{array} { l l } { \frac { B _ { 1 } ^ { 0 } \tilde { C } _ { 2 2 } ^ { \prime } } { A _ { 1 } ^ { 0 } \omega _ { 2 } ^ { \prime } } \frac { B _ { 1 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } } & { 0 , } \\ { \frac { A _ { 1 } ^ { 0 } \tilde { C } _ { 2 1 } ^ { \prime } } { A _ { 1 } ^ { 0 } \omega _ { 2 } ^ { \prime } } \frac { B _ { 1 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } \frac { B _ { 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { B _ { 2 } ^ { \prime } \omega _ { 2 } ^ { \prime } } } & { 0 , } \\  + \ln ( \frac { \partial _ { 1 } ^ { 2 } \tilde { C } _ { 2 2 } ^ { \prime } \tilde { C } _ { 2 2 } ^ { \prime } } { A _ { 1 } ^ { 0 } \omega _ { 2 } ^ { \prime } } \frac  B _ { 2 } ^  \prime  \end{array} \end{array}
$$

Then system (22) can be controlled by the dynamical output feedback gain-scheduling controller (23).

It gives a design method for a dynamic output feedback gainscheduling controller for a fuzzy variable parameter system. Compared with the full state feedback gain-scheduling controller, the dynamic output feedback controller does not require the full information of the system state, which is more feasible in practical applications.

![](images/58a96a3e77023c79e542b01e3cfcb3d5e560833342bb8ecd0a10bc519862f02b.jpg)  
Fig. 5: State- $\cdot r$ of system r(15) under state feedback controller.

![](images/b9424b3017a8fedeb76b1f6ac7a4b1a7024b3276431066e8cb7ed3e4d6b87f2f.jpg)  
Fig. 6: State- $v$ of system v(15) under state feedback controller.

Through the comparative analysis, we can draw the following conclusions: the state feedback controller can make the closed-loop system asymptotically stable in a shorter time, which is convenient for the realization of the system.

# 5.2 Simulation about dynamical output feedback controller

For the system (22), the dynamical output feedback controller (23) is designed according to the theorem (4.2). The gain matrix of controller (23) can be obtained by solving linear matrix inequalities (24) $\sim$ (29). Fig.7 and Fig.8 show the altitude error and velocity error in trajectory tracking respectively. Through the figures, we can draw the following conclusion: the controller (23) can make the maximum altitude error less than $5 . 3 \mathrm { k m }$ and the maximum velocity error less than $5 3 \mathrm { m / s }$ in the whole tracking process. After 140 seconds, the tracking trajectory basically coincides with the reference trajectory, that is, the error approaches to zero, which reflects that the controller has good tracking performance.

![](images/4fe28f3193fb412b0295ced6aec53ce5247fcadfa21f3009d8ca00f4e69f4cba.jpg)  
Fig. 7: Error of altitude.

![](images/bc2e36bd4ce96582ac427bbbe4b38eaf07c2f3baa9f1b6c8bb2b8a0cdebf5c21.jpg)  
Fig. 8: Error of speed.

# 5.3 Comparative analysis of simulation results

Another approach to obtain T-S fuzzy models is the socalled local approximation in fuzzy partition spaces[22]. The spirit of the approach is to approximate nonlinear terms by judiciously chosen linear terms. We will compare the simulation results of the two methods.

![](images/971b3e36da4dc05641bd62ab716d1635020f2da0d039cfffd0ab671b5d7324c7.jpg)  
Fig. 9: Compare of state- $\cdot r$ .

![](images/fa7a50cd18902e8b15c50c020aee4d31ea0f64d2cf3c427dc5f220798c5e2eab.jpg)  
Fig. 10: Compare of state-$v$ .

![](images/4ef987dd5e15d3c6e6225bac98ac204709ad4e99c2c21b95c6cfd37a5850d90e.jpg)  
Fig. 11: Compare of error-$r$ .

![](images/f51f076530ef6fbafe41af827e23d771f601a13ec9ce51bbd67825eaa31919a8.jpg)  
Fig. 12: Compare of error-.

From Fig.9 and Fig.10, we can see that, compared with local approximation in fuzzy partition spaces, the full-state feedback controller designed by sector nonlinearity can land smoothly in a shorter time, and the speed fluctuation is obviously less in the process. As for the dynamical output feedback controller, we can see that the error of the controller designed by sector nonlinearity is smaller than that of local approximation in fuzzy partition spaces in Fig.11 and Fig.12.

# 6 Conclusion

In this paper, the sector nonlinearity is used to transform the nonlinear model of the trajectory control of the Mars probe into a linear fuzzy variable parameter model which is easier to solve. Based on this model, the full state feedback gain-scheduling controller and the dynamic output feedback gain-scheduling controller are designed. The simulation verifies that the state feedback controller has the advantage of fast stabilizing the closed-loop system, and the dynamic output feedback controller has good trajectory tracking ability. The innovation of this paper is to further study the application of fuzzy variable parameter theory, and provide new ideas for the further development of nonlinear time-varying systems.

# References

[1] S. Li and X. Jiang. Review and prospect of guidance and control for mars atmospheric entry. Progress in Aerospace Sciences, 69:40–57, 2014.   
[2] F. Gao. A study on the precise design of direct transfer trajectory of mars probe. Chinese Astronomy and Astrophysics, 35:168–176, 2011.   
[3] X. Ban, H. Zhang, and F. Wu. Stability analysis and controller design for a novel nonlinear system: Fuzzy parameter varying system. Journal of Intelligent and Fuzzy Systems, 34:1–9, 2018.   
[4] Y. Liu, Y. ang Qian and C. Li, J. ang Gao. Mars exploring trajectory optimization using gauss pseudo-spectral method. 2012 IEEE International Conference on Mechatronics and Automation (ICMA), 2012.   
[5] S. Li and Y.M. Peng. Mars entry trajectory optimization using doc and dcnlp. Advances in Space Research, 47(3):440–452, 2011.   
[6] D. Juan and X. Yuanqing. Mars atmospheric entry guidance for reference trajectory tracking. Aerospace Science and Technology, 45:335–345, 2015.   
[7] S. Bharadwaj, A. Rao, and K.D. Mease. Tracking law for a new entry guidance concept. AIAA Atmospheric Flight Mechanics Conference, pages 97–3581, 1997.   
[8] P. Lu. Predictor-corrector entry guidance for low-lifting vehicles. Journal of Guidance, Control, and Dynamics, 31(4):1067–1075, 2008.   
[9] E. G. Collins. Fuzzy control systems design and analysis: a linear matrix inequality approach. Automatica, 39:2011– 2013, 2003.   
[10] H. Xu, H. Cui, and Y. Tian. Comparison of two robust optimal trajectory design methods for mars entry. ICIC Express Letters, 9:2437–2443, 2015.   
[11] T. Takagi and M. Sugeno. Fuzzy identification of systems and its applications to modeling and control. Readings in Fuzzy Sets for Intelligent Systems, 15(1):387–403, 1993.   
[12] X. P. Guan and C. L. Chen. Delay-dependent guaranteed cost control for T-S fuzzy systems with time delays. Fuzzy Systems, IEEE Transactions on, 12:236–249, 2004.   
[13] H. O. Wang, K. Tanaka, and M. F. Griffin. Parallel distributed compensation of nonlinear systems by T-S fuzzy model. Proceedings of 1995 IEEE International Conference on Fuzzy Systems, 2:531–538, 1995.   
[14] X. Su, S. Peng, L. Wu, and Y. D. Song. A novel approach to filter design for T-S fuzzy discrete-time systems with time-varying delay. IEEE Transactions on Fuzzy Systems, 20(6):1114–1129, 2012.   
[15] V. Tahani and F. Sheikholeslam. Stability analysis and design of fuzzy control systems. IEEE World Congress on IEEE International Conference on Fuzzy Systems, 1:456–461, 1998.   
[16] K. Tanaka, T. Ikeda, and H. O. Wang. Robust stabilization of a class of uncertain nonlinear systems via fuzzy control: quadratic stabilizability and linear matrix inequalities. Fuzzy Systems, IEEE Transactions on, 4(1):1–13, 1996.   
[17] A. C. Norelys, D. M. Manuel, G. Javier, and C.L. Rafael. Using general quadratic Lyapunov functions to prove Lyapunov uniform stability for fractional order systems. Communications in Nonlinear Science and Numerical Simulation, 22(1- 3):650–659, 2014.   
[18] J. Willems. The circle criterion and quadratic Lyapunov functions for stability analysis. IEEE Transactions on Automatic Control, 18(2):184–184, 1973.   
[19] B. Stephen and V. Lieven. Convex Optimization. Cambridge University Press, 2004.   
[20] C. Scherer. LPV control and full block multipliers. Automatica, 37:361–375, 2001.   
[21] L. Yang, F. Wu, and X. Ban. Dynamic output feedback control for continuous-time T-S fuzzy systems using fuzzy lyapunov functions. IEEE Transactions on Fuzzy Systems, 25(5):1155– 1167, 2016.   
[22] Kazuo Tanaka and Owen Wang. Takagi-Sugeno Fuzzy Model and Parallel Distributed Compensation, chapter 2, pages 5– 48. John Wiley & Sons, Ltd, 2001.
# Advanced Discrete Tracking Control for Nonlinear Systems: Development and Application

Samia Charfediine, Sondoss ben Aoun, Faical Hamidi and Catalin Dimon

Abstract— An innovative fuzzy discrete control technique is presented in this paper. An analytical discrete tracking control strategy offering high dynamic efficiency is developed using the gain scheduling methodology combined with the feedback linearization theory. For the stability analysisstudy，an enlarged basin of attraction around operating pointsis estimated using a non-Lyapunov method.To ensure a high trajectory tracking accuracy with specified dynamics,a numerical approach is implemented with the use of fuzzy logic reasoning.While optimizing the running time of the designed algorithm， the control strategy is shown to be easy to implement.As a result, the trajectory tracking objective is achieved with satisfactory dynamic characteristics.Through numerical simulation analysis, the efficiency of the designed strategy is established.

# I．INTRODUCTION

Over the past few years,nonlinear control has seen numerous developments.In orders to make full use of the available nonlinear models for large operating areas, novel designs were developed in the nonlinear tracking control theory.

There are several methods that are used to develop control systems for nonlinear systems, including feedback linearization(FBL）[1,2],which is based on differential geometry theory [3,4, 5,6], and gain scheduling (GS), which is based on approximate linearization [7, 8,9,10].

Different researchershave extensivelystudiedthe implementation of these techniques in controlling nonlinear systems, such as energetic processes or chemical reactors [11, 12, 13,14].

However, it is significant to note that the GS involves the selection of a specific number of operational points that fall within the same reference trajectory. It is also common to develop a local linearization of a nonlinear model for each operational point [5,15].

Additionally,each local linear subsystem has a specific linear control input. When all intermediate operating states have been calculated, theglobal controller can be synthesized accurately.Due to stability concerns, there is a need to gradually change the reference trajectory as system dynamics change [8, 9].

According to the current research related to GS control, it is possible to guarantee stability at the scheduling points by using diverse approaches [16,17]. Nevertheless,GSbased control systems appear to have many constraints since they operate only within the range surrounding equilibrium points [18]. Additionally， the class of linear parametervarying system presents an additional challenge for general GS approaches [18,19]

As part of this study,a discrete-time analytical GS approach that combines feedback linearization and GS methods has been presented.For different scheduling points, a stability solution using RTM is synthesized. Moreover, the design method maximizes initial stable basins around the operating points using the reverse trajectory formalism [19, 20, 21]. It is important to note that the performance of the current approach depends primarily on defining a similar set of models surrounding the operating points. As a result, the tangent linear approach-based models demonstrate a larger asymptotic stability region than those calculated by the tangent linear approach. The use of this method thus improves trajectory tracking accuracy, speed,and stability. Taking into consideration the discrete-time model，the suggested control structure in this work-study provides a means of establishing a novel control input design.

A comparison with continuous-time models shows that this approach is much more beneficial [22,23,24]. Indeed, it isexpected that the novel methodology will facilitate achieving several discrete-time control objectives, including minimal time stabilization [7, 10].

Despite this,it is imperative that a regular evolution between the specific operational points and the required points on the output trajectory is ensured in order to perform the analysis in discrete time.The reason for this is that the regions of asymptotic stability present no interferences [6]. To ensure the tracking of the designated trajectory, it is essentialtodefine intermediatepointsthatsatisfy topological constraints.

It is therefore necessary to spend a considerable running time when using algebraic methods in order to characterize intermediate operating points.In order to solve such issues, fuzzy reasoning is employed to develop an advanced GS control scheme. To achieve this， an advanced fuzzy algorithm has been designed that provides easy and stable transitions between subsequent operating states.

It should also be noted that the entire problem has been examined from a strict discrete-time analysis point of view.

The developed controller in this study is seen to contain heuristic knowledge to overcome problems associated with the designation of intermediary operating points. This enablesthe proposed algorithm to be implemented effectively in real time.Additionally,this facilitates the control of fast-dynamic systems.

As for the remainder of this paper, it is structured as follows: throughout the second section,the theoretical foundation for all the techniques and tools used in this paper ispresented. An overview of the general conceptual background related to the FBL theory is provided as well. The analytical discrete-time GS control approach is described in Section 3; however, the fuzzy nonlinear control approach has been designed and presented in Section 4. Using the nonlinear model of the chemical reactor, CSTR, section 5 investigates a numerical simulation study to validate the suggested technique.Lastly, the conclusion of the study is presented in Section 6.

# II.THEORETICAL BACKGROUND

# A. Systems Under Consideration

In our study,we considered the affine nonlinear discretetime systems.These types of systems have been described using the discrete-time state equation [24,25,26] as follows:

$$
\left\{ \begin{array} { c } { X _ { K + 1 } = M ( X _ { k } ) + N ( X _ { k } ) U _ { k } } \\ { y = H ( X _ { k } ) } \end{array} \right.
$$

wherein $X _ { k } \in \mathfrak { R } ^ { n }$ is the discrete state vector, $X _ { k } \in \mathfrak { R } ^ { n }$ is the

control input, while $y \in \Re$ is the system output. It should be noted that $M ( . ) , N ( . )$ and $H ( . )$ functions are assumed to be

analytical functions.

Using the Kronecker product and developments in general Taylor expansions [27], model (1) can be expressed as a polynomial model as follows:

$$
\begin{array} { r } { \left\{ { X } _ { k + 1 } = \sum _ { i = 1 } ^ { q } \left( { M } _ { i } { X } _ { k } ^ { [ i ] } \right) + \sum _ { j = 1 } ^ { q } { N } _ { j } \left( I _ { m } \otimes { X } _ { k } ^ { [ j ] } \right) \right. } \\ { \left. y = \sum _ { s = 1 } ^ { q } H _ { s } { X } _ { k } ^ { [ s ] } \right. \qquad } \end{array}
$$

wherein the matrix dimensions of $M _ { i } , \ N _ { j }$ and $H _ { s }$ are respectively $( n \times n ^ { i } )$ ， $\left( n \times n ^ { j } \right)$ and $\left( 1 \times n ^ { s } \right)$ ； $q$ is a selected truncation order.

# B. The Linearizing Control Problem Formulation

Taking into consideration the discrete-time nonlinear system presented in (1） along with the arbitrary linear system having order $n$ presented in the state equation below [28]:

$$
z _ { k + 1 } = A z _ { k }
$$

that expresses the required performances of a controlled system.Then,the nonlinear feedback of the form, if exists, has to be determined:

$$
U _ { k } = B ( X _ { k } )
$$

Additionally，thenonlinearanalyticaltransformation includes:

$$
z _ { k } = P ( X _ { k } )
$$

that transforms the system (1) in the system (3).

Applying the polynomial development for the functions $B ( . )$ and $P ( . )$ ,the relations (4) and (5) get converted to:

$$
\begin{array} { r } { \left\{ U _ { k } = B ( X _ { k } ) = \sum _ { i \ge 1 } B _ { i } X _ { k } ^ { [ i ] } = \sum _ { i \ge 1 } \tilde { B } _ { i } \tilde { X } _ { k } ^ { [ i ] } \right. } \\ { \left. \left| z _ { k } = P ( X _ { k } ) = \sum _ { j \ge 1 } P _ { j } X _ { k } ^ { [ j ] } = \sum _ { j \ge 1 } \tilde { P } _ { j } \tilde { X } _ { k } ^ { [ j ] } \right. \right. } \end{array}
$$

Then, the control vector $U _ { k }$ and analytical transformation for state are defined using the matrices $\tilde { B } _ { i }$ and $\widetilde { P } _ { j }$

Afterthereplacementofthefunctions $M ( . )$ and $N ( . )$ with the ones developed in (6) in state (1),it is converted to:

$$
\begin{array} { r } { X _ { k + 1 } = \sum _ { i = 1 } ^ { q } \bigl ( M _ { i } X _ { k } ^ { [ i ] } \bigr ) + \sum _ { i = 0 } ^ { q } N _ { i } \Big ( I _ { m } \otimes X _ { k } ^ { [ i ] } \Big ) U _ { k } } \end{array}
$$

After altering the control vector with the series expansion (6), (7) is converted to polynomial system:

$$
\begin{array} { r } { X _ { k + 1 } = \sum _ { i \geq 1 } M _ { i } ^ { 1 } X _ { k } ^ { [ i ] } } \end{array}
$$

wherein $\begin{array} { r } { M _ { i } ^ { 1 } = M _ { i } + \sum _ { j = 0 } ^ { i - 1 } N _ { j } \left( B _ { i - j } { \otimes } I _ { n ^ { j } } \right) . } \end{array}$

Based on an analytical transformation, it can be seen that:

$$
\begin{array} { r } { z _ { k } = \sum _ { i \geq 1 } P _ { i } X _ { k } ^ { [ i + 1 ] } } \end{array}
$$

For, $n \geq 2$ it is:

$$
\begin{array} { r } { X _ { k + 1 } ^ { [ n ] } = \sum _ { i \geq n } M _ { i } ^ { n } X _ { k } ^ { [ i ] } } \end{array}
$$

with $\begin{array} { r } { M _ { i } ^ { n } = \sum _ { j = 1 } ^ { i - n + 1 } \bigl ( M _ { i - j } ^ { n - 1 } { \otimes } F _ { j } ^ { 1 } \bigr ) , M _ { i } ^ { 1 } } \end{array}$ is presented by (8).

The relation (9) which is truncated to order $q$ is described as:

$$
\begin{array} { r l } & { z _ { k + 1 } = P _ { 1 } M _ { 1 } ^ { 1 } R _ { n } ^ { 1 } \tilde { X } _ { k } + ( P _ { 1 } M _ { 2 } ^ { 1 } R _ { n } ^ { 2 } + P _ { 2 } M _ { 2 } ^ { 2 } R _ { n } ^ { 2 } ) \tilde { X } _ { k } ^ { [ 2 ] } } \\ & { ~ + \cdots + \left( P _ { 1 } M _ { q } ^ { 1 } R _ { n } ^ { q } + P _ { q } M _ { q } ^ { q } R _ { n } ^ { q } \right) \tilde { X } _ { k } ^ { [ q ] } } \end{array}
$$

where $R _ { n } ^ { i }$ is an $( n ^ { i } \times n _ { i } )$ non-redundancy matrix.

Additionally,after the replacement of the vector $z _ { k }$ in (3),after its development in (6), it is converted to:

$$
\begin{array} { r } { z _ { k + 1 } = A z _ { k } = \sum _ { i \geq 1 } A P _ { i } R _ { n } ^ { i } \tilde { X } _ { k } ^ { [ i ] } } \end{array}
$$

The selection of matrix $P _ { 1 }$ is such that $P _ { 1 } = I _ { n }$ shows that:

$$
A = M _ { 1 } ^ { 1 } = m _ { 1 } + n _ { 0 } B _ { 1 }
$$

Using the linear systems control processes like the pole placement helps it for characterizing the matrix $B _ { 1 }$ elements. After comparing the (12) and (13) and introducing the vector function of $\ " \boldsymbol { v e c } \prime$ ,it is converted to:

$$
F _ { i } v e c ( P _ { i } ) = G _ { i } { + } C _ { i } v e c ( B _ { i } )
$$

with:

$$
\left\{ \begin{array} { c } { \displaystyle F _ { i } = \left[ \left( ( R _ { n } ^ { i } ) ^ { T } \otimes A \right) - \left( ( M _ { 1 } + N _ { 0 } B _ { 1 } ) ^ { [ i ] } R _ { n } ^ { i } \right) ^ { T } \otimes I _ { n } \right] } \\ { \displaystyle G _ { i } = v e c \left( \left( M _ { i } + \sum _ { j = 1 } ^ { i - 1 } N _ { j } \big ( B _ { i - j } \otimes I _ { n } \big ) \right) R _ { n } ^ { i } + P _ { 2 } M _ { i } ^ { 2 } R _ { n } ^ { i } + . . . + \right) } \\ { \displaystyle + P _ { i - 1 } M _ { i } ^ { i - 1 } R _ { n } ^ { i } } \\ { \displaystyle C _ { i } = ( ( R _ { n } ^ { i } ) ^ { T } \otimes N _ { 0 } ) } \end{array} \right.
$$

The relation (14) finally,leads to the equation below:

$$
v e c ( P _ { i } ) = - F _ { i } ^ { + } G _ { i } + F _ { i } ^ { + } C _ { i } v e c \left( B _ { i } \right)
$$

and

$$
v e c ( B _ { i } ) = - ( F _ { i } ^ { + } C _ { i } ) ^ { + } F _ { i } ^ { + } G _ { i }
$$

wherein $F _ { i } ^ { + }$ represents the pseudo inverse in sense of the Moore-Penrose for $F _ { i }$ .Further details can be found in [28].

# C. Estimation of the Stability Region

Several techniques for the estimation of the stability regions have been suggested in earlier studies [29,30].

The techniques are categorized into two groups:

Methods which are on the application of the Lyapunov functions. Methods not using the Lyapunov functions.

Several of the Lyapunov functions-based methods [18] have defined the sufficient area surrounding the stable asymptotic equilibrium.

In this study,we have determined the RSA methods depending on the use of the Lyapunov functions.

Many techniques have been described earlier for defining the primary asymptotic stability regions [18,31]. We have exploited the technique [31] for estimating and enlarging the Asymptotic Stability Region (ASR） surrounding the local operating points. With this regard,we have presented the theorem as described below for exposing the basis of the ASR estimation technique.

Theorem [31]: Due to the autonomous system described in (9), when the origin was asymptotically stable, a $V ( X ) \in { \mathfrak { R } }$ isseen to exist which is a positively definite,radically unbounded and a continuously differentiable function. The bounded set

$$
\Omega ( c ) = \{ X \in { \mathfrak { R } } / V ( X ) \leq c \}
$$

wasseen to be an estimated of the ASRif $\Omega \subset \mathrm { D }$ ，wherein

$$
D = \big \{ X \in \mathfrak { R } ^ { n } / \dot { V } ( X ) < 0 \big \} \cup \{ 0 \}
$$

The estimate for the ASR could be expressed by $\Omega ( c ^ { * } ( U ) )$ ， where:

$$
c ^ { * } ( U ) = \operatorname* { i n f } V ( X )
$$

Hence,

$$
{ \dot { V } } ( X , U ) = 0
$$

We obtained the optimal value for $c ^ { * } ( U )$ by:

$$
c ^ { * } = s u p c ^ { * } ( U )
$$

The estimation of ASR for the origin of the system in (9), with the help of RTM, involved 5 major steps which were described in [18].

# $D$ ，The Formalism of the Discrete-Time RTM

This section has been devoted for synthesizing the analytical technique for approximating the recurrent state equation for a discrete system that described the evolution in state space.

We have considered the algebraic approach as in [30]. In this approach, the initial domain asymptotic stability surrounding the equilibrium points for executing the inverse iterations for the expansion of the surrounding initial stability is considered.

The reversal of discrete model (9） is based on the following [2, 30]:

$$
X _ { k } = F ^ { - 1 } ( X _ { k + 1 } ) = S ( X _ { k + 1 } )
$$

wherein $S ( . )$ refers to a vector polynomial function which is developed in the general Taylor series； $q$ is the selected truncation order.Then:

$$
\begin{array} { r } { X _ { k } = \sum _ { i = 1 } ^ { q } S _ { i } X _ { k + 1 } ^ { [ i ] } } \end{array}
$$

wherein $S _ { i } , i = 1 , 2 , \dots q$ refer to the matrices having the dimension $( n \times n ^ { i } )$

The developed scheme in [2, 30] yields:

$$
\left\{ \begin{array} { c } { S _ { 1 } = S _ { 1 } ^ { 1 } = F _ { 1 } ^ { - 1 } } \\ { S _ { 2 } = S _ { 2 } ^ { 1 } = - F _ { 1 } ^ { - 1 } F ^ { 2 } S _ { 2 } ^ { 1 } } \\ { \vdots } \\ { S _ { q } = S _ { q } ^ { 1 } = F _ { 1 } ^ { - 1 } \big ( \sum _ { i = 1 } ^ { q - 1 } F _ { i } G _ { q } ^ { i } \big ) } \end{array} \right.
$$

# III.SYNTHESIS OFTHE DISCRETE-TIME ANALYTICAL GSCONTROL APPROACH

Takingintoconsiderationthevariablechanges $\left( x _ { k } = X _ { k } - X _ { n } \right.$ $u _ { k } = U _ { k } - U _ { n } )$ ，where $X _ { n }$ isthe

operational point state vector，while $U _ { n }$ represents the

control input. After using the algebraic Kronecker product and generalized Taylor series expansion，system(l）is converted into the following deviation polynomial model:

$$
\begin{array} { r } { x _ { k + 1 } = \sum _ { i = 1 } ^ { q } m _ { i } x _ { k } ^ { [ i ] } + \sum _ { j = 0 } ^ { q } n _ { j } \left( I _ { m } \otimes x _ { k } ^ { [ j ] } \right) u _ { k } } \end{array}
$$

The variation model (26) has its basis on the feedback linearization theory and is studied for ensuring the regulation performance surrounding the required point which fits to an output trajectory.

After some algebraic development, the feedback(4) is expressed as follows:

$$
\begin{array} { r } { u _ { k } = \sum _ { i \geq 1 } B _ { i } x _ { k + 1 } ^ { [ i ] } } \end{array}
$$

The replacement of the control vector $u _ { k }$ with the development (26), transforms (27) into:

$$
\begin{array} { r } { x _ { k + 1 } = \sum _ { i = 1 } ^ { q } m _ { i } x _ { k } ^ { [ i ] } + \sum _ { j = 0 } ^ { q } n _ { j } \left( I _ { m } \otimes x _ { k } ^ { [ j ] } \right) \sum _ { i \geq 1 } B _ { i } x _ { k + 1 } ^ { [ i ] } } \end{array}
$$

The problem requires that the state (27) be expressed in autonomously, which leads to:

$$
\begin{array} { r } { x _ { k + 1 } = \sum _ { i \geq 1 } T _ { i } x _ { k } ^ { [ i ] } = T ( x _ { k } ) } \end{array}
$$

wherein $\begin{array} { r } { T _ { i } = m _ { i } + \sum _ { j = 0 } ^ { i - 1 } n _ { j } \big ( B _ { i - j } { \otimes } I _ { n ^ { i } } \big ) . } \end{array}$

The analytical GS concept comprises many different operating conditions known as the altering desired trajectory [29,30].Let's consider a case study wherein:

$$
\Omega \big ( x _ { k , n _ { i } } \big ) \cap \Omega \big ( x _ { k , n _ { i + 1 } } \big ) = \{ \Phi \}
$$

where $\Omega$ is the estimate for the ASR.

Here, asmooth transition from $x _ { k , n _ { i } }$ to Xkni+1 cannot be achieved. There is a lack in the atraction property between the consecutive operating points.

Consequently,we need to determine the one or many intermediary point(s) which are depended on the hypothesis below:

$$
\left\{ \begin{array} { l l } { - x _ { k , n _ { i } } \in \Omega \left( x _ { k , n _ { I n t e r } } \right) } \\ { - x _ { k , n _ { I n t e r } } \in \Omega \left( x _ { k , n _ { i + 1 } } \right) } \end{array} \right.
$$

where XknInter is an intermediary operating state.

# IV．FUZZY GS CONTROL APPROACH FOR THE NONLINEAR DISCRETE-TIME SYSTEMS

In the earlier section, we have shown that the GS-based control which relies on the feedback linearizing technique and the RTM can achieve an absolute output trajectory tracking.However, there still exists a problem related to the monotonythatcharacterizestheGS-basedcontrol techniques.

Adopting a fuzzy logic system for minimizing the operating points on the desired trajectory is seen to act like a perfect solution for the monotony issue.

To solve the above problems,we have opted for the fuzzy logic tool in order to design an advanced gain scheduling controller. This is to guarantee the closed-loop stability. In this respect, our main contribution consists in the development of a fuzzy algorithm which would ensure a stable and fast transition between successive operating points.The fuzzy controllers can be utilized when the operating points are not seen to belong to the subsequent point stability regions. Thereafter, we need to resort to the numerical technique for determining the intermediate operating points. Consider the normalized parameter as follows:

$$
r = \frac { \left| x _ { k , n _ { I _ { l } } } - x _ { k , n _ { i } } \right| } { \left| x _ { k , n _ { i + 1 } } - x _ { k , n _ { i } } \right| }
$$

By using fuzzy logic, the fuzzy control scheme ensures dynamic recovery and calculates the appropriate control input.The following control algorithm is summarized below:

Step 1: Consider the reference trajectory to contain a set of operating points.

Step 2: The $N$ rules have been established based on the selected Gaussian function in accordance withtwo parameters, $\tau _ { 1 } \mathrm { a n d } \tau _ { 2 }$ ，designating the centers and widths

respectively, as follows:

$$
\begin{array} { r } { \mu ( r ) = e x p \left[ - \left( \frac { r - \tau _ { 1 } } { \tau _ { 2 } } \right) ^ { 2 } \right] } \end{array}
$$

Step 3: As a result of combining fuzzification and inference operations, it comes the fuzzy system output.

$$
\begin{array} { r } { u _ { k } = \frac { \sum _ { i = 1 } ^ { N } \mu _ { i } ( r ) u _ { k , N } } { \sum _ { i = 1 } ^ { N } \mu _ { i } ( r ) } } \end{array}
$$

Asoutlined in the next section,a meta-heuristic optimization system will be implemented in order to ensure smooth switching between fuzzy controllers.

# V．THE PSO ALGORITHM

ThereareprerequisitescorrespondingtoPSO application: there should be a research space comprising particles associated with a cost function (also referred to as the objective function） that needs to be optimized.The algorithm is based on the fundamental that these particles must be moved in order to arrve at the optimal value [33, 34,35].

The choice of parameters of the PSO algorithm is imposed arbitrarily with the number of particles.The decision values corresponding to parameters required to be assessed,expressed in the form of the position vector corresponding to the $i ^ { \mathrm { t h } }$ particle, as specified below:

$$
X ^ { ( i ) } = \left[ X _ { 1 } ^ { ( i ) } \right] , i \in \{ 1 \ldots p \}
$$

where $p$ denotes the swarm size (count of particles).

For each iteration $k$ ，the velocity corresponding to all the particles in the swarm is updated,while the positions are determined using the following set of equations

$$
V _ { k + 1 } ^ { i } = w _ { k } V _ { k } ^ { i } + R _ { 1 } L _ { 1 } \Big ( X _ { p k } ^ { i } - X ^ { i } ( k ) \Big ) + R _ { 2 } L _ { 2 } \Big ( X _ { g k } ^ { i } -
$$

$$
X ^ { i } ( k + 1 ) = X ^ { i } ( k ) + V ^ { i } ( k + 1 )
$$

where:

$X ^ { i } ( k )$ representsthepresentcandidatesolution comprising the position of the $i ^ { \mathrm { t h } }$ particle during the $k ^ { \mathrm { { t h } } }$ iteration, while $X ^ { i } ( k + 1 )$ represents the new position of the particles;

$V _ { k } ^ { i }$ and $V ^ { i } ( k + 1 )$ represent the old and new velocities of the particles;

$X _ { p k } ^ { i }$ specifies the optimal position, also referred to as the "personnel best”,obtained in the past by the $i ^ { \mathrm { t h } }$ particle;

$X _ { g k } ^ { i }$ represents the ideal position corresponding to a particle's neighbors and is called the global best;

$L _ { 1 }$ and $L _ { 2 }$ are acceleration coefficients， generally equal and have values between O and 2.In order to achieve maximum acceleration, $\mathrm { R } _ { 1 }$ and ${ \tt R } _ { 2 }$ are random values generated at each iteration， they respect a uniform distribution;

$( k )$ is the number of iterations and it is important information for the operation of PSO.

Finally, $w _ { \mathrm { k } }$ is inertia coefficient, can be specified as:

·Sort the particle classification. End for“i" $\bullet \mathrm { C o n c l u d e : } \ f _ { m i n } = m i n \big \{ \int _ { 0 } ^ { \infty } e ( t ) ^ { 2 } d t \big \}$

Further details can be found in [25].

# VI.THE FUZZY PSO CONTROL DESIGN

As a result of its ability to facilitate smooth interpolation of planned gains, fuzzy inference is used in control systems. Hence, the designed fuzzy PSO controller effectively tunes the controller gains and offsets the unfavorable nonlinearity that results from the process’ dynamic trajectory [32,33, 34 35,36]. A fuzzy optimization procedure is applied to the control variable provided to the plant,while the system tracks the error dynamic and its first derivative.Afterwards, the PSO algorithm involves adjusting the parameters of the fuzzy controller so that its performance can be improved. An illustration of the control strategy can be found in Fig. 1.

Implementing a PSO algorithm requiresa fitness function to be performed. Therefore, the quality of an individual particle can be estimated by evaluating the error between the desired output $\mathrm { \nabla { y _ { d } ( t ) } }$ and the current one y(t).

$$
\begin{array} { r } { w _ { k } = w _ { m a x } - ( \frac { w _ { m a x } - w _ { m i n } } { k _ { m a x } } ) \times k } \end{array}
$$

Consider the following objective function (OF):

![](images/0c04b859667ab549eaf37a20dc6a5e84ab5da621d8b3bbe52ee39b33232459dd.jpg)  
Figure 1．Designed controller

$$
\begin{array} { r } { f = \int _ { 0 } ^ { \infty } e ( t ) ^ { 2 } d t } \end{array}
$$

where $e ( t ) = y _ { d } ( t ) - y ( t )$ should be minimized. Based on

the position $V ^ { ( i ) }$ of the $i ^ { \mathrm { t h } }$ entity，the algorithm outlined

below may be relevant for evaluating the fitness function of such entity:

# VII.STUDY OF THE EXEMPLE

A representative chemical reactor is used below to illustrate the major characteristics of the designed control technique.

# A. Analytical modeling and control

Considerthecase ofsequentialreactions $A \xrightarrow { k _ { 1 } } B \xrightarrow { k _ { 2 } } C$ which occur in the isothermal CSTR having a constant volume.According to [30,31],reaction $A  B$ follows the concept of 1st-order kinetics while reaction $B  C$ follows 2nd-order kinetics.Previously, [37,38] described a dimensionless model of the reactor as follows:

Particles will be initiated at random in both speed and position. . Evaluate the positions of each particle. Update the position $V _ { i }$ for each particle $_ i$ as follows: $\Vec { P _ { b e s t - i } } = \Vec { V _ { i } }$ While the stop criterion is not satisfied,evaluate $\vec { G } _ { b e s t } ,$ d For j=1 until $p$ do -Compute the OF for the particle “j" -Determine the polynomial system as given in (29). - Achieve the control laws expressed in (34) -Determine the minimum OF value that should be achieved. End of"j”

where $X _ { 1 }$ and $X _ { 2 }$ are the dimensionless concentrations for $A$ and $B$ respectively. The control variable of $U$ corresponds to the inlet $A$ concentration and the Damkholer numbers of $D a _ { 1 }$ and $D a _ { 2 }$ relate to the impact of the reaction term to the irradiance time. Asan approximation, consider the following:

$$
\left\{ \begin{array} { l l } { \dot { X } _ { 1 } = - X _ { 1 } - D a _ { 1 } X _ { 1 } + U } \\ { \dot { X } _ { 2 } = D a _ { 2 } X _ { 1 } - X _ { 2 } - D a _ { 2 } X _ { 2 } ^ { 2 } } \end{array} \right.
$$

$$
\begin{array} { r } { \left\{ \begin{array} { l l } { X ( t ) = \frac { X _ { k + 1 } + X _ { k } } { 2 } } \\ { \dot { X } ( t ) = \frac { X _ { k + 1 } - X _ { k } } { T } } \\ { \quad U ( t ) = U _ { k } } \end{array} \right. } \end{array}
$$

Thus， the discrete-time model can be obtained as follows:

$$
\left\{ \begin{array} { c } { X _ { K + 1 } = M ( X _ { k } ) + N ( X _ { k } ) U _ { k } } \\ { y _ { k } = H ( X _ { k } ) } \end{array} \right.
$$

It can be expressed in polynomial form as follows:

$$
X _ { k + 1 } = M _ { 1 } X _ { k } + M _ { 2 } X _ { k } ^ { [ 2 ] } + M _ { 3 } X _ { k } ^ { [ 3 ] } + N _ { 0 } U _ { k }
$$

where:

$$
\left\{ \begin{array} { c } { { M _ { 1 } = \left( \frac { I _ { n } } { T } - \frac { E _ { 1 } } { 2 } \right) ^ { - 1 } \left( \frac { I _ { n } } { T } + \frac { E _ { 2 } } { 2 } \right) } } \\ { { { } } } \\ { { M _ { 2 } = \left( \frac { I _ { n } } { T } - \frac { E _ { 1 } } { 2 } \right) ^ { - 1 } E _ { 2 } } } \\ { { { } } } \\ { { M _ { 1 } = \left( \frac { I _ { n } } { T } - \frac { E _ { 1 } } { 2 } \right) ^ { - 1 } E _ { 3 } } } \\ { { { } } } \\ { { N _ { 0 } = \left( \frac { I _ { n } } { T } - \frac { E _ { 1 } } { 2 } \right) ^ { - 1 } D _ { 0 } } } \end{array} \right.
$$

The deviation model close to a steady state point $( X _ { n } , U _ { n } )$ can be expressed by the following equation:

$$
x _ { k + 1 } = m _ { 1 } x _ { k } + m _ { 2 } x _ { k } ^ { [ 2 ] } + m _ { 3 } x _ { k } ^ { [ 3 ] } + n _ { 0 }
$$

wherein,

$$
\begin{array} { r } { m _ { 1 } = \big [ \begin{array} { c c c } { 0 . 9 7 8 2 } & { 0 } \\ { 0 . 0 1 1 6 } & { 0 . 0 9 5 1 2 } \end{array} \big ] , m _ { 2 } = \big [ \begin{array} { c c c c } { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } & { - 0 . 0 1 9 5 } \end{array} \big ] , } \end{array}
$$

Consequently, control variable is given by:

$$
U _ { k } = B _ { 1 } X _ { k } + B _ { 2 } X _ { k } ^ { [ 2 ] } + B _ { 3 } X _ { k } ^ { [ 3 ] }
$$

wherein

$$
\begin{array} { l l l } { B _ { 1 } = \left[ - 0 . 1 0 6 3 \quad 0 . 1 6 8 7 \right] } \\ { B _ { 2 } = \left[ - 0 . 1 6 3 1 \quad - 0 . 0 5 4 3 \quad - 0 . 0 8 7 8 \quad - 0 . 0 3 3 5 \right] } \\ { B _ { 3 } = \left[ B _ { 3 1 } , B _ { 3 2 } \right] } \\ { B _ { 3 1 } = \left[ - 1 . 2 9 2 4 \quad 0 . 2 5 9 0 \quad - 0 . 0 4 2 6 \quad - 0 . 0 3 1 7 \right] } \\ { B _ { 3 2 } = \left[ 0 . 2 5 9 0 \quad - 0 . 0 6 9 3 \quad - 0 . 0 3 1 7 \quad - 0 . 0 3 2 5 \right] . } \end{array}
$$

The controlled system in (43） must be similar to the following linear system:

$$
z _ { k + 1 } = A z _ { k }
$$

and $z _ { k }$ described by:

$$
z _ { k } = x _ { k } + A _ { 2 } x _ { k } ^ { [ 2 ] } + A _ { 3 } x _ { k } ^ { [ 3 ] }
$$

wherein:

$$
\begin{array} { r l } { A _ { 2 } = \left[ { \begin{array} { c c c c } { - 0 . 3 0 8 6 } & { - 0 . 8 2 5 2 } & { - 0 . 0 4 9 3 } & { 0 . 1 8 2 7 } \\ { - 0 . 0 9 2 8 } & { 0 . 1 0 4 4 } & { - 0 . 0 5 9 3 } & { 0 . 9 5 2 } \end{array} } \right] } \\ { A _ { 3 } = \left[ A _ { 3 1 } , A _ { 3 2 } \right] } \\ { A _ { 3 1 } = \left[ { \begin{array} { c c c c } { - 0 . 0 1 9 0 } & { - 0 . 0 8 3 5 } & { - 0 . 0 1 6 9 } & { - 0 . 0 4 5 8 } \\ { - 0 . 0 1 6 9 } & { - 0 . 0 4 5 8 } & { - 0 . 0 0 9 6 } & { 0 . 0 0 2 5 } \end{array} } \right] } \\ { A _ { 3 2 } = \left[ { \begin{array} { c c c c } { - 0 . 0 0 1 8 } & { 0 . 0 0 6 8 } & { - 0 . 0 0 4 7 } & { 0 } \\ { - 0 . 0 0 4 7 } & { 0 . 0 0 3 1 } & { - 0 . 0 0 9 3 } & { 0 . 0 0 6 3 } \end{array} } \right] } \end{array}
$$

Then one has the autonomous forms of a deviation model:

$$
x _ { k + 1 } = T _ { 1 } x _ { k } + T _ { 2 } x _ { k } ^ { [ 2 ] } + T _ { 3 } x _ { k } ^ { [ 3 ] }
$$

where:

$$
\left\{ \begin{array} { c } { T _ { 1 } = m _ { 1 } + n _ { 0 } B _ { 1 } } \\ { T _ { 2 } = m _ { 2 } + \left( n _ { 0 } { \otimes } B _ { 2 } \right) } \\ { T _ { 2 } = m _ { 3 } + \left( n _ { 0 } { \otimes } B _ { 3 } \right) } \end{array} \right.
$$

On the basis of the control strategy outlined above, the earlier development is then repeated whenever the operating point changes in the output trajectory.

# B. Simulation Study

Asa means of evaluating the performance of the designed technique，the trajectory tracking problem for reactor's concentrations was examined. As a reference output trajectory around the nominal operating points,a randomstepformsignalisselectedasfollows: $x _ { k , n _ { i } } = 1 . 0 3 m o l / l$ and $x _ { k , n _ { i + 1 } } = 1 . 0 9 m o l / l$ Simulating operating points fixed randomly along a required trajectory is the primary objective of this study. A random selection of four points appears to be effective in displaying a reliable result. In Fig.2 the output variable has been defined as fuzzy partitions.

![](images/3175c344102bace9c3101b746700367023d985e6f0883d72bd179bb76794d6fc.jpg)  
Figure 2.Fuzzy sets partition

However, we noted the presence of the tracking error in this study，which does not show a remarkable physical influence.But, its decrease can be ensured after the number of random operating points is increased.

Also, the control signal showed a satisfactory dynamic, which is characterized by an absence of the undesirable overshoot and a significantly decreased stabilizing time.

![](images/7714d6010efb7bef84a1a03268bc53816e7b020f5c7b06ab7cdb4ed101774c64.jpg)  
Figure 3．Fuzzy-PSO control signal between 2 operating points = 1.745mol/l and Xx ni+1 $x _ { \boldsymbol { k } , n _ { i + 1 } } = 1 . 7 9 \ m o l / l )$

For the PSO algorithm the following features have been specified: Number of particles:25, the varying parameters $w _ { k } , L _ { 1 }$ and $L _ { 2 }$ are respectively selected $\mathrm { a s } : 0 . 5$ ,3 and 3.An illustration of the progression of the control variable is shown in Fig.3.According to this figure, three intermediate operating points exist as follows: $X _ { n , l _ { 1 } } = 1 . 7 5 5 m o l / l ,$ $X _ { n , I _ { 2 } } = 1 . 7 7 m o l / l$ and $X _ { n , I _ { 3 } } = 1 . 7 8 m o l / l$

The control signal displayed acceptable behavior, as evidenced by an absence of undesired overshoots and a notable shortening of the stabilizing time.During the second part of this simulation study, the fuzzy-PSO controller was investigated. This study compares the performance of fuzzy, analytic,and fuzzy-PSO control techniques,and the results are presented in Fig.4,Fig. 5 and Fig. 6.A significant aspect of this simulation study analysis is that it focuseson diagnosing the local control achievements in each of the various cases studied.A full summary of the findings of the comparative study, including trajectory tracking and control law dynamics,is presented in Fig.7 and Fig.8.These figures illustrate a reasonable agreement between the reference trajectory tracking and the current system output. A further observation is that during the transient regime,the simulated fuzzy-PSO,analytic,and Fuzzy state variables were immediately attracted to the origins.As far as the controlled variables were concerned, their behavior did not indicate inadmissible overestimation. However, the fuzzy-PSO technique clearly demonstrates its superiority over the other two methods. There was indeed a problem with steady stateerrorwith the analytical-based FBLmethod. Nevertheless, a near-perfect convergence to the set point is demonstrated in the case of fuzzy-PSO optimization.

![](images/c9a24991240e08f0f17911f07f7b409019a433cd2da407c0be80761bfad0c51c.jpg)  
Figure 4.Dynamic of the state variable $X _ { 1 }$

![](images/1e490ddba02493757b7e85c48538ff4330b84220c23e3cf75a8943eb0361afb2.jpg)  
Figure 5.Dynamic of the state variable $X _ { 2 }$

![](images/f0a275b7c05c506cf0bc7aad01be73a026e047c8af526998ed329d65597e7117.jpg)  
Figure 6.Local control input

![](images/c5127ef50c269f839fbf94be09e01a163850667d77476680c165062e034176a1.jpg)  
Figure 7.Output desired rajectory

![](images/f67eee9dede7e120e71b59b78d8dbc5b77679ad09284a75be20a6e197455f106.jpg)  
Figure 8.Output trajectory tarcking

# VIII. CONCLUSION

A fuzzy-PSO discrete-time control approach has been developed in this paper. Several topological features have been taken into consideration in the development of the scheme.Considering that the analytical calculation of the intermediary pointsrequiressignificant running time, implementing the analytical scheme for real-time tracking control applications can be delicate.To overcome this challenge，a discrete fuzzy PSO controller has been implemented in combination with an analytical FBL-based control scheme.

It has been determined that a structured iterative algorithm can be used to implement the suggested controller. In terms of stability,accuracy,and rapidity, the controlled systems showed improved response behavior. Meta-heuristic optimization techniques can be used to improve this work by specifying the appropriate number of intermediate points along the trajectory.A promising direction for this work is the solution to robustness problems associated with random external disturbances and/or model parameter variations.

# REFERENCES

[1]W.Kang,J. Krener,“Extended Quadratic Controller Normal Form and Dynamic S Under reviewtate Feedback Linearization of Nonlinear Systems,” SIAM Journal on Control and Optimization. vol. 2, pp. 1319-1337,2006.   
[2]S.Charfeddine and H. Jerbi,“Synthesis ofa Polynomial Discrete Time Control Approach for NonlinearSystems”, $1 7 ^ { \mathrm { t h } }$ International Conference on Methodsand Models in Automation and Robotics, MMAR,Poland, pp.391-396,August,2013.   
[3]A. Isidiri,“NonlinearControl Systems,"2nd ed.New York: Springer, 1998.   
[4] Q.Chunjiang,“Output Feedback Control of a Class of Nonlinear Systems:a Nonseparation Principale Paradigm,”IEEE Transactions on Automatic Control,vol.47,pp.1710-1715,2020.   
[5] H.K.Khalil,“Nonlinear Systems,”Prentice Hall， Upper Saddle River,NJ,1996.   
[6] H.Nijmeijer,A.J.Vander Schaft,“Nonlinear Dynamical Control Systems,” New York: Springer.   
[7] S.Charfeddine and H.Jerbi,，Benchmarking of Analytical and Advanced Nonlinear Tracking Approaches. Journal of Eng. Research, JER,Vol.9,No(3A), pp.250-267,2021.   
[8] J.S. Shamma,M.Athans,“Gain Scheduling:Potential Hazards and Possible Remedies,” IEEE Control Systems Magazine,vol.12, pp. 101-107,1992.   
[9] J.S. Shamma,M. Athans M.“Guaranteed Properties of Gain Scheduled Control for Linear Parameter-Varying Plants,” Automatica. vol. 27, pp.559-564,1991.   
[10] S. Charfeddine and H. Jerbi, A Design Improvement of a Discrete-Time gain Scheduling Control using a Heuristic Optimization Method. IJCAS,Vol.21,No1, pp.1-11,2021.   
[11] S.G.Nersesov,“On the Stability and Control of Nonlinear Dynamical Systemsvia Vector LyapunovFunctions,” IEEE Transactionson Automatic Control,vol.51,pp.203-215,2006.   
[12] S. Charfeddine, H.Jerbi,L.Sbita,‘NonLinear Dicsrete -Time Gain Scheduling Control for Affine NonLinear Polynomial Systems,” IREMOS: International Review on Modellng and Simulations,vol. 6, pp. 1031-1041,2012.   
[13] L.C.Limquecco,J. C. Kantor,“Nonlinear Output Fedback Control ofanExothermic Reactor,”ComputersChemical Engineering Science,vol.14,pp.427-437,1990.   
[14] M.W. McConley, B.D.Appleby,M. A. Dahleh,“A Computationally Effcient Lyapunov-Based Scheduling Procedure for Control of Nonlinear Systems with Stability Guarantees,”IEEE Transactions on Automatic Control,vol.45,pp.33-49,2000.   
[15]W.Pedrycz, J.F.Peters,“Hierarchical Fuzzy Controllers:Fuzzy Gain Scheduling,”In:Proceedings of the International Conference IEEE, Computational Cybernetics and Simulation.vol. 2, pp.1139-1143, 1997.   
[16] X.Daoyi,L. Shuyong,P. Zhiling,“Domain of Attraction of Nonlinear Discrete Systems with Delays,”Computers and Mathematics with Applications,vol. 38,pp.155-162,1999.   
[17] D. Driankov, R.Palm, U. Rehfuess,“A Takagi-Sugeno Fuzzy Gain-Scheduler,” In: Proceedings of the $5 ^ { \mathrm { t h } }$ IEEE International Conference Fuzzy Systems.vol.2,pp.1053-1059,1996.   
[18]R.Genesio，M.Tartaglia,A.Vicino,“OntheEstimationof Asymptotic Stability Regions: State of Art and New Proposals."IEEE Transactions on Automatic Control, vol.30,pp.747-755,1985.   
[19]E.Noldus,M.Loccufier M. (1995),“A New Trajectory Reversing Method ofthe Estimation of Asymptotic StabilityRegions,” International Journal ofControl,vol. 61,pp.917-932,1995.   
[20] R. Genesio, A. Vicino,"New Techniques for Constructing Asymptotic Stability of Dynamical Systems"IEEE Transactions on Circuits and Systems,vol.30,pp.747-755,1985.   
[21] R. Palm, C. Stutz, T. Runkler,“A Control Sequence Generator for Fuzzy Gain Schedulers,” In: Proceedings of the $\bar { 3 } 9 ^ { \mathrm { t h } }$ IEEE Conference Decision and Control,vol.1,pp.370-375,2000.   
[22] P. Sarma,“Multivariable Gain-Scheduled Fuzzy Logic Control of an ExothermicReactor,"EngineeringApplicationsofArtificial Intelligence.vol.14,pp.457-471,2001.   
[23] L.K. Wong,H.F. Leung,K. S. Tam,“Lyapunov-Function-Based Design of Fuzzy Logic Controllers and its Application on Combining Controllers”EETransactionsonIndustrialElectronics.vol.45,pp 502-509,1998.   
[24] W.J.Jemai, H.Jerbi, M.NAbdelkrim,Nonlinear state feedback design for continuous polynomial systems. Int. J. Control Autom. Syst.9, 566-573 (2011). https://doi.0rg/10.1007/s12555-011-0317-x   
[25] S. Charfeddine,A. Boudjemline, S.ben aoun,H. Jerbi,M Kchaou, O. Alshammari, Z.Elleuch,R.Abbassi, Design of a Fuzzy Optimization Control Optimization Control Structure for Nonlinear Systems:A Disturbance-Rejection Method. Applied Sciences, Vol. 11, $\mathrm { N } ^ { \circ } 6$ pp.1- 26,2021.   
[26] S. Charfeddine,H. Jerbi,“Synthesis of a Nonlinear Control System for Disturbance Rejection in Periodic Process,” $9 ^ { \mathrm { t h } }$ International Multi-Conference on Systems, Signals and Devices, SSD,Germany, pp.1-6, 2012.   
[27] A.Graham,“KroneckerProductsand Matrix Calculuswith Applications.,”Chichester: Ellis Herwood.   
[28] S. Charfeddine and H. Jerbi.A Survery of Nonlinear Gain Scheduling Design Control of Continuous and Discrete Time Systems.IJMIC: International Journal Modeling,Identification and Control,Vol.19, ${ \mathrm { N } } ^ { \circ } 3$ ,pp.203-216,2013.   
[29] S. Charfeddine,H. Jerbi and L. Sbita, "Polynomial Approach to the Linearizing Control of the Discrete Analytical Nonlinear Systems", the International Renewable Energy Congress, IREC,pp.398-402, March 2014.   
[30] H.Jerbi,Estimations of the Domainsof Atraction for Classes of Nonlinear Continuous Polynomial Systems. Arab J SciEng 42, 2829- 2837 (2017). https://doi.0rg/10.1007/s13369-017-2513-3.   
[31] F Hamidi,H Jerbi,W Aggoune,M DjemaiEnlarging the domain of attraction in nonlinear polynomial systems, International Journal of Computers Communications &control,2013,vol 8,4,pp.538-548.   
[32] S. Boubaker,M. Djemai; N. Manamanni, F.M'Sahli. Active modes and switching instants identification for linear switchedsystems based on discrete particle swarm optimization. Appl. Soft Comput. 2014,14, 482-488.   
[33] S.Park;N.Song,W.Yu,D.Kim.PSR:PSO-based signomialregression model. Int. J. Fuzzy Log. Intell. Syst. 2019,19, 307-314.   
[34] M.Bauer.Poli，R.；Kennedy，J.；Blackwell，T.Particle swarm optimization. Swarm Intell.2007,1,33-57.   
[35] M. Bauer,L. K. Craig,“Economic Assessment of Advanced Process Control- A Survey and Framework,” Journal of Process Control. vol. 18,pp.2-18,2008.   
[36]F.V.D.Bergh，A.P.Engelbrecht.Astudyofparticleswarm optimization particle trajectories.Inf. Sci.2006,176,937-971.   
[37] M.Bauer Clerc,M.；Kennedy, J.The particle swarm—Explosion, stability，and convergence in a multidimensional complex space. IEEETrans.Evol. Comput. 2002,6,pp.58-73.   
[38] W.H. Ray,“Advanced Process Control,”New York: McGraw-Hill, 58-59,1981.
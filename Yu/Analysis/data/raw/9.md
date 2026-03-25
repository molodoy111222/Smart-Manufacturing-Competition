# Distributed Fixed-Time Nonsingular Terminal Sliding Mode Time-Varying Formation Control of ASVs Based on Hierarchical Control Mechanism

XIAOLONG WANG, ZHEN WANG, ZUNMIN LI, AND YANLIANG BI

Ocean College, Binzhou Polytechnic, Binzhou 256603, China Corresponding author: Yanliang Bi (yanliangbi2019@126.com)

This work was supported by the National Natural Science Foundation of China (NSFC) under Grant 51876107.

ABSTRACT This paper presents a distributed fixed-time nonsingular terminal sliding mode (FxTNTSM) time-varying formation control scheme based on a hierarchical control mechanism (HCM) for autonomous surface vessels (ASVs) with model parameter uncertainties and unknown environment disturbances. The HCM includes a distributed estimation layer and a local time-varying formation control layer. Specifically, in the distributed estimation layer, a distributed fixed-time estimator (DFxTEO) is designed to estimate the leader’s state information. In the local time-varying formation control layer, a fixed-time integral sliding mode disturbance observer (FxTISMDO) is designed to estimate the compound disturbances lumped by uncertain dynamics and unknown ocean environment disturbances within a fixed settling time. A distributed time-varying formation control law for multiple ASVs is developed by incorporating the DFxTEO and the FxTISMDO into the FxTNTSM technique. Theoretical analyses and simulation studies show that the developed formation control law enables the multiple ASVs to achieve the desired formation control, and the formation errors can converge to the origin within a fixed settling time.

INDEX TERMS Autonomous surface vessels, distributed fixed-time estimator, time-varying formation control, fixed-time integral sliding mode disturbance observer.

# I. INTRODUCTION

During the past years, autonomous surface vessels (ASVs) have been deployed to accomplish various marine missions, such as ocean exploration, rescue, surveillance, etc. [1], [2], [3], [4], [5], [6]. For some complex tasks, compared with a single ASV, the collaboration of multiple ASVs is more efficient and robust. In particular, formation control, a key area of cooperative control for ASVs, has garnered significant research interest and made substantial progress [7], [8], [9], [10], [11].

In practice, ASVs operating in complex marine environments are inevitably subjected to unknown time-varying disturbances from the ocean. Additionally, the mathematical models of ASVs often involve parameter uncertainties. These factors pose challenges for the formation control design of ASVs. To address the uncertainties and disturbances of systems, a variety of methods are adopted, such as state observer [12], robust adaptive technique [13], adaptive dynamic programming [14], disturbance observer (DOB) [15], and so on. In [16], considering the model uncertainties and disturbances, Lu et al. designed an adaptive formation control strategy for multiple underactuated ASVs by utilizing the minimal learning parameter (MLP) technique and a DOB. Yu et al. proposed a practical formation tracking protocols for ASVs in [17], where the distributed extended state observers (ESOs) were constructed to observe the integrated uncertainties. In [18], Peng et al. introduced a distributed formation maneuvering control scheme for ASVs, where a nonlinear ESO was used to obtain the estimates of the unmeasured velocity vector and unknown uncertainties and disturbances. In [19], Zhou et al. developed a distributed event-triggered observer-based formation control strategy for multiple ASVs, where the neural networks (NNs) and adaptive estimators were used to approximate unknown unmodeled dynamics. In [20], Zhang et al. proposed a bearing-based distributed formation control law for underactuated ASVs, where the adaptive radial basis function NNs (RBFNNs) were utilized to approximate the compound uncertainties arising from uncertain mode parameters, unknown disturbances and input saturation. In [21], Wang et al. designed an adaptive NN formation control law for ASVs, where adaptive NNs and auxiliary dynamic system were employed to handle system uncertainties and actuator input saturation.

Notably, the aforementioned literature mainly focused on the asymptotic convergence of the system. However, it is vital to achieve stability within a finite settling time [22], [23], [24]. Therefore, finite-time (FT) stability is introduced into the formation control problem for multiple ASVs [25], [26], [27], [28]. In [25], considering the underactuated ASVs with the model uncertainties and unknown disturbances, Huang et al. proposed a leader-follower FT NN formation control scheme, where the lump disturbances were estimated adopting the RBFNNs. In [26], Lin et al. proposed an FT prescribed performance formation control law for underactuated ASVs by introducing a barrier Lyapunov function (BLF) and the self-structuring NNs into the backstepping design framework. In [27], Naderolasli et al. designed an FT leader-following formation strategy for ASVs by combining with the FT BLF and dynamic surface control, where a sliding mode DOB was applied to compensate for the unknown disturbances. In [28], Jiang et al. designed a nonsingular FT distributed leader-following formation controller by utilizing the command filter backstepping method for multiple unmanned surface vessels, where the RBFNNs and MLP were applied to handle the unknown parameters and the disturbances.

Although FT control can guarantee better formation tracking performance for the ASVs, the determination of the settling time relies on the initial condition of the system. Fixed-time $( \mathrm { F x T } )$ control provides a systematic framework that ensures the convergence time is irrelevant to the system’s initial state [29], [30]. In [31], Huang et al. proposed a practically $\mathrm { F x T }$ formation control scheme for underactuated ASVs based on an event-triggered mechanism. In [32], considering unknown dynamics, disturbances, input saturations and time-varying delays, Wang et al. proposed an $\mathrm { F x T }$ formation control scheme of fully-actuated ASVs by combining the predictor-based RBFNN with the adaptive terminal sliding mode (TSM) technique. In [33], based on nonsingular FxT sliding mode technique, Ding et al. proposed a distributed fast FxT formation tracking control scheme including an estimator layer and a local control layer. Based on a constructed $\mathrm { F x T }$ nonsingular terminal sliding mode (FxTNTSM) manifold in [34], Ren et al. designed a distributed $\mathrm { F x T }$ cooperative control law for multiple ASVs, where an $\mathrm { F x T }$ DOB was designed to estimate the unknown disturbances and the actuator faults. In [35], Guo et al. introduced an adaptive FxT cooperative formation control approach for ASVs, where an adaptive robust term was utilized to estimate the residuals of the RBFNN and the external perturbations.

Inspired by the above discussion, this paper investigates a distributed time-varying formation control (DTFC) problem for multiple ASVs with model parameter uncertainties and unknown environment disturbances based on a hierarchical control mechanism (HCM). The HCM includes a distributed estimation layer and a local time-varying formation control layer. In the distributed estimation layer, a distributed $\mathrm { F x T }$ estimator (DFxTEO) is designed to estimate the leader’s state information. Meanwhile, the local time-varying formation control layer develops a DTFC law for each ASV by incorporating the DFxTEO and an $\mathrm { F x T }$ integral sliding mode disturbance observer (FxTISMDO) into the FxTNTSM technique, where the FxTISMDO is designed to estimate the compound disturbances lumped by uncertain dynamics and unknown environment disturbances within a fixed settling time. The main contributions are listed as follows:

1) Based on HCM, the complex DTFC problem is decomposed into two simple sub-problems in the distributed estimation layer and the local time-varying formation control layer. The proposed control mechanism provides a general analytical framework for similar research on multi ASVs formation control design.   
2) The FxT sliding mode surfaces in [34], [36], and [37] are designed as piecewise functions to avoid the singularity issue, which makes the control law structurally complex. Compared to [34], [36], and [37], a simplestructured FxNTSM surface is presented. The designed FxNTSM surface not only ensures that the system state converges to the origin of the sliding mode phase within a fixed settling time, but also avoids a piecewise structure, thereby reducing the computational burden of the system and making it easier to implement.

Notations: $\mathbb { R } ^ { n }$ is the n-dimensional real space. Denote a vector $\mathbf { \Psi } \mathbf { x } ~ = ~ [ x _ { 1 } , \dots , x _ { n } ] ^ { T }$ , $\| { \pmb x } \|$ is Euclidean norm, $\operatorname { d i a g } ( x )$ is a diagonal matrix, $| \boldsymbol { x } | ^ { \alpha } = [ | x _ { 1 } | ^ { \alpha } , \dots , | x _ { n } | ^ { \alpha } ] ^ { \mathrm { T } }$ , $\mathrm { s i g } ^ { \alpha } ( x ) =$ $[ \mathsf { s g n } ( x _ { 1 } ) | x _ { 1 } | ^ { \alpha }$ , . . . , $\mathrm { s g n } ( x _ { n } ) | x _ { n } | ^ { \alpha } , ] ^ { \mathrm { T } }$ . $\lambda _ { \mathrm { m i n } } ( \cdot )$ represents the minimum eigenvalue of a matrix. $\textbf { \textit { A } } \otimes \textbf { \textit { B } }$ denotes the Kronecker product of matrix $\pmb { A }$ and matrix $\pmb { B }$ .

# II. PRELIMINARIES AND PROBLEM FORMULATION

# A. PRELIMINARIES

Define a digraph $ { \boldsymbol { \nu } } _ { \mathrm { ~ \scriptsize ~ = ~ } } (  { \mathcal { Q } } ,  { \mathcal { E } } )$ with the node set $\mathcal { Q } ^ { \mathrm { ~ ~ } } =$ $\{ q _ { 1 } , \dots , q _ { N } \}$ and the edge set ${ \mathcal { E } } \subseteq { \mathcal { Q } } \times { \mathcal { Q } }$ . Define the adjective matrix as $\mathcal { A } = [ a _ { i j } ] \in \mathbb { R } ^ { N \times N }$ , where $a _ { i j } = 1$ if $( q _ { j } , q _ { i } ) \ \in \mathcal { E }$ , otherwise $a _ { i j } ~ = ~ 0$ . The Laplacian matrix is notated as ${ \mathcal { L } } = { \mathcal { G } } - A$ , where ${ \mathcal { G } } = \mathrm { d i a g } ( g _ { 1 } , . . . , g _ { n } )$ with $g _ { i } =$ $\textstyle \sum _ { j = 1 } ^ { N } a _ { i j }$ . In addition, $\bar { \mathcal { V } } = ( \bar { \mathcal { Q } } , \bar { \mathcal { E } } )$ with $\bar { \mathcal { Q } } = \{ q _ { 0 } , q _ { 1 } , \ldots , q _ { N } \}$ and $\bar { \mathcal { E } } \subseteq \bar { \mathcal { Q } } \times \bar { \mathcal { Q } }$ is an extension of $\mathcal { G }$ to denote the communication relationship of the system including $_ \mathrm { N }$ followers and one leader. Notate $B = \mathrm { d i a g } ( b _ { 1 } , \cdot \cdot \cdot , b _ { N } )$ as the adjacency matrix related to $\bar { \mathcal { V } }$ , where $b _ { i } = ~ 1$ if the ith follower has access to the leader’s information, otherwise $b _ { i }$ equals to 0.

Assumption $^ { l }$ : There has a spanning tree in $\bar { \mathcal { G } }$ rooted by the leader.

Lemma $^ { l }$ [38]: If Assumption 1 holds, then the eigenvalues of $\mathcal { H } = \mathcal { L } + B$ have positive real parts.

Lemma 2 [30]: Consider a system

$$
\dot { \pmb { \varphi } } ( t ) = f ( \pmb { \varphi } ( t ) ) , \pmb { \varphi } ( t _ { 0 } ) = \pmb { \varphi } _ { 0 }
$$

where $\varphi \in \mathbb { R } ^ { n }$ , $t _ { 0 }$ is the initial time and $f ( \pmb \varphi ( t ) )$ is a nonlinear function. If there exists a continuously positive definite function $V ( \pmb \varphi ( t ) )$ such that the solution $\varphi ( t , \pmb { \chi } _ { 0 } )$ of the system (1) satisfies $\dot { V } \leq - \gamma _ { 1 } V ^ { \alpha _ { 1 } } - \gamma _ { 2 } V ^ { \alpha _ { 2 } }$ with $\gamma _ { 1 }$ , $\gamma _ { 2 } > 0$ $0 < \alpha _ { 1 } < 1$ and $\alpha _ { 2 } > 1$ , then the system (1) is $\mathrm { F x T }$ stable and the settling time is within $\begin{array} { r } { T _ { s } \leq \frac { 1 } { \gamma _ { 1 } ( 1 - \alpha _ { 1 } ) } + \frac { 1 } { \gamma _ { 2 } ( \alpha _ { 2 } - 1 ) } } \end{array}$ .

Lemma 3 [39]: If $z _ { 1 } , \cdots , z _ { n } \geq 0$ , then

$$
\left\{ \begin{array} { l l } { \displaystyle { \sum _ { k = 1 } ^ { n } z _ { k } { ^ { \beta _ { 1 } } } \geq \left( \sum _ { k = 1 } ^ { n } z _ { k } \right) ^ { \beta _ { 1 } } } , } & { 0 < \beta _ { 1 } < 1 } \\ { \displaystyle { \sum _ { k = 1 } ^ { n } z _ { k } { ^ { \beta _ { 2 } } } \geq n ^ { 1 - \beta _ { 2 } } \left( \sum _ { k = 1 } ^ { n } z _ { k } \right) ^ { \beta _ { 2 } } } , } & { \beta _ { 2 } \geq 1 } \end{array} \right.
$$

# B. ASV KINEMATIC AND DYNAMIC MODELS

Consider the DTFC system including $_ \mathrm { N }$ follower ASVs and one leader, the mathematical model of the ith ASV is given by [40]

$$
\left\{ \begin{array} { l l } { \dot { \boldsymbol { \eta } } _ { i } = \boldsymbol { J } ( \psi _ { i } ) \boldsymbol { \upsilon } _ { i } } \\ { \boldsymbol { M } _ { i } \dot { \boldsymbol { \upsilon } } _ { i } + \boldsymbol { C } _ { i } ( \boldsymbol { \upsilon } _ { i } ) \boldsymbol { \upsilon } _ { i } + \boldsymbol { D } _ { i } ( \boldsymbol { \upsilon } _ { i } ) \boldsymbol { \upsilon } _ { i } = \boldsymbol { d } _ { i } + \boldsymbol { \tau } _ { i } } \end{array} \right.
$$

where $\pmb { \eta } _ { i } = [ x _ { i } , y _ { i } , \psi _ { i } ] ^ { \operatorname { T } } \left( i = 1 , \ldots , N \right)$ denotes the position and yaw angle vector of the ith ASV in the north-east frame; $\mathbf { \nu } _ { i } ~ = ~ [ u _ { i } , \nu _ { i } , r _ { i } ] ^ { \mathrm { T } }$ is the velocity vector in the body-fixed frame; ${ \boldsymbol { \tau } } _ { i } ~ = ~ [ \tau _ { u , i } , \tau _ { \nu , i } , \tau _ { r , i } ] ^ { \mathrm { T } }$ represents the control input vector; $\pmb { d } _ { i } = [ d _ { u , i } , d _ { \nu , i } , d _ { r , i } ] ^ { \mathrm { T } }$ is unknown disturbance vector; $\pmb { J } ( \psi _ { i } )$ is rotation matrix; $M _ { i }$ is the positive-definite inertia matrix; $c _ { i } ( \upsilon _ { i } )$ is the Coriolis and centripetal matrix; $D _ { i } ( \upsilon _ { i } )$ is the damping matrix. They are respectively given by

$$
\begin{array} { r l } & { J ( \psi _ { i } ) = [ \begin{array} { c c c } { \cos \psi _ { i } } & { - \sin \psi _ { i } } & { 0 } \\ { \sin \psi _ { i } } & { \cos \psi _ { i } } & { 0 } \\ { 0 } & { 0 } & { 1 } \\ { 0 } & { 0 } & { 0 } \end{array} ] } \\ & { M _ { i } = [ \begin{array} { c c c } { m _ { 1 1 , i } } & { 0 } & { 0 } \\ { 0 } & { m _ { 2 2 , i } } & { m _ { 2 3 , i } } \\ { 0 } & { m _ { 3 2 , i } } & { m _ { 3 3 , i } } \end{array} ] } \\ & { C _ { i } = [ \begin{array} { c c c c } { 0 } & { 0 } & { - m _ { 2 2 , i } \nu _ { i } - m _ { 2 3 , i } \nu _ { i } ^ { - } } \\ { 0 } & { 0 } & { 0 } & { m _ { 1 1 , i } \alpha _ { i } } \\ { m _ { 2 2 , i } \nu _ { i } + m _ { 2 3 , i } \nu _ { i } - m _ { 1 1 , i } \alpha _ { i } } & { 0 } & { m _ { 1 2 , i } } \\ { 0 } & { 0 } & { 0 } & { 0 } \\ { 0 } & { d _ { 2 2 , i } ( \nu _ { i } , r _ { i } ) } & { d _ { 3 3 , i } ( \nu _ { i } , r _ { i } ) } \\ { 0 } & { d _ { 2 3 , i } ( \nu _ { i } , r _ { i } ) } & { d _ { 3 3 , i } ( \nu _ { i } , r _ { i } ) } \end{array} ] } \\ &  D _ { i } ( \upsilon _ { i } ) = [ \begin{array} { c c c } { { \overbrace { d _ { 1 1 , i } ( u ) } } } & { 0 } & { 0 } \\ { 0 } & { { \overbrace { d _ { 2 2 , i } ( \nu _ { i } , r _ { i } ) } } } & { 0 } \\ { 0 } & { { \overbrace { d _ { 2 3 , i } ( \nu _ { i } , r _ { i } ) } } } &   \overbrace  d _ { 3 3 , i }  \end{array} \end{array}
$$

where $m _ { 1 1 , i } ~ = ~ m _ { i } - X _ { \dot { u } , i } , ~ m _ { 2 2 , i } ~ = ~ m _ { i } - Y _ { \dot { \nu } , i } , ~ r$ $m _ { 2 3 , i } ~ =$ $m _ { i } \cdot x _ { g , i } - Y _ { \dot { r } , i } , m _ { 3 2 , i } = m _ { i } \cdot x _ { g , i } - N _ { \dot { \nu } , i } , m _ { 3 3 , i } = I _ { z , i } - N _ { \dot { r } , i } ,$ $d _ { 1 1 , i } ( u _ { i } ) ~ = ~ - ( X _ { u , i } + X _ { | u | u , i } | u _ { i } | )$ , $d _ { 2 2 , i } ( \nu _ { i } , r _ { i } ) ~ = ~ - ( Y _ { \nu , i } ~ +$ $Y _ { | r | \nu , i } | r _ { i } | + Y _ { | \nu | \nu , i } | \nu _ { i } | )$ , $d _ { 2 3 , i } ( \nu _ { i } , r _ { i } ) = - ( Y _ { \nu , i } + Y _ { | r | \nu , i } | r _ { i } | +$ $Y _ { | \nu | \nu , i } \left| \nu _ { i } \right| )$ , $d _ { 3 2 , i } ( \nu _ { i } , r _ { i } ) = - ( N _ { \nu , i } + N _ { | r | \nu , i } | r _ { i } | + N _ { | \nu | \nu , i } | \nu _ { i } | ) ,$ , and $d _ { 3 3 , i } ( \nu _ { i } , r _ { i } ) = - ( N _ { \nu , i } + Y _ { | r | r , i } | r _ { i } | + N _ { | \nu | r , i } | \nu _ { i } | )$ with $m _ { i }$ being the mass of ASV, $x _ { g , i }$ being the distance between the gravity center and the origin in body-fixed frame, and X, Y and $N _ { \ast }$ being the hydrodynamic coefficients, respectively.

In practical applications, the system parameter matrices $M _ { i }$ and $c _ { i }$ and the vector $\pmb { D } _ { i }$ are bounded. In addition, the accurate system parameter matrices may be difficult to obtaion, thus we divide the system parameter matrices into the nominal parts and the uncertain parts, specifically, $M _ { i } =$ $M _ { 0 , i } + \Delta M _ { i }$ , $\pmb { C } _ { i } = \pmb { C } _ { 0 , i } + \Delta \pmb { C } _ { i }$ and $\pmb { D } _ { i } = \pmb { D } _ { 0 , i } + \Delta \pmb { D } _ { i }$ , where $M _ { 0 , i } , C _ { 0 , i }$ and $\pmb { D } _ { 0 , i }$ are the nominal parts and $\Delta M _ { i }$ , $\Delta C _ { i }$ and $\Delta { { D } _ { i } }$ are the uncertain parts.

Assumption 2: $\pmb { d } _ { i }$ is unknown and time-varying, and there exists a constant $\bar { \pmb { d } } _ { i } > 0$ such that $\| \pmb { d } _ { i } \| \le \bar { d } _ { i }$ .

Setting $\pmb { \eta } _ { 1 , i } = \pmb { \eta } _ { i }$ and $\pmb { \eta } _ { 2 , i } = \dot { \pmb { \eta } } _ { i }$ , according to (3), we have

$$
\begin{array} { r l } & { \pmb { \dot { \eta } } _ { 1 , i } = \pmb { \eta } _ { 2 , i } } \\ & { \pmb { \dot { \eta } } _ { 2 , i } = \pmb { J } _ { i } ( \psi _ { i } ) \pmb { M } _ { 0 , i } ^ { - 1 } \pmb { \tau } _ { i } + \pmb { F } _ { i } } \end{array}
$$

where $\begin{array} { r c l } { { F _ { i } } } & { { = } } & { { J _ { i } ( \psi _ { i } ) S _ { i } ( r _ { i } ) { \pmb { \upsilon } } _ { i } \ + \ J _ { i } ( \psi _ { i } ) { \pmb { M } } _ { 0 , i } ^ { - 1 } ( - { \pmb { C } } _ { i } ( { \pmb { \upsilon } } _ { i } ) { \pmb { \upsilon } } _ { i } \ - } } \end{array}$ $\pmb { { D } } _ { i } ( \pmb { \upsilon } _ { i } ) \pmb { \upsilon } _ { i } - \Delta \pmb { M } _ { i } \pmb { \dot { \upsilon } } _ { i } + \pmb { d } _ { i } )$ is compound disturbance vector with

$$
S _ { i } ( r _ { i } ) = { \left[ \begin{array} { l l l } { 0 } & { - r _ { i } } & { 0 } \\ { r _ { i } } & { 0 } & { 0 } \\ { 0 } & { 0 } & { 0 } \end{array} \right] }
$$

The virtual leader’s trajectory is $\pmb { \eta } _ { 0 } ( t ) ~ = ~ [ x _ { 0 } ( t ) , y _ { 0 } ( t )$ , $\psi _ { 0 } ( t ) ] ^ { \mathrm { T } }$ with $x _ { 0 } ( t ) , y _ { 0 } ( t )$ and $\psi _ { 0 } ( t )$ being three components in surge, sway and heave, respectively, which is planned according to some certain mission.

Assumption 3: The three components of $\eta _ { 0 } ( t )$ and their first two time derivatives are bounded.

The control objective is to propose a distributed FxT time-varying formation control scheme for ASVs under Assumptions 1-3 aimed at maintaining a desired relative position between each follower and the leader, which ensures that all ASVs move in a specific formation pattern with formation errors converging to the origin within a fixed settling time.

# III. MAIN RESULTS

# A. CONSTRUCTION OF DFXTEO

Since the leader’s state information is only available to a subset of followers, this subsection aims at constructing a $\mathrm { D F x T E O }$ for the distributed estimation layer to obtain the estimate information of the leader’s position and velocity.

Notate $\dot { \pmb { \eta } } _ { 0 } = \pmb { \xi } _ { 0 }$ with $\pmb { \xi } _ { 0 }$ being the leader’s velocity vector, then the DFxTEO for the ith ASV is constructed as

$$
\begin{array} { r l } & { \dot { \hat { \eta } } _ { 0 , i } = \hat { \xi } _ { 0 , i } - \kappa _ { 1 , i } \mathrm { s i g } ^ { p } ( \pmb { \Pi } _ { 1 , i } ) - \kappa _ { 2 , i } \mathrm { s i g } ^ { q } ( \pmb { \Pi } _ { 1 , i } ) } \\ & { \dot { \hat { \xi } } _ { 0 , i } = - \kappa _ { 3 , i } \mathrm { s i g } ^ { p } ( \pmb { \Pi } _ { 2 , i } ) - \kappa _ { 4 , i } \mathrm { s i g } ^ { q } ( \pmb { \Pi } _ { 2 , i } ) - \pmb { \Gamma } _ { i } \mathrm { s g n } ( \pmb { \Pi } _ { 2 , i } ) } \end{array}
$$

where $\widehat { \pmb { \eta } } _ { 0 , i }$ and $\hat { \pmb { \xi } } _ { 0 , i }$ respectively represent the estimates of $\pmb { \eta } _ { 0 }$ and $\xi _ { \mathrm { 0 } } , \kappa _ { \gamma , i } ~ ( \gamma ~ = ~ 1 , 2 , 3 , 4 )$ and $\Gamma _ { i }$ are positive definite design matrixes, $0 ~ < ~ p ~ < ~ 1$ and $q \ > \ 1$ are positive consta $\begin{array} { r l } { } & { \displaystyle \mathfrak { n } \mathfrak { t s } , \Pi _ { 1 , i } = \sum _ { j = 1 } ^ { N } a _ { i j } ( \hat { \eta } _ { 0 , i } - \hat { \eta } _ { 0 , j } ) + b _ { i } ( \hat { \eta } _ { 0 , i } - \eta _ { 0 } ) } \\ & { \displaystyle : \sum _ { j = 1 } ^ { N } a _ { i j } ( \hat { \xi } _ { 0 , i } - \hat { \xi } _ { 0 , j } ) + b _ { i } ( \hat { \xi } _ { 0 , i } - \xi _ { 0 } ) . } \end{array}$

Notate the estimation error as $\tilde { \pmb { \eta } } _ { 0 , i } = \hat { \pmb { \eta } } _ { 0 , i } - \pmb { \eta } _ { 0 }$ and $\tilde { \pmb { \xi } } _ { 0 , i } =$ $\hat { \pmb { \xi } } _ { 0 , i } - \pmb { \xi } _ { 0 }$ , and then the error dynamics of the DFxTEO are

$$
\begin{array} { r l } & { \dot { \tilde { \eta } } _ { 0 , i } = \xi _ { 0 , i } - \kappa _ { 1 , i } \mathrm { s i g } ^ { p } ( \pmb { \Pi } _ { 1 , i } ) - \kappa _ { 2 , i } \mathrm { s i g } ^ { q } ( \pmb { \Pi } _ { 1 , i } ) } \\ & { \dot { \tilde { \xi } } _ { 0 , i } = - \kappa _ { 3 , i } \mathrm { s i g } ^ { p } ( \pmb { \Pi } _ { 2 , i } ) - \kappa _ { 4 , i } \mathrm { s i g } ^ { q } ( \pmb { \Pi } _ { 2 , i } ) } \\ & { \qquad - \pmb { \Gamma } _ { i } \mathrm { s g n } ( \pmb { \Pi } _ { 2 , i } ) - \dot { \xi } _ { 0 } } \end{array}
$$

$\tilde { \pmb { \eta } } _ { 0 } = [ \tilde { \pmb { \eta } } _ { 0 , 1 } ^ { \mathrm { T } } , \dots , \tilde { \pmb { \eta } } _ { 0 , N } ^ { \mathrm { T } } ] ^ { \mathrm { T } }$ Let $\pmb { \vartheta } _ { 1 } = \Xi \tilde { \pmb { \eta } } _ { 0 }$ and $\vartheta _ { 2 } = \Xi \tilde { \xi } _ { 0 }$ 2  and $\tilde { { \pmb \xi } } _ { 0 } = [ \tilde { { \pmb \xi } } _ { 0 , 1 } ^ { \mathrm { T } } , \dots , \tilde { { \pmb \xi } } _ { 0 , N } ^ { \mathrm { T } } ]$ with $\Xi = ( \mathcal { L } + \mathcal { B } ) \otimes _ { \mathcal { I } _ { \mathrm { ~ w ~ } } }$ 3 T , then according to (8) and (9), we have

$$
\begin{array} { r l } & { \dot { \pmb { \vartheta } } _ { 1 } = \pmb { \vartheta } _ { 2 } - \pmb { \kappa } _ { 1 } \mathrm { s i g } ^ { p } ( \pmb { \vartheta } _ { 1 } ) - \pmb { \kappa } _ { 2 } \mathrm { s i g } ^ { q } ( \pmb { \vartheta } _ { 1 } ) } \\ & { \dot { \pmb { \vartheta } } _ { 2 } = - \pmb { \kappa } _ { 3 } \mathrm { s i g } ^ { p } ( \pmb { \vartheta } _ { 2 } ) - \pmb { \kappa } _ { 4 } \mathrm { s i g } ^ { q } ( \pmb { \vartheta } _ { 2 } ) } \end{array}
$$

$$
- \operatorname { r s g n } ( \vartheta _ { 2 } ) - X _ { 0 }
$$

where ${ \cal X } _ { 0 } = \Xi ( 1 _ { N } \otimes \dot { \pmb { \xi } } _ { 0 } )$ , $\kappa _ { \gamma } = \mathrm { d i a g } \{ \kappa _ { \gamma , 1 , } . \cdot \cdot , \kappa _ { \gamma , N } \}$ and $\boldsymbol { \Gamma } = \operatorname { d i a g } ( \boldsymbol { \Gamma } _ { 1 } , \dots , \boldsymbol { \Gamma } _ { N } )$ .

Selecting the following Lyapunov function

$$
V _ { D , 1 } = \frac { 1 } { 2 } \pmb { \vartheta } _ { 2 } ^ { \mathrm { T } } \pmb { \vartheta } _ { 2 }
$$

Taking the derivative of (12) along (11), we have

$$
\begin{array} { r l r } { \dot { V } _ { D , 1 } = \vartheta _ { 2 } ^ { \mathrm { T } } \dot { \vartheta } _ { 2 } } & { } & \\ { = \vartheta _ { 2 } ^ { \mathrm { T } } ( - \kappa _ { 3 } \mathrm { s i g } ^ { p } ( \vartheta _ { 2 } ) - \kappa _ { 4 } \mathrm { s i g } ^ { q } ( \vartheta _ { 2 } ) - \Gamma \mathrm { s g n } ( \vartheta _ { 2 } ) - X _ { 0 } ) } & \\ { } & { } & { = - \vartheta _ { 2 } ^ { \mathrm { T } } \kappa _ { 3 } \mathrm { s i g } ^ { p } ( \vartheta _ { 2 } ) - \vartheta _ { 2 } ^ { \mathrm { T } } \kappa _ { 4 } \mathrm { s i g } ^ { q } ( \vartheta _ { 2 } ) } \\ { } & { } & { - \vartheta _ { 2 } ^ { \mathrm { T } } \Gamma \mathrm { s g n } ( \vartheta _ { 2 } ) - \vartheta _ { 2 } ^ { \mathrm { T } } X _ { 0 } } \\ { } & { } & { \leq - \lambda _ { \operatorname* { m i n } } ( \kappa _ { 3 } ) \vartheta _ { 2 } ^ { \mathrm { T } } \mathrm { s i g } ^ { p } ( \vartheta _ { 2 } ) - \lambda _ { \operatorname* { m i n } } ( \kappa _ { 4 } ) \vartheta _ { 2 } ^ { \mathrm { T } } \mathrm { s i g } ^ { q } ( \vartheta _ { 2 } ) - } \\ { } & { } & { - \lambda _ { \operatorname* { m i n } } ( \Gamma ) \left. \vartheta _ { 2 } \right. + \left. \vartheta _ { 2 } \right. \left. X _ { 0 } \right. } & { ( 1 3 ) } \end{array}
$$

According to Assumption 3, $\| X _ { 0 } \|$ is bounded, that is to say, there is a constant $\bar { x } _ { 0 } > 0$ such that $\| X _ { 0 } \| ~ \le ~ \bar { x } _ { 0 }$ , then using Lemma 3, we have

$$
\begin{array} { r l } & { \dot { V } _ { D , 1 } \leq - \lambda _ { \operatorname* { m i n } } ( \kappa _ { 3 } ) 2 ^ { \frac { p + 1 } { 2 } } ( \frac { 1 } { 2 } \vartheta _ { 2 } ^ { \mathrm { T } } \vartheta _ { 2 } ) ^ { \frac { p + 1 } { 2 } } } \\ & { \qquad - \lambda _ { \operatorname* { m i n } } ( \kappa _ { 4 } ) ( 3 N ) ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { q + 1 } { 2 } } ( \frac { 1 } { 2 } \vartheta _ { 2 } ^ { \mathrm { T } } \vartheta _ { 2 } ) ^ { \frac { q + 1 } { 2 } } } \\ & { \qquad - ( \lambda _ { \operatorname* { m i n } } ( \Gamma ) - \| X _ { 0 } \| ) \| \vartheta _ { 2 } \| } \\ & { \qquad \quad \leq - \hbar _ { 1 } V _ { D , 1 } ^ { \frac { p + 1 } { 2 } } - \hbar _ { 2 } V _ { D , 1 } ^ { \frac { q + 1 } { 2 } } } \end{array}
$$

where $\hbar _ { 1 } = \lambda _ { \mathrm { m i n } } ( \pmb { \kappa } _ { 3 } ) 2 ^ { \frac { p + 1 } { 2 } }$ , $\hbar _ { 2 } = \lambda _ { \mathrm { m i n } } ( \kappa _ { 4 } ) ( 3 N ) ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { q + 1 } { 2 } }$ with $\lambda _ { \operatorname* { m i n } } ( \Gamma ) \geq \| X _ { 0 } \|$ .

From Lemma 2, there exists a fixed time TD,1 = 2h¯1(1−p) $\frac { 2 } { \hbar _ { 2 } ( { \underline { { q } } } _ { - } 1 ) }$ such that $\pmb { \vartheta } _ { 2 } = 0$ for all $t \geq T _ { D , 1 }$ .

Then, consider the Lyapunov function

$$
V _ { D , 2 } = \frac { 1 } { 2 } \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \pmb { \vartheta } _ { 1 }
$$

From (10), the time derivative of (15) is

$$
\begin{array} { r l } & { \dot { V } _ { D , 2 } = \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \dot { \pmb { \vartheta } } _ { 1 } } \\ & { \qquad = \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } ( \pmb { \vartheta } _ { 2 } - \kappa _ { 1 } \mathrm { s i g } ^ { p } ( \pmb { \vartheta } _ { 1 } ) - \kappa _ { 2 } \mathrm { s i g } ^ { q } ( \pmb { \vartheta } _ { 1 } ) ) } \\ & { \qquad = - \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \kappa _ { 1 } \mathrm { s i g } ^ { p } ( \pmb { \vartheta } _ { 1 } ) - \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \kappa _ { 2 } \mathrm { s i g } ^ { q } ( \pmb { \vartheta } _ { 1 } ) - \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \pmb { \vartheta } _ { 2 } } \end{array}
$$

Since $\vartheta _ { 2 } = 0$ for all $t \geq T _ { D , 1 }$ , then (16) can be further written as

$$
\dot { V } _ { D , 2 } \leq - \lambda _ { \operatorname * { m i n } } ( \kappa _ { 1 } ) 2 ^ { \frac { p + 1 } { 2 } } ( \frac { 1 } { 2 } \pmb { \vartheta } _ { 1 } ^ { \operatorname { T } } \pmb { \vartheta } _ { 1 } ) ^ { \frac { p + 1 } { 2 } }
$$

$$
\begin{array} { r l } & { \quad - \lambda _ { \operatorname* { m i n } } ( \kappa _ { 2 } ) ( 3 N ) ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { q + 1 } { 2 } } ( \frac { 1 } { 2 } \pmb { \vartheta } _ { 1 } ^ { \mathrm { T } } \pmb { \vartheta } _ { 1 } ) ^ { \frac { q + 1 } { 2 } } } \\ & { = - \hbar _ { 3 } V _ { D , 2 } ^ { \frac { p + 1 } { 2 } } - \hbar _ { 4 } V _ { D , 2 } ^ { \frac { q + 1 } { 2 } } } \end{array}
$$

where $\hbar _ { 3 } = \lambda _ { \mathrm { m i n } } ( \pmb { \kappa } _ { 1 } ) 2 ^ { \frac { p + 1 } { 2 } }$ and $\hbar _ { 4 } = \lambda _ { \mathrm { m i n } } ( \kappa _ { 2 } ) ( 3 N ) ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { q + 1 } { 2 } }$ .

By applying Lemma 2, $\pmb { \vartheta } _ { 1 }$ converges to zero within the fixed settling time TD = TD,1 + $\begin{array} { r } { T _ { D } = T _ { D , 1 } + \frac { \tilde { 2 } } { \hbar _ { 3 } ( 1 - p ) } + \frac { 2 } { \hbar _ { 4 } ( q - 1 ) } } \end{array}$ 2h¯ (q−1) , i.e., for $\forall t \geq T _ { D , 2 }$ , $\pmb { \vartheta } _ { 1 } = 0$ .

The above analyses can be summarized as follows.

Theorem 1: Under Assumptions 1 and 3, the DFxTEO (6)-(7) can estimate the leader’s positions and velocities within a fixed settling time, and the settling time of the DFxTEO is upper bounded by $T _ { D }$ .

Remark 1: On the basis of the above discussions, the DFxTEO (6)-(7) can be used to obtain the estimates of the leader’s positions and velocities for each follower ASV within the fixed settling time $T _ { D }$ , i.e., $\hat { \pmb { \eta } } _ { 0 , i } = \pmb { \eta } _ { 0 }$ and $\hat { \pmb { \xi } } _ { 0 , i } = \pmb { \xi } _ { 0 }$ hold for $t \ > \ T _ { D }$ , $( i = 1 , \dots , N )$ , and the settling time $T _ { D }$ is irrelevant to the initial states. Therefore, in the following, we can propose a distributed fixed-time formation control law for each follower ASV based on the estimates of the DFxTEO.

# B. DESIGN OF THE FXTISMDO

For the purpose of estimating the compound disturbance vector $F _ { i }$ , an FxTISMDO is designed

$$
\left\{ \begin{array} { l l } { \varepsilon _ { o , i } = \eta _ { 2 , i } - q _ { i } } \\ { \bar { s } _ { o , i } = \varepsilon _ { o , i } + \displaystyle \int _ { 0 } ^ { t } [ c _ { 1 , i } \mathrm { s i g } ^ { p } ( \varepsilon _ { o , i } ( s ) ) + c _ { 2 , i } \mathrm { s i g } ^ { q } ( \varepsilon _ { o , i } ( s ) ) ] \mathrm { d } s } \\ { \dot { q } _ { i } = J _ { i } ( \psi _ { i } ) M _ { 0 , i } ^ { - 1 } \tau _ { i } + \hat { F } _ { i } } \\ { \hat { F } _ { i } = c _ { 1 , i } \mathrm { s i g } ^ { p } ( \varepsilon _ { o , i } ) + c _ { 2 , i } \mathrm { s i g } ^ { q } ( \varepsilon _ { o , i } ) + c _ { 3 , i } \mathrm { s i g } ^ { p } ( \bar { s } _ { o , i } ) } \\ { \qquad + c _ { 4 , i } \mathrm { s i g } ^ { q } ( \bar { s } _ { o , i } ) + \kappa _ { d o , i } \mathrm { s g n } ( \bar { s } _ { o , i } ) } \end{array} \right.
$$

where $\mathbf { \varepsilon } _ { \mathbf { \varepsilon } _ { o , i } } = [ \varepsilon _ { o , 1 , i } , \varepsilon _ { o , 2 , i } , \varepsilon _ { o , 3 , i } ] ^ { \mathrm { T } }$ , $\pmb q _ { i } \in \mathbb { R } ^ { 3 }$ is an auxiliary state vector of the FxTISMDO, $\overline { { s } } _ { o , i }$ is an integral sliding mode variable, $\hat { { \cal F } } _ { i } ~ = ~ [ \hat { F } _ { 1 , i } , \hat { F } _ { 2 , i } , \hat { F } _ { 3 , i } ] ^ { \mathrm { T } }$ is the estimate of the compound disturbance vector $F _ { i } , c _ { 1 , i } , c _ { 2 , i } , c _ { 3 , i } , c _ { 4 , i }$ and $\pmb { \kappa } _ { d o , i } ~ \in ~ \mathbb { R } ^ { 3 \times 3 }$ are positive definite diagonal matrixes and $\lambda _ { \operatorname* { m i n } } ( \kappa _ { d o , i } ) > \Omega _ { i }$ with $\Omega _ { i }$ being a positive constant satisfying $\| F _ { i } \| \le \Omega _ { i }$ .

According to (5) and (18), the derivative of $\pmb { \varepsilon } _ { o , i }$ is

$$
\pmb { \dot { \varepsilon } } _ { o , i } = \pmb { F } _ { i } - \pmb { \hat { F } } _ { i } = \pmb { \tilde { F } } _ { i }
$$

Consider the Lyapunov function

$$
V _ { d o , i } = \frac { 1 } { 2 } \bar { \mathbf { s } } _ { o , i } ^ { \mathrm { T } } \bar { \mathbf { s } } _ { o , i }
$$

Taking the time derivative of (20) along (18) and (19) and applying Lemma 3, we have

$$
\begin{array} { r l } & { \dot { V } _ { d o , i } = \bar { s } _ { o , i } ^ { \mathrm { T } } \dot { \bar { s } } _ { o , i } = \bar { s } _ { o , i } ^ { \mathrm { T } } [ \dot { \bar { \varepsilon } } _ { o , i } + c _ { 1 , i } \mathrm { s i g } ^ { p } ( \varepsilon _ { o , i } ) + c _ { 2 , i } \mathrm { s i g } ^ { q } ( \varepsilon _ { o , i } ) ] } \\ & { \qquad = \bar { s } _ { o , i } ^ { \mathrm { T } } [ F _ { i } - \hat { F } _ { i } + c _ { 1 , i } \mathrm { s i g } ^ { p } ( \varepsilon _ { o , i } ) + c _ { 2 , i } \mathrm { s i g } ^ { q } ( \varepsilon _ { o , i } ) ] } \\ & { \qquad = \bar { s } _ { o , i } ^ { \mathrm { T } } [ F _ { i } - c _ { 3 , i } \mathrm { s i g } ^ { p } ( \bar { s } _ { o , i } ) } \\ & { \qquad - c _ { 4 , i } \mathrm { s i g } ^ { q } ( \bar { s } _ { o , i } ) - \kappa _ { d o , i } \mathrm { s g n } ( \bar { s } _ { o , i } ) ] } \\ & { \qquad \leq - \lambda _ { \operatorname* { m i n } } ( c _ { 3 , i } ) \bar { s } _ { o , i } ^ { \mathrm { T } } \mathrm { s i g } ^ { p } ( \bar { s } _ { o , i } ) - \lambda _ { \operatorname* { m i n } } ( c _ { 4 , i } ) \bar { s } _ { o , i } ^ { \mathrm { T } } \mathrm { s i g } ^ { q } ( \bar { s } _ { o , i } ) } \end{array}
$$

$$
\begin{array} { r l } & { \quad - ( \lambda _ { \operatorname* { m i n } } ( \kappa _ { d \omega , i } ) - \| F _ { i } \| ) \left\| \bar { s } _ { o , i } \right\| } \\ & { \le - \lambda _ { \operatorname* { m i n } } ( c _ { 3 , i } ) 2 ^ { \frac { 1 + p } { 2 } } ( \frac { 1 } { 2 } \bar { s } _ { o , i } ^ { \top } \bar { s } _ { o , i } ) ^ { \frac { 1 + p } { 2 } } } \\ & { \quad - \lambda _ { \operatorname* { m i n } } ( c _ { 4 , i } ) 3 ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } } ( \frac { 1 } { 2 } \bar { s } _ { o , i } ^ { \top } \bar { s } _ { o , i } ) ^ { \frac { 1 + q } { 2 } } V _ { d o , i } ^ { \frac { 1 + q } { 2 } } } \\ & { = - \lambda _ { \operatorname* { m i n } } ( c _ { 3 , i } ) 2 ^ { \frac { 1 + p } { 2 } } V _ { d o , i } ^ { \frac { 1 + p } { 2 } } } \\ & { \quad - \lambda _ { \operatorname* { m i n } } ( c _ { 4 , i } ) 3 ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } } V _ { d o , i } ^ { \frac { 1 + q } { 2 } } } \end{array}
$$

By utilizing Lemma 2, $V _ { d o , i }$ can converge to zero within a fixed settling time Tdo1,i = 2h¯ (1−p) $\begin{array} { r } { T _ { d o 1 , i } = \frac { 2 } { \hbar _ { o 1 , i } ( 1 - p ) } + \frac { 2 } { \hbar _ { o 2 , i } ( q - 1 ) } } \end{array}$ with $\hbar _ { o 1 , i } =$ $\lambda _ { \operatorname* { m i n } } ( c _ { 3 , i } ) 2 ^ { \frac { 1 + p } { 2 } }$ and $\hbar _ { o 2 , i } = \lambda _ { \operatorname* { m i n } } ( \pmb { c } _ { 4 , i } ) 3 ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } }$ . Then, it yields $\dot { V } _ { d o , i } = 0$ for $t \geq T _ { d o 1 , i }$ , and we can further get $\bar { \mathbf { s } } _ { o , i } = \dot { \bar { \mathbf { s } } } _ { o , i }$ for $t \geq T _ { d o 1 , i }$ . When $\bar { s } _ { o , i } = 0$ , we get

$$
\dot { \pmb { \varepsilon } } _ { o , i } = - \pmb { c } _ { 1 , i } \mathrm { s i g } ^ { p } ( \pmb { \varepsilon } _ { o , i } ) - \pmb { c } _ { 2 , i } \mathrm { s i g } ^ { q } ( \pmb { \varepsilon } _ { o , i } )
$$

It is not difficult to know that $\pmb { \varepsilon } _ { o , i }$ converges to zero within the fixed settling time Tdo,i = Tdo1,i + 2h¯ (1−p) + with $\hbar _ { o 3 , i } = \lambda _ { \operatorname* { m i n } } ( \pmb { c } _ { 1 , i } ) 2 ^ { \frac { 1 + p } { 2 } }$ and $\hbar _ { o 4 , i } = \lambda _ { \operatorname* { m i n } } ( \pmb { c } _ { 2 , i } ) 3 ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } }$ $\mathrm { F o r } t \geq T _ { d o 2 , i }$ , we have $\pmb { \varepsilon } _ { o , i } = \pmb { \dot { \varepsilon } } _ { o , i } = 0$ will hold for $t \geq T _ { d o , i }$ According to (19), $\tilde { \boldsymbol { F } } _ { i }$ can converge to origin within $T _ { d o , i }$ .

Thereby, the following theorem is obtained.

Theorem 2: Under Assumption 2, the constructed FxTISMDO (18) can provide the estimate of the compound disturbance vector by selecting the positive definite diagonal matrixes $c _ { 1 , i } , c _ { 2 , i } , c _ { 3 , i } , c _ { 4 , i }$ and $\bar { \kappa _ { d o , i } } ~ \in ~ \mathbb { R } ^ { 3 \times 3 }$ that satisfy $\lambda _ { \operatorname* { m i n } } ( \pmb { \kappa } _ { d o , i } ) > \Omega _ { i }$ , and the estimation errors of the FxTISMDO can converge to the origin within the fixed settling time $\begin{array} { r } { T _ { d o , i } = \frac { \stackrel { \triangledown } { \_ } } { \hbar _ { o 1 , i } ( 1 - p ) } + \frac { 2 \stackrel { \triangledown } { \_ } } { \hbar _ { o 2 , i } ( q - 1 ) } + \frac { 2 } { \hbar _ { o 3 , i } ( 1 - p ) } + \frac { 2 } { \hbar _ { o 4 , i } ( q - 1 ) } } \end{array}$ .

Remark 2: In terms of disturbance observers, in comparison with the disturbance observer in [41], the designed FxTISMDO can estimate the compound disturbances within a fixed settling time with zero errors. In addition, compared with the fixed-time disturbance observer in [42], the designed FxTISMDO avoids the use of acceleration information $\dot { \eta } _ { 2 , i }$ .

# C. DESIGN OF THE DISTRIBUTED FIXED-TIME SLIDING MODE FORMATION CONTROL LAW

Benefiting from the DFxTEO (6)-(7) and the FxTISMDO (18), in the following, a distributed FxTNTSM time-varying formation control law is designed for each follower ASV.

The formation error vector of the ith follower ASV is defined as

$$
\pmb { e } _ { i } = \pmb { \eta } _ { 1 , i } - \pmb { \eta } _ { 0 } - \Delta _ { i }
$$

where $\Delta _ { i } \in \mathbb { R } ^ { 3 }$ is the desired time-varying relative position vector of the ith ASV and the leader.

According to (4), we have

$$
\pmb { \dot { e } } _ { i } = \pmb { \eta } _ { 2 , i } - \pmb { \xi } _ { 0 } - \dot { \Delta } _ { i }
$$

Based on the analysis for DFxTEO, we know $\hat { \eta } _ { 0 , i } = \eta _ { 0 }$ and $\hat { \pmb { \xi } } _ { 0 , i } = \pmb { \xi } _ { 0 }$ for $t > T _ { D }$ . Thus, when $t > T _ { D }$ , we have

$$
\begin{array} { r } { e _ { i } = \pmb { \eta } _ { 1 , i } - \hat { \pmb { \eta } } _ { 0 , i } - \Delta _ { i } } \\ { \dot { e } _ { i } = \pmb { \eta } _ { 2 , i } - \hat { \pmb { \xi } } _ { 0 , i } - \dot { \Delta } _ { i } } \end{array}
$$

According to (5), we further get

$$
\ddot { \pmb { e } } _ { i } = \pmb { J } _ { i } ( \psi _ { i } ) \pmb { M } _ { 0 , i } ^ { - 1 } \pmb { \tau } _ { i } + \pmb { F } _ { i } - \dot { \hat { \xi } } _ { 0 , i } - \ddot { \Delta } _ { i }
$$

Notate $\begin{array} { r l r } { \pmb { e } _ { 1 , i } } & { { } = } & { \pmb { e } _ { i } } \end{array}$ and $\begin{array} { l c l } { { { \bf { e } } _ { 2 , i } } } & { { = } } & { { { \bf { \dot { e } } } _ { i } } } \end{array}$ , then the following FxTNTSM surface is given

$$
s _ { i } = \mathrm { s i g } ^ { p _ { 2 } } ( e _ { 2 , i } ) + \mu _ { 1 , i } \mathrm { s i g } ^ { p _ { 1 } } ( e _ { 1 , i } ) + \mu _ { 2 , i } \mathrm { s i g } ^ { p _ { 3 } } ( e _ { 1 , i } )
$$

where $\mu _ { 1 , i } , \mu _ { 2 , i }$ and $1 < p _ { 1 } < p _ { 2 } < p _ { 3 } < 2$ are positive constants.

According to (24) and (25), the derivative of $s _ { i }$ is

$$
\begin{array} { r l } & { \dot { s } _ { i } = p _ { 2 } \mathrm { d i a g } ( \left| e _ { 2 , i } \right| ^ { p _ { 2 } - 1 } ) \dot { e } _ { 2 , i } + \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 1 } - 1 } ) e _ { 2 , i } } \\ & { \phantom { \dot { s } _ { i } = p _ { 2 } \mathrm { d i a g } ( \left| e _ { 2 , i } \right| ^ { p _ { 2 } - 1 } ) } + \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 3 } - 1 } ) e _ { 2 , i } } \\ & { \phantom { \dot { s } _ { i } = p _ { 2 } \mathrm { d i a g } ( \left| e _ { 2 , i } \right| ^ { p _ { 2 } - 1 } ) } = p _ { i } ( \psi _ { i } ) M _ { 0 , i } ^ { - 1 } \tau _ { i } + F _ { i } } \\ & { \phantom { \dot { s } _ { i } = p _ { 2 } \mathrm { d i a g } ( \left| e _ { 2 , i } \right| ^ { p _ { 2 } - 1 } ) } - \dot { \hat { \xi } } _ { 0 , i } - \ddot { \Delta } _ { i } ) + \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 1 } - 1 } ) e _ { 2 , i } } \\ & { \phantom { \dot { s p a c } ( \left| e _ { 2 , i } \right| ^ { p _ { 3 } - 1 } ) \dot { e } _ { 2 , i } } + \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 3 } - 1 } ) e _ { 2 , i } } \end{array}
$$

Then, the distributed FxTNTSM time-varying formation control law for the ith follower ASV is designed as

$$
\begin{array} { l } { \displaystyle \tau _ { i } = M _ { 0 , i } J _ { i } ^ { - 1 } \{ \frac { 1 } { p _ { 2 } } [ - \mu _ { 3 , i } \mathrm { s i g } ^ { p } ( s _ { i } ) - \mu _ { 4 , i } \mathrm { s i g } ^ { q } ( s _ { i } )  } \\ { \displaystyle \qquad -  \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( | e _ { 1 , i } | ^ { p _ { 1 } - 1 } ) \mathrm { s i g } ^ { 2 - p _ { 2 } } ( e _ { 2 , i } )  } \\ { \displaystyle \qquad -  \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( | e _ { 1 , i } | ^ { p _ { 3 } - 1 } ) \mathrm { s i g } ^ { 2 - p _ { 2 } } ( e _ { 2 , i } ) ] } \\ { \displaystyle \qquad - \hat { F } _ { i } + \dot { \hat { \xi } } _ { 0 , i } + \ddot { \Delta } _ { i } \} } \end{array}
$$

where $\mu _ { 3 , i }$ and $\mu _ { 4 , i }$ are positive design constants.

Remark 3: The existing fixed-time sliding mode control schemes (e.g., [34], [36] and [37]) employ piecewise sliding mode surfaces and piecewise control laws to avoid singularities. While these schemes successfully eliminate singularity risks, they inevitably increase the computational complexity and implementation challenges. In contrast, our proposed FxTNTSM surface (28) achieves singularity-free operation through a continuous non-piecewise architecture, which guarantees fixed-time convergence of system states to the sliding mode. This design eliminates state detection requirements and avoids piecewise control formulations, thereby reducing the computational burden of the system and making it easier to implement.

Select the Lyapunov function

$$
V _ { i } = \frac { 1 } { 2 } \pmb { s } _ { i } ^ { \operatorname { T } } \pmb { s } _ { i }
$$

According to (29), we have

$$
\begin{array} { r l } & { \dot { V } _ { i } = s _ { i } ^ { \mathrm { T } } \dot { s } _ { i } } \\ & { \quad = s _ { i } ^ { \mathrm { T } } [ p _ { 2 } \mathrm { d i a g } ( \left| e _ { 2 , i } \right| ^ { p _ { 2 } - 1 } ) ( J _ { i } { M } _ { 0 , i } ^ { - 1 } \pmb { \tau } _ { i } + F _ { i } } \\ & { \quad - \dot { \hat { \xi } } _ { 0 , i } - \ddot { \Delta } _ { i } ) + \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 1 } - 1 } ) \pmb { e } _ { 2 , i } } \\ & { \quad \quad + \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( \left| e _ { 1 , i } \right| ^ { p _ { 3 } - 1 } ) \pmb { e } _ { 2 , i } ] } \end{array}
$$

Substituting (30) into (32), we obtain

$$
\begin{array}{c} \begin{array} { l } { { \displaystyle \dot { V } _ { i } = s _ { i } ^ { \operatorname { T } } \left\{ p _ { 2 } \mathrm { d i a g } ( \big | { e } _ { 2 , i } \big | ^ { p _ { 2 } - 1 } ) ( \frac { 1 } { p _ { 2 } } [ - \mu _ { 3 , i } \mathrm { s i g } ^ { p } ( s _ { i } ) \right.} \qquad } \\ { { \qquad - \mu _ { 4 , i } \mathrm { s i g } ^ { q } ( s _ { i } ) - \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( \big | { e } _ { 1 , i } \big | ^ { p _ { 1 } - 1 } ) \mathrm { s i g } ^ { 2 - p _ { 2 } } ( { e } _ { 2 , i } ) } } \\ { { \qquad - \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( \big | { e } _ { 1 , i } \big | ^ { p _ { 3 } - 1 } ) \mathrm { s i g } ^ { 2 - p _ { 2 } } ( { e } _ { 2 , i } ) ] + \tilde { V } _ { i } ) + } } \end{array}    \end{array}
$$

$$
\begin{array} { r l r } & { \mu _ { 1 , i } p _ { 1 } \mathrm { d i a g } ( | e _ { 1 , i } | ^ { p _ { 1 } - 1 } ) e _ { 2 , i } + \mu _ { 2 , i } p _ { 3 } \mathrm { d i a g } ( | e _ { 1 , i } | ^ { p _ { 3 } - 1 } ) e _ { 2 , i } \Big \} } \\ & { = s _ { i } ^ { \top } \left\{ - \mu _ { 3 , i } \mathrm { d i a g } ( | e _ { 2 , i } | ^ { p _ { 2 } - 1 } ) \mathrm { s i g } ^ { p } ( s _ { i } ) - \right. } \\ & { \left. \mu _ { 4 , i } \mathrm { d i a g } ( | e _ { 2 , i } | ^ { p _ { 2 } - 1 } ) \mathrm { s i g } ^ { q } ( s _ { i } ) + p _ { 2 } \mathrm { d i a g } ( | e _ { 2 , i } | ^ { p _ { 2 } - 1 } ) \tilde { F } _ { i } \right\} } \\ & { \leq - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 3 , i } ) s _ { i } ^ { \top } \mathrm { s i g } ^ { p } ( s _ { i } ) - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 4 , i } ) s _ { i } ^ { \top } \mathrm { s i g } ^ { q } ( s _ { i } ) + } \\ & { p _ { 2 } s _ { i } ^ { \top } \mathrm { d i a g } ( | e _ { 2 , i } | ^ { p _ { 2 } - 1 } ) \tilde { F } _ { i } } & { ( 3 } \end{array}
$$

where µ3,i $\begin{array} { r l r } { \underline { { \pmb { \mu } } } _ { 3 , i } } & { { } = } & { \mu _ { 3 , i } \mathrm { d i a g } ( \left. \begin{array} { l } { | \pmb { e } _ { 2 , i } | ^ { p _ { 2 } - 1 } ) } \end{array} \right. } \end{array}$ and $\underline { { \pmb { \mu } } } _ { 4 , i } \quad =$ µ4,idiag(e2,ip2−1).

For $\begin{array} { r l r } { t } & { { } \ge } & { T _ { d o , i } , \tilde { { \cal F } } _ { i } } \end{array}$ converges to origin, then applying Lemma 3, (33) becomes

$$
\begin{array} { r l } & { \dot { V } _ { i } \le - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 3 , i } ) s _ { i } ^ { \Gamma } \mathrm { s i g } ^ { p } ( s _ { i } ) - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 4 , i } ) s _ { i } ^ { \Gamma } \mathrm { s i g } ^ { q } ( s _ { i } ) } \\ & { \quad \le - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 3 , i } ) ^ { 2 \frac { 1 + p } { 2 } } ( \frac { 1 } { 2 } s _ { i } ^ { \Gamma } s _ { i } ^ { \Gamma } ) } \\ & { \quad \quad - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 4 , i } ) ^ { 3 \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } } ( \frac { 1 } { 2 } s _ { i } ^ { \Gamma } s _ { i } ^ { \Gamma } ) ^ { \frac { 1 + q } { 2 } } } \\ & { \quad = - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 3 , i } ) ^ { 2 \frac { 1 + p } { 2 } } V _ { i } ^ { \frac { 1 + p } { 2 } } } \\ & { \quad \quad - \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 4 , i } ) ^ { 3 \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } } V _ { i } ^ { \frac { 1 + q } { 2 } } } \end{array}
$$

According to Lemma 2, FTNTSM surface (28) will converge to origin within the fixed settling time $T _ { s , i } = T _ { o } +$ $\begin{array} { r } { T _ { d o , i } + \frac { 2 } { \hbar _ { s 1 , i } ( 1 - p ) } + \frac { 2 } { \hbar _ { s 2 , i } ( q - 1 ) } } \end{array}$ $\hbar _ { s 2 , i } = \lambda _ { \operatorname* { m i n } } ( \underline { { \mu } } _ { 4 , i } ) 3 ^ { \frac { 1 - q } { 2 } } 2 ^ { \frac { 1 + q } { 2 } }$ s. When $\hbar _ { s 1 , i } = \lambda _ { \mathrm { m i n } } ( \underline { { \mu } } _ { 3 , i } ) 2 ^ { \frac { 1 + p } { 2 } }$ $s _ { i } = 0$ min 3,i  , (28) is written as follows

$$
\mathrm { s i g } ^ { p _ { 2 } } ( \dot { \pmb { e } } _ { 1 , i } ) = - \mu _ { 1 , i } \mathrm { s i g } ^ { p _ { 1 } } ( \pmb { e } _ { 1 , i } ) - \mu _ { 2 , i } \mathrm { s i g } ^ { p _ { 3 } } ( \pmb { e } _ { 1 , i } )
$$

In order to illustrate that $e _ { 1 , i }$ converge to origin within a fixed settling time, without loss of generality, we prove that $e _ { x , i }$ is fixed-time convergent.

Suppose that $e _ { x , i }$ is positive, then according to (35), we have

$$
\left\{ \begin{array} { l l } { \mathrm { s i g } ^ { p _ { 2 } } ( { \dot { e } } _ { x , i } ) \leq - \mu _ { 1 , i } \mathrm { s i g } ^ { p _ { 1 } } ( e _ { x , i } ) } \\ { \mathrm { s i g } ^ { p _ { 2 } } ( { \dot { e } } _ { x , i } ) \leq - \mu _ { 2 , i } \mathrm { s i g } ^ { p _ { 3 } } ( e _ { x , i } ) } \end{array} \right.
$$

Further, we get

$$
\left\{ \begin{array} { l l } { \dot { e } _ { x , i } \leq - \mu _ { 1 , i } ^ { \frac { 1 } { p _ { 2 } } } \mathrm { s i g } ^ { \frac { p _ { 1 } } { p _ { 2 } } } ( e _ { x , i } ) } \\ { \dot { e } _ { x , i } \leq - \mu _ { 2 , i } ^ { \frac { 1 } { p _ { 2 } } } \mathrm { s i g } ^ { \frac { p _ { 3 } } { p _ { 2 } } } ( e _ { x , i } ) } \end{array} \right.
$$

Consider the following Lyapunov function

$$
V _ { e x , i } = \frac { 1 } { 2 } e _ { x , i } ^ { 2 }
$$

For $e _ { x , i } > 1$ , in the light of (37), we obtain

$$
\begin{array} { l } { { \dot { V } _ { e x , i } = e _ { x , i } \dot { e } _ { x , i } \le - \mu _ { 2 , i } ^ { \frac { 1 } { p _ { 2 } } } e _ { x , i } ( e _ { x , i } ) ^ { \frac { p _ { 3 } } { p _ { 2 } } } } } \\ { { \qquad = - \mu _ { 2 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 2 } + p _ { 3 } } { 2 p _ { 2 } } } ( \frac { 1 } { 2 } e _ { x , i } ^ { 2 } ) } } \\ { { \qquad = - \mu _ { 2 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 2 } + p _ { 3 } } { 2 p _ { 2 } } } V _ { e x , i } ^ { \frac { p _ { 2 } + p _ { 3 } } { 2 p _ { 2 } } } } } \end{array}
$$

Integrating (37) from $t = T _ { s , i }$ to $t = T _ { x , 1 , i }$ , we have

$$
T _ { x , 1 , i } \leq \frac { 2 p _ { 2 } } { \bar { h } _ { 1 , i } ( p _ { 3 } - p _ { 2 } ) } ( 1 - V _ { e x , i } ^ { \frac { p _ { 2 } - p _ { 3 } } { 2 p _ { 2 } } } (
$$

![](images/66048177a09f4a8235838a474d941fca9eee29dd290a20a1dd6d3177bd997cbc.jpg)  
FIGURE 1. The directed communication topology of ASVs.

$$
< \frac { 2 p _ { 2 } } { \hbar _ { 1 , i } ( p _ { 3 } - p _ { 2 } ) }
$$

where $\hbar _ { 1 , i } = \mu _ { 2 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 2 } + p _ { 3 } } { 2 p _ { 2 } } }$

For $e _ { x , i } \leq 1$ , we obtain

$$
\begin{array} { l } { { \dot { V } _ { e x , i } = e _ { x , i } \dot { e } _ { x , i } \le - \mu _ { 1 , i } ^ { \frac { 1 } { p _ { 2 } } } e _ { x , i } ( e _ { x , i } ) ^ { \frac { p _ { 1 } } { p _ { 2 } } } } } \\ { { \qquad = - \mu _ { 1 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 1 } + p _ { 2 } } { 2 p _ { 2 } } } ( \frac { 1 } { 2 } e _ { x , i } ^ { 2 } ) } } \\ { { \qquad = - \mu _ { 1 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 1 } + p _ { 2 } } { 2 p _ { 2 } } } V _ { e x , i } ^ { \frac { p _ { 1 } + p _ { 2 } } { 2 p _ { 2 } } } } } \end{array}
$$

Integrating (37) from $\begin{array} { r c l } { t } & { = } & { T _ { x , 1 , i } } \end{array}$ to $\begin{array} { r l r } { t } & { { } = } & { T _ { x , i } } \end{array}$ with $V _ { e x , i } ( e _ { x , i } ( T _ { x , i } ) ) = 0$ , we have

$$
T _ { x , i } \leq \frac { 2 p _ { 2 } } { \hbar _ { 2 , i } ( p _ { 2 } - p _ { 1 } ) } + T _ { x 1 , i }
$$

where $\hbar _ { 2 , i } = \mu _ { 1 , i } ^ { \frac { 1 } { p _ { 2 } } } 2 ^ { \frac { p _ { 1 } + p _ { 2 } } { 2 p _ { 2 } } }$

For $e _ { x , i } ~ \leq ~ 1$ , $V _ { e x , i }$ converges to zero within $T _ { x , i } ~ \leq$ $\displaystyle \frac { 2 p _ { 2 } } { \hbar _ { 2 , i } ( p _ { 2 } - p _ { 1 } ) }$ .

Thus, it is concluded that $e _ { x , i }$ converges to zero within $\begin{array} { r } { T _ { x , i } \leq \frac { 2 p _ { 2 } } { \hbar { 2 } , i \left( p _ { 2 } - p _ { 1 } \right) } + \frac { 2 p _ { 2 } } { \hbar _ { 1 , i } \left( p _ { 3 } - p _ { 2 } \right) } } \end{array}$ .

Similarly, it is concluded that $e _ { y , i }$ and $e _ { z , i }$ also converge to zero within $T _ { e , i } = T _ { x , i }$ .

The above analysis can be summarized as the following theorem.

Theorem 3: For the multiple ASVs described by (3) subject to model uncertainties and unknown ocean environment disturbances under Assumptions 1-3, if the distributed FxTNTSM time-varying formation control law (30) is designed based on the DFxTEO (6)-(7), the FxTISMDO (18) and the FxTNTSM surface (28), then the multiple ASVs can move in the desired formation pattern, and the formation error vector (23) can converge to the origin within a fixed settling time.

# IV. SIMULATIONS

The simulations on four follower ASVs and one leader are done to show the effectiveness of our time-varying formation control scheme. Furthermore, the simulation comparisons are done to show the superiority of our proposed control scheme.

The detailed mathematical parameters of the ASV model can be found in [43]. The directed communication topology of ASVs is shown in Fig. 1.

The trajectory of the leader is given by $\begin{array} { r l } { \pmb { \eta } _ { 0 } _ { - } } & { { } = } \end{array}$ $[ 5 0 \sin ( 0 . 0 1 \pi t ) \mathrm { m }$ ; $- 5 0 \sin ( 0 . 0 1 \pi t ) + 5 0 \mathrm { m } ; 0 . 0 1 \pi t \mathrm { r a d } ] ^ { \mathrm { T } }$ ; The desired relative positions are respectively set as

![](images/d58bb0fd92bd21cac8260b32bc060652d7f25e01af0c82e6d2bbde66f4398c5b.jpg)  
FIGURE 2. The formation trajectories of the leader and four follower ASVs.

![](images/434c70d17085bdde91b5dc6530977e8032a0697eca4dfd6940d2d058cc1ab01d.jpg)  
FIGURE 3. Formation errors of ASV 1 under $\tau _ { 1 }$ and $\tau _ { \pmb { c } , 1 }$

$$
\left\{ \begin{array} { l l } & { \Delta _ { 1 } = [ 4 + 8 \operatorname { t a n h } ( 0 . 0 2 t ) \mathrm { m } ; 0 \mathrm { m } ; 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \Delta _ { 2 } = [ 0 \mathrm { m } ; 4 + 8 \operatorname { t a n h } ( 0 . 0 2 t ) \mathrm { m } ; 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \Delta _ { 3 } = [ - 4 - 8 \operatorname { t a n h } ( 0 . 0 2 t ) \mathrm { m } ; 0 \mathrm { m } ; 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \Delta _ { 4 } = [ 0 \mathrm { m } ; - 4 - 8 \operatorname { t a n h } ( 0 . 0 2 t ) \mathrm { m } ; 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \end{array} \right.
$$

The initial states of the four followers are set as

$$
\left\{ \begin{array} { r l } & { \eta _ { 1 } ( 0 ) = [ 5 \mathrm { m } , - 1 \mathrm { m } , 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \eta _ { 2 } ( 0 ) = [ - 1 \mathrm { m } , 5 \mathrm { m } , 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \eta _ { 3 } ( 0 ) = [ - 3 \mathrm { m } , 1 \mathrm { m } , 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \\ & { \eta _ { 4 } ( 0 ) = [ 2 \mathrm { m } , - 5 \mathrm { m } , 0 \mathrm { r a d } ] ^ { \mathrm { T } } } \end{array} \right.
$$

. The environmental disturbance vector is set as $\begin{array} { r l } { \pmb { d } _ { i } } & { { } = } \end{array}$ $[ 2 \sin ( 0 . 0 1 t ) \mathrm { { N } ; 2 \cos { ( 0 . 0 1 \it { t } ) ^ { 2 } } \mathrm { { N } ; 2 \sin { ( 0 . 0 1 t ) ^ { 2 } } \mathrm { { N } \cdot \mathrm { { m } ] ^ { T } } } } }$ ; The uncertain part of model parameter matrix is assumed to be $\Delta M _ { i } = 1 0 \% M _ { i }$ .

![](images/390ad8944322ec93c88579c3bd45931790f4faefdd0390105f28b86cb333a289.jpg)  
FIGURE 4. Formation errors of ASV 2 under $\tau _ { 2 }$ and $\tau _ { \pmb { c } , 2 }$

![](images/bea2ad127f73a7ff62371ff8a74440657fffcefd437c8ef51d36ffc73f2564c2.jpg)  
FIGURE 5. Formation errors of ASV 3 under τ3 and τ c,3.

The parameters of the DFxTEO are set as $\textstyle p = { \frac { 7 } { 9 } }$ , $\begin{array} { r } { q = \frac { 9 } { 7 } } \end{array}$ , $\boldsymbol { \kappa } _ { 1 , i } = \mathrm { d i a g } ( 5 , 5 , 5 ) ,$ $\pmb { \kappa } _ { 2 , i } = \mathrm { d i a g } ( 5 , 5 , 5 )$ , $\kappa _ { 3 , i } = \mathrm { d i a g } ( 5 , 5 , 5 )$ , $\kappa _ { 4 , i } ~ = ~ \mathrm { d i a g } ( 5 , 5 , 5 )$ and $\Gamma _ { i } ~ = ~ \mathrm { d i a g } ( 0 . 5 , 0 . 5 , 0 . 5 )$ . The parameters of the FxTISMDO are $\pmb { c } _ { 1 , i } = \mathrm { d i a g } ( 5 , 5 , 5 )$ , $\mathbf { \delta } _ { c _ { 2 , i } } =$ diag(5, 5, 5), $\pmb { c } _ { 3 , i } = \mathrm { d i a g } ( 5 , 5 , 5 )$ , $\pmb { c } _ { 4 , i } = \mathrm { d i a g } ( 5 , 5 , 5 )$ and $\kappa _ { d o , i } = \mathrm { d i a g } ( 0 . 5 , 0 . 5 , 0 . 5 )$ ); The parameters of the control law are chosen as $p _ { 1 } = 1 . 1$ , $p _ { 2 } = 1 . 3$ , $p _ { 5 } ~ = ~ 1 . 5$ , $\mu _ { 1 , i } = 0 . 5$ , $\mu _ { 2 , i } = 1 . 5$ , $\mu _ { 3 , i } = 1 . 5$ and $\mu _ { 4 , i } = 1 . 5$ .

Simulation results under proposed control law $\pmb { \tau } _ { i }$ are shown in Figs. 2-11. Fig. 2 shows the formation pattern of the leader and the four follower ASVs, and it can be seen that the ASVs move from different initial positions and form a desired formation pattern. The formation errors of four follower ASVs under $\pmb { \tau } _ { i }$ are plotted in Figs. 3-6 by dot-dashed lines, it shows that all the formation errors converge to zero within about 10s. Figs. 7-8 respectively show the position estimation performance and the velocities estimation performance of the DFxTEOs, which illustrate that the leader’s state can be well estimated by DFxTEOs. Fig. 9 shows the FxTNTSM surfaces of four ASVs under the control law $\pmb { \tau } _ { i }$ . Fig. 10 shows the compound disturbance estimation errors of four follower ASV, it shows that the proposed FxTISMDO can estimate compound disturbances. Fig. 11 shows control inputs of four follower ASVs.

![](images/12fa5646e7ed1f7ce27ffe1d087a7be8c2c3d8960075e7308e61a7fbf980b601.jpg)  
FIGURE 6. Formation errors of ASV 4 under τ4 and τ c,4.

![](images/30745cd56e049a615ebf2b4d652b53f8492c9e0b522b698895187e553becd997.jpg)  
FIGURE 7. Position estimates of the DFxTEOs.

Further, to illustrate the superiority of our control scheme, the comparisons are done with the following finite-time nonsingular TSMC law $\pmb { \tau } _ { c , i }$ based on [44]. The comparison results are plotted in Figs. 3-6. Both control schemes exhibit good control performance; however, in terms of convergence speed, the proposed fixed-time formation control scheme has a faster convergence rate.

Remark 4: To realize the desired control performance in the simulations, firstly, parameters $p _ { 1 } , \ p _ { 2 }$ and $p _ { 3 }$ should be carefully selected to avoid the singularity issue. The gains $\mu _ { 1 , i } , \mu _ { 2 , i } , \mu _ { 3 , i }$ and $\mu _ { 4 , i }$ are selected to guarantee the convergence speed of formation errors. Specifically, larger values of $\mu _ { 1 , i } , \mu _ { 2 , i } , \mu _ { 3 , i }$ and $\mu _ { 4 , i }$ can improve the convergence rates but may also amplify the amplitudes of control input signals. For the DFxTEO and FxTISMDO, appropriate selections of $\Gamma _ { i }$ and $\kappa _ { d o , i }$ are critical to balancing estimation accuracy and mitigating chattering phenomena. Additionally, since the control performance depends on all parameters collectively, a systematic tuning approach is essential rather than adjusting parameters individually.

![](images/df2eac119df9fa5d21a1e3242a1bdff94ec235a1bce76e6ac823a5db84b8e929.jpg)  
FIGURE 8. Velocity estimates of the DFxTEOs.

![](images/05d96d9a4d7bd95aa981b3d5281af750c5e6e966f5f89de6ea93ce747fe6fe6a.jpg)  
FIGURE 9. The FxTNTSM surfaces under the control law $\tau _ { j }$ .

![](images/3b9e400af89052e640196894c2eca48b47344a6b5b63c74fa4eeb13453c40b9d.jpg)  
FIGURE 10. Compound disturbance estimation errors of four follower ASVs.

![](images/18ae644625c9a78aa90e615566a9e0248b6e74fa8e1b62a55d35edb0c1d33943.jpg)  
FIGURE 11. Control inputs of four follower ASVs.

# V. CONCLUSION

This paper proposes a distributed FxTNTSM time-varying formation control law for ASVs subject to model parameter uncertainties and unknown ocean environment disturbances based on HCM, where the DFxTEO is constructed to estimate the state information of the leader within a fixed settling time and the FxTISMDO is designed to estimate the compound disturbances. The DTFC law for multiple ASVs is developed by incorporating the DFxTEO and the FxTISMDO into the FxTNTSM technique. Theoretical analysis indicates that the proposed formation control law enables the multiple ASVs move in the desired formation shape, and the formation error can converge to zero within a fixed settling time. Moreover, our developed control scheme can be extended to the robust distributed formation control of a class of multipleinput-multiple-output systems with uncertain dynamics and unknown disturbances, such as mobile robots and underwater vehicles. It should be noted that the fixed settling time of the system is limited by the selected parameters and the actuation ability of the ASVs. Besides, future research will consider the predefined-time formation control problem of underactuated ASVs under directed topologies.

# REFERENCES

[1] N. Wang, S. Lv, M. J. Er, and W.-H. Chen, ‘‘Fast and accurate trajectory tracking control of an autonomous surface vehicle with unmodeled dynamics and disturbances,’’ IEEE Trans. Intell. Vehicles, vol. 1, no. 3, pp. 230–243, Sep. 2016.

[2] C. Zhang, C. Wang, J. Wang, and C. Li, ‘‘Neuro-adaptive trajectory tracking control of underactuated autonomous surface vehicles with highgain observer,’’ Appl. Ocean Res., vol. 97, Apr. 2020, Art. no. 102051.   
[3] M. Zheng, S. Yang, and L. Li, ‘‘Stability analysis and T-S fuzzy dynamic positioning controller design for autonomous surface vehicles based on sampled-data control,’’ IEEE Access, vol. 8, pp. 148193–148202, 2020.   
[4] A. Abooee, M. Hayeri Mehrizi, M. M. Arefi, and S. Yin, ‘‘Finite-time sliding mode control for a 3-DOF fully actuated autonomous surface vehicle,’’ Trans. Inst. Meas. Control, vol. 43, no. 2, pp. 371–389, Jan. 2021.   
[5] Y. Yu, C. Guo, and T. Li, ‘‘Path following of underactuated autonomous surface vessels with surge velocity constraint and asymmetric saturation,’’ IEEE/CAA J. Autom. Sinica, vol. 10, no. 5, pp. 1343–1345, May 2023.   
[6] D. Li, J. Tang, B. Zhou, P. Cao, J. Hu, M.-F. Leung, and Y. Wang, ‘‘Toward resilient electric vehicle charging monitoring systems: Curriculum guided multi-feature fusion transformer,’’ IEEE Trans. Intell. Transp. Syst., vol. 25, no. 12, pp. 21356–21366, Dec. 2024.   
[7] Z. Peng, D. Wang, Z. Chen, X. Hu, and W. Lan, ‘‘Adaptive dynamic surface control for formations of autonomous surface vehicles with uncertain dynamics,’’ IEEE Trans. Control Syst. Technol., vol. 21, no. 2, pp. 513–520, Mar. 2013.   
[8] K. Shojaei, ‘‘Observer-based neural adaptive formation control of autonomous surface vessels with limited torque,’’ Robot. Auto. Syst., vol. 78, pp. 83–96, Apr. 2016.   
[9] B. Xiao, X. Yang, and X. Huo, ‘‘A novel disturbance estimation scheme for formation control of ocean surface vessels,’’ IEEE Trans. Ind. Electron., vol. 64, no. 6, pp. 4994–5003, Jun. 2017.   
[10] S.-L. Dai, S. He, Y. Ma, and C. Yuan, ‘‘Cooperative learning-based formation control of autonomous marine surface vessels with prescribed performance,’’ IEEE Trans. Syst., Man, Cybern., Syst., vol. 52, no. 4, pp. 2565–2577, Apr. 2022.   
[11] J. Zhang, Y. Yang, K. Liu, and T. Li, ‘‘Solving dynamic encirclement for multi-ASV systems subjected to input saturation via time-varying formation control,’’ Ocean Eng., vol. 310, Oct. 2024, Art. no. 118707.   
[12] M. Shen, T. Zhang, J. H. Park, Q.-G. Wang, and L.-W. Li, ‘‘Iterative proportional-integral interval estimation of linear discrete-time systems,’’ IEEE Trans. Autom. Control, vol. 68, no. 7, pp. 4249–4256, Jul. 2023.   
[13] G. Zhu, C. Wu, Y. Ma, and S. Hu, ‘‘Resource-constrained adaptive neural output feedback security control for networked USVs under dual-channel malicious attacks,’’ IEEE Trans. Veh. Technol., early access, Feb. 27, 2025, doi: 10.1109/TVT.2025.3546500.   
[14] M. Shen, X. Wang, S. Zhu, Z. Wu, and T. Huang, ‘‘Data-driven eventtriggered adaptive dynamic programming control for nonlinear systems with input saturation,’’ IEEE Trans. Cybern., vol. 54, no. 2, pp. 1178–1188, Feb. 2024.   
[15] J. Sun, S. Xu, S. Ding, Z. Pu, and J. Yi, ‘‘Adaptive conditional disturbance negation-based nonsmooth-integral control for PMSM drive system,’’ IEEE/ASME Trans. Mechatronics, vol. 29, no. 5, pp. 3602–3613, Oct. 2024.   
[16] Y. Lu, G. Zhang, Z. Sun, and W. Zhang, ‘‘Robust adaptive formation control of underactuated autonomous surface vessels based on MLP and DOB,’’ Nonlinear Dyn., vol. 94, no. 1, pp. 503–519, Oct. 2018.   
[17] J. Yu, W. Xiao, X. Dong, Q. Li, and Z. Ren, ‘‘Practical formationcontainment tracking for multiple autonomous surface vessels system,’’ IET Control Theory Appl., vol. 13, no. 17, pp. 2894–2905, Nov. 2019.   
[18] Z. Peng, D. Wang, T. Li, and M. Han, ‘‘Output-feedback cooperative formation maneuvering of autonomous surface vehicles with connectivity preservation and collision avoidance,’’ IEEE Trans. Cybern., vol. 50, no. 6, pp. 2527–2535, Jun. 2020.   
[19] B. Zhou, B. Huang, L. Mao, C. Zhu, and Y. Su, ‘‘Distributed observer based event-triggered affine formation maneuver control for underactuated surface vessels with positive minimum inter-event times,’’ Int. J. Robust Nonlinear Control, vol. 32, no. 14, pp. 7712–7732, Sep. 2022.   
[20] Y. Zhang, S. Wang, X. Wang, and X. Tian, ‘‘Bearing-based formation control for multiple underactuated autonomous surface vehicles with flexible size scaling,’’ Ocean Eng., vol. 267, Jan. 2023, Art. no. 113242.   
[21] W. Wang, T. Wang, and Z. Qiao, ‘‘Adaptive neural bounded formation tracking control of multiple autonomous surface vessels subject to actuator saturation and faults,’’ Ocean Eng., vol. 304, Jul. 2024, Art. no. 117853.   
[22] Z. Zuo and L. Tie, ‘‘Distributed robust finite-time nonlinear consensus protocols for multi-agent systems,’’ Int. J. Syst. Sci., vol. 47, no. 6, pp. 1366–1375, Apr. 2016.   
[23] H. Du, G. Wen, X. Yu, S. Li, and M. Z. Q. Chen, ‘‘Finite-time consensus of multiple nonholonomic chained-form systems based on recursive distributed observer,’’ Automatica, vol. 62, pp. 236–242, Dec. 2015.   
[24] S. Li, X. Wang, and L. Zhang, ‘‘Finite-time output feedback tracking control for autonomous underwater vehicles,’’ IEEE J. Ocean. Eng., vol. 40, no. 3, pp. 727–751, Jul. 2015.   
[25] C. Huang, X. Zhang, and G. Zhang, ‘‘Adaptive neural finite-time formation control for multiple underactuated vessels with actuator faults,’’ Ocean Eng., vol. 222, Feb. 2021, Art. no. 108556.   
[26] J. Lin, H. Liu, and X. Tian, ‘‘Neural network-based prescribed performance adaptive finite-time formation control of multiple underactuated surface vessels with collision avoidance,’’ J. Franklin Inst., vol. 359, no. 11, pp. 5174–5205, Jul. 2022.   
[27] A. Naderolasli, K. Shojaei, and A. Chatraei, ‘‘Terminal sliding-mode disturbance observer-based finite-time adaptive-neural formation control of autonomous surface vessels under output constraints,’’ Robotica, vol. 41, no. 1, pp. 236–258, Jan. 2023.   
[28] Y. Jiang, Z. Liu, and F. Chen, ‘‘Adaptive output-constrained finitetime formation control for multiple unmanned surface vessels with directed communication topology,’’ Ocean Eng., vol. 292, Jan. 2024, Art. no. 116552.   
[29] A. Polyakov, ‘‘Nonlinear feedback design for fixed-time stabilization of linear control systems,’’ IEEE Trans. Autom. Control, vol. 57, no. 8, pp. 2106–2110, Aug. 2012.   
[30] A. Polyakov, D. Efimov, and W. Perruquetti, ‘‘Finite-time and fixed-time stabilization: Implicit Lyapunov function approach,’’ Automatica, vol. 51, pp. 332–340, Jan. 2015.   
[31] C. Huang, X. Zhang, G. Zhang, and Y. Deng, ‘‘Robust practical fixedtime leader–follower formation control for underactuated autonomous surface vessels using event-triggered mechanism,’’ Ocean Eng., vol. 233, Aug. 2021, Art. no. 109026.   
[32] Y. Wang, Z. Shen, Q. Wang, and H. Yu, ‘‘Predictor-based practical fixed-time adaptive sliding mode formation control of a time-varying delayed uncertain fully-actuated surface vessel using RBFNN,’’ ISA Trans., vol. 125, pp. 166–178, Jun. 2022.   
[33] T.-F. Ding, K.-T. Xu, M.-F. Ge, J. H. Park, and C.-D. Liang, ‘‘Fast fixedtime output multi-formation tracking of networked autonomous surface vehicles: A mathematical induction method,’’ IEEE Trans. Veh. Technol., vol. 72, no. 5, pp. 5769–5781, May 2023.   
[34] Z. Ren, T. Xia, and X. Wang, ‘‘Nonsingular terminal sliding mode-based distributed cooperative event-triggered control for multiple surface vessels under actuator faults with input saturation,’’ IEEE Access, vol. 11, pp. 1115–1127, 2023.   
[35] Q. Guo, X. Zhang, and D. Ma, ‘‘Adaptive fixed-time path following cooperative control for autonomous surface vehicles based on path-dependent constraints,’’ Appl. Ocean Res., vol. 142, Jan. 2024, Art. no. 103826.   
[36] X. Guo and G. Wei, ‘‘Disturbance observer-based fixed-time leaderfollowing consensus control for multiple Euler–Lagrange systems: A non-singular terminal sliding mode scheme,’’ J. Franklin Inst., vol. 360, no. 9, pp. 6463–6489, Jun. 2023.   
[37] J. Zheng, L. Song, L. Liu, W. Yu, Y. Wang, and C. Chen, ‘‘Fixed-time sliding mode tracking control for autonomous underwater vehicles,’’ Appl. Ocean Res., vol. 117, Dec. 2021, Art. no. 102928.   
[38] Y. Hong, J. Hu, and L. Gao, ‘‘Tracking control for multi-agent consensus with an active leader and variable topology,’’ Automatica, vol. 42, no. 7, pp. 1177–1182, Jul. 2006.   
[39] Z. Zuo, ‘‘Nonsingular fixed-time consensus tracking for second-order multi-agent networks,’’ Automatica, vol. 54, pp. 305–309, Apr. 2015.   
[40] G. Zhu and J. Du, ‘‘Global robust adaptive trajectory tracking control for surface ships under input saturation,’’ IEEE J. Ocean. Eng., vol. 45, no. 2, pp. 442–450, Apr. 2020.   
[41] C. Jing, H. Zhang, B. Yan, Y. Hui, and H. Xu, ‘‘State and disturbance observer based robust disturbance rejection control for friction electro-hydraulic load simulator,’’ Nonlinear Dyn., vol. 112, no. 19, pp. 17241–17255, Oct. 2024.   
[42] D. Zhang, J. Hu, J. Cheng, Z.-G. Wu, and H. Yan, ‘‘A novel disturbance observer based fixed-time sliding mode control for robotic manipulators with global fast convergence,’’ IEEE/CAA J. Autom. Sinica, vol. 11, no. 3, pp. 661–672, Mar. 2024.   
[43] R. Skjetne, T. I. Fossen, and P. V. Kokotović, ‘‘Adaptive maneuvering, with experiments, for a model ship in a marine control laboratory,’’ Automatica, vol. 41, no. 2, pp. 289–298, Feb. 2005.

[44] S. Yu, X. Yu, B. Shirinzadeh, and Z. Man, ‘‘Continuous finite-time control for robotic manipulators with terminal sliding mode,’’ Automatica, vol. 41, no. 11, pp. 1957–1964, Nov. 2005.

XIAOLONG WANG received the Ph.D. degree from the Department of Marine Engineering, Dalian Maritime University.

Since October 2023, he has been with Binzhou Polytechnic. His research interests include navigation safety, intelligent control, and adaptive control with simulation to ship dynamics.

![](images/1b9b02c105467ecaea1ffd95ce9cd995457c31c8266a2f156eb1b423adfe8396.jpg)

ZHEN WANG received the degree from Shandong Jiaotong University, in 2012.

He was a Third Engineer Officer specializing in unlimited navigation areas on ocean-going vessels for six years. He is currently a Lecturer with Binzhou Polytechnic. His research interests include navigation safety and intelligent control with simulation to ship dynamics.

![](images/e99ef2026770cefcc06eaffcd2e27763038650df2f1c45baadd4e5b25b7b78b9.jpg)

ZUNMIN LI received the master’s degree in naval architecture and ocean engineering, specializing in exhaust treatment for marine diesel engines from Ningbo University, in 2018.

![](images/bb7908737c76b9223bbaa4f6f5a59d3246dc75e94e39be9b36e185e1b0ead9e8.jpg)

He is currently a Lecturer with Binzhou Polytechnic, where he primarily focuses on teaching courses in marine engineering.

![](images/58f096eea4e082def90369630e8b3965a37afa32d47788adf5a165bdccb30784.jpg)

YANLIANG BI received the degree in transportation engineering from Dalian Maritime University.

He is currently an Associate Professor with Binzhou Polytechnic. He has primarily dedicated to teaching and research activities concerning nautical technology and ship handling. He has published over ten journal articles and has been awarded three invention patents.
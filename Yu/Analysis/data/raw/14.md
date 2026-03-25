# Adaptive Dynamic Programming for Optimal Path-Following Control of Uncertain Autonomous Surface Vessels: Theory and Practice

Yang $\mathrm { W u } ^ { \mathbb { ( P ) } }$ , Hai Wang , Senior Member, IEEE, Xudong Zhao , Senior Member, IEEE, and Yueying Wang , Senior Member, IEEE

Abstract—Path following is a fundamental capability for autonomous surface vessels (ASVs). A typical path-following algorithm comprises two main modules: guidance and control. In the guidance domain, the vector field (VF) approach has been widely adopted due to its demonstrated superiority over alternative guidance strategies. Consequently, it has been successfully applied to a range of unmanned systems, including ASVs, airships, and quadrotors. However, most existing VF guidance laws are constrained to simple geometric paths, such as straight lines and circular orbits. Therefore, their practical applicability is limited in real-world engineering scenarios. To address this limitation, this paper introduces a novel, continuously differentiable VF capable of handling general curved paths, thereby significantly broadening the application scope of the VF methodology. In terms of control, a major challenge for ASVs lies in achieving long-endurance operation while maintaining robustness against uncertainties. The finite-time uncertainty observer (FTUO)-based adaptive dynamic programming (ADP) approach has been shown to be effective in addressing this challenge. Nevertheless, common FTUO-based ADP methods often suffer from drawbacks such as system chattering, observer peaking, and asymptotic convergence. In response to this situation, this paper proposes a modified FTUO-based ADP method for ASVs. This approach eliminates undesirable effects, i.e., chattering and peaking, and further saves control energy. Both simulation and experimental results verify the effectiveness and advantages of the proposed path-following algorithm.

Note to Practitioners—This study tackles a key challenge in marine engineering: enabling the ASV to follow a curved path smoothly and energy efficiently in real ocean conditions. Most existing VF guidance methods are effective for simple

Received 14 April 2025; revised 30 September 2025; accepted 18 October 2025. Date of publication 27 October 2025; date of current version 7 November 2025. This article was recommended for publication by Associate Editor D. Famularo and Editor G. Fortino upon evaluation of the reviewers’ comments. This work was supported in part by the National Natural Science Foundation of China under Grant 62421004, Grant 62473243, Grant U24A20279, and Grant 62533004; and in part by Shandong Provincial Natural Science Foundation under Grant ZR2024QF114. (Corresponding author: Yueying Wang.)

Yang Wu is with the Institute of Automation, Qilu University of Technology (Shandong Academy of Sciences), Jinan 250353, China (e-mail: yang.huzi.wu@gmail.com).

Hai Wang is with the School of Engineering and Energy, Murdoch University, Perth, WA 6150, Australia (e-mail: hai.Wang@murdoch.edu.au).

Xudong Zhao is with the Faculty of Electronic Information and Electrical Engineering, Dalian University of Technology, Dalian 116024, China (e-mail: xudongzhao $@$ dlut.edu.cn).

Yueying Wang is with the School of Computer Science and Technology, Tongji University, Shanghai 201804, China (e-mail: yueyingwang@ shu.edu.cn).

paths but exhibit degraded performance for curved paths. This research proposes a smooth VF-based guidance strategy that supports general curved paths. An ADP-based control policy with guaranteed finite-time convergence is developed to reduce energy consumption and achieve long-endurance operation. An FTUO is also built to handle ocean disturbances without inducing chattering, simplifying real-world implementation. Future work will generalize the proposed control framework to multiple ASVs. Compared to single-vessel application scenarios, cooperative control of multiple ASVs introduces greater complexity, particularly in handling collision avoidance, network connectivity, and communication delays. To address these issues, we plan to exploit a barrier function to modify the VF guidance module and the cost function to achieve safe cooperative motion. In addition, we will integrate the Lyapunov-Krasovskii function with the ADP algorithm to ensure robustness to communication delays.

Index Terms—Autonomous surface vessel, path following, vector field guidance, optimal control, adaptive dynamic programming, uncertainty/disturbance observer.

# I. INTRODUCTION

A UTONOMOUS surface vessels (ASVs) now offer asafe, environmentally friendly, and economical means of performing various marine operations [1], [2], [3]. Thus, motion control, a key to enabling the operational capabilities of ASVs, has become a prominent area of research [4], [5]. ASVs have three motion modes: path following, trajectory tracking, and station keeping [6]. From a technical perspective, path following emphasizes convergence to a predefined trajectory without enforcing strict temporal constraints. Given the underactuated dynamics and limited maneuverability of ASVs, this motion mode is more appropriate than other motion modes [7]. Although studies on path following of ASVs been extensively studied, several challenging problems still require in-depth investigation, three of which are addressed in this work.

The guidance law represents the most critical module in the path following algorithm [8], [9], [10]. Currently, popular guidance techniques within the ASV domain are dynamic virtual ship (DSV) guidance [11], [12], line-of-sight (LOS) guidance [13], and vector field (VF) guidance [14]. Each method is based on distinct principles and exhibits inherent limitations. DSV guidance, as utilized in [11] and [12], enables curved path following for underactuated ASVs and has shown effectiveness in simulation. However, this method suffers from a critical singularity issue when the yaw angle error satisfies $\psi _ { e } = \pm 0 . 5 \pi$ , as highlighted in [12]. To avoid ψ . πthis, the ASV must maintain a nonzero trailing distance behind the virtual ship, which inevitably compromises steady-state path-following accuracy. Therefore, despite its capability for handling curvature, DSV guidance exhibits structural limitations in achieving high-precision tracking. In contrast, LOS guidance offers a more intuitive implementation. However, its effectiveness is highly sensitive to the lookahead distance. An inappropriate selection may degrade guidance quality, introduce singularities, reduce path smoothness, or even result in task failure [15]. Various modifications, such as integral LOS [16], adaptive LOS [17], and observer-based LOS [18], have been proposed to remove the adverse effect of the lookahead distance. Despite these modifications, theoretical studies such as [19] indicate that VF guidance outperforms LOS guidance in both along-track and cross-track error reduction. VF guidance, therefore, emerges as a more promising alternative. Unlike DSV and LOS, VF methods inherently offer smoother convergence and better path-following performance. For example, [20] developed three VFs to enable convergence to either a fixed point or a standoff circle. For planar motion of underwater vehicles, [21] proposed a time-varying VF designed to achieve curved-path following, incorporating a design concept similar to the lookahead distance used in LOS guidance. This approach was further extended to address obstacle avoidance in [22]. Despite these advances, the VF guidance remains a challenging open problem, particularly when formulated in the Frenet–Serret frame. The key to resolving this issue is to construct a continuously differentiable VF.

Uncertainties frequently arise in ASVs due to modeling inaccuracies and environmental disturbances [23]. Many researchers have employed parameter identifiers to construct uncertainty estimation and compensation mechanisms to address this issue. These approaches enhance control robustness while reducing conservatism, as shown in [24]. However, the application of parameter identifiers relies on a critical assumption: the existence of a parameterized decomposition of uncertainties. In practice, such a condition is rarely met, making this method less applicable in real-world scenarios. To overcome this limitation, an alternative strategy involving the use of the sign(·) function has been proposed to develop finite-time uncertainty observers (FTUOs), as presented in [25]. These observers exhibit rapid convergence and achieve a sufficiently small residual set, offering a more responsive mechanism for uncertainty estimation. However, FTUOs introduce new challenges. The use of discontinuous functions such as sign(·) often leads to chattering effects, which may degrade control performance. The selection of observer gains heavily depends on prior knowledge of uncertainty bounds. Since these bounds are typically time-varying and often unknown, the gain selection is usually overly conservative. This leads to unnecessary energy consumption and may cause the observer to exhibit peaking behavior. These issues indicate that although FTUOs remove the parameter identifiers’ structural constraints, they require further in-depth investigation.

Optimal control plays a fundamental role in ensuring longendurance operation and energy efficiency of ASVs [26], [27].

In recent years, adaptive dynamic programming (ADP), a form of reinforcement learning [28], has been widely adopted by many researchers to form an optimal control policy because of its strong self-learning abilities and capability to avoid the curse of dimensionality [29]. To date, ADP has been successfully applied in various unmanned systems, such as ASVs [30], robotic manipulators [31], and quadrotors [32]. Despite its increasing adoption, ADP still faces two major challenges. The first challenge is the need for persistent excitation to ensure convergence. Several techniques have been proposed to address this issue, such as the past measurement approach [33] and the introduction of probing noise [34]. The second challenge is the slow convergence rate of most ADP algorithms, which typically achieve only asymptotic convergence. Faster convergence is desirable, as it can further reduce control energy consumption and enhance real-time performance. However, compared to the extensive focus on ensuring excitation conditions, comparatively less research has addressed the convergence speed problem. This reveals a significant gap in the current literature and highlights the need for more effective and efficient ADP frameworks.

Given the theoretical importance and the practical need, this paper proposes a novel near-optimal path-following control algorithm for uncertain ASVs with a rapid learning capability. The key contributions of this work are as follows.

1) This article presents a novel cross-track-error-dependent VF guidance logic designed within the Frenet-Serret frame. It enables the ASV to converge smoothly to a parameterized curved path, a capability that most existing VF guidance techniques cannot achieve (see [35], [36] for reference). The proposed VF guidance law is applicable not only to ASVs, but also to other unmanned systems, such as airships [35] and quadrotors [32].

2) This article explores the use of ADP for energy optimization, aiming to maximize the navigation duration of the ASV. Specifically, it proposes a learning policy for the critic and actor neural networks (NNs) that incorporates a terminal attractor. This design enables the feedback control signal to converge to its approximate optimal value within a finite time, which remains a challenge for most existing ADP algorithms (see [27], [29], [30], [31], [32], [33], [34] for reference).

3) To address the adverse effects of external disturbances and model inaccuracies commonly encountered in ASVs, this work introduces a novel FTUO. The proposed FTUO achieves high real-time performance and accuracy in disturbance and uncertainty reconstruction and compensation, while also eliminating undesirable behaviors such as system chattering and observer peaking (see [25] for reference).

The rest of this paper is organized as follows. Section II gives the ASV model and the path-following error system. Section III develops a continuouslyA di ˆ fferentiable VF guidance module. Section IV describes the uncertainty observer. Section V and VI detail the near-optimal path-following controller with a fast learning capability. Section VII presents the simulation and experimental results. Section VIII concludes this paper.

Notation: $\mathcal { R }$ denotes the set of real numbers, while $\mathcal { R } _ { > 0 }$ >denotes the set of strictly positive real numbers. The symbol $| \cdot |$ stands for the absolute value of a real number, and $\| \cdot \|$ represents either the Euclidean norm of a vector or the induced norm of a matrix. $\mathrm { s i g ( \cdot ) ^ { \star } ( \cdot ) ~ = ~ | \cdot ~ | ^ { \star } ~ \cdot ~ s i g n ( \cdot ) ~ }$ , where sign(·) denotes the standard sign function. Additionally, $\lambda _ { m i n } ( \cdot )$ refers λto the smallest eigenvalue of a matrix, and diag(·) constructs a diagonal matrix from a vector by placing the vector’s elements on the main diagonal and zeros elsewhere.

# II. UNDERACTUATED ASV MODEL AND PATH-FOLLOWING ERROR SYSTEM

# A. Underactuated ASV Model

The underactuated ASV model is given by [27]

$$
\begin{array} { r l } & { \dot { \boldsymbol { x } } = \boldsymbol { u } \cos \psi - \nu \sin \psi } \\ & { \dot { \boldsymbol { y } } = \boldsymbol { u } \sin \psi + \nu \cos \psi } \\ & { \dot { \boldsymbol { \psi } } = \boldsymbol { r } } \end{array}
$$

and

$$
\begin{array} { l } { \displaystyle { \dot { u } = \frac { m _ { \nu } } { m _ { u } } \nu r - \frac { d _ { u } } { m _ { u } } u + \frac { \tau _ { u } } { m _ { u } } + \tau _ { u , d } } } \\ { \displaystyle { \dot { \nu } = \frac { m _ { u } } { m _ { \nu } } u r - \frac { d _ { \nu } } { m _ { \nu } } \nu + \tau _ { \nu , d } } } \\ { \displaystyle { \dot { r } = \frac { m _ { u } - m _ { \nu } } { m _ { r } } u \nu - \frac { d _ { r } } { m _ { r } } r + \frac { \tau _ { r } } { m _ { r } } + \tau _ { r , d } , } } \end{array}
$$

where ${ \boldsymbol { \eta } } ~ = ~ [ x , y ] ^ { \mathrm { { T } } }$ defines the position and $\psi$ denotes the η ,yaw angle in the inertial reference frame; $u , \nu ,$ ψ, and $r$ signify the surge velocity, sway velocity, and yaw rate in the bodyfixed reference frame, respectively; $m _ { \iota }$ describes the mass; $d _ { \iota }$ depicts the damping term; $\tau _ { t }$ is the control input; $\tau _ { \iota , d }$ denotes τı τı,the bounded uncertainty and consists of modeling errors and environmental disturbances, i.e., $B _ { \tau _ { \iota , d } } \ \in \ { \mathcal R } _ { > 0 }$ exists so that $| \tau _ { \iota , d } | \leq B _ { \tau _ { \iota , d } }$ ; and $\iota = u , \nu , r$ .

, τı, ı , ,Remark 1: The sway velocity of ASVs is passively bounded, and [4] details its reason. In this work, the bound $B _ { \tau _ { t , d } }$ is used τı,solely for stability analysis and not for control design.

# B. Path-Following Error System

To enable path following of ASVs, the reference path is defined as $\bar { \eta _ { D } } = \left[ x _ { D } ( s ) , \bar { y _ { D } ( s ) } \right] ^ { \mathrm { T } }$ , where $s$ represents the arc η ,length of the path. Accordingly, the along-track error $e _ { A }$ and the cross-track error $e _ { C }$ are expressed in the path reference frame as

$$
\left[ \begin{array} { l } { e _ { A } } \\ { e _ { C } } \end{array} \right] = \left[ \begin{array} { l l } { \cos \psi _ { D } } & { \ \sin \psi _ { D } } \\ { - \sin \psi _ { D } } & { \ \cos \psi _ { D } } \end{array} \right] \left[ \begin{array} { l } { x _ { E } } \\ { y _ { E } } \end{array} \right] ,
$$

where $\psi _ { D } = \arctan 2 \left[ \mathrm { d } y _ { D } ( s ) / \mathrm { d } s , \mathrm { d } x _ { D } ( s ) / \mathrm { d } s \right]$ , and $x _ { E } = x - x _ { D }$ and $y _ { E } = y - y _ { D }$ .

Differentiating (3) and substituting from (1) yields the path-following error system of the form

$$
\begin{array} { r l } & { \dot { \boldsymbol { e } } _ { A } = U \cos \left( \psi - \psi _ { D } + \beta \right) - \left[ \zeta \left( s \right) - \xi \left( s \right) \boldsymbol { e } _ { C } \right] \dot { s } } \\ & { \dot { \boldsymbol { e } } _ { C } = U \sin \left( \psi - \psi _ { D } + \beta \right) - \xi \left( s \right) \boldsymbol { e } _ { A } \dot { s } , } \end{array}
$$

where $\begin{array} { r l r l r l } { U } & { { } } & { \ } & { { } = } & { } & { { } \ \sqrt { u ^ { 2 } + \nu ^ { 2 } } } \end{array}$ is the ASV speed, β= arctan $( \nu , u )$ is the sideslip angle, $\begin{array} { r l r l } { \zeta \left( s \right) } & { { } = } & { } \end{array}$ $\sqrt { ( \mathrm { d } y _ { D } ( s ) / \mathrm { d } s ) ^ { 2 } + ( \mathrm { d } x _ { D } ( s ) / \mathrm { d } s ) ^ { 2 } }$ ζis the arc length differential, and $\xi ( s ) = \mathtt { d }$ ˚arctan 2 $\mathbf { \sigma } _ { : } \left[ \mathrm { d } y _ { D } ( s ) / \mathrm { d } s , \mathrm { d } x _ { D } ( s ) / \mathrm { d } s \right] \mathbf { \boldsymbol { \mathscr { s } } } / \mathrm { d } s$ is the rate ξ / ,of change of the path’s curvature.

Now, this work provides a standard assumption.

Assumption 1: [35], [36] The term $\boldsymbol { \eta _ { D } } = \bar { \left[ x _ { D } ( s ) , y _ { D } ( s ) \right] ^ { \mathrm { T } } }$ is η ,a twice differentiable vector function of the path parameter $s$ , whose first and second derivatives are bounded. Furthermore, $\eta _ { D }$ describes a regular curve; that is, it satisfies the condition $\dot { \sqrt { ( \mathrm { d } y _ { D } ( s ) / \mathrm { d } s ) ^ { 2 } + \left( \mathrm { d } x _ { D } ( s ) / \mathrm { d } s \right) ^ { 2 } } } \neq 0 .$

# III. CONTINUOUSLY DIFFERENTIABLE VECTOR FIELD GUIDANCE LAW

This study develops a continuously differentiable VF

$$
\psi _ { V F } \left( e _ { C } \right) = - \psi _ { V F } ^ { \infty } \frac { e ^ { 2 \kappa _ { V F } e _ { C } } - 1 } { e ^ { 2 \kappa _ { V F } e _ { C } } + 1 } ,
$$

where $\psi _ { V F } ^ { \infty } \in ( 0 , \pi / 2 ]$ and $\kappa _ { V F } \in \mathcal { R } _ { > 0 }$ decides the converging ψspeed of $e _ { C }$ , π/ κ >. Notice from (5) that $\begin{array} { l l } { e _ { C } } & {  } & { + \infty } \end{array}$ products $\psi _ { V F } ( e _ { C } ) \ :  \ : - \psi _ { V F } ^ { \infty }$ , $e _ { C } \ \to \ - \infty$ gives $\psi _ { V F } ( e _ { C } ) \ :  \ : \psi _ { V F } ^ { \infty }$ , and $e _ { C } = 0$ yields $\psi _ { V F } ( e _ { C } ) = 0$ .

ψIn the VF guidance architecture, $\psi _ { A , D } = \psi - \psi _ { D } + \beta$ , which ψ , ψ ψ βdenote the yaw angle difference, requires decaying to the VF (5). Thus, a large cross-track error $e _ { C }$ drives the ASV towards the path at an angle $\psi _ { V F } ^ { \infty }$ . As both $e _ { C }$ and the mismatch angle $\psi _ { A , D } - \psi _ { V F }$ ψapproach zero, the yaw angle $\psi$ converges to $\psi _ { D } -$ $\beta _ { D }$ , where $\beta _ { D } =$ arctan $2 ( \nu , u _ { D } )$ .

β ,Summarizing the above analysis gives Lemma 1.

Lemma $^ { l }$ : The adaptation law of the path parameter $s$

$$
\dot { s } = \frac { \kappa _ { A } e _ { A } + U \cos \psi _ { A , D } } { \zeta \left( s \right) }
$$

and the reference yaw angle $\psi _ { C }$

$$
\begin{array} { l } { { \dot { \psi } _ { C } = r _ { C } , ~ r _ { C } = ~ - \kappa _ { B } \psi _ { V F , A , D } + \xi \left( s \right) \dot { s } - \dot { \beta } + \dot { \psi } _ { V F } } } \\ { { { } } } \\ { { - U e _ { C } \operatorname { t a n h } \left( \frac { U e _ { C } \psi _ { V F , A , D } } { \epsilon } \right) , } } \end{array}
$$

ensure the exponential convergence of $e _ { A } , e _ { C }$ , and $\psi _ { V F , A , D }$ to ψ , ,a small enough residual set around the equilibrium point. In (6) and (7), $\kappa _ { A } \in \mathcal { R } _ { > 0 }$ $\kappa _ { B } \in \mathcal { R } _ { > 0 }$ and $\epsilon \in \mathcal { R } _ { > 0 }$ are guidance κparameters and $\epsilon$ > , κ > ,  >takes a sufficiently small value.

Proof: In view of the standard quadratic form’s concise structure, analytical tractability, and mathematically favorable properties such as positive definiteness and well-behaved derivatives, this paper adopts the standard quadratic function $V _ { V F } = 0 . 5 ~ e _ { A } ^ { 2 } + 0 . 5 ~ e _ { C } ^ { 2 } + 0 . 5 \psi _ { V F , A , D } ^ { 2 }$ as the Lyapunov func-. . . ψ , ,tion for the guidance loop to facilitate the stability analysis. Differentiating it and using (4), (6), and (7) gives

$$
\begin{array} { l } { { \dot { V } _ { V F } = e _ { A } \{ U \cos \psi _ { A , D } - [ \zeta ( s ) - \xi ( s ) e _ { C } ]  \dot { s } \} } } \\ { { \qquad + e _ { C } [ U \sin \psi _ { A , D } - \xi ( s ) e _ { A } \dot { s } ] + \psi _ { V F , A , D } \times } } \\ { { \qquad [ r _ { C } + \xi ( s ) \dot { s } - \dot { \beta } - \dot { \psi } _ { V F }  } } \\ { { \qquad - U e _ { C } \operatorname { t a n h } ( \frac { U e _ { C } \psi _ { V F , A , D } } { \epsilon } ) ] } } \\ { { \qquad =  - \kappa _ { A } e _ { A } ^ { 2 } - \kappa _ { B } \psi _ { V F , A , D } ^ { 2 } + e _ { C } U \sin \psi _ { V F }  } } \\ { { \qquad + e _ { C } U ( \sin \psi _ { A , D } - \sin \psi _ { V F } )  } } \end{array}
$$

$$
- U e _ { C } \psi _ { V F , A , D } \operatorname { t a n h } \left( \frac { U e _ { C } \psi _ { V F , A , D } } { \epsilon } \right) .
$$

Notice from (5) that $e _ { C } \psi _ { V F } \leq e _ { C } \sin \psi _ { V F } \leq \frac { 2 } { \pi } e _ { C } \psi _ { V F } \leq 0$ . ψThis, together with the fact that $\psi _ { V F }$ ψ π ψis globally Lipschitz function, yields that $B _ { \psi _ { V F } } \in \mathcal { R } _ { > 0 }$ ψexists so that $e _ { C } \sin \psi _ { V F } \ \leq$ − 2BψVF e2C ≤ 0.

πThen, exploiting two inequalities

$$
\left| \sin \psi _ { A , D } - \sin \psi _ { V F } \right| \leq \left| \psi _ { A , D } - \psi _ { V F } \right| = \left| \psi _ { V F , A , D } \right|
$$

and

$$
\begin{array} { r l } & { U \left| e _ { C } \right| \left| \psi _ { V F , A , D } \right| - U e _ { C } \psi _ { V F , A , D } \operatorname { t a n h } \left( \frac { U e _ { C } \psi _ { V F , A , D } } { \epsilon } \right) } \\ & { \quad \leq - 0 . 2 8 7 5 \epsilon } \end{array}
$$

rewrites (8) as

$$
\dot { V } _ { V F } \leq - \kappa _ { A } e _ { A } ^ { 2 } - \frac { 2 B _ { \psi _ { V F } } } { \pi } e _ { C } ^ { 2 } - \kappa _ { B } \psi _ { V F , A , D } ^ { 2 } + 0 . 2 8 7 5 \epsilon .
$$

Given Lyapunov stability theory and (11), the equilibrium point of $e _ { A } , e _ { C }$ , and $\psi _ { V F , A , D }$ is uniformly asymptotically stable. ψ , ,This completes the proof.

Remark 2: This paper first constructs the continuously differentiable VF (5) based on the hyperbolic tangent function and, in conjunction with the Frenet–Serret frame, proposes the VF-based guidance module (6) and (7) applicable to various types of courses, including straight lines, circular paths, B-spline curves, and other smooth, differentiable, and regular curves. This module exhibits adaptability comparable to the LOS and DSV methods, indicating its suitability for diverse path types. In terms of path following accuracy, it outperforms the DSV method (see [11], [12] for example). Compared with the LOS method (see [14] for example), the proposed approach enables smoother convergence of the ASV to the reference path, thereby improving overall path following performance. It is worth noting that in (7), the term $\dot { \boldsymbol { \beta } }$ serves as a sideslip angle βcompensation component. Existing studies have shown that the sideslip angle observer can provide an accurate estimate of this term. Since the sideslip angle observation is not the focus of this paper, interested readers are referred to [37] for further details. As shown in (5) and (11), the parameters $K V F$ , $\kappa _ { A }$ , and $\pmb { K } _ { B }$ significantly influence the convergence behavior κ κof the path-following error. Leveraging the monotonicity of the tanh(·) function and the principles of finite-time stability theory, it can be concluded that appropriately increasing these parameters effectively reduces the convergence time of the path-following error, thereby enhancing the response speed.

# IV. OBSERVER

This section builds an observer to reconstruct $\tau _ { \iota , d } ~ ( \iota = u , r )$ . Lemma 2 details its structure.

Lemma 2: The observer

$$
\begin{array} { r l } & { ( \dot { \varsigma } _ { \iota } = \kappa _ { \iota , O , 1 } \varsigma _ { \iota } + { \cal F } _ { \iota } + \frac { \tau _ { \iota } } { m _ { \iota } }  } \\ & {  \{ \vartheta _ { \iota } = \iota - \varsigma _ { \iota }   } \\ & {   \dot { \hat { \vartheta } } _ { \iota } = \dot { \vartheta } _ { \iota } + \kappa _ { \iota , O , 2 } | \vartheta _ { \iota } - \hat { \vartheta } _ { \iota } | ^ { \ell _ { \iota , O } } \operatorname { t a n h } ( \vartheta _ { \iota } - \hat { \vartheta } _ { \iota } )   } \\ & {   \hat { \tau } _ { \iota , d } = \dot { \vartheta } _ { \iota } + \kappa _ { \iota , O , 1 } ( \iota - \hat { \vartheta } _ { \iota } ) ,  } \end{array}
$$

ensures the finite-time convergence of the observer errors $\tilde { \tau } _ { u , d } ~ = ~ \tau _ { u , d } - \hat { \tau } _ { u , d }$ and $\tilde { \tau } _ { r , d } ~ = ~ \tau _ { r , d } - \hat { \tau } _ { r , d }$ , i.e., $\tilde { \tau } _ { u , d }$ and $\tilde { \tau } _ { u , d }$ decay to a small residual set within a finite settling time, where $\kappa _ { \iota , O , 1 } \in \mathcal { R } _ { > 0 }$ $\kappa _ { \iota , O , 2 } \in \mathcal { R } _ { > 0 }$ and $\ell _ { \iota , O } \in \mathcal { R } _ { > 0 }$ are observer parameters with $0 < \ell _ { \iota , O } < 1$ , $F _ { u } \left( u , \nu , r \right) = m _ { \nu } / m _ { u } \nu r - d _ { u } / m _ { u } u ,$ $F _ { r } \left( u , \nu , r \right) = ( m _ { u } - m _ { \nu } ) / m _ { r } u \nu - d _ { r } / m _ { r } r .$ .

, , / /Proof: This proof is composed of three steps. To proceed, define $\mathcal { \tilde { \vartheta } } _ { \iota } = \vartheta _ { \iota } - \hat { \vartheta } _ { \iota }$ .

ϑı ϑı ϑStep 1. When $| \tilde { \vartheta } _ { \iota } | > 1$ , $\operatorname { t a n h } ( 1 ) < | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) |$ holds. Notice ϑı >from (12) that the evolution of $\hat { \vartheta } _ { \iota }$ < ϑıcan be rewritten as $\dot { \hat { \vartheta } } _ { \iota } =$ $\dot { \vartheta } _ { \iota } + \kappa _ { \iota , O , 2 } | \tilde { \vartheta } _ { \iota } | ^ { \ell _ { \iota , O } } | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | \mathrm { s i g n } ( \tilde { \vartheta } _ { \iota } )$ ϑı ϑı. Then, choose the Lyapunov ϑı κı, ,function $V _ { \iota , { \cal O } } = 1 / 2 \tilde { \vartheta } _ { \iota } ^ { 2 }$ ϑı ϑı. Its time-derivative satisfies

$$
\begin{array} { r l } & { \dot { V } _ { \iota , O } = - \kappa _ { \iota , O , 2 } | \tilde { \vartheta } _ { \iota } | ^ { \ell _ { \iota , O } + 1 } | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | } \\ & { \qquad \leq - \kappa _ { \iota , O , 2 } \operatorname { t a n h } ( 1 ) ( \tilde { \vartheta } _ { \iota } ^ { 2 } ) ^ { ( \ell _ { \iota , O } + 1 ) / 2 } } \\ & { \qquad = - \sqrt { 2 } \kappa _ { \iota , O , 2 } \operatorname { t a n h } ( 1 ) ( V _ { \iota , O } ) ^ { ( \ell _ { \iota , O } + 1 ) / 2 } } \end{array}
$$

Based on finite-time stability theory, the time $T _ { O , 1 }$ of $\tilde { \vartheta } _ { \iota }$ converging to $| \tilde { \vartheta } _ { \iota } | < 1$ , ϑı is finite-time and satisfies the upper bound

$$
T _ { O , 1 } \leq \frac { \sqrt { 2 } \left[ V ( 0 ) \right] ^ { \frac { 1 - \ell _ { \iota , O } } { 2 } } } { \kappa _ { \iota , O , 2 } ( 1 - \ell _ { \iota , O } ) \operatorname { t a n h } ( 1 ) } .
$$

Step 2. When $0 < | \tilde { \vartheta } _ { \iota } | \leq 1$ , $| \tilde { \vartheta } _ { \iota } | - | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | < 1$ holds and when $1 < \ell _ { \iota , O } + 1 < 2$ <, $| \tilde { \vartheta } _ { \iota } | ^ { \ell _ { \iota , o } + 1 } / ( \ell _ { \iota , O } + 1 ) > | \tilde { \vartheta } _ { \iota } | - ( \ell _ { \iota , O } ) / ( \ell _ { \iota , O } + 1 )$ < \`ı, <holds. In this case, $\dot { V } _ { \iota , O }$ ϑımeets $\dot { V } _ { \iota , O } = - \kappa _ { \iota , O , 2 } | \tilde { \vartheta } _ { \iota } | ^ { \ell _ { \iota , O } + 1 } | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | <$ $\begin{array} { r l r } { - \kappa _ { \iota , O , 2 } \big [ ( \ell _ { \iota , O } + 1 ) | \tilde { \vartheta } _ { \iota } | - \ell _ { \iota , O } \big ] | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | } & { { } \quad < } & { - \kappa _ { \iota , O , 2 } ( \ell _ { \iota , O } + \ell _ { \iota , O } ) , } \end{array}$ $1 ) | \tilde { \partial } _ { \iota } | | \operatorname { t a n h } ( \tilde { \vartheta } _ { \iota } ) | + \kappa _ { \iota , O , 2 } \ell _ { \iota , O } < - \kappa _ { \iota , O , 2 } ( \ell _ { \iota , O } + 1 ) | \tilde { \vartheta } _ { \iota } | ( 1 - | \tilde { \vartheta } _ { \iota } | ) +$ $\kappa _ { \iota , O , 2 } \ell _ { \iota , O }$ ϑı κı, , \`ı, < κı, , \`ı, ϑı ϑı. Consequently, through simple mathematical κı, , \`ı,operations, we have

$$
\dot { V } _ { \iota , O } \leq - \sqrt { 2 } \kappa _ { \iota , O , 2 } ( \ell _ { \iota , O } + 1 ) ( V _ { \iota , O } ) ^ { 1 / 2 } + \kappa _ { \iota , O , 2 } ( 2 \ell _ { \iota , O } + 1 ) .
$$

Combined with practical finite-time stability theory, this shows the time $T _ { O , 2 }$ for $\tilde { \vartheta } _ { \iota }$ to settle to its residual set near , ϑıthe equilibrium point is finite and is upper bounded by

$$
T _ { O , 2 } \leq \frac { \sqrt { 2 } \left[ V ( T _ { O , 1 } ) \right] ^ { \frac { 1 } { 2 } } } { \kappa _ { \iota , O , 2 } ( 1 + \ell _ { \iota , O } ) \iota } ,
$$

where $\iota$ is a constant and satisfies $0 < \iota < 1$ .

ι < ι <Step 3. Taking the first-order derivative of $\vartheta _ { \iota }$ and exploiting (12) yields $\tilde { \tau } _ { \iota , d } ~ = ~ - \kappa _ { \iota , O , 1 } \tilde { \vartheta } _ { \iota }$ . This verifies $\tilde { \tau } _ { \iota , d }$ has the same τı, κı, ,convergence property as $\tilde { \vartheta } _ { \iota }$ ı τı,. This completes the proof.

ϑıRemark 3: Although existing FTUOs can achieve finitetime convergence of observation errors, they typically rely on iterative tuning to determine observer gains, since these gains depend on the unknown bounds of disturbances (see, for instance, [25]). However, in practical engineering applications, obtaining such bound information is often challenging. In response, the proposed method introduces a predictive signal $\varsigma _ { t }$ to eliminate the dependence of observer gains on disturςıbance bounds. In addition, the function $\operatorname { t a n h } ( { \cdot } )$ is employed to mitigate chattering effects caused by the discontinuity of sign(·). When velocity information is not directly measurable, an observer can be established using only position information, following the construction approach outlined in (12). The theoretical analysis shows that the total time needed for $\bar { \vartheta } \iota$ to converge to its residual set is given by $T _ { O , 1 } + T _ { O , 2 }$ ϑı. As shown in (13) and (16), increasing $\ell _ { \iota , O }$ , ,results in a larger $T _ { O , 1 }$ but a smaller $T _ { O , 2 }$ \`ı,. This slows down the first stage $( | \tilde { \vartheta } _ { \iota } | > 1 )$ , but speeds up the second $( 0 < | \tilde { \vartheta } _ { \iota } | \leq 1 )$ ). However, the increase in $T _ { O , 1 }$ is more dominant, leading to a longer ,overall convergence time. In contrast, choosing the larger gain $\kappa _ { \iota , O , 2 }$ will reduce both $T _ { O , 1 }$ and $T _ { O , 2 }$ , thus strengthenκı, , , ,ing the finite-time convergence effect. Therefore, in terms of the convergence speed, a smaller $\ell _ { \iota , O }$ and a larger √ $\kappa _ { \iota , O , 2 }$ are preferable. Since $\operatorname { t a n h } ( 1 ) ~ \approx ~ 0 . 7 6 1 5$ and $\sqrt { 2 } \approx 1 . 4 1 4 2$ , . .the upper bounds of the convergence time can be further simplified as $T _ { O , 1 } \leq 1 . 8 5 7 1 \times [ V ( \bar { 0 } ) ] ^ { ( 1 - \ell _ { 2 , O } ) / 2 } / \left[ { K _ { \iota , O , 2 } \left( 1 - \ell _ { \iota , O } \right) } \right]$ and $T _ { O , 2 } \leq 1 . 4 1 4 2 \left[ V \left( T _ { O , 1 } \right) \right] ^ { 1 / 2 } / \left[ \kappa _ { \iota , O , 2 } \left( 1 + \bar { \ell _ { \iota , O } } \right) \iota \right]$ .

![](images/2b9594bcba9e0ad1cd079228d90de21cc9732db46ae4bd67c136d97ea8030483.jpg)  
Fig. 1. The overall structure diagram.

# V. NEAR-OPTIMAL PATH-FOLLOWING CONTROL WITH FAST LEARNING

The purpose of this section is to ensure that the yaw angle $\psi$ and the surge velocity $u$ track their respective references, $\psi _ { C }$ and $u _ { C }$ , in a near-optimal manner. However, 1) the ψnonautonomous nature of ASVs poses a technical difficulty in applying the ADP to path-following problem; and 2) directly introducing $\tau _ { \iota }$ $\dot { \mathbf { \Omega } } _ { t } \left( t = u , r \right)$ into the value function makes the cost τı ı ,index ill-defined, since $\tau _ { \iota }$ may be persistently exciting during path following [33]. Following the idea in [33], this paper first designs a feedforward control signalAˆ $\tau _ { \iota , C }$ to solve this issue. τı,Then, a near-optimal feedback control signal $\tau _ { \iota , E }$ is developed τı,using the ADP algorithm (see Figure 1 for the overall structure diagram). In summary, the control signal $\tau _ { \iota }$ is composed of two components and is expressed as

$$
\tau _ { \iota } = \tau _ { \iota , C } + \tau _ { \iota , E } , \iota = u , r .
$$

# A. Feedforward Control

The ASV model (1) suggests that the feedforward control signalsAˆ $\tau _ { u , C }$ and $\tau _ { r , C }$ take the form

$$
\begin{array} { l } { { \dot { u } _ { C } = F _ { u } \left( u _ { C } , \nu , r _ { C } \right) + \displaystyle \frac { \tau _ { u , C } } { m _ { u } } , \dot { \psi } _ { C } = r _ { C } } } \\ { { \dot { r } _ { C } = F _ { r } \left( u _ { C } , \nu , r _ { C } \right) + \displaystyle \frac { \tau _ { r , C } } { m _ { r } } . } } \end{array}
$$

This leads to the error system

$$
\begin{array} { r l } & { \dot { u } _ { E } = F _ { u , E } \left( u _ { C } , r _ { C } , u , \nu , r \right) + \frac { \tau _ { u , E } } { m _ { u } } + \tau _ { u , d } , \dot { \psi } _ { E } = r _ { E } } \\ & { \dot { r } _ { E } = F _ { r , E } \left( u _ { C } , r _ { C } , u , \nu , r \right) + \frac { \tau _ { r , E } } { m _ { r } } + \tau _ { r , d } , } \end{array}
$$

where $\begin{array} { r l r } { u _ { E } } & { { } = } & { u \mathrm { ~ - ~ } u _ { C } } \end{array}$ , $\begin{array} { r c l } { \psi _ { E } } & { = } & { \psi - \psi _ { C } } \end{array}$ , $\begin{array} { r l r } { \tau _ { \iota , E } } & { { } = } & { \tau _ { \iota } \mathrm { ~ - ~ } } \end{array}$ $\tau _ { \iota , C }$ $\begin{array} { r l r } { ( \imath } & { { } = } & { u , r ) } \end{array}$ , $\begin{array} { r l r } { F _ { u , E } \left( u _ { C } , r _ { C } , u , \nu , r \right) } & { { } = } & { F _ { u } \left( u _ { C } , \nu , r _ { C } \right) \ - \ } \end{array}$ $F _ { u } \left( u , \nu , r \right)$ ,with $F _ { r } ( u _ { C } , \nu , r _ { C } ) = ( m _ { u } - m _ { \nu } ) / m _ { r } u _ { C } \nu - d _ { r } / m _ { r } r _ { C }$ , and $\begin{array} { r c l } { F _ { r , E } \left( u _ { C } , r _ { C } , u , \nu , r \right) } & { = } & { F _ { r } \left( u _ { C } , \nu , r _ { C } \right) - F _ { r } \left( u , \nu , r \right) } \end{array}$ with $F _ { r } \left( u _ { C } , \nu , r _ { C } \right) = m _ { \nu } / m _ { u } \nu r _ { C } - d _ { u } / m _ { u } u _ { C }$ .

# B. Near-Optimal Feedback Control

Given the advantages of sliding mode control, including its simple structure and ease of implementation, as well as its ability to achieve effective convergence of the yaw angle tracking error $\psi _ { E }$ and angular velocity tracking error $r _ { E }$ ψwithout relying on analytical derivative computations or introducing filters, this paper introduces the following sliding mode manifold:

$$
S = r _ { E } + \kappa _ { S } \psi _ { E } ,
$$

where $\kappa _ { S } \in \mathcal { R } _ { > 0 }$ is a sliding mode manifold parameter. Notice κ >from (20) that the achievement of $\vert S \vert \le \varepsilon _ { S }$ with $\varepsilon _ { S }$ of a small ε εconstant guarantees the convergence of the yaw angle error $\psi _ { E }$ and the yaw angular velocity error $r _ { E }$ to a small residual ψset.

By defining an augmented state $X = [ S , u _ { E } ] ^ { \mathrm { T } }$ and using (19) and (20), we get

$$
\dot { X } = F + G \tau _ { E } + \Delta ,
$$

where $\boldsymbol { F } = [ F _ { r , E } + \kappa _ { S } r _ { E } , F _ { u , E } ] ^ { \mathrm { T } }$ , $G = \mathrm { d i a g } ( 1 / m _ { r } , 1 / m _ { u } )$ , $\tau _ { E } =$ $[ \tau _ { r , E } , \tau _ { u , E } ] ^ { \mathrm { T } }$ ,, and $\Delta = [ \tau _ { u , d } , \tau _ { r , d } ] ^ { \mathrm { T } }$ .

, , τ , τ , , τ ,Given the nominal system of (21), i.e., $\dot { X } = F + G \tau _ { E }$ , the infinite horizon value function is constructed as

$$
\begin{array} { r l } & { J ( X ) = \displaystyle \int _ { t } ^ { \infty } \left[ \hat { \Delta } ^ { \mathrm { T } } ( \varsigma ) P \hat { \Delta } ( \varsigma ) + { X } ^ { \mathrm { T } } ( \varsigma ) Q X ( \varsigma ) \right. } \\ & { \qquad \left. + \tau _ { E } ^ { \mathrm { T } } ( \varsigma ) R \tau _ { E } ( \varsigma ) \right] d \varsigma , } \end{array}
$$

$P \in \mathcal { R } _ { > 0 } ^ { 2 \times 2 } , \ Q \in \mathcal { R } _ { > 0 } ^ { 2 \times 2 }$ , and $R \in \mathcal { R } _ { > 0 } ^ { 2 \times 2 }$

> , > >Now, it is necessary to seek the optimal control action $\tau _ { E } ^ { * }$ that minimizes the cost function (22). Technically, $\tau _ { E } ^ { * }$ is τregarded as an admissible control action.

Definition 1: Consider the system (21) with $\Delta = 0$ . A feedback control policy $\tau _ { E } ( X ) \in \mathcal { C } _ { \tau _ { E } } ( \mathcal { C } _ { X } )$ is said to be admissible if τ τit is continuous on a compact set $\mathcal { C } _ { X }$ , ensures the stability of the system (22), satisfies $\tau _ { E } ( 0 ) = 0$ , and guarantees that the cost function $J [ X ( 0 ) ]$ τ is bounded for all initial states $X ( 0 ) \in { \mathcal { C } } _ { X }$ . Here, $\mathcal { C } \tau _ { E } ( \mathcal { C } _ { X } )$ denotes the set of admissible control actions τdefined on $\mathcal { C } _ { X }$ .

Substituting (21) into the derivative of $V ( X )$ gives the Hamiltonian [33]

$$
\begin{array} { r } { H \left( X , \tau _ { E } , \frac { \partial J } { \partial X } \right) = \ \frac { \partial J } { \partial X ^ { \mathrm { T } } } \left( F + G \tau _ { E } + \Delta \right) + \hat { \Delta } ^ { \mathrm { T } } P \hat { \Delta } + X ^ { \mathrm { T } } Q X } \\ { + \tau _ { E } ^ { \mathrm { T } } R \tau _ { E } . \quad \quad \quad \quad \quad \left( 2 \sqrt { \Delta } Y ^ { \mathrm { T } } \cdot \quad \quad \quad \quad \quad \quad \quad \quad \quad \right) } \end{array}
$$

This, together with Bellman’s optimality principle [31], shows the Hamilton–Jacobi-Bellman (HJB) function of the form

$$
\operatorname* { m i n } _ { \tau _ { E } } H \left( X , \tau _ { E } , \frac { \partial J ^ { * } } { \partial X } \right) = 0 ,
$$

where $J ^ { * }$ is the optimal cost index.

Using the stationary condition gives [31]

$$
\tau _ { E } ^ { * } = - 0 . 5 R ^ { - 1 } G \frac { \partial J ^ { * } } { \partial X } .
$$

Now, regarding $J ^ { * }$ and $\tau _ { E } ^ { * }$ , this paper presents a lemma that τplays a crucial role in the stability and convergence analysis.

Lemma 3: The optimal value function $J ^ { * }$ , which is continuously differentiable of the nominal system of (21), serves as a Lyapunov function if the matrices $P$ and $R$ satisfy $\lambda _ { \operatorname* { m i n } } ( P ) - \lambda _ { \operatorname* { m a x } } \left( R G ^ { - 2 } \right) \geq 0$ . Furthermore, the optimal control λaction $\tau _ { E } ^ { * }$ λensures the convergence of $X$ to the residual set $\begin{array} { r } { \mathcal { B } _ { X } : = \left\{ { \cal X } \in \mathcal { R } ^ { 2 } | | | X | | \leq \ \sqrt { \frac { \lambda _ { \operatorname* { m a x } } \left( R G ^ { - 2 } \right) ( 2 \delta _ { 1 } + \delta _ { 2 } ) \delta _ { 2 } } { \lambda _ { \operatorname* { m i n } } ( Q ) } } \right\} . } \end{array}$

Proof: Notice from (22) that $J ^ { * } \left( X \right) > 0$ for all $X \neq 0$ and $J ^ { * } \left( X \right) = 0$ when $X = 0$ >. This implies that $J ^ { * } \left( X \right)$ is a positively definite function. Taking the time-derivative of $J ^ { * } ( X )$ and using (21), (24), and (25) yields

$$
\begin{array} { r l } { \boldsymbol { j } ^ { * } = \displaystyle \frac { \partial \boldsymbol { J } ^ { * } } { \partial X ^ { T } } \tilde { \boldsymbol { x } } = \displaystyle \frac { \partial \boldsymbol { J } ^ { * } } { \partial X ^ { \top } } \big ( \boldsymbol { r } + G { \boldsymbol { \tau } } _ { E } ^ { * } + \boldsymbol { \Delta } \big ) } \\ { = } & { - \mathbb { \Delta } ^ { \mathrm { T } } \boldsymbol { P } \hat { \boldsymbol { \Delta } } - X ^ { \top } \boldsymbol { Q } X - \boldsymbol { \tau } _ { E } ^ { * T } \boldsymbol { R } { \boldsymbol { \tau } } _ { E } ^ { * } + \displaystyle \frac { \partial \boldsymbol { J } ^ { * } } { \partial X ^ { \top } } \boldsymbol { \Delta } } \\ { = } & { - \mathbb { \Delta } ^ { \mathrm { T } } \boldsymbol { P } \hat { \boldsymbol { \Delta } } - X ^ { \top } \boldsymbol { Q } X - \boldsymbol { \tau } _ { E } ^ { * T } \boldsymbol { R } { \boldsymbol { \tau } } _ { E } ^ { * } - 2 \boldsymbol { \tau } _ { E } ^ { * T } \boldsymbol { R } G ^ { - 1 } \boldsymbol { \Delta } } \\ { \leq - X ^ { \top } \boldsymbol { Q } X - \big [ \lambda _ { \operatorname* { m i n } } ( \boldsymbol { P } ) - \lambda _ { \operatorname* { m a x } } \big ( R G ^ { - 2 } \big ) \big ] \| \mathbb { \boldsymbol { \Delta } } \| ^ { 2 } } \\ & { + \lambda _ { \operatorname* { m a x } } \big ( R G ^ { - 2 } \big ) \big ( \| \boldsymbol { \Delta } \| ^ { 2 } - \| \boldsymbol { \Delta } \| ^ { 2 } \big ) } \\ { \leq - X ^ { \top } \boldsymbol { Q } X - \big [ \lambda _ { \operatorname* { m i n } } ( \boldsymbol { P } ) - \lambda _ { \operatorname* { m a x } } \big ( R G ^ { - 2 } \big ) \big ] \| \mathbb { \boldsymbol { \Delta } } \| ^ { 2 } } \\ &  + \lambda _ { \operatorname* { m a x } } \big ( R G ^ { - 2 } \big ) \big ( 2 \| \boldsymbol { \Delta } \| + \| \boldsymbol { \Delta } - \boldsymbol { \Delta } \| \big ) \| \boldsymbol  \Delta  \end{array}
$$

$$
+ X ^ { \mathrm { T } } Q X + \tau _ { E } ^ { \mathrm { T } } R \tau _ { E } .
$$

With consideration to any admissible control action $\tau _ { E }$ , it is necessary to update $\hat { W } _ { C }$ τto minimize (28). Thus, the Bellman error $\varepsilon _ { C }$ in this paper is chosen as

$$
\begin{array} { r l r } {  { \varepsilon _ { C } = \hat { W } _ { C } ^ { \mathrm { T } } \frac { \partial S _ { C } } { \partial X ^ { \mathrm { T } } } ( F + G \tau _ { E } + \hat { \Delta } ) + \hat { \Delta } ^ { \mathrm { T } } P \hat { \Delta } + X ^ { \mathrm { T } } Q X } } \\ & { } & { + \tau _ { E } ^ { \mathrm { T } } R \tau _ { E } . } \end{array}
$$

To improve the efficiency of online learning and achieve finite-time convergence of the critic NN, this paper introduces a novel target function given by

$$
e _ { T , C } = { \frac { \kappa _ { C , 1 } } { 2 } } \varepsilon _ { C } ^ { 2 } + { \frac { \kappa _ { C , 2 } } { ( \ell _ { C } + 1 ) } } | \varepsilon _ { C } | ^ { \ell _ { C } + 1 } ,
$$

where $\kappa _ { C , 1 } \in \mathcal { R } _ { > 0 } , \ \kappa _ { C , 2 } \in \mathcal { R } _ { > 0 }$ , and $0 < \ell _ { C } < 1$ .

κ , > , κ , > < \` <By using the normalized gradient descent approach [32] and the target function (30), we design the training policy for the critic NN as

$$
\dot { \hat { W } } _ { C } = - \frac { \kappa _ { C , 1 } \varepsilon _ { C } + \kappa _ { C , 2 } \mathrm { s i g } ^ { \ell _ { C } } \left( \varepsilon _ { C } \right) } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } ,
$$

where $\begin{array} { r } { \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } = \frac { \partial S _ { C } } { \partial X _ { \ast } ^ { \mathrm { T } } } \left( F + G \tau _ { E } + \hat { \Delta } \right) } \end{array}$

∂ C ∂ τFor a same admissible control action $\tau _ { E }$ , by using the critic τNN (27), we can rewrite the HJB equation (24) as

$$
\begin{array} { r l } { H \left( X , \tau _ { E } , \frac { \partial J } { \partial X } \right) = } & { W _ { C } ^ { * T } \frac { \partial S _ { C } } { \partial X ^ { \mathrm { T } } } \left( F + G \tau _ { E } + \Delta \right) + \hat { \Delta } ^ { \mathrm { T } } P \hat { \Delta } } \\ & { + X ^ { \mathrm { T } } Q X + \tau _ { E } ^ { \mathrm { T } } R \tau _ { E } + e _ { H J B } , } \end{array}
$$

where $e _ { H J B } ~ = ~ \partial e _ { N , C } / \partial X ^ { \mathrm { T } } \left( F + G \tau _ { E } + \Delta \right) + { \cal W } _ { C } ^ { * T } \partial S _ { C } / \partial X ^ { \mathrm { T } } \tilde { \Delta }$ with $\tilde { \Delta } = \hat { \Delta } - \Delta$ ∂ , /∂ τ ∂ /∂is the reconstruction error resulting from the introduction of the critic NN and the observer.

Let ${ \tilde { W } } _ { C } ~ = ~ { \hat { W } } _ { C } - W _ { C } ^ { * }$ be the critic NN weight error. By coupling (29) with (32), we get

where $\delta _ { 1 } \geq \operatorname* { s u p } _ { t \geq 0 } \sum _ { i = u , r } B _ { \tau _ { \iota , d } } ^ { 2 }$ and $\delta _ { 2 } \geq \operatorname* { s u p } _ { t \geq 0 } \| \hat { \Delta } ( t ) \| .$ .

Thus, if $\lambda _ { \operatorname* { m i n } } ( P ) - \lambda _ { \operatorname* { m a x } } \left( R G ^ { - 2 } \right) \geq 0$ holds, then once $X$ lies λoutside the ball $B _ { X }$ , $j ^ { * } \leq 0$ . This concludes the proof.

Notice from (25) that the key to get the optimal control action $\tau _ { E } ^ { * }$ is solving the HJB equation (24). However, finding a τsolution for the HJB equation is extremely challenging because of its naturally high nonlinearity. To this end, an online actor and critic NNs algorithm is introduced in this paper.

$$
\begin{array} { r } { \varepsilon _ { C } = \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial S _ { C } } { \partial X ^ { \mathrm { T } } } \left( F + G \tau _ { E } + \hat { \Delta } \right) - e _ { H J B } } \\ { = \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } . } \end{array}
$$

1) Critic NN Design: The critic NN is employed to approximate the optimal cost index on a compact subset of $\mathcal { R } ^ { 2 }$ ; that is

$$
\boldsymbol { J } ^ { * } \left( \boldsymbol { X } \right) = \boldsymbol { W } _ { C } ^ { * T } \boldsymbol { S } _ { C } \left( \boldsymbol { X } \right) + \boldsymbol { e } _ { N , C } ,
$$

Given (33), the evolution of $\tilde { W } _ { C }$ satisfies

$$
\begin{array} { r l } { \dot { \tilde { W } } _ { C } = } & { - \displaystyle \frac { \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } \| ^ { 2 } } \times \left[ \kappa _ { C , 1 } \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right) \right. } \\ & { \left. + \kappa _ { C , 2 } \mathbf { s } \mathbf { i g } ^ { \ell _ { C } } \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right) \right] . } \end{array}
$$

2) Actor NN Design: The feedback admissible control action $\tau _ { E }$ is developed by using the actor NN to approximate τit on a compact subset of $\mathcal { R } ^ { 2 }$ ; that is,

$$
\tau _ { E } = W _ { A } ^ { \ast T } S _ { A } \left( X \right) + e _ { N , A } ,
$$

where $\begin{array} { r l r } { W _ { C } ^ { * } } & { { } \in } & { \mathcal { R } ^ { N _ { C } } } \end{array}$ is the optimal weight, $\begin{array} { r l } { S _ { C } } & { { } = } \end{array}$ $\left[ S _ { C , 1 } ( X ) , \bar { S _ { C , 2 } } ( X ) , \ldots , S _ { C , N _ { C } } ( X ) \right] ^ { \mathrm { \scriptscriptstyle T } }$ is the activation function ,vector, $N _ { C }$ , , . . . , ,is the number of neuron, and $e _ { N , C }$ is the critic NN approximation error.

Let $\hat { W } _ { C }$ be the estimate of $W _ { C } ^ { * }$ . It follows from (24) and (27) that the approximate HJB equation is

$$
H \left( X , \tau _ { E } , \frac { \partial J } { \partial X } \right) = \hat { W } _ { C } ^ { \mathrm { T } } \frac { \partial S _ { C } } { \partial X ^ { \mathrm { T } } } \left( F + G \tau _ { E } + \Delta \right) + \hat { \Delta } ^ { \mathrm { T } } P \hat { \Delta }
$$

where $W _ { A } ^ { * } ~ \in ~ \mathcal { R } ^ { N _ { A } \times 2 }$ is the optimal weight, $\begin{array} { r l } { S _ { A } \left( X \right) } & { { } = } \end{array}$ $\left[ S _ { A , 1 } ( X ) , \overleftarrow { S } _ { A , 2 } ( X ) , \ldots , S _ { A , N _ { A } } ( X ) \right] ^ { \mathrm { T } }$ is the basis function vector, $N _ { A }$ , , , , . . . , ,is weight number, and $e _ { N , A }$ is the actor NN approximation error. Define the estimate of $W _ { A } ^ { * }$ as $\hat { W } _ { A }$ ; thus, we obtain

$$
\hat { \tau } _ { E } = \hat { W } _ { A } ^ { \mathrm { T } } S _ { A } \left( X \right) .
$$

Given [34], the signal $\varepsilon _ { A }$ that is to establish the learning εalgorithm of the actor NN is defined as the difference between

the control action executed on the ASV (1) and the control action minimizing (24), formulated by

$$
\varepsilon _ { A } = \hat { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \hat { W } _ { C } .
$$

Similar to (30), the target function for the actor NN is chosen as

$$
e _ { T , A } = \frac { \kappa _ { A , 1 } } { 2 } \varepsilon _ { A } ^ { \mathrm { T } } \varepsilon _ { A } + \frac { \kappa _ { A , 2 } } { ( \ell _ { A } + 1 ) } | \varepsilon _ { A } | ^ { \ell _ { A } + 1 } ,
$$

where $\kappa _ { A , 1 } \in \mathcal { R } _ { > 0 } , \ \kappa _ { A , 2 } \in \mathcal { R } _ { > 0 } .$ , and $0 < \ell _ { A } < 1$

κ , > , κ , > < \` <Thus, the actor NN updating law is design as

$$
\dot { \hat { W } } _ { A } = - S _ { A } \frac { \kappa _ { A , 1 } \varepsilon _ { A } ^ { \mathrm { T } } + \kappa _ { A , 2 } \mathrm { s i g } ^ { \ell _ { A } } \left( \varepsilon _ { A } ^ { \mathrm { T } } \right) } { 1 + \| S _ { A } \| ^ { 2 } } .
$$

It follows from (25), (27), and (35) that

$$
W _ { A } ^ { \ast T } S _ { A } + e _ { N , A } + 0 . 5 R ^ { - 1 } G \left( \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } W _ { C } ^ { \ast } + \frac { \partial e _ { N , C } } { \partial X } \right) = 0 .
$$

Define the actor NN weight error $\tilde { W } _ { A }$ as $\tilde { W } _ { A } = \hat { W } _ { A } - W _ { A } ^ { * }$ By subtracting (40) from (37), we have

$$
\begin{array} { l } { { \displaystyle { \dot { \tilde { W } } _ { A } = - \frac { S _ { A } } { 1 + \| S _ { A } \| ^ { 2 } } } } } \\ { { \displaystyle ~ \times \left[ \kappa _ { A , 1 } \left( { \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \tilde { W } _ { C } + e _ { N , C , A } } \right) \right. } } \\ { { \displaystyle ~ \left. + \kappa _ { A , 2 } \mathrm { s i g } ^ { \ell _ { A } } \left( { \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \tilde { W } _ { C } + e _ { N , C , A } } \right) \right] ^ { \mathrm { T } } , } } \end{array}
$$

where

$$
e _ { N , C , A } = 0 . 5 R ^ { - 1 } G \frac { \partial e _ { N , C } } { \partial X } - e _ { N , A } .
$$

# VI. STABILITY AND PERFORMANCE ANALYSIS

# A. Stability Analysis

Before proceeding with the stability analysis, this subsection presents a commonly used assumption related to the ADP algorithm.

Assumption 2: [27], [29], [30], [31], [32], [33], [34], [38] The NN approximation errors $e _ { N , C }$ and $e _ { N , A }$ and their gradients $\partial e _ { N , C } / X$ and $\partial e _ { N , A } / X$ , ,are bounded. The errors $e _ { H J B }$ and $e _ { N , C , A }$ ∂ , / ∂ , /are bounded and satisfy $| e _ { H J B } | \le \delta _ { 3 }$ and $| e _ { N , C , A } | \le \delta _ { 4 }$ , ,with $\delta _ { 3 }$ and $\delta _ { 4 }$ δ , , δbeing positive constants. The activation function δvectors $S _ { C }$ and $S _ { A }$ and their gradients $\partial S _ { C } / X ^ { \mathrm { T } }$ and $\partial S _ { A } / X ^ { \mathrm { T } }$ are bounded. The optimal NN weights $W _ { C } ^ { * }$ /and $W _ { A } ^ { * }$ ∂ /are bounded.

Theorem 1: Consider the underactuated ASV subject to model uncertainties and environmental disturbances (1). Suppose that Assumptions 1 and 2 hold. If the path parameter $s$ is updated by (6), the reference yaw angle $\psi _ { C }$ is generated by ψ(7), the observer is designed as (12), the control actions $\tau _ { u }$ and $\tau _ { r }$ τare given by (18) and (36), and the learning policies τof the critic-actor NNs are expressed by (31) and (39), then the ASV will track the desired path $\eta _ { D }$ at the desired forward speed $u _ { C }$ in a near-optimal manner.

Proof: It follows from Lemma 3 that $J ^ { * } ( X )$ is a Lyapunov function. In this case, select the Lyapunov function for the dynamic level as

$$
V _ { D } = 0 . 5 X ^ { \mathrm { T } } X + J ^ { * } ( X ) + 0 . 5 \tilde { W } _ { C } ^ { \mathrm { T } } \tilde { W } _ { C } + 0 . 5 t r \left( \tilde { W } _ { A } ^ { \mathrm { T } } \tilde { W } _ { A } \right) .
$$

Notice from (21), (26), 34, and (41) that

$$
\begin{array} { r l } { \sqrt { V _ { D } } \le X ^ { \mathrm { T } } ( F + G \tau _ { E } + \Delta ) - X ^ { \mathrm { T } } Q X - [ A _ { \mathrm { m i n } } ( P ) - \lambda _ { \mathrm { m a x } } } \\ & { ( R G ^ { - 2 } ) ] \| \hat { \boldsymbol { \Lambda } } \| ^ { 2 } - \frac { \widehat { W } _ { C } ^ { \mathrm { T } } \delta \epsilon _ { C } ^ { - } } { 1 + \frac { \lambda _ { \mathrm { m i n } } ( F ) } { \delta W _ { C } } } \Big [ \kappa _ { C , 1 } ( \frac { \delta W _ { C } ^ { \mathrm { T } } } { \delta W _ { C } } \frac { \partial \delta _ { C } ^ { - } } { \partial W _ { C } }  } \\ & { - \epsilon _ { H I B } ) + \kappa _ { C , 2 } \mathrm { s i g } \mathrm { e } ^ { \alpha } ( \widehat { W } _ { C } ^ { \mathrm { T } } \frac { \partial \delta _ { C } ^ { - } } { \partial W _ { C } } - e _ { H I B } ) \Big ] } \\ & { - \mathrm { u r } \{ \frac { \widehat { W } _ { X } ^ { \mathrm { T } } \delta _ { A } } { 1 + \| \boldsymbol { S } _ { A } \| ^ { 2 } } [ \kappa _ { A , 1 } ( \frac { \delta W _ { C } ^ { \mathrm { T } } } { \delta A } S + 0 . 5 R ^ { - 1 } G \frac { \partial \delta _ { C } ^ { \mathrm { T } } } { \partial X } \widehat { W } _ { C }   } \\ & { +   e _ { N , C , \lambda } ) + \kappa _ { A , 2 } \mathrm { s i g } \mathrm { e } ^ { 2 \lambda } ( \widehat { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial \delta _ { C } ^ { \mathrm { T } } } { \partial X } \widehat { W } _ { C }  } \\ &  +   e _ { N , C , \lambda } ) ] ^ { T } \} + \lambda _ { \mathrm { m a x } } ( R G ^ { - 2 } ) ( \end{array}
$$

Similar to [38], we find $\varrho \in \mathcal { R } _ { > 0 }$ exists such that $\| F \| \leq$ $\varrho \vert \vert X \vert \vert$ % >. By using Young’s inequality and adding and subtracting $\begin{array} { r } { \kappa _ { C , 2 } \frac { \underset { e H J B } { \bf \bar { \sigma } } } { 1 + \parallel \frac { \partial \varepsilon _ { C } } { \partial \hat { w } _ { C } } \parallel ^ { 2 } } \mathrm { s i g } ^ { \overline { { \ell _ { c } } } } \left( \tilde { W } _ { C } ^ { \overline { { \mathrm { T } } } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - \overset { \bullet } { e _ { H J B } } \right) } \end{array}$ (44) becomes

$$
\begin{array} { r l r } {  { \dot { V } _ { D } \le - X ^ { \mathrm { T } } \sigma _ { X } X - \sigma _ { \hat { \Delta } } \| \hat { \Delta } \| ^ { 2 } - \widetilde { W } _ { C } ^ { \mathrm { T } } \sigma _ { \bar { W } _ { c } } \widetilde { W } _ { C } - \kappa _ { C , 2 } \frac { e H J B } { 1 + \| \frac { \partial \hat { \kappa } _ { C } } { \partial \bar { W } _ { c } } \| ^ { 2 } } } } \\ & { } & \\ & { } & { \times \mathrm { s i g } ^ { \ell _ { c } } ( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \mathcal { E } _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } ) - \mathrm { t r } \{ \tilde { W } _ { A } ^ { \mathrm { T } } \sigma _ { \bar { W } _ { A } } \tilde { W } _ { A } \} } \\ & { } & \\ & { } & { - \operatorname { t r } [ \kappa _ { A , 2 } \frac { \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } } { 1 + \| S _ { A } \| ^ { 2 } } \mathrm { s i g } ^ { \ell _ { A } } ( \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \tilde { W } _ { C }   } \\ & { } & \\ & { } & {   + \theta _ { N , C , A } ) ^ { \mathrm { T } } ] + \delta _ { 5 } , ~ ( 4 } \end{array}
$$

where $\begin{array} { r c l } { \sigma _ { X } } & { = } & { \lambda _ { \operatorname* { m a x } } ( Q ) \mathrm { ~ - ~ } \varrho \mathrm { ~ - ~ } \lambda _ { \operatorname* { m a x } } ( G ^ { 2 } ) ( 1 \mathrm { ~ + ~ } \| S _ { A } \| ) , } \end{array}$ , $\begin{array} { r l } { \sigma _ { \hat { \Delta } } } & { { } = } \end{array}$ $\lambda _ { \operatorname* { m i n } } ( P ) - \lambda _ { \operatorname* { m a x } } ( R G ^ { - 2 } )$ , $\sigma _ { \tilde { W } _ { c } } = \kappa _ { C , 1 } \partial \varepsilon _ { C } / \partial \hat { W } _ { C } ( \partial \varepsilon _ { C } / \partial \hat { W } _ { C } ) ^ { \mathrm { T } } / ( 1 +$ $| | \partial \varepsilon _ { C } / \partial \hat { W } _ { C } | | ^ { 2 } ) - 0 . 5 \partial \varepsilon _ { C } / \partial \hat { W } _ { C } ( \partial \varepsilon _ { C } / \partial \hat { W } _ { C } ) ^ { \mathrm { T } } / ( 1 + | | \partial \varepsilon _ { C } / \partial \hat { W } _ { C } | | ^ { 2 } ) ^ { 2 } -$ $0 . 1 2 5 \partial S _ { C } / \partial X ^ { \mathrm { T } } G ( R ^ { - 1 } ) ^ { 2 } G \partial S _ { C } ^ { \mathrm { T } } / \partial X$ ∂ /, W˜ A = ( A 1 − $0 . 2 5 ) S _ { A } S _ { 4 } ^ { \mathrm { T } } / ( 1 ~ + ~ \Vert S _ { A } \Vert ^ { 2 } ) ~ - ~ 1 . 2 5 S _ { A } S _ { 4 } ^ { \mathrm { T } } / ( 1 ~ + ~ \Vert S _ { A } \Vert ^ { 2 } ) ^ { 2 } , ~ \delta _ { 5 }$ = $0 . 2 5 \mathrm { t r } \left\{ W _ { A } ^ { \ast T } [ S _ { A } S _ { A } ^ { \mathrm { T } } / ( 1 + \Vert S _ { A } \Vert ^ { 2 } ) + S _ { A } \dot { S } _ { A } ^ { \mathrm { T } } / ( 1 + \Vert S _ { A } \Vert ^ { 2 } ) ^ { 2 } ] \ W _ { A } ^ { \ast } \right\} +$ $\lambda _ { \operatorname* { m a x } } ( R G ^ { - 2 } ) ( 2 \delta _ { 1 } + \delta _ { 2 } ) \delta _ { 2 } + 0 . 5 ( \delta _ { 1 } ^ { 2 } + \delta _ { 3 } ^ { 2 } + \delta _ { 4 } ^ { 2 } )$ , and the fact

$$
\frac { - \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right) } { 1 + \parallel \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } \parallel ^ { 2 } } } \mathrm { s i g } ^ { \ell _ { C } } \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right) < 0
$$

has been used.

Now we analyze the fourth term in (45). If

$$
| \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } | \leq | \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } | + \delta _ { 3 } \leq 1 ,
$$

we have

$$
\begin{array} { l } { - \kappa _ { C , 2 } \displaystyle \frac { e _ { H J B } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } \mathrm { s i g } ^ { \ell _ { C } } \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right) } \\ { \leq \kappa _ { C , 2 } \displaystyle \frac { \delta _ { 3 } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } ; } \end{array}
$$

if

$$
| \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } | > 1 ,
$$

by considering $0 < \ell _ { C } < 1$ , we have

$$
\kappa _ { C , 2 } \frac { e _ { H J B } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } \mathrm { s i g } ^ { \ell _ { C } } \left( \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } - e _ { H J B } \right)
$$

$$
\begin{array} { r l } & { \le \displaystyle \frac { \kappa _ { C , 2 } } { 2 } \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \left( \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \right) ^ { \mathrm { T } } } { \left( 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \| ^ { 2 } \right) ^ { 2 } } \tilde { W } _ { C } + \frac { \kappa _ { C , 2 } } { 2 } \frac { \delta _ { 3 } ^ { 2 } } { \left( 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \| ^ { 2 } \right) ^ { 2 } } } \\ & { + \kappa _ { C , 2 } \frac { \delta _ { 3 } ^ { 2 } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \| ^ { 2 } } . } \end{array}
$$

Thus, (45) satisfies

$$
\begin{array} { r l } { \Dot { V } _ { D } \leq } & { - X ^ { \mathrm { T } } \sigma _ { X } X - \sigma _ { \hat { \Delta } } \| \hat { \boldsymbol { \Delta } } \| ^ { 2 } - \tilde { W } _ { C } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { C } , C } \tilde { W } _ { C } } \\ & { - \operatorname { t r } \left\{ \tilde { W } _ { A } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { A } } \tilde { W } _ { A } \right\} - \operatorname { t r } \left[ \kappa _ { A , 2 } \frac { \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } } { 1 + \| S _ { A } \| ^ { 2 } } \mathrm { s i g } ^ { \ell _ { A } } \right. } \\ & { \times \left. \left( \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \tilde { W } _ { C } + e _ { N , C , A } \right) ^ { \mathrm { T } } \right] + \delta _ { 5 } + \delta _ { C } . } \end{array}
$$

where

$$
\begin{array} { r l } & { \sigma _ { \tilde { W } _ { c } , C } = \sigma _ { \tilde { W } _ { C } } - \sigma _ { C } \frac { \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \left( \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \right) ^ { \mathrm { T } } } { \left( 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { c } } \| ^ { 2 } \right) ^ { 2 } } , } \\ & { \sigma _ { C } = \left\{ \begin{array} { l l } { 0 . 5 , } & { \mathrm { i f ~ } | \tilde { W } _ { C } ^ { \Gamma } \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } - e _ { H J B } | \leq 1 } \\ { 0 . 5 + \frac { K _ { C , 2 } } { 2 } , } & { \mathrm { o t h e r w i s e } , } \end{array} \right. } \end{array}
$$

and

$$
\delta _ { C } = \left\{ \begin{array} { l l } { \kappa _ { C , 2 } \displaystyle \frac { \delta _ { 3 } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } , \mathrm { ~ i f ~ } | \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } + e _ { H J B } | \leq 1 } \\ { \displaystyle \frac { \kappa _ { C , 2 } } { 2 } \frac { \delta _ { 3 } ^ { 2 } } { \left( 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } \right) ^ { 2 } } + \kappa _ { C , 2 } \frac { \delta _ { 3 } ^ { 2 } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \hat { W } _ { C } } \| ^ { 2 } } , \mathrm { ~ o t h e r } } \end{array} \right.
$$

From (51), it can be seen that the Lyapunov function $0 . 5 \tilde { W } _ { C } ^ { \mathrm { T } } \tilde { W } _ { C }$ , together with appropriate control parameters, can .prove the boundedness of $\bar { \hat { W } } _ { C }$ . This, combined with Assumption 2, further indicates that $0 . 5 R ^ { - 1 } G \partial S _ { c } ^ { \mathrm { T } } / \partial X \tilde { W } _ { C } + e _ { N , C , A }$ is a bounded vector. By letting $0 . 5 R ^ { - 1 } G \partial S _ { C } ^ { \bar { \mathrm { T } } } / \partial X \tilde { W } _ { C } + e _ { N , C , A } =$ $e _ { \tilde { W } , C , A }$ . ∂ /∂ , ,and following the same procedure to get (51), we get

$$
\begin{array} { r } { \dot { V } _ { D } \leq \ - { X ^ { \mathrm { T } } } \sigma _ { X } { X } - \sigma _ { \hat { { \Delta } } } \| \hat { { \Delta } } \| ^ { 2 } - \tilde { W } _ { C } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { C } , C } \tilde { W } _ { C } } \\ { - \operatorname { t r } \left\{ \tilde { W } _ { A } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { A } , A } \tilde { W } _ { A } \right\} + \delta _ { 5 } + \delta _ { C } + \delta _ { A } , } \end{array}
$$

where

$$
\begin{array} { r l r } {  { \sigma _ { \tilde { W } _ { A } , A } = \sigma _ { \tilde { W } _ { A } } - \sigma _ { A } \frac { S _ { A } S _ { A } ^ { \mathrm { T } } } { ( 1 + \| S _ { A } \| ^ { 2 } ) ^ { 2 } } , } } \\ & { } & { \ \sigma _ { A } = \{ \begin{array} { l l } { \displaystyle 0 . 5 , \quad \quad \quad \quad \mathrm { i f } \ \| \tilde { W } _ { A , \jmath } ^ { \mathrm { T } } S _ { A } + e _ { \tilde { W } , C , A } \| \leq 1 } \\ { \displaystyle 0 . 5 + \frac { K _ { A , 2 } } { 2 } , \quad \mathrm { o t h e r w i s e } , } \end{array}  } \end{array}
$$

and

$$
\delta _ { A } = \left\{ \begin{array} { l l } { \kappa _ { A , 2 } \displaystyle \frac { \delta _ { 4 } } { 1 + \| S _ { A } \left( S \right) \| ^ { 2 } } , \hfill ~ \mathrm { i f } ~ \| \tilde { W } _ { A , J } ^ { \mathrm { T } } S _ { A } + e _ { \tilde { W } , C , A } \| \leq 1 } \\ { \displaystyle \frac { \kappa _ { A , 2 } } { 2 } \displaystyle \frac { \delta _ { 4 } ^ { 2 } } { \left( 1 + \| S _ { A } \left( S \right) \| ^ { 2 } \right) ^ { 2 } } + \kappa _ { A , 2 } \displaystyle \frac { \delta _ { 4 } ^ { 2 } } { 1 + \| S _ { A } \left( S \right) \| ^ { 2 } } , \hfill } \\ { \quad \quad \quad \quad \quad \quad \quad \quad \quad \mathrm { o t h e r w i s e } . } \end{array} \right.
$$

It can be found from (58) that if the control parameters $P$ , $Q , R , \kappa _ { C , 1 }$ , and $\boldsymbol { \kappa } _ { A , 1 }$ are chosen properly to meet the Lyapunov κ , κ ,stability principle, the ultimate convergence sets of the yaw

angle error $\psi _ { E }$ , the surge velocity error $u _ { E }$ , the yaw angular ψvelocity error $r _ { E }$ , the critic NN weight error $\tilde { W } _ { C }$ , and the actor NN weight error ${ \tilde { W } } _ { A }$ are sufficiently small.

For the whole control framework, consider the following Lyapunov function:

$$
V = V _ { V F } + V _ { D } .
$$

Its time-derivative along (11) and (57) satisfies

$$
\begin{array} { r l } { \dot { V } \le } & { - \kappa _ { A } e _ { A } ^ { 2 } - \frac { 2 B _ { \psi _ { V F } } } { \pi } e _ { C } ^ { 2 } - \kappa _ { B } \psi _ { V F , A , D } ^ { 2 } - X ^ { \mathrm { T } } \sigma _ { X } X } \\ & { - \sigma _ { \hat { \Delta } } \| \hat { \Delta } \| ^ { 2 } - \tilde { W } _ { C } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { C } , C } \tilde { W } _ { C } - \mathrm { t r } \left\{ \tilde { W } _ { A } ^ { \mathrm { T } } \sigma _ { \tilde { W } _ { A } , A } \tilde { W } _ { A } \right\} } \\ & { + \delta _ { 5 } + \delta _ { C } + \delta _ { A } + 0 . 2 8 7 5 \epsilon . } \end{array}
$$

Consequently, the results in (60) establish Theorem 1. This completes the proof.

# B. Performance Analysis

Next, we will demonstrate that the critic NN training policy $\dot { \hat { W } } _ { C }$ and the actor NN training policy ${ \dot { \hat { W } } } _ { A }$ successfully realize the finite-time convergence of $\hat { \tau } _ { E }$ to $\tau _ { E } ^ { * }$ with a small bound.

Let $\tilde { W } _ { C , \iota }$ be the $\imath$ τ-th element of $\tilde { W } _ { C }$ τ. Differentiating $\dot { \tilde { W } } _ { C , \iota }$ with ,respect to $\tilde { W } _ { C , \iota }$ ıby using (34) leads to

$$
\begin{array} { r l r } {  { \frac { \partial \dot { \tilde { W } } _ { C , \iota } } { \partial \tilde { W } _ { C , \iota } } = - \frac { ( \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } ) _ { \iota } ^ { 2 } } { 1 + \| \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } \| ^ { 2 } } } } \\ & { } & { \times ( \kappa _ { C , 1 } + \frac { \kappa _ { C , 2 } } { | \tilde { W } _ { C } ^ { \mathrm { T } } \frac { \partial \varepsilon _ { C } } { \partial \tilde { W } _ { C } } - e _ { H J B } | ^ { 1 - \ell _ { C } } } ) . } \end{array}
$$

According to Theorem 1, it is easily to see that $\partial \varepsilon _ { C } / \partial { \hat { W } } _ { C }$ is a bounded term. This, together with (61), $1 - \ell _ { C } > 0$ /∂, and the fact that $e _ { H J B }$ \` >can be arbitrarily small, further shows

$$
{ \frac { \partial \dot { \tilde { W } } _ { C , i } } { \partial \tilde { W } _ { C , \iota } } }  \infty \ \mathrm { w h e n } \ \tilde { W } _ { C , \iota }  0 .
$$

(62) suggests that the origin $\tilde { W } _ { C } = 0$ acts as an attractor with infinite stability, and the closer $\tilde { W } _ { C }$ to such an attractor, the quicker it converges to $\tilde { W } _ { C } = 0$ . Thus, the time required for a solution starting from the initial condition $\tilde { W } _ { C } ( 0 )$ to reach a small enough residual set around this attractor is finite.

Define $\bar { \tilde { W } } _ { A , \iota , \jmath }$ as the element in the $\imath$ -th row and $J ^ { \cdot }$ -th column ,ıof the matrix ${ \tilde { W } } _ { A }$ ı. For the actor NN, we have

$$
\begin{array} { r l } & { \frac { \partial \hat { W } _ { A , \iota , j } } { \partial \tilde { W } _ { A , \iota , j } } } \\ & { = - \frac { S _ { A , \iota } S _ { A , \iota } } { 1 + \Vert S _ { S } \Vert ^ { 2 } } } \\ & { \quad \times \left( \kappa _ { A , 1 } + \frac { K _ { A , 2 } } { \left( \tilde { W } _ { A } ^ { \mathrm { T } } S _ { A } + 0 . 5 R ^ { - 1 } G \frac { \partial S _ { C } ^ { \mathrm { T } } } { \partial X } \tilde { W } _ { C } + e _ { N , C , A } \right) _ { \iota } } \right) . } \end{array}
$$

Therefore, we can arrive at a conclusion similar to the critic NN, namely, the actor NN weight error $\tilde { W } _ { A }$ decays to an arbitrarily small ball around zero in a finite time.

The above deduction demonstrates that $\hat { W } _ { C }$ and $\hat { W } _ { A }$ converge to their respective optimal weights $W _ { C } ^ { * }$ and $W _ { A } ^ { * }$ with small enough approximation errors in a finite time. Given (25), (27), (35), (36) and (40), it can be concluded from that $\hat { \tau } _ { E }$ approaches to the optimal control action $\tau _ { E } ^ { * }$ with a small τbound in a finite time.

Remark 4: It should be stressed that this work proposes two new target functions (30) and (38) to shorten the training time of ADP for the first time by using the idea of terminal attractors, and consequently, offer a control solution with lower energy consumption when compared to other ADP-based controllers. This is a significant accomplishment as existing learning mechanisms only ensure the ADP-based algorithms are asymptotic convergence (see [27], [29], [30], [31], [32], [33], [34] for reference).

Remark 5: In brief, the control signal $\tau _ { \iota } \ ( \iota = u , r )$ proposed τı ı ,in this study consists of two components: the first is a feedforward control action $\tau _ { \iota , C }$ derived from the nominal dynamics τı,of the ASV (2), the reference yaw angle $\psi _ { C }$ , and the reference surge velocity $u _ { C }$ ψto ensure steady-state performance; the second is an approximately optimal control ${ \boldsymbol \tau _ { E } } = [ \tau _ { r , E } , \tau _ { u , E } ] ^ { \mathrm { T } }$ τ τ , , τ ,generated by the actor network (36). This second component ensures both convergence of tracking errors $u _ { E }$ and $r _ { E }$ and sufficient robustness of the proposed controller in a nearoptimal manner. In simulations and experiments, the actor network requires only seven nodes. The available hardware is fully capable of meeting the computational requirements of the proposed control algorithm.

Remark ${ \it 6 . }$ : This paper identifies several finite-time convergent signals critical to system performance, including the observer’s estimation error $\tilde { \tau } \iota , d$ , the critic network’s weight estimation error $\tilde { W } _ { C }$ τı,, and the actor network’s weight estimation error $\tilde { W } _ { A }$ . Their primary roles are to ensure that the disturbance/uncertainty reconstruction and compensation mechanism achieves high real-time performance and accuracy, and to guarantee that the feedback control signal converges rapidly to its approximate optimal value. Other signals, such as the along-track error $e _ { A }$ , the cross-track error $e _ { C }$ , the mismatch angle $\psi _ { V F , A , D }$ , and the tracking errors $\psi _ { E }$ and $r _ { E }$ , exhibit asymptotic convergence. In this context, the overall closedloop system can be regarded as possessing asymptotic stability.

Remark 7: As noted in [39], a key challenge in achieving perfect path-following control at high speeds is the unknown, time-varying, and nonlinear dynamics of ASVs. From (12), the observer proposed in this paper can estimate the uncertainty $\tau _ { \iota , d }$ within a finite time, without relying on prior assumptions τı,such as boundedness or bounded variation rates. This ensures the strong adaptability of the observer (12), especially in high-speed scenarios. As pointed out in the Introduction, ASVs are underactuated and have limited maneuverability. At high speeds (i.e., large $U$ ), the VF guidance logic (6) and (7) indicates that the sharp turn can result in a significant reference yaw rate $r _ { C }$ , potentially causing the actuator saturation problem. Therefore, anti-saturation techniques should be incorporated into the ADP design process when applying the path-following algorithm in high-speed scenarios. Now, extensive research has been done on ADP algorithms with antisaturation capabilities (see [40] for reference). Consequently the proposed ADP algorithm, which emphasizes finite-time convergence, can be extended to address anti-saturation scenarios in a quite straightforward manner.

TABLE I MODEL PARAMETERS   

<table><tr><td>mu(kg)</td><td>mu(kg)</td><td>mr(kg)</td><td>du(kg/s)</td><td>du(kg/s)</td><td>dr(kg/s)</td></tr><tr><td>19</td><td>35.2</td><td>4.2</td><td>4</td><td>1</td><td>10</td></tr></table>

TABLE II CONTROL PARAMETERS FOR SIMULATIONS   

<table><tr><td>Controller</td><td>Control parameters</td></tr><tr><td>Controller 1</td><td>VF =4/π; KVF = 1.5; KA = 2; κB = 5; K,O,1 = 1.5; KO,2= 2.5; l,O= 0.5; Ks= 0.5; P= 20Z2×2;Q=20I²×2；R=2I²×2； KC,1=15;κC,2= 2; lc= 0.5; KA,1=20;KA,2=2;lA=0.5;𝑙= u,r.</td></tr><tr><td>Controller 2</td><td>k1=10;k2=5;k3=1;k4=5;q1=√5; q2 =√5;q3=√5;l1=1; l2=1; l3 =1; Kz,O,1 =1.5;K,O,2= 2.5;l,O =0.5; =10;2=u,r.</td></tr></table>

![](images/666e50b39613aae615ab4ec8f6175e3145a8377b79a46396b39eedff44237d1f.jpg)  
Fig. 2. Path-following results.

# VII. SIMULATION AND EXPERIMENT

# A. Simulation on an ASV

This subsection conducts a computer simulation to validate the theoretical results, using an underactuated ASV with parameters provided in Table I. The simulation study is conducted in MATLAB/Simulation on a computer configured with an Intel i7-10700H processor, a 32GB memory chip, and a $2 \mathrm { ~ T B }$ solid-state drive.

In this simulation, 1) the modeling inaccuracies cover $15 \%$ of the real ASV’s dynamics; 2) the environmental disturbances are set to be $[ 1 . 3 + 2 \sin ( 0 . 0 2 t ) + 1 . 5 \sin ( 0 . 1 t )$ , $- 0 . 9 + 2$ sin $\left( 0 . 0 2 t - \pi / 6 \right) + 1 . 5 \sin \left( 0 . 3 t \right) , - \sin \left( 0 . 0 9 t + \pi / 3 \right) -$ $4 \sin { ( 0 . 0 1 t ) } ] ^ { \mathrm { T } }$ . π/ . . , .; 3) the initial states are chosen as $\eta ( 0 ) \ =$ $[ 2 5 m , 0 ] ^ { \mathrm { T } }$ , $\psi ( 0 ) = \pi / 5$ , $u ( 0 ) = 0 . 2 m / s$ , $\nu ( 0 ) = 0 . 1 m / s$ , and $r ( 0 ) = 0 r a d / s$ π/ . / . /; and 4) the reference path and surge velocity /are chosen as $\eta _ { D } = [ 1 5 \sin ( 0 . 2 s ) + 1 . 5 s , s ] ^ { \mathrm { T } }$ and $U _ { D } = 2 . 5 m / s$ .

η . . , . /This study employs the standard LOS guidance [27] and the well-known asymptotic convergence learning mechanism for the critic-actor NNs [27] to form a path-following controller (markedA as Controller 2) to compare its performance ˆ with the path-following controller (marked as Controller 1) suggested in Theorem 1 to provide a more convincing demonstration of advantages of this work. For a fair comparison, this work strives to fine-tune the control parameters (see Table II for details) for both controllers to achieve satisfactory path-following performance.

![](images/0bcfd4977eeb20ae5bfaa43eaf276cb89278b46cde542e51a5be14789312b1b0.jpg)  
Fig. 3. Position errors.

![](images/adc124d4c3880bc505bebcf98139890caeb3a2e4ec33e3cc73c886f5890ad824.jpg)  
Fig. 4. $\tau _ { \iota , d }$ and its observation $( \iota = u , \nu )$ .

![](images/744c77f1ff3d1b5ca7cd47602782a797a75ef894c118d1a2ecc9fa2c9463a0a6.jpg)  
Fig. 5. The performance of learning mechanisms in this paper (taking $\hat { W } _ { C }$ for example).

![](images/c2b21dcba79e5278a15b1968212ac56688578c496b788dda4eedb2761fb47882.jpg)  
Fig. 6. The performance of learning mechanisms in [27] (taking $\hat { W } _ { C }$ for example).

The activation function is selected as $[ S ^ { 2 } , S u _ { E } , u _ { E } ^ { 2 }$ $S , S u _ { E } ^ { 2 } , u _ { E } , S ^ { 2 } u _ { E } ] ^ { \mathrm { T } }$ ,, the initial weights are set to be zero.

, , ,Figures $2 { \sim } 7$ present the simulation results. As depicted in Figures 2 and 3, the VF guidance module, governed by (6) and (7), performs effectively for navigating along curved paths. Figures 2 and 3 further show that, while the standard LOS guidance law ensures convergence of the ASV to the reference path, the trajectory produced by the VF guidance module is much smoother than that obtained with the standard LOS method. In particular, Figure 2 indicates that the standard LOS law causes a sharp turning, with the corresponding curvature of approximately 0.353, thus highlighting the VF module’s advantage in enhancing trajectory smoothness. Figure 4 demonstrates that the observer defined in (12) can accurately estimate uncertainties and disturbances within a finite time, without exhibiting any peaking phenomena. Table III compares the error indicators of Controller 1 and Controller 2, showing them to be nearly identical. However, Controller 1 achieves a significantly lower control cost, which can be attributed to its fast-learning mechanisms, as outlined in (31) and (39). This efficiency advantage is visually supported by the results presented in Figures 5∼7.

![](images/b786d6770e8ae6b5f090a9c3baef677f840072182fbef59dd2cb3c154ce650a7.jpg)  
Fig. 7. Control signals.

![](images/73edfb881d6310dc3cc5e3103635d3e4aca4d3800791fcacbf86a65f410d445c.jpg)  
Fig. 8. Circular path-following results with different VF , $\kappa _ { A }$ , and $\kappa _ { B }$

![](images/252f5083ea4696642da0c4a968e513372513e5dcbee21d38067304321a563e81.jpg)  
Fig. 9. A snapshot taken in the experiment.

![](images/254b1c318d8aa0469bf64a437ce59b5902c74a1ec234cc1c137283937ff63b6d.jpg)  
Fig. 10. Path-following results in the experiment.

# East

![](images/2de5d74627ad94a45e7cc859a1fcf1529c0525641ed9f0ec119f488c1b1adaa9.jpg)  
Fig. 11. Surge, sway, and yaw velocities in the experiment.

TABLE III PERFORMANCE INDEX COMPARISONS   

<table><tr><td>Controller</td><td>Indices</td></tr><tr><td>Jo TF Controller 1 1 J TF TF</td><td>|xE (t)|dt=110.94; TF lye (t) |dt =19.26; 0 |Tu (t)|dt = 9.46; TF TF |Tr (t) |dt = 16.12. J0</td></tr><tr><td>Controller 2 1 TFJO</td><td>lxE (t) |dt = 101.85; TF lye (t)|dt = 22.74; Jo TF J0 TF |Tu (t)|dt =14.31; TF 1 |Tr (t) |dt = 28.42. Jo</td></tr></table>

To test the performance of the VF guidance module (6) and (7) on different paths, we further conduct a circular pathfollowing simulation. We also study the effect of guidance parameters by increasing $\kappa _ { V F } , ~ \kappa _ { A }$ , and $\displaystyle { \cal K } _ { B }$ . The circular path is $[ 5 0 \sin ( s / 5 0 ) , - 5 0 \cos ( s / 5 0 ) ] ^ { \mathrm { T } }$ κand the initial position is $\boldsymbol { \eta } ( 0 ) = [ 0 , - 4 0 ] ^ { \mathrm { T } }$ /, while keeping other parameters and simulaη ,tion conditions fixed. Figure 8 presents the simulation results. It can be observed that the VF guidance module also achieves satisfactory performance in the simple circular path scenario. Moreover, as the parameters above gradually increase, the convergence speed of the ASV toward the reference path is significantly improved.

# B. Experiment on an ASV

This work employs a small rigid ASV, designed and constructed by the School of Mechatronic Engineering and

Automation at Shanghai University, as the experimental platform. It includes six parts as follows.

1) Single hull: Material is carbon fiber, and length, width, and height are $1 . 2 5 \ m , \ 0 . 6 \ m$ , and $0 . 3 6 ~ m$ , respectively. . . .2) Propeller: The ASV has two propellers. Each propeller has an optical encoder and provides a $- ( 7 \pm 0 . 5 ) \sim + ( 8 \pm 0 . 5 ) \ k g f$ propulsion force. Its safe . .working voltage, peak working current, output power, and speed are $1 1 . 1 \sim 2 0 V , 2 5 A , 3 5 0 \pm 2 5 W$ , and $3 0 0 \sim 3 8 0 0 ~ R P M$ ., respectively. Input voltage and rated current of its speed regulator are $7 \sim 2 6 ~ V$ and $3 0 \ A$ , respectively.a standard Intel i7 processor $( 2 . 6 ~ \mathrm { G H z } )$   
3) Navigation and control unit: A Holybro Pixhawk4 autopilot housing a $2 1 6 ~ \mathrm { M H z }$ ARM Cortex processor servers as the control unit. An inertial measurement unit and a global positioning system receiver make up the navigation unit.   
4) Communication unit: This ASV uses a radio modem to transfer data wirelessly.   
5) Battery: A Lithium-Polymer battery with $2 4 \mathrm { ~ \ } V$ and $1 6 0 0 0 \ m A H$ .   
6) Ground station: The ground station changes control modes, configures parameters, and collects and saves real-time data.

The ASV’s parameters are: $m _ { u } = 0 . 4$ , $m _ { \nu } = 2 . 0$ , $m _ { r } = 0 . 2 7$ , $d _ { u } = 0 . 5 2$ , $d _ { \nu } = 7 2$ , $d _ { r } = 1 . 0 8$ .

. .The experimental test was performed at Shanghai University’s outdoor lake, in mid-May 2024. Although the weather conditions on the day of the experiment were relatively calm, the wind nonetheless generated noticeable wave disturbances. Figure 9 gives a snapshot taken in the test. The reference path and surge velocity are $\eta _ { D } ~ = ~ [ 1 0 \sin ( 0 . 1 s ) + $ $s , s ] ^ { \mathrm { T } }$ and $U _ { D } ~ = ~ 2 m / s$ η, and the initial are chosen $\eta ( 0 ) ~ =$ $[ - 5 m , - 5 m ] ^ { \mathrm { T } }$ , $\psi ( 0 ) = 0 r a d$ , $u ( 0 ) = 0 m / s$ , $\nu ( 0 ) = 0 m / s$ , and $r ( 0 ) = 0 r a d / s$ .

/During the experiment, the host computer based on the NVIDIA Jetson AGX Orin hardware maintained an average

CPU utilization of approximately $20 \%$ . Figures 10 and 11 provide the experimental results. Figure 10 indicates the ASV’s ability to follow a curved path with reasonable errors in a real-world scenario with natural environmental disturbances and system uncertainties. Figure 11 plots the time history of surge, sway, and yaw velocities. Clearly, the ASV continues to move forward steadily, with the surge velocity staying close to its target value and the sway velocity and the yaw angular rate keeping within a reasonable range. Thus, the practical application demonstrates the effectiveness of this paper’s theoretical findings.

# VIII. CONCLUSION

This paper has proposed a novel near-optimal pathfollowing control strategy for uncertain ASVs. A continuously differentiable VF guidance law was designed to expand the applicability of VF-based techniques to general curved paths. To enhance control robustness and reduce conservatism, an FTUO without peaking and chattering phenomena was built. Furthermore, a fast training policy was developed for the ADP algorithm to save energy as much as possible. Future research will aim to extend this framework to cooperation control of multi-ASV systems. In contrast to single-vessel scenarios, multi-ASV cooperation involves managing multiple coupled dynamic issues, including collision avoidance, communication constraints, and network-induced delays. To address these challenges, the barrier function will be incorporated into both the VF guidance module and the cost function to ensure a safe and coordinated motion. The Lyapunov–Krasovskii function will also be integrated into the ADP algorithm to improve robustness and stability under time-delay conditions. These enhancements are expected to advance the applicability of the proposed method to real-world multi-ASV missions.

# REFERENCES

[1] Z. Peng, Y. Jiang, and J. Wang, “Event-triggered dynamic surface control of an underactuated autonomous surface vehicle for target enclosing,” IEEE Trans. Ind. Electron., vol. 68, no. 4, pp. 3402–3412, Apr. 2021.   
[2] J. Villa, J. Aaltonen, and K. T. Koskinen, “Path-following with LiDAR-based obstacle avoidance of an unmanned surface vehicle in harbor conditions,” IEEE/ASME Trans. Mechatronics, vol. 25, no. 4, pp. 1812–1820, Aug. 2020.   
[3] J. Mcmahon and E. Plaku, “Autonomous data collection with dynamic goals and communication constraints for marine vehicles,” IEEE Trans. Autom. Sci. Eng., vol. 20, no. 3, pp. 1607–1620, Jul. 2023.   
[4] J.-H. Li, P.-M. Lee, B.-H. Jun, and Y.-K. Lim, “Point-to-point navigation of underactuated ships,” Automatica, vol. 44, no. 12, pp. 3201–3205, Dec. 2008.   
[5] J.-X. Zhang and G.-H. Yang, “Fault-tolerant leader-follower formation control of marine surface vessels with unknown dynamics and actuator faults,” Int. J. Robust Nonlinear Control, vol. 28, no. 14, pp. 4188–4208, Sep. 2018.   
[6] J.-X. Zhang and G.-H. Yang, “Fault-tolerant fixed-time trajectory tracking control of autonomous surface vessels with specified accuracy,” IEEE Trans. Ind. Electron., vol. 67, no. 6, pp. 4889–4899, Jun. 2020.   
[7] S. Song, Z. Liu, S. Yuan, and Z. Wang, “Cascaded extended state observers-based fixed-time line-of-sight path following control for unmanned surface vessels with disturbances and saturation,” IEEE Trans. Veh. Technol., vol. 73, no. 6, pp. 7733–7747, Jun. 2024.   
[8] Y. Yu, C. Guo, and T. Li, “Finite-time LOS path following of unmanned surface vessels with time-varying sideslip angles and input saturation,” IEEE/ASME Trans. Mechatronics, vol. 27, no. 1, pp. 463–474, Feb. 2022.   
[9] H. Xu and C. G. Soares, “Review of path-following control systems for maritime autonomous surface ships,” J. Mar. Sci. Appl., vol. 22, no. 2, pp. 153–171, Mar. 2023.   
[10] Y. Yu, C. Guo, and H. Yu, “Finite-time PLOS-based integral slidingmode adaptive neural path following for unmanned surface vessels with unknown dynamics and disturbances,” IEEE Trans. Autom. Sci. Eng., vol. 16, no. 4, pp. 1500–1511, Oct. 2019.   
[11] G. Zhang, C. Zhang, X. Zhang, and Y. Deng, “ESO-based path following control for underactuated vehicles with the safety prediction obstacle avoidance mechanism,” Ocean Eng., vol. 188, Sep. 2019, Art. no. 106259.   
[12] G. Zhang and X. Zhang, “Concise robust adaptive path-following control of underactuated ships using DSC and MLP,” IEEE J. Ocean. Eng., vol. 39, no. 4, pp. 685–694, Oct. 2014.   
[13] J. Guo, J. Wang, and Y. Bo, “An observer-based adaptive neural network finite-time tracking control for autonomous underwater vehicles via command filters,” Drones, vol. 7, no. 10, p. 604, Sep. 2023.   
[14] W. Yao, H. G. de Marina, B. Lin, and M. Cao, “Singularity-free guiding vector field for robot navigation,” IEEE Trans. Robot., vol. 37, no. 4, pp. 1206–1221, Aug. 2021.   
[15] N. Gu, D. Wang, Z. Peng, J. Wang, and Q.-L. Han, “Advances in lineof-sight guidance for path following of autonomous marine vehicles: An overview,” IEEE Trans. Syst., Man, Cybern., Syst., vol. 53, no. 1, pp. 12–28, Jan. 2023.   
[16] H. M. Schmidt-Didlaukies, E. A. Basso, and K. Y. Pettersen, “Inputto-state stable integral line-of-sight guidance for curved paths with antiwindup guarantees,” IEEE Control Syst. Lett., vol. 8, pp. 730–735, 2024.   
[17] T. I. Fossen, K. Y. Pettersen, and R. Galeazzi, “Line-of-sight path following for Dubins paths with adaptive sideslip compensation of drift forces,” IEEE Trans. Control Syst. Technol., vol. 23, no. 2, pp. 820–827, Mar. 2015.   
[18] L. Liu, D. Wang, and Z. Peng, “ESO-based line-of-sight guidance law for path following of underactuated marine surface vehicles with exact sideslip compensation,” IEEE J. Ocean. Eng., vol. 42, no. 2, pp. 477–487, Apr. 2017.   
[19] P. B. Sujit, S. Saripalli, and J. B. Sousa, “Unmanned aerial vehicle path following: A survey and analysis of algorithms for fixed-wing unmanned aerial vehicless,” IEEE Control Syst. Mag., vol. 34, no. 1, pp. 42–59, Feb. 2014.   
[20] S. Lim and H. Bang, “Guidance laws for target localization using vector field approach,” IEEE Trans. Aerosp. Electron. Syst., vol. 50, no. 3, pp. 1991–2003, Jul. 2014.   
[21] H. Xu, T. I. Fossen, and C. G. Soares, “Uniformly semiglobally exponential stability of vector field guidance law and autopilot for pathfollowing,” Eur. J. Control, vol. 53, pp. 88–97, May 2020.   
[22] H. Xu, M. A. Hinostroza, and C. Guedes Soares, “Modified vector field path-following control system for an underactuated autonomous surface ship model in the presence of static obstacles,” J. Mar. Sci. Eng., vol. 9, no. 6, p. 652, Jun. 2021.   
[23] C. Huang, H. Xu, P. Batista, X. Zhang, and C. G. Soares, “Fixed-time leader-follower formation control of underactuated unmanned surface vehicles with unknown dynamics and ocean disturbances,” Eur. J. Control, vol. 70, Mar. 2023, Art. no. 100784.   
[24] Z. Yin, J. Luo, and C. Wei, “Robust prescribed performance control for Euler–Lagrange systems with practically finite-time stability,” Eur. J. Control, vol. 52, pp. 1–10, Mar. 2020.   
[25] J. Zhang, S. Yu, D. Wu, and Y. Yan, “Nonsingular fixed-time terminal sliding mode trajectory tracking control for marine surface vessels with anti-disturbances,” Ocean Eng., vol. 217, Dec. 2020, Art. no. 108158.   
[26] Y. Xiu, D. Li, H. Deng, S. Jiang, and E. Q. Wu, “Path-following based on fuzzy line-of-sight guidance for a bionic snake robot with unknowns,” IEEE/ASME Trans. Mechatronics, vol. 28, no. 6, pp. 3167–3179, Dec. 2023.   
[27] W. Zhou, J. Fu, H. Yan, X. Du, Y. Wang, and H. Zhou, “Eventtriggered approximate optimal path-following control for unmanned surface vehicles with state constraints,” IEEE Trans. Neural Netw. Learn. Syst., vol. 34, no. 1, pp. 104–118, Jan. 2023.   
[28] R. Ma, Y. Wang, S. Wang, L. Cheng, R. Wang, and M. Tan, “Sampleobserved soft actor-critic learning for path following of a biomimetic underwater vehicle,” IEEE Trans. Autom. Sci. Eng., vol. 21, no. 3, pp. 2574–2583, Jul. 2024.   
[29] J. Lock and T. McKelvey, “Undiscounted control policy generation for continuous-valued optimal control by approximate dynamic programming,” Int. J. Control, vol. 95, no. 10, pp. 2854–2864, Oct. 2022.   
[30] Q. Liu, T. Li, Q. Shan, R. Yu, and X. Gao, “Virtual guide automatic berthing control of marine ships based on heuristic dynamic programming iteration method,” Neurocomputing, vol. 437, pp. 289–299, May 2021.   
[31] L. Kong, S. Zhang, and X. Yu, “Approximate optimal control for an uncertain robot based on adaptive dynamic programming,” Neurocomputing, vol. 423, pp. 308–317, Jan. 2021.   
[32] L. Dou, X. Su, X. Zhao, Q. Zong, and L. He, “Robust tracking control of quadrotor via on-policy adaptive dynamic programming,” Int. J. Robust Nonlinear Control, vol. 31, no. 7, pp. 2509–2525, May 2021.   
[33] H. Dong, X. Zhao, and B. Luo, “Optimal tracking control for uncertain nonlinear systems with prescribed performance via critic-only ADP,” IEEE Trans. Syst., Man, Cybern., Syst., vol. 52, no. 1, pp. 561–573, Jan. 2022.   
[34] G. Che and Z. Yu, “Neural-network estimators based fault-tolerant tracking control for AUV via ADP with rudders faults and ocean current disturbance,” Neurocomputing, vol. 411, pp. 442–454, Oct. 2020.   
[35] T. Chen, M. Zhu, and Z. Zheng, “Adaptive path following control of a stratospheric airship with full-state constraint and actuator saturation,” Aerosp. Sci. Technol., vol. 95, Dec. 2019, Art. no. 105457.   
[36] X. Wang, S. Roy, S. Far\`ı, and S. Baldi, “Adaptive vector field guidance without a priori knowledge of course dynamics and wind,” IEEE/ASME Trans. Mechatronics, vol. 27, no. 6, pp. 4597–4607, Dec. 2022.   
[37] Y. Xiu et al., “Finite-time sideslip differentiator-based LOS guidance for robust path following of snake robots,” IEEE/CAA J. Autom. Sinica, vol. 10, no. 1, pp. 239–253, Jan. 2023.   
[38] K. Sun, Y. Li, and S. Tong, “Fuzzy adaptive output feedback optimal control design for strict-feedback nonlinear systems,” IEEE Trans. Syst., Man, Cybern., Syst., vol. 47, no. 1, pp. 33–44, Jan. 2017.   
[39] J. Liu et al., “Reinforcement learning-based high-speed path following control for autonomous vehicles,” IEEE Trans. Veh. Technol., vol. 73, no. 6, pp. 7603–7615, Jun. 2024.   
[40] P. Liu, H. Zhang, Z. Ming, S. Wang, and R. K. Agarwal, “Dynamic event-triggered safe control for nonlinear game systems with asymmetric input saturation,” IEEE Trans. Cybern., vol. 54, no. 9, pp. 5115–5126, Sep. 2024.

Hai Wang (Senior Member, IEEE) received the Ph.D. degree in electrical and electronic engineering from the Swinburne University of Technology (SUT), Hawthorn, VIC, Australia, in 2013. From 2014 to 2015, he was a Post-Doctoral Research Fellow with the Faculty of Sciences, Engineering and Technology, SUT. From 2015 to 2019, he was with the School of Electrical and Automation Engineering, Hefei University of Technology, Hefei, China, where he was a Full Professor (Huangshan Young Scholar) and the Deputy Discipline Head of

![](images/823c7ba1b9771ba1e1a160fa3e92a685568cfcfa70847d521203e9d15ff8299d.jpg)

Automation. He is currently an Associate Professor of Electrical Engineering and the Director of the Smart Robotics Systems Laboratory, Murdoch University, Perth, Australia. His research interests include sliding mode control and observer, adaptive control, robotics and mechatronics, autonomous systems and vehicles, Industry 4.0, and artificial intelligence. He was a recipient of the 2023 Murdoch University Vice Chancellor’s Excellence Award in Research. In 2024, he was the Chair of the IEEE Industrial Electronics Society Western Australia Chapter. He is an Associate Editor of IEEE TRANSACTIONS ON EMERGING TOPICS IN COMPUTING and Computers and Electrical Engineering.

![](images/b3f3e4ab3ae66fe5bc2178574b429c3ed26daa3eb5e395ffe06abb2451f50cd9.jpg)

Xudong Zhao (Senior Member, IEEE) received the B.S. degree in automation from Harbin Institute of Technology, Harbin, China, in 2005, and the Ph.D. degree in control science and engineering from the Space Control and Inertial Technology Center, Harbin Institute of Technology, in 2010. Since 2015, he has been with Dalian University of Technology, Dalian, China, where he is currently a Professor. His research interests include hybrid systems, positive systems, multiagent systems, and control of aeroengines. He was a recipient of the

Web of Science Highly Cited Researcher in engineering from 2017 to 2020. He is currently an Associate Editor of IEEE TRANSACTIONS ON SYSTEMS, MAN, AND CYBERNETICS: SYSTEMS, Nonlinear Analysis: Hybrid Systems, Neurocomputing, Acta Automatica Sinica, and Journal of Aeronautics, Astronautics and Aviation.

Yang Wu received the B.Eng. and M.Eng. degrees from Beihang University, Beijing, China, in 2012 and 2018, respectively, and the Ph.D. degree from Shanghai Jiao Tong University, Shanghai, China. He is currently working with the Qilu University of Technology (Shandong Academy of Sciences), Jinan, China. His research interests include sliding mode control, observer, optimal control, and autonomous systems.

![](images/ffa878322a2c2a2d58a054665d047a68519dae63c505291c8522e0d202b3118a.jpg)

Yueying Wang (Senior Member, IEEE) received the B.S. degree in mechanical engineering and automation from Beijing Institute of Technology, Beijing, China, in 2006, and the M.S. degree in navigation, guidance, and control, and the Ph.D. degree in control science and engineering from Shanghai Jiao Tong University, Shanghai, China, in 2010 and 2015, respectively. He is currently a Professor with the School of Computer Science and Technology, Tongji University, Shanghai. His research interests include intelligent perception, control, and decision making of complex dynamic systems, and unmanned surface vehicles. He is an Associate Editor of IEEE TRANSACTIONS ON CYBERNETICS and IEEE TRANSACTIONS ON NEURAL NETWORKS AND LEARNING SYSTEMS.

![](images/d2befdb1f3053fbf369dcd25923d6ada072110e46d7d2af2f118b17136ff63d5.jpg)
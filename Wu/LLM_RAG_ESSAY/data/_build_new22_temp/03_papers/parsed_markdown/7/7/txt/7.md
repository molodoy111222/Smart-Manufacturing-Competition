# Learning-based gain-scheduling of trajectory tracking controllers for agricultural mobile manipulators under off-road conditions

Katherine Aro1, Octavio Zepeda1, Oswaldo Menendez1 Alvaro Pradol

Abstract-Currently,mobile robotic applications in the agricultural field are being called for safety and accurate handling of farm crops.During the crop yield,manoeuvring tasks on changing and heterogeneous terrain surfaces lead autonomous vehicles to loose motion precision due to slipping or sliding phenomena,thus requiring an adaptable motion strategy to overcome a deteriorated control performance.In this scenario, this work proposes a gain-scheduling technique based on three non-supervised learning algorithms. In particular, clustering and self-tuning strategies are combined to obtain the best control parameters of trajectory tracking controllers.The proposed approaches are real-time implemented on two motion controllers and tested on an omnidirectional holonomic mobile manipulator-KUKA youBot.Results from trials with different reference trajectories and navigation terrains showed that the control performance could be enhanced,reaching around a $3 0 . 1 \%$ of tracking error reduction and $5 4 . 6 \%$ of total cost when using the_proposed clustering_approaches.The latter may impact on the energy resources of the mobile manipulator throughout harvesting tasks.

# I.INTRODUCTION

The agricultural activity comprises cyclical tasks in which machine operators can take advantage of the work repetitiveness. In practice, the machine operator tunes control parameters by means of heuristics each time performance deteriorates,and the controller is regularly calibrated due to constantly changing conditions (as the navigation terrain) [1].However, few or nothing of knowledge extracted from reiterative and past information is considered within a tuning stage.Furthermore,the manual tuning of control parameters represents cumbersome work and a time-consuming task for the operator during the navigation and farm handling.Hence, it is required a gain-scheduling approach to automatically adjust motion controllers based on recurrent information.

Applications of mobile manipulators have been effective in precision agriculture tasks throughout the production chain, including product management and logistics (e.g., soil preparation, seeding,crop sensing,product picking,and transportation） [2]-[5]. However, autonomous motion capabilities，adaptability,and robustness against real scenarios of the agricultural environment represent a challenge yet to

This work was supported and funded by ANID under Fondecyt iniciacin en investigacion 2023 grant 11230962.This research was also supported by the Departamento de Ingenieria de Sistemas y Computacion with the Universidad Catolica del Norte under project 202203010029 -VRIDT-UCN. It was also supported by Anillo de Investigacion en Ciencia y Tecnologia -ACT210052,and Fondef IDEA I+D 2021 Cod.ID21|10181.

be faced.For instance,a large variety of motion controllers based on classical and non-conventional approaches with adaptable capabilities have been proposed [6]-[1O]. In [11], a PID controller with a sliding surface was made adaptive to disturbances while following paths.A self-tuning based fuzzy controller was also developed in [12] to coordinately control the mobile base and end-effector of a manipulator against terrain disturbances. In [13], it was proposed a fixed-parameter controller based on Linear Algebra for trajectory tracking of mobile robots. Although promising achievements have been reported in the aforementioned works,it has not taken advantage of the existing control structure and motion information provided during the navigation.

The main goal of this work is to automatically find the best set of control gains that self-tune trajectory tracking controllers in mobile manipulators.To do so,it is proposed gain-scheduling approaches based on machine learning techniques under unsupervised learning [14]. Control gains from past trials are captured to then build a learning model, which is featured as a function of minimal cost criteria using the Monte Carlo approach [15]. Minimum-cost control gains are clustered to find similarities and select the most representative control parameters based on cluster centroids. The gain-scheduling approach is formulated from three probabilistic perspectives, including Density-based Spatial Clustering of Applications with Noise (DBSCAN),Mobile-Window Clustering (MWC),and Gaussian Mixture Model (GMM). The first clustering approach assumes that the control gains for training follow a Gaussian distribution. The second approach considers a mobile window shifting around training gains in direction of the highest point density, whereas the third approach considers core gains samples of high density to expand clusters from themselves.The gains-scheduling approaches were tested on a pair of motion controllers selected from the scientific literature(i.e.，PID [9] and algebra-based [13]); however,others could be used instead. The test controllers were implemented on a mobile manipulator KUKA youbot under a simulation environment elaborated in CoppeliaSim V-REP [15]. Beyond numerical results in terms of transient and steady-state response, control performance was assessed using metrics associated with the cumulative tracking error, control input effort, and total cost [15],[16]. In addition, the proposed strategy was evaluated considering prescribed $\infty$ - and S-shaped trajectories on uneven terrain, similar to those found in agricultural scenarios.

The remainder of this paper is structured as follows. Section II presents the mobile manipulator and selected controllers. Section III briefly describes the gain learning model.

![](images/1d5392414d85e0d5b8ca48d8a7ebe1bc8e5d848248132ba22dfd62439790dbbe.jpg)  
Fig.1: Mobile robotic arm used to perform the experimental tests (KUKA youbot).

The clustering algorithms to automatically tune motion controllers are detailed in Section IV.Section V describes the simulation setup and results.Finally, conclusions drawn from this work are presented in Section VI.

# II.SYSTEM OVERVIEW

The mobile manipulator used in this work comprises a 5- DOF mechanical arm attached to a mobile base,which is intended here to handle agricultural tasks.The mobile base structure adopts an omnidirectional configuration,whereas the robotic arm is assembled by 5 links to enable joint dexterity in the arm angular direction,as shown in Fig. 1.According to the Denavit-Hartenberg (DH) convention [20],the base frame is affixed to the manipulator base at joint $\{ 0 \}$ ， under which it allows the waist to twist in yaw direction.Distribution of joints $\{ 1 \} - \{ 3 \}$ allows reachability of manipulated objects in pitch direction with respect to the coordinate frame of the robot base.Joint $\{ 4 \}$ is truncated here for motion control of the arm since twisting is not required in the arm-wrist rotation.Motion of the mobile base allows changing the arm and chassis position,and it is driven by each one of the controllers under test.By mechanical coupling, tire forces and driving torques applied to each mecanum wheel axle enable bi-directional traction and rotation of the entire mobile manipulator.In this work, it is neglected payload in the end-effector since the terrain is online accounted for disturbance propagation. However, the proposed approach is able to account for other sources of disturbances.

# A.MobileManipulatorModel

The motion dynamics of the mobile base is represented by a four-wheel omnidirectional drive model, as follows:

$$
\left[ \begin{array} { c } { \dot { x } } \\ { \dot { y } } \\ { \dot { \theta } } \end{array} \right] = \frac { 1 } { 4 } \left[ \begin{array} { c c c } { \cos ( \theta ) } & { \sin ( \theta ) } & { 0 } \\ { - \sin ( \theta ) } & { \cos ( \theta ) } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] \left[ \begin{array} { c c c c } { 1 } & { 1 } & { 1 } & { 1 } \\ { - 1 } & { 1 } & { - 1 } & { 1 } \\ { \frac { - 1 } { c + d } } & { \frac { - 1 } { c + d } } & { \frac { 1 } { c + d } } & { \frac { 1 } { c + d } } \end{array} \right] v _ { w }
$$

with:

$$
v _ { w } = { \left[ \begin{array} { l } { v _ { f r } } \\ { v _ { f l } } \\ { v _ { r r } } \\ { v _ { r l } } \end{array} \right] } = { \left[ \begin{array} { l l l } { \omega _ { f r } r } \\ { \omega _ { f l } r } \\ { \omega _ { r r } r } \\ { \omega _ { r l } r } \end{array} \right] } = { \left[ \begin{array} { l l l } { 1 } & { - 1 } & { - ( c + d ) } \\ { 1 } & { 1 } & { - ( c + d ) } \\ { 1 } & { - 1 } & { ( c + d ) } \\ { 1 } & { 1 } & { ( c + d ) } \end{array} \right] } { \left[ \begin{array} { l } { u _ { x } } \\ { u _ { y } } \\ { u _ { \omega } } \end{array} \right] }
$$

where $\omega _ { i j }$ is the angular speed and $v _ { i j }$ is the linear speed for each wheel $i j$ ； $i = \{ f , r \}$ stands for front or rear wheel and $j = \{ r , l \}$ for right or left wheel. The pose of the robot base is given by $[ x , y , \theta ] ^ { T }$ ，where $\theta$ is the orientation angle with respect to $G$ . The effective wheel radius $r$ ，half-truck width $d$ and large $p$ are constant parameters of the model. The longitudinal traction speed, lateral traction speed,and angular speed of the base are denoted by $u _ { x } , \ u _ { y }$ ， $u _ { \omega }$ ，respectively. The robot arm dynamics,on the other hand,arises from DH through homogeneous transformations of the arm joints angles $\varphi _ { 1 - 5 }$ . In particular, kinematics of the end-effector is extracted from such transformations by means of derivatives of the last joint,and then used in the test controllers.For more details of the DH parameters and manipulator model used in this work, the reader is referred to [20].

# B. Trajectory Tracking Controllers

The proposed gain-scheduling approaches were implemented in two motion controllers mostly used for trajectory tracking in agricultural scenarios； however, they could be extended to others. Such controllers are aimed at tracking reference trajectories $\Omega _ { \mathrm { r e f } } ^ { b } = [ x _ { \mathrm { r e f } , t } ,$ $y _ { \mathrm { r e f } , t }$ ， $\theta _ { \mathrm { r e f } , t } ] ^ { T }$ for the mobile base $b$ ， $\Omega _ { \mathrm { r e f } } ^ { m } = [ x _ { \mathrm { r e f } , t } , \ y _ { \mathrm { r e f } , t } , \ z _ { \mathrm { r e f } , t } ] ^ { T }$ for the manipulator $m$ ,or both simultaneously. The first controller(C1) is based on Linear Algebra [1],whose fixed control structure has been adapted to several tuning gains $K = [ k _ { x } ~ k _ { y } ~ k _ { \theta } ~ k _ { \varphi } ] ^ { T }$ . The controller C1 and its constraints are presented in Eq.1:

$$
\left\{ \begin{array} { l l } { u _ { x , b } = \frac { \cos { \theta _ { t } } } { \Delta _ { t } } \bigl [ \Delta _ { x } \cos { \theta _ { e z , t } } + \Delta _ { y } \sin { \theta _ { e z , t } } \bigr ] } \\ { u _ { y , b } = \frac { \sin { \theta _ { t } } } { \Delta _ { t } } \bigl [ \Delta _ { x } \cos { \theta _ { e z , t } } + \Delta _ { y } \sin { \theta _ { e z , t } } \bigr ] } \\ { u _ { \omega , b } = \Bigl ( \frac { \theta _ { e z , t + 1 } - k _ { \theta } ( \theta _ { e z , t } - \theta _ { t } ) - \theta _ { t } } { \Delta _ { t } } \Bigr ) } \\ { u _ { \varphi , m } = \frac { \Delta _ { \varphi } } { \Delta _ { t } } } \\ { \Delta _ { x } = x _ { \mathrm { r e f } , t + 1 } - k _ { x } ( x _ { \mathrm { r e f } , t } - x _ { t } ) - x _ { t } } \\ { \Delta _ { y } = y _ { \mathrm { r e f } , t + 1 } - k _ { y } ( y _ { \mathrm { r e f } , t } - y _ { t } ) - y _ { t } } \\ { \Delta _ { \varphi } = z _ { \mathrm { r e f } , t + 1 } - k _ { z } ( z _ { \mathrm { r e f } , t } - z _ { t } ) - z _ { t } } \\ { 0 < k _ { x } , k _ { y } , k _ { \theta } , k _ { z } < 1 } \end{array} \right.
$$

where $\Delta _ { x } , \Delta _ { y }$ and $\Delta _ { \varphi }$ represent the corrected longitudinal, lateral and height trajectory tracking errors,respectively; $u$ is the control input vector of the robot; $\theta _ { e z }$ is the angle between reference and current orientation of the mobile base,and $\Delta _ { t }$ stands for the control sampling time.A PID controller (C2) is also used in this work as a comparative basis of performance since it preserves a similar control structure and is mostly used in factory build-in mobile manipulation applications [5]. The PID version used in this work is:

$u _ { \{ b , m \} } = k _ { p } ^ { \{ b , m \} } e _ { t } + k _ { i } ^ { \{ b , m \} } [ e _ { t } + e _ { t + 1 } ] + k _ { d } ^ { \{ b , m \} } [ e _ { t } - e _ { t - 1 } ]$ (2) where $K ~ = ~ [ k _ { p } , ~ k _ { i } , ~ k _ { d } ] ^ { T }$ represents the set of control parameters with $k _ { p }$ as the proportional, $k _ { i }$ integral,and $k _ { d }$ derivative gain to be automatically adjusted with the proposed gains-scheduling approaches.For C2,the control law in Eq. 2 is also applied to each angle of the arm joints $\varphi$ ，whose tracking error is set to as the height difference between the middle point of the gripper and harvest product.

Due to C1 is in principle only applicable to a moving base, it was extended to be used in mobile manipulators as C2.

# III.LEARNING MODEL OF CONTROL PARAMETERS

The proposed gain-scheduling approach is carried out by on-line estimating the best control gains $\hat { K }$ from a previously trained learning model of control parameters.The control scheme considers maintaining the original control structure, and only the performance properties are adjusted through variations of the selected gains.The control architecture and the automatic gain-tuning procedure are detailed in Fig.2. The proposed gain-scheduling approach consists on tracking defined kinematically-compatible trajectories $\Omega _ { \mathrm { r e f } }$ while a number $\#$ of pseudo-random control parameters are applied to the motion controllers during multiple preliminary trials.After data is collected, control parameters are prepared following the Monte Carlo method [15],in which stability boundaries from a large number of parameters and minimumcost criteria are assured. Clusters of featured gains are trained and then centroids from such trained clusters are chosen as the most representative parameters of the model.The optimization problem (OP） to estimate the minimum-cost gains is presented in Eq. 3,and the selection process from the determined clusters is verified by scheduling the best gains that improve control performance in terms of the tracking $C _ { x , y , z } ^ { \Omega }$ $C _ { u } ^ { \Omega }$ and toa eost $\begin{array} { r } { C _ { T o t } = C _ { x , y , z } ^ { \Omega } + C _ { u } ^ { \Omega } } \end{array}$

$$
\begin{array} { l } { { \displaystyle C _ { x , y , z } ^ { \Omega } = \frac { \sigma } { 2 } \sum _ { t = 0 } ^ { \# \Omega } ( x _ { t } - x _ { r e f , t } ) ^ { 2 } + \left( y _ { t } - y _ { r e f , t } \right) ^ { 2 } + \left( z _ { t } - z _ { r e f , t } \right) ^ { 2 } } } \\ { { \displaystyle C _ { u } ^ { \Omega } = \frac { \gamma } { 2 } \sum _ { t = 0 } ^ { \# \Omega } u _ { x , t } ^ { 2 } + u _ { y , t } ^ { 2 } + u _ { \omega , t } ^ { 2 } + u _ { \varphi , t } ^ { 2 } } } \\ { { \displaystyle \hat { K } = a r g m i n \quad \left\{ C _ { x , y , z } ^ { \Omega } + C _ { u } ^ { \Omega } \right\} } } \end{array}
$$

where $\sigma$ and $\gamma$ are parameters to give priority between the tracking error and effort cost in the OP. To generalize this strategy, feature scaling was performed to normalize the set $C _ { x , y , z } ^ { \Omega }$ and $C _ { u } ^ { \Omega }$ by considering $\textstyle { \frac { \sigma + \gamma } { 2 } } \leq 1$

# IV.CLUSTERIZATION BASED GAIN-SCHEDULING

This Section describes the three proposed non-supervised learning algorithms to automatically select the best gain set.

# A. Gain scheduling using DBSCAN

Density-Based Spatial Clustering of Applications with Noise (DBSCAN) algorithm is a method based on clustering by data density [23]. The DBSCAN approach is adapted here to begin from a certain core gains obtained from practical trials and then expand the area where the density is reachable [22].Any control gain in a dense area is connected in order to form core clusters.The procedure to find $\hat { K }$ using the DBSCAN approach is shown in Algorithm 1.

Briefly, lines of code (1)-(3) initialize the parameters of the algorithm. In lines of code (4)-(13),each point $\rho \in K$ is visited,and then collected in a subset of points $N$ only if the gain density has not overpass a minimum number $\xi$ In lines of code (7)-(8),size of $N$ is checked and if it is smaller than $\xi$ ，thus $\rho$ is marked as a gain outlier. In lines

# Algorithm 1 First Approach: DBSCAN

1: Let $K$ be a control gain set and $\epsilon$ be the radius of the adjacent   
2:Let $\xi$ be the minimum number of data points located in adjacent neighbourhoods   
3:Let $c = 0$ be a initial number of cluster   
4:for each unvisited point $\rho$ in $K$ do   
5: Mark $\rho$ as visited point   
6: N=GetNeighbours $\displaystyle { \mathbf { \sigma } } \langle \rho , \epsilon \rangle$   
7： if $s i z e ( N ) < \xi$ then   
8: Mark $\rho$ as noise   
9: else if $s i z e ( N ) > = \xi$ then   
10: ${ \mathfrak { c } } =$ nextcluster   
11: $E x p a n d C l u s t e r ( \rho , N , c , \epsilon , \xi )$   
12: end if   
13:end for   
14:ExpandCluster $( \rho , N , c , \epsilon , \xi )$   
15:Add $\rho$ to cluster $^ c$   
16:for each latent gain $q$ in $N$ do   
17: if $q$ is not visited then   
18: Mark $q$ as visited   
19: $N ^ { \prime } = \bar { G } e t N e i g h b o u r s ( q , \epsilon )$   
20: if $s i z e ( N ^ { \prime } ) > = \bar { \xi }$ then   
21: $N = N$ joined with $N ^ { \prime }$   
22: end if   
23: end if   
24: if $q \not \in c$ then   
25: $c = q \cup c$   
26: end if   
27:end for   
28:return cluster $^ c$ ,labels and outliers data

of code (9)-(12), if size of $N$ is bigger than $\xi$ ，thus cluster $c$ is expanded.Lines of code (15)-(26) present a membership function built to validate if a certain control gain belongs to a formed cluster.

# B. Gain scheduling with Mobile Window Clustering

The Mobile Window Clustering (MWC) technique considers that each control gain in the training set is an aleatory variable associated to a Gaussian probability distribution $\mathcal { P } ( K )$ . In this approach,a shifting window $W$ is moved around each gain in the training set with gradient ascent direction,where the set density is the highest. The gradient of $\mathcal { P } ( K )$ is computed to determine a mean-shifting vector $m ( K )$ ，pointing to the best estimation $\hat { K }$ within a certain cluster with the most probable occurrence. The distribution $\mathcal { P } ( K )$ also is exploited here to dissociate gains from each centroid $\mu ^ { k }$ ,as shown in Eq. 4:

$$
\mu ^ { k } = \mu ^ { k } + \nu m ( K )
$$

where $\nu$ denotes the convergence speed of the MWC algorithm; $m ( K )$ is the gain shifting vector defined as follows:

$$
m ( K ) = \left[ \frac { \sum _ { i = 1 } ^ { N } K _ { k } \mathcal { P } \left( \left( K - \mu ^ { i } \right) \Sigma ^ { - 1 } \left( K - \mu ^ { i } \right) ^ { T } \right) } { \sum _ { i = 1 } ^ { m } \mathcal { P } \left( \left( K - \mu ^ { i } \right) \Sigma ^ { - 1 } \left( K - \mu ^ { i } \right) ^ { T } \right) } - K \right]
$$

The procedure to find $\hat { K }$ using the MWC approach is shown in Algorithm 2. Briefly, lines of code(1)-(5) initialize the parameters of the algorithm.Lines of code (6)-(12) comprise the core of the MWC algorithm.In particular, for each gain in the training set, window $W$ is shifted as the vector $m ( K )$ is calculated, see lines of code (8)-(12).The estimation $\mu ^ { k }$ is updated with $m ( K )$ until reaching convergence. The covariance matrix $\Sigma$ could be updated with the estimation of the optimal set of gains; however, $\Sigma$ is determined here with the gradient of $\mathcal { P } ( K )$ to avoid increased computational load.The resulting set of gains are compared to previous

![](images/870d9909ed140a58e3ebf6c4b67f83d3caeb972adb5819c2870b2226a3a35e3f.jpg)  
Fig. 2: Schematic representation of the proposed self-tuning control system architecture.

# Algorithm 2 Second Approach: Mobil-Window Clustering

1: Iialire nati $Q \in S _ { + + } ^ { n }$   
2: Select an aleatory gain within the training set from $K$   
3:Let $_ v$ a width factor for the window $W$   
$^ 4$ ：Select minimum $K _ { \mathrm { m i n } }$ an maximum $K _ { \mathrm { m a x } }$ values of control gains.   
5:Calculate the shifting window: $W = v \left[ K _ { \operatorname* { m a x } } - K _ { \operatorname* { m i n } } \right]$   
6:for $k = 1$ to $N$ do   
7: repeat   
8 Ce $\mu ^ { k }$ cand $m ( K )$ 5respeiei   
$K$ $\begin{array} { r } { \boldsymbol { K } = \sum _ { k = 1 } ^ { N } \dot { m } ( \boldsymbol { K } ) \boldsymbol { K } ^ { ( k ) } } \end{array}$   
10: Caleulate $\Phi \in S _ { + + } ^ { n }$ with $\ddot { \Phi } \overset { ^ { \cdot } } { = } \nabla { \mathcal { P } } ( K )$   
11: Calculate the covariance matrix $\Sigma ^ { i + 1 } = \Phi \Sigma ^ { i } \Phi + Q$   
12: Shift $W$ one step ahead.   
13: until $d ( \mu ^ { i } , \ o l d \ \mu ) ^ { \setminus } < \lambda$   
14: Assign $\hat { K } \gets \mu ^ { k }$   
15: if $d ( \hat { K } , o l d \hat { K } ) < \epsilon$ then   
16: Continue with the process   
17: else   
18: Save $\hat { K }$ ，   
19: Save $\Sigma$   
20: end if   
21:end for

estimations $\hat { K }$ with metric $d$ in order to check if they are not close to each other, see lines of code (15)-(20).

# C. Gain scheduling using GMM

The Gaussian Mixture Model (GMM) assumes here that the gain set can be formulated as a linear combination of multiple Gaussian probability density functions ${ \mathcal { P } } ( K )$ [21]. The GMM is aimed at compiling the training set based on finding the best $\hat { K }$ and its associated covariance matrix $\Sigma$ The procedure to find $\hat { K }$ and $\Sigma$ is shown in Algorithm 3. Briefly,the initial parameters of GMM are set in lines (1)- (5).Lines of code (6)-(10) show the process to compute the weight matrix $\delta$ ，which is used to adjust the gain set estimations at each iteration of the algorithm.To obtain the best estimations,a maximization problem (see Eq. 6) is solved in lines (11)-(17), thus obtaining updated means $\mu _ { c }$ and the covariance matrix $\Sigma _ { c }$ for each cluster $c$ The algorithm stops when $l o g ( \mathcal { P } )$ converges,see lines (18)-(24).

$$
\hat { K } = \underset { K \in \mathbb { R } ^ { n } } { a r g m a x } \quad \left\{ \quad \sum _ { k = 1 } ^ { N } \mathcal { P } ( K ^ { ( k ) } | \alpha , \Sigma , \mu ) \right\}
$$

where $K ^ { k }$ denotes the $k ^ { t h }$ set of gains in the training set with a Gaussian distribution $\mathcal { P } ( K ^ { k } | \alpha ; \Sigma ; \mu )$ ； $n$ is the dimension of $K$ ，and $\alpha$ represents a latent variable of membership for each gain cluster.

# Algorithm 3 Gaussian Mixture Model-GMM

1:Let $C$ be the number of clusters   
2:Let $N$ be the number of featured gain samples.   
3: Initiaize $\Sigma \in S _ { + + } ^ { n }$   
4:Initilizeamatrixofweights $\delta \in S _ { + + } ^ { n }$   
5:Let $\alpha _ { c } \in \mathbb { R } ^ { n }$ be an vector of probable clusters for $c = 1 , . . , C$   
6:for $c = 1$ to $C$ do   
7: for $k = 1$ to $N$ do   
8: Computeweights $\delta _ { c } ^ { k }$ bydividingtheGaussiandistribution:   
cnc $\mathcal { P } ( \hat { K } ^ { k } , \mu _ { c } , \Sigma _ { c } ) .$ sm   
$\begin{array} { r } { \sum _ { c = 1 } ^ { C } \alpha _ { c } \mathcal { P } ( K ^ { k } , \mu _ { c } , \Sigma _ { c } ) } \end{array}$   
9:   
10:end for   
11:for $c = 1$ to $C$ do   
12: for $i = 1$ to $_ m$ do   
13: Calculate the probability vector $\alpha _ { c }$ as $\delta _ { c } ^ { k }$ , normalized by $N$   
14: Calculate theestimationofthestof gains $\mu _ { c }$ weighting them with $\delta _ { c } ^ { k }$   
15: Update the covariance matrix $\Sigma _ { c }$   
16: end for   
17: end for   
18:if $\mathcal { P } ( K _ { c } ^ { ( k ) } , \alpha , \Sigma , \mu )$ converges $\forall c = 1 , . . . , C$ and $k = 1 , . . . , N$ then   
19: Assign the final calculated means as: $\hat { K } _ { c } = \mu _ { c }$ ， $\forall c = 1 , . . . , C$   
20: Save the covariance matrix $\Sigma _ { c }$ $, \ \forall c = 1 , . . . , C$   
21: Break.   
22: else   
23: Keep on the process.   
24:end if

# V.EXPERIMENTAL SETUP AND RESULTS

Based on the three clustering approaches (i.e., DBSCAN, MWC, GMM),the proposed gain-scheduling techniques for the test motion controllers C1 and C2 were implemented on CoppeliaSim V-REP [15].A laptop computer with an Intel @ CoreTM i7-10750H $@ 2 . 6$ GHz with 32GB RAM of memory was used in this work. The reference trajectory for the mobile base was described by a $6 0 \mathrm { m }$ -long $\infty$ -shaped trajectory (with $\# \Omega \ : = \ : 1 0 0 0 )$ and a $1 0 0 \mathrm { m }$ -long S-shaped trajectory (with $\# \Omega \ : = \ : 1 5 0 0 )$ ，whereas the height reference for the robotic arm was divided in steps up to a maximum of $0 . 6 5 \mathrm { m }$ with respect to ground where the harvested product was reachable.The trajectories were point-wise parametrized in a time base of $1 0 0 \mathrm { m s }$ during a simulation time of around 50s. The reference trajectory was previously planned to match two different navigation surfaces and terrain disturbances. The disturbances were represented by convex-type obstacles located across the test trajectories and the friction coefficient was introduced according to the terrain type.

The best set of gains was obtained considering the following: i） the training set of pseudo-random gains was

![](images/ffc08e91f7907a75efef8a896f8b3c58da09e1740096924f8cc78c8fe6513b6c.jpg)  
Fig.3:Samples of clusters enclosing minimum-cost gains obtained withthe three proposed approaches.The first column shows gain clusters obtained with DBSCAN,the next one for MWC, whereas the third one for GMM.2D planes composed by $k _ { p } ^ { m }$ ， $k _ { i } ^ { m }$ and $k _ { d } ^ { m }$ presenthoweasfihst can bereached. Coloured level curves represent membershipof the selected gains for a certain cluster, whereas the shaded areas show the most probable regions in which the best set of gains can be found.

selected to reach the best control performance of C1 and C2 according to Section II, ii) the gain set is trained with the three clustering approaches from Section IV,and iii) each selected set of gains are finally online evaluated and tested in C1 and C2 with metrics in Eq. 3. Previous to the implementation of the motion controllers, 5OoO pseudorandom gains for each clustering approach and controller that assured stability were obtained in practical trials as a training set, and then 525 featured minimum cost gains were obtained from them as inputs to the clustering-based learning model. The gain ranges that guaranteed stability for $k _ { x } , k _ { y } , k _ { z } ~ \in ~ [ 0 , 1 ]$ $k _ { \theta } ~ \in ~ [ 0 , 0 . 5 ]$   
$k _ { p } ^ { \{ b , m \} } \in [ 0 . 1 , 1 0 ]$ $k _ { i } ^ { \bar { \{ b , m \} } } \in$ $k _ { d } ^ { \{ b , m \} } \in$ $[ 0 , 5 ]$ . The minimum switching time for the gain scheduling

approaches was estimated for safe operation，and it was empirically tested that the tracking errors did not grow unbounded. However, this concern requires a deep theoretical analysis,which exceeds the aim of this work.

# A. Results of the parameter learning model

Figure 3 shows distributions and clusters of minimum-cost gains generated during experimental trials. Due to limited space,it is only presented here the best set of gains obtained for the manipulator with C1 and their corresponding clusters testing DBSCAN,MWC and GMM.Distributions for each cluster represent the densest regions that achieve the best gains,and the level curves enclose the area in which the probability to find minimum-cost gains is the maximum. It is worth of noting that not only a single set of gains are able to reach the maximum control performance,but also other gain combinations may achieve,exhibiting the aleatory nature of the control gains for the best performance.

![](images/a23f13474f583aeb42bfad94a63252156af3a5d071f01ad735ee969cd7228f14.jpg)  
Fig. 4: Tracking of $\infty \cdot$ and S-typed trajectories using the proposed gain-scheduling approaches on C1 and C2. The first row shows tracking results from the two testtrajectories matching terrain disturbances (shaded areas),and performanceresults in terms of total cost obtained foreach scheduling approach (i.e.,secondand fourthcolumn).The second rowpresents the control iput effort,and the third row depicts the trajectory tracking errors per eachcoordinateaxis ofthe mobile base.

# B. Trajectory tracking control results

Figures 4-5 show the experimental results of proposed gain-scheduling techniques applied to C1 and C2.Black solid lines represent reference trajectory,and blue,red and green stand for responses obtained from C1 with DBSCAN,MWC, GMM，respectively.Also，dashed purple lines represent results of C2 using GMM,added here to compare control performance in a controller other than C1.In Fig.4,similar trajectory tracking responses were achieved using the three clustering approaches； however, the applied techniques for the motion controller C1 achieved tracking errors lower than those obtained with C2, i.e., $2 9 . 6 \%$ ， $12 . 8 \%$ ，and $3 0 . 1 \%$ of tracking error reduction in $\mathbf { X }$ -coordinate and $3 5 . 2 \%$ ， $1 5 . 8 \%$ and $3 7 . 5 \%$ in y-coordinate using DBSCAN,MWC,and GMM, respectively. Regarding control performance in terms of total cost $C _ { T o t }$ , the gain scheduling strategy using GMM and DBSCAN achieved better results than those obtained with MWC, resulting a total cost reduction in the $\infty$ -typed trajectory of $54 \%$ average for GMM and $40 \%$ average for DBSCAN with respect to MWC, and in S-typed trajectory of $4 \%$ average for GMM and $9 \%$ average for DBSCAN with respect to MWC. Furthermore, Fig. 5 shows height tracking responses using the three gain-scheduling techniques and C2. The height tracking test with the GMM approach produced the lowest overshoot variation, providing a $18 \%$ average of reduction compared to 28 and $80 \%$ for MWC and DBSCAN, respectively. Regarding $C _ { T o t }$ ，similar results were found to that obtained for the base motion control; therefore,GMM is the methodology that generates the best performance in terms of the tracking error minimization. Finally,concerning terrain disturbances, the gain scheduling approaches were capable of adapting the motion controllers to terrain changes.

![](images/9c879f1fc218b20eb2ca7c98b471c15e0130d531eafc033baadf46e6729974f4.jpg)  
Fig. 5: Trajectory tracking results for the robotic arm, using the three scheduling approaches applied to C2. The top left figure shows tracking results for different height steps and terrain disturbances (shaded orange areas). Evolution of the total cost is presented at the top right figure,whereas the angular control input for joint 1 and tracking errors are depicted in the bottom left and right, respectively.

# VI. CONCLUSIONS

In this brief, three gain scheduling techniques based on clustering methodologies were developed and implemented on trajectory tracking controllers for an agricultural mobile manipulator under terrain disturbances.The first clustering strategy based on Gaussian distributions (GMM） found a gain scheduling region in which motion controllers were able to improve control performance by $3 0 . 1 \%$ in terms of tracking errors.Although the control input effort barely increased, the total cost decreased by $54 \%$ on average. The other two scheduling strategies based on Mobile Window Clustering and Density-based Spatial Clustering of Applications can also adapt to different reference changes by prioritizing a suitable control performance.The enhanced performance of mobile manipulators may impact the energy resources of mobile manipulators,which comprises ongoing research by the authors.Also,satisfactory results of the proposed approach provide a basis for using learning-based gainscheduling in real-time applications.The interaction between the base and manipulator,as well as potential disturbances transmitted through the robot's joints,will be addressed in future studies using learning algorithms.

# REFERENCES

[1]A.Prado,F.Auat Cheein, S.Blazic and M.Torres-Torriti.Probabilistic Approaches for Self-tuning Path Tracking Controllers using Prior Knowledge of the Terrain,Journal of Terramechanics，vol.78.pp. 39-51,2018.   
[2]J.E.Lavin-Delgado,S. Chävez-Vazquez,J.F. Gómez-Aguilar,G. Delgado-Reyes and M.A.Ruiz-Jaimes.Fractional-Order Passivity-Based Adaptative Controller for a Robot Manipulator Type Scara, Fractals,vol.28,2020,DOI:10.1142/s0218348x20400083.   
[3]A.S.Panda,R.Prakash,L.Behera and A.Dutta.Combined Online and Offline Inverse Dynamics Learning fora Robot Manipulator, 2020 International Joint Conference on Neural Networks (IJCNN),2020, DOI:10.1109/ijcnn48605.2020.9206604   
[4] A．Concha Sanchez，J.F.Figueroa-Rodriguez，A.G.Fuentes-Covarrubias,R.Fuentes-Covarrubias and S.K.Gadi. Recycling and Updating an Educational Robot Manipulator with Open-Hardware-Architecture,Sensors,vol.20,2020,DOI:10.3390/s20061694.   
[5] K.Aro,N.Escobar,D. Chävez,P.Leica and O. Camacho.Decentralized control versus a Fuzzy supervisory control:A comparison in a Quadruple-Tank Process,2018 IEEE Third Ecuador Technical Chapters Meeting (ETCM),2018,DOI:10.1109/ETCM.2018.8580330.   
[6] M.A.Faraj and A.Mohammed Abbood.Fractional order PID controller tuned by bat algorithm for robot trajectory control,Indonesian Journal of Electrical Engineering and Computer Science,vol.21,pp. 74-83,2021,DOI: 10.11591/ijeecs.v21.i1.pp74-83   
[7] A.Ahmadi,L. Nardi, N. Chebrolu and C. Stachniss.Visual Servoingbased Navigation for Monitoring Row-Crop Fields,2O2O IEEE International Conference on Robotics and Automation (ICRA),2020.   
[8] M.I.Nava and J.L.Meza.Analisis de un regulador PID lineal para el control de robots manipuladores,Revista Ciencia,Ingenieria y Desarrollo Tec Lerdo,vol.1,pp.16-21,2020. [9] M.-A. Bégin,R.Poon and I. Hunter,"Streamlined Tuning Procedure forStable PID Control of Flexible-Base Manipulators,”in IEEE Robotics and Automation Letters,vol.6, no.4,pp.7413-7420, Oct. 2021,doi: 10.1109/LRA.2021.3097497.   
[10] A.J.Prado,M.Torres-Torriti and F.A.Cheein,"Distributed Tube-Based Nonlinear MPC for Motion Control of Skid-Steer Robots With Terra-Mechanical Constraints,”in IEEE Roboticsand Automation Letters，vol.6,no.4，pp.8045-8052,Oct.2021，doi: 10.1109/LRA.2021.3102328.   
[11]J. Xian,L. Shen, J. Chen and W. Feng,"Continuous Sliding Mode Control of Robotic Manipulators Based on Time-Varying Disturbance Estimation and Compensation” in IEEE Access,vol.10,pp. 43473- 43480,2022,doi: 10.1109/ACCESS.2022.3169150.   
[12]M.Boukattaya and T.Damak,"Coordinated Motion Control of a Nonholonomic Mobile Manipulators Using Self-Tuning Fuzzy Logic Control,”2O19 19th International Conference on Sciences and Techniques of Automatic Control and Computer Engineering (STA), 2019, pp.176-185,doi: 10.1109/STA.2019.8717232.   
[13] L,P.F.Rodriguez Aguilar,M. C.Fernández Puchol,M.C. Sänchez and G. Scaglia. Linear Algebra Based Control: Application to a second order chained form system,vol.19,pp.1435-1442,2021,DOI: 10.1109/TLA.2021.9468435.   
[14]A.J.Prado,M.M.Michalek and Cheein,F.A.Cheein.Machine learning-based approaches for self-tuning trajectory tracking controllersunder terrainchanges in repetitive tasks，Engineering Applications of Artificial Intelligence,vol.67,pp.63-80,2018,DOI: 10.1016/j.engappai.2017.09.013.   
[15]A．Prado,F.A．Auat Cheein，S.Blazic and M.Torres-Torriti. Probabilistic self-tuning approaches for enhancing performance of autonomous vehicles in changing terrains, Journal of Terramechanics, vol.78,pp.39-51,2018,DOI: 10.1016/j.jterra.2018.04.001.   
[16]A.Prado,M. Torres-Torriti,J. Yuz,F.A., Cheein. Tube-based nonlinear model predictive control for autonomous skid-steer mobile robots with tire-terrain interactions,Control Engineering Practice,vol.101, pp.104451, 2020,DOI: 10.1016/j.conengprac.2020.104451.   
[17] C.Urrea and J.Pascal. Design and validation of a dynamic parameter identification model for industrial manipulator robots,Archive of Applied Mechanics,vol.91,pp.1981-2007,2021,DOI:10.1007/s00419- 020-01865-2.   
[18] J.Prado,F.Yandun, M. Torres,F.Auat. Overcoming the Loss of Performance in Unmanned Ground Vehicles due to the Terrain Variability, IEEE Access,vol.4,2018,DOI:10.1109/ACCESS.2018.2808538.   
[19]N.Makondo,B.Rosman and O.Hasegawa.Accelerating Model Learning with Inter-Robot Knowledge Transfer,2O18 IEEE International Conference on Robotics and Automation (ICRA),2018,DOI: 10.1109/icra.2018.8461218.   
[20]K.Belda and O.Rovny，"Predictive control of 5 DOF robot arm of autonomous mobile robotic system motion control employing mathematical model of the robot arm dynamics,”2O17 2lst International Conference_on Process Control (PC),2017,pp. 339-344,doi: 10.1109/PC.2017.7976237..   
[21]D.Chen,J.He,G.Chen,X.Yu,M. He,Y.Yang,J.Li and X. Zhou. Human-robot skill transfer systems for mobile robot based on multi sensor fusion,2O20 29th IEEE International Conference on Robot and Human Interactive Communication (RO-MAN), pp.1354-1359,2020.   
[22] A. Mao,H.Liu and Y.Li. Research on track clustering algorithm based on historical radar data, Journal of mechanical engineering,automation and control systems,vol.1, pp. 56-66,2020.   
[23] M.L.Damiani,F.Hachem,H. Issa,N. Ranc,P.Moorcroft,and F. Cagnacci, Cluster-based trajectory segmentation with local noise,Data Mining and Knowledge Discovery,vol.32,no.4, pp.1017-1055,Mar. 2018,DOI: 10.1007/s10618-018-0561-2.
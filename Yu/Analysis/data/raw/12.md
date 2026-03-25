# Nonparametric Modeling of High-Speed USV Under Wind Disturbance Based on GWO-GPR

Huiqiang Man1,2 , Jiucai $\mathrm { J i n } ^ { 2 ^ { * } }$ , Deqing Liu2 ,Sumin Guo1   
1. College of Ocean Science and Engineering, Shandong University of Science and Technology, Qingdao Shandong 266590, P. R. China E-mail: mhq727816@163.com   
2. Laboratory of Marine Physics and Remote Sensing, First Institute of Oceanography, Ministry of Natural Resources, Qingdao Shandong 266590, P. R. China E-mail: jinjiucai@fio.org.cn

Abstract: The motion prediction of unmanned surface vehicles (USVs) is crucial to ensuring the safety of their maritime operations. This paper proposes a nonparametric modeling method for high-speed USVs based on Gaussian Process Regression optimized by the Grey Wolf Optimization algorithm (GWO-GPR). Firstly, a nonparametric model is constructed using GPR to account for USV navigation motion under wind disturbance. Secondly, the GWO algorithm is applied to optimize the hyperparameters of the GPR model. Finally, a comparative simulation is conducted to assess the performance of the optimized and non-optimized models. The results demonstrate that the optimized model outperforms the original model in all evaluation metrics, validating the feasibility of the proposed method.

Key Words: Unmanned Surface Vehicle, Nonparametric modeling, GWO-GPR,Wind disturbance

# 1 Introduction

Unmanned Surface Vehicles (USVs) are autonomous or remotely controlled platforms capable of performing various tasks on the water without human intervention. Typically equipped with sensors, navigation systems, communication devices, and propulsion systems, USVs can operate in oceans, rivers, lakes, and other aquatic environments. The motion control of USVs relies on accurate motion models, however, due to the highly nonlinear nature of their dynamics, constructing a unified mathematical model is extremely challenging. Common modeling approaches for USVs include mechanism-based modeling and data-driven modeling. Data-driven modeling can be further divided into parametric and non-parametric approaches. Parametric data-driven modeling involves using mechanism analysis to establish a model structure with parameters, then solving or identifying these parameters using data-driven methods. With the development of machine learning, non-parametric modeling of USVs using machine learning has seen increasing application in the field of vessel motion modeling. Based on whether the structure and parameters of the motion model are known, vessel motion models can be classified into three types: white-box models, black-box models, and gray-box models.

A white-box model refers to a mathematical model with a known structure but with some unknown hydrodynamic parameters, also known as a mechanistic model. This approach was developed early on and features a well-established theoretical foundation. The method typically involves establishing appropriate ship maneuvering equations and determining unknown parameters through techniques such as parameter identification. While mechanistic models offer good stability, they often struggle to account for the coupling effects between the model and the environment, making them less applicable in complex real-world maritime scenarios. The gray-box model is a hybrid between white-box and black-box models, with partially known structures and parameters. This model can combine known physical principles with the broad applicability of black-box models, but its use in ship motion modeling is still in the exploratory stage. In recent years, with the rise of machine learning, nonparametric black-box models have increasingly been applied to ship motion modeling and prediction. Black-box modeling does not rely on assumptions about the system structure but instead learns the motion patterns of USVs from large amounts of empirical data, making it better suited to handle the nonlinearities and uncertainties of ship motion[1]. For example, Luo et al. [2] used neural networks to identify maneuvering coefficients for nonlinear response models and hydrodynamic parameters for linear models, validating the method with experimental data. Jiang et al. [3] proposed a system identification method based on long short-term memory (LSTM) deep neural networks to obtain a multi-input, multi-output model of ship maneuvering. This model leverages the temporal dependencies in training data to learn a robust model that resists external noise, yielding an LSTM deep neural network model with strong generalization and robustness. Similarly, He et al. [4] introduced a fully connected neural network-based system identification method to construct a black-box model of ship motion, validating its effectiveness and generalization capabilities using turning and zigzag test data.

As a type of black-box model, Gaussian Processes are commonly applied in the field of motion modeling and control for intelligent systems. Examples of their use include UAV flight control [5] , autonomous vehicle driving[6] , and robotic arm trajectory tracking[7] . Gaussian Processes are often combined with Model Predictive Control (MPC) to achieve superior motion modeling and control performance[8] .

In recent years, Gaussian Processes have gradually been applied in the field of ship motion modeling and control. Mao Chenhao et al. [9] proposed a GPR-based ship trajectory prediction model and conducted simulation experiments, achieving promising prediction results. Rong et al. [10] developed a non-parametric Bayesian model based on Gaussian Processes to describe the uncertainties in lateral ship motion and established a trajectory prediction model that represents the ship's path using continuous probability distributions. Xue et al. [11] introduced a non-parametric system identification method for ship maneuvering models using GPR. They adopted an input noise Gaussian Process model and compared its accuracy and robustness with SVM using Z-shaped and turning test data. Building on this, Xue et al. [12] further conducted non-parametric ship motion modeling using GPR, validating the method's effectiveness and generalization capabilities with container ship simulation data and the SIMMAN database. Compared to deep learning, Gaussian Processes excel in small-sample learning for USV motion modeling. They offer higher interpretability, and in cases of smaller datasets, GPs are more computationally efficient than deep learning approaches.

This paper proposes a non-parametric modeling method for high-speed USVs using Gaussian Process Regression optimized by the Grey Wolf Optimizer (GWO-GPR). The second section introduces the mathematical model of USV motion, the Gaussian Process Regression model, and the Grey Wolf Optimizer for hyperparameters. The third section focuses on the prediction simulations under wind disturbances. The fourth section provides a summary of the study.

# 2 Model and Methodology

# 2.1 USV Motion Model

Classic ship motion models can be divided into overall models, separated models, and response models. The overall model was first proposed by ABKOWITZ at the Massachusetts Institute of Technology in 1964. This model treats the hydrodynamic forces acting on the ship-propeller-rudder system as a whole and expresses these forces as functions of the motion and control parameters. Given the high precision requirements for modeling and predicting the motion of USVs, this study selects the overall model as the motion model for USVs.

To describe the ship's motion, this paper adopts a right-handed coordinate system, as shown in Figure 1. For the USV body-fixed coordinate system $O - x y z$ , $O$ is the center of the ship, $O - x$ points towards the bow, and $O - z$ is vertical and upward, perpendicular to the hull. Additionally, to align with sea trial data, the northeast coordinate system is selected. The ship's dynamics can be described using six degrees of freedom (DOF), including surge, sway, yaw, roll, pitch, and heave. However, to reduce the model’s complexity and simplify the computation, only the ship's motion in the horizontal plane is typically considered, focusing on the three degrees of freedom: surge, sway, and yaw.

A kinematic description based on a 3-DOF mathematical model for ship maneuvering is as follows[13] .

$$
\dot { \eta } = R ( \psi ) v
$$

$$
\begin{array} { r } { R ( \psi ) = \left[ \begin{array} { c c c } { \cos \psi } & { - \sin \psi } & { 0 } \\ { \sin \psi } & { \cos \psi } & { 0 } \\ { 0 } & { 0 } & { 1 } \end{array} \right] } \end{array}
$$

Where $\boldsymbol { v } = [ u , v , r ] ^ { T }$ , with $u , v , r$ representing the surge velocity, sway velocity, and yaw angular velocity, respectively. $\eta = [ x _ { 0 } , y _ { 0 } , \psi ]$ is the position vector of the USV in the earth-fixed coordinate system. In calm water conditions, only the hydrodynamic forces and moments acting on the USV are considered. Based on the integral model proposed by ABKOWITZ, the dynamic equations can be as:

$$
\left\{ \begin{array} { c } { { ( m - X _ { \dot { u } } ) { \dot { u } } = f _ { 1 } ( u , v , r , \delta ) } } \\ { { ( m - Y _ { \dot { v } } ) { \dot { v } } + ( m x _ { G } - Y _ { \dot { r } } ) { \dot { r } } = f _ { 2 } ( u , v , r , \delta ) } } \\ { { ( m x _ { G } - N _ { \dot { v } } ) { \dot { v } } + ( I _ { z } - N _ { \dot { r } } ) { \dot { r } } = f _ { 3 } ( u , v , r , \delta ) } } \end{array} \right.
$$

Where $X _ { \dot { u } } , Y _ { \dot { v } } , N _ { \dot { v } } , Y _ { \dot { r } }$ and $N _ { \dot { r } }$ are the hydrodynamic coefficients, $m$ is the mass of the USV, $\delta$ is the rudder angle, and $f _ { 1 } ( u , v , r , \delta ) , f _ { 2 } ( u , v , r , \delta )$ and $f _ { 3 } ( u , v , r , \delta )$ are nonlinear functions related to the ship's maneuvering motion. Therefore, ${ \dot { u } } , { \dot { v } } , { \dot { r } }$ can be expressed as functions of $u , v , r , \delta$ :

$$
\left\{ \begin{array} { l } { \dot { u } = \mathcal { F } _ { 1 } ( u , v , r , \delta ) } \\ { \dot { v } = \mathcal { F } _ { 2 } ( u , v , r , \delta ) } \\ { \dot { r } = \mathcal { F } _ { 3 } ( u , v , r , \delta ) } \end{array} \right.
$$

The non-parametric model in this paper is constructed based on Equation (3).

![](images/094414fee294b8cbf414af2db6a6ec9bc97039699cc18cc9e9cb049a4976b925.jpg)  
Figure 1. Coordinate System of the "Jiuhang $7 5 0 "$ USV

# 2.2 Gaussian Process Regression Model

Gaussian Process Regression (GPR) fits a corresponding Gaussian process using a finite set of high-dimensional data to predict function values for any random variable. It is a typical nonparametric probabilistic model. A Gaussian process is a collection of random variables, any finite number of which have a joint Gaussian distribution. The Gaussian process is completely characterized by its mean function and covariance function. The mean function $m ( x )$ and covariance function $k ( x , x ^ { \prime } )$ for a given process $f ( x )$ are defined as follows:

$$
\overset { \quad } { \left\{ \begin{array} { l } { m ( x ) = E [ f ( x ) ] } \\ { k ( x , x ^ { \prime } ) = E [ \bigl ( f ( x ) - m ( x ) \bigr ) \bigl ( f ( x ^ { \prime } ) - m ( x ^ { \prime } ) \bigr ) ] } \end{array} \right. }
$$

The Gaussian process can then be represented as:

$$
{ \bar { f ( x ) } } { \sim } g p ( m ( x ) , k ( x , \bar { x ^ { \prime } } ) )
$$

There are many kinds of common covariance functions, such as the squared exponential covariance function, rational quadratic covariance function, Matern covariance function, neural network covariance function, linear covariance function, and periodic covariance function.

The squared exponential (SE) covariance function is selected in this paper, which is given by,

$$
\begin{array} { r } { k _ { S E } \big ( x _ { i } , \dot { x } _ { j } \big ) = \sigma _ { f } ^ { 2 } \exp { ( - \frac { 1 } { 2 l ^ { 2 } } \| \ x _ { i } - x _ { j } \ \| ^ { 2 } ) } } \end{array}
$$

, where $\sigma _ { f } ^ { 2 }$ is the signal variance that adjusts the value of the covariance function. $x _ { i } \ , x _ { j }$ are two arbitrary input points, $\mathbf { \xi } , \mathbf { \xi } \vert$ is called the characteristic length-scale.

Assuming that the regression function derived from the training sample set $X$ is $f$ , and the regression function from the test sample set $X _ { * }$ is $f _ { * }$ , the joint Gaussian distribution of $f$ and $f _ { * }$ can be expressed as:

In the equation, $k ( X , X ) , \quad k ( X , X _ { * } )$ $k ( X _ { * } , X ) , \ k ( X _ { * } , X _ { * } )$ represent the covariance matrices, with the property that $k ( X , X _ { * } ) = k ( X _ { * } , X ) ^ { T }$ . In practical experimental data obtained from sensors, noise is inevitable, expressed as $y = f ( x ) + \varepsilon$ , where we assume the noise $\varepsilon$ follows a Gaussian distribution $\varepsilon { \sim } N ( 0 , \sigma _ { n } ^ { 2 } )$ . Therefore, the joint Gaussian distribution of $y$ and $f _ { * }$ can be expressed as:

$$
\left[ { \overset { y } { f _ { * } } } \right] \sim N \left( \left[ { \overset { \mu _ { x } } { \mu _ { * } } } \right] , \left[ { \overset { k ( X , X ) + \sigma _ { n } ^ { 2 } I } { k ( X _ { * } , X ) } } \right. \ \left. k ( X , X _ { * } ) \right] \right)
$$

The dataset used in this study consists of real sea trial data from the "Jiuhang $7 5 0 "$ USV in the marine area of Qingdao, Shandong Province. The motion of the USV is characterized by time series features. In time series modeling, the system is typically regarded as a Nonlinear Autoregressive model with Exogenous Input (NARX), meaning that the current state variables of the ship's motion depend on the previous state of the ship and the control information.

# 2.3 Gaussian Hyperparameter Optimization Based on Grey Wolf Optimizer

A Gaussian process is completely characterized by its mean function and covariance function, and the accuracy of GPR predictions is also influenced by the hyperparameters of these functions. For example, when using the SE covariance function, the hyperparameters are represented as $\theta = [ l , \sigma _ { f } , \sigma _ { n } ]$ . Therefore, prior to constructing the GPR model, it is necessary to perform hyperparameter optimization to ensure that the model exhibits good predictive performance[1] .The commonly used method for optimizing GPR hyperparameters is Maximum Marginal Likelihood Estimation. However, this approach is prone to getting trapped in local optima, especially in high-dimensional parameter spaces. The GWO algorithm adopted in this paper is a population-based global optimization algorithm that can effectively search for the global optimum, avoid local optima, and reduce sensitivity to initial values.

# 2.3.1 Maximum Marginal Likelihood Estimation

Maximum marginal likelihood estimation is a commonly used method for optimizing the hyperparameters of a GPR model. First, we construct the likelihood function for the training sample set:

$$
\hat { p ( y | X , \theta ) } { \sim } N ( K ( X , X ) + \sigma _ { n } ^ { 2 } I )
$$

Then, the log marginal likelihood function is constructed as:

$$
\begin{array} { r } { l o g p ( y | X , \theta ) = - \frac { 1 } { 2 } y ^ { T } K _ { y } ^ { - 1 } y - \frac { 1 } { 2 } l o g \big | K _ { y } \big | - \frac { n } { 2 } l o g 2 \pi } \end{array}
$$

Where $K _ { y } = K ( X , X ) + \sigma _ { n } ^ { 2 } I$ .

For the SE covariance function, the partial derivatives of the log marginal likelihood with respect to the hyperparameters are as follows:

$$
\left\{ \begin{array} { l l } { \frac { \partial l o g p ( y | X , \theta ) } { \partial l } = - \frac { 1 } { 2 } y ^ { T } K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial l } K _ { y } ^ { - 1 } y - \frac { 1 } { 2 } t r \left( K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial l } \right) } \\ { \frac { \partial l o g p ( y | X , \theta ) } { \partial \sigma _ { f } } = - \frac { 1 } { 2 } y ^ { T } K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial \sigma _ { f } } K _ { y } ^ { - 1 } y - \frac { 1 } { 2 } t r \left( K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial \sigma _ { f } } \right) } \\ { \frac { \partial l o g p ( y | X , \theta ) } { \partial \sigma _ { n } } = - \frac { 1 } { 2 } y ^ { T } K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial \sigma _ { n } } K _ { y } ^ { - 1 } y - \frac { 1 } { 2 } t r \left( K _ { y } ^ { - 1 } \frac { \partial K _ { y } } { \partial \sigma _ { n } } \right) } \end{array} \right.
$$

Here, $t r ( \cdot )$ denotes the trace of a matrix, which is the sum of all diagonal elements. By setting the partial derivatives equal to zero, the optimal hyperparameters for GPR can be obtained.

While maximum marginal likelihood estimation is statistically well-founded and can directly provide the most likely hyperparameters for the training data, it often relies on gradient-based optimization algorithms. This can lead to local optima, particularly when the marginal likelihood function is complex or contains multiple local minima. Moreover, the method is sensitive to the initial values of the hyperparameters, making it difficult to find the global optimum if the initial guesses are poor.

# 2.3.2 Grey Wolf Optimizer (GWO)

The Grey Wolf Optimizer (GWO) is a heuristic optimization algorithm based on the social hierarchy and hunting behavior of grey wolves, proposed by S. Mirjalili et al. in 2014. GWO simulates the leadership and pack behavior of grey wolves during hunting, encircling prey, and pursuing prey in the natural world to perform global optimization[14] .

The GWO classifies the individuals in the population into four categories, each with different social ranks and roles:

 $\alpha :$ The leader of the pack, guiding the optimization.   
$\beta$ : Subordinate wolves that assist the $\alpha$ wolves in decision-making.   
d: The third tier in the hierarchy, these wolves obey the $\alpha$ wolves and $\beta$ wolves and typically represent the third-best solutions.   
$\omega$ : The followers, which explore the solution space based on the guidance of the higher-ranking wolves.

Grey wolves can identify the location of prey and surround them. Once the wolves recognize the prey's position, the $\beta$ and $\gamma$ wolves, guided by the $\alpha$ , instruct the pack to encircle it. The mathematical model describing the individual grey wolves' tracking of the prey's position is as follows:

$$
\left\{ \begin{array} { l l } { D _ { \alpha } = | C _ { 1 } \cdot X _ { \alpha } - X | } \\ { D _ { \beta } = | C _ { 2 } \cdot X _ { \beta } - X | } \\ { D _ { \gamma } = | C _ { 3 } \cdot X _ { \gamma } - X | } \end{array} \right.
$$

Where $D _ { \alpha }$ , $D _ { \beta }$ , and $\mathcal { D } _ { \gamma }$ represent the distances between the $\alpha ~ , ~ \beta$ , and $\gamma$ wolves and other individuals, respectively. $X _ { \alpha }$ , $X _ { \beta }$ , and $X _ { \gamma }$ denote the current positions of the $\alpha , ~ \beta$ , and $\gamma$ wolves, respectively. The variables $C _ { 1 }$ $C _ { 2 }$ , and $C _ { 3 }$ are random variables that help introduce variability in the wolves' movements, while $X$ represents the current position of an individual grey wolf.

$$
\begin{array} { r } { \{ { { X } _ { 1 } } = { { X } _ { \alpha } } - { { A } _ { 1 } } \cdot ( { { D } _ { \alpha } } )  } \\ {  \{ { { X } _ { 2 } } = { { X } _ { \beta } } - { { A } _ { 2 } } \cdot ( { { D } _ { \beta } } )  } \\ {  { { X } _ { 3 } } = { { X } _ { \gamma } } - { { A } _ { 1 } } \cdot ( { { D } _ { \gamma } } )  } \\ {   ( t + 1 ) = \frac { { { X } _ { 1 } } + { { X } _ { 2 } } + { { X } _ { 3 } } } { 3 }  } \end{array}
$$

Where $X _ { 1 } , ~ X _ { 2 }$ and $X _ { 3 }$ represent the step lengths and directions of the $\omega$ wolf towards the $\alpha , ~ \beta$ and $\gamma$ wolves, respectively. Equation (14) defines the final position of the $\omega$ wolf.

In the hunting process, the behavior of the grey wolves is defined as follows:

$$
\begin{array} { l } { { D = | C _ { 1 } \cdot X _ { p } ( t ) - X ( t ) | } } \\ { { X ( t + 1 ) = X _ { p } ( t ) - A \cdot C } } \end{array}
$$

Equation (13) represents the distance between the individual and the prey, while Equation (14) is the position update formula for the grey wolves. Here, $t$ is the current iteration count, $A$ and $C$ are coefficient vectors, and $X _ { p }$ and $X$ denote the position vectors of the prey and the grey wolf, respectively. The calculations for $A$ and $C$ are as follows:

$$
\begin{array} { l } { A = 2 a \cdot r _ { 1 } - a } \\ { C = 2 \cdot r _ { 2 } } \end{array}
$$

Where $a$ is the convergence factor, which decreases linearly from 2 to 0 as the number of iterations increases. When $| { \cal A } | > 1$ , the algorithm performs global search, and when $| A | < 1$ , the algorithm performs local search. The magnitudes of $r _ { 1 }$ and $r _ { 2 }$ are random numbers between [0,1].

The GWO parameters are set as follows: population size $N _ { p o p } = 2 0$ and the maximum number of iterations $M A X _ { i t e r } = 1 0 0$ . Additionally, to narrow the search range and reduce the hyperparameter optimization time, the upper and lower bounds of the hyperparameters, $U _ { b }$ and $L _ { b }$ , are set as follows: $\boldsymbol { U _ { b } } = \left( C _ { u } , l _ { u } , \sigma _ { f u } , G _ { u } \right)$ ˈ $\boldsymbol { L _ { b } } = \left( C _ { l } , l _ { l } , \sigma _ { f l } , G _ { l } \right)$ . Here, $C$ represents the parameter of the constant mean function, which controls the base mean of the predicted output in the regression model. $l$ corresponds to the first hyperparameter of the covariance function, known as the "length scale." This determines the smoothness of the output concerning changes in the input variable, the larger the value, the less sensitive the model is to changes in the input. $\sigma _ { f }$ is the second hyperparameter of the covariance function, typically called the "signal variance," controlling the fluctuation of the predicted value around the mean. refers to the likelihood function, representing the standard deviation of Gaussian noise.

Once the training and testing sets are determined, the predictive accuracy of the Gaussian model is entirely dependent on the hyperparameters. Compared to the Gaussian model that does not utilize grey wolf optimization, GWO-GPR can autonomously search for Gaussian hyperparameters within the specified range and output the optimal hyperparameters. This approach helps avoid issues related to manually setting hyperparameters, which can lead to significantly reduced predictive accuracy of the model.

# 3 Non-Parametric Modeling of Gaussian Process Regression Based on GWO Hyperparameter Optimization

To verify the feasibility of the proposed optimization method, simulation experiments were conducted using real sea trial data of the "Jiuhang $7 5 0 "$ USV in the Qingdao marine area. The experimental scenario is shown in Figure 2. 791 data sets were selected in this paper, after applying

Kalman filtering, the data were divided into a training set with 499 data sets and a test set with 292 data sets. Each data set includes the longitudinal velocity $u$ , lateral velocity $v$ , yaw angular velocity $r$ , and rudder angle $\delta$ as model inputs. In the model with wind interference, the dataset consists of 300 training sets and 178 test sets. Each data set not only includes the longitudinal velocity $u$ , lateral velocity $v$ , yaw angular velocity $r$ , and rudder angle $\delta$ , but also incorporates wind speed as an input to the model. The model outputs are the longitudinal velocity $u$ lateral velocity $v$ , and yaw angular velocity $r$ .

![](images/f27a42e5b9a21b3f88a59eb43f4b84bdbb99dbd05d5603cfe0ed6247c52a05ad.jpg)  
Figure 2: Experimental Scene of "Jiuhang 750"

The flowchart for optimizing GPR hyperparameters using GWO is shown in Figure 3:

![](images/d9a3f4e19a15604ad693f4bef3a9e3e8001e873adba3a4e013e28f41d89961d0.jpg)  
Figure 3: Flowchart of USV Motion Modeling and Prediction Based on GWO-GPR.

# 3.1 GWO-GPR Model under Wind Disturbance

To fully account for the factors affecting USV speed, this paper incorporates the significant impact of wind interference into the previous Gaussian non-parametric model for USV[15] . Wind speed is considered as an additional input, and based on this, USV motion modeling and prediction were conducted. The prediction results are shown in Figures 4 to 6, and the results indicate that even under wind interference, the GWO-GPR model can still effectively predict the speed information of the USV.

![](images/0cfb13643d74ee580a3f77f6af09e2fec54d376f04af0142a6187d7e6559020a.jpg)  
Figure 4: Model Prediction of Longitudinal Speed u under Wind Disturbance

![](images/92b0bb6a5205c7f99450b04e8c537efa7ea7a4c8beea65c225f0eb78d350afb6.jpg)  
Figure 5: Model Prediction of Lateral Speed v under Wind Disturbance

![](images/458d70ff4d8c963c3c2f582c277941a94a41b301def7b944561b17d9321463a1.jpg)  
Figure 6: Model Prediction of Yaw Rate r under Wind Disturbance

# 3.2 Modeling and Prediction of Different Models

To compare the predictive accuracy of different models, this study set up a contrast test in which various models used the same set of sea trial data to perform motion modeling and predictions for the USV. The parameters for the BP Neural Network were set as follows: number of hidden layer nodes $m \ : = 5$ , number of trainings $e p o c h s = 5 0 0$ , and learning rate $\eta = 0 . 0 1$ . The modeling and prediction results for the three different models are shown in Figures 7 to 9, while the MSE of each model's prediction set is presented in Table 1:

![](images/ee556aaf4c91164c10a57b2a87584b9814d67afa90141056c98f2754f604dc41.jpg)  
Figure 7: Model Prediction of Longitudinal Speed u

![](images/0ada03f758e37bf559d15ae6b06ac5c2a490e3bc65dd9c8279ed7a56dfae5a5a.jpg)  
Figure 8: Model Prediction of Lateral Speed v

![](images/c08b74f2f5e7a38c5315b7332fc37842d60ec0d7102e8f0354cf4e977bb307d9.jpg)  
Figure 9: Model Prediction of Yaw Rate r

Figure 7 shows the model prediction results for the longitudinal velocity $u$ from three different models. It can be observed that both GPR and GWO-GPR perform well in terms of prediction accuracy. However, the BP neural network's prediction accuracy drops significantly after approximately 220 test sample points, which may be due to sudden changes in the longitudinal velocity that the BP neural network is unable to quickly adapt to in terms of updating the data distribution characteristics. As shown in Table 1, GWO-GPR achieves higher prediction accuracy compared to GPR. The Mean Squared Error (MSE) of the GWO-optimized model is 4 orders of magnitude smaller than that of the original GPR model.

Figure 8 presents the prediction results of the lateral velocity $\nu$ from three different models. Between approximately the $1 0 0 \mathrm { { t h } }$ and $1 8 0 \mathrm { { t h } }$ sample points in the test set, the lateral velocity continuously increases. Due to the BP neural network's inability to fully capture the data characteristics, the prediction accuracy during this period is relatively low when viewed across the entire test set. However, both GPR and GWO-GPR demonstrate high prediction accuracy throughout the entire test set, successfully completing the lateral velocity prediction task. In the zoomed-in section, it can be observed that the overall prediction curve of GWO-GPR is closer to the actual values compared to GPR. As shown in Table 1, the MSE of the GWO-GPR model is 4 orders of magnitude smaller than that of the GPR model.

Figure 9 shows the model prediction results for yaw angular velocity $r$ from the three different models. After approximately the 230th sample point in the test set, the yaw angular velocity generally exhibits a downward trend. The BP neural network likely falls into a local optimum, leading to reduced prediction accuracy. Both GPR and GWO-GPR produce results that closely match the actual values, demonstrating good prediction accuracy. The specific test set errors are detailed in Table 1.

Table 1: MSE of Predictions for   

<table><tr><td colspan="4">Different Models</td></tr><tr><td>Model</td><td>MSE(u)</td><td>MSE(v)</td><td>MSE(r)</td></tr><tr><td>BP</td><td>4.56e-03</td><td>3.48e-06</td><td>1.51e-04</td></tr><tr><td>GPR</td><td>8.07e-06</td><td>4.55e-07</td><td>4.32e-07</td></tr><tr><td>GWO-GPR</td><td>6.21e-10</td><td>3.96e-11</td><td>8.94e-11</td></tr></table>

# 4 Conclusion

In this paper, to comprehensively account for the factors affecting USV motion, wind interference was incorporated into the inputs of the USV motion model, followed by modeling and prediction. Addressing the issue that GPR's prediction accuracy in non-parametric motion modeling of USVs can be significantly reduced due to improper hyperparameter settings, a Grey Wolf Optimizer (GWO) was proposed to autonomously optimize the Gaussian hyperparameters for USV motion modeling and prediction. Simulations were conducted using real sea trial data from the "Jiuhang 750." The results show that the prediction accuracy of GWO-GPR significantly improves over GPR, providing a more accurate data foundation for speed information, which is crucial for USV path planning and collision avoidance. In the future, incorporating sea wave and wind data are performed to acquire more accurate motion modeling and prediction of USVs under different sea conditions.

# References

[1] F. Yang, Research on Ship Motion Modeling Method Based on Gaussian Process Regression, M.S. thesis, Wuhan Univ. of Technology, Wuhan, China, 2022.   
[2] W. Luo and Z. Zhang, Modeling of ship maneuvering motion using neural networks J. Mar. Sci. Appl., vol. 15, no. 4, pp. 426–432, 2016.   
[3] Y. Jiang, X. R. Hou, X. G. Wang, et al., Identification modeling and prediction of ship maneuvering motion based on LSTM deep neural network, J. Mar. Sci. Technol., pp. 1– 13, 2021.   
[4] H. W. He, Z. Wang, Z. J. Zou, et al., System identification based on completely connected neural networks for black-box modeling of ship maneuvers, in Advances in Guidance, Navigation and Control, Singapore: Springer, 2022, pp. 3951–3962.   
[5] M. Liu, G. Chowdhary, B. C. Da Silva, et al., Gaussian processes for learning and control: A tutorial with examples, IEEE Control Syst. Mag., vol. 38, no. 5, pp. 53–86, 2018.   
[6] J. Kabzan, L. Hewing, A. Liniger, et al., Learning-based model predictive control for autonomous racing, IEEE Robot. Autom. Lett., vol. 4, no. 4, pp. 3363–3370, 2019.   
[7] R. Qi, K. Zhang, J. Zhao, et al., Research on on-line self-calibration method for manipulators based on Gauss model and vision measurement, J. Mech. Eng., vol. 57, no. 5, pp. 63–71, 2021.   
[8] H. A. Langaker, Cautious MPC-Based Control with Machine Learning, M.S. thesis, Norwegian Univ. of Science and Technology (NTNU), 2018.   
[9] C. Mao, C. Pan, B. Yin, Y. Lu, and X. Xu, Prediction of ship navigation trajectory based on Gaussian process regression, Sci. Technol. Innov. Appl., no. 31, pp. 28–29, 31, 2017.   
[10] H. Rong, A. P. Teixeira, and C. G. Soares, Ship trajectory uncertainty prediction based on a Gaussian process model, Ocean Eng., vol. 182, pp. 499–511, 2019.   
[11] Y. Xue, Y. Liu, C. Ji, et al., System identification of ship dynamic model based on Gaussian process regression with input noise, Ocean Eng., vol. 216, p. 107862, 2020.   
[12] Y. Xue, Y. Liu, G. Xue, et al., Identification and prediction of ship maneuvering motion based on a Gaussian process with uncertainty propagation, J. Mar. Sci. Eng., vol. 9, no. 8, p. 804, 2021.   
[13] T. I. Fossen, Handbook of Marine Craft Hydrodynamics and Motion Control, Chichester, UK: John Wiley & Sons, 2011.   
[14] X. Zhang and X. Wang, Comprehensive review of grey wolf optimization algorithm, Comput. Sci., vol. 46, no. 3, pp. 30– 38, 2019.   
[15] S. Ding, et al., Nonparametric modeling of a high-speed USV at three speed regions based on Gaussian process regression with a hybrid kernel function, Ocean Eng., vol. 300, p. 1175, 2024.
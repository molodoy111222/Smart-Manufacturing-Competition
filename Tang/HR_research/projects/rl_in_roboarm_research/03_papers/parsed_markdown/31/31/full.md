# Optimization of PID Controller for Robotic Arm Tracking Using Particle Swarm Optimization and Deep Reinforcement Learning

Wan Faizura Wan Tarmizi   
Fakulti Teknologi Kejuruteraan   
Elektrik dan Elektronik   
Universiti Malaysia Pahang Al-Sultan   
Abdullah   
Kuantan Pahang, Malaysia   
wanfaizura@uctati.edu.my   
Fahmi Samsuri\*   
Fakulti Teknologi Kejuruteraan   
Elektrik dan Elektronik   
Universiti Malaysia Pahang Al -Sultan   
Abdullah   
Kuantan Pahang,Malaysia   
fahmi@umpsa.edu.my

\*Corresponding Author

Muhammad Luqman Muhd Zain   
Fakulti Teknologi Kejuruteraan   
(Elektrikal)   
University College TATI   
Kemaman, Terengganu,Malaysia   
m luqman@uctati.edu.my

Abstract- This paper proposes an optimized Proportional-Integral-Derivative (PID) controller for robotic arm trajectory tracking using a hybrid Particle Swarm Optimization and Deep Reinforcement Learning (PID-PSO-DRL） approach. PSO is employed for precise offline tuning of PID gains,while DRL enables adaptive, real-time adjustments to handle dynamic operating conditions and modeling uncertainties.The method was evaluated on a robotic arm performing multiple trajectory profiles and compared with baseline PID,PID-PSO,and PID-DRL controllers.Performance metrics included Root Mean Square Error (RMSE),Mean Absolute Error (MAE)，and Standard Deviation (STD).Experimental results show that the proposed hybrid controller significantly improves tracking accuracy,reduces steady-state errors,and enhances stability across all tested trajectories.The combination of PSO's global optimization capabilities and DRL's adaptive learning ensures robustness in variable environments,making the method suitable for precision robotics applications.

Keywords- PID Controller， Particle Swarm Optimization, Deep Reinforcement Learning, Robotic Arm, Trajectory Tracking, Optimization

# I．INTRODUCTION

Roboticarmsare vital for industrial automation, manufacturing, medicine, and education. Accurate trajectory tracking of robotic arms is important in applications where there is a need for high positional precision. One of the most widely used control methods is the proportional-integralderivative (PID) controller because it is easy to use and insensitive to changes.However, conventional PID controllers employ constant gains that may result in non-optimal performance under various operating conditions.

Previous studies have mentioned various enhancements to PID controllers for trajectory tracking. Vo et al.[1] designed a PID controller for a two-joint robot arm,and the control parameters were optimized and fine-tuned using genetic algorithms. The findings showed the effectiveness of this hybrid method.To further enhance robotic arm control, Gouda et al. [2] integrated a Fuzzy Logic Controller (FLC) with PID controllers.Various control techniques are used in industrial robotic arms,like fuzzy logic controllers, that perform better than traditional PID in the optimization of control signals, underlining the promise of hybrid approaches to enhanced performance in dynamic settings. Similarly, Guo and $\mathrm { X u }$ [3] combined traditional PID control with deep learning to enhance the tracking of the path of a robot arm.Based on this, the integration allowed intelligent systems that are flexible and adaptive to operate in highly complex environments.PID controllers are the most robust of the three, but have not been conditioned on other induction channels and suffer froma lack of generalization to unseen circumstances. While machine learning improves on this by allowing real-time tuneable to experience, it compromises problems with long training times andpoorinterpretability—unacceptablefordecision transparency in a myriad of applications.These studies are therefore investigating ways to speed up training and improve explainability in these systems.

In another study,El-Dalatony et al. [3] implemented a cascaded PID controller for trajectorytracking in a quadrupedal robot leg, achieving high accuracy across diverse trajectories and load conditions. Extending this approach, Azeez et al. [4] tuned PID controllers for 3-DOF manipulators usinganimproved Artificial Bee Colony algorithm, demonstrating higher optimization efficiency and robustness against disturbances and payload uncertainty.

The introduction of reinforcement learning (RL） has significantly advanced the complex trajectory tracking in robotics.Shah and Atul [5] enhanced robotic precision and flexibility by integrating deep learning with RL，enabling robots to acquire complex skills through trial-and-error learning. Their method addressed challenges such as sparse rewards and high-dimensional state spaces. Zhuang et al. [6] further optimized RL for manipulator inverse kinematics by proposing the MAPPO-IK algorithm, which employed a dualbranch network structure to improve convergence rates, path quality,and obstacle avoidance in real-time applications.

Mazhar et al.[7] emphasized robust control strategies such as PID and model predictive control, noting the importance of effective trajectory planning for managing uncertainties and disturbances. The adoption of deep reinforcement learning (DRL) for motion control is becoming increasingly prevalent. Quinones-Ramirez et al. [8] applied DRL to robot path planning in unknown environments, using Deep Q-Networks (DQN） with modified reward functions to improve agent behaviour and task performance in dynamic conditions.

In space robotics,Al Ali and Zhu [9] developed an RLbased control framework for manipulators, incorporating lightweight techniques for improved collision avoidance in dynamicspatial environments. Trainingundernoisy conditions enhanced system adaptability and robustness. Similarly，Ahmad et al. [1O] investigated RL for robot trajectory planning in dynamic environments, reporting significant improvements in task execution in complex scenarios-further demonstrating the growing applicability of RL in trajectory tracking tasks.

Calderon-Cordova et al.[11] highlighted the role of a DQN-based approach in enhancing robot autonomy, enabling robots to acquire optimal control strategies for task execution. They underscored the potential of future studies to investigate more advanced RL algorithms,aiming to expand robotic capabilities,particularly within high-dimensional state spaces.

TABLE I. SUMMARIES OF THE PREVIOUS STUDY   

<table><tr><td rowspan=1 colspan=1>Author,Year</td><td rowspan=1 colspan=1>ControlMethod</td><td rowspan=1 colspan=1>Advantages</td><td rowspan=1 colspan=1>Limitations</td></tr><tr><td rowspan=1 colspan=1>Vo et al.,2021</td><td rowspan=1 colspan=1>PID withGeneticAlgorithmoptimization</td><td rowspan=1 colspan=1>Improvedtrajectory trackingaccuracy viaoptimizedparameters</td><td rowspan=1 colspan=1>Limitedadaptability tovaryingconditions</td></tr><tr><td rowspan=1 colspan=1>ouda et al.,2022</td><td rowspan=1 colspan=1>Fuzzy LogicController(FLC)integratedwith PID</td><td rowspan=1 colspan=1>Outperformedconventional PIDin dynamicenvironments</td><td rowspan=1 colspan=1>Increasedsystemcomplexity</td></tr><tr><td rowspan=1 colspan=1>Guo,2023</td><td rowspan=1 colspan=1>PID combinedwith MachineLearning</td><td rowspan=1 colspan=1>Enhancedadaptability andflexibility incomplexenvironments</td><td rowspan=1 colspan=1>Long trainingtime andreducedinterpretability</td></tr><tr><td rowspan=1 colspan=1>El-Dalatony etal.,2023</td><td rowspan=1 colspan=1>Cascaded PIDforquadrupedalrobot leg</td><td rowspan=1 colspan=1>High accuracyacross variedtrajectories andloads</td><td rowspan=1 colspan=1>Limited generalization toother robot types</td></tr><tr><td rowspan=1 colspan=1>Azeez etal.,2023</td><td rowspan=1 colspan=1>PID tunedwithImprovedArtificial BeeColonyalgorithm</td><td rowspan=1 colspan=1>Better optimizationefficiency androbustness todisturbances</td><td rowspan=1 colspan=1>Requiresmetaheuristictuning</td></tr><tr><td rowspan=1 colspan=1>Shah&amp;Atul,2022</td><td rowspan=1 colspan=1>Deep RL withdeep learningintegration</td><td rowspan=1 colspan=1>Learned complexskills; improvedprecision andflexibility</td><td rowspan=1 colspan=1>Highcomputationalcost</td></tr><tr><td rowspan=1 colspan=1>Zhuang etal.,2022</td><td rowspan=1 colspan=1>MAPPO-IKalgorithm forinversekinematics</td><td rowspan=1 colspan=1>Fasterconvergence;improved pathquality andobstacle avoidance</td><td rowspan=1 colspan=1>Algorithmcomplexity mayhinder real-timeuse</td></tr><tr><td rowspan=1 colspan=1>Mazharetal.,2023</td><td rowspan=1 colspan=1>PID andModelPredictiveControl withtrajectoryplanning</td><td rowspan=1 colspan=1>Robust underuncertainty anddisturbances</td><td rowspan=1 colspan=1>Planningcomplexity inhigh-dimensionalspaces</td></tr><tr><td rowspan=1 colspan=1>inones-Ramirez etal., 2023</td><td rowspan=1 colspan=1>DRL withDQN andrewardmodifications</td><td rowspan=1 colspan=1>Improvedperformance inunknownenvironments</td><td rowspan=1 colspan=1>Reward designsensitivity</td></tr><tr><td rowspan=1 colspan=1>Al Ali &amp;Zhu,2024</td><td rowspan=1 colspan=1>RL-basedcontrol forspacemanipulators</td><td rowspan=1 colspan=1>Enhanced collisionavoidance; robustin noisy conditions</td><td rowspan=1 colspan=1>Limitedscalability to large systems</td></tr><tr><td rowspan=1 colspan=1>Ahmad etal.,2024</td><td rowspan=1 colspan=1>RL fortrajectoryplanning indynamicenvironments</td><td rowspan=1 colspan=1>Significant taskperformanceimprovement</td><td rowspan=1 colspan=1>Computationallyintensive</td></tr><tr><td rowspan=1 colspan=1>Calderon-Cordova etal.,2024</td><td rowspan=1 colspan=1>DQN-basedcontrol forautonomy</td><td rowspan=1 colspan=1>Enables optimalstrategy learning inhigh-dimensionalspaces</td><td rowspan=1 colspan=1>Potentialtraininginstability</td></tr></table>

The reviewed studies demonstrate significant progress in enhancing PID controllers for robotic trajectory tracking by integrating optimization algorithms, fuzzy logic,and machine learning techniques. However, there remains a research gap in achieving both high adaptability and real-time responsiveness while maintaining interpretability and robustness. While methods such as Genetic Algorithms, Artificial Bee Colony, and Fuzzy Logic improve performance under specific conditions, they cannot dynamically adapt in unpredictable environments. On the other hand, reinforcement learning (RL) and deep reinforcement learning (DRL) offer adaptability and flexibility but often face challenges such as long training times,computational overhead,and limited explainabilityfactors that hinder deployment in safety-critical applications. Furthermore,many studies focus on single or low-DOF manipulators,leaving a gap in solutions optimized for multi-DOF robotic arms that operate in dynamic and uncertain environments.

Toaddressthesechallenges， researchershave incorporated optimization algorithms and intelligent learning techniques for PID tuning [12],[13],[14],[15],[16]. Particle SwarmOptimization(PsO)isapopulation-based metaheuristic capable of efficiently searching for optimal PID parameters, while Deep Reinforcement Learning (DRL) offers adaptive and real-time gain adjustment through trialand-error learning. This paper proposes a hybrid PID-PSO-DRL controller that combines the global search capability of PSO with the adaptive refinement of DRL to enhance trajectory tracking performance in a robotic arm. The main contributions of this paper are as follows:

1．Development of a hybrid PID-PSO-DRL controller for trajectory tracking of a robotic arm.   
2.Performance evaluation against conventional PID and individually optimized PID controllers.   
3. Quantitative analysis using root mean square error (RMSE),mean absolute error (MAE)，and standard deviation (STD) as performance metrics.

# II.METHODOLOGY

# A. System Modelling

A five-degree-of-freedom (5-DOF) robotic arm kinematic model as shown in Figure 1 is implemented in MATLAB.

![](images/b0b5c1dc76f6d8ded80ec7f59f6626f18207b75c81a7ed2de9b1c7e3de7242bf.jpg)  
Fig.1．Kinematic model of Braccio Robotic Arm [17]

The dynamic model is described using the Denavit-Hartenberg (DH) parameters as shown in Table II and torque equations, ensuringaccuraterepresentation ofjoint movements and system inertia.

The Denavit-Hartenberg (D-H) parameter [18] of a 6 DOF robotic arm represents each joint as follows:

$\theta _ { i }$ (Joint angle) is the rotation about the $z _ { i - 1 }$ axis.   
$d _ { i }$ (Link offset) is the translation along the $z _ { i - 1 }$ axis.   
$a _ { i }$ (Link length) is the translation along the $x _ { i - 1 }$ axis.   
$\alpha _ { i }$ (Joint angle) is the rotation about the $x _ { i - 1 }$ axis.

TABLE II. DENAVIT HERTENBERG (DH) TABLE   

<table><tr><td rowspan=1 colspan=1>Joint (i)</td><td rowspan=1 colspan=1>0(degree)</td><td rowspan=1 colspan=1>d(mm)</td><td rowspan=1 colspan=1>a(mm)</td><td rowspan=1 colspan=1>α𝑖(degree)</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>d</td><td rowspan=1 colspan=1>a1</td><td rowspan=1 colspan=1>α1</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>d</td><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>a2</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>d</td><td rowspan=1 colspan=1>a3</td><td rowspan=1 colspan=1>a3</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>04</td><td rowspan=1 colspan=1>d4</td><td rowspan=1 colspan=1>a4</td><td rowspan=1 colspan=1>a4</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>05</td><td rowspan=1 colspan=1>d5</td><td rowspan=1 colspan=1>a5</td><td rowspan=1 colspan=1>α5</td></tr></table>

# B． PID Controller

The Proportional-Integral-Derivative (PID) controller is a widely used control system that is used to provide a robust framework for managing the operation of DC servo motors. It consisted of three (3) key components: the Proportional (P) term, which corrects the error between the desired and actual positions; the Integral (I) term, which eliminates steady-state error by integrating past errors; and the Derivative (D) term, which predicts future errors based on the rate of change, thereby reducing overshoot and improving system stability. The control law is given by:

$$
u ( t ) = K _ { P } e ( t ) + K _ { i } \int e ( t ) d t + K _ { d } \frac { d e ( t ) } { d t }
$$

where Kp.Ki, and Kd are proportional, integral,and derivative gains, respectively, and $\mathrm { e ( t ) }$ is the tracking error.

# C. PID-PSO Optimization

PSO is applied to determine the initial PID gains that minimize a cost function based on RMSE and overshoot. Each particle represents a set of PID parameters, and velocity and position updates are applied until convergence, as shown in Figure 2. The detail parameter of PSO is shown in Table III.

TABLE III. PsO PARAMETER   

<table><tr><td rowspan=1 colspan=1>Variable</td><td rowspan=1 colspan=1>Value</td><td rowspan=1 colspan=1>Description</td></tr><tr><td rowspan=1 colspan=1>nParticles</td><td rowspan=1 colspan=1>30</td><td rowspan=1 colspan=1>Swarm Size (Number of particles)</td></tr><tr><td rowspan=1 colspan=1>maxIter</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>Maximum number of iterations</td></tr><tr><td rowspan=1 colspan=1>c1</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>Cognitive Coefficient</td></tr><tr><td rowspan=1 colspan=1>c2</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>Social Coefficient</td></tr><tr><td rowspan=1 colspan=1>W</td><td rowspan=1 colspan=1>0.9</td><td rowspan=1 colspan=1>InertiaWeight</td></tr></table>

![](images/8d89506cdc56d225f50332932aabd5e988002a65c73a1faf4fdbe913ace212ad.jpg)  
Fig.2．Flowchart of PSO

Figure 3 shows the PID-PSO block diagram of a robotic arm.This structure improves traditional PID control by adaptivelyoptimizing itsparametersbased onthe performance feedback using PSO techniques.

![](images/df8ff586809d77a44690e6b91df0774b18369e92cf21f17bb02d19d3208479de.jpg)  
Fig.3．PID-PSO Block Diagram

# D. DRL-Based Adaptive Gain Adjustment

Figure 3 shows the_learning loop of a Deep Reinforcement Learning (DRL) agent.

![](images/afef91ec9829a27fe921996d3f275f629c58c4665e2bc863862bd3fde7b63fd5.jpg)  
Fig.4.Deep Reinforcement Learning Agent [19]

The agent observes the current state of the environment and feeds it into a Deep Neural Network (DNN), which uses its parameters $( \theta )$ to determine the best action based on a learned policy $\pi \theta ( s , a )$ . The selected action is then executed in the environment, which responds by transitioning to a new state and providing a reward that indicates how good the action was.The agent uses this reward to update its policy，gradually improving its decisions through repeated cycles of observing, acting,and learning.

Figure 5 illustrates the process of implementing Deep Reinforcement Learning (DRL） for optimization of the robotic arm. The process begins with the collection of previous data, which is used for model fitting to represent the system's behavior accurately.

![](images/21d5085f787e23e32680f7f113da4004d0d494b1bf06f08862f3068d13d8ca81.jpg)  
Fig.5．Process of implementing DRL

# III. RESULTS AND DISCUSSION

The results for a 5-DOF robotic arm at each joint are shown in Figures 5-8.The control methods used include fixed PID,adaptive PID-PSO，PID-DRL，and PID-PSO-DRL.

# A. Result ofFixed PID Controller

Figure 6 shows the results of the fixed PID controller for a 5-DOF robotic arm.The fixed PID is used as a reference for comparison with other controllers, regarding the performance metric value is shown in Table IV.

![](images/091026b42bae41f564b10ec766052c02f215915028df287525aec680ae35bec0.jpg)  
Fig.6．Result of Fixed PID

TABLE IV. PERFOMANCE METRIC OF FIXED PID CONTROLLER   

<table><tr><td rowspan=1 colspan=1>JOINTS</td><td rowspan=1 colspan=1>RME</td><td rowspan=1 colspan=1>MAE</td><td rowspan=1 colspan=1>STD</td></tr><tr><td rowspan=1 colspan=1>JoINT 1</td><td rowspan=1 colspan=1>5.2284</td><td rowspan=1 colspan=1>5.1076</td><td rowspan=1 colspan=1>1.1213</td></tr><tr><td rowspan=1 colspan=1>JOINT 2</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>JOINT 3</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>JOINT 4</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>JoINT 5</td><td rowspan=1 colspan=1>6.7222</td><td rowspan=1 colspan=1>6.5669</td><td rowspan=1 colspan=1>1.4417</td></tr></table>

# B. Results of Adaptive PID-PSO

Figure 7 shows the results of the PID-PSO compared to the fixed PID for a 5-DOF robotic arm. The results of PID-PSO are improved RMSE and MAE values for Joint 1 until Joint 5 (J1-J5) as shown in Table IV. However, the STD value is still higher compared to the fixed PID.Example results PID-PSO of Joint 1: RMSE $= 3 . 1 6 4 6$ ， $\mathrm { M A E } = 2 . 8 7 3 9$ ,and $\mathbf { S } \mathrm { T D } =$ 1.3301.

![](images/94180a41e28f145b0f83e3e4879f173dd875811b069da48ac89538cae028257c.jpg)  
Fig.7．Result of Adaptive PID-PSO

# C. Results of Adaptive PID-DRL

Figure 7 shows the results of the PID-DRL compared to the fixed PID for a 5-DOF robotic arm. The results of PID-DRL are improved RMSE,MAE,and STD values for all joints (J1-J5) as shown in Table IV.However, the values of RMSE and MAE are higher compared to the PID-PSO. Example the PID-PSO for Joint 2: RMSE $= 4 . 1 5 2 7$ ,MAE $=$ 4.059,and $\mathrm { S T D } = 0 . 8 7 9 3 2$

![](images/9136c9b9d106fb40d41649a9f623d683413a77dcf99a6064d6d98c0cef7638d8.jpg)  
Fig. 8.Result of Adaptive PID-DRL

# D.Results ofHybrid PID-PSO-DRL

Figure 8 shows the results of the PID-PSO-DRL compared to the fixed PID for a 5-DOF robotic arm. The results of PID-DRL are improved RMSE,MAE,and STD values for all joints $( J 1 - J 5 )$ as shown in Table IV.The results show RMSE,MAE,and STD values are decreased than other controllers.

![](images/4c78b238e8a6961bafdb45465564c4eab2efb8f045e54d6f2b6f93a0d462cc00.jpg)  
Fig.9．Result of Hybrid PID-PSO-DRL

TABLEV. PERFORMANCEMETRIC OFROBOTCARM TRACKING   

<table><tr><td rowspan=1 colspan=1>Control Method</td><td rowspan=1 colspan=1>Joints</td><td rowspan=1 colspan=1>RMSE</td><td rowspan=1 colspan=1>MAE</td><td rowspan=1 colspan=1>STD</td></tr><tr><td rowspan=5 colspan=1>Fixed PID</td><td rowspan=1 colspan=1>J1</td><td rowspan=1 colspan=1>5.2284</td><td rowspan=1 colspan=1>5.1076</td><td rowspan=1 colspan=1>1.1213</td></tr><tr><td rowspan=1 colspan=1>J2</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>J3</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>J4</td><td rowspan=1 colspan=1>3.3611</td><td rowspan=1 colspan=1>3.2834</td><td rowspan=1 colspan=1>0.7208</td></tr><tr><td rowspan=1 colspan=1>J5</td><td rowspan=1 colspan=1>6.7222</td><td rowspan=1 colspan=1>6.5669</td><td rowspan=1 colspan=1>1.4417</td></tr></table>

<table><tr><td rowspan=5 colspan=1>Adaptive PID-PSO</td><td rowspan=1 colspan=1>J1</td><td rowspan=1 colspan=1>3.1646</td><td rowspan=1 colspan=1>2.8739</td><td rowspan=1 colspan=1>1.3301</td></tr><tr><td rowspan=1 colspan=1>J2</td><td rowspan=1 colspan=1>2.0235</td><td rowspan=1 colspan=1>1.8755</td><td rowspan=1 colspan=1>0.76415</td></tr><tr><td rowspan=1 colspan=1>J3</td><td rowspan=1 colspan=1>2.0256</td><td rowspan=1 colspan=1>1.8721</td><td rowspan=1 colspan=1>0.77798</td></tr><tr><td rowspan=1 colspan=1>J4</td><td rowspan=1 colspan=1>2.0281</td><td rowspan=1 colspan=1>1.8668</td><td rowspan=1 colspan=1>0.79685</td></tr><tr><td rowspan=1 colspan=1>J5</td><td rowspan=1 colspan=1>4.0501</td><td rowspan=1 colspan=1>3.746</td><td rowspan=1 colspan=1>1.5485</td></tr><tr><td rowspan=5 colspan=1>Adaptive PID-DRL</td><td rowspan=1 colspan=1>J1</td><td rowspan=1 colspan=1>4.4359</td><td rowspan=1 colspan=1>4.3316</td><td rowspan=1 colspan=1>0.96094</td></tr><tr><td rowspan=1 colspan=1>J2</td><td rowspan=1 colspan=1>4.1527</td><td rowspan=1 colspan=1>4.059</td><td rowspan=1 colspan=1>0.87932</td></tr><tr><td rowspan=1 colspan=1>J3</td><td rowspan=1 colspan=1>2.5688</td><td rowspan=1 colspan=1>2.5077</td><td rowspan=1 colspan=1>0.56088</td></tr><tr><td rowspan=1 colspan=1>J4</td><td rowspan=1 colspan=1>4.1527</td><td rowspan=1 colspan=1>4.059</td><td rowspan=1 colspan=1>0.87932</td></tr><tr><td rowspan=1 colspan=1>J5</td><td rowspan=1 colspan=1>5.9296</td><td rowspan=1 colspan=1>5.7908</td><td rowspan=1 colspan=1>1.281</td></tr><tr><td rowspan=5 colspan=1>Hybrid PID-PSO-DRL</td><td rowspan=1 colspan=1>J1</td><td rowspan=1 colspan=1>3.0839</td><td rowspan=1 colspan=1>2.9585</td><td rowspan=1 colspan=1>0.87271</td></tr><tr><td rowspan=1 colspan=1>J2</td><td rowspan=1 colspan=1>1.7626</td><td rowspan=1 colspan=1>1.6914</td><td rowspan=1 colspan=1>0.49770</td></tr><tr><td rowspan=1 colspan=1>J3</td><td rowspan=1 colspan=1>1.7531</td><td rowspan=1 colspan=1>1.6807</td><td rowspan=1 colspan=1>0.50081</td></tr><tr><td rowspan=1 colspan=1>J4</td><td rowspan=1 colspan=1>1.7370</td><td rowspan=1 colspan=1>1.6718</td><td rowspan=1 colspan=1>0.47556</td></tr><tr><td rowspan=1 colspan=1>J5</td><td rowspan=1 colspan=1>3.9251</td><td rowspan=1 colspan=1>3.6753</td><td rowspan=1 colspan=1>1.11160</td></tr></table>

Overall， the results of the hybrid PID-PSO-DRL are improved over others.Table $\mathrm { I V }$ shows the performance metric of a 5-DOF robotic arm.The combination of PID controllers with optimization and learning techniques shows clear performance improvements compared to the fixed PID method. PID-PSO achieved around $3 9 - 4 0 \%$ improvement in RMSE across al joints, indicating more accurate tracking. PID-DRL showed mixed results,with improvements up to $2 3 . 5 7 \%$ for J3 but reductions in performance for J2 and J4, suggesting that DRL alone may be sensitive to certain joint dynamics.The hybrid PID-PSO-DRL method delivered the highest gains,with improvements ranging from $4 1 . 0 2 \%$ to $4 8 . 3 2 \%$ acrossall joints, showing that combining optimization with adaptive learning enables both stability and adaptability， resulting in superiortrackingaccuracy compared to fixed PID.

# IV.CONCLUSIONS

This study demonstrated that optimizing a PID controller using Particle Swarm Optimization (PSO) and Deep Reinforcement Learning (DRL） significantly improves robotic arm tracking performance.PSO provided precise parameter tuning，while DRL enabled adaptive, real-time adjustments to changing conditions. Experimental evaluation using RMSE,MAE,and STD confirmed that the hybrid PID-PSO-DRL approach achieved higher accuracy，reduced errors,and improved stability compared to both the baseline PID and individually optimized controllers.

For future work, this approach can be expanded to robotic arms with more degrees of freedom and tested in real-time applications with sensor fusion for better adaptability. Further research could explore alternative deep learning architectures, reduce computational demands for faster execution,and evaluate the method in more complex, dynamic environments to enhance precision and robustness.

# ACKNOWLEDGMENT

We would like to express our deepest gratitude to Universiti Malaysia Pahang Al-Sultan Abdullah (UMPSA Distinguished Research Grant: RDU233022) and University College TATI for providing exceptional research facilities that have greatly contributed to the success of this study. Their support and resources have been invaluable in advancing our research efforts.

[1] Q.-A. Vo et al., “PID Algorithm for Trajectory Tracking Control of Two-Link Robot Manipulator,”Research Inventy:International Journal of Engineering and Science,vol.8,no.3,pp.2319-6483, 2021.   
[2] mohamed gouda, fatma said,E. Elmoushi,and S.Abdelwahab, “Performance analysis and improvement of robot arms 5DOF using PID and fuzzy controllers:A comparative study,”Port-Said Engineering Research Journal,vol.0,no.0,pp.0-0,May 2022, doi: 10.21608/pserj.2022.132466.1177.   
[3] A．M.El-Dalatony,T.Attia,H. Ragheb,and A.M.Sharaf, “Cascaded PID Trajectory Tracking Control for Quadruped Robotic Leg,”International Journal of Mechanical Engineering and RoboticsResearch,vol．12,no.1,pp.40-47,Jan.2023,doi: 10.18178/ijmerr.12.1.40-47.   
[4] M.I.Azeez, A.M.M. Abdelhaleem, S. Elnaggar,K.A.F.Moustafa, and K.R.Atia,“Optimization of PID trajectory tracking controller for a 3-DOF robotic manipulator using enhanced Artificial Bee Colonyalgorithm,”Sci Rep，vol．13，no．1，Dec.2023,doi: 10.1038/s41598-023-37895-3.   
[5] N.Shah and S.N. Atul,“Deep Reinforcement Learning in Robotics,” 2022. [Online]. Available: https://www.researchgate.net/publication/368535382   
[6] M. Zhuang, G.Li,and K. Ding,“Design and Simulation Analysis of Trajectory Planning Algorithm for 6-DoF Manipulator Based on Deep Learning,”Mobile Information Systems,vol.2022,2022,doi: 10.1155/2022/8715036.   
[7] A.Mazhar,A. Tanveer,M. Izhan,and M. Z. T.Khan,“Robust Control Approachesand Trajectory Planning Strategiesfor Industrial Robotic Manipulators in the Era of Industry 4.0:A Comprehensive Review,” Engineering Proceedings,vol. 56,no.1, 2023,doi: 10.3390/ASEC2023-15330.   
[8] M. Quiniones-Ramirez,J. Rios-Martinez,and V. Uc-Cetina,“Robot path planning using deep reinforcement learming,”2023. [Online]. Available: htps://gazebosim.org/home   
[9] A. Al Ali and Z. H. Zhu,“Reinforcement learning for path planning of free-floating space robotic manipulator with collision avoidance and observation noise,’Frontiers in Control Engineering,vol.5, May 2024,doi: 10.3389/fcteg.2024.1394668.   
[10] O.Ahmad, Z. Hussain,and H. Naeem,“Trajectory Planning of Robotic Manipulator in Dynamic Environment Exploiting DRL,” Mar.2024,[Online].Available:http://rxiv.org/abs/2403.16652   
[11] C.Calderon-Cordova，R. Sarango，D.Castillo，andV. Lakshminarayanan,“A Deep Reinforcement Learning Framework for Control of Robotic Manipulators in Simulated Environments," IEEEAccess,vol.12，pp.103133-103161，2024，doi: 10.1109/ACCESS.2024.3432741.   
[12] H.A.R.Akkar and S. Q.G.Haddad,“Design Stable Controllr for PUMA 560 Robot with PID and Sliding Mode Controller Based on PSO Algorithm,” International Journalof Intelligent Engineering andSystems，vol.13，no.6,pp.487-499，2020，doi: 10.22266/ijies2020.1231.43.   
[13] O. M.Omisore,T. O.Akinyemi, W.Duan, W. Du,and L. Wang, “A Novel Sample-Efficient Deep Reinforcement Learning with Episodic Policy Transfer forPID-Based Control in Robotic Catheter System,”in IEEE International Conference on Robotics and Biomimetics，ROBIO，Institute of Electrical and Electronics Engineers Inc., 2024, pp. 2068-2073. doi: 10.1109/ROBIO64047.2024.10907735.   
[14] D.A. Souza,J.G.Batista,L.L.N.dos Reis,and A.B.S. Junior, “PID controller with novel PSO applied to a joint of a robotic manipulator,”Aug.O1,2021,Springer Science and BusinessMedia Deutschland GmbH.doi: 10.1007/s40430-021-03092-4.   
[15] G.Wu,P. Zhang,J. Zhang,A.Ma,and W. Xu,“End-Effector Impedance Control of Robotic Arm Based on Enhanced Neural Network RBF-PID-PSO,”in Proceedings-2023 2nd International Conference onArtificial Intellgence,Human-Computer Interaction and Robotics,AIHCIR 2023,Institute ofElectrical and Electronics Engineers Inc., 2023, pp. 357-364. doi: 10.1109/AIHCIR61661.2023.00063.   
[16] M.D.Nguyen, M.T. Ngo,H. Do Quang,and N.D.Phuong, “Reinforcement Learning-Based Trajectory Control for Mecanum Robot with Mass Eccentricity Considerations,”Journal of Robotics and Control (JRC)，vol．5,no.5,pp．1436-1443,2024,doi: 10.18196/jrc.v5i5.22148.   
[17] Rowan,“manual braccio robotic arm,”hackster.io,Aug.29,2021. Accessed: May 27, 2025. [Online]. Available: https://www.hackster.io/rpatterson/arduino-tinkerkit-braccio-robotarm-kinematics-la8303   
[18] J.J.Craig,P.Prentice,and P.P.Hall,“Introduction to Robotics Mechanics and Control Third Edition,”2005.   
[19] H.Kabir,M.L.Tham,and Y.C.Chang,“Twin Delayed DDPG based Dynamic Power Allocation for Mobility in IoRT,”Journal of Communications Software and Systems,vol.19,no.1,pp.19-29, 2023,doi: 10.24138/jcomss-2022-0141.
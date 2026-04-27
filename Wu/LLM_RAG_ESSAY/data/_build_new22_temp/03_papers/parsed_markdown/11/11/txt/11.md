# Adaptive PID gain-scheduling for 3D smart quadrotor flight controller

Wassim Arfa   
Departement of Electrical Engineering   
Ecole Nationale d’Ingénieurs de   
Carthage   
University of Carthage   
Tunis, Tunisia   
wassimarfa3@gmail.com   
Chiraz Ben Jabeur   
Departement of Electrical Engineering   
Institue Supérieur d’Informatique   
University of Tunis-Manar   
Ariana, Tunisia   
chiraz.benjabeur@uvt.tn   
Yassine Faleh   
Departement of Electrical Engineering   
Ecole Nationale Supérieur d’Ingénieurs   
de Tunis   
University of Tunis   
Tunis, Tunisia   
yassine_faleh@yahoo.com   
Hassene Seddik   
Departement of Electrical Engineering   
Ecole Nationale Supérieur d’Ingénieurs   
de Tunis   
University of Tunis   
Tunis, Tunisia   
hassene.seddik@uvt.tn

Abstract—Even though the PID controller has proven effective in maintaining the stability of drones, this study observes that it still takes a significantly extended period to complete tasks. This timing issue is addressed in this study, along with a performance evaluation of PID controller gains for angle control of drones. The primary objective is to optimize the PID gains to enhance the drone's performance in terms of speed, accuracy, and stability. The proposed solution, named the adaptive PID flight controller, is designed to control the altitude dynamics of a UAV. To achieve this, the study applies a comparative methodology on three levels. Firstly, a single PID controller is applied to all three angles. Secondly, two PID controllers are used for the three angles; one controls the Pitch and Roll angles, and the other is dedicated to the Yaw angle. Finally, three PID sub-controllers are applied to each angle (Pitch, Roll, and Yaw).

The comparative analysis aims to identify the PID controller configuration that best optimizes drone angle control, leading to improved stability, responsiveness, and accuracy during flight. Indeed, comparing these findings to previous research, the proposed adaptive PID flight controller, which has not been previously introduced, demonstrates its innovation and effectiveness in the field.

Keywords—Angle control, Optimization, PID control, Controller, Simulation

# I. INTRODUCTION

Quadcopters have gained significant interest among researchers due to their ability to perform tasks that would otherwise be hazardous for humans. These Unmanned Aerial Vehicles (UAVs) are equipped with four rotors arranged in a cross-like configuration [1][2]. They enable them to hover, take off, land, and maneuver effectively. Hence, the versatility and maneuverability of quadcopters have led to their widespread use in various industries [3][4].

Indeed, quadcopters are no longer limited to military missions; they are now widely utilized in civilian, research, and commercial domains. They may as well include inspection of nuclear reactors, fire safety surveillance, inspection of power lines, law enforcement agencies, in addition to investigations in military and agricultural services [5].

Precising angles of control is essential for the stable flight and accurate manoeuvring of drones in various applications. PID (Proportional-Integral-Derivative) controllers have been widely applied to angle control due to their simplicity and effectiveness. However, the performance of PID controllers heavily relies on the proper selection and tuning of the gains derived from angle control [6]. A previous research by Ashfaq Ahmad Mianet (2008) proposed a nonlinear model and control algorithm for a 6-Degree-of-Freedom (DOF) quadcopter [7]. The model was derived from the Newton-Euler protocol, incorporating dynamics and electric motors' aerodynamic coefficients. Shortly after, Jun Li (2011) presented a model that examines a quadcopter's dynamic response and PID control algorithm. Furthermore, Rabii Fessi (2019) presented a controller design for a quadcopter based on swarm optimisation [8].

It is worthy to note that this current research faced certain challenges such as overshoot and time delays in reaching the prescribed value. In order to address this convenience, this study suggests a solution based on three PID controllers, each dedicated to control a specific angle. A comparative analysis is conducted between this approach and previous applied methods. The first method relies on a single PID controller to control all three angles simultaneously. The second method utilizes two PID controllers, one controls the Pitch and Roll angles, the other controls the Yaw angle. The third and most effective method relies on three PID controllers to control each an angel simultaneously.

The performance of these different PID controller configurations is evaluated and compared in terms of stability, accuracy tracking, and disturbance avoidance. By conducting simulations under noise-free conditions, we can successfully isolate the effects of the PID controllers and determine the optimal PID gains for each angle. To achieve this purpose, various comparative techniques are applied notably the Genetic Algorithms (GA) [9], the Crow Search Algorithm (CSA) [10], Particle Swarm Optimization (PSO) [11], Ziegler-Nichols (ZN), Harmony Search Algorithm (HSA) [12], and Water Cycle Algorithm (WCA) [13]. To ensure a rigorous analysis, the specific details of these comparative techniques will be further elaborated in section 5, TABLE VI. and TABLE VII.

The findings of this study provide valuable insight into the selection and tuning of PID gains for optimal angle control in drone applications. They equally achieve remarkable results in terms of the stability and manoeuvrability of drones by improving the control system's performance. Ultimately, this research represents a step forward into the enhancement and optimization of drones in a wide range of applications that require precise angle control.

The outline of this paper proceeds with section two that is dedicated to the mathematical model based on Newton-Euler. This section highlights the main configuration of this theory in relation to the dynamic model. The next section presents and explains the three methods that will be applied afterwards to the control of the drone. Section four focuses on the simulation and optimization of these PID gains in the drone. It is proved that precise tuning of the PID controller parameters is highly important to achieve optimal performance in terms of stability, responsiveness, and control accuracy. The paper closes with the main findings and discussion presented in section 5. The three adaptive PID controllers reach a higher level of speed, accuracy, and stability than any other previous method.

# II. A SINGLE PID CONTROLLER OPTIMIZATION

Fig.1. shows that the PID Controller block receives a setpoint value corresponding to the desired goal of the drone, such as altitude, velocity, or position. It compares this setpoint to a current measurement (error) of the drone and generates an output command based on the PID’s proportional, integral, and derivative terms.

The output of the PID Controller is then sent to the Drone Controller, which interprets the command to adjust various control variables of the drone, such as motor speed and tilt angles.

Finally, the output of the drone Controller is transmitted to the drone sensors which, in their turn, make the necessary adjustments to achieve the defined goal.

The PID controller uses the proportional term to directly respond to the current error, the integral term to accumulate past errors and correct persistent ones, and the derivative term to anticipate future errors and react accordingly. This allows for a gradual adjustment of the output command to reach and maintain the desired setpoint [14].

![](images/0485c8dede32539cc38be06dbd8e9c3392abbe9a6344d529c0bcbc0ddb101f95.jpg)  
Fig.1. Control system for a single PID

To simplify the control system and reduce complexity, a single PID controller can be utilized to regulate all three angles of the drone. This integrated approach enables a coordinated drone orientation control along multiple axes.

The PID designated to control the three angles combines the errors between the desired angles and the current angles of the drone.

By using a single PID controller for the three angles, the control system achieves synchronized control of the drone's orientation. This coordinated control enables smooth transitions between different manoeuvres and enhances overall stability during the flight. Additionally, it simplifies the tuning process as a single set of gains can be adjusted to optimize the performance of all three angles simultaneously.

It is important to note that selecting appropriate PID gains for the single controller is crucial in achieving the desired control performance. The gains should be carefully tuned to strike a balance between stability and responsiveness. This ensures accurate tracking of the desired angles while minimizing oscillations or overshoots in the control system’s response.

# A two pid controller optimization

As we can observe in Fig.2., the control system for the drone consists of two PID blocks, PID 1 and PID 2, responsible for controlling different aspects of the drone’s movements.

PID 1 is specifically designed to control the roll and pitch of the drone. It receives a setpoint value that represents the desired angle for both. The setpoint is compared to the current measurement of the drone's roll and pitch angles (error). Based on this error, PID1 generates an output command that is then sent to the drone controller which interprets this command and adjusts the appropriate motor to modify the roll and pitch angles of the drone.

PID 2, on the other hand, focuses on controlling the yaw or heading of the drone. Similarly to PID 1, PID 2 receives a setpoint value that represents the desired angle which it compares to the current measurement of the drone's yaw angle (error) and then generates an output command. The drone controller receives this command to adjust the relevant motors thus enabling the rotation around the vertical axis and controlling the drone’s yaw.

By working in tandem, these two PID controllers regulate the drone's movements in all three axes (roll, pitch, and yaw). Each PID controller exercises proportional, integral, and derivative control to adjust the output command and maintain the drone in the desired position.

![](images/4e71b861c2f9143fbef49d0b6b8176c4cd27a8a309a95d3b49e056a0daa2009b.jpg)  
Fig.2. Control system with two PID controllers

By means of these PID controllers, the drone can precisely control its theta and phi couple angles to maintain stable flight and accurate maneuverability. The separate PID controller for psi allows the independent control of the drone's yaw motion, enabling efficient changes in direction and orientation.

The adjustment of PID gains is indispensable to optimize the performance of each controller and ensure a balance between stability, responsiveness, and tracking accuracy.

The selection and fine-tuning of appropriate gains are influenced by a number of factors such as the drone's dynamics and desired control performance besides external conditions such as wind disturbances.

In Fig.3, the first PID controller is dedicated to controlling the roll angle. It compares the desired roll angle (setpoint) value to that of the current measurement, calculates the error, and generates an output command. This command is then transmitted to the drone controller which adjusts the appropriate motors to achieve the desired angle.

Similarly to the first PID controller, PID 2 is responsible for controlling the pitch angle. It compares the desired pitch angle (setpoint) to that of the current measurement, calculates the error, and generates an output command. This output command is sent to the drone controller which adjusts the motors to perform pitch movements and achieve the desired angle.

The third PID controller, PID 3, focuses on controlling the yaw angle (heading) of the drone. It operates similarly to PID 1 and PID 2 but is dedicated to the yaw axis. PID 3 compares the desired yaw angle (setpoint) to the current measurement of the drone's yaw angle, calculates the error, and generates an output command. This command is then transmitted to the drone controller which adjusts the motors to perform rotations around the vertical axis, and reach the desired angle.

These three PID controllers work together to regulate the drone's movements in the three axes (roll, pitch, and yaw) based on the defined setpoints. Each PID utilizes the principles of proportional, integral, and derivative control to adjust the output command and maintain the drone in the desired position.

![](images/6aef5bbdf948e937555390c41ab0bfb66b32870685798b090b0bf7c31e4e807b.jpg)  
Fig.3. Control system with three PID controllers

# IV. SIMULATION MODEL

In this section, simulation and experimental results are provided to evaluate the performance of the proposed PID controller design in the light of the several obtained gains. The next part presents a simulation of our control approach as applied to the quadcopter dynamic model.

The selected model brings the drone to an equilibrium state characterized with constant or zero translation coordinates and orientation angles. To achieve this goal, the PID control is adopted as the main control technique; it determines the control parameters for each coordinate.

To account for the digital control of the quadcopter, we decided to design a discrete controller using MATLAB, based on the non-linearity of the system. The previous section and the current one give insight into the discretization of the system that was performed with the PID controller design based on simplified assumptions.

# A. Model presentation andparameters

Fig. 4. illustrates the complete architecture of the quadcopter simulation model in MATLAB. The model considers the quadcopter as a rigid body with a constant mass and symmetric geometry aligned with the principal axis of inertia, in a plus $( + )$ configuration. The motors are depicted in two different colors to indicate the required synchronization that ensures the stability of the drone on the yaw axis.

TABLE I lists the different parameters applied in the simulations. We used the physical parameters of the quadcopter for the simulation tests as initial conditions in the quadcopter's dynamic model. Besides, an adaptive control is developed to regulate the quadcopter's rotational dynamics.

![](images/4ea621e65d512eb3f3c19103489f2419c5bb2bf1662b85095e08110ee57e4fa0.jpg)  
Fig. 4. Quadcopter model

TABLE I. PARAMETERS USED IN THE QUADCOPTER'S DYNAMIC MODEL   

<table><tr><td rowspan=1 colspan=1>Symbol</td><td rowspan=1 colspan=1>Description</td><td rowspan=1 colspan=1>Value</td><td rowspan=1 colspan=1>Unit</td></tr><tr><td rowspan=1 colspan=1>G</td><td rowspan=1 colspan=1>Acceleration due to gravity</td><td rowspan=1 colspan=1>9.81</td><td rowspan=1 colspan=1>m.s-2</td></tr><tr><td rowspan=1 colspan=1>mt</td><td rowspan=1 colspan=1>Weight of the motor andpropellers</td><td rowspan=1 colspan=1>0.084</td><td rowspan=1 colspan=1>kg</td></tr><tr><td rowspan=1 colspan=1>mq</td><td rowspan=1 colspan=1>Mass of the Quadrotor</td><td rowspan=1 colspan=1>0.742</td><td rowspan=1 colspan=1>kg</td></tr><tr><td rowspan=1 colspan=1>At</td><td rowspan=1 colspan=1>The thickness of the arms</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>m</td></tr><tr><td rowspan=1 colspan=1>rp</td><td rowspan=1 colspan=1>The radius of the propeller</td><td rowspan=1 colspan=1>0.127</td><td rowspan=1 colspan=1>m</td></tr><tr><td rowspan=1 colspan=1>Lq</td><td rowspan=1 colspan=1>Length of the quadcopterarms</td><td rowspan=1 colspan=1>0.295</td><td rowspan=1 colspan=1>m</td></tr><tr><td rowspan=1 colspan=1>Jx=Jy</td><td rowspan=1 colspan=1>Moment of inertia around the xand yaxis</td><td rowspan=1 colspan=1>0.0163</td><td rowspan=1 colspan=1>kg.m2</td></tr><tr><td rowspan=1 colspan=1>Jz</td><td rowspan=1 colspan=1>Moment of inertia around the z-axis</td><td rowspan=1 colspan=1>0.0326</td><td rowspan=1 colspan=1>kg.m2</td></tr><tr><td rowspan=1 colspan=1>F1,F2,F3,F4</td><td rowspan=1 colspan=1>Motors of quadcopter</td><td rowspan=1 colspan=1>■</td><td rowspan=1 colspan=1>=</td></tr></table>

In this section, we conducted several flight simulations to test the performance of our control approach.

In the first test, we generated a single PID controller for the three angles Pitch, Roll and Yaw. We carefully selected appropriate gains after multiple attempts. We also examined the evolution of $( \vec { \tt X } , \vec { \tt Y } , \vec { \sf Z } )$ according to the desired trajectories. This simulation allowed to assess the performance of the control approach.

The second test involved simulating our drone with two PID controllers. The first was responsible for controlling the Pitch and Roll angles, while the second controls the Yaw angle. We validated the performance of our control approach by tracking more complex trajectories, including those with non-zero derivatives. Finally, we added a third PID controller for the theta angle to check the robustness of our control approach.

Throughout these simulations, we analyzed various performance metrics, such as tracking errors, settling time, and stability, to follow up with the effectiveness and reliability of our control approach.

TABLE II. lists the initial conditions used for the three simulations. The conditions include the initial linear and angular positions.

TABLE II. THE INITIAL CONDITIONS FOR SIMULATIONS   

<table><tr><td rowspan=1 colspan=1>Angles</td><td rowspan=1 colspan=1>Scenario 1</td><td rowspan=1 colspan=1>Scenario 2</td></tr><tr><td rowspan=1 colspan=1>X</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>π2</td></tr><tr><td rowspan=1 colspan=1>Y</td><td rowspan=1 colspan=1>π2</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>Z</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>0</td></tr></table>

TABLE III. shows the lists of parameters used in the simulation tests:

TABLE III. THE PARAMETERS USED IN THE SIMULATION TESTS   

<table><tr><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>Simulation time</td><td rowspan=1 colspan=1>10 seconds</td></tr><tr><td rowspan=1 colspan=1>Trajectory type</td><td rowspan=1 colspan=1>Third-orderpolynomial</td></tr><tr><td rowspan=1 colspan=1>Initial conditions</td><td rowspan=1 colspan=1>Positions,velocities,accelerations</td></tr><tr><td rowspan=1 colspan=1>Added noise</td><td rowspan=1 colspan=1>None</td></tr></table>

# B. Scenario 1 analysis

In this flight simulation, we conducted tests to demonstrate the theoretical performance of the control approach.

In the first simulation test, we selected the PID controller parameters and performed the simulation to observe the behaviour of our control approach. The objective of this initial test was to determine the role of the control function in maintaining a bounded total thrust force.

The optimal PID controller parameter gains were selected after multiple tests in TABLE IV.

TABLE IV. OPTIMAL PARAMETERS FOR SCENARIO 1   
Fig. 5. illustrates the tracking of the desired trajectory by the Quadrotor during the flight simulation. It can be observed that the Quad-rotor accurately follows the trajectory despite a slight initial error on all three axes.   

<table><tr><td rowspan=2 colspan=1>Angles</td><td rowspan=1 colspan=1>1 PIDcontroller</td><td rowspan=1 colspan=2>2 PID controllers</td><td rowspan=1 colspan=3>3 PID controllers</td></tr><tr><td rowspan=1 colspan=1>All 3angles</td><td rowspan=1 colspan=1>Pitch andRoll</td><td rowspan=1 colspan=1>Yaw</td><td rowspan=1 colspan=1>Pitch</td><td rowspan=1 colspan=1>Roll</td><td rowspan=1 colspan=1>Yaw</td></tr><tr><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>10.5</td><td rowspan=1 colspan=1>111.5</td><td rowspan=1 colspan=1>9</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>14</td></tr><tr><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>19.1</td><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>14.5</td><td rowspan=1 colspan=1>8</td></tr><tr><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>0.4</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.3</td></tr></table>

The concluding remarks are the same for the pitch, roll, and yaw angles. In fact, the perturbation is minimal with three controllers. It increases when using two controllers. However, it becomes even more significant and unavoidable with one PID controller.

Indeed, these observations prove the importance of multiple PID controllers to significantly help improve stability, reduce disturbances, and minimize angle errors in different directions.

Fig. 5. demonstrates the advantage of employing a distributed control system that can effectively handle the control of multiple angles and enhance the overall performance of the drone.

![](images/b3f9aa7a2f3dcb6753b3327a376f9beeb26147af38a1a2657a11b3d389031221.jpg)  
Fig. 5. (A) shows the pitch angles optimized for the 3 methods; (B) shows the roll angles optimized for the 3 methods; (C) shows the yaw angles optimized for the 3 methods

# C. Scenario 2 analysis

The optimal PID controller parameter gains were selected after multiple tests in TABLE V.

TABLE V. OPTIMAL PARAMETERS FOR SCENARIO 2   

<table><tr><td rowspan=2 colspan=1>angles</td><td rowspan=1 colspan=1>1 PIDcontroller</td><td rowspan=1 colspan=2>2 PID controllers</td><td rowspan=1 colspan=3>3 PID controllers</td></tr><tr><td rowspan=1 colspan=1>All3angles</td><td rowspan=1 colspan=1>PitchandRoll</td><td rowspan=1 colspan=1>Yaw</td><td rowspan=1 colspan=1>Pitch</td><td rowspan=1 colspan=1>Roll</td><td rowspan=1 colspan=1>Yaw</td></tr><tr><td rowspan=1 colspan=1>Kp</td><td rowspan=1 colspan=1>9</td><td rowspan=1 colspan=1>89</td><td rowspan=1 colspan=1>9</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>110</td><td rowspan=1 colspan=1>14</td></tr><tr><td rowspan=1 colspan=1>Kd</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>14.5</td><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>15</td><td rowspan=1 colspan=1>7.1</td></tr><tr><td rowspan=1 colspan=1>K</td><td rowspan=1 colspan=1>0.4</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.3</td></tr></table>

As can be observed in Fig. 6., when we applied an initial condition on the $( \vec { \mathrm { X } } , \vec { \mathrm { Y } } , \vec { \mathrm { Z } } )$ axes $( \textstyle { \frac { \pi } { 2 } } , 0 , 0 )$ , we found out results similar to those mentioned earlier.

Equally for the pitch, roll, and yaw angles, the drone stabilizes faster when using three PID controllers. However, it takes more time with two controllers, and even longer with just one. This confirms the advantage of using several PID controllers to achieve faster stabilization and better pitch angle performance. In other words, the more of a controller we use the better, steadier, and faster stabilization we achieve.

![](images/e9b1ccadbae61a9cef73fb6965f222d9b84077cc827d24328375ce5737027605.jpg)  
Fig. 6.(A) shows the pitch angles optimized for the 3 methods; (B) shows the roll angles optimized for the 3 methods; (C) shows the yaw angles optimized for the 3 methods

# V. FINDINGS AND DISCUSSION

This comparative study aimed at optimizing PID gains; it compared the effectiveness of our approach that uses an improved PID controller to other methods such Genetic Algorithms (GA) [9], the Crow Search Algorithm (CSA) [10], Particle Swarm Optimization (PSO) [11], Ziegler-Nichols (ZN) tuning method. The selected criteria are time stabilization and the optimal PID gains.

For each approach, we compared our simulations to the results proposed by Sheta, Alaa et al [15]. The simulations allowed to measure and compare the obtained stabilization times.

In the current developed approach, we achieved a stabilization time between 2 and 3 seconds, while the other approaches resulted in longer times.

The results are presented in TABLE VI, providing a clear visual representation of the performance of the approaches.

TABLE VI. THE PERFORMANCE OF THE APPROACHES IN SECONDS /S  

<table><tr><td rowspan=1 colspan=1>Angles</td><td rowspan=1 colspan=1>1PID</td><td rowspan=1 colspan=1>2PID</td><td rowspan=1 colspan=1>3PID</td><td rowspan=1 colspan=1>ZN</td><td rowspan=1 colspan=1>PSO</td><td rowspan=1 colspan=1>CSA</td><td rowspan=1 colspan=1>GA</td></tr><tr><td rowspan=1 colspan=1>Roll</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>0.5</td><td rowspan=1 colspan=1>1.5</td><td rowspan=1 colspan=1>50</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>20</td></tr><tr><td rowspan=1 colspan=1>Pitch</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>1.5</td><td rowspan=1 colspan=1>1.5</td><td rowspan=1 colspan=1>40</td><td rowspan=1 colspan=1>25</td><td rowspan=1 colspan=1>40</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>YaW</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>80</td><td rowspan=1 colspan=1>40</td><td rowspan=1 colspan=1>80</td><td rowspan=1 colspan=1>17</td></tr></table>

We have thoroughly analyzed the obtained results. We examined the specific techniques used in each approach, and highlighted the differences that could explain the variations in stabilization time.

The developed approach involved a manual tuning method for the PID gains, while the other approaches utilized automated gain tuning methods. We emphasized the advantages of our approach in terms of shorter stabilization time, indicating better responsiveness and greater agility of the drone.

Considering the stability of the optimal PID gains, we evaluated the approaches’ ability to maintain drone stability under various flight circumstances including the initial conditions and any possible disturbances. We found out that our approach successfully maintained adequate stability of the optimal PID gains, whereas the other approaches exhibited some sensitivity to disturbances, resulting in longer stabilization times.

Building upon the work of Rabii Fessi (2019), this study presents a comparative analysis of various control methods for quadcopter stabilization, with a particular emphasis on disturbance rejection in the yaw plane. As we can see in TABLE VII., our proposed approach leverages an improved PID controller, aiming to achieve superior time stabilization and optimal PID gain tuning for the yaw angle. The study rigorously evaluates the performance of several algorithms, including PSO, PSO-LN, PSO-gbest1, Harmony Search Algorithm (HSA) [12], and Water Cycle Algorithm (WCA) [13], against these key criteria. This systematic examination aims to discern the relative effectiveness and trade-offs of each method in securing stable and responsive quadcopter control in the yaw plane. The findings not only illuminate the strengths and limitations of our proposed method but also contribute to a broader understanding of the comparative performance landscape for diverse control algorithms within the context of quadcopter dynamics.

TABLE VII. THE PERFORMANCE OF THE APPROACHES IN SECONDS FORYAW ANGLE (S)  

<table><tr><td rowspan=1 colspan=1>Ang</td><td rowspan=1 colspan=1>1 PIDContr</td><td rowspan=1 colspan=1>2 PIDContr</td><td rowspan=1 colspan=1>3 PIDContr</td><td rowspan=1 colspan=1>PSO</td><td rowspan=1 colspan=1>PSO-LN</td><td rowspan=1 colspan=1>PSO-gbest1</td><td rowspan=1 colspan=1>HSA</td><td rowspan=1 colspan=1>WCA</td></tr><tr><td rowspan=1 colspan=1>Yaw</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>9.7</td><td rowspan=1 colspan=1>9.7</td><td rowspan=1 colspan=1>8.6</td><td rowspan=1 colspan=1>9.7</td><td rowspan=1 colspan=1>9.7</td></tr></table>

# VI. CONCLUSION

Stability, accuracy, and speed are key components to the control of drone. Even though the PID controller maintains these elements, this study suggests and proves that the performance can be further enhanced and the tuning can be further refined. After conducting a comparative analysis between the suggested PID adaptive controller and previous methods, this study successfully reaches and demonstrates its major objective. The PID controller was divided into three sub-controllers, each responsible for controlling a specific angle (roll, pitch, and yaw) of the quadrotor. Indeed, this division allowed to remarkably improve the overall performance of the control model.

By assigning a sub-controller to each Euler angle, we were able to further fine-tune the control and adjust the parameters more specifically for each angle. This allowed for a better control adaptation to the specific characteristics of each angle and contributed to improved trajectory tracking accuracy.

This division also helped reduce interactions between the different control components. By isolating the angles and applying specific control to each sub-controller, we were able to minimize the undesired coupling effects between the angles, resulting in better stability and overall improvement in the control model performance.

While the suggested model can be a valuable addition to the field, it opens up to new studies on better performing controllers of the drone. For future research, the application of Kalman filter and the Active Disturbance Rejection Controller (ADRC) can be further tuned to reach an effectively higher level of stability of the drone.

# ACKNOWLEDGMENT

The authors would like to thank all participants who took part in this research and made this study possible. Special thanks go to the University of Carthage for supporting this research.

# REFERENCES

[1] C. e. S. H. BEN JABEUR, «Neural networks on-line optimized PID controller with wind gust rejection for a quad-rotor,» International Review of Applied Sciences and Engineering,, vol. 5, $\mathrm { n } ^ { \circ } ~ \% 1 5$ , pp. 168-177, 2021.   
[2] H. B. J. C. e. S. H. BATTI, «Autonomous smart robot for path predicting and finding in maze based on fuzzy and neuro‐Fuzzy approaches,» Asian Journal of Control, vol. 23, $\mathrm { n } ^ { \circ } \% 1 1$ , pp. 3-12, 2021.   
[3] R. S. e. a. SYAM, «Simulation and Experimental Works of Quadcopter Model for Simple Maneuver,» nternational Journal on Smart Material and Mechatronics, vol. 2, $\mathrm { n } ^ { \circ } \% 1 1$ , 2015.   
[4] A. e. M. M. N. SAFAEI, «Lyapunov-based nonlinear controller for quadrotor position and attitude tracking with GA optimization,» chez 2016 IEEE Industrial Electronics and Applications Conference (IEACon)., Kota Kinabalu, Malaysia, 2016.   
[5] I. e. M.-V. J. LOPEZ-SANCHEZ, «PID control of quadrotor UAVs: A survey,» A survey. Annual Reviews in Control, vol. 56, p. 100900, 2023.   
[6] D. N. V. N. T. T. e. P. M. D. BUI, «Lyapunov-Based Nonlinear Model Predictive Control for Attitude Trajectory Tracking of Unmanned Aerial Vehicles,» International Journal of Aeronautical and Space Sciences, vol. 24, $\mathbf { n } ^ { \circ } \% 1 2$ , pp. 502-513, 2023.   
[7] K. T. I. C. T. R. C. e. a. KHUWAJA, «PID controller tuning optimization with genetic algorithms for a quadcopter.,» Recent Innovations in Mechatronics,, vol. 5, $\mathrm { n } ^ { \circ } \% 1 1$ , pp. 1-7, 2018.   
[8] R. e. B. S. FESSI, «LQG controller design for a quadrotor UAV based on particle swarm optimisation.,» International Journal of Automation and Control, vol. 13, $\mathrm { n } ^ { \circ } \% 1 5$ , pp. 569-594, 2019.   
[9] V. G. N. R. J. e. a. GOMEZ, «Pareto Optimal PID Tuning for Px4- Based Unmanned,» Aerospace, vol. 7, $\mathrm { n } ^ { \circ } ~ \% 1 6$ , p. 20, 2020.   
[10] A. B. M. S. &. A. S. Sheta, «Genetic algorithms: a tool for image segmentation,» chez international conference on multimedia computing and systems IEEE, Tangiers, Morocco, 2012.   
[11] A. Askarzadeh, «A novel metaheuristic method for solving constrained engineering optimization problems: crow search algorithm,» Computers & structures, vol. 169, pp. 1-12, 2016.   
[12] M. K. V. K. M. e. a. DUBEY, «A systematic review on harmony search algorithm: theory, literature, and applications,» Mathematical Problems in Engineering, vol. 2021, pp. 1-22, 2021.   
[13] A. E. H. L. H. M. e. a. SADOLLAH, «Water cycle algorithm: a detailed standard code,» SoftwareX, vol. 5, pp. 37-43, 2016.   
[14] S. M. E. e. K. B. ZOUAOUI, «Easy tracking of UAV using PID controller.,» Periodica Polytechnica Transportation Engineering, vol.

[15] A. B. M. M. D. R. M. A. A. S. &. T. H. Sheta, «Optimization of pid controller to stabilize quadcopter movements using meta-heuristic search algorithm,» Applied Sciences MPDI, vol. 11, $\mathrm { n } ^ { \circ } \ \% 1 1 4$ , p. 31, 2021.
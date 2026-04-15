# Sim-to-Real transfer for AUV fault control with Deep Reinforcement Learning

Katell Lagattu   
Lab-STICC, CNRS, ENSTA,   
Institut Polytechnique de Paris   
Brest, France   
katell.lagattu@ensta.fr   
Helene Lechene   
Naval Group Pacific   
Adelaide, Australia   
helenelechene $@$ outlook.fr   
Eva Artusi   
Naval Group   
Ollioules, France   
eva.artusi@naval-group.com Gilles Le Chenadec   
Lab-STICC, CNRS, ENSTA,   
Institut Polytechnique de Paris Brest, France gilles.le chenadec@ensta.fr   
Karl Sammut   
Flinders University   
Adelaide, Australia   
karl.sammut@flinders.edu.au

Paulo Santos Flinders University Adelaide, Australia paulo.santos@priorianalytica.com

Benoit Clement   
Crossing, CNRS, ENSTA,   
Institut Polytechnique de Paris   
Brest, France   
benoit.clement@ensta.fr

Abstract—This paper presents a methodology for the sim-toreal transfer of deep reinforcement learning (DRL) models for fault-tolerant control (FTC) in autonomous underwater vehicles (AUVs). The proposed approach leverages open-access simulation tools to train a DRL-based control reallocation strategy, enabling adaptive responses to actuator faults. Domain randomisation during DRL training is employed to enhance robustness against varying fault scenarios. The trained model is first validated in a second simulator to assess its adaptability across different simulation environments. It is then transferred to a physical AUV for real-world evaluation. Experimental results demonstrate that the DRL-based control strategy effectively maintains trajectory control despite actuator faults, outperforming standard controllers. This study highlights the feasibility of sim-to-real transfer of DRL-based FTC in underwater robotics.

Index Terms—Autonomous underwater vehicle, deep reinforcement learning, fault-tolerant control, sim-to-real transfer, control reallocation, domain randomisation, actuator faults, underwater robotics.

# I. INTRODUCTION

Autonomous underwater vehicles (AUVs) are increasingly used for data collection and reconnaissance missions. Due to their potential fragility and the unpredictable underwater environment, several types of faults can occur and particularly actuator faults, which can compromise mission success or lead to the vehicle’s loss. To address this, strategies such as fault-tolerant control (FTC) must be implemented to maintain control by minimising the translation and rotation errors induced by actuator faults, leveraging actuator redundancy [1]. One of the most common FTC methods is control reallocation (CR) [2], which redistributes control outputs across functional actuators to bypass faults and maximise the performance of faulty systems.

Deep reinforcement learning (DRL) [3] has emerged as a promising approach for FTC [4]. DRL aims to train an agent through trial and error, rewarding successful actions and penalising ineffective ones. This approach is particularly advantageous for FTC, as it enables adaptive responses to changing conditions, including actuator faults. Nevertheless, training DRL models directly on physical AUVs is largely impractical due to the significant time, energy, and operational costs involved, as well as the potential risks of hardware damage and safety concerns associated with real-world experimentation [5]. Consequently, simulation-based training has become a preferred method, followed by a transfer of the pretrained model to the physical AUV [6]. However, there is a gap in the literature concerning the application of open-access tools to effectively transfer DRL models trained in simulation to real-world AUVs, with the objective of overcoming actuator faults. This transfer poses significant challenges, particularly due to the complexity of underwater environments. Issues such as discrepancies in hydrodynamic modeling, sensor noise, and the unpredictability of underwater environment create a simulation-to-reality gap that can hinder the performance of the DRL model in real-world conditions [7]. Furthermore, the scarcity of high-fidelity simulators tailored to underwater robotics exacerbates these challenges. Addressing these issues remains critical to achieving reliable DRL-based FTC in realworld AUV deployments.

This paper proposes a methodology using open-access tools for sim-to-real transfer of a DRL model on an AUV, focusing on actuator fault scenarios. The paper is structured as follows: Section 2 presents the AUV simulation framework, detailing the selection of open-access simulation tools. Section 3 describes the DRL model training process, with a focus on environment randomisation. Section 4 evaluates the trained DRL model by transferring it to a different simulator to assess its adaptability, followed by real-world validation on an AUV.

# II. SIMULATION TOOLS

This section presents the simulation tools used to model an AUV evolving in an underwater environment. The modeling must be realistic to ensure effective training of a DRL model. The connection between the simulation environment and a bank of DRL algorithms will also be presented.

The chosen simulation software is GAZEBO Simulator [8], an open-source simulator widely used in robotics for its realism in motion and system-environment interactions. The plugin employed to model the underwater environment is UUV Simulator [9], as it is well-documented and his efficiency for training DRL has been shown [6]. UUV Simulator is a GAZEBO plugin which includes features such as realistic physics engines to model underwater movements, different simulations of AUVs, and the ability to simulate various mission scenarios [9].

Among several models of underwater drones, the BlueROV2 Heavy (BlueRobotics), was chosen for its high redundancy, allowing control reallocation in case of thruster faults. Although the BlueROV2 Heavy is typically remotely operated, it is used in this work in an autonomous mode, where the vehicle executes predefined missions or dynamically adjusts its trajectory based on sensor inputs without direct human intervention. Figures 1 and 2 show the BlueROV2 Heavy model and the marine environment in GAZEBO with the UUV Simulator plugin.

![](images/96ad8e4396d122d207616df28f70351d8b9a69c60bdfe46c156b65f036bc5aa1.jpg)  
Fig. 2. Illustration of the marine environment with UUV Simulator [9].

![](images/66aa10a379797b8940ff01daeffb3331fa812e8c360e0bd9b79431ba14c15480.jpg)  
Fig. 1. BlueROV2 Heavy model with UUV Simulator.

Communication between sensors and actuators of the BlueROV2 Heavy within the simulation was facilitated using the Robot Operating System (ROS) framework [10]. In ROS, nodes represent individual software components responsible for various tasks within a robotic system. Nodes communicate with each other by publishing and subscribing to topics. Each topic corresponds to a specific type of data, such as sensor measurements or control commands. Nodes that produce data publish it to a specific topic, while nodes that require that data subscribe to the same topic.

In order to train a DRL model in this simulation environment, a connection must be established between a repository of DRL algorithms and the simulated AUV. This connection is achieved through ROS topics. For the algorithm repository, we chose Stable Baselines3 [11], as it provides a welldocumented and efficient implementation of state-of-the-art DRL algorithms. Additionally, it is particularly well-suited for our use case since we control a single agent in a continuous action space, which aligns with the design of many algorithms within the library. Moreover, it allows the use of custom simulation environments, facilitating efficient experimentation and development.

We chose to use OpenAI Gym [12] as the framework for training our DRL model, which is a toolkit developed to standardise the development and benchmarking of reinforcement learning algorithms by providing a collection of environments with a common interface. To connect this framework to ROS, we used OpenAI ROS [13] which is a tool designed to facilitate the integration of reinforcement learning with robotic simulations by providing a structured interface between OpenAI Gym environments and ROS-based robots.

To establish a connection between Stable Baselines3 and the Gazebo simulator using OpenAI ROS, several steps were followed to ensure smooth communication and control of the simulated AUV. First, the OpenAI ROS framework was used to create a custom environment that is compatible with the OpenAI Gym interface, allowing reinforcement learning algorithms from Stable Baselines3 to interact with the simulation. The AUV model, simulated in Gazebo, was controlled using ROS topics and services, where ROS topics were employed to send control commands (e.g., thruster inputs) and receive sensory feedback (e.g., depth, velocity...). The environment was defined in a custom ROS package, which included a training script that initialises a Stable Baselines3 reinforcement learning agent. The agent communicates with the AUV through an interface that subscribes to the sensors topics and publishes control actions. The training loop follows the standard Gym environment structure, where actions are taken, observations are received, rewards are computed, and the episode terminates based on a predefined criteria such as mission completion or time limits. The connections between the simulation tools is summarised in Figure 3.

![](images/ba3307759af74cad2f6f339601d180cd9c5a15f82751994779fde384904b4cda.jpg)  
Fig. 3. Simulation tools connections.

Now that the simulation tools have been presented, the next section will focus on the DRL model training using these tools.

# III. DRL MODEL TRAINING

For training the DRL model in simulation, two approaches were proposed. The first approach, whose results are presented in [4], relies on an end-to-end DRL-based control technique.

In the second approach, presented in [14] (in press), the output of the DRL model consists of weights applied to the control allocation matrix, converting desired forces into actuator inputs. This approach facilitates control reallocation [15], redistributing forces among functional actuators during fault situations. The observation vector of the DRL model includes the system’s state (position, orientation, and velocities), while the reward function is designed to minimise translational and rotational errors caused by faults, ensuring trajectory maintenance.

For both approaches, to enhance the robustness of the DRL model, domain randomisation was applied during training. At each episode, a thruster was selected randomly, along with a randomly chosen fault intensity, which was then applied to the selected thruster. The fault intensities included both total failures, where the thruster stops functioning entirely, and partial faults. To model partial faults, a proportional coefficient was applied to the output of the affected thruster, simulating a reduction in efficiency. This technique exposed the agent to a variety of fault scenarios.

To enhance real-world transfer, a delayed feedback mechanism accounts for the drone’s inertia [16]. An action at $t$ receives feedback at $t + t _ { w }$ . The control allocation matrix updates every $t _ { w }$ , ensuring no action is taken before receiving the reward, forming a simplified delayed feedback system [17].

The soft actor-critic (SAC) algorithm [18] was selected for both approaches, due to its effectiveness in handling disturbance recovery and continuous action spaces, as demonstrated in previous research [6].

The next section will discuss the transfer and evaluation of the DRL-based control reallocation approach on a different simulator than the one used for training the DRL model, as well as on a physical drone.

# IV. EVALUATION AND RESULTS

In a first stage, the trained model was transferred to LO-TUSim simulator [19], which uses supported version of ROS (ROS2) [20] and Gazebo (Harmonic) compared to UUV simulator, facilitating future extensions of the work. The objective of this transfer is to validate the DRL model’s adaptability across two simulators with slightly different environmental dynamics and models of the BlueROV2 Heavy. LOTUSim runs in parallel with Unity [21] and Rviz [22] to visualise the trajectories of the BlueROV2 Heavy. LOTUSim’s interface with Unity allows for a more realistic visualisation than Gazebo’s rendering. The model used for the BlueROV2 Heavy comes from [23].

The transfer from UUV Simulator to LOTUSim simulator was achieved by using the pre-trained SAC model from UUV Simulator and integrating it into LOTUSim via ROS2. The integration required setting up ROS2 interfaces to transmit state observations and receive control commands, allowing the DRL model to interact with the new simulator as it did in the original training environment. The main challenge was adjusting the BlueROV2 Heavy model in LOTUSim simulator, particularly the orientation and placement of the actuators, to ensure a configuration similar to that of UUV Simulator. Figure 4 illustrates a result obtained in LOTUSim simulator, using the Unity interface.

![](images/329206f3d87b0cca6e31ef1cf6ef9484be16437bbc4fcaafe0606977d0381318.jpg)  
Fig. 4. Trajectory of BlueROV2 Heavy with Unity, with a total failure of its front-right thruster. In red: BlueROV2 Heavy trajectory using a standard controller, and in blue: using the DRL-based control reallocation process.

In this example of fault scenario, the BlueROV2 Heavy experienced a total failure of its front-right thruster. When using a standard controller, the vehicle was unable to compensate for the loss, resulting in a noticeable deviation from its intended path. In contrast, the DRL-based control reallocation dynamically adjusted the forces distribution among the remaining functional thrusters, allowing the vehicle to maintain a straight trajectory despite the fault. This highlights the DRL model’s adaptability to variations in the simulated environment, as it was trained on a different simulation version with distinct hydrodynamic parameters.

In a second stage, the trained DRL model was transferred and evaluated on a physical drone. Figure 5 shows the physical AUV used for evaluating the DRL model, with the localisation system, which consists of a camera tracking an ArUco marker [24].

The designed controller generates commands as direct thruster inputs. However, the BlueROV2 Heavy’s onboard system does not support direct thruster control, requiring a conversion step. A control allocation matrix was applied at the final stage to convert the thruster inputs into force commands. This resulted in a loss of information in the distribution of individual thruster forces, which is a limitation of the current implementation and a point for improvement in future work.

Figures 6 and 7 compare the trajectory tracking performance under two control strategies: a standard controller and the proposed DRL-based control reallocation. The results highlight a significant deviation from the reference trajectory when using the standard controller. In contrast, the DRL-based approach exhibits a noticeable reduction in deviations.

This result demonstrates the DRL model’s ability to maintain trajectory on a physical AUV subjected to an actuator fault, despite being trained exclusively in simulation. This highlights the realistic modelling of the simulation environment, the robustness provided by domain randomisation, and the adaptability of DRL.

![](images/be8f5ab5697798b35d2f99dbc21eff60638a211ab55b5c13d8836fe5c02c813e.jpg)  
Fig. 5. BlueROV2 Heavy in the test pool, with the localisation system.

![](images/93e2fc9345991f896f758a18f0c0bf3ddc29de7b39dfad90c5a88bdcb603520d.jpg)  
Fig. 6. 2D trajectory of the physical BlueROV2 Heavy with a total failure of its rear-right thruster, using a standard controller.

However, unlike in simulation, the trajectory is not perfectly rectilinear due to several real-world challenges. The presence of outliers and sensor inaccuracies introduces deviations, while the tether connecting the drone to the computer causes unintended drifts, affecting the movement of the drone. Additionally, the conversion from thruster inputs to force commands leads to a loss of information about individual thruster contributions, which may further contribute to trajectory deviations. Nonetheless, the model benefits from the realistic modelling of the simulation environment, the robustness provided by domain randomisation, allowing it to partially compensate for the fault.

# V. CONCLUSION

This research presented a method for sim-to-real transfer of DRL models for fault-tolerant control in AUVs. The results demonstrated the feasibility and effectiveness of training a DRL model in simulation and successfully deploying it on a different simulator and on a physical AUV, in scenarios involving actuator faults. By employing open-access tools for DRL training, this work contributes to expanding the range of applications for DRL-based control in underwater robotics. Future work will focus on improving the transferability of the DRL model from simulation to a physical drone by improving the realism of the simulator, incorporating a simulation of the cable attached to the BlueROV2 Heavy, adding noise to sensor inputs and introducing disturbances during training to enhance robustness in real-world conditions.

![](images/a90e679f15b0302f71f14f1ff363b26d78bdeef640b1e80c98ae1a2b80504d17.jpg)  
Fig. 7. 2D trajectory of the physical BlueROV2 Heavy with a total failure of its rear-right thruster, using the DRL-based control reallocation method.

# ACKNOWLEDGMENT

The authors would like to thank Thomas Chaffre, Andrew Lammas and Jonathan Wheare for their assistance with the experiments. Their support and expertise greatly contributed to the success of this work.

# REFERENCES

[1] R. J. Patton, “Fault-tolerant control,” in Encyclopedia of systems and control. Springer, 2021.   
[2] S. Ijaz, H. Ijaz, M. T. Hamayun, and U. Javaid, “Active and passive fault tolerant control allocation strategy for nonlinear systems,” Journal of Vibration and Control, vol. 29, no. 15-16, pp. 3492–3515, 2023.   
[3] R. S. Sutton, “Sutton & barto book: Reinforcement learning: An introduction,” in A Bradford Book. MIT Press Cambridge, MA, 1998.   
[4] K. Lagattu, G. Le Chenadec, E. Artusi, P. E. Santos, K. Sammut, and B. Clement, “Drl-based thruster fault recovery for unmanned underwater vehicles,” in Australian & New Zealand Control Conference (ANZCC), pp. 25–30, 2024.   
[5] Z. Wang, X. Xiang, Y. Duan, and S. Yang, “Adversarial deep reinforcement learning based robust depth tracking control for underactuated autonomous underwater vehicle,” Engineering Applications of Artificial Intelligence, vol. 130, p. 107728, 2024. [Online]. Available: https://www.sciencedirect.com/science/article/pii/S0952197623019127   
[6] T. Chaffre, G. Le Chenadec, K. Sammut, E. Chauveau, and B. Clement, “Direct adaptive pole-placement controller using deep reinforcement learning: Application to auv control,” IFAC-PapersOnLine, vol. 54, no. 16, pp. 333–340, 2021.   
[7] W. Zhao, J. P. Queralta, and T. Westerlund, “Sim-to-real transfer in deep reinforcement learning for robotics: a survey,” in 2020 IEEE symposium series on computational intelligence (SSCI). IEEE, 2020, pp. 737–744.   
[8] N. Koenig and A. Howard, “Design and use paradigms for gazebo, an open-source multi-robot simulator,” in 2004 IEEE/RSJ international conference on intelligent robots and systems (IROS)(IEEE Cat. No. 04CH37566), vol. 3. Ieee, 2004, pp. 2149–2154.   
[9] M. M. M. Manhaes, S. A. Scherer, M. Voss, L. R. Douat, and ˜ T. Rauschenbach, “Uuv simulator: A gazebo-based package for underwater intervention and multi-robot simulation,” in OCEANS 2016 MTS/IEEE Monterey, 2016, pp. 1–8.   
[10] M. Quigley, K. Conley, B. Gerkey, J. Faust, T. Foote, J. Leibs, R. Wheeler, and A. Ng, “Ros: an open-source robot operating system,” in ICRA Workshop on Open Source Software, vol. 3, 01 2009.   
[11] A. Raffin, A. Hill, A. Gleave, A. Kanervisto, M. Ernestus, and N. Dormann, “Stable-baselines3: Reliable reinforcement learning implementations,” Journal of Machine Learning Research, vol. 22, no. 268, pp. 1–8, 2021.   
[12] G. Brockman, V. Cheung, L. Pettersson, J. Schneider, J. Schulman, J. Tang, and W. Zaremba, “Openai gym,” arXiv preprint arXiv:1606.01540, 2016.   
[13] I. Zamora, N. G. Lopez, V. M. Vilches, and A. H. Cordero, “Extending the openai gym for robotics: a toolkit for reinforcement learning using ros and gazebo,” arXiv preprint arXiv:1608.05742, 2016.   
[14] K. Lagattu, E. Artusi, P. E. Santos, K. Sammut, G. L. Chenadec, and B. Clement, “Control reallocation using deep reinforcement learning for actuator fault recovery of an autonomous underwater vehicle,” in Proceedings of the IEEE International Conference on Robotics and Automation (ICRA), 2025, in press.   
[15] A. Argha, S. W. Su, and B. G. Celler, “Control allocation-based fault tolerant control,” Automatica, vol. 103, pp. 408–417, 2019.   
[16] A. A. Neto, L. A. Mozelli, P. L. J. Drews, and M. F. M. Campos, “Attitude control for an hybrid unmanned aerial underwater vehicle: A robust switched strategy with global stability,” in 2015 IEEE International Conference on Robotics and Automation (ICRA), 2015, pp. 395– 400.   
[17] B. Howson, C. Pike-Burke, and S. Filippi, “Optimism and delays in episodic reinforcement learning,” in International Conference on Artificial Intelligence and Statistics, 2023.   
[18] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft actor-critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” in International conference on machine learning. PMLR, 2018.   
[19] H. Lechene, B. Clement, K. Sammut, P. Santos, A. Cunningham, G. Coppin, and C. Buche, “Lotus: Learning from operational teaming with unmanned systems,” in IEEE Oceans Conference, 2024.   
[20] Y. Maruyama, S. Kato, and T. Azumi, “Exploring the performance of ros2,” in Proceedings of the 13th international conference on embedded software, 2016, pp. 1–10.   
[21] I. Buyuksalih, S. Bayburt, G. Buyuksalih, A. Baskaraca, H. Karim, and A. A. Rahman, “3d modelling and visualization based on the unity game engine–advantages and challenges,” ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences, vol. 4, pp. 161–166, 2017.   
[22] H. R. Kam, S.-H. Lee, T. Park, and C.-H. Kim, “Rviz: a toolkit for real domain data visualization,” Telecommunication Systems, vol. 60, pp. 337–345, 2015.   
[23] C. McQueen, “bluerov2 gz - gazebo simulation model of the bluerov2,” https://github.com/clydemcqueen/bluerov2 gz, 2019, accessed: 2025- 03-26.   
[24] S. Garrido-Jurado, R. Munoz-Salinas, F. Madrid-Cuevas, and M. Mar ˜ ´ın-Jimenez, “Automatic generation and detection of highly reliable fiducial ´ markers under occlusion,” Pattern Recognition, vol. 47, no. 6, pp. 2280– 2292, 2014.
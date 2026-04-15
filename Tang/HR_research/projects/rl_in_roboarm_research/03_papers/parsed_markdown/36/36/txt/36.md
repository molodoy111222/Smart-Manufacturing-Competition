# Robotic Control Policies Using Deep Reinforcement Learning

1st George James   
School of Engineering   
Colorado State University Pueblo   
Colorado, USA   
gl.james1@pack.csupueblo.edu   
2nd Trung Duong   
School of Engineering   
Colorado State University Pueblo   
Colorado, USA   
trung.duong@csupueblo.edu

Abstract— Deep Reinforcement Learning (DRL) has emerged as a powerful approach for developing control policies for complex robotic systems. This research investigates the application of DRL, specifically Proximal Policy Optimization (PPO) and Deep Deterministic Policy Gradient (DDPG) algorithms from the Stable Baselines3 (SB3) library, to train simulated robots within the PyBullet physics engine. A review of existing literature describes key advancements and challenges in DRL for robotic control, including issues of sample efficiency, sim-to-real transfer, and stability. The experimental component of this study focuses on training robotic agents for manipulation tasks, examining the impact of network architecture, reward shaping, and training hyperparameters on performance outcomes. Results demonstrate that with appropriate environment design and hyperparameter tuning, DRL agents can achieve robust and generalizable control policies. Future work will extend to physical hardware implementation and further exploration of advanced DRL methods such as model-based approaches. This paper aims to contribute to the growing body of evidence supporting the viability of DRL for real-world robotics applications.

Keywords—DRL, robotics, PPO, DDPG, PyBullet, StableBaselines3, simulation, control

# I. INTRODUCTION

Classical robotic control methods such as PID work well in structured, repetitive environments like industrial workspaces or warehouses. Still, they struggle in dynamic, contact-rich settings where deterministic programming becomes impractical. Tasks such as autonomous driving highlight the need for intelligence and decision-making beyond feedback control. Machine learning, particularly Deep Reinforcement Learning (DRL), offers a solution by enabling adaptive control policies in complex environments [1] [2]. This paper focuses on Proximal Policy Optimization (PPO) and Deep Deterministic Gradient Descent (DDPG), state-of-the-art DRL algorithms that optimize policies through. Related work is reviewed, and original experiments on robotic control using DRL are presented.

# II. BACKGROUND

# A. Overview of Deep Reinforcement Learning

Reinforcement learning (RL) is one of the three main AI training methods, distinct in that agents learn through interaction rather than labeled data (supervised) or pattern discovery (unsupervised) [3]. An agent observes a state, takes an action, and receives a reward, iteratively improving its policy to maximize long-term rewards. Simple RL problems can be solved with Q-tables, but complex environments require Deep Reinforcement Learning (DRL), which uses neural networks as universal function approximators [4] to develop intelligent control policies.

# B. Proximal Policy Optimization

Proximal Policy Optimization (PPO), developed at OpenAI [5], is a policy gradient algorithm that balances learning speed and stability by making small, clipped updates to an agent’s policy rather than large, destabilizing ones. Its core features include a surrogate objective function with clipping to prevent risky parameter shifts, mini-batch training with multiple epochs to improve sample efficiency, and entropy regularization to maintain exploration and avoid local optima. Together, these mechanisms allow PPO to train agents efficiently and reliably across complex environments.

# C. Stable Baselines3

Stable Baselines3 (SB3) is a PyTorch-based library offering reliable implementations of state-of-the-art DRL algorithms such as PPO, DDPG, SAC, and DQN [6]. It is widely used for its reproducibility, simple API, and seamless integration with simulators like PyBullet [7] and Gymnasium. SB3 supports customization of neural architectures, TensorBoard monitoring, and convenient training utilities, making it well-suited for research. While limited to singleagent RL and lacking the newest algorithms by default, its extensibility and strong community support ensure robust experimentation.

# III. PRIOR WORK

OpenAI’s 2018 work on Dactyl [8] trained a 24-DOF robotic hand to reorient objects using reinforcement learning, achieving successful sim-to-real transfer. The system relied on vision-only sensing and was trained in the MuJoCo [9] physics engine with extensive domain randomization to handle realworld variability. Remarkably, emergent behaviors such as finger gaiting, multi-finger stabilization, and gravity-assisted reorientation appeared during training. Despite being developed entirely in simulation, Dactyl demonstrated human-like dexterity on physical hardware, showcasing the power of simulation-based training with domain randomization for robust robotic manipulation.

Lillicrap et al. (2015) introduced Deep Deterministic Policy Gradient (DDPG) to address continuous action spaces where discretization fails due to the curse of dimensionality [10]. DDPG is an off-policy, model-free actor-critic algorithm that combines deterministic policy gradients with mechanisms such as replay buffers, target networks, and noise injection for exploration. This design improves sample efficiency and stabilizes training. Applied to over 20 control tasks, including pendulums, locomotion, and driving, DDPG achieved robust performance comparable to model-based methods, even when trained directly from raw pixels without instrumented data.

Peng et al. (2018) introduced DeepMimic, a DRL-based framework that combines motion capture expressiveness with physics-based simulation to create realistic, adaptable character animations [11]. Policies are trained with rewards for matching reference motions and achieving task goals, enabling behaviors beyond simple imitation. Techniques such as Reference State Initialization and Early Termination improve training efficiency. Evaluated on humanoids, robots, and creatures, DeepMimic produced motions that closely matched reference data while adapting to perturbations, demonstrating versatile, multi-skilled agents capable of dynamic interactions in complex environments.

Haarnoja et al. (2018) proposed Soft Actor-Critic (SAC), an off-policy actor-critic algorithm that improves efficiency and stability by combining replay buffers with a maximum entropy framework [12]. By encouraging stochastic policies through an entropy term, SAC balances exploration and reward optimization. Key features include dual critic networks, target networks, and adaptive entropy temperature tuning. Tested on MuJoCo benchmarks such as HalfCheetah and Hopper, SAC outperformed PPO and DDPG in sample efficiency and final performance, while also proving robust in real-world tasks like quadrupedal locomotion and dexterous manipulation.

# IV. METHODOLOGY

# A. Environment Setup

The experimental phase of this research uses PyBullet, an open-source Python module that is built on top of the Bullet Physics Engine. PyBullet is used to simulate robotic environments for training and evaluating reinforcement learning agents. PyBullet is relatively lightweight and easy to use. The framework is highly customizable and allows for simulating rigid body dynamics, collision detection, and soft contact.

PyBullet allows both real-time and accelerated simulation for articulated bodies, motor control, and visual rendering. PyBullet uses URDF (Universal Robot Description Files) to simulate robotic systems. This is the industry standard format for simulating robots, and many URDF files are available and free to use, representing hundreds of different robots. Many URDF files representing real-life robots, such as Spot or ATLAS from Boston Dynamics, can be used for experimentation.

For the experiments outlined in this paper, PyBullet was used to:

1. Load robotic arm model with 7 degrees of freedom   
2. Simulate physical interactions with gravity and physical constraints   
3. Control joint positions through torque control   
4. Track end effector positions and joint states to provide observational data for the agent

PyBullet was also used in conjunction with its GUI backend to visualize learning behavior, and its internal logging features allowed for recording evaluation rollouts as MP4 video files. The combination of realistic physics, ease of integration with Gymnasium-compatible APIs, and compatibility with reinforcement learning frameworks such as Stable Baselines3 made PyBullet an ideal platform for prototyping and testing control policies before real-world deployment.

The tasks being studied in this paper are simple reaching tasks for robotic arms. The arm being used for this study is the Kuka iiwa. The robotic arm, as well as a map of the reachable workspace, is shown in Figure 1 and Figure 2 below.

![](images/3798e02f2b4cdf8dedb6cd7172aec1af94aa74cc5c1c360a00f3731be265ee2e.jpg)  
Fig. 1. Kuka iiwa robot arm

![](images/141df0b464fe49cf23e8ba04f07c4dd786c2b617c947cf7c42d51ddc7c235556.jpg)  
Fig. 2. Robotic arm reachable workspace (dimensions in mm)

The arm is being trained to reach a given position. The research will eventually be extended to locomotion tasks, but for now, the tasks are as simplified as possible in order to allow a thorough understanding of the mechanisms at work.

# B. Algorithm Configuration

The algorithms selected for these experiments are Proximal Policy Optimization and Deep Deterministic Policy Gradient. For this experiment, these two algorithms will be used for training in an identical environment, and the results (and performance, of course) will be compared. The hyperparameters used in the code are selected based on research norms and are default or near-default values from Stable Baselines3. They are used because of their empirical success across a variety of control problems.

The agent was trained using PPO implemented in SB3. The custom environment was first wrapped with a Monitor to log episode rewards and lengths, enabling quantitative evaluation. Training was conducted over 100,000 timesteps, with experience collected by rolling out the current policy in the PyBullet-simulated environment. The PPO agent was updated using mini-batches of data sampled from recent rollouts, leveraging multiple epochs of optimization per update cycle. Default hyperparameters such as a learning rate of 3e-4, discount factor of 0.99, and batch size of 64 were used, as these values have been shown to perform well across a variety of continuous control tasks. Throughout training, episode rewards were monitored to assess convergence and policy improvement. All training was performed in headless (DIRECT) mode to maximize simulation speed, which means that PyBullet doesn’t actually render anything, and the physics simulation is carried out inside the machine.

Deep Deterministic Policy Gradient (DDPG) algorithm was used to train an agent within the same environment for comparative analysis. The training procedure involved collecting experience tuples into a replay buffer of size 100,000, from which mini-batches of size 64 were sampled for learning. The actor and critic networks were updated independently using separate target networks, which were softly updated at each step using a factor $\tau = 0 . 0 0 5$ to stabilize training. A learning rate of 0.001 was used for both networks. Unlike PPO, which relies on on-policy rollouts, DDPG leveraged its replay buffer to improve sample efficiency. Training was performed in simulation using PyBullet in DIRECT mode.

# C. Training Procedure

Four separate models were trained, two using PPO and two using DDPG. In both cases, one model was trained in 100,000 timesteps and the other in 1,000,000 timesteps. Episodes consist of 100 timesteps each. An episode is a “session” where the agent is allowed to explore, and resets to the original position at the end. The metrics for each training procedure were recorded and plotted. The final evaluation of the models was documented.

# V. EXPERIMENTAL RESULTS

# A. Training Curves

The plots of reward evolution over time are shown here. The plots were created using Monitor.

The plot for PPO at 1 million timesteps is smooth and has a gradual climb to the optimum. It appears that the manipulator found its target at around episode 2,000. The PPO plot is very smooth, showing little to no noise throughout. The resulting reward curve for PPO at 1 million steps is shown in Figure 3.

The DDPG model failed to train for 1 million timesteps. It was initially assumed that DDPG would take a similar amount of time as PPO to train, but DDPG is dramatically slower. Figure 4 shows the resulting rewards plot from the training. Despite the model being destroyed, we can still deduce from the chart that the model did find the target earlier than PPO. DDPG appears to have maximized the rewards around episode 200, while the same happened at around episode 2000 for the PPO algorithm. Even so, the DDPG has extreme noise in the rewards plot. This is likely caused by the increased entropy of the DDPG algorithm.

![](images/c9721d0c1f021416abe58c34aaf6c30e3e8b00721270adec6bdf2bdfe9657cc3.jpg)  
Fig. 3. Reward curve for PPO at 1,000,000 timesteps

![](images/483b40fefae126a843b26d4d7f96ce0b75d9465a0ef0965ac0623d7342f89515.jpg)  
Fig. 4. Reward curve for DDPG at 1,000,000 timesteps (failed)

![](images/975a98d210fbf6975d648ee36f1cd1dc73519547e6707360ffb2f59e9ac9c3d9.jpg)  
Fig. 5. Reward curve for PPO at 10,000 timesteps

As shown in Figure 5, the agent did not have enough time to reach a maximum reward. The rewards are increasing steadily through each episode, but the training is cut off before a stable point can be found. It is clear that for PPO, 10,000 timesteps is not enough.

![](images/372771f6ab199cb48a2a4fbff36d4b232daa185056e8c24e5b925a8d0e8cafdd.jpg)  
Fig. 6. Reward curve for DPPG at 10,000 timesteps

![](images/f1b62271ced9d563099903becd8c74d0264da0cdfaa8b6493296d0a9b80db488.jpg)  
Fig. 7. Final pose of PPO 1,000,000 timesteps

![](images/7d2c85e41eee7c44ee38f160e25fc190346a2e91cbfced1ddba9c8f1ab163359.jpg)  
Fig. 8. Final pose of DPPG at 10,000 timesteps

From Figure 6, it becomes clear that the DDPG algorithm has some serious strengths. Trained in 10,000 timesteps, the DDPG algorithm not only found a solution in only 200 episodes, but actually obtained a marginally higher reward as compared to the PPO policy, trained in 1 million timesteps. It is also clear in the video demonstrations that the robot trained using DDPG performs better than the PPO policy. The robot not only appears smoother, but also enters a pose that the PPO robot did not seem to find.

# B. Findings

As shown in the above plots, the model trained with the DDPG algorithm outperformed the model trained in PPO. The PPO model did yield a satisfactory result, and the training curve was much smoother, yet the DDPG policy ultimately crushed the PPO model in terms of solution. Figures 7 and Figure 8 show the “solution” pose achieved by each policy. The robot trained in PPO for 10k timesteps is omitted, as it did not truly reach any solution.

The PPO policy reached the target, but at that point, it wiggled very much and did not seem to have stabilized. Even as the arm moves to the position, the shakiness of the entire arm is very noticeable. This would obviously not be an acceptable mode of function for an industrial robot, as the actuators simply wouldn’t be able to handle this sporadic motion. At the target, the PPO robot did not successfully place the true end effector on the target. It only got close.

The DDPG robot reached the target in a very smooth and controlled motion. Upon reaching the target, the robot very clearly places the end effector directly onto the target. As shown in Figure 8, the robot end effector is so perfectly placed on the target that the target is not visible.

# VI. CONCLUSION

This research explored the use of deep reinforcement learning algorithms, Proximal Policy Optimization and Deep Deterministic Policy Gradient, for training robotic manipulation policies in a PyBullet simulation environment. A custom environment was developed using a 7-DOF Kuka iiwa robotic arm tasked with reaching a static target. Four separate models were trained and evaluated, with two algorithms tested across two different training durations (100,000 and 1,000,000 timesteps). One model failed to train, resulting in no viable model, but it still yielded a reward curve that gave valuable information about how the model was performing before it was killed. The results show that while PPO offers smooth and stable learning curves, DDPG demonstrated superior final performance, achieving more accurate and physically plausible reaching behavior with fewer timesteps. However, DDPG training was more unstable initially and prone to noise, likely requiring more careful tuning. These findings suggest that while PPO is a reliable baseline for robotic policy learning, DDPG holds significant potential for high-performance control tasks when properly configured. Future work will extend this research to physical robot platforms, in particular, the LEGO Spike Prime platform. Another goal is to expand the complexity of the tasks by including both manipulation and locomotion. Also, additional algorithms such as Soft Actor-Critic (SAC) and model-based reinforcement learning methods will be experimented with to further enhance training efficiency and policy robustness. This work supports the growing body of evidence that DRL, when paired with thoughtful environment design and algorithm selection, is a viable approach for training intelligent robotic controllers in continuous, real-world-like environments.

# REFERENCES

[1] Devopedia Contributors, “Reinforcement Learning,” Devopedia, [Online]. Available: https://devopedia.org/reinforcement-learning Accessed: May 11, 2025.   
[2] F. St-Pierre, S. Gallant, and Hugging Face Team, “Reinforcement Learning Course,” Hugging Face, 2022. [Online]. Available: https://huggingface.co/learn/deep-rl-course Accessed: May 11, 2025.   
[3] M. T. Hagan, H. B. Demuth, M. H. Beale, and O. De Jes´us, Neural Network Design, 2nd ed. Stillwater, OK: Martin Hagan, 2014.   
[4] Y. LeCun, I. Goodfellow, and A. Courville, Deep Learning, Cambridge, MA: MIT Press, 2016   
[5] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, and O. Klimov, “Proximal policy optimization algorithms,” arXiv preprint arXiv:1707.06347, 2017.   
[6] A. Raffin, A. Hill, A. Gleave, A. Kanervisto, N. Ernestus, and T. Dormann, “Stable-Baselines3: Reliable Reinforcement Learning Implementations,” GitHub Repository, 2021. [Online]. Available: https://github.com/DLR-RM/stable-baselines3 Accessed: May 11, 2025.   
[7] E. Coumans and Y. Bai, “PyBullet, a Python module for physics simulation in robotics, games and machine learning,” [Online]. Available: https://github.com/bulletphysics/bullet3, Accessed: May 11, 2025.   
[8] M. Andrychowicz, B. Baker, M. Chociej, R. Jozefowicz, B. McGrew, J. Pachocki, A. Petron, M. Plappert, G. Powell, A. Ray, J. Schneider, S. Sidor, J. Tobin, P. Welinder, L. Weng, and W. Zaremba, “Learning dexterous in-hand manipulation,” arXiv preprint arXiv:1808.00177, 2018.   
[9] E. Todorov, T. Erez, and Y. Tassa, “MuJoCo: A physics engine for model-based control,” in Proc. IEEE/RSJ Int. Conf. Intelligent Robots and Systems (IROS), Vilamoura, Portugal, 2012, pp. 5026–5033. doi: 10.1109/IROS.2012.6386109   
[10] T. P. Lillicrap, J. J. Hunt, A. Pritzel, N. Heess, T. Erez, Y. Tassa, D. Silver, and D. Wierstra, “Continuous control with deep reinforcement learning,” arXiv preprint arXiv:1509.02971, 2015   
[11] X. B. Peng, P. Abbeel, S. Levine, and M. van de Panne, “DeepMimic: Example-guided deep reinforcement learning of physics-based character skills,” in ACM Trans. Graph., vol. 37, no. 4, pp. 1–14, 2018.   
[12] T. Haarnoja, A. Zhou, P. Abbeel, and S. Levine, “Soft Actor-Critic: Offpolicy maximum entropy deep reinforcement learning with a stochastic actor,” in Proc. 35th Int. Conf. Mach. Learn. (ICML), 2018, pp. 1861–1870.
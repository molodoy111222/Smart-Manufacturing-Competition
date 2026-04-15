# Paper Note Card

## Citation
- title: Reinforcement Learning-based AUV Trajectory Tracking and Obstacle Avoidance Control in Wave Disturbance Environments
- source_file: 18/18/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Method, B. Wave Disturbances Environment, C. Trajectory Tracking, A. Markov Decision Process, B. Observation Space, C. Reward Function, D. Adaptive Rollback Authentic Boundary PPO, A. Simulation Setting, Experiments, Conclusion
- evidence_quality: Good. Summaries include specific model equations, algorithm modifications, and quantitative results from experiments.

## Problem
Trajectory tracking and obstacle avoidance are fundamental but often separately addressed tasks for Autonomous Underwater Vehicles (AUVs). Existing integrated approaches often rely on manually tuned controller parameters. Model-based control methods (e.g., PID, MPC) depend heavily on accurate system and environment modeling, making them vulnerable to variable disturbances like waves.

## Method
The paper proposes a model-free deep reinforcement learning framework integrating trajectory tracking and obstacle avoidance for a 5-DOF AUV. It uses an improved Proximal Policy Optimization (PPO) algorithm called Adaptive Rollback Authentic Boundary PPO (ARAB-PPO). The method includes a detailed AUV dynamic model, a wave disturbance model (superposition of 100 random subharmonics), and a Line-of-Sight guidance law for tracking. The observation space includes tracking errors, velocities, and obstacle information. The reward function combines penalties for path distance, yaw/pitch errors, obstacle proximity, and control actions.

## Key Contributions
- An integrated DRL framework for simultaneous AUV trajectory tracking and obstacle avoidance in wave disturbances.
- The ARAB-PPO algorithm, which introduces an adaptive rollback factor to the policy probability ratio clipping mechanism to improve learning performance and stability.
- A comprehensive simulation setup with a 3D spiral reference trajectory and moving obstacles.

## Data / Experimental Setup
- Simulation environment built with Python 3.8, PyTorch 12.1, and Gym 0.25.2.
- AUV model with stern propeller (0-500N thrust) and horizontal/vertical rudders (±25° deflection).
- Reference trajectory: a 3D spiral. The AUV starts randomly near the trajectory start. Moving spherical obstacles (radius 1m) reciprocate at 0.5 m/s.
- Training: 1000 episodes. Network: 2 hidden layers, 128 neurons each, ReLU/tanh activations, Adam optimizer (lr=0.005), discount factor 0.99, batch size 128.
- **Most important reported quantitative results**: Over 1000 tests, ARAB-PPO achieved an average cumulative tracking error of 902.43 m and a collision rate of 5.31%, outperforming standard PPO (1078.14 m error, 8.36% collision rate).

## Useful Ideas For Our Project
- **Integrated Task Learning**: The framework's combination of trajectory tracking and obstacle avoidance into a single policy is highly relevant for robotic manipulation tasks like pick-and-place in cluttered environments.
- **Reward Shaping**: The multi-component reward function (distance, orientation, obstacle, action penalties) provides a concrete example for structuring rewards in contact-rich or multi-task manipulation. This is partially relevant; our reward design would need to adapt to ground contact forces.
- **Algorithm Modification (ARAB-PPO)**: The adaptive clipping mechanism is a specific technique to improve PPO stability. This is weakly relevant as a general RL improvement idea, but its necessity depends on our specific stability challenges.

## Limitations
- The AUV model ignores roll influence and assumes perfect symmetry.
- The wave disturbance model uses random parameters per episode, which may not capture all real-world conditions.
- The ARAB-PPO algorithm's rollback mechanism introduces an additional hyperparameter requiring empirical tuning, and fixed clipping boundaries may limit exploration.

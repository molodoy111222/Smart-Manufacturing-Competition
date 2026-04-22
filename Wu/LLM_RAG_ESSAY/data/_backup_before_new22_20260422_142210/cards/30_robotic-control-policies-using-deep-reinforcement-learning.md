# Paper Note Card

## Citation
- **title**: Robotic Control Policies Using Deep Reinforcement Learning
- **source_file**: 36/36/full.md
- **venue**: Not specified in the provided text.
- **year**: Not specified in the provided text.

## Read Coverage
- **mode**: full_body
- **sections_seen**: Abstract, Introduction, A. Overview of Deep Reinforcement Learning, B. Proximal Policy Optimization, C. Stable Baselines3, III. PRIOR WORK, A. Environment Setup, B. Algorithm Configuration, C. Training Procedure, A. Training Curves, B. Findings, Conclusion
- **evidence_quality**: Complete for the described experimental setup and results. Some methodological details (e.g., exact reward function, network architecture specifics) are not provided.

## Problem
Classical control methods (e.g., PID) struggle in dynamic, contact-rich robotic manipulation tasks. This paper investigates using Deep Reinforcement Learning (DRL) to develop adaptive control policies for such complex environments, focusing on a robotic arm reaching task.

## Method
The study applies Proximal Policy Optimization (PPO) and Deep Deterministic Policy Gradient (DDPG) from the Stable Baselines3 library. A custom environment is built in the PyBullet physics engine using a 7-DOF Kuka iiwa robotic arm model (URDF). The task is to reach a static target position. The agent's observations include joint states and end-effector position. Training uses torque control.

## Key Contributions
- A comparative experimental study of PPO and DDPG on a simulated robotic arm reaching task.
- Demonstrates that DDPG can achieve superior final performance (smoother, more accurate motion) with fewer timesteps than PPO in this specific setup, though its training is noisier.
- Provides practical insights into algorithm behavior, hyperparameter use, and training stability in a PyBullet-based robotic control pipeline.

## Data / Experimental Setup
- **Simulator**: PyBullet physics engine.
- **Robot**: 7-DOF Kuka iiwa arm.
- **Task**: Simple reaching to a static target.
- **Algorithms & Hyperparameters**: PPO (learning rate 3e-4, discount 0.99, batch size 64) and DDPG (learning rate 0.001, replay buffer size 100,000, batch size 64, target update τ=0.005).
- **Training Details**: Four models trained: PPO for 100k and 1M timesteps; DDPG for 100k and 1M timesteps. Episodes are 100 timesteps long. Training was in headless (DIRECT) mode.
- **Key Quantitative Results**: DDPG trained for 100k timesteps found a solution in ~200 episodes and achieved a marginally higher final reward than PPO trained for 1M timesteps. The DDPG model failed to train successfully for 1M timesteps. PPO training was smoother but resulted in a shakier, less precise final pose.

## Useful Ideas For Our Project
- **PyBullet + Stable Baselines3 Pipeline**: Directly relevant. The paper outlines a practical, reproducible setup for training DRL policies on a robotic arm (Kuka iiwa) using these popular, accessible tools. This is a strong candidate for a code MVP.
- **Comparative Analysis of PPO vs. DDPG**: Partially relevant. The finding that DDPG can outperform PPO in sample efficiency and motion quality for a reaching task is noteworthy, but the instability of DDPG training highlights the need for careful tuning. This suggests not defaulting to PPO without testing DDPG/SAC.
- **Focus on a Simple Reaching Task**: Relevant. Starting with a basic task (point-to-point reaching) to understand algorithm mechanics before scaling to more complex manipulation (like pick-and-place) is a sound experimental strategy for project scaffolding.
- **Hyperparameter Settings**: Weakly relevant. The used hyperparameters (e.g., learning rates) are common defaults from SB3. They provide a reasonable starting point but are not novel.

## Limitations
The study is limited to a single, simple reaching task in simulation. The reward function and precise state/action space details are not specified. The "failure" of DDPG at 1M steps and the cause of PPO's shaky motions are not deeply analyzed. There is no sim-to-real transfer or validation on physical hardware. The comparison is between two specific algorithm implementations without exploration of more recent methods like SAC.

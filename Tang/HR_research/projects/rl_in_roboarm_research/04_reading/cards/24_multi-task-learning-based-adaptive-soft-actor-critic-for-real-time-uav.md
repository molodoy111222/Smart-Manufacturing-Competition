# Paper Note Card

## Citation
- title: Multi-Task Learning-Based Adaptive Soft Actor-Critic for Real-Time UAV Trajectory Planning
- source_file: 30/30/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method, Problem Setup, C. Deep Reinforcement Learning Components, A. System Setup, B. Sampling Complexity Comparison, C. Hyperparameter Sensitivity Analysis, D. Multi-task Learning Effectiveness, Conclusion
- evidence_quality: Synthesis based on partial text chunks; includes method details and quantitative results from experiments.

## Problem
Real-time UAV trajectory planning faces high-dimensional, coupled dynamics with uncertainties (wind, obstacles). Traditional methods (A*, Dijkstra) lack flexibility in dynamic scenarios. Model-free Deep RL methods (e.g., Actor-Critic) suffer from high sampling complexity, hyperparameter sensitivity, and poor adaptability across multiple tasks and environments.

## Method
Proposes Multi-task Learning-based Adaptive Soft Actor-Critic (MT-ASAC). Integrates multi-task learning (MTL) with an adaptive Soft Actor-Critic (ASAC) framework. Key components:
- **Architecture**: One shared Actor network across tasks; separate Critic networks per task.
- **Adaptive Temperature**: Automatically adjusts entropy temperature (α) to balance exploration/exploitation.
- **Reward Function**: Combines distance to target, collision avoidance, and control smoothness with time-varying weights.
- **Training**: Uses replay buffer (size 10^5), updates via TD error and gradient ascent on multi-task objective \(J_{MTL}\).

## Key Contributions
1. Adaptive SAC framework with automatic temperature adjustment to enhance stability and adaptability.
2. Multi-task learning strategy for knowledge sharing across related UAV tasks (e.g., path optimization, obstacle avoidance).
3. Novel reward function designed to reduce sampling complexity.

## Data / Experimental Setup
- **Environment**: MATLAB simulation in a 10m×10m×10m dynamic multi-obstacle environment with four distinct obstacle settings.
- **Hardware/Software**: Intel Core i5-13490F, 16GB RAM, RTX 4060 Ti, Windows 11, PyCharm, MATLAB R2018b, PyTorch 2.0.1, CUDA 12.4.
- **Baselines**: Compared with TD3, PPO, DDPG, A3C, SAC.
- **Metrics**: Cumulative reward, flight distance (m), Maximum Path Distortion (MD in °), Global Path Distortion (GD in °), Threat Collision.
- **Training Details**: 500 epochs, 1000 iterations per epoch, replay buffer size 10^5, discount factor γ=0.99.
- **Key Quantitative Results**:
    - MT-ASAC parameter count: 1,337,792.
    - Task performance examples: Task1 reward 161.51, distance 18.77m, MD 3.20°, GD 54.86°, zero collisions; Task4 reward 1181.70, distance 18.43m, MD 14.65°, GD 34.01°, zero collisions.
    - Achieved best flight distance and cumulative reward with zero collisions across all four tasks.

## Useful Ideas For Our Project
- **Multi-task Learning for Robotic Manipulation**: Partially relevant. The shared actor with task-specific critics could be adapted for multi-task robotic arm control (e.g., different pick-and-place or contact-rich tasks), enabling knowledge transfer and reducing per-task training.
- **Adaptive Temperature Mechanism**: Relevant. Automating entropy tuning could improve exploration in complex manipulation tasks with varying dynamics, addressing hyperparameter sensitivity common in RL for control.
- **Reward Function Design**: Weakly relevant. While the specific UAV reward components (distance, collision) differ, the structured approach with weighted sub-rewards for smoothness and safety is a useful concept for shaping rewards in manipulation.

## Limitations
No explicit limitations of MT-ASAC are noted in the chunks. Inferred potential limitations include: evaluation only in simulation (no sim-to-real transfer discussed), focus on UAV dynamics which differ from robotic arm kinematics, and increased model complexity (higher parameter count) which may affect real-time deployment.

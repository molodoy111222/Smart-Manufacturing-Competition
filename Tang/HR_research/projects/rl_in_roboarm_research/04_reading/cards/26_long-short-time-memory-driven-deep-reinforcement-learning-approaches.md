# Paper Note Card

## Citation
- title: Long-short time memory-driven deep reinforcement learning approaches for trajectory tracking control of ground mobile vehicle
- source_file: 32/32/full.md
- venue: Not specified in summaries
- year: Not specified in summaries

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method (including A. Proximal Policy Optimization, B. Deep Deterministic Policy Gradient, C. Twin Delayed Deep Deterministic Policy Gradient, D. Actor Critic Technique, E. Long Short Term Memory), III. ENVIRONMENT CHARACTERIZATION, IV. TRAJECTORY TRACKING CONTROLLER (including A. Environment Observations, B. Reward Function Formulation), Experiments (including A. Network Parameter Configuration and Tuning, B. Training Procedure), Conclusion
- evidence_quality: Good, with specific method details and quantitative results from simulation experiments.

## Problem
The problem is autonomous driving in mining environments where complex topography, external disturbances, uneven terrain, variable friction, and airborne particulate matter degrade performance. Particle deposition reduces soil traction, causing slippage and instability. Sensor limitations lead to partial observability, which further degrades control performance for trajectory tracking.

## Method
The method evaluates four Deep Reinforcement Learning (DRL) algorithms—Proximal Policy Optimization (PPO), Deep Deterministic Policy Gradient (DDPG), Twin Delayed Deep Deterministic Policy Gradient (TD3), and Soft Actor-Critic (SAC)—for trajectory tracking control of a Skid-Steer Mobile Robot (SSMR). Long Short-Term Memory (LSTM) networks are integrated into these DRL agents to handle partial observability by processing a fixed-length sequence of past observations. The controller observes a state vector including position, orientation, velocities, and tracking errors relative to a reference trajectory. A shaped reward function combines penalties on position, orientation, and velocity errors, with tunable coefficients. Hyperparameter tuning uses the Whale Optimization Algorithm (WOA).

## Key Contributions
- Integration of LSTM networks with four DRL algorithms (PPO, DDPG, TD3, SAC) to address partial observability in mobile robot trajectory tracking.
- A detailed reward function formulation for trajectory tracking that combines multiple error terms.
- Comparative evaluation of standard and LSTM-augmented DRL agents on two trajectories (∞-shaped and square) and under terrain disturbance conditions.
- Use of WOA for hyperparameter tuning of the DRL agents.

## Data / Experimental Setup
- Platform: Simulated Skid-Steer Mobile Robot (SSMR) with a dynamics model accounting for slippage.
- Software: MATLAB v2024b with RL Toolbox and DL Toolbox, using Parallel Computing Toolbox.
- Hardware: Workstation with AMD Ryzen 7 4800U CPU and 16 GB RAM.
- Training: 3000 episodes per algorithm on an ∞-shaped trajectory under ideal traction conditions, with trajectory and initial heading randomized each episode.
- Evaluation: Tested on ∞-shaped and square reference trajectories, and a robustness test with terrain disturbances at specific times.
- **Key quantitative results**: For the ∞-shaped trajectory, DDPG-LSTM reduced position IAE to 56.46 m from DDPG's 81.78 m and reduced position ITAE to 123507.48 m·s from 202538.56 m·s. For the square trajectory, PPO-LSTM greatly reduced position IAE to 73.64 m from PPO's 287.94 m. In robustness tests, DDPG-LSTM and TD3-LSTM showed superior tracking with reduced ISE and lower deviations.

## Useful Ideas For Our Project
- **LSTM integration for partial observability**: Relevant. Our domain involves robotic arm control where sensor limitations or occlusions can create partial observability; using an LSTM to process observation histories could improve policy robustness.
- **Comparative evaluation of multiple DRL algorithms**: Partially relevant. While the paper focuses on mobile vehicles, the structured comparison of PPO, DDPG, TD3, and SAC provides a framework for testing algorithms on manipulation tasks, though the optimal algorithm may differ.
- **Reward shaping for trajectory tracking**: Relevant. The multi-term reward function (position, orientation, velocity errors) is directly applicable to refining reward design for robotic arm trajectory tracking or pick-and-place tasks.
- **Hyperparameter tuning via WOA**: Weakly relevant. Automated tuning is useful, but WOA may not be the most common or necessary approach for an initial MVP; simpler grid/random search might suffice.

## Limitations
- Training was conducted under ideal traction conditions without terrain perturbations, limiting real-world applicability.
- The on-policy PPO-LSTM variant showed restricted adaptability and a tendency toward overfitting in changing environments, indicating LSTM does not always help.
- Evaluation is entirely simulation-based; no real-world validation is reported.
- Reward function coefficients are heuristically selected and tunable, which may require extensive manual adjustment for different platforms.

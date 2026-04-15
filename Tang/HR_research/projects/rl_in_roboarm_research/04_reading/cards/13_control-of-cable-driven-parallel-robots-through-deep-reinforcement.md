# Paper Note Card

## Citation
- title: Control of Cable Driven Parallel Robots Through Deep Reinforcement Learning
- source_file: 20/20/full.md
- venue: Unknown
- year: Unknown

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, A. Trajectory Planning in Robotic Control, B. Reinforcement Learning, C. MuJoCo Simulation Setup, Experiments, A. RL Agent Training, Discussion, Conclusion
- evidence_quality: Moderate; includes detailed method description, simulation setup, and quantitative tracking error metrics, but no real-world validation or direct baseline comparisons.

## Problem
Precise control of Cable-Driven Parallel Robots (CDPRs) is challenging due to complex cable dynamics, flexibility, and environmental uncertainties. Traditional control methods (e.g., PID) struggle with precision and require careful tuning. Additionally, there is a lack of robust, flexible simulators for CDPRs tailored to RL development, with existing studies often relying on proprietary tools like MATLAB Simulink that hinder integration with modern Python RL libraries.

## Method
Deep Reinforcement Learning (DRL) using the Deep Deterministic Policy Gradient (DDPG) algorithm. The state vector includes end-effector position, velocity, position error, velocity error, and cable length changes; actions are incremental cable length adjustments. The reward function penalizes squared position and velocity errors. An actor-critic architecture is used: actor network (6 layers, ReLU and Tanh output) and critic network (5 layers, ReLU). Training employs experience replay and deterministic policy gradients. The simulation environment is built in MuJoCo, modeling a planar CDPR with three cables and 2 DoFs, avoiding the need for system identification or Jacobian calculations.

## Key Contributions
- Application of DRL (DDPG) to trajectory tracking for a planar Cable-Driven Parallel Robot.
- Development of a MuJoCo simulation environment for CDPRs that integrates with Python RL libraries (Stable Baselines 3).
- Demonstration of accurate tracking performance in simulation with low error metrics.

## Data / Experimental Setup
- Simulation in MuJoCo with a planar CDPR (1.2m x 1.9m workspace, three cables, parallelogram linkages, 2 DoFs).
- Reference trajectory: circular path in the x-z plane (two complete revolutions) from a random starting point.
- Training: 2000 episodes of 200 timesteps each using DDPG (batch size 256, gamma 0.99, actor/critic learning rates 0.001) on an Intel Core i9-9900K with NVIDIA GeForce GTX 1610 Ti.
- Evaluation: 100 simulation runs.
- **Most important quantitative results**: Position RMSE 0.018 m, MAE 0.016 m, variance 0.000086 m, standard deviation 0.008 m; training time approximately 44 minutes.

## Useful Ideas For Our Project
- **DDPG for trajectory tracking**: Relevant for robotic manipulation tasks requiring precise control (e.g., pick-and-place, assembly), as the method directly minimizes position and velocity errors.
- **MuJoCo simulation setup**: Partially relevant for sim-to-real transfer research; provides a template for modeling cable-driven or complex dynamics, though this paper does not address real-world transfer.
- **Reward function design**: Weakly relevant; the use of squared error penalties is common and could be adapted, but may require tuning for different tasks.
- **Integration with Stable Baselines 3**: Relevant for code MVP, as it demonstrates a practical pipeline using a popular RL library.

## Limitations
- Simulation-only study without real-world validation.
- Cable tension management is handled separately in simulation and not integrated with the RL controller.
- No incorporation of safety constraints for real-world hazards (e.g., cable slack, overload).
- Simplified planar CDPR (2 DoFs) limits generalizability to more complex manipulators.
- No direct comparison with baseline controllers in the same simulation environment.

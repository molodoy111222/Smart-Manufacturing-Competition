# Paper Note Card

## Citation
- title: Enhancing 3D Trajectory Tracking of Robotic Manipulator Using Sequential Deep Reinforcement Learning with Disturbance Rejection
- source_file: 12/12/full.md
- venue: Not specified in summaries
- year: Not specified in summaries

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method (including Dynamic Model, DDPG learning law, Sequential training steps, Reward function design), Experiments, Analysis of 3D Trajectory Tracking Under External Disturbance, Analysis of 3D Trajectory Tracking at Various Frequencies, Conclusion
- evidence_quality: Good quantitative evidence from simulation results, including specific error metrics, episode counts, and disturbance responses. Method details are provided with equations and hyperparameters.

## Problem
The paper addresses 3D trajectory tracking for n-link robotic manipulators in the presence of bounded external disturbances. It notes limitations of traditional control methods (adaptive, fuzzy, robust) in unstructured scenarios and prior DRL approaches that do not explicitly account for external disturbances.

## Method
The proposed method uses Deep Deterministic Policy Gradient (DDPG) with a sequential training strategy. It employs two Actor-Critic networks: the first (Network 1) is trained to proficiency on a 2D trajectory, then both networks are trained concurrently for 3D tracking. A tailored reward function is designed for disturbance rejection, incorporating errors in joint angles, velocities, and accelerations. The dynamic model assumes rigid, symmetric arms with bounded disturbances and actuator torque limits.

## Key Contributions
- A sequential DRL training approach (2D then 3D) to accelerate convergence and improve stability for manipulator tracking.
- Integration of disturbance rejection directly into the DRL reward function.
- Demonstration that concurrent training from scratch fails to converge, while the proposed sequential method succeeds.

## Data / Experimental Setup
- Setup: Simulations on a three-link manipulator with specified physical parameters (link lengths, masses).
- Training: Sequential training; 2D tracking trained for 158 episodes to achieve position MSE < 1 cm; 3D tracking trained for 458 episodes to achieve position MSE < 1 mm.
- Disturbance tests: Abrupt torque (1 Nm) and continuous torque (0.5 Nm) applied; MSE recovers to <1 mm after abrupt disturbance and settles at ~1.1 mm under continuous force.
- Frequency test: Successful tracking up to 16 cycles in one rotation.
- Key quantitative result: Without sequential learning, position MSE did not reduce even after 5000 episodes.

## Useful Ideas For Our Project
- **Sequential training for complex tasks**: The idea of pre-training on a simpler subtask (2D tracking) before the full task (3D tracking) is highly relevant for robotic manipulation, where curriculum learning can stabilize training and reduce sample complexity.
- **Disturbance-aware reward design**: Incorporating disturbance rejection into the reward function is partially relevant; it suggests a method to improve robustness for contact-rich or unstructured environments, though our project may need to adapt it for different disturbance types.
- **Dual Actor-Critic architecture for hierarchical control**: Using separate networks for different task components is weakly relevant; it could inform hierarchical or multi-task control structures, but the paper's specific split (2D vs. 3D) is tied to its trajectory geometry.

## Limitations
- Assumptions include rigid/symmetric arms, bounded disturbances, and known actuator torque limits, which may not hold in all real-world scenarios.
- The method requires sequential training; concurrent training from the start failed to converge, indicating sensitivity to training schedule.
- All validation is in simulation; no real-world (sim-to-real) transfer results are reported.

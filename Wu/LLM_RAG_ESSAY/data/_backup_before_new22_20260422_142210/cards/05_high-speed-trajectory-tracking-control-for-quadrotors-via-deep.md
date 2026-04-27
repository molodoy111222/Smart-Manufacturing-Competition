# Paper Note Card

## Citation
- title: High-Speed Trajectory Tracking Control for Quadrotors via Deep Reinforcement Learning
- source_file: 13/13/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Problem Setup, Experiments, A. Self-Tuning Guided Deep RL, B. Exploration and Self-Tuning Cooperation, A. Self-Tuning Guided Training, Conclusion
- evidence_quality: Moderate. The summaries provide method details and some quantitative results, but explicitly note that the self-tuning mechanism's performance depends on modeling accuracy, which is often not achieved.

## Problem
Quadrotor high-speed trajectory tracking is difficult due to the system's underactuated, open-loop unstable nature, unmodeled aerodynamics, and external disturbances. Aggressive maneuvering invalidates linearized models, causing a model-reality gap. Existing model-based control methods may fail, while pure deep RL methods suffer from instability, poor generalization, and a large sim-to-real gap.

## Method
A self-tuning guided deep reinforcement learning scheme. It combines a model-driven feedback control law with a novel self-tuning mechanism (where gain K_2v is updated via differential equations) and a deep RL actor-critic policy. The RL actor outputs variation gains. Training uses self-tuning actions as demonstrations within a double critic framework to improve evaluation accuracy and mitigate over-estimation. A guided training mechanism saves transitions where RL actions outperform self-tuning actions into a separate replay buffer for policy updates.

## Key Contributions
1.  Proposes a self-tuning mechanism integrated into a feedback control law for quadrotors.
2.  Introduces a self-tuning guided deep RL algorithm that uses model-based demonstrations to guide exploration.
3.  Develops a double critic framework to address the over-estimation problem in actor-critic RL.
4.  Validates the method in simulation (Gazebo/RotorS) and demonstrates real-world transfer without modification.

## Data / Experimental Setup
- **Simulation:** Training in Gazebo environment using RotorS simulator on Ubuntu 18.04.
- **Real-World Platform:** Homemade quadrotor (F450 frame, NUC onboard computer, Pixhawk autopilot, Optitrack motion capture).
- **Trajectory:** Generated via time-optimal trajectory planning (TOTP): x_d = -0.95 sin(s) + 1 m, y_d = -0.9 cos(s) - 0.5 m, z_d = -0.4 cos(s) + 1.2 m, for s ∈ (0, 2π).
- **Key Quantitative Result:** The controller achieved flight speeds up to 2 m/s, and the deep RL policy performed better than the self-tuning demonstrations alone in high-speed tracking.

## Useful Ideas For Our Project
- **Relevance: Partially Relevant.** The core idea of blending a model-based tuning mechanism with a deep RL policy for improved stability and sample efficiency is highly transferable to robotic arm control, especially for contact-rich or high-precision tasks where pure RL is data-inefficient.
- **Relevance: Partially Relevant.** The double critic framework and the method of using a model-based controller's output to create a prioritized replay buffer ("guided training") is a useful technique for improving training stability and policy quality in sim-to-real pipelines for manipulation.
- **Relevance: Weakly Relevant.** The specific quadrotor dynamics and control formulation are not directly applicable. The value lies in the high-level hybrid control architecture and training tricks, not the low-level implementation.

## Limitations
The performance of the proposed self-tuning mechanism is heavily dependent on the accuracy of the underlying dynamic model, which is often not achieved in practice due to external disturbances, unmodeled aerodynamics, and parameter drift.

# Paper Note Card

## Citation
- title: Research on Control Problems of vectored thruster AUVs with deep reinforcement learning
- source_file: 11/11/full.md
- venue: Not specified in provided text.
- year: Not specified in provided text.

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, A. Coordinate system, Method, IV. SIMULATION (including A. The control of three-dimensional random points, B. The control of trajectory tracking), Conclusion
- evidence_quality: Moderate. Descriptions of models, methods, and some quantitative results are present, but some details (e.g., exact reward function, full simulation parameters) are incomplete or unclear.

## Problem
The paper addresses control problems for vectored thruster Autonomous Underwater Vehicles (AUVs), which offer superior low-speed maneuverability. It specifically focuses on designing control strategies to improve motion quality for complex tasks, namely guidance to three-dimensional random points and trajectory tracking under external disturbances.

## Method
The method uses Deep Reinforcement Learning (DRL). A simplified 5-DOF kinematics and dynamics model is derived, assuming a small roll angle (φ ≈ 0). The DRL algorithms TD3 and DDPG, based on the Actor-Critic framework, are employed. Controllers are designed using two state representations: one in the global {G} coordinate system and one in the body-fixed {B} coordinate system. For trajectory tracking, the TD3 controller (in {B}) is compared against an adaptive Sliding Mode Control (SMC) baseline.

## Key Contributions
1.  A comprehensive force analysis and a simplified 5-DOF model for underactuated vectored thruster AUVs.
2.  Implementation and comparison of DRL controllers (DDPG, TD3) in both global and body coordinate systems for 3D random point control.
3.  Development of a DRL-based trajectory tracking controller demonstrating superior performance to adaptive SMC under disturbances.

## Data / Experimental Setup
- **Simulation Tasks:** 1) Control to 500 random 3D points. 2) Tracking a defined spiral trajectory (x_ref = [10 cos(t/5)+15, 10 sin(t/5)+15, 0.08t]) for 60s.
- **Disturbances:** External interference forces/moments (τ_d) include sinusoidal waves and clipped Gaussian noise.
- **Comparative Method:** Adaptive Sliding Mode Control (SMC).
- **AUV Parameters:** Provided in a table (e.g., mass=30.48 kg, buoyancy=306N).
- **Key Quantitative Result:** For trajectory tracking, the average tracking error after 50 seconds was **0.03 m for the RL (TD3) controller** versus **0.17 m for the SMC controller**.

## Useful Ideas For Our Project
- **DRL for Trajectory Tracking in Dynamic Systems:** The paper's application of TD3 for precise trajectory tracking under disturbances is **partially relevant**. It demonstrates a model-free RL approach for a continuous control task analogous to robotic arm trajectory tracking, though the domain (AUVs vs. industrial arms) differs significantly in dynamics.
- **Coordinate System State Representations:** The exploration of state design in both global and body-fixed frames is **weakly relevant**. It highlights the importance of state representation for policy learning, which is a general RL concern, but the specific implementations are tied to AUV kinematics.
- **Sim-to-Real Training with Simplified Models:** The use of a simplified dynamics model (5-DOF, small roll assumption) for simulation training is **relevant**. This aligns with common sim-to-real practices in robotics where tractable models are used for policy training, though the specific simplifications are domain-dependent.

## Limitations
The kinematic and dynamic model simplification assumes the roll angle is very small and can be set to zero, which may not hold for all AUV maneuvers. The paper does not discuss real-world validation or computational efficiency of the proposed DRL controllers.

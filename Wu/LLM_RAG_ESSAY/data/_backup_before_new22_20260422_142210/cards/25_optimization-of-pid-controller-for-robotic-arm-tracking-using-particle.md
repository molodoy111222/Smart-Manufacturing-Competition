# Paper Note Card

## Citation
- title: Optimization of PID Controller for Robotic Arm Tracking Using Particle Swarm Optimization and Deep Reinforcement Learning
- source_file: 31/31/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Method (A. System Modelling, B. PID Controller, C. PID-PSO Optimization, D. DRL-Based Adaptive Gain Adjustment), Experiments (A. Result of Fixed PID Controller, B. Results of Adaptive PID-PSO, C. Results of Adaptive PID-DRL, results for Hybrid PID-PSO-DRL), Conclusion
- evidence_quality: Good. Includes specific method parameters, quantitative results from tables, and explicit comparisons.

## Problem
Conventional PID controllers with constant gains perform non-optimally under dynamic conditions and modeling uncertainties. There is a research gap in achieving high adaptability, real-time responsiveness, interpretability, and robustness simultaneously for multi-DOF robotic arms in dynamic environments.

## Method
A hybrid PID-PSO-DRL controller for a 5-DOF robotic arm. Particle Swarm Optimization (PSO) is used offline to find optimal initial PID gains (parameters: 30 particles, 100 iterations). A Deep Reinforcement Learning (DRL) agent with a Deep Neural Network policy then performs real-time, adaptive gain adjustments based on the tracking error.

## Key Contributions
Proposes a hybrid controller combining PSO for global offline optimization and DRL for online adaptation. Demonstrates the approach on a 5-DOF arm model, showing it outperforms fixed PID, PID-PSO, and PID-DRL baselines in tracking accuracy.

## Data / Experimental Setup
- Evaluation on a simulated 5-DOF robotic arm model in MATLAB using Denavit-Hartenberg parameters.
- Performance metrics: Root Mean Square Error (RMSE), Mean Absolute Error (MAE), Standard Deviation (STD) for each joint.
- **Key Quantitative Results**: The hybrid PID-PSO-DRL method achieved RMSE improvements over fixed PID ranging from 41.02% to 48.32% across all joints. Specific RMSE values for hybrid controller: J1: 3.0839, J2: 1.7626, J3: 1.7531, J4: 1.7370, J5: 3.9251.

## Useful Ideas For Our Project
- **Hybrid Optimization-Tuning Approach**: Combining a metaheuristic (PSO) for initial tuning with a learning-based method (DRL) for online adaptation is highly relevant. It addresses sim-to-real transfer by providing a good initial policy and enabling adaptation to unseen dynamics.
- **Explicit Baseline Comparisons**: The structured comparison against fixed PID, PID-PSO, and PID-DRL is a relevant experimental design pattern for evaluating incremental contributions in control systems.
- **Focus on Multi-DOF**: The application to a 5-DOF arm is partially relevant, as our domain includes industrial robotics and manipulation tasks which often involve multi-DOF systems. However, the paper's model is kinematic and simulated, which is a weaker match for contact-rich or highly dynamic real-world tasks.

## Limitations
The approach is tested only in simulation on a kinematic model. Future work needed includes expansion to arms with more degrees of freedom, real-time testing, exploration of alternative neural architectures, reduction of computational demands, and evaluation in more complex, dynamic environments.

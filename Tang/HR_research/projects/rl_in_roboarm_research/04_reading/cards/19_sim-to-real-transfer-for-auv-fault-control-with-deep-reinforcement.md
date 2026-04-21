# Paper Note Card

## Citation
- **title**: Sim-to-Real transfer for AUV fault control with Deep Reinforcement Learning
- **source_file**: 26/26/full.md
- **venue**: Not specified in the provided body text.
- **year**: Not specified in the provided body text.

## Read Coverage
- **mode**: full_body
- **sections_seen**: Introduction, II. SIMULATION TOOLS, III. DRL MODEL TRAINING, IV. EVALUATION AND RESULTS, V. CONCLUSION
- **evidence_quality**: Complete for described methodology and qualitative results. Quantitative results are presented via comparative trajectory figures but without explicit numerical metrics (e.g., error percentages).

## Problem
The paper addresses the challenge of applying Deep Reinforcement Learning (DRL) for fault-tolerant control (FTC) in Autonomous Underwater Vehicles (AUVs). Training DRL directly on physical AUVs is impractical. A significant sim-to-real gap exists due to modeling discrepancies, sensor noise, and environmental unpredictability. The paper focuses on transferring a DRL-based control reallocation strategy from simulation to a physical AUV to handle actuator faults.

## Method
The methodology uses open-access tools. The AUV (BlueROV2 Heavy) is modeled in Gazebo with the UUV Simulator plugin. A DRL agent is trained using Stable Baselines3 (SAC algorithm) via a custom OpenAI Gym/ROS interface. Two control approaches are mentioned: an end-to-end DRL controller and a DRL model that outputs weights for a control allocation matrix. To enhance robustness, **domain randomisation** is applied during training: each episode randomly selects a thruster and a fault intensity (total or partial failure). A **delayed feedback mechanism** accounts for vehicle inertia. The trained model is first transferred to a second simulator (LOTUSim) for validation, then to the physical AUV.

## Key Contributions
- Presents a full pipeline using open-access tools (Gazebo/UUV Simulator, ROS, Stable Baselines3) for sim-to-real DRL transfer for AUV fault control.
- Demonstrates successful transfer of a DRL-based control reallocation strategy across two different simulators and onto a physical BlueROV2 Heavy AUV.
- Employs domain randomisation over fault scenarios and a delayed feedback mechanism to improve robustness and real-world transferability.

## Data / Experimental Setup
- **AUV Model**: BlueROV2 Heavy (6-thruster configuration).
- **Simulators**: Primary training in Gazebo with UUV Simulator (ROS1). Validation transfer to LOTUSim simulator (ROS2, Gazebo Harmonic) with Unity visualization.
- **Physical Test**: Real BlueROV2 Heavy in a test pool, using a camera-based ArUco marker system for localization.
- **Fault Scenarios**: Actuator faults, including total failures and partial faults (reduced efficiency).
- **Controller Baselines**: Compared against a "standard controller" (unspecified details).
- **Key Quantitative Results**: Evidence is qualitative from figures. Figure 4 (simulation) and Figures 6 & 7 (real-world) show that the DRL-based controller maintains a straighter trajectory under thruster failure compared to the standard controller, which deviates significantly. No RMSE or exact error metrics are reported in the provided text.

## Useful Ideas For Our Project
- **Domain Randomisation for Faults**: Highly relevant. Randomising fault type and intensity during training is a direct and practical method to improve policy robustness for contact-rich manipulation or actuator failure scenarios in robotic arms.
- **Delayed Feedback Mechanism**: Partially relevant. Accounting for system inertia via delayed reward feedback could be adapted for robotic arms with high inertia or communication delays in sim-to-real transfer.
- **Two-Stage Simulator Transfer**: Weakly relevant. Validating in a second simulator (LOTUSim) before real transfer is a good sanity check, but may be less critical for robotic arms where high-fidelity simulators (e.g., MuJoCo, Isaac Sim) are standard.
- **Control Reallocation via DRL**: Partially relevant. The concept of using DRL to dynamically reallocate control authority is analogous to handling joint failures or contact constraints in robotic arm manipulation, though the implementation (thruster matrix) differs.

## Limitations
- **Quantitative Metrics**: The paper lacks precise quantitative performance metrics (e.g., tracking error, success rate), relying on visual trajectory comparisons.
- **Real-World Imperfections**: The physical experiment showed trajectory deviations due to sensor inaccuracies, a tether causing drift, and a loss of information from converting DRL thruster commands to the vehicle's force command interface.
- **Fault Scope**: Only single thruster faults are explicitly demonstrated; simultaneous or complex fault combinations are not addressed.
- **Baseline Detail**: The "standard controller" used for comparison is not described, making the performance improvement difficult to assess objectively.

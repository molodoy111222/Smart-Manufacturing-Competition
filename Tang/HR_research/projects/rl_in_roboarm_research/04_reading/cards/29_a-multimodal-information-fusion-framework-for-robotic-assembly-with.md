# Paper Note Card

## Citation
- **title**: A Multimodal Information Fusion Framework for Robotic Assembly with Deep Reinforcement Learning
- **source_file**: 35/35/full.md
- **venue**: *Not specified in provided summaries*
- **year**: *Not specified in provided summaries*

## Read Coverage
- **mode**: chunked_body
- **sections_seen**: Abstract, Introduction, Method (including Visual Features, Force Features, Multimodal Information Fusion, Soft Actor-Critic, State Space, Action Space, Reward Function), Experiments (including Visual Feature Extraction Experiments, Simulation, Physical), Conclusion
- **evidence_quality**: High, with specific quantitative results and detailed methodological descriptions provided across chunks.

## Problem
Robotic assembly traditionally relies on precise, inflexible programming. Applying reinforcement learning (RL) is challenging due to high data requirements, the curse of dimensionality from multimodal sensory inputs (vision, force), high training costs/safety risks in the real world, and poor sim-to-real transfer caused by parameter deviations between simulation and physical environments.

## Method
A framework that fuses visual and force data for Deep RL. **Visual features** are extracted using a pre-trained, lightweight SqueezeNet CNN (with Fire modules) to output a 1D feature representing relative pose. **Force features** from a 6D F/T sensor are filtered and normalized. **Multimodal fusion** uses a hierarchical approach: feature-level fusion concatenates the 1D visual and 6D force features into the state vector; decision-level fusion integrates visual features with the action space. This fused state is used by a **Soft Actor-Critic (SAC)** agent with a stochastic policy. The state space is [Fx, Fy, Fz, Tx, Ty, Tz, t, V], the action space is [Px, Py, Pz, Ox, Oy, Oz], and the reward function combines step penalties, force/torque threshold penalties, and a success reward.

## Key Contributions
1.  Proposes a hierarchical multimodal information fusion framework (feature-level and decision-level) for robotic assembly.
2.  Employs a lightweight SqueezeNet for efficient, real-time visual feature extraction.
3.  Demonstrates a sim-to-real transfer strategy involving simulation pre-training and fine-tuning the visual network on a small real-world dataset.

## Data / Experimental Setup
- **Simulation**: Built in CoppeliaSim with a robot, gripper, camera, F/T sensor, and peg-in-hole workpiece.
- **Physical Platform**: UR5 robot, OnRobot HEX-E QC F/T sensor, customized RG2 gripper, Intel RealSense D435i camera.
- **Visual Dataset**: 1061 simulation images categorized into four positional classes around the hole (excluding errors <1mm). Images (320x256) were normalized and augmented (±10° rotation, ±15% brightness). Split 8:1:1 (train:test:val).
- **Training**: 1000 episodes, 50 exploration steps/episode. Replay buffer 10^6, batch size 128, discount 0.99, learning rate 3×10^-4.
- **Most Important Quantitative Results**:
    - **Simulation Testing (100 episodes)**: M-SAC success rate = 98%, baseline SAC = 91%.
    - **Physical Testing (100 episodes)**: M-SAC success rate = 94%, baseline SAC = 12%.

## Useful Ideas For Our Project
- **Multimodal Fusion Hierarchy**: Highly relevant. Our project involves contact-rich manipulation (e.g., pick-and-place, assembly), where combining vision and force/torque is critical for robust policy learning, especially for sim-to-real.
- **Lightweight Network for Real-Time Feature Extraction**: Highly relevant. Using an efficient network like SqueezeNet addresses the need for real-time control in industrial robotics, a key concern for a deployable MVP.
- **Sim-to-Real Transfer via Visual Network Fine-tuning**: Partially relevant. The strategy of training primarily in simulation and fine-tuning a perception module on limited real data is a credible, sample-efficient approach for our domain. However, its success may depend heavily on the specific task and sensor setup.

## Limitations
The baseline SAC algorithm performed very poorly in the physical environment (12% success), indicating that the simulation exploration strategy and force/torque dynamics did not transfer effectively. The study focused on a relatively simple peg-in-hole task; the framework's scalability to more complex, multi-step assembly operations is not validated.

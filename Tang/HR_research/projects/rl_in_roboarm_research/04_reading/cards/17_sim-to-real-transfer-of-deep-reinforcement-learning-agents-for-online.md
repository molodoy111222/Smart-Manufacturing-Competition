# Paper Note Card

## Citation
- title: Sim-to-Real Transfer of Deep Reinforcement Learning Agents for Online Coverage Path Planning
- source_file: 24/24/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, Coverage Path Planning (CPP) formulation, Map Representation, Sim-to-Real Transfer, Real-Time RL, Problem Definition as POMDP, Observation Space, Action Space, Reward Function, Agent Architecture, Parallel Training Architecture, Experimental Setup (Simulation & Real-World), Results for Exploration and Lawn Mowing, Ablation Studies, Generalization Test, Energy Efficiency, Conclusion, Limitations, Appendices.
- evidence_quality: High. Summaries contain specific methodological details, quantitative results, and experimental parameters extracted from the paper body.

## Problem
Online Coverage Path Planning (CPP) in unknown environments requires flexible, real-time planning during mapping. Deploying Deep Reinforcement Learning (RL) on physical robots is challenging due to the sim-to-real gap (e.g., dynamics/sensing mismatch, non-Markovian dynamics, computational delays), slow training convergence requiring millions of iterations, and the risk of damage during early real-world training.

## Method
An end-to-end deep RL approach for continuous control. Key components: 1) A multi-scale, egocentric map representation using frontier maps for long-term planning. 2) A novel reward function combining area coverage with a total variation (TV) term to promote complete coverage and avoid stripes/holes. 3) The Scale-Grouped CNN (SGCNN) agent architecture for efficient multi-scale feature processing. For sim-to-real transfer: a semi-virtual setup uses a real robot with simulated lidar/obstacles and real kinematics. Real-world discrepancies are addressed by incorporating measured accelerations, action delays (50 ms), and a history of past actions into the observation. A parallel training architecture (two threads) enables online fine-tuning by performing model updates concurrently with robot operation.

## Key Contributions
1. A continuous deep RL formulation for online CPP with a multi-scale frontier map observation space and a TV-based reward.
2. The SGCNN architecture for efficient processing of multi-scale map features.
3. A practical sim-to-real transfer strategy using a semi-virtual environment and a parallel RL training architecture for safe, efficient online fine-tuning on a physical robot.
4. Extensive empirical evaluation showing the policy outperforms frontier-based baselines in simulation and successfully transfers to real robots with fine-tuning.

## Data / Experimental Setup
- **Simulation Training**: Soft Actor-Critic (SAC) with 2-8M iterations, batch size 256, replay buffer 5e5, learning rate 2e-5. Three task settings: omnidirectional exploration (360° lidar), non-omnidirectional exploration (180° lidar), and lawn mowing. Training uses curriculum learning (goal coverage 90%→99%) and randomized maps.
- **Real-World Setup**: Husqvarna robotic lawnmower (HRP) in a 12x12m arena with motion capture for pose. Simulated lidar (360° FOV, 24 rays). Parameters: max lin./ang. velocity (0.26 m/s, 1 rad/s), max acceleration (0.5 m/s², 2 rad/s²), action delay 50 ms. Fine-tuning uses learning rate 5e-6.
- **Key Quantitative Results**:
    - On Explore-Bench (omnidirectional exploration), the method achieved T90=556s and T99=1061s, outperforming frontier-based baselines and Active Neural SLAM.
    - For lawn mowing, the method's T90=310 min and T99=409 min, outperforming online TSP but was 35-51% slower than offline BSA.
    - The SGCNN (0.8M params) achieved 97.8% mowing coverage vs. 93.2% for a naive CNN and 81.4% for an MLP.
    - A higher-order policy (with past actions in observation) fine-tuned for 60k steps in the real world achieved T90=6.7 min, T99=10.2 min, surpassing a fine-tuned first-order policy.

## Useful Ideas For Our Project
- **Parallel Training Architecture for Real-Time RL**: Highly relevant. The two-thread system for concurrent data collection and model updates is a practical solution for online learning on physical robots, directly applicable to robotic arm control where idle time during updates is wasteful.
- **Incorporating Real-System Dynamics into Simulation**: Highly relevant. Measuring and simulating real actuator delays, accelerations, and including action history directly addresses the sim-to-real gap for control systems, crucial for precise robotic arm manipulation.
- **Multi-Scale Feature Representation with SGCNN**: Partially relevant. The principle of efficient, scale-separated feature processing could inspire network architectures for vision-based robotic manipulation, though the specific map-based representation is less directly applicable.
- **TV-based Reward for Structured Exploration**: Weakly relevant. While promoting complete coverage is specific to CPP, the concept of a reward shaping term to encourage smooth, efficient trajectories could be adapted for contact-rich manipulation tasks to reduce erratic movements.

## Limitations
1. **Accurate Pose Assumption**: Real-world experiments relied on a motion capture system; though simulation showed robustness to noise, dependence on accurate localization remains a limitation for deployment without such infrastructure.
2. **Simulated Sensing**: The semi-virtual setup used simulated lidar and obstacles, not testing real sensor perception challenges like noise, artifacts, or novel object detection.
3. **Static Environments**: The method does not explicitly model or train with dynamic obstacles. A brief test involved marking detected objects as obstacles, but systematic handling is future work.
4. **Task Specificity**: The method is designed and evaluated for coverage tasks; its direct applicability to other manipulation tasks (e.g., pick-and-place) is not demonstrated.

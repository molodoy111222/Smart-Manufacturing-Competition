# Paper Note Card

## Citation
- title: Multi-Task Deep Reinforcement Learning for Terahertz NOMA Resource Allocation With Hybrid Discrete and Continuous Actions
- source_file: 6/6/full.md
- venue: Unknown
- year: Unknown

## Read Coverage
- mode: chunked_body
- sections_seen: D RIVEN by the dramatic growth in the number of mobiledevices, multiple Tera-bit, Problem Setup, Method, B. Signal-to-Noise-Plus-Interference Ratio (SINR), A. State, B. Action, C. Reward, B. Actor, C. Critic, Experiments, A. Simulation Parameters of THz-NOMA Networks, B. Setup of DRL Training, D. Complexity and Running Time, Conclusion
- evidence_quality: Quantitative results are reported for throughput, fairness, and running time comparisons, but some methodological details (e.g., state simplification, reward scaling) are approximations.

## Problem
The problem is the long-term joint beamforming, bandwidth, and power (BBP) allocation in Terahertz NOMA (THz-NOMA) networks to maximize throughput. This is an NP-hard optimization problem with a hybrid action space (continuous power/sub-array ratios and discrete sub-band allocation). Existing non-learning solutions have prohibitively high complexity, while prior RL/DRL methods suffer from issues like action quantization, computational burden for reward calculation, and memory overhead.

## Method
The proposed DISCO (hybrid Discrete and Continuous actions) algorithm is a multi-task deep reinforcement learning method. It combines an actor-critic (AC) structure for discrete sub-band allocation with a deep deterministic policy gradient (DDPG) structure for continuous power and sub-array ratio allocation. The actor uses a multi-task neural network with shared layers for state feature extraction and task-specific output heads. The critic evaluates actions using a Q-network. Training employs an ε-greedy strategy, experience replay, target networks, and learning rate decay to improve convergence and avoid local optima.

## Key Contributions
- A multi-task DRL framework designed for hybrid discrete-continuous action spaces in resource allocation.
- An action representation that inherently satisfies system constraints (total power, total sub-arrays, and a maximum of two users per sub-band).
- A significant reduction in the output dimension for sub-band allocation from $\binom{4}{2}^{KM}$ to $\binom{4}{2}KM$ via the multi-task structure.
- Demonstrated performance gains in throughput and computational efficiency over non-learning and conventional DRL benchmarks.

## Data / Experimental Setup
- **Simulation Environment**: A downlink THz-NOMA network with a base station using 10 beams, 64 sub-arrays, and 10 sub-bands (275-325 GHz). Each beam serves a cluster of 4 randomly distributed users.
- **Training**: 200 episodes with a batch size of 256, using PyTorch. The state is defined as the observed SINRs for all sub-bands.
- **Baselines**: Compared against a greedy algorithm, a proportional fairness-based method, DDPG, and AC.
- **Key Quantitative Results**:
    - With 10 beams, DISCO achieved 1.47 Tbps throughput, outperforming the greedy algorithm (1.31 Tbps) by 12.7% and the proportional fairness method (1.34 Tbps) by 9.7%.
    - DISCO improved throughput over DDPG by 49% and over AC by 174%.
    - Jain’s fairness index was 0.653 (DISCO) vs. 0.908 (greedy), 0.442 (proportional fairness).
    - Running time per time slot: DISCO (0.138 s), greedy algorithm (3.567 s), proportional fairness (0.080 s).

## Useful Ideas For Our Project
- **Multi-task DRL for Hierarchical Control**: The paper's multi-task architecture, with shared feature extraction and task-specific heads, could be partially relevant for robotic control problems that require coordinating different sub-policies (e.g., high-level task selection and low-level continuous control). However, the direct application is limited as the tasks here are tightly coupled resource allocations, not necessarily hierarchical.
- **Hybrid Action Space Handling**: The method of handling hybrid discrete-continuous actions via a combined AC/DDPG framework is weakly relevant. Robotic tasks often involve discrete mode switches (e.g., grasp type) and continuous motion, but the specific implementation is tailored for wireless resource constraints.
- **Constraint-Satisfying Action Design**: The action representation that automatically satisfies system constraints (e.g., sum-to-one ratios) is a useful idea. For robotics, designing policy outputs that inherently obey kinematic or dynamic limits could simplify training and ensure safety, making this partially relevant.

## Limitations
- Assumes perfect successive interference cancellation (SIC) in NOMA, justified by prior work but may not hold in all conditions.
- Uses a simplified state representation (only SINRs) as an approximation of the full network state due to partial observability, which may lose information.
- The action design rounds down continuous ratios to integer sub-array counts, leading to potential resource underutilization.
- Performance evaluation is based on a specific simulated THz-NOMA topology; generalizability to other network configurations or real-world deployments is not proven.

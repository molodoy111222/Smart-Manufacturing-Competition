# Paper Note Card

## Citation
- **title**: Dynamic Split Computing Framework for Multi-Task Learning Models: A Deep Reinforcement Learning Approach
- **source_file**: 23/23/full.md
- **venue**: Not specified
- **year**: Not specified

## Read Coverage
- **mode**: chunked_body
- **sections_seen**: Introduction, Related Work, Method, IV. MARKOV DECISION PROCESS, A. STATE SPACE, B. ACTION SPACE, C. COST FUNCTION, Experiments, A. CONVERGENCE PROCESS, B. EFFECT OF W, C. EFFECT OF ω, D. EFFECT OF D, E. EFFECT OF $N _ { T }$, F. GENERALIZATION CAPABILITY, Conclusion
- **evidence_quality**: High. Summaries contain specific quantitative results, detailed method formulation, and experimental parameters.

## Problem
Prior split computing schemes are designed for single-task models and fail to effectively support Multi-Task Learning (MTL) models, which have a shared backbone and multiple task-specific branches. The many possible distribution options for these branches, combined with dynamically fluctuating computing resources at the IoT device and edge cloud, make it difficult to minimize task completion time and energy consumption.

## Method
The proposed D2SCF (DRL-based Dynamic Split Computing Framework) splits an MTL model into a head model (shared layers) and several tail models (task-specific output branches). An IoT device decides whether to execute the head and each tail model locally or on the edge cloud. This decision problem is formulated as a Markov Decision Process (MDP) with a state space of channel gain and available computing powers, a binary action space for each model component, and a cost function combining energy consumption and average task completion time. The MDP is solved using the Deep Deterministic Policy Gradient (DDPG) algorithm.

## Key Contributions
*   Proposes a novel split computing framework specifically designed for MTL model architectures.
*   Formulates the dynamic model splitting problem for MTL as an MDP to jointly minimize task completion time and device energy consumption.
*   Solves the MDP using a model-free DRL algorithm (DDPG) that adapts to dynamic network and resource conditions without prior environment knowledge.
*   Demonstrates that D2SCF reduces average task completion time by more than 50% compared to a conventional split scheme while maintaining low device energy consumption.

## Data / Experimental Setup
*   **MTL Model**: One head model (20 CPU cycles, 0.2 energy units) and eight tail models with varying CPU cycles (100,100,50,50,20,20,10,10) and energy consumption (1,1,0.5,0.5,0.2,0.2,0.1,0.1).
*   **Data**: Input data (I) = 20 MB, Intermediate data (D) = 10 MB.
*   **Resources**: IoT device computing power ~ U(150,200) GFLOPS; Edge server ~ U(300,400) GFLOPS.
*   **Channel**: Rayleigh fading, bandwidth (W) = 20 MHz.
*   **Baselines**: SPLIT (head on IoT, tails on edge), RANDOM, EDGE-ONLY, IoT-ONLY.
*   **Key Quantitative Results**:
    *   Achieves ~50% reduction in average task completion time compared to the SPLIT baseline at W=20 MHz.
    *   When the number of tail models (N_T) is 20, D2SCF's total cost is less than one-third of the IoT-ONLY scheme.
    *   A fixed-trained model generalizes well, showing only a 2.33% increase in average total cost compared to a model retrained for each specific environment.

## Useful Ideas For Our Project
*   **MTL Model Splitting Structure (Partially Relevant)**: The conceptual split of a model into shared (head) and task-specific (tail) components is analogous to hierarchical control or multi-task learning in robotics. This structural insight could inform the design of modular policies for different manipulation subtasks.
*   **DDPG for Dynamic Decision-Making (Weakly Relevant)**: The use of DDPG to make real-time, continuous control decisions (here, offloading decisions) based on system state (resources, channel) is methodologically similar to using RL for low-level robotic control. However, the state/action spaces and objectives are entirely different (network vs. physical state).
*   **Joint Optimization of Time and Energy (Weakly Relevant)**: The multi-objective cost function balancing completion time and energy is a common theme in robotics (e.g., balancing task speed and power consumption), though the specific metrics and constraints differ.

## Limitations
The framework assumes intermediate data transmission may pose security risks, noting the need for advanced protection techniques as future work. Furthermore, the retraining strategy for different environments can suffer from overfitting or optimization instability, sometimes leading the retrained model to underperform compared to a fixed, generalized model.

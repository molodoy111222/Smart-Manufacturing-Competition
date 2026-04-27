# Paper Note Card

## Citation
- title: Decoupling Patrolling Tasks for Water Quality Monitoring: A Multi-Agent Deep Reinforcement Learning Approach
- source_file: 9/9/full.md
- venue: Not specified in summaries
- year: Not specified in summaries

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, A. THE PATROLLING PROBLEM, B. SCENARIO AND ASSUMPTIONS, 1) LAKE MAP, 2) LAKE’S CONTAMINATION, 3) VEHICLE MOVEMENT, 4) COMMUNICATION, A. MULTITASK REINFORCEMENT LEARNING, B. DEEP Q-LEARNING, Method, D. COLLISION AVOIDANCE MECHANISMS, E. MULTITASK MULTIAGENT DEEP Q-NETWORK, F. STATE REPRESENTATION, 1) SHARED ELEMENTS, 2) INDIVIDUAL ELEMENTS, G. REWARD FUNCTIONS, Experiments, A. METRICS, B. SIMULATION SETTINGS, C. COMPARISON OF POLICY STRATEGIES, D. GENERALIZATION, Discussion, Conclusion
- evidence_quality: Good, with quantitative results and detailed method description.

## Problem
The paper addresses monitoring pollution in Lake Ypacaraí (60 km²) using a fleet of Autonomous Surface Vehicles (ASVs). The lake suffers from pollution causing eutrophication and cyanobacteria blooms. Manual sampling is impractical. The multi-ASV patrolling problem is NP-hard, partially observable, and dynamic. The objective is to minimize the average idleness of graph nodes weighted by a dynamic contamination importance map, subject to battery limits, non-navigable zones, and collision avoidance.

## Method
A two-phase patrolling strategy: exploration (homogeneous coverage) and intensification (focus on contaminated areas), with a smooth transition controlled by a variable ν. Uses a Multitask Multiagent Deep Reinforcement Learning (MT-MADRL) approach with Deep Q-Learning. The PSMA-MDQN architecture employs a single shared neural network (shared Feature Extractor) with two separate dueling output heads (one per task) for homogeneous agents. It uses parameter sharing, a single replay buffer, and decoupled rewards (Exploration Reward and Intensification Reward). Incorporates Censoring-DQL to handle non-navigable terrain and a SafeConsensus algorithm for collision avoidance. The state is a 4-channel normalized egocentric image: idleness map, importance map, agent's own position, and other agents' positions.

## Key Contributions
- A decoupled, two-phase (exploration/intensification) multi-agent patrolling framework for dynamic environmental monitoring.
- The PSMA-MDQN architecture: a parameter-sharing multi-agent dueling DQN with two task-specific heads, enabling efficient multitask learning with fewer parameters.
- Integration of collision avoidance (SafeConsensus) and terrain constraints (Censoring-DQL) within the DRL framework.
- Demonstration that the approach outperforms both heuristic planners and alternative DQN baselines in simulation.

## Data / Experimental Setup
- **Environment**: Gym simulation of Lake Ypacaraí, discretized into a grid (each cell 290m × 290m). Contamination is modeled via brownian movement of discrete particles, converted to a dynamic map.
- **Agents**: 4 ASVs with a detection radius of 580m, movement length of 580m per step (8 cardinal directions), and a distance budget of 58 km.
- **Training**: 10,000 episodes in Python/PyTorch. Replay memory of 1,000,000, batch size 64, target network update every 1000 steps, epsilon decay from 1.0 to 0.05 over first 50% of episodes, γ=0.99, learning rate 1e-4.
- **Phasing**: Exploration (ν=1) for first 30% of an episode, Transition (ν from 1 to 0) from 30% to 60%, Intensification (ν=0) for final 40%.
- **Metrics**: Instantaneous/Average Global Idleness (IGI, AGI), Instantaneous/Average Global Weighted Idleness (IGWI, AGWI), Percentage of map visited (PV(t)).
- **Key Quantitative Results**:
    - PSMA-MDQN outperforms Single-Phase DQN by an average of 17% on the intensification task (IGWI reduction) and covers 29% more map (PV) on average.
    - It outperforms Task-Specific DQN by 6% in exploration (IGI reduction) and 13% in intensification (IGWI reduction), while using 1.96 times fewer neural network parameters.
    - It outperforms heuristic planners: Lawn Mower Path Planner (LMPP) by 35% on average, Random Wanderer Path Planner (RWPP) by 20% on average, and Particle Swarm Optimization-based Path Planner (PSOPP) by an average of 26%.

## Useful Ideas For Our Project
- **Multitask RL with Shared Feature Extractor**: The use of a shared network with task-specific heads for exploration and exploitation phases is highly relevant for robotic manipulation tasks that may have distinct sub-tasks (e.g., search/grasp or free-space vs. contact-rich motion). This architecture promotes parameter efficiency and knowledge transfer.
- **Decoupled Reward Design**: The explicit separation of exploration and intensification rewards, normalized by detection radius and with a redundancy penalty, is partially relevant. For manipulation, similar decoupling could be applied to reward sparse discovery (finding an object) versus dense performance (precise placement).
- **Collision Avoidance Integration**: The integration of a consensus-based collision avoidance mechanism (SafeConsensus) within the RL loop is weakly relevant. While our domain involves a single robotic arm, the principle of embedding safety constraints (like joint limits or obstacle avoidance) directly into the action selection could be adapted.
- **State as Egocentric Image**: Using a multi-channel egocentric image (combining task-specific maps and agent positions) as state is partially relevant. For a robotic arm, an egocentric view could combine depth/segmentation with target and obstacle locations, though the spatial representation would differ.

## Limitations
- The method assumes agents are homologous in actions and observations.
- The environment is partially observable with initially unknown contamination.
- Collision avoidance relies on heuristic conditional decision-making.
- Obstacles within the lake are not modeled in simulation, assumed handled by local reactive planners.
- Battery life is a significant constraint, terminating missions when a maximum travel distance is reached.
- Heuristic baselines have specific flaws (LMPP is slow/redundant, RWPP lacks coordination, PSOPP suffers from swarming).
- Future work suggests multi-objective optimization, adding new tasks, and incorporating battery level as a decision variable.

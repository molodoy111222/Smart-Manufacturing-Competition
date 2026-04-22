# Paper Note Card

## Citation
- title: A Motion Planning Approach of Mobile Robots Based on Multi-Task Deep Reinforcement Learning
- source_file: 7/7/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, Problem Setup, Method, C. Deep Reinforcement learning Setup, Experiments, Conclusion
- evidence_quality: Good coverage of method and experimental setup; some quantitative results are reported.

## Problem
Motion planning for mobile robots using deep reinforcement learning faces issues in dynamic environments: slow convergence speed, insufficient planning success rate, and conflicts between the sub-tasks of goal orientation and obstacle avoidance.

## Method
Proposes a multi-task deep reinforcement learning approach. Decomposes motion planning into two subtasks: goal orientation and obstacle avoidance, each with its own set of critic networks. Builds on the Twin Delayed Deep Deterministic policy gradient (TD3) algorithm. Incorporates PCGrad to project conflicting gradients when cosine similarity is negative, alleviating gradient conflicts. Improves policy evaluation from single-step to a multi-step target. Designs reward functions using an artificial potential field (APF) idea for obstacle avoidance.

## Key Contributions
- A task decomposition architecture for mobile robot motion planning into goal-oriented and obstacle avoidance subtasks.
- Integration of PCGrad with TD3 for multi-task DRL to handle gradient conflicts.
- An improved multi-step policy evaluation method within TD3.
- Incorporation of APF into the reward function to guide obstacle avoidance in dynamic environments.

## Data / Experimental Setup
- Simulation environment: Gazebo simulator, using a modified open-source world model with static obstacles and a moving pedestrian as a dynamic obstacle.
- State space: Lidar data, distance and angle to target, previous action.
- Action space: Continuous linear velocity [0,1] m/s and angular velocity [-1,1] rad/s.
- Training: Episode ends when target reached, collision occurs, or after 500 steps. Robot and target positions are randomized each episode.
- Evaluation: Using trained network parameters over 500 motion planning tasks to record success rate.
- Convergence episodes: TD3 without APF ~2700 episodes, TD3 with APF ~2300 episodes, proposed approach ~1500 episodes.

## Useful Ideas For Our Project
- Multi-task decomposition for robotic control: Decomposing a complex manipulation task into subtasks could simplify learning and improve performance.
- PCGrad for gradient conflict mitigation: Could help stabilize training in multi-task RL with competing objectives.
- APF-inspired reward shaping for obstacle avoidance: Designing dense rewards using potential fields could improve safety and guide exploration in cluttered environments.
- Multi-step policy evaluation improvement: Potentially improving value estimation and sample efficiency.

## Limitations
The paper suggests future work: PCGrad could be combined with other multi-task learning methods, and the task decomposition could be made more detailed. The study is conducted in simulation (Gazebo) with a single dynamic obstacle type, which may limit generalizability to more complex real-world dynamics.

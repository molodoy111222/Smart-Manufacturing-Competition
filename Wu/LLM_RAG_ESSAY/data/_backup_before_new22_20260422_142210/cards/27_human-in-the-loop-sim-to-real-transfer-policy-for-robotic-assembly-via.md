# Paper Note Card

## Citation
- title: Human-in-the-loop sim-to-real transfer policy for robotic assembly via reinforcement learning
- source_file: 33/33/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Abstract, Introduction, Related Work, Method, B. Simulation Environment, C. Sim-to-real transfer, Experiments, B. Comparison Study, Conclusion
- evidence_quality: Good, with specific quantitative results and method details from the experiments and method sections.

## Problem
The paper addresses sparse rewards in robotic assembly, where agents only receive a reward signal at the end of an episode, leading to inefficient exploration. It also tackles poor generalization requiring retraining for new positions and the sim-to-real gap caused by dynamics discrepancies, sensor noise, and friction model variations.

## Method
The proposed framework integrates Deep Deterministic Policy Gradient (DDPG) with Hindsight Experience Replay (HER) and Behavior Cloning (BC). HER relabels failed trajectories by redefining the goal to address sparse rewards. BC uses human demonstration data to reduce exploration, incorporated via a behavior cloning loss in the actor update. For sim-to-real transfer, a human-in-the-loop online correction method is used: a human operator intervenes via teleoperation to build a correction dataset. A correction network with a gating function then integrates corrected actions with the simulation policy's actions for deployment.

## Key Contributions
- A combined DDPG+HER+BC algorithm for efficient learning in sparse-reward assembly tasks.
- A human-in-the-loop online correction strategy for sim-to-real transfer, using a correction network and gating mechanism.
- Demonstration of improved training efficiency, success rate, and generalization over baselines in both simulation and real-world transfer.

## Data / Experimental Setup
- Simulation: MuJoCo environment with a 6-DOF UR5 arm and two-finger gripper. Task: gear assembly onto a shaft.
- State space: [x_t, y_t, z_t] (end-effector). Action space: [δx, δy, δz]. Sparse reward: 0 if within ε=0.02 of goal, else -1.
- Training: Each run begins with 100 random seed steps, after which 128 samples are drawn per step for updates.
- Real-world: Collected 60 trajectories with 309 human corrections for the correction network.
- The proposed algorithm (DDPG+HER+BC) achieves higher initial rewards and converges fastest, stabilizing around 100 episodes near -5.
- For generalization assessment, neural networks from the 900th episode were evaluated on 100 randomized assembly tasks in the same simulation environment, with each task requiring completion within 200 steps.
- Simulation success rates: DDPG+HER+BC 97%, DDPG+HER 96%, DDPG+BC 94%, DDPGfD 65%, DDPG 0%.
- Simulation average steps: DDPG+HER+BC 75, DDPG+HER 90, DDPG+BC 110.
- Sim-to-real success rates: Simulation policy 76% (38/50), Corrected general policy 94% (47/50).

## Useful Ideas For Our Project
- Combining HER and BC for sparse-reward manipulation.
- Human-in-the-loop online correction for sim-to-real transfer.
- Fixed initial pose training with randomized evaluation for generalization assessment.

## Limitations
Limitations are not explicitly discussed in the provided chunks.

# Paper Note Card

## Citation
- title: Adaptive Control Scheme for USV Trajectory Tracking Under Complex Environmental Disturbances via Deep Reinforcement Learning
- source_file: 17/17/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method, III. TRAJECTORY-TRACKING CONTROL SCHEME BASED ON DRL, IV. TRAJECTORY-TRACKING CONTROLLER BASED ON HYBRID PRIORITY TD3, B. Hybrid Priority Experience Replay, Experiments, A. Simulation Environment Setups, B. Control Policy Training Setups, Conclusion
- evidence_quality: Good, with specific quantitative results from experiments.

## Problem
High-precision trajectory tracking for Unmanned Surface Vehicles (USVs) in complex, dynamic marine environments. Existing methods have poor practicality due to using simple mathematical models instead of real data. Traditional control methods suffer from high computational complexity and poor portability, while DRL methods face challenges with sampling efficiency and bias in experience replay.

## Method
Proposes ACED-DRL: an adaptive control scheme using Deep Reinforcement Learning. Constructs a realistic, time-varying multi-element marine environment model from real data (ECMWF & CMEMS). Formulates tracking as an MDP with a state space integrating USV motion parameters, environmental information, and Line-of-Sight guidance. Uses a Hybrid Priority TD3 agent with a novel Hybrid Priority Experience Replay (HPER) mechanism. HPER combines Temporal-Difference error and reward value for sampling priority, with annealing and importance sampling for bias correction.

## Key Contributions
1. A realistic marine environment model built from actual oceanographic and meteorological data.
2. A novel Hybrid Priority Experience Replay (HPER) mechanism for DRL, improving sample efficiency.
3. The integrated ACED-DRL control scheme, demonstrating superior tracking accuracy and robustness compared to baselines.

## Data / Experimental Setup
- Environment: Real marine data (ocean currents, winds) from ECMWF and CMEMS for a South China Sea region, interpolated to 120×120 grids.
- Training: 10,000 episodes, max 500 steps/episode, control period 1s.
- Reference Trajectories: RT1 (sinusoidal: y = 30 sin(3/50 x) + 50) and RT2 (polyline).
- Baselines: Compared against TD3, DDPG, and a model-based MPC.
- HPER accelerates learning speed by about 1000 episodes compared with the TD3 algorithm.
- ACED-DRL performs better than others, and after the model converges, the fluctuation range of the reward obtained by the agent is smaller.
- The MPC algorithm average inference time is around 188.5 ms.

## Useful Ideas For Our Project
- Hybrid Priority Experience Replay (HPER): The mechanism for prioritizing experiences based on both TD-error and reward could be adapted to improve sample efficiency in robotic manipulation tasks.
- Integration of Realistic Disturbance Models: The methodology of using real sensor/data-driven disturbance models to train more robust policies could inspire similar approaches for sim-to-real transfer in robotic manipulation.
- MDP State Formulation with Guidance: The principle of enriching the state with task-specific heuristic information could be useful for hierarchical robotic control.

## Limitations
The USV dynamics model is simplified to 3-DoF, ignoring heave, roll, and pitch to maintain DRL training efficiency. Several nonlinear dynamics under complex environmental disturbances are not fully modeled. The study is simulation-based; future work requires real-world USV experiments. The method's performance in extreme weather conditions, while better than baselines, still shows a slight decline.

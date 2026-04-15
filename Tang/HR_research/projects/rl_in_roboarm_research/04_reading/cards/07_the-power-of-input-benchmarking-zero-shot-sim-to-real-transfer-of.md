# Paper Note Card

## Citation
- title: The Power of Input: Benchmarking Zero-Shot Sim-to-Real Transfer of Reinforcement Learning Control Policies for Quadrotor Control
- source_file: 15/15/full.md
- venue: IEEE
- year: 2024

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, Method, Problem Setup, Training and Implementation Details, Experiments, Discussion, Conclusion
- evidence_quality: Moderate. Summaries include specific method details and some quantitative results from tables, but not all numerical results are fully enumerated in the provided chunks.

## Problem
There is no consensus on the optimal input (observation) configuration for Deep Reinforcement Learning agents controlling quadrotors. Providing full state information may be redundant, complicate learning, or be infeasible on real platforms. The core questions are whether more input information improves performance and if redundant information harms the RL optimization process, specifically for zero-shot sim-to-real transfer in point-to-point navigation tasks.

## Method
The method conducts a benchmark analysis of different observation space configurations for DRL agents. Agents are trained in simulation using the Soft Actor-Critic (SAC) algorithm within an asymmetric actor-critic framework. The action space is collective thrust and body rates (CTBR). Eight distinct agents are trained, each with a different observation space built from combinations of: position error (in world `e_W` or body `e_B` frame), the rotation matrix `R`, angular velocities `ω`, and the previous control action `u(k-1)`, using a history of H=10 observations. Training employs domain randomization (mass, inertia, gravity bias, drag coefficients, control delay) on a randomized family of MAV dynamic models. Policies are deployed zero-shot on a real quadrotor without fine-tuning.

## Key Contributions
1. Empirically demonstrates that providing redundant information (like full attitude `R` and angular velocity `ω` together) can degrade the sim-to-real transfer performance of DRL policies.
2. Identifies that effective observation spaces for this task can exclude explicit attitude information; configurations like `{e_B, u}` (body-frame position error and previous action) achieved performance comparable to the best.
3. Shows that an observation history window (tested up to length 10) is crucial for convergence and performance, while a single observation fails.

## Data / Experimental Setup
- **Setup**: Training in simulation with domain randomization. Real-world deployment on a quadrotor for evaluation on hovering and trajectory-following (Planar Ellipse, Planar Eight-Shape) tasks at normal and increased speeds.
- **Metrics**: Positional tracking error (RMSE in cm) per axis (`Px`, `Py`, `Pz`) and a composite score (`Pc`).
- **Key Quantitative Results**:
    - From Table I: Tracking errors varied by configuration. For example, in Hovering, `{e_W,R,ω,u}` had errors (Px=5.0, Py=6.9, Pz=2.1, Pc=4.6 cm) while a PID baseline achieved lower error (Px=1.6, Py=1.5, Pz=1.4, Pc=1.5 cm). In dynamic tasks, errors for some DRL agents reached up to ~18 cm.
    - From Table II (Velocity Robustness): Maximum supported velocities before loss of tracking differed: `{e_W,R,u}` supported 1.06 m/s, while `{e_B,ω,u}` supported 1.21 m/s.
    - Ablation (Table IV): Adding linear velocity (`{e_W,v_W,R,u}`) increased errors compared to `{e_W,R,u}`. Replacing `R` with a quaternion `q` yielded errors between 2.1 and 10.0 cm across scenarios.

## Useful Ideas For Our Project
- **Relevance of Input Configuration Benchmarking**: Highly relevant. The finding that redundant or poorly chosen observations harm policy learning and transfer directly applies to designing observation spaces for robotic arm control policies, where state information (e.g., joint angles, velocities, end-effector pose) must be selected carefully.
- **Relevance of History Windows**: Partially relevant. The demonstrated necessity of an observation history for processing dynamic systems supports using temporal context in manipulation policies, especially for contact-rich or trajectory-tracking tasks.
- **Relevance of Sim-to-Real Strategy**: Weakly relevant. While the domain randomization and zero-shot transfer methodology is instructive, the specific dynamics (quadrotor vs. robotic arm) and actuation differ significantly, limiting direct application.

## Limitations
The velocity robustness stress test was conducted only in simulation due to safety concerns. The study is limited to point-to-point navigation tasks; generalization to highly agile maneuvers or other robot platforms (like arms) is not established. The PID baseline comparison is for reference only, as more advanced controllers (e.g., nonlinear MPC) can achieve superior precision.

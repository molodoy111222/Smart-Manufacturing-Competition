# Paper Note Card

## Citation
- title: Sim-to-Real Transfer for Robotics using Model-free Curriculum Reinforcement Learning
- source_file: 10/10/full.md
- venue: Evidence incomplete
- year: Evidence incomplete

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, A. Reinforcement Learning, B. Simulation-to-Real Transfer, III. ROBOTICS ENVIRONMENTS, A. Real Robot, B. MuJoCo Simulation, C. Gazebo simulation, Method, B. Neural Network Implementation, C. Environment Exploration, $D$ . Iterative learning scheme, Experiments, C. Simulation-to-Real Transfer, Conclusion
- evidence_quality: Good coverage of method, setup, and results; some details on hyperparameters and quantitative outcomes are present.

## Problem
Direct training of reinforcement learning policies on physical robots is time-consuming, risky, and data-inefficient. Training in simulation is faster but suffers from a reality gap where policies fail to transfer due to modeling inaccuracies. Prior sim-to-real methods showed varied success rates.

## Method
The method uses a model-free curriculum reinforcement learning approach. It employs the Normalized Advantage Function (NAF) algorithm for continuous control. An iterative learning scheme trains the policy sequentially across simulation environments of increasing fidelity (starting in a fast MuJoCo model, then transferring to a more detailed Gazebo model), using a success threshold to trigger transitions. The policy network predicts action mean, state value, and a state-dependent positive matrix. The trained policy is transferred directly to the real robot without any fine-tuning.

## Key Contributions
- An iterative, curriculum-based sim-to-real transfer method that progresses from low-fidelity to high-fidelity simulation.
- Demonstration of direct policy transfer (zero-shot) to a real UR5 robot for manipulation tasks.
- Application of the NAF algorithm within this curriculum framework for sample-efficient continuous control.

## Data / Experimental Setup
- **Robot:** UR5 arm with Robotiq 2F-85 gripper.
- **Simulations:** Custom MuJoCo model (fast, for hyperparameter tuning) and Gazebo model (detailed, for fine-tuning).
- **Tasks:** Reaching to a target pose and pushing an object along straight-line trajectories.
- **Observation Space:** 20 dimensions (joint angles, end-effector pose, target pose).
- **Reward:** Weighted sum of negative distance error, orientation error, and collision penalty.
- **Hyperparameters:** Optimized via Optuna (e.g., learning rate 0.00047236, hidden size 175).
- **Most Important Reported Quantitative Results:**
    - Reaching task: 100/100 successful trials (100% success). Accuracy defined as end-effector pose within 1 millimeter of target.
    - Pushing task: 20/20 successful trials (100% success).
    - In Gazebo simulation, 100% target achievement within 1500 episodes.
    - Prior work referenced: 59-61% accuracy for cube stacking tasks in real environment.

## Useful Ideas For Our Project
- **Iterative Simulation Fidelity Curriculum:** Relevant for our sim-to-real transfer focus. Starting in a fast simulator (like MuJoCo) for initial learning and hyperparameter search before moving to a higher-fidelity simulator (like Gazebo) could drastically reduce development time.
- **Direct Transfer with NAF:** Partially relevant. The paper shows successful zero-shot transfer for precise positioning tasks. This is promising for our pick-and-place or trajectory tracking tasks, but its applicability to more contact-rich or multi-task scenarios is untested here.
- **Hyperparameter Optimization Integration:** Weakly relevant. Using a framework like Optuna for automated hyperparameter tuning is a good engineering practice but not a core research idea for our direction.

## Limitations
The method's success is demonstrated on relatively simple reaching and pushing tasks. The "right circumstances" for transfer are not fully detailed, suggesting the approach may be sensitive to task complexity or environmental dynamics. The Gazebo simulation, while more detailed, is computationally heavier. The policy was tested on a pushing task despite being trained only for reaching, but generalization to entirely novel task structures is not explored.

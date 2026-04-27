# Paper Note Card

## Citation
- title: A Survey of Sim-to-Real Transfer Techniques Applied to Reinforcement Learning for Bioinspired Robots
- source_file: 37/37/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, II. USE OF ACCURATE SIMULATORS, A. Customization of Simulation Engines, Method, C. Domain Randomization, Conclusion, IV. USE OF HIERARCHICAL AND DISTRIBUTED CONTROLLERS, A. Use of Hierarchical Controllers, B. Use of Distributed Controllers, V. USE OF DEMONSTRATIONS, A. Learning From Teaching, B. Learning From Curriculum, C. Learning From Captured Motions, Discussion
- evidence_quality: High (comprehensive chunk coverage with method details and examples)

## Problem
Applying Reinforcement Learning (RL) to real bioinspired robots (BIRs) is challenging due to the sim-to-real gap (dynamics discrepancies, actuator performance, contact modeling), poor sampling efficiency requiring millions of simulation steps, and the complexity of high-DoF systems like robotic arms and humanoids. Existing general simulators are often inaccurate for specialized robots.

## Method
The survey categorizes techniques added to RL frameworks into four groups: 1) **Use of accurate simulators** (customizing simulation engines, identifying system component models via supervised learning, domain randomization of physical/sensor parameters). 2) **Use of kinematic/dynamic models** (state transition models like GP/BNN/DT/LQR for sample-efficient policy learning; movement primitives like DMPs/CPGs). 3) **Use of hierarchical/distributed controllers** to decompose complex tasks and reduce action/state spaces. 4) **Use of demonstrations** (learning from teaching, curriculum learning, captured human/animal motions).

## Key Contributions
- A structured framework categorizing sim-to-real transfer techniques for RL in bioinspired robotics.
- Synthesis of methods ranging from simulator fidelity to model-based efficiency and demonstration learning.
- Identification of trade-offs: accuracy vs. generality, sample efficiency vs. task specificity, and the role of human cognition in structuring controllers.

## Data / Experimental Setup
- Experiments involve transferring policies from simulation to real robots (e.g., ANYmal, Minitaur, NAO, robot arms, humanoids) for tasks like locomotion, manipulation, and recovery.
- **Reported quantitative results**: Balancing an inverted pendulum on Apollo robot required 7 iterations; a 4-DoF arm point-reaching took <10 iterations; a six-legged underwater robot swimming required 20 iterations; a 51-DoF humanoid manipulation required 30 real trials vs. 3000 without a model; GAIL for a 6-DoF arm point-reaching needed 25 practical iterations; training a valve-rotation policy took 4 hours with demonstrations vs. 7 hours without.

## Useful Ideas For Our Project
- **Domain Randomization**: Highly relevant for robust sim-to-real transfer in robotic arm manipulation tasks (e.g., pick-and-place) by randomizing dynamics and visual properties.
- **Model-based RL with local models (e.g., LQR, GP)**: Partially relevant for improving sample efficiency in trajectory tracking or contact-rich tasks, though may be limited to specific task settings.
- **Hierarchical Controllers with RL high-level/nonlearning low-level**: Relevant for structuring complex manipulation tasks (e.g., separate motion planning and force control) but requires manual task decomposition.
- **Learning from Demonstrations (e.g., GAIL, captured motions)**: Weakly relevant if project lacks demonstration data, but curriculum learning could structure task difficulty for multi-task learning.

## Limitations
Techniques are often limited to specific, simple tasks (basic locomotion, simple manipulation) and robots. Sim-to-real discrepancies are not fully eliminated. Model-based approaches sacrifice generality. Hierarchical/distributed methods require human cognition for division, lacking automation. Demonstration learning reduces exploration ability and may need biological knowledge for motion capture processing.

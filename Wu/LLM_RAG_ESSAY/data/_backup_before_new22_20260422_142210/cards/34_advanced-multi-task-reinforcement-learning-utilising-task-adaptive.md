# Paper Note Card

## Citation
- title: Advanced Multi-task Reinforcement Learning Utilising Task-Adaptive Episodic Memory with Hypernetwork Integration
- source_file: 5/5/full.md
- venue: Not specified
- year: Not specified

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Related Work, Method, A. Contextual Retrieval via Hypernetwork, B. Task-Responsive Parameter Adaptation with BERT, Experiments, A. Qualitative and Quantitative analysis, Conclusion
- evidence_quality: Comprehensive coverage of method details and quantitative results from tables and figures; experimental setup and limitations are described.

## Problem
Deep reinforcement learning suffers from sample inefficiency, requiring millions of environment interactions. Existing episodic memory approaches lack a task-adaptive retrieval process, which limits their effectiveness in multi-task settings.

## Method
Proposes the Hypernetwork-Enhanced Multi-task Actor-Critic (HEMAAC) framework. It stores experience triplets (Monte Carlo return, state, task) in episodic memory. A task-conditioned hypernetwork generates parameters for a retrieval network and a decision network. The retrieval network uses an attention mechanism (with MobileNet for state feature extraction) to fetch relevant memory values. Task descriptions are encoded via BERT for the hypernetwork. The critic's loss function incorporates a dynamically weighted term using the retrieved memory value. The actor-critic backbone is PPO with Generalized Advantage Estimation (GAE).

## Key Contributions
- Integrates a hypernetwork with episodic memory to enable task-adaptive retrieval of past experiences.
- Introduces a dynamic parameter in the critic's loss that adjusts based on attention scores, allowing collaboration between the current value estimate and retrieved memory.
- Employs BERT for natural language task understanding to condition the hypernetwork, enhancing multi-task learning.

## Data / Experimental Setup
- **Environment:** MiniGrid with natural language instructions.
- **Training:** 200,000 frames per run, evaluation every 2,000 frames over 16 episodes with random seeds.
- **Hardware/Software:** NVIDIA RTX 3090, CUDA 10.1, Intel Core i7; Python3, TensorFlow 2.3.
- **Baselines:** PPO, PPO Hypernet, EMPPO-para, EMPPO random, EMPPO-more, SEMPPO.
- **Key Quantitative Results:**
  - Aggregate reward (mean ± std) over past 10k periods for multi-task settings: For 3 tasks, proposed model scored 0.53 ± 0.24; for 5 tasks, 0.63 ± 0.21; for 7 tasks, 0.61 ± 0.19, consistently outperforming baselines.
  - Task-specific results with TPA and BERT (e.g., DoorKey: 0.95 ± 0.03, LavaGap: 0.93 ± 0.07).

## Useful Ideas For Our Project
- **Hypernetwork for multi-task parameter generation:** Relevant for robotic multi-task learning (e.g., different pick-and-place tasks) as it can generate task-specific policy weights, potentially aiding sim-to-real adaptation.
- **Task-adaptive episodic memory retrieval:** Partially relevant for contact-rich manipulation where past successful force/trajectory experiences could be retrieved based on the current task context, improving sample efficiency.
- **Integration of NLP (BERT) for task conditioning:** Weakly relevant unless our robotic tasks involve high-level natural language instructions; otherwise, task could be encoded via other modalities (e.g., goal images).

## Limitations
The approach was trained on specialized tasks in the MiniGrid environment, which may limit its generalizability to more complex, dynamically changing real-world robotic settings. Future work is needed to enhance robustness for such environments.

# Paper Note Card

## Citation
- title: A Federated Learning Client Selection Method via Multi-Task Deep Reinforcement Learning
- source_file: 19/19/full.md
- venue: Not specified in provided chunks.
- year: Not specified in provided chunks.

## Read Coverage
- mode: chunked_body
- sections_seen: Introduction, Method (including subsections A. Multi-Task DRL Framework Design, B. State Space, C. Action Space, D. Reward Function), Experiments, Conclusion
- evidence_quality: Good. Summaries contain specific method details, reward function formulations, and quantitative results from experiments.

## Problem
Federated Learning (FL) suffers from two key heterogeneities: statistical (non-IID client data leading to slow convergence and low accuracy) and system (varied client hardware and network capabilities causing high computational/communication latency). Most existing client selection methods address only one type, failing to optimize for both model performance and system efficiency simultaneously.

## Method
Proposes an intelligent client selection framework using Multi-Task Deep Reinforcement Learning. A Dueling DQN agent is designed with two separate task heads: one for maximizing model performance and one for minimizing system latency. The state for each client includes compressed model weights, data size, CPU frequency, core count, and bandwidth. The action selects M clients from N. The reward is a tuple: a performance reward based on a utility function (using normalized weight distance and historical contribution) and a latency reward (negative normalized system latency, which sums computational and transmission latency).

## Key Contributions
1.  A multi-task DRL framework that jointly addresses statistical and system heterogeneity in FL client selection.
2.  A novel reward function combining a model utility-based contribution measure and a detailed system latency model.
3.  Empirical demonstration that the method can improve model accuracy and significantly reduce system latency compared to FedAvg and other RL-based baselines under various non-IID data settings.

## Data / Experimental Setup
- **Datasets & Partitioning:** MNIST and CIFAR-10. Non-IID data partitions created using: Dirichlet distribution (α=0.5, 0.8), shards assignment (each client gets 2 major classes for CIFAR-10), and non-IID label assignment (each client gets 2 major classes for MNIST).
- **Models:** FL global model uses a CNN (two 5x5 conv layers with pooling). The RL agent uses a network with two fully connected layers, splitting into two heads.
- **Baselines:** FedAvg, FAVOR, FLASH-RL.
- **Key Hyperparameters:** N=100 clients, M=10 selected per round, local epochs=5, contribution function weight η=0.6.
- **Most Important Reported Quantitative Results:**
    - On CIFAR-10 (Dirichlet α=0.8): Achieved 54.43% accuracy (vs. 51.92% for FedAvg) and 272.08 latency units (vs. 377.14 for FedAvg), representing a 27.86% latency reduction.
    - On MNIST (Dirichlet α=0.8): Achieved 99.03% accuracy and 512.75 latency units, a 25.97% latency reduction versus FedAvg.

## Useful Ideas For Our Project
1.  **Multi-Task RL for Dual Objectives (Partially Relevant):** The core idea of using a single RL agent with multiple reward heads to balance competing objectives (e.g., task performance vs. execution time/energy) is directly transferable to robotic control. For instance, a manipulation policy could optimize for both task success and smoothness/jerk.
2.  **Detailed Latency/Performance Modeling (Weakly Relevant):** The paper's explicit modeling of system latency (computation + transmission) is less relevant for a single robot arm but could inspire reward shaping for sim-to-real transfer by modeling domain gap or simulation fidelity as a "latency-like" cost.
3.  **Client/Resource Selection Framework (Relevant):** The high-level RL framework for selecting which agents (or which sub-policies/primitive skills) to activate in a multi-task or hierarchical robotic learning system is a relevant architectural pattern.

## Limitations
The paper focuses exclusively on client selection within a fixed FL aggregation paradigm (e.g., FedAvg). It does not address other critical FL challenges like privacy, security, or personalization. The experiments are limited to image classification tasks (MNIST, CIFAR-10) and simulated hardware heterogeneity; real-world edge device variability may be more complex.

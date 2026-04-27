# Search Queries

## Search Buckets

- topic_terms: robotic grasping, robotic manipulation, robot arm control, object manipulation, dexterous manipulation, grasp planning
- task_terms: reinforcement learning, deep reinforcement learning, continuous control, sim-to-real transfer, policy learning
- method_terms: model-free RL, actor-critic methods, off-policy learning, hierarchical RL, imitation learning
- exclusion_terms: computer vision, human-robot interaction, mobile robots, swarm robotics

## Query Shape

- base format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`
- note: source-specific runners will reshape this into arXiv- or Springer-friendly retrieval queries.

## Source Queries

### arxiv

- rationale: Runnable source. Use the LLM-shaped term buckets to query arXiv and download openly accessible PDFs directly.
- query: `("robotic grasping" OR "robotic manipulation" OR "robot arm control" OR "object manipulation" OR "dexterous manipulation" OR "grasp planning") AND (("reinforcement learning" OR "deep reinforcement learning" OR "continuous control" OR "sim-to-real transfer" OR "policy learning") AND ("model-free RL" OR "actor-critic methods" OR "off-policy learning" OR "hierarchical RL" OR "imitation learning")) NOT ("computer vision" OR "human-robot interaction" OR "mobile robots" OR "swarm robotics")`

### springer

- rationale: Runnable source. Prefer Springer pages with accessible PDF links, using the Springer API when an API key is configured.
- query: `("robotic grasping" OR "robotic manipulation" OR "robot arm control" OR "object manipulation" OR "dexterous manipulation" OR "grasp planning") AND (("reinforcement learning" OR "deep reinforcement learning" OR "continuous control" OR "sim-to-real transfer" OR "policy learning") AND ("model-free RL" OR "actor-critic methods" OR "off-policy learning" OR "hierarchical RL" OR "imitation learning")) NOT ("computer vision" OR "human-robot interaction" OR "mobile robots" OR "swarm robotics")`

## Reading Questions

- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

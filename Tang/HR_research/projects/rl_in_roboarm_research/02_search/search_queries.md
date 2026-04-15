# Search Queries

## IEEE Buckets

- topic_terms: robotic arm control, reinforcement learning, manipulation tasks, industrial robotics, motion planning, control systems
- task_terms: pick-and-place, trajectory tracking, sim-to-real transfer, contact-rich manipulation, multi-task learning
- method_terms: deep reinforcement learning, policy gradient methods, model-based RL, imitation learning, hierarchical control
- exclusion_terms: humanoid robots, mobile robots, swarm robotics, biological systems

## IEEE Query Shape

- format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`

## Source Queries

### ieee

- rationale: Primary engineering source; query follows IEEE bucket style: TOPIC AND (CONTROL AND METHOD).
- query: `("robotic arm control" OR "reinforcement learning" OR "manipulation tasks" OR "industrial robotics" OR "motion planning" OR "control systems") AND ((pick-and-place OR "trajectory tracking" OR "sim-to-real transfer" OR "contact-rich manipulation" OR "multi-task learning") AND ("deep reinforcement learning" OR "policy gradient methods" OR "model-based RL" OR "imitation learning" OR "hierarchical control")) NOT ("humanoid robots" OR "mobile robots" OR "swarm robotics" OR "biological systems")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

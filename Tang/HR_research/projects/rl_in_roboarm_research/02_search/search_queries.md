# Search Queries

## IEEE Buckets

- topic_terms: robotic arm control, low-dimensional manipulators, PID control, reinforcement learning, trajectory tracking, adaptive control
- task_terms: disturbance rejection, trajectory tracking, 2-DOF planar manipulator, single-task learning, joint-space control
- method_terms: TD3 algorithm, gain scheduling, hybrid PID-DRL, bounded parameter adaptation, error history encoding
- exclusion_terms: humanoid robots, mobile robots, swarm robotics, sim-to-real transfer

## IEEE Query Shape

- format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`

## Source Queries

### ieee

- rationale: Primary engineering source; query follows IEEE bucket style: TOPIC AND (CONTROL AND METHOD).
- query: `("robotic arm control" OR "low-dimensional manipulators" OR "PID control" OR "reinforcement learning" OR "trajectory tracking" OR "adaptive control") AND (("disturbance rejection" OR "trajectory tracking" OR "2-DOF planar manipulator" OR "single-task learning" OR "joint-space control") AND ("TD3 algorithm" OR "gain scheduling" OR "hybrid PID-DRL" OR "bounded parameter adaptation" OR "error history encoding")) NOT ("humanoid robots" OR "mobile robots" OR "swarm robotics" OR "sim-to-real transfer")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

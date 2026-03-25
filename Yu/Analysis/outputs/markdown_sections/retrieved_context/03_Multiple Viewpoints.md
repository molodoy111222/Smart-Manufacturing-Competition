[Ref1]
source=5.md
title=A. Formulation tightening
chunk_id=5_md_15
span=(22518,23694)
score=0.4467
text:
# A. Formulation tightening

The systematic approach in [9,10] is used to tighten a simple formulation of the above problem that involves two parts，two machines and one robot. The formulation is tightened in four steps.The integrality requirements on the integer variables are relaxed,which results in a linear relaxation problem in the first step.This aids in the generation of vertices of the convex hull through the algebraic manipulation of appropriate parameters based onthe constraints of the problem using algorithms that are well established in existing software Porta [22]. In the second step, fractional vertices are eliminated to obtain the vertices of the convex hull of the original problem [1O].In the third step, the remaining integral vertices are converted back to tight constraints with numerical coefficients.These coefficients depend on both the product parameters,as well as the number of tight constraints and variables.Finally， through the comprehensive analysis of the constraint structures and the relationships between the coefficients and part parameters, the numerical coeffcients of the tightened constraints are

characterized in the last step.

---
[Ref2]
source=8.md
title=I. INTRODUCTION
chunk_id=8_md_7
span=(12078,12574)
score=0.4337
text:
. These new frameworks have the potential to reshape traditional production paradigms. Recent research endeavors have delved into scheduling theory using DT technology. For instance, authors in [46] conducted a literature review on scheduling in smart manufacturing, categorizing their work into three main topics: scheduling, DT enabling technology, and zero-defect manufacturing models. They then explored the intersections between each pair of these topics and the intersection of all three.

---
[Ref3]
source=27.md
title=F. Ablation Study
chunk_id=27_md_32
span=(49741,51583)
score=0.4322
text:
# F. Ablation Study

Our proposed approach uses an embedding network to map the input to its corresponding embedding. As outlined in this article, we employ a graph to represent the JSSP problem. Consequently, we substituted the GAT with a GCN during the ablation study. This allows for the evaluation of GAT’s effectiveness. Furthermore, we assert that our proposed model benefits from the attention mechanism; this study validates this claim.

During the experimental phase, we tested instances from the Ta benchmark, which come in two distinct problem sizes: $3 0 \times 2 0$ and $5 0 \times 2 0$ . Each problem size consists of 10 instances, and the chosen metric is the average makespan across these instances. As presented in Table VI, our proposed approach yields a reduced makespan compared to the proposed method that employs GCN for embedding.

In addition to comparing different embedding networks, we conducted another experiment to validate the effectiveness of our proposed strategies. This experiment determined whether our model benefits from incorporating solved disjunctive node features designed to reflect the current solution status more accurately. The study tested 500 synthetic instances in a dynamic environment across three problem sizes $( 6 \times 6 , 8 \times 8$ and $1 0 \times 1 0$ ). The evaluation metric, “WinRate,” represents the proportion of instances in which the model achieved the best solution. Fig. 7 shows that including features from solved disjunctive arcs leads to superior outcomes compared to excluding them. This finding confirms that our state design effectively enhances our model by providing additional informative details, thereby accurately reflecting the scheduling environment.

![](images/a18403a74f4e7beb2ec42c5a7180da63dcab88bcb12f4816009f5a1507ed8d6f.jpg)
Fig. 7. Ablation study.

---
[Ref4]
source=28.md
title=VI. ABLATION STUDY
chunk_id=28_md_30
span=(45177,45634)
score=0.4279
text:
# VI. ABLATION STUDY

In our research, a comprehensive experimental approach was adopted to enhance job shop scheduling. Firstly, Experiments were conducted to determine the optimal combination of GA parameters employed in the proposed SJSS module. Secondly, we conducted experiments to evaluate our DFJJS module, which incorporates multi-strategy techniques. This module was rigorously compared with other state-of-the-art techniques from the literature.

---
[Ref5]
source=10.md
title=C. Fuzzy Disjunctive Graph Model for Fuzzy JSSP
chunk_id=10_md_13
span=(23929,24261)
score=0.4275
text:
depicted in Fig. 1(c) and (d), at decision point $t$ , actions $a \ = \ O _ { 3 2 }$ are incorporated into the disjunctive graph, thus defining the description of the subsequent state.

![](images/1020c7ea6c234a948915421886971084c580aadd2de88d4fa812259158351b44.jpg)
Fig. 2. Scheduling architecture for the large-scale fuzzy JSSP.

---
[Ref6]
source=21.md
title=B．Model Assumptions
chunk_id=21_md_7
span=(10142,10843)
score=0.4261
text:
# B．Model Assumptions

This study is based on the following assumptions:

If a job visit a machine, it should continue working till
finishing all operations.
All jobs operations follow the same sequence.
Machines serve only one job at the time
Each machine work at three processing modes such as slow, normal, and fast.
The processing mode alteration leads to changing
processing time and energy consumption at each mode. C．Model formulation Notation:
J index set of the jobs $( \mathrm { ~ j = l } , 2 , . . . , \mathrm { J } )$
$\mathbf { M }$ index set of machine type ( $\mathrm { m } = 1 , 2 , . . . \mathrm { M } )$
S Index of speed mode $( \mathsf { s } { = } 1 , 2 , . . . . \mathsf { S } )$

---
[Ref7]
source=8.md
title=3) EXPLOITATION OF THE AVAILABLE RESOURCES
chunk_id=8_md_26
span=(32832,33451)
score=0.4232
text:
# 3) EXPLOITATION OF THE AVAILABLE RESOURCES

To fully utilize the available resources across all three production lines, operations within a single job can be flexibly processed among the production lines based on the availability of time slots. For instance, the first operation (milling) of a job could be executed on the milling machine in the second production line, followed by the second operation (mixing) on the mixing machine in the first production line, and so forth. This flexible allocation of operations across production lines maximizes resource utilization and enhances overall production efficiency.

---
[Ref8]
source=8.md
title=I. INTRODUCTION
chunk_id=8_md_4
span=(6378,8578)
score=0.4209
text:
n a manner akin to human perception, providing a comprehensive 360-degree view of the system. Additionally, knowledge graphs afford greater flexibility in effecting changes within the system. The authors in [30] introduced an architecture for a DT network founded on a knowledge graph, which embodies entity attributes. Conversely, the authors in [31] proposed an architecture enhanced with Knowledge Graphs, outlining potential application fields.

Scheduling stands out as a paramount tool in the manufacturing process, exerting a substantial influence on production efficiency. Its primary objective is to optimize the utilization of available resources, minimize costs, and uphold predetermined deadlines within specified time frames, all while navigating a series of constraints. In [32], the authors view the scheduling process as an optimization problem. Their approach aims to ascertain the optimal sequence of operations, with the optimization problem encompassing various factors such as inventories, workforce, raw materials, and machinery, among others, all treated as constraints. In accordance with [33], the production scheduling problem can be categorized into several variants, including the single/multimachine scheduling problem, flexible job shop scheduling problem (FJSSP), open shop scheduling problem (OSSP), and job shop scheduling problem (JSSP). Among these, the JSSP stands out as the most intricate, and it has been formally established as an NP-Hard problem within manufacturing. Nevertheless, it finds extensive application across diverse industrial sectors [34], [35].

With the advent of the Industry 4.0 revolution in 2011, the concept of cyber-physical systems expanded to encompass the production process, giving rise to the notion of cyber-physical production systems within the realm of smart manufacturing [36], [37]. These systems represent optimized and integrated processes that leverage recent technological advancements such as big data algorithms [38]. As industries embraced Industry 4.0 technologies, the emergence of Industry 5.0 aimed to ensure the sustainability of production and services [39]. While Industry 4.0 focused on integrating data with aut

---
[Ref9]
source=9.md
title=C. EFFECTIVENESS OF THE MULTI-AGENT METHOD
chunk_id=9_md_82
span=(137532,137905)
score=0.4209
text:
o handle urgent orders and versatility. However, DQN’s performance decreases with larger workshops and numerous optional machine sets (e.g., $E _ { a \nu e } = 5 0$ , $\mathrm { m } { = } 5 0 ,$ ). In some scenarios, DQN’s optimal results are not significantly better than suboptimal results from composite rules, suggesting difficulty in scenarios with numerous options.

---
[Ref10]
source=28.md
title=1) RIGHT SHIFT (RS)
chunk_id=28_md_8
span=(14039,14832)
score=0.4177
text:
# 1) RIGHT SHIFT (RS)

The methodology introduced by [36] is built upon the binary branching algorithm, as originally proposed by Li et al. (1993). Machine and job activities are illustrated using a binary tree structure, where each node corresponds to an operation. Within the binary tree structure, each node’s left branch denotes the subsequent operation in the job sequence, guided by technological limitations. The right branch signifies the subsequent operation on the machine, following the operation sequences from the initial schedule. The core principle of the RS is to handle disruptions by delaying the starting times of operations. This delay is kept to a minimum, ensuring that technological constraints are still satisfied while preserving the original sequence of operations.

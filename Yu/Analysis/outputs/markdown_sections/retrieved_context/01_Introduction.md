[Ref1]
source=21.md
title=A．Problem Statement
chunk_id=21_md_6
span=(9559,10142)
score=0.4230
text:
# A．Problem Statement

Within thissection, we aim to present a comprehensive formulation of the permutation no idle flow shop-scheduling problem. As a nonlinear mixed-integer programming model. This model incorporates two distinct objectivefunctions, eachservingasa bi-objective optimization criterion. The first objective function pertains to the minimization of total tardiness,while the second objective function focuses on reducing the overall energy consumptionrate.Byaddressingbothobjectives simultaneously,we can effectively optimize the system's performance and efficiency.

---
[Ref2]
source=3.md
title=2 Problem Formulation
chunk_id=3_md_6
span=(11217,13417)
score=0.4156
text:
# 2 Problem Formulation

This study focuses on the DHFSSP, a scenario characterized by significant randomness and uncertainty in job arrival times. These jobs must be efficiently processed in a complex production system comprising multiple stages. Each stage is equipped with one or more machines, and the jobs are required to pass through these stages in sequence. The core challenge of this problem lies in the unpredictability of job arrival times, which not only aligns more closely with the real operational environment of discrete manufacturing but also poses new challenges to traditional production scheduling. In our study of DHFSSP, the primary objective of scheduling is to minimize the total completion time, that is, the total duration from the commencement of processing the first job to the completion of the last job. By achieving this objective, we can enhance the operational efficiency and output of the entire production system and effectively respond to the evolving job demands and production environments. Essentially, this objective seeks to achieve higher production throughput and more efficient resource allocation. To accomplish this goal, timely decision-making in the scheduling process is imperative to ensure that newly arrived jobs are appropriately assigned to suitable machines. During this process, the scheduling system must comprehensively consider each job’s processing time, equipment requirements, and the availability and current status of machines at each stage. Given the uncertainty of job arrival times, the required scheduling system must exhibit high adaptability and flexibility to promptly and effectively address various contingencies, including job sequence reorganization and machine reallocation. This paper uses a series of mathematical symbols to describe the variables of the problem (as shown in Table 1) and constructs a mathematical model to express these relationships and constraints, as presented below.

Table 1: Symbols and Descriptions for Scheduling Problem

<table><tr><td rowspan=1 colspan=1>Symbol</td><td rowspan=1 colspan=1>Description</td></tr><tr><td rowspan=1 colspan=1>J</td><td rowspan=1 colspan=1>set of jobs,{J1,J2,..,Jn}

---
[Ref3]
source=21.md
title=I．INTRODUCTION
chunk_id=21_md_1
span=(1499,3521)
score=0.4088
text:
# I．INTRODUCTION

In order to enhance productivity in manufacturing systems, one approach is to increase the speed of machines. This increase in speed leads to a reduction in processing time, resulting in improved efficiency and productivity. However, it is important to note that this increase in machine speed also leads to higher energy consumption. Therefore, there is a trade-off between reducing processing time and the associated increase in energy consumption. In a typical manufacturing setup,a machining system is composed of various components like machine tools, fixtures tools, work pieces, operators,and a range of manufacturing processes. Among these,machines take center stage as they perform different machining operations that directly or indirectly lead to the creation of final products. It is no surprise that machines are the major consumers of energy in the production system. That is why reducing their energy consumption has become a key strategy to promote sustainability in manufacturing [2]. By adopting energyefficient practices and leveraging advanced technologies, manufacturers can optimize their resource usage, minimize their environmental footprint, and ensure the long-term viability of their production operations [3]. Machine scheduling involves the arrangement of a collection of independent jobs on a set of parallel machines,with the objective of meeting specified job completion times while considering production costs and energy consumption costs.

This study focuses on addressing the permutation no idle flow shop scheduling problem. This problem pertains to the optimization of job scheduling in a flow shop setting, where consecutive jobs on the same machine must be executed without any idle time.Additionally, machines are required to operate continuously from the initiation of the first job until the completion of the last job.The primary objective of this study is to find the optimum schedule that minimize the total tardiness in addition to the energy consumption.

---
[Ref4]
source=29.md
title=III. PROBLEM DESCRIPTION AND MODEL ESTABLISHMENT
chunk_id=29_md_10
span=(17513,19461)
score=0.3943
text:
# III. PROBLEM DESCRIPTION AND MODEL ESTABLISHMENT

A. SYMBOL INTRODUCTION

The scheduling environment in the real world is complex and often involves unexpected events. To ensure the smooth progress of experiments, certain assumptions are made about the scheduling environment. The processing sequence of operations for the jobs is fixed, and each machine can only process one operation at a time. The processing of each operation is non-preemptive, meaning that interruptions do not occur. Additionally, the processing and waiting times for the jobs are non-negative.

Each FJSP instance involves using $m$ machines to process $n$ jobs. The set of jobs to be processed is denoted as $\textbf { J } = ~ \{ J _ { 1 } , J _ { 2 } , \cdot \cdot \cdot ~ , J _ { n } \}$ , and the set of machines is denoted as $\mathbf { M } = \{ M _ { 1 } , M _ { 2 } , \cdots , M _ { m } \}$ . Each job consists of multiple operations, and the $j .$ -th operation of job $J _ { i }$ is denoted as $O _ { i , j }$ . The set of machines that can process operation $O _ { i , j }$ is represented by $\mathcal { N } ( O _ { i , j } )$ . For machine $M _ { k }$ , at the same decision moment $t$ , the set of operations that can be processed on this machine is denoted as $\mathcal { N } ( M _ { k } )$ . The processing time is represented by $p _ { i , j , k }$ , The processing start time is represented by $S _ { i , j , k }$ . Therefore, the number of available machines for operation $O _ { i , j }$ is $| \mathcal N ( O _ { i , j } ) |$ , and similarly, the number of operations processed on machine $M _ { k }$ is $| \mathcal { N } ( M _ { k } ) |$ .

The disjunctive graph represents the relationships and constraints between jobs, operations, and machines in a visual manner using a node-edge diagram. It facilitates the use of graph neural networks and reinforcement learning algorithms to obtain optimal policies. The specific structure is shown in Figure 1.

---
[Ref5]
source=16.md
title=B. MOTIVATION AND SCHEDULING REQUIREMENTS IN PRACTICE
chunk_id=16_md_3
span=(4450,6650)
score=0.3936
text:
# B. MOTIVATION AND SCHEDULING REQUIREMENTS IN PRACTICE

The study was motivated by a lack of efficient and holistic scheduling models for flexible and human-centered production and assembly processes, which are common in manufacturing companies. Considering requirements from our industrial partners, this is particularly relevant for sociotechnical, discontinuous manufacturing environments with high-mix low-volume products. The following aspects must be taken into account: Setup and processing operations can be performed by human workers with different capabilities, where the worker training level affects the operation feasibility and duration. In common practice, setup and processing operations are sometimes carried out by different workers. For example, a trained specialist sets up a machine and an assistant then operates it. Furthermore, workstations can have different characteristics: Some stations require setup operations (e.g. machinery and equipment) and others do not (e.g. assembly workplaces). The setup duration depends not only on the worker’s capability but also on the current setup status (sequence-dependent setup time). For example, a machine must be extensively retooled if two very different components are sequentially processed. On the other hand, if two very similar components are manufactured one after the other on the machine, the setup only involves a small change of the machine’s setting. In some cases, machines can perform work (partially) autonomously. These are, for example, computer-aided machine tools or industrial robots. In series production, it can often be observed that a worker interacts with several machines at the same time and only loads or re-adjust the machines. Some workstations have multiple slots that can be worked on at the same time (e.g. assembly workbenches). There are also company-external stations for outsourced work processes (extended workbenches). In this context, transport logistics tasks are also required. Moreover, sequential jobs in conventional models such as JSSP or FJSSP are insufficient for practical requirements on more complex structures. This circumstance becomes transparent in the course of the BOM explo

---
[Ref6]
source=8.md
title=4) FACTORY CLASS
chunk_id=8_md_21
span=(26170,26659)
score=0.3910
text:
# 4) FACTORY CLASS

The factory class serves to embody an instance of a simulated factory. In addition to name and description attributes, it encompasses other essential attributes:

Graph: This attribute stores the factory data in the form of a knowledge graph model, facilitating comprehensive representation and analysis. Machine, sensor, queue: These attributes denote the assets integrated within the factory, providing a comprehensive overview of its composition and functionality.

[Ref1]
source=23.md
title=II. RESEARCH METHOD
chunk_id=23_md_3
span=(5146,6833)
score=0.4861
text:
# II. RESEARCH METHOD

To identify existing couplings of DES-AI in the manufacturing domain, a systematic literature review was conducted to the standards of PRISMA [14]. The following paragraph describes the procedure using the STARLITE criteria [15].

The sampling strategy of the review was selective. The included types of studies were journals and conference proceedings. The following term to search in the electronic databases IEEE Xplore, Scopus, and Science Direct was used: ((artificial AND intelligence)

OR ai) AND (((discrete OR event) AND simulation) OR des) AND planning AND (production OR manufacturing OR assembly). The search term was applied to title, abstract, and keywords to find relevant publications. All publications up to March 2023 have been considered.

A total of 254 entries were identified in the selected databases. In addition, 13 papers were included in the systematic selection process that had been found in a previous search using Google Scholar. These contributions are not available in the selected databases. The complete procedure is shown in Fig. 1.

![](images/60423bebc18ac14e55ab8e7aee4974cc0e5020e0c9dc5f91f65f82db6deda9e3.jpg)
Fig. 1. Overview of the literature search and selection according to the PRISMA method.

One more source was extracted from the publications found. Finally, 23 studies were qualitatively analyzed and categorized, particularly with regard to the problems considered and the method combinations realized. The analysis was based on a broader understanding of AI. For example, meta-heuristics and evolutionary computations were also considered if they were defined as AI by the authors of the selected publications.

---
[Ref2]
source=8.md
title=I. INTRODUCTION
chunk_id=8_md_7
span=(12078,12574)
score=0.4722
text:
. These new frameworks have the potential to reshape traditional production paradigms. Recent research endeavors have delved into scheduling theory using DT technology. For instance, authors in [46] conducted a literature review on scheduling in smart manufacturing, categorizing their work into three main topics: scheduling, DT enabling technology, and zero-defect manufacturing models. They then explored the intersections between each pair of these topics and the intersection of all three.

---
[Ref3]
source=23.md
title=I. INTRODUCTION
chunk_id=23_md_2
span=(3479,5146)
score=0.4627
text:
ES-AI, where the search was limited to ML methods. A review of optimization applications using DES in assembly systems was conducted by [11]. Their research shows that only about $1 5 \%$ of the 52 assembly planning approaches reviewed use AI techniques in assembly DES modeling. Despite the limitations in terms of scope, both studies provide insights into the potential benefits of using AI techniques, such as improving accuracy, efficiency, or utilization of DES models.

Since it is still a young research field, the potential of DES-AI and its application areas have not yet been sufficiently explored. Both for practical purposes and for further research, it is important to assess the current status with the help of a systematic literature review. The paper aims to answer the following research question: How can DES and AI be linked for simulation-based manufacturing planning and which problems can be solved with the respective coupling approaches? In the research project AKzentE4.0, the results are to be used to combine preliminary work from the field of manufacturing simulation (cf. [12,13]) with AI methods to advance the design of human-centered manufacturing systems.

The paper is structured as follows. Section 2 presents the research method of the literature review of the state of the art of DES-AI approaches in the field of manufacturing. Section 3 contains a qualitative analysis of the reviewed contributions. The derived problems, application areas and solution approaches are systemized in section 4, to support the decision process for an application. The conclusion in section 5 also discusses limitations and future research needs.

---
[Ref4]
source=8.md
title=I. INTRODUCTION
chunk_id=8_md_4
span=(6378,8578)
score=0.4600
text:
n a manner akin to human perception, providing a comprehensive 360-degree view of the system. Additionally, knowledge graphs afford greater flexibility in effecting changes within the system. The authors in [30] introduced an architecture for a DT network founded on a knowledge graph, which embodies entity attributes. Conversely, the authors in [31] proposed an architecture enhanced with Knowledge Graphs, outlining potential application fields.

Scheduling stands out as a paramount tool in the manufacturing process, exerting a substantial influence on production efficiency. Its primary objective is to optimize the utilization of available resources, minimize costs, and uphold predetermined deadlines within specified time frames, all while navigating a series of constraints. In [32], the authors view the scheduling process as an optimization problem. Their approach aims to ascertain the optimal sequence of operations, with the optimization problem encompassing various factors such as inventories, workforce, raw materials, and machinery, among others, all treated as constraints. In accordance with [33], the production scheduling problem can be categorized into several variants, including the single/multimachine scheduling problem, flexible job shop scheduling problem (FJSSP), open shop scheduling problem (OSSP), and job shop scheduling problem (JSSP). Among these, the JSSP stands out as the most intricate, and it has been formally established as an NP-Hard problem within manufacturing. Nevertheless, it finds extensive application across diverse industrial sectors [34], [35].

With the advent of the Industry 4.0 revolution in 2011, the concept of cyber-physical systems expanded to encompass the production process, giving rise to the notion of cyber-physical production systems within the realm of smart manufacturing [36], [37]. These systems represent optimized and integrated processes that leverage recent technological advancements such as big data algorithms [38]. As industries embraced Industry 4.0 technologies, the emergence of Industry 5.0 aimed to ensure the sustainability of production and services [39]. While Industry 4.0 focused on integrating data with aut

---
[Ref5]
source=6.md
title=4.2.5 Integrated Control and Evaluation Interface
chunk_id=6_md_21
span=(30713,31672)
score=0.4590
text:
# 4.2.5 Integrated Control and Evaluation Interface

In addition to the four main action steps, the developed methodology has a control loop, which is created by repeating steps 3 and 4. This is intended to ensure a consistently high quality of the decision result. The control loop is embedded into the control and evaluation interface presented by [7], which supports automated pre-processing of the raw production data, manages different projects and scenarios and provides an integration into the simulation and python environments to handle all instances in just one tool. Thus, important simulation support such as pre-assignment of scenarios to fill production with existing orders in a realistic way and simulation of experiment instances for visualization are integrated into the tool. Finally, comparing the different scenario types by their respective key figures helps to quickly decide on necessary decisions for a running order release system.

---
[Ref6]
source=3.md
title=2 Problem Formulation
chunk_id=3_md_6
span=(11217,13417)
score=0.4539
text:
# 2 Problem Formulation

This study focuses on the DHFSSP, a scenario characterized by significant randomness and uncertainty in job arrival times. These jobs must be efficiently processed in a complex production system comprising multiple stages. Each stage is equipped with one or more machines, and the jobs are required to pass through these stages in sequence. The core challenge of this problem lies in the unpredictability of job arrival times, which not only aligns more closely with the real operational environment of discrete manufacturing but also poses new challenges to traditional production scheduling. In our study of DHFSSP, the primary objective of scheduling is to minimize the total completion time, that is, the total duration from the commencement of processing the first job to the completion of the last job. By achieving this objective, we can enhance the operational efficiency and output of the entire production system and effectively respond to the evolving job demands and production environments. Essentially, this objective seeks to achieve higher production throughput and more efficient resource allocation. To accomplish this goal, timely decision-making in the scheduling process is imperative to ensure that newly arrived jobs are appropriately assigned to suitable machines. During this process, the scheduling system must comprehensively consider each job’s processing time, equipment requirements, and the availability and current status of machines at each stage. Given the uncertainty of job arrival times, the required scheduling system must exhibit high adaptability and flexibility to promptly and effectively address various contingencies, including job sequence reorganization and machine reallocation. This paper uses a series of mathematical symbols to describe the variables of the problem (as shown in Table 1) and constructs a mathematical model to express these relationships and constraints, as presented below.

Table 1: Symbols and Descriptions for Scheduling Problem

<table><tr><td rowspan=1 colspan=1>Symbol</td><td rowspan=1 colspan=1>Description</td></tr><tr><td rowspan=1 colspan=1>J</td><td rowspan=1 colspan=1>set of jobs,{J1,J2,..,Jn}

---
[Ref7]
source=7.md
title=2.4 Literature Review Summary
chunk_id=7_md_10
span=(16621,18334)
score=0.4527
text:
# 2.4 Literature Review Summary

Despite these successes, existing research efforts reveal gaps. One common limitation is the difficulty in accurately reflecting the dynamics of real-world manufacturing environments in the optimization process. Moreover, many studies focus on isolated aspects of the scheduling problem, such as sequencing or timing, without a comprehensive approach that captures the entire spectrum of operational decisions, including machine allocation and job prioritization. Additionally, there’s a notable scarcity in research that addresses the dynamic nature of manufacturing systems.

Our research aims to bridge these gaps by proposing an approach that leverages DRL with a DES for JSSP. By creating a DES environment that represents the dynamics and complexities of real-world manufacturing processes, the DRL agent is trained to identify and adapt to patterns, leading to more robust and adaptive scheduling solutions. Unlike existing studies, our approach encapsulate both assignment and sequencing decisions, providing a holistic optimization strategy that can dynamically adjust to changes and disruptions. The hypothesis underpinning this research is that the combination of DRL and DES holds the potential to improve the efficiency of JSSP. This improvement comes from the DRL agent’s ability to learn complex, nuanced strategies for resource allocation and task prioritization that are beyond the scope of traditional heuristics. Moreover, the DES provides a safe and scalable environment for the agent to explore a wide range of scheduling scenarios, including those involving uncertainties and operational changes, thereby enhancing the adaptiveness of scheduling solutions.

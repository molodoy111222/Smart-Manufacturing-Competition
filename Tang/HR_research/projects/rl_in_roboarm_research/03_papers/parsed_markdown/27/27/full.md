# The Research on Adaptive Topology Reconfiguration Algorithm for Medium Voltage Distribution Networks Based on Deep Reinforcement Learning

Yang Lei State Grid Hubei Electric Power Co., Ltd. Electric Power Science Research Institute Wuhan, China 304231569@qq.com

Yong Cai State Grid Hubei Electric Power Co., Ltd Wuhan, China yongcai@163.com

Fan Yang State Grid Hubei Electric Power Co., Ltd. Electric Power Science Research Institute Wuhan, China fanyang@163.com

Zhichun Yang State Grid Hubei Electric Power Co., Ltd. Electric Power Science Research Institute Wuhan, China Zc1890@163.com

Jun Zhang State Grid Hubei Electric Power Co., Ltd Wuhan, China Junzh7@163.com

Chuanqiang Zhao\* Qingdao Dingxin Communication Co., Ltd Qingdao, China 420958227@qq.com

Abstract—The efficient and flexible operation of mediumvoltage distribution networks is critical for ensuring reliable and high-quality power delivery. As the complexity of these networks increases, traditional topology reconstruction methods face challenges in optimizing performance while meeting multiple operational objectives. This paper proposes an adaptive topology reconstruction algorithm based on Deep Reinforcement Learning (DRL) to address these challenges. The topology reconstruction problem is formalized as a Markov Decision Process (MDP), with a multi-dimensional state representation that captures network topology, electrical parameters, and temporal dynamics. A novel deep Q-network structure is introduced, incorporating graph convolutional networks, attention mechanisms, and multi-task learning to effectively handle the complex characteristics of distribution networks. Extensive simulations demonstrate the proposed algorithm's superiority in optimizing network performance compared to existing methods.

Keywords-Deep Reinforcement Learning; Distribution Network Topology; Graph Convolutional Networks

# I. INTRODUCTION

In smart grid deployment, the distribution network connects the transmission network to end users, delivering electrical energy locally. Its performance directly affects power quality and reliability. Consequently, efficient and flexible operation of distribution networks has become increasingly important [1]. Network topology reconstruction, a cost-effective strategy for optimizing operations. By adjusting the network structure through switch state changes, it enhances system performance without requiring large hardware investments [2].

Early research focused on heuristic algorithms like the branch exchange method [3] and expert systems [4]. While these methods offer fast computation, they often struggle with largescale systems. Later, intelligent optimization techniques such as genetic algorithms [5] and particle swarm optimization [6] were adopted, improving solution quality but still facing issues like slow convergence and getting trapped in local optima, especially in multi-objective problems. Recently, deep learning approaches have been explored, using convolutional networks for topology [7] and recurrent networks for time-series features [8]. While effective in feature extraction, they overlook long-term decisionmaking in network management.

Deep Reinforcement Learning (DRL) [9], which combines deep learning with reinforcement learning, uses deep neural networks to approximate value or policy functions, enabling the handling of complex problems. DRL is well-suited for the dynamic environment of distribution networks, continuously learning and improving through interaction. It excels at making decisions that consider long-term impacts by maximizing cumulative rewards, balancing immediate performance with long-term reliability. However, challenges remain, such as the high-dimensional nature of power grid data and the need to balance multiple optimization objectives.

In this paper, we propose an adaptive topology reconstruction algorithm for medium-voltage distribution networks based on DRL, formalizing the problem as an MDP. The approach develops a multi-dimensional state representation incorporating network topology, electrical parameters, and temporal information, with an action space that respects practical engineering constraints. Additionally, an innovative Deep Q-Network (DQN) structure integrates Graph

Convolutional Networks (GCN), attention mechanisms, and multi-task learning to handle the complex characteristics of distribution networks. Extensive simulations on real-world data demonstrate the algorithm's optimization effectiveness.

# II. METHOD

In the following sections, we explain each component in detail and its role in the overall framework (c.f. Figure 1).

# A. Problem Modeling

The topology reconstruction of medium-voltage distribution networks is a combinatorial optimization problem, focused on improving system performance by modifying the network's topology. This problem is formulated as an MDP [10].

![](images/ffbd35537531238d70ea65d7a23dacea9eb3468655f06ae7c7001398f2dfd1e8.jpg)  
Figure 1 The structure of our method

The problem is defined by $\left( S , A , P , R , \gamma \right)$ . The state space $s \in S$ represents the comprehensive state of the distribution network at any moment, defined by $s = [ G , P _ { \mathit { l o a d } } , P _ { \mathit { f o r e c a s t } } , V , I ] .$ . Where $G = \left( V , E , W _ { \scriptscriptstyle _ { l } } \right)$ represents a weighted graph of the network topology, with $V$ denoting the set of node, $E$ the set of edges, and $W _ { \iota }$ the weight matrix reflecting line impedance. The state also includes $P _ { l o a d } \in \mathbb { R } ^ { | V | }$ , a real-time load vector; $P _ { f o r e c a s t } \in \mathbb { R } ^ { \nu }$ , a short-term load forecast vector; $V \in \mathbb { R } ^ { \mathcal { V } }$ , the node voltage magnitude vector; and $I \in \mathbb { R } ^ { | E | }$ , the line current vector. The dimensionality is given by:

$$
\mid S \mid = \mid V \mid ^ { 2 } + 4 \mid V \mid + \mid E \mid
$$

The action space $A$ consists of possible operations on the network's switch states, where each action is defined as $a = \left[ a _ { \mathrm { { \scriptscriptstyle i e } } } ; a _ { \mathrm { { \scriptscriptstyle s e t } } } \right]$ . Here, $a _ { \scriptscriptstyle { u e } } \in \{ 0 , 1 \} ^ { \scriptscriptstyle { E _ { t i e } } }$ represents the state of tie switches and the $a _ { \scriptscriptstyle s e c t } \in \{ 0 , 1 \} ^ { \scriptscriptstyle E _ { s e c t } }$ state of segment switches. The action space is limited by the radial constraint $\forall \nu \in V$ , #p ensures radial topology, the connectivity constraint ensures a path to a source node $p \in V _ { s o u r c e }$ , and the capacity constraint requires the current $I _ { e }$ to satisfy $I _ { \textit { e } } \leq I _ { \textit { e } } ^ { m a x }$ . State transition probabilities define the likelihood of moving to a new state after taking an action in the current state. Transitions $P \big ( s ^ { \prime } | s , a \big )$ are influenced by switch operations, stochastic load changes, and uncertainty from distributed generation. We assume state transitions follow the Markov property:

$$
P ( s _ { \iota + 1 } \mid s _ { \iota } , a , s _ { \iota - 1 } , a _ { \iota - 1 } , \ldots ) = P ( s _ { \iota + 1 } \mid s _ { \iota } , a _ { \iota } )
$$

# $B$ . Multi-dimensional State Representation

To capture the dynamic characteristics of a distribution network. We model the distribution network using a weighted graph. The weight matrix $\boldsymbol { W } _ { \boldsymbol { w } } \in \mathbb { R } ^ { m \times m }$ reflects the line impedance, we compute the normalized Laplacian matrix:

$$
L _ { _ { n o r m } } = I - D ^ { - 1 / 2 } A _ { _ m } D ^ { - 1 / 2 }
$$

Here, $A _ { _ m }$ is the adjacency matrix, $D$ is the degree matrix (with diagonal elements representing node degrees), and $I$ is the identity matrix. The eigenvalues and eigenvectors of $L _ { \mathrm { { n o r m } } }$ capture essential structural information of the network. Key electrical parameters are mapped onto the graph structure, with the node feature matrix $\boldsymbol { X } , \in \mathbb { R } ^ { n \times d _ { \nu } }$ defined as:

$$
X _ { \nu } \big [ i \big ] \ = \ [ V _ { \ast } , P _ { \mathrm { \scriptscriptstyle { l o a d , i } } } , Q _ { \mathrm { \scriptscriptstyle { l e a d , i } } } , t y p e _ { \mathrm { \scriptscriptstyle { i } } } ]
$$

where $V _ { _ i }$ denotes node voltage, $P _ { \mathrm { l o a d , i } }$ and $Q _ { \mathrm { { l o a d , i } } }$ represent the active and reactive loads, and type specifies the node type. The edge feature matrix $\boldsymbol { X } _ { e } \in \mathbb { R } ^ { m \times d _ { e } }$ is defined as:

$$
X _ { , } [ i ] \ = \ \left[ I _ { \ i } , P _ { \mathrm { \scriptscriptstyle { f i o w , i } } } , Q _ { \mathrm { \scriptscriptstyle { f i o w , i } } } , R _ { \ i } , X _ { \ i } , s t a t u s _ { \ i } \right]
$$

where $I _ { \mathbf { \Omega } _ { i } }$ is the line current, $P _ { \mathrm { n o w , i } }$ and $Q _ { \mathrm { n o w , i } }$ represent active and reactive power flows, $R _ { _ i }$ and $X _ { i }$ correspond to line resistance and reactance, and status indicates the switch status. We incorporate temporal information by introducing historical and forecast load sequences, processed using an LSTM to generate a fused time series feature vector. We use a hierarchical encoding scheme to represent the action $a = \left[ a _ { \mathrm { { \scriptscriptstyle t i e } } } ; a _ { \mathrm { { \scriptscriptstyle s e c t } } } \right]$ . This structure enables the algorithm to optimize different switching operations separately. To maintain the radial topology, a mask function $m _ { _ { \mathrm { r a d } } } \left( a \right)$ is designed: if an action results in a radial topology, set to 1, otherwise 0. For connectivity, a Depth-First Search algorithm is used to verify all load points are connected to the source node:

$$
m _ { _ { c o n n } } ( a ) = \{ \begin{array} { l l } { { 1 , } } & { { \mathrm { i f } \forall \nu \in V _ { _ { l o a d } } , \exists \mathrm { ~ a ~ p a t h ~ } \nu  \mathrm { ~ n o d e } , } } \\ { { 0 , } } & { { \mathrm { o t h e r w i s e } . } } \end{array} 
$$

Capacity constraints are defined as follows:

$$
R _ { _ { c a p a c i t y } } ( s , a ) = - \sum \frac { \operatorname* { m a x } ( 0 , I _ { e } - I _ { e } ^ { m a x } ) } { I _ { e } ^ { m a x } }
$$

The final feasible action space is defined as:

$$
A _ { \scriptscriptstyle f e a s i b l e } = \{ a \mid m _ { \scriptscriptstyle _ { r a d } } ( a ) = 1 \land m _ { \scriptscriptstyle _ { c o n n } } ( a ) = 1 \}
$$

# C. Improved Deep Q Network Structure

We propose a multi-task DQN (c.f. Figure 2). The GCN is used to process the distribution network's topological structure:

$$
H ^ { \scriptscriptstyle ( l + 1 ) } = \sigma ( \tilde { D } ^ { \scriptscriptstyle - 1 / 2 } \tilde { A } \tilde { D } ^ { \scriptscriptstyle - 1 / 2 } H ^ { \scriptscriptstyle ( l ) } W ^ { \scriptscriptstyle ( l ) } )
$$

where ${ \tilde { \cal A } } = { \cal A } + I$ is the adjacency matrix with self-connections, and $\tilde { D }$ is the corresponding degree matrix. This formulation captures the network's topological features and propagates them through the GCN layers. Time series data are processed using a 1D-CNN. To dynamically focus on critical network elements, we incorporate a self-attention mechanism:

$$
\mathrm { A t t e n t i o n } ( \mathcal { Q } , K , V ) = \mathrm { s o f t m a x } \left( \frac { \mathcal { Q } K ^ { \tau } } { \sqrt { d _ { \star } } } \right) V
$$

# Algorithm 1 Training Procedure

<table><tr><td>1: Initialize the main network Q(s,a;0) 2:Initialize the target network Q&#x27;(s,a; 0&#x27;)</td></tr><tr><td>3:Initialize the MetaController(ρ）and Replay Buffer 4: for each training round do</td></tr><tr><td>5: Observe initial state s</td></tr><tr><td>6: [W,W,W,W4,W5]=SoftMax(MetaController(s))</td></tr><tr><td>7: Select action a=argmaxQ(s,a;0,w)</td></tr><tr><td>8： Observe reward r=w *ri</td></tr><tr><td>9: Store (s,a,r,s&#x27;, [Wi,W,W,W4, W]) in D</td></tr><tr><td>10: Calculatey=r+ymaxQ&#x27;(s&#x27;,a&#x27;;0&#x27;,w)</td></tr><tr><td>11: Update 0←0-α·V(y-Q(s,a;0,w))²</td></tr><tr><td>12: UpdataΦ←-β·V(y-Q(s,a;0,w)²</td></tr><tr><td>13: if step %C=O then</td></tr><tr><td>14: 0&#x27;=τ*0+(1-τ)*0&#x27;</td></tr><tr><td>15: end if</td></tr><tr><td>16: if termination_condition_met then</td></tr><tr><td>17: break</td></tr><tr><td>18:end if 19:end for</td></tr></table>

Here, $\mathcal { Q } , K , V$ represent the query, key, and value matrices. Reward function is designed to target multiple objectives:

$$
\begin{array} { r l } & { R ( s , a , s ^ { \prime } ) = w _ { \scriptscriptstyle 1 } \cdot R _ { \scriptscriptstyle \mathit { l } } ( s ^ { \prime } ) + w _ { \scriptscriptstyle 2 } \cdot R _ { \scriptscriptstyle \mathit { \nu } } ( s ^ { \prime } ) + w _ { \scriptscriptstyle 3 } \cdot R _ { \scriptscriptstyle \mathit { \nu } } ( s ^ { \prime } ) } \\ & { ~ + w _ { \scriptscriptstyle 4 } \cdot R _ { \scriptscriptstyle \mathit { \nu } } ( a ) + w _ { \scriptscriptstyle 5 } \cdot R _ { \scriptscriptstyle \mathit { \epsilon } } ( s ^ { \prime } ) } \end{array}
$$

Where each term corresponds to a sub-objective, and the weights $w _ { \scriptscriptstyle 1 } , \ldots , w _ { \scriptscriptstyle S }$ dynamically adjust their relative importance. The DQN adopts a multi-head output structure to predict the various components of the reward function:

$$
\begin{array} { r l } & { ( R _ { i } ( s ^ { \prime } ) = - ( \sum _ { e } ( \frac { I _ { e } ^ { 2 } \cdot R _ { e } } { P _ { m a x } } ) ) , R _ { v } ( s ^ { \prime } ) = - ( \sum \frac { \big | V _ { i } - V _ { n o x } \big | } { \big | V \big | \cdot V _ { n o x } } ) } \\ & {  \begin{array} { r } { R _ { b } ( s ^ { \prime } ) = - ( \frac { \operatorname { s t d } ( P _ { f } ) } { \operatorname { m e a n } ( P _ { f } ) } ) , R _ { s } ( a ) = - ( \sum \frac { \big | a _ { j } - a _ { j , n e x } \big | } { \big | A \big | } ) } \\ { R _ { c } ( s ^ { \prime } ) = - ( \sum \frac { \operatorname * { m a x } ( 0 , S _ { e } / S _ { n o x } - 1 ) } { \big | E \big | } ) } \end{array} } \end{array}
$$

Where $R _ { \iota } ( s ^ { \prime } )$ is loss prediction head, $I _ { \epsilon }$ is the current through line $e \mathrm { ~ , ~ } R _ { e }$ is the resistance, and $P _ { \it { n u l } }$ is the total load demand.

$R _ { \nu } ( s ^ { \prime } )$ is voltage deviation prediction head, $V _ { _ i }$ is the voltage at node $i$ , $V _ { _ { n o r m } }$ is the nominal voltage, and $\vert V \vert$ is the total number of nodes. $R _ { b } ( s ^ { \prime } )$ is load balancing prediction head, $P _ { f }$ is the load power vector for each feeder. $R _ { s } ( a )$ is switch operation prediction head, $a _ { _ { j } }$ is the current state of switch $j \ , \ a _ { _ { j , p r e v } }$ is its previous state, and $\mid A \mid$ is the total number of switches. $R _ { c } ( s ^ { \prime } )$ is capacity constraint prediction head, $S _ { e }$ is the apparent power of line or transformer $e$ , and $S _ { e , m a x }$ is its rated capacity. To adjust the importance of each sub-objective, we introduce a metacontroller network that takes the current state and outputs weights for each sub-objective. These weights are used in the reward function and for combining the outputs from each Qvalue prediction head.

![](images/8d150f7e42c5b677eed47d1d27e7ec7f10bb82625ecd1c1c4ed33ffd7654a18a.jpg)  
Figure 2 Multi-task deep Q network structure

# III. EXPREIMENT AND RESULTS

# A. Experiment Setup

We simulate a local medium-voltage distribution network in a Chinese city. The initial grid topology is shown in Figure 3, featuring $6 \ \mathrm { ~ \textmu ~ } 3 5 \mathrm { k V }$ substations operating in an open-loop configuration with 46 actionable branches and 39 load points. The simulation runs from March 1 to December 29, 2023, with data collected every 15 minutes. The experimental hardware includes an Intel Xeon E5-2680 v4 CPU, NVIDIA Tesla V100 GPU. The operating system is Ubuntu $2 0 . 0 4 \mathrm { L T S }$ , using Python 3.8.5 and PyTorch 1.9.0 for deep learning, and OpenDSS 9.1.3.2 for power system simulation.

![](images/38fddd240c2c6b2edf1b65b212403a01fd6528d22e5fb1dc8d01b31689890895.jpg)  
Figure 3 Initial operation topology of the power grid

# B. Eriment Result

First, we evaluated the initial operational state of the medium-voltage distribution network. Table 1 shows the initial current distribution and system reliability indicators. The current imbalance reaches $2 3 . 7 \%$ , reflecting uneven load distribution. Additionally, the system's annual average outage time is 126.3 minutes, highlighting the need for reliability improvement. We compared the performance of the proposed DRL-ANR algorithm with seven others: exhaustive search, genetic algorithm (GA), particle swarm optimization (PSO), hybrid ant colony optimization (HACO), expert systems (ES), traditional Q-learning (TQL), and a DQN without the improvements introduced in this paper. The experimental results in Table 2 summarize the performance indicators for each algorithm after topology reconstruction. The DRL-ANR algorithm performs well in reducing system losses, finding near-optimal solutions while cutting computational time compared to exhaustive search.

TABLE 1 INITIAL SYSTEM CURRENT AND RELIABILITY INDICES  

<table><tr><td>Metric</td><td>Value</td></tr><tr><td>Average Branch Current (A)</td><td>178.6</td></tr><tr><td>Maximum Branch Current (A)</td><td>312.4</td></tr><tr><td>Current Imbalance Degree (%)</td><td>23.7</td></tr><tr><td>System Loss (kW)</td><td>426.8</td></tr><tr><td>SAIDI (minutes/year)</td><td>126.3</td></tr><tr><td>SAIFI (interruptions/year)</td><td>1.85</td></tr><tr><td>ASAI (%)</td><td>99.976</td></tr></table>

TABLE 2 PERFORMANCE COMPARISON OF RECONFIGURATION ALGORITHM   

<table><tr><td>Method</td><td>Loss (%)</td><td>Current (%)</td><td>SAIDI(%)</td><td>Time(s)</td></tr><tr><td>Exhaustive</td><td>19.1</td><td>8.9</td><td>16.1</td><td>3600+</td></tr><tr><td>GA</td><td>17.2</td><td>11.5</td><td>13.8</td><td>58.7</td></tr><tr><td>PSO</td><td>16.8</td><td>12.1</td><td>13.2</td><td>45.2</td></tr><tr><td>HACO</td><td>17.5</td><td>10.8</td><td>14.5</td><td>62.3</td></tr><tr><td>ES</td><td>15.3</td><td>13.7</td><td>11.9</td><td>1.8</td></tr><tr><td>TQL</td><td>14.1</td><td>15.2</td><td>10.7</td><td>8.6</td></tr><tr><td>DQN</td><td>17.1</td><td>12.8</td><td>13.5</td><td>3.1</td></tr><tr><td>Ours</td><td>18.7</td><td>9.2</td><td>15.6</td><td>3.3</td></tr></table>

![](images/2395e92047eb9771f23aece2acd7eacc10ea9a63d308f2c4773a9833f77ec30e.jpg)  
Figure 4 The system load curve over 24 hours on this day

![](images/666145f08be8688c2aec7d309795d0acaefbae8d8baa61a70b965853b0d435d9.jpg)  
Figure 5 The loads before and after reconstruction during a day

We selected July 15, a high-load summer day. Figure 4 shows the system load curve over 24 hours, highlighting when the DRL-ANR algorithm triggered network reconstruction. On this day, the algorithm performed eight reconstructions, mainly during rapid load fluctuations. After each reconstruction, system losses were reduced by an average of $1 2 . 3 \%$ . Notably, at 20:30, during peak load, the algorithm successfully avoided overload risk on two critical lines, showcasing its adaptability. Figure 5 compares load distribution before and after the algorithm's implementation over a typical 24-hour working day. The most significant load reduction occurred during the morning peak, with a maximum decrease of approximately $1 3 . 2 \bar { 5 } \ \mathrm { \bar { ~ M } W }$ demonstrating the algorithm's efficacy in redistributing load during high-demand periods.

# IV. CONCLUSIONS

This paper presents an adaptive topology reconstruction algorithm for medium-voltage distribution networks, using DRL for network optimization. By modeling the problem as an MDP and incorporating a multi-dimensional state representation, the method effectively captures the network's topological, electrical, and temporal features. The DQN, integrating GCN, attention mechanisms, and multi-task learning, shows improvements over traditional methods. However, the algorithm's performance relies on training data, which may not fully reflect real-world scenarios. Future work will test the method on more diverse networks to validate its effectiveness and robustness.

# ACKNOWLEDGMENT

State Grid Hubei Electric Power Co., Ltd. Science and Technology Project - B3153221001K - Research and Application of High-Precision Fault Location Technology for Distribution Networks Based on Traveling Wave Theory.

# REFERENCES

[1] Jiang X, Zhou Y, Ming W, et al. An overview of soft open points in electricity distribution networks[J]. IEEE Transactions on Smart Grid,   
2022, 13(3): 1899-1910. [2] van Waarde H J, Tesi P, Camlibel M K. Topology identification of heterogeneous networks: Identifiability and reconstruction[J]. Automatica,   
2021, 123: 109331. [3] Zhan, Junpeng, et al. "Switch opening and exchange method for stochastic distribution network reconfiguration." IEEE Transactions on Smart Grid   
11.4 (2020): 2995-3007.   
[4] Bennett C J, Stewart R A, Lu J W. Forecasting low voltage distribution network demand profiles using a pattern recognition based expert system[J]. Energy, 2014, 67: 200-212.   
[5] Riaño F E, Cruz J F, Montoya O D, et al. Reduction of losses and operating costs in distribution networks using a genetic algorithm and mathematical optimization[J]. Electronics, 2021, 10(4): 419.   
[6] Silva, Lindenberg I., et al. "Reduced search space combined with particle swarm optimization for distribution system reconfiguration." Electrical Engineering 103 (2021): 1127-1139.   
[7] Rai P, Londhe N D, Raj R. Fault classification in power system distribution network integrated with distributed generators using CNN[J]. Electric Power Systems Research, 2021, 192: 106914.   
[8] Jaramillo A F M, Laverty D M, Morrow D J, et al. Load modelling and non-intrusive load monitoring to integrate distributed energy resources in low and medium voltage networks[J]. Renewable Energy, 2021, 179: 445- 466.   
[9] Wang X, Wang S, Liang X, et al. Deep reinforcement learning: A survey[J]. IEEE Transactions on Neural Networks and Learning Systems, 2022, 35(4): 5064-5078.   
[10] Kumar N, Derman E, Geist M, et al. Policy gradient for rectangular robust markov decision processes[J]. Advances in Neural Information Processing Systems, 2024, 36.
# Dynamic Split Computing Framework for Multi-Task Learning Models: A Deep Reinforcement Learning Approach

HANEUL $\mathsf { K O } ^ { \mathbb { ( D ) } }$ , (Senior Member, IEEE), SANGWON SEO 2, (Graduate Student Member, IEEE), AND SANGHEON PACK 3, (Senior Member, IEEE)

1Department of Electronic Engineering, Kyung Hee University, Yongin-si, Gyeonggi-do 17104, South Korea   
2Department of Electrical Engineering and Computer Science, KTH Royal Institute of Technology, 100 44 Stockholm, Sweden   
3School of Electrical Engineering, Korea University, Seoul 02841, South Korea

Corresponding author: Sangheon Pack (shpack@korea.ac.kr)

This work was supported by the National Research Foundation (NRF) of Korea Grant funded by Korean Government [Ministry of Science, ICT and Future Planning (MSIP)] under Grant RS-2024-00340698 and Grant RS-2024-00451909.

ABSTRACT Split computing has emerged as a promising approach to alleviate the resource constraints of IoT devices by offloading computation to edge servers. However, conventional split computing schemes fail to effectively support multi-task learning (MTL) models, which feature a shared backbone and multiple task-specific branches. These structural characteristics, combined with the variability of network conditions, require a more flexible and adaptive offloading strategy. In this paper, we propose a deep reinforcement learning (DRL)-based dynamic split computing framework (D2SCF) tailored for the MTL model. In D2SCF, the MTL model is first split into a head model of the shared layers and several tail models for the task-specific layers (i.e., individual output branches). Subsequently, an IoT device makes decisions regarding the split computing of the head and tail models. To minimize the average task completion time across multiple tasks and the energy consumption of the IoT device, we formulate a Markov decision process problem. The formulated problem is solved using a model-free DRL algorithm (i.e., a deep deterministic policy gradient). Evaluation results demonstrate that D2SCF reduces the average task completion time by more than $50 \%$ compared to conventional split computing schemes, while maintaining low energy consumption on the IoT device. Moreover, it consistently outperforms baseline methods across heterogeneous network settings, confirming its robustness in dynamic environments.

INDEX TERMS Split computing, inference, multi-task learning, reinforcement learning, deep deterministic policy gradient.

# I. INTRODUCTION

Deep neural networks (DNNs) are currently the most widely utilized machine learning tool in smart Internet of Things (IoT) applications, and are attracting increasing attention due to their outstanding performance in terms of inference accuracy [1], [5]. Specifically, for executing multiple inference tasks that exploit similar features of common input data, IoT devices can exploit the multi-task learning (MTL) model [2], [3] instead of individually conducting inferences of multiple models. For example, for autonomous driving, depth detection, object detection, and image segmentation

The associate editor coordinating the review of this manuscript and D approving it for publication was Hang Shen

can be performed simultaneously with the MTL model because all tasks may require common features of the image. In addition, two tasks for the classification of animal images can be simultaneously handled with the MTL model because both tasks may require common features to recognize fur patterns and color. For the extraction of these common features, typical MTL models have shared layers that are followed by individual output branches (i.e., task-specific layers). Owing to this model architecture, inference (i.e., forward propagation) in shared layers can proceed only once, even when multiple tasks have to be conducted [6].

To further reduce completion time and energy consumption, IoT devices can exploit split computing, in which some parts of the model are offloaded to an external computing node. Numerous studies have been conducted to optimize the performance of split computing [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17], [18], [19], [20], [21], [22], [23], [24], [25], [26], [27], [28], [29], [30]. These studies can be categorized into: 1) conventional split computing [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17], [18], 2) split computing with bottleneck injection [19], [20], [21], [22], [23], [24], [25], and 3) split computing with early-exit points [26], [27], [28], [29], [30]. Despite the extensive studies on split computing, prior works have mainly considered single-task models, and thus have not addressed the distinctive structure of multi-task learning (MTL) models, which introduce multiple taskspecific branches. Consequently, there exists a clear research gap in developing dynamic split computing frameworks specifically designed for MTL models under dynamic edge environments.

A typical neural network model can be split into one head model and one tail model. Therefore, an intuitive distribution strategy is to allocate the head model to the IoT device and the tail model to the edge cloud. However, multi-task learning (MTL) models differ in that they consist of shared layers followed by several task-specific branches, allowing for a multitude of distribution options. The presence of multiple distribution possibilities introduces a key challenge: determining which parts of the model should be allocated to which computing node (i.e., the IoT device or the edge cloud). For instance, a straightforward strategy could involve executing the head model and a subset of tail models at the IoT device while offloading the remaining tail models to the edge cloud. In this case, the IoT device performs inference using the head model and sends the resulting intermediate data to the edge cloud for further processing using the tail models. However, each tail branch in an MTL model often contains large fully connected layers, resulting in substantial computational complexity (FLOPS) [33]. Given these characteristics, deciding how to distribute MTL models between computing nodes becomes highly challenging, particularly in dynamic edge cloud environments. Moreover, the available computing resources at the edge cloud can fluctuate over time, making it difficult to fully exploit the benefits of split computing for MTL models. To sum up, the MTL model-splitting problem introduces two critical technical challenges: 1) the large number of possible distribution options resulting from multiple taskspecific branches, and 2) the dynamic variation of available computing resources at both the IoT device and the edge cloud.

In this paper, we propose a deep reinforcement learning (DRL)-based dynamic split computing framework (D2SCF) for MTL models. In D2SCF, an MTL model is first split into: a head model of the shared layers; and several tail models (i.e., individual output branches). The IoT device then makes decisions regarding the split computing of the head and tail models. Specifically, it decides 1) whether to conduct the head model by itself and 2) whether to conduct each tail model by itself. For optimal decisions, we formulate a Markov decision process problem (MDP) to minimize the average task completion time and energy consumption of the IoT device. To solve the formulated problem without prior knowledge of the environment, a model-free DRL algorithm (i.e., deep deterministic policy gradient (DDPG)) is used. Evaluation results demonstrate that D2SCF consumes less than half the average task completion time compared to the conventional split computing scheme, while maintaining a sufficiently low energy consumption of the IoT device. Moreover, it adaptively adjusts the policies, considering its operational environment.

The contributions of this paper can be summarized as follows: 1) the optimal performance on the average task completion time and energy consumption cannot be achieved through previous split computing approaches because they do not consider this special characteristic of the MTL model. In contrast, D2SCF is designed considering the special characteristics of the MTL model, that is, in D2SCF, multiple tail models (i.e., individual output branches) can be distributed and processed in two computing nodes (i.e., IoT device and edge cloud); therefore, a sufficiently low average task completion time can be achieved while the energy consumption of the IoT device is reduced; 2) the optimal policies in D2SCF can be achieved using a DRL algorithm that can estimate the dynamicity of the network environment without prior knowledge of the environment; and 3) various evaluation results obtained under various conditions are presented and discussed, providing valuable guidelines for the split computing framework for the MTL model.

The remainder of this paper is structured as follows. Section II covers the related work; Section III introduces D2SCF; Section IV formulates the MDP model; Section V describes the learning algorithm; Section VI presents and discusses the evaluation results; and Section VII presents the final conclusions.

# II. RELATED WORK

Numerous studies have investigated approaches to reduce task completion time in split computing environments [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17], [18], [19], [20], [21], [22], [23], [24], [25], [26], [27], [28], [29], [30]. These studies can be categorized into: 1) split computing without architecture modification [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17], [18]; 2) split computing with bottleneck injection [19], [20], [21], [22], [23], [24], [25]; and 3) split computing with early-exit points [26], [27], [28], [29], [30].

Kang et al. [7] devised a two-stage process to automatically split a model. The first stage involves the development of estimation models to predict the execution time and energy consumption of each layer. The second stage involves the dynamic determination of the splitting point based on the estimation models. Krouka et al. [8] devised a strategy that does pruning and compression before splitting the DNN model to reduce the energy consumption of IoT devices while maintaining a high inference accuracy. Yan et al. [9] jointly optimized the placement and splitting of the model to achieve optimal performance in terms of energy consumption and task completion time considering the network dynamics. Eshratifar et al. [10] formulated an optimization problem to find multiple splitting points and then transformed it into a well-known problem using a pre-existing solving algorithm. He et al. [11] used a queueing model to estimate task completion time and formulated a joint optimization problem for the splitting point decision and resource allocation. Also, they divided the formulated problem into sub-problems and developed a heuristic approach for sequentially solving the sub-problems. Tang et al. [12] investigated an optimization problem for model splitting in a resource-constrained multidevice environment. Moreover, they discovered special properties of the model splitting problem and devised an algorithm that could achieve the optimal solution in polynomial time based on these properties. Wang and Zhang [13] developed a distributed computing architecture that decides whether retransmission is required considering the inherent error tolerance of intermediate data to reduce unnecessary retransmissions. Wang et al. [14] proposed a system that can decide the optimal splitting points with a low communication cost. Karjee et al. [15] suggested an adaptive model splitting algorithm based on machine learning to reduce task completion time considering the conditions of heterogeneous networks. Tuli et al. [16] introduced a large-model splitting algorithm that exploits a multi-armed bandit to determine several splitting points and distribute the split models to edge clouds taking into account the computing power available to these edge clouds. Lee et al. [17] introduced a model splitting framework that is adaptive to wireless channels to reduce the task completion time taking into account the memory and energy constraints of IoT devices. Liu et al. [18] proposed a collaborative framework in which a partitioning algorithm is employed to obtain two optimal splitting points considering the estimated inference latency and dynamic network conditions.

Matsubara et al. [19] proposed a supervised compression technique that discretizes the intermediate data to reduce the burden on networks. Matsubara et al. [20] proposed a splitting algorithm in which knowledge distillation is used for the head model to reduce the inference time. In addition, to further reduce the inference time, the algorithm conducts bottleneck injection and quantization when transmitting the intermediate data. Lee et al. [21] designed a splitable neural network that scales down the feature extractor while scaling up the feature reconstructor for reliable performance. Choi et al. [22] proposed a back-and-forth neural network to reconstruct an original feature map from a compressed map. Eshratifar et al. [23] introduced a new neural network architecture to compress the spatial dimensions (i.e., height and width of the feature map) and reduce the number of channels. Shao and Zhang [24] designed a neural network with a bottleneck considering the strong sparsity and fault tolerance of the intermediate data. Hu and Krishnamachari [25] inserted auto-encoders into an original neural network and proposed a scheduler that dynamically selects pre-trained compressors by considering the bandwidth variation. Note that in split computing with bottleneck injection, the neural network is typically split at the bottleneck.

Li et al. [26] proposed a new model splitting architecture that makes decisions regarding the early-exit and splitting points to increase the inference reliability while maintaining the completion time within a certain limit. Laskaridis et al. [27] introduced a method that monitors the resources of the edge cloud and IoT device, and uses application requirements to decide the early-exit and splitting policies. Zeinali et al. [28] proposed a two-tier classification framework, in which the decision unit identifies the result of the early-exit that has been classified incorrectly by the head model and sends the results to the tail model for further inferences. Liu et al. [29] formulated a joint optimization problem for the allocation of communication and computational resources considering batching and earlyexit concepts. In addition, they derived an optimal policy in an environment where sufficient bandwidth is given. Zeng et al. [30] designed a split computing framework with two main modules: neural network right-sizing and neural network partitioning. The DNN right-sizing module reshapes the model in the early-exit mechanism, whereas the DNN partition module facilitates cooperative inference execution between the IoT device and edge cloud.

Complementary to the above-mentioned split computing approaches, physical realization of deep neural networks through optical systems and metasurface-based technologies has been explored to accelerate inference. Lin et al. [31] proposed all-optical diffractive deep neural networks (D2NNs), demonstrating that inference could be performed by the passive propagation of light through multiple diffractive layers. Furthermore, intelligent metasurfaces have emerged as a promising avenue for enabling physical-layer acceleration of machine learning models [32].

However, no study has considered salient characteristics of the MTL model, i.e., an MTL model can be split into one head model and several tail models and thus different distribution options can be adopted. Meanwhile, since available computing resources of IoT devices and the edge cloud change dynamically, the task completion time can significantly increase due to the shortage of resources. To sum up, the MTL model-splitting problem has two technical challenges: 1) lots of distribution options; and 2) dynamicity of available computing resources. Without solving these technical challenges, the optimal performance on task completion time and energy consumption cannot be achieved.

# III. DRL-BASED DYNAMIC SPLIT COMPUTING FRAMEWORK (D2SCF)

Figure 1 illustrates the system model of this paper. To conduct the inference of multiple tasks simultaneously with low task completion time and energy consumption, we consider an MTL model. The MTL model is designed to perform multiple tasks concurrently using a single input, leveraging a shared feature extraction backbone followed by task-specific branches. The shared layers extract common representations from the input data, which are then passed to each task branch to produce individual task outputs. As illustrated in Figure 1, each task-specific branch is composed of different types of neural layers (e.g., convolutional layers, dense layers, or recurrent neural networks), reflecting the heterogeneous nature of the tasks being handled.

![](images/b4cc321fefafccb5b84e47299533b47cacf8c90301226c5074c8d5dcfd1839ad.jpg)  
FIGURE 1. System model.

Each branch can generate the result for the $k$ th task $T _ { k }$ . The MTL model can be split into a head model of the shared layers and several tail models of the task-specific layers.1 The head model $M _ { H }$ can be described as $M _ { H } = ( U _ { H } , I , D )$ , where $U _ { H }$ denotes the number of CPU (or GPU) cycles required for conducting the head model. In addition, $I$ and $D$ are the input and intermediate data sizes, respectively. On the other hand, the tail model for $T _ { k } , M _ { T , k }$ , can be represented by $M _ { T , k } = ( U _ { T , k } , D , R _ { k } )$ , where $U _ { T , k }$ and $R _ { k }$ are the number of CPU (or GPU) cycles required to run the tail model for $T _ { k }$ and the result size of $T _ { k }$ , respectively. Note that all of the tail models use the same intermediate data as their inputs but have different numbers of required CPU (or GPU) cycles and result sizes. Therefore, it is important for IoT devices to decide whether to conduct each tail model by itself, taking into account the intrinsic feature of tail models.

In D2SCF, an IoT device makes decisions regarding the split computing of the head and tail models. Specifically, it decides 1) whether to conduct the head model by itself and 2) whether to conduct each tail model by itself. Before making decisions regarding the split computing of head and tail models, the IoT device measures its channel gain only once by exchanging signaling with the base station. If the IoT device decides to conduct the head model by itself and not to conduct all tail models by itself, it runs the head model and transmits the intermediate data and the list of $T _ { k }$ that should be conducted at the edge cloud.2 Then, the IoT device runs the tail models that are not included in the list. On the other hand, after receiving the intermediate data and the list of $T _ { k }$ , the edge cloud runs the tail models included in the list. Meanwhile, if the IoT device decides not to conduct any head model on its own, it transmits the raw input data to the edge cloud. Then, the edge cloud generates all the results by conducting the entire MTL model.

Intuitively, the average task completion time and energy consumption of the IoT device are affected by the IoT device’s decisions. Furthermore, the average task completion time is influenced by the dynamicity of the available computing powers of the edge cloud and IoT device, $C _ { E }$ and $C _ { M }$ , and the channel gain $H$ . Specifically, the channel gain determines the transmission latency and energy cost, thereby influencing whether offloading computation is advantageous. Meanwhile, the available computing power at both the IoT device and the edge cloud directly impacts the inference time. Therefore, both parameters are critical for dynamically optimizing the split computing decisions to minimize the overall system cost. Based on these observations, D2SCF optimizes decision-making by jointly considering the dynamicity of the available computing power at both the IoT device and the edge cloud, as well as the channel gain.

# IV. MARKOV DECISION PROCESS

To minimize energy consumption and average task completion time, we formulate the MDP model, in which the agent (i.e., IoT device) periodically takes appropriate actions to minimize cost. In other words, in this paper, the IoT device appropriately decides 1) whether to conduct the head model by itself; and 2) whether to conduct each tail model by itself at time epoch $T ~ = ~ \{ 1 , 2 , 3 , . . . \}$ . Important notations are summarized in Table 1.

# A. STATE SPACE

The overall state space $\mathbf { s }$ is defined as the Cartesian product of three discrete state components:

$$
\mathbf { S } = \mathbf { G } \times \mathbf { C _ { E } } \times \mathbf { C _ { M } }
$$

where $\mathbf { G }$ denotes the state space for the channel gain. In addition, $\mathbf { C _ { E } }$ and $\mathbf { C _ { M } }$ represent the available computing powers of the edge cloud and IoT device, respectively. Since $\times$ denotes the Cartesian product, the complete state $S \in \mathbf { S }$ is represented as a tuple $( G , C _ { E } , C _ { M } )$ , where $G \in \mathbf { G }$ , $C _ { E } \in \mathbf { C } _ { E }$ , and $C _ { M } \in \mathbf { C } _ { M }$ . This formulation allows the DRL agent to make informed decisions based on both network dynamics and the availability of computational resources at each endpoint.

G can be described as

$$
\mathbf { G } = \left\{ G ^ { \operatorname* { m i n } } , G ^ { \operatorname* { m i n } } + \epsilon _ { G } , \dots , G ^ { \operatorname* { m a x } } \right\}
$$

2Since the proposed framework transmits intermediate data instead of raw input data, it inherently provides a degree of enhanced security by mitigating the exposure of original sensitive information. Developing more advanced techniques to protect intermediate data during transmission can be considered as an important future research direction.

TABLE 1. Important notations.   

<table><tr><td>Notation</td><td>Description</td></tr><tr><td>Tk</td><td>kth task</td></tr><tr><td>S</td><td>Overall state space</td></tr><tr><td>H</td><td>State space for channel gain</td></tr><tr><td>CE</td><td>State space for the available computing power of the edge cloud</td></tr><tr><td>Cm</td><td>State space for the available computing power of IoT device</td></tr><tr><td>H</td><td>Unit of the channel gain</td></tr><tr><td>EC</td><td>Unit of the computing power</td></tr><tr><td>Hmin</td><td>Minimum channel gain</td></tr><tr><td>Hmax</td><td>Maximum channel gain</td></tr><tr><td>cmax</td><td>Maximum computing power of the edge cloud</td></tr><tr><td>cmax</td><td>Maximum computing power of IoT device</td></tr><tr><td>A</td><td>Overall action space</td></tr><tr><td>AH</td><td>Action spaces for the head model</td></tr><tr><td>AT,k</td><td>Action spaces for the tail model for Tk</td></tr><tr><td>EH</td><td>Energy consumption for conducting the head model</td></tr><tr><td>ET,k</td><td>Energy consumption for conducting the tail model for Tk</td></tr><tr><td>山</td><td>Inference latency of the head model</td></tr><tr><td>LT</td><td>Transmission latency of the intermediate data</td></tr><tr><td>L</td><td>Inference latency of the tail model of the specific layers for Tk</td></tr><tr><td>UH</td><td>Required CPU(or CPU) cycles for conducting the head model</td></tr><tr><td>UT,k</td><td>Required CPU (or CPU) cycles for conducting the tail model</td></tr><tr><td>1</td><td>for Tk Input data size</td></tr><tr><td>D</td><td>Intermediate data size</td></tr><tr><td>Rk</td><td>Result size of Tk</td></tr><tr><td>TR</td><td>Average transmission rate</td></tr><tr><td>W</td><td>Channel bandwidth</td></tr><tr><td>PT</td><td>Transmission power of IoT device</td></tr><tr><td>g2</td><td>Noise power</td></tr></table>

where $G ^ { \mathrm { m i n } }$ and $G ^ { \mathrm { m a x } }$ are the minimum and maximum channel gains, respectively. $\epsilon _ { G }$ represents the unit step size of the channel gain.

When Cmax and $C _ { E } ^ { \mathrm { m a x } }$ denote the maximum computing powers of IoT device and the edge cloud, respectively, $\mathbf { C _ { M } }$ and $\mathbf { C } _ { \mathbf { E } }$ can be represented by

$$
\mathbf { C } _ { \mathbf { M } } = \left\{ \epsilon _ { C } , 2 \epsilon _ { C } \dots , C _ { M } ^ { \mathrm { m a x } } \right\}
$$

and

$$
\mathbf { C } _ { \mathbf { E } } = \left\{ \epsilon _ { C } , 2 \epsilon _ { C } \dots , C _ { E } ^ { \mathrm { m a x } } \right\}
$$

where $\epsilon _ { C }$ is the unit step size of the computing power.

# B. ACTION SPACE

The overall action space is defined as

$$
\mathbf { A } = \mathbf { A } _ { \mathbf { H } } \times \prod _ { k } \mathbf { A } _ { \mathbf { T } , \mathbf { k } }
$$

where $\mathbf { A _ { H } }$ and $\mathbf { A } _ { \mathbf { T } , \mathbf { k } }$ denote the action spaces for the head and the tail models for $T _ { k }$ , respectively.

$\mathbf { A _ { H } }$ can be represented as

$$
\mathbf { A _ { H } } = \{ 0 , 1 \}
$$

where $A _ { H }$ denotes whether the head model is run on IoT device. That is, if $A _ { G } ~ = ~ 1$ , the head model is run on IoT device. Otherwise, the head model is run on the edge cloud.

Similarly, $\mathbf { A } _ { \mathbf { T } , \mathbf { k } }$ can be described as

$$
\mathbf { A } _ { \mathbf { T } , \mathbf { k } } = \{ 0 , 1 \}
$$

where $A _ { T , k }$ denotes whether the tail model for $T _ { k }$ is run on the IoT device. That is, if $A _ { T , k } = 1$ , the tail model for $T _ { k }$ is run on the IoT device. Otherwise, the model is run on the edge cloud. Note that the tail models can be run on the IoT device only when the head model is run on the IoT device.

# C. COST FUNCTION

The total cost function $r ( S , A )$ is defined by considering the energy consumption of the IoT device and the average task completion time. Thus, $r ( S , A )$ can be defined as

$$
r \left( S , A \right) = \omega f \left( S , A \right) + \left( 1 - \omega \right) g \left( S , A \right)
$$

where $f ( S , A )$ and $g ( S , A )$ are the cost functions for the energy consumption of the IoT device and task completion time, respectively. In addition, $\omega$ is a weighted factor to decide the importance between energy consumption and task completion time.

The cost function $f ( S , A )$ for the energy consumption can be defined as (9), shown at the bottom of the next page, where $\varepsilon _ { H }$ and $\varepsilon _ { T , k }$ represent the energy consumptions to run head and tail models for $T _ { k }$ , respectively. $\varepsilon _ { I }$ and $\varepsilon _ { D }$ are the energy consumption values to transmit input data and intermediate data, respectively. $N _ { T }$ is the number of tail models. In addition, $\delta [ \cdot ]$ is a delta function returning 1 if the given condition is true; otherwise, it returns zero.

The cost function $g \left( S , A \right)$ for the average task completion time can be represented as

$$
g \left( S , A \right) = \frac { 1 } { N _ { T } } \sum _ { k } g _ { k } \left( S , A \right)
$$

where $g _ { k } \left( S , A \right)$ denotes the completion time of $T _ { k }$

The completion time $g _ { k } \left( S , A \right)$ of $T _ { k }$ consists of the inference latency $L _ { H } ^ { I }$ of the head model of the shared layers, transmission latency $L ^ { T }$ of the intermediate data, and inference latency $L _ { T , k } ^ { I }$ of the tail model of the specific layers for $T _ { k }$ .3 Therefore, the completion time $g _ { k } \left( S , A \right)$ of $T _ { k }$ can be described as

$$
g _ { k } \left( S , A \right) = L _ { H } ^ { I } + L ^ { T } + L _ { T , k } ^ { I }
$$

If the head model is run on an IoT device (i.e., $A _ { H } = 1 _ { . }$ ), the inference latency of the head model is inversely proportional to the average available computing power of the IoT device (i.e., $\overline { { C } } _ { M }$ ) during the head model execution. On the contrary, to conduct the inference of the head model in the edge cloud (i.e., $A _ { H } = 0$ ), the raw input data should be transferred from the IoT device to the edge cloud. In addition, the inference latency of the head model is inversely proportional to the average available computing power of the edge cloud (i.e., $\overline { { C } } _ { E }$ ) during the head model execution. Therefore, $L _ { H } ^ { I }$ can be defined as

$$
L _ { H } ^ { I } = \left\{ \begin{array} { l } { { { \displaystyle \frac { U _ { H } } { \overline { { C } } _ { M } } } , \qquad i f A _ { H } = 1 } } \\ { { { \displaystyle \frac { I } { \overline { { T } } _ { R } } } + \frac { U _ { H } } { \overline { { C } } _ { E } } , ~ i f A _ { H } = 0 } } \end{array} \right.
$$

where $\overline { { T } } _ { R }$ denotes the average transmission rate, which can be represented as

$$
\overline { { T } } _ { R } = W \log _ { 2 } \left( 1 + \frac { P _ { T } \left| \overline { { H } } \right| ^ { 2 } } { \sigma ^ { 2 } } \right)
$$

where $W$ and $P _ { T }$ represent the channel bandwidth and transmission power of the IoT device, respectively. $\overline { H }$ and $\sigma ^ { 2 }$ are the average channel gain during transmission and the noise power, respectively.

If the head model is run on an IoT device (i.e., $A _ { H } = 1 _ { . }$ ) and at least one tail model for $T _ { k }$ is run on the edge cloud (i.e., $\sum _ { k } A _ { T , k } \neq N _ { T } )$ , the intermediate data should be transferred to the edge cloud. Otherwise, the intermediate data do not need to be delivered. Therefore, $L ^ { T }$ can be defined as

$$
L ^ { T } = \left\{ \begin{array} { l } { { \frac { D } { \overline { { { T } } } _ { R } } , ~ i f ~ A _ { H } = 1 ~ a n d ~ \sum _ { k } A _ { T , k } \neq N _ { T } } } \\ { { 0 , ~ o t h e r w i s e . } } \end{array} \right.
$$

When the tail model for $T _ { k }$ is run on IoT device and edge cloud (i.e., $A _ { T , k } = 1$ and $A _ { T , k } = 0 \mathrm { , }$ ), the inference latency of the tail model for $T _ { k }$ is inversely proportional to the average available computing power of IoT device and edge cloud (i.e., $\overline { { C } } _ { M }$ and $\overline { { C } } _ { E }$ ), respectively. In addition, it is assumed that the available computing powers of IoT device and edge cloud are evenly divided between the running models. Therefore, $L _ { T , k } ^ { I }$ can be defined as

$$
L _ { T , k } ^ { I } = \left\{ \begin{array} { l l } { \frac { U _ { T , k } } { \overline { { C } } _ { M } } \sum _ { k ^ { \prime } } \delta \left[ A _ { T , k ^ { \prime } } = 1 \right] , \ i f \ A _ { T , k } = 1 } \\ { \frac { U _ { T , k } } { \overline { { C } } _ { E } } \sum _ { k ^ { \prime } } \delta \left[ A _ { T , k ^ { \prime } } = 0 \right] , \ i f \ A _ { T , k } = 0 . } \end{array} \right.
$$

# V. LEARNING ALGORITHM

When the MTL model has several tail models (i.e., the action space becomes too large), a value-based reinforcement learning algorithm (e.g., deep Q-network) cannot easily obtain a converged optimal solution [37]. To avoid this issue, we exploit a representative policy-based reinforcement learning algorithm (i.e., DDPG) in this paper. DDPG uses actor and critic networks to obtain the optimal policy. Among various reinforcement learning algorithms, DDPG is particularly suitable for our framework because it effectively handles high-dimensional action spaces. Compared to REIN-FORCE, which suffers from high variance, and proximal policy optimization (PPO), which requires intricate tuning to stabilize training in large action spaces, DDPG achieves more stable convergence through deterministic policy gradients and actor-critic structures.

In DDPG, the environment first provides an initial state, and then generates a new state and reward based on the action received from the actor network. Based on this reward, DDPG updates the critic network. In addition, it updates the actor network according to the direction suggested by the critic network.

The detailed procedure for DDPG is shown in Algorithm 1. First, DDPG initializes the experience replay memory $M$ , the main actor and critic networks (i.e., $\mu$ and $Q$ ), and the target actor and critic network (i.e., $\mu ^ { \prime }$ and $Q ^ { \prime }$ ) (see lines 1-3 in Algorithm 1). Then, for each episode, the algorithm observes the initial state $S _ { t }$ (see line 5 in Algorithm 1). After that, in each time slot $t$ , the algorithm generates the action $A _ { t }$ with Gaussian random noise $\mathcal { N }$ using the main actor network, i.e., $A _ { t } ~ = ~ \mu ( S _ { t } , \theta ^ { \mu } ) + \mathcal { N }$ (see line 7 in Algorithm 1). Then, the algorithm executes the action $A _ { t }$ and observes the next state $S _ { t + 1 }$ and cost $r _ { t }$ (see lines 8-9 in Algorithm 1).4 The algorithm then stores the experience $( S _ { t } , A _ { t } , r _ { t } , S _ { t + 1 } )$ in the experience replay memory $M$ (see line 10 in Algorithm 1). Next, the algorithm randomly selects a set of experiences $( S _ { i } , A _ { i } , r _ { i } , S _ { i + 1 } )$ from the memory $M$ (see line 11 in Algorithm 1). Based on these selected experiences, the algorithm sets the target value $y _ { i }$ (see line 12 in Algorithm 1) as

$$
y _ { i } = r _ { i } + \gamma Q ^ { \prime } \left( S _ { i + 1 } , \mu ^ { \prime } \left( S _ { i + 1 } | \theta ^ { \mu ^ { \prime } } \right) | \theta ^ { Q ^ { \prime } } \right) .
$$

Based on the target value, the algorithm updates the main critic network $Q$ (see line 13 in Algorithm 1) by minimizing the loss $L$ , which can be described as

$$
L = \frac { 1 } { N _ { S } } \sum _ { i } \Big ( y _ { i } - Q \left( S _ { i } , A _ { i } | \theta ^ { Q } \right) \Big ) ^ { 2 } .
$$

Subsequently, the actor main network utilizes the sampled policy gradient to update its policy (see line 14 in Algorithm 1). The sampled policy gradient can be estimated as

$$
\nabla _ { \theta } \mu J \approx \frac { 1 } { N _ { S } } \sum _ { i } \nabla _ { A } Q \left( S , A | \theta ^ { Q } \right) \left| _ { S = S _ { i } \mid A = \mu ( S _ { i } ) } \nabla _ { \theta ^ { \mu } } \mu \left( S | \theta ^ { \mu } \right) \right| _ { S _ { i } }
$$

Then, the parameters of the target networks, $\theta ^ { \mu ^ { \prime } }$ and $\theta ^ { Q ^ { \prime } }$ , are updated (see line 15 in Algorithm 1).

4Note that there are several sub-time slots in each time slot $t$ and the states change dynamically at each sub-time slot.

To enhance the adaptability of the learned policy, the D2SCF framework is trained under a wide range of environmental conditions, including varying channel gains and dynamically changing computing resources at both the IoT device and the edge cloud. As a result, the reinforcement learning agent is capable of generalizing well across diverse real-world scenarios without requiring prior knowledge about specific environmental settings.

To further enhance the convergence speed and stability of the reinforcement learning process, several advanced training strategies could be explored within the DDPG framework. Specifically, prioritized experience replay (PER) could be utilized to sample experiences based on their temporal difference (TD) errors, thereby focusing updates on more informative transitions while correcting the sampling bias through importance-sampling weights. Adaptive noise scheduling could also be applied, where the amount of exploration noise is gradually reduced as training progresses to balance exploration and exploitation effectively. Additionally, fine-tuning the target network update parameters (e.g., soft update coefficient) could further stabilize the learning dynamics by smoothing the updates of the target actor and critic networks.

Meanwhile, generalization to unseen data is critical when deploying a learned policy in dynamic and unpredictable environments. To validate this aspect, we conducted performance evaluations under previously unobserved conditions (see Section VI-F). The results demonstrate that the proposed framework achieves a certain level of generalization within the assumed experimental settings. However, to further enhance generalization capability, advanced techniques such as advanced zero-shot learning [38] can be incorporated into future extensions of our framework.

# VI. EVALUATION RESULTS

To show the effectiveness of the proposed framework in terms of the task completion time and energy consumption of IoT devices, we compare D2SCF with the following four schemes:5 1) SPLIT [7] in which the head model is run on the IoT device and the tail models run on the edge cloud; 2) RANDOM where the head and tail models run on the IoT device and/or edge cloud, randomly; 3) EDGE-ONLY where the head and tail models run on the edge cloud; 4) IoT-ONLY where the head and tail models run on the IoT device. Note that, since no prior work has explored split computing tailored for MTL models, we define SPLIT based on conventional single-task split computing [7], and additionally propose three simple yet representative baselines (RANDOM, EDGE-ONLY, IoT-ONLY) for comparative evaluation. To attain reliable evaluation results, we conduct

1: Initialize the experience replay memory $M$   
2: Initialize the main actor and critic networks $\mu$ and $Q$ with weights $\theta ^ { \mu }$ and $\theta ^ { Q }$ , respectively   
3: Initialize the target actor and critic networks $\mu ^ { \prime }$ and $Q ^ { \prime }$ with weights $\bar { \theta } ^ { \mu ^ { \prime } }$ and $\theta ^ { Q ^ { \prime } }$ , respectively   
4: for each training episode do   
5: Observe initial state $S _ { t }$ .   
6: for each step $t = 1 , 2 , \dots , T$ do   
7: Generate the action $A _ { t } = \mu ( S _ { t } , \theta ^ { \mu } ) + \mathcal { N }$   
8: Execute the action $A _ { t }$   
9: Observe the next state $S _ { t + 1 }$ and the cost $r _ { t }$   
10: Store the experience $( S _ { t } , A _ { t } , r _ { t } , S _ { t + 1 } )$ at the experience replay memory $M$   
11: Select a set of experiences $( S _ { i } , A _ { i } , r _ { i } , S _ { i + 1 } )$ from the memory $M$   
12: Set the target value $y _ { i }$ based on (16)   
13: Update the main critic network $Q$ based on the loss function in (17)   
14: Update the main actor network $\mu$ using the sampled policy gradient $\nabla _ { \boldsymbol { \theta } ^ { \mu J } }$ in (18)   
15: For every $K$ steps, update the target networks with $\bar { \theta ^ { \mu ^ { \prime } } } = \theta ^ { \bar { \mu } }$ and ${ \bf \theta } ^ { \dag } = \theta ^ { Q }$   
16: end for   
17: end for

Algorithm 1 Deep Deterministic Policy Gradient (DDPG) Algorithm   
TABLE 2. Required CPU cycles and energy consumption for conducting the head and tail models.   

<table><tr><td rowspan=1 colspan=1>HeadModel</td><td rowspan=1 colspan=8>Tail Models</td></tr><tr><td rowspan=1 colspan=1>UH</td><td rowspan=1 colspan=1>UT,1</td><td rowspan=1 colspan=1>UT.2</td><td rowspan=1 colspan=1>UT.3</td><td rowspan=1 colspan=1>UT.4</td><td rowspan=1 colspan=1>UT,5</td><td rowspan=1 colspan=1>UT.6</td><td rowspan=1 colspan=1>UT.7</td><td rowspan=1 colspan=1>UT.8</td></tr><tr><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>50</td><td rowspan=1 colspan=1>50</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>10</td></tr><tr><td rowspan=1 colspan=1>H</td><td rowspan=1 colspan=1>ET,1</td><td rowspan=1 colspan=1>T.2</td><td rowspan=1 colspan=1>T,3</td><td rowspan=1 colspan=1>T,4</td><td rowspan=1 colspan=1>T,5</td><td rowspan=1 colspan=1>ET.6</td><td rowspan=1 colspan=1>T.7</td><td rowspan=1 colspan=1>ET,8</td></tr><tr><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.5</td><td rowspan=1 colspan=1>0.5</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.1</td></tr></table>

more than 100, 000 times of evaluation episodes with D2SCF and the comparison schemes.

The evaluation settings are as follows. The MTL model consists of one head model and eight tail models. The number of CPU cycles required for conducting the head and tail models, $U _ { H }$ and $U _ { T , k }$ $\ : 1 \leq k \leq 8 \ : )$ , and energy consumption for conducting the head and tail models, $\epsilon _ { H }$ and $\epsilon _ { T , k }$ $1 \ \leq$ $k \ \leq \ 8 )$ , are summarized in Table 2.6 The input data size and the intermediate size are set to $2 0 \ \mathrm { M B }$ and $1 0 \ \mathrm { M B }$ respectively [41], [42]. The input data will be preprocessed immediately before inferring them. The available computing power of the IoT device, $C _ { M }$ , is modeled as a random variable uniformly distributed between 150 and 200 GFLOPS per second, i.e., $C _ { M } ~ \sim ~ \mathcal { U } ( 1 5 0 , 2 0 0 )$ . Similarly, the available computing power of the edge server, $C _ { E }$ , is modeled as a uniform random variable between 300 and 400 GFLOPS per second, i.e., $C _ { E } \mathrm { ~  ~ { ~ \sim ~ } ~ } \mathcal { U } ( 3 0 0 , 4 0 0 )$ . The channel gain $| H | ^ { 2 }$ is assumed to be a Rayleigh distribution and its range is between $- 7 5$ and $- 9 5$ dB [45]. The mean value and the unit of channel gain are set to $- 9 0$ and $1 \ \mathrm { d B }$ , respectively. The unit of channel gain $\epsilon _ { H }$ is 1. The noise power $\sigma ^ { 2 }$ is set at $- 1 1 0$ dB [46], and the transmission power of the IoT device $P _ { T }$ is set to $2 3 \ \mathrm { d B m }$ [43], [44]. The channel bandwidth $W$ is set to ${ 2 0 } \mathrm { M H z }$ [46]. The weighted factor $\omega$ is set to 0.5. Lower bounds and upper bounds of Figures 3 to 6 are set to the minimum and maximum values from the experiments, respectively, and the markers denote the average values.

![](images/c3565d50dd7790af7cfefd04a1daf34be51fa4816cdd6b8e09551edb034c906c.jpg)  
FIGURE 2. Convergence process according to training episodes. (a) Average total cost according to training episodes. (b) Critic loss according to training episodes. (c) Number of models running at IoT device or edge cloud according to training episode.

# A. CONVERGENCE PROCESS

Figures 2(a), (b), and (c) show the average total cost, critic loss, and the numbers of head/tail models running on IoT devices or edge clouds according to the training episodes, respectively. From Figure 2(b), it can be found that the critic loss continuously decreases for up to 120 episodes (i.e., the critic network cannot provide accurate reward values to the actor network), which indicates that our actor network cannot appropriately learn the optimal action before 120 episodes. Thus, before 120 episodes, the average total cost shows cascading fluctuations (see Figure 2(a)). Meanwhile, as shown in Figure 2(c), the number of models running on IoT devices/edge clouds is randomly determined at the initial episodes (i.e., 10 episodes). However, after 120 episodes, the number of models running on IoT devices/edge clouds converges to a specific optimal number. Specifically, in our setting, the optimal number of head models at the IoT device is determined as 1. On the contrary, the optimal numbers of tail models in the IoT device and edge cloud are decided as 3 and 5, respectively.7 After this convergence, the average total cost can be minimized, as shown in Figure 2(a).

# B. EFFECT OF W

Figures 3(a) and (b) show the effect of bandwidth W on the energy consumption and the task completion time, respectively. From Figure 3(a), it can be found that the average energy consumption of all schemes except D2SCF and IoT-ONLY is reduced as W increases. This is because the transmission time (proportional to the energy consumption) decreases with the increase of W . On the other hand, since D2SCF finds the optimal solution by considering both the energy consumption and the task completion time, its energy consumption does not continue to decrease.

As shown in Figure 3(b), D2SCF can achieve the reduced task completion time compared to the other schemes. For example, when the available bandwidth is ${ 2 0 } \mathrm { M H z }$ , D2SCF achieves a task completion time reduction of approximately $50 \%$ compared to SPLIT. This result highlights the importance of jointly considering channel quality and computational capacity in dynamic model distribution decisions. Meanwhile, as W increases, the input and intermediate data can be delivered to the edge cloud with shorter latency. Therefore, from Figure 3(b), it can be found that the average task completion time of all schemes except IoT-ONLY decreases with the increase of $W$ . Note that since IoT-ONLY does not transmit any data (i.e., input and intermediate data) to the edge cloud, its task completion time is not affected by bandwidth.

# C. EFFECT OF ω

Figure 4 shows the effect of the weighted factor $\omega$ on deciding the importance of energy consumption and task completion time. As shown in Figure 4(a), the average energy consumption of D2SCF decreases with increasing $\omega$ . This is because, as $\omega$ increases, D2SCF considers energy consumption more to reduce the average total cost. On the contrary, the other schemes do not consider which metric (i.e., energy consumption or task completion time) is more important than the other metric; thus, their energy consumption is constant. From Figure 4(b), it can be found that the average task completion time of D2SCF gradually increases when $\omega$ is set to a larger value, because a larger $\omega$ indicates that D2SCF focuses more on energy consumption than on the average task completion time.

![](images/847115f1003696a74085c69c3e03bed8fa21f383a77e9ef822081a13d8647544.jpg)  
(b) Task completion time.   
FIGURE 3. Effect of bandwidth.   
(b) Task completion time.   
FIGURE 4. Effect of the weighted factor.

From Figure $4 ( \mathsf { b } )$ , it can be found that D2SCF secures the maximum task completion time as the lowest when $\omega$ is set from 0.1 to 0.8. Otherwise, when $\omega$ is set to 0.9 or 1.0, it can be found that the average energy consumption of D2SCF is the lowest and there is no gap between the minimum and maximum energy consumption (see Figure 4(a)). Therefore, D2SCF can provide the lowest total cost regardless of $\omega$ .

# D. EFFECT OF D

Figure 5 demonstrates the effect of the intermediate data size $D$ on the average task completion time. In this result, the weighted factor $\omega$ is set to 0.1. A larger intermediate data size indicates a longer transmission latency for the intermediate data. Therefore, as shown in Figure 5, the average task completion time of the schemes transmitting intermediate data (i.e., D2SCF, SPLIT, and RANDOM) increases as $D$ increases. However, D2SCF adaptively changes its policy by considering an intermediate data size. Specifically, D2SCF attempts not to transmit intermediate data when $D$ is large. Thus, its increasing ratio is the smallest among the schemes that transmit intermediate data (i.e., D2SCF, SPLIT, and

![](images/cc1a2fdb510207b45f9572df50be2e10cb9664b4e4dcca9292801efdaface85f.jpg)  
FIGURE 5. Effect of the intermediate data size on the average task completion time.

![](images/b78b37db4669ae51773303f74c324b42410dfe9d035da7958acefed81c4d7afd.jpg)  
FIGURE 6. Effect of the number of tail models on the average total cost.

RANDOM). Also, from the error bar, it can be found that D2SCF has the shortest maximum task completion time compared to the other schemes. Meanwhile, since EDGE-ONLY and IoT-ONLY do not transmit the intermediate data, their average task completion times are constant regardless of the intermediate data size.

# E. EFFECT OF $N _ { T }$

Figure 6 shows the effect of the number of tail models $N _ { T }$ on the average total cost. We exploit the four types of tail models (i.e., $U _ { T , 2 } , U _ { T , 3 } , U _ { T , 5 }$ , and $U _ { T , 7 }$ ) in this result. Additionally, the number of tail models for each type is set to the same number. For example, when $N _ { T }$ is set to 12, the number of tail models for each type is set to 3. As shown in Figure 6, as the number of tail models increases, the average total cost of all schemes increases. This is because when more tail models are given, the total number of required CPU cycles and energy consumption increases.

Meanwhile, Figure 6 shows that the inclination of IoT-ONLY is significantly higher than those of other schemes. This is because IoT-ONLY has lower computing power than the edge cloud, but IoT-ONLY allocates that all the head and tail models run on IoT-ONLY. Consequently, the task completion time (which is one of the components of the total cost) increases significantly. In contrast, the proposed D2SCF framework dynamically adjusts the distribution of the head and tail models based on the available computing resources and channel conditions. As a result, D2SCF effectively mitigates the rapid cost increase observed in IoT-ONLY, maintaining a significantly lower total cost even as the number of task-specific branches increases. Specifically, when the number of tail models (i.e., $N _ { T }$ ) is 20, D2SCF achieves a total cost that is less than one-third of that of the IoT-ONLY scheme, as shown in Figure 6. This result demonstrates that D2SCF achieves superior efficiency in handling increased model complexity compared to static allocation strategies.

TABLE 3. Comparison of total cost between the fixed-trained model and the retrained model across varying levels of $\pmb { \alpha }$ .   

<table><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>0.2</td><td rowspan=1 colspan=1>0.3</td><td rowspan=1 colspan=1>0.4</td><td rowspan=1 colspan=1>0.5</td><td rowspan=1 colspan=1>0.6</td><td rowspan=1 colspan=1>0.7</td></tr><tr><td rowspan=1 colspan=1>Env-fixed</td><td rowspan=1 colspan=1>0.87</td><td rowspan=1 colspan=1>1.33</td><td rowspan=1 colspan=1>1.78</td><td rowspan=1 colspan=1>2.23</td><td rowspan=1 colspan=1>2.69</td><td rowspan=1 colspan=1>3.14</td><td rowspan=1 colspan=1>3.59</td></tr><tr><td rowspan=1 colspan=1>Env-aware</td><td rowspan=1 colspan=1>0.79</td><td rowspan=1 colspan=1>1.31</td><td rowspan=1 colspan=1>1.82</td><td rowspan=1 colspan=1>2.12</td><td rowspan=1 colspan=1>2.65</td><td rowspan=1 colspan=1>3.10</td><td rowspan=1 colspan=1>3.54</td></tr><tr><td rowspan=1 colspan=1>a</td><td rowspan=1 colspan=1>0.8</td><td rowspan=1 colspan=1>0.9</td><td rowspan=1 colspan=1>1.0</td><td rowspan=1 colspan=1>2.0</td><td rowspan=1 colspan=1>3.0</td><td rowspan=1 colspan=1>4.0</td><td rowspan=1 colspan=1>5.0</td></tr><tr><td rowspan=1 colspan=1>Env-fixed</td><td rowspan=1 colspan=1>4.04</td><td rowspan=1 colspan=1>4.50</td><td rowspan=1 colspan=1>4.95</td><td rowspan=1 colspan=1>9.96</td><td rowspan=1 colspan=1>14.69</td><td rowspan=1 colspan=1>19.43</td><td rowspan=1 colspan=1>24.16</td></tr><tr><td rowspan=1 colspan=1>Env-aware</td><td rowspan=1 colspan=1>3.95</td><td rowspan=1 colspan=1>4.68</td><td rowspan=1 colspan=1>4.95</td><td rowspan=1 colspan=1>9.89</td><td rowspan=1 colspan=1>14.0</td><td rowspan=1 colspan=1>18.54</td><td rowspan=1 colspan=1>22.81</td></tr></table>

RANDOM keeps the lowest minimum total cost and the second lowest average total cost regardless of the number of tail models. However, due to its randomness, the maximum total cost of RANDOM is significantly higher than those of other schemes, except IoT-ONLY. On the other hand, D2SCF has the lowest average total cost and the smallest gap between the maximum and minimum costs. Furthermore, the maximum total cost of D2SCF is smaller than those of other schemes. In conclusion, D2SCF can provide stable performance under the different numbers of tail models.

Beyond the evaluation results, a deeper comparative analysis among the evaluated schemes provides further insights into their relative performance characteristics. Specifically, SPLIT always executes the head model at the IoT device and all tail models at the edge cloud without adapting to dynamic changes in computing resources or channel conditions. This static decision leads to suboptimal performance under fluctuating environments. RANDOM selects execution locations randomly without considering system states, resulting in highly unstable performance with large variances in task completion time and energy consumption. EDGE-ONLY offloads all computation to the edge cloud, causing excessive transmission delays particularly when channel conditions are poor. IoT-ONLY processes all computations entirely at the IoT device, which severely increases inference latency and energy consumption when the IoT device’s computing power is limited.

In contrast, D2SCF dynamically adjusts the distribution of the head and tail models by jointly considering the channel quality and available computing resources at both the IoT device and the edge cloud. Thus, D2SCF achieves more robust and optimized performance across various dynamic operating conditions, as confirmed by both the numerical results and the above structural analysis.

# F. GENERALIZATION CAPABILITY

To assess the generalization capability of the proposed framework in dynamic and heterogeneous environments, we introduce a parameter $\alpha$ , which scales the resource requirements of the tail models. Specifically, $\alpha$ proportionally adjusts the required CPU cycles $U _ { T , k }$ and energy consumption $\epsilon _ { T , k }$ for each tail model $T _ { k }$ . The default setting is $\alpha =$ 1.0, and other values simulate environments with lighter or heavier task demands. Based on this setup, we compare two training strategies: the fixed-trained model and the retrained model. These approaches differ in whether the model is adapted to each test environment. The fixed-trained model is trained only once under the default setting $( \alpha ~ = ~ 1 . 0 )$ and then tested across different environments without retraining. In contrast, the retrained model is retrained specifically for each test environment using the corresponding $\alpha$ value.

The results are summarized in Table 3, which shows the total cost achieved by both training strategies across a wide range of $\alpha$ values. Although the retrained Model generally achieves slightly better performance, the fixed-trained model demonstrates comparable results, with only a $2 . 3 3 \%$ increase in average total cost. This result confirms that our framework maintains strong generalization capability even in environments that differ significantly from the training setting. Interestingly, we observe that the fixed-trained model outperforms the retrained model in certain environments. This can be attributed to several factors. First, retraining in each environment may lead to overfitting, especially when the environment is simple or training data is limited. Moreover, optimization instability during retraining and misalignment between model complexity and task simplicity may also result in suboptimal performance in the retrained model. These observations further support the practicality of deploying a single well-trained model across multiple environments.

# VII. CONCLUSION

In this paper, we proposed D2SCF, which is a framework that splits the MTL model into the head model of the shared layers and tail models of the task specific layers (i.e., individual output branches) and determines on whether the head and tail models run at the IoT device or the edge cloud by considering the dynamicity of the available computation power of the IoT device and edge server and channel gain. Based on a policy-based reinforcement learning algorithm, D2SCF finds the optimal policy minimizing energy consumption and average task completion time. Our evaluation results demonstrated that D2SCF has the lowest average total cost among the comparison schemes. Moreover, its average total cost is one-third that of IoT-ONLY. It can also be found that D2SCF achieved the lowest average task completion time regardless of the intermediate data size. As a future work, we plan to extend the D2SCF framework to more heterogeneous multi-task learning models with diverse task characteristics, including variations in model structure, task complexity, and inter-task dependencies. In particular, we aim to incorporate real-world multi-task datasets such as NYUv2 or Cityscapes to investigate how semantic structures in input data affect intermediate feature representations and system-level optimization. Additionally, applying multi-agent reinforcement learning to enable collaborative split computing among multiple IoT devices will be investigated. Furthermore, federated split computing approaches could be explored to enhance data privacy and resilience in decentralized environments.

# REFERENCES

[1] V. Sze, Y.-H. Chen, T.-J. Yang, and J. S. Emer, ‘‘Efficient processing of deep neural networks: A tutorial and survey,’’ Proc. IEEE, vol. 105, no. 12, pp. 2295–2329, Dec. 2017.   
[2] Y. Zhang and Q. Yang, ‘‘A survey on multi-task learning,’’ IEEE Trans. Knowl. Data Eng., vol. 34, no. 12, pp. 5586–5609, Dec. 2022.   
[3] S. Ruder, ‘‘An overview of multi-task learning in deep neural networks,’’ 2017, arXiv:1706.05098.   
[4] H. Ko, B. Kim, Y. Kim, and S. Pack, ‘‘Two-phase split computing framework in edge–cloud continuum,’’ IEEE Internet Things J., vol. 11, no. 12, pp. 21741–21749, Jun. 2024.   
[5] L. Zeng, X. Chen, Z. Zhou, L. Yang, and J. Zhang, ‘‘CoEdge: Cooperative DNN inference with adaptive workload partitioning over heterogeneous edge devices,’’ IEEE/ACM Trans. Netw., vol. 29, no. 2, pp. 595–608, Apr. 2021.   
[6] X. Sun, R. Panda, R. Feris, and K. Saenko, ‘‘AdaShare: Learning what to share for efficient deep multi-task learning,’’ in Proc. NeurIPS, Jan. 2020, pp. 1–12.   
[7] Y. Kang, ‘‘Neurosurgeon: Collaborative intelligence between the cloud and mobile edge,’’ ACM SIGARCH Comput. Archit. News, vol. 45, no. 1, pp. 615–629, Apr. 2017.   
[8] M. Krouka, A. Elgabli, C. B. Issaid, and M. Bennis, ‘‘Energy-efficient model compression and splitting for collaborative inference over timevarying channels,’’ 2021, arXiv:2106.00995.   
[9] J. Yan, S. Bi, and Y.-J. A. Zhang, ‘‘Optimal model placement and online model splitting for device-edge co-inference,’’ 2021, arXiv:2105.13618.   
[10] A. E. Eshratifar, M. S. Abrishami, and M. Pedram, ‘‘JointDNN: An efficient training and inference engine for intelligent mobile cloud computing services,’’ IEEE Trans. Mobile Comput., vol. 20, no. 2, pp. 565–576, Feb. 2021.   
[11] W. He, S. Guo, S. Guo, X. Qiu, and F. Qi, ‘‘Joint DNN partition deployment and resource allocation for delay-sensitive deep learning inference in IoT,’’ IEEE Internet Things J., vol. 7, no. 10, pp. 9241–9254, Oct. 2020.   
[12] X. Tang, X. Chen, L. Zeng, S. Yu, and L. Chen, ‘‘Joint multiuser DNN partitioning and computational resource allocation for collaborative edge intelligence,’’ IEEE Internet Things J., vol. 8, no. 12, pp. 9511–9522, Jun. 2021.   
[13] S. Wang and X. Zhang, ‘‘NeuroMessenger: Towards error tolerant distributed machine learning over edge networks,’’ in Proc. IEEE Conf. Comput. Commun., May 2022, pp. 2058–2067.   
[14] S. Wang, X. Zhang, H. Uchiyama, and H. Matsuda, ‘‘HiveMind: Towards cellular native machine learning model splitting,’’ IEEE J. Sel. Areas Commun., vol. 40, no. 2, pp. 626–640, Feb. 2022.   
[15] J. Karjee, K. Anand, V. N. Bhargav, P. S. Naik, R. B. V. Dabbiru, and N. Srinidhi, ‘‘Split computing: Dynamic partitioning and reliable communications in IoT-edge for 6G vision,’’ in Proc. 8th Int. Conf. Future Internet Things Cloud (FiCloud), Aug. 2021, pp. 233–240.   
[16] S. Tuli, G. Casale, and N. R. Jennings, ‘‘SplitPlace: AI augmented splitting and placement of large-scale neural networks in mobile edge environments,’’ IEEE Trans. Mobile Comput., vol. 22, no. 9, pp. 5539–5554, Sep. 2023.   
[17] J. Lee, H. Lee, and W. Choi, ‘‘Wireless channel adaptive DNN split inference for resource-constrained edge devices,’’ IEEE Commun. Lett., vol. 27, no. 6, pp. 1520–1524, Jun. 2023.   
[18] G. Liu, F. Dai, X. Xu, X. Fu, W. Dou, N. Kumar, and M. Bilal, ‘‘An adaptive DNN inference acceleration framework with end–edge– cloud collaborative computing,’’ Future Gener. Comput. Syst., vol. 140, pp. 422–435, Mar. 2023.   
[19] Y. Matsubara, R. Yang, M. Levorato, and S. Mandt, ‘‘SC2 benchmark: Supervised compression for split computing,’’ 2022, arXiv:2203.08875.   
[20] Y. Matsubara, D. Callegaro, S. Baidya, M. Levorato, and S. Singh, ‘‘Head network distillation: Splitting distilled deep neural networks for resource-constrained edge computing systems,’’ IEEE Access, vol. 8, pp. 212177–212193, 2020.   
[21] J. C. Lee, Y. Kim, S. Moon, and J. H. Ko, ‘‘A splittable DNN-based object detector for edge-cloud collaborative real-time video inference,’’ in Proc. 17th IEEE Int. Conf. Adv. Video Signal Based Surveill. (AVSS), Nov. 2021, pp. 1–8.   
[22] H. Choi, R. A. Cohen, and I. V. Bajic, ‘‘Back-and-forth prediction for deep tensor compression,’’ in Proc. IEEE Int. Conf. Acoust., Speech Signal Process. (ICASSP), May 2020, pp. 4467–4471.   
[23] A. E. Eshratifar, A. Esmaili, and M. Pedram, ‘‘BottleNet: A deep learning architecture for intelligent mobile cloud computing services,’’ in Proc. IEEE/ACM Int. Symp. Low Power Electron. Design (ISLPED), Jul. 2019, pp. 1–6.   
[24] J. Shao and J. Zhang, ‘‘BottleNe $^ { + + }$ : An end-to-end approach for feature compression in device-edge co-inference systems,’’ in Proc. IEEE Int. Conf. Commun. Workshops (ICC Workshops), Jun. 2020, pp. 1–6.   
[25] D. Hu and B. Krishnamachari, ‘‘Fast and accurate streaming CNN inference via communication compression on the edge,’’ in Proc. IEEE/ACM 5th Int. Conf. Internet-Things Design Implement. (IoTDI), Apr. 2020, pp. 157–163.   
[26] E. Li, Z. Zhou, and X. Chen, ‘‘Edge intelligence: On-demand deep learning model co-inference with device-edge synergy,’’ in Proc. Workshop Mobile Edge Commun., Aug. 2018, pp. 31–36.   
[27] S. Laskaridis, S. I. Venieris, M. Almeida, I. Leontiadis, and N. D. Lane, ‘‘SPINN: Synergistic progressive inference of neural networks over device and cloud,’’ in Proc. 26th Annu. Int. Conf. Mobile Comput. Netw., Sep. 2020, pp. 1–15.   
[28] B. Zeinali, D. Zhuang, and J. M. Chang, ‘‘ESAI: Efficient split artificial intelligence via early exiting using neural architecture search,’’ 2021, arXiv:2106.12549.   
[29] Z. Liu, Q. Lan, and K. Huang, ‘‘Resource allocation for multiuser edge inference with batching and early exiting (extended version),’’ 2022, arXiv:2204.05223.   
[30] L. Zeng, E. Li, Z. Zhou, and X. Chen, ‘‘Boomerang: On-demand cooperative deep neural network inference for edge intelligence on the industrial Internet of Things,’’ IEEE Netw., vol. 33, no. 5, pp. 96–103, Sep. 2019.   
[31] X. Lin, Y. Rivenson, N. T. Yardimci, M. Veli, Y. Luo, M. Jarrahi, and A. Ozcan, ‘‘All-optical machine learning using diffractive deep neural networks,’’ Science, vol. 361, no. 6406, pp. 1004–1008, Sep. 2018.   
[32] J. Zhao, ‘‘A guidance to intelligent metamaterials and metamaterials intelligence,’’ Nature Commun., vol. 16, no. 1, p. 1154, Jan. 2025.   
[33] S.-C. Hsia, S.-H. Wang, and C.-Y. Chang, ‘‘Convolution neural network with low operation FLOPS and high accuracy for image recognition,’’ J. Real-Time Image Process., vol. 18, no. 4, pp. 1309–1319, Jun. 2021.   
[34] H. Wu, Y. Sun, and K. Wolter, ‘‘Energy-efficient decision making for mobile cloud offloading,’’ IEEE Trans. Cloud Comput., vol. 8, no. 2, pp. 570–584, Apr. 2020.   
[35] T. Zhou, D. Qin, X. Nie, X. Li, and C. Li, ‘‘Energy-efficient computation offloading and resource management in ultradense heterogeneous networks,’’ IEEE Trans. Veh. Technol., vol. 70, no. 12, pp. 13101–13114, Dec. 2021.   
[36] Study on Traffic Characteristics and Performance Requirements for AI/ML Model Transfer (Release 18), document TR 22.874, 3GPP, Dec. 2021.   
[37] H. Zhou, Z. Zhang, Y. Wu, M. Dong, and V. C. M. Leung, ‘‘Energy efficient joint computation offloading and service caching for mobile edge computing: A deep reinforcement learning approach,’’ IEEE Trans. Green Commun. Netw., vol. 7, no. 2, pp. 950–961, Jun. 2023.   
[38] M. Asif, S. Naz, F. Ali, A. Alabrah, A. Salam, F. Amin, and F. Ullah, ‘‘Advanced zero-shot learning (AZSL) framework for secure model generalization in federated learning,’’ IEEE Access, vol. 12, pp. 184393–184407, 2024.   
[39] Keras-Flops. Accessed: Jun. 14, 2025. [Online]. Available: https://pypi.org/project/keras-flops/   
[40] Y. Sun, N. B. Agostini, S. Dong, and D. Kaeli, ‘‘Summarizing CPU and GPU design trends with product data,’’ 2019, arXiv:1911.11313.   
[41] S. S. Ogden, X. Kong, and T. Guo, ‘‘PieSlicer: Dynamically improving response time for cloud-based CNN inference,’’ in Proc. ACM/SPEC Int. Conf. Perform. Eng., Apr. 2021, pp. 249–256.   
[42] Y. Matsubara, S. Baidya, D. Callegaro, M. Levorato, and S. Singh, ‘‘Distilled split deep neural networks for edge-assisted real-time systems,’’ in Proc. Workshop Hot Topics Video Anal. Intell. Edges, Oct. 2019, pp. 21–26.   
[43] X. Chen, Z. Liu, Y. Chen, and Z. Li, ‘‘Mobile edge computing based task offloading and resource allocation in 5G ultra-dense networks,’’ IEEE Access, vol. 7, pp. 184172–184182, 2019.   
[44] J. Zhou, D. Tian, Z. Sheng, X. Duan, and X. Shen, ‘‘Distributed task offloading optimization with queueing dynamics in multiagent mobileedge computing networks,’’ IEEE Internet Things J., vol. 8, no. 15, pp. 12311–12328, Aug. 2021.   
[45] X. He, R. Jin, and H. Dai, ‘‘Peace: Privacy-preserving and cost-efficient task offloading for mobile-edge computing,’’ IEEE Trans. Wireless Commun., vol. 19, no. 3, pp. 1814–1824, Mar. 2020.   
[46] B. Gu, Z. Zhou, S. Mumtaz, V. Frascolla, and A. K. Bashir, ‘‘Contextaware task offloading for multi-access edge computing: Matching with externalities,’’ in Proc. IEEE Global Commun. Conf. (GLOBECOM), Dec. 2018, pp. 1–6.

HANEUL KO (Senior Member, IEEE) received the B.S. and Ph.D. degrees from the School of Electrical Engineering, Korea University, Seoul, South Korea, in 2011 and 2016, respectively. From 2017 to 2018, he was a Postdoctoral Fellow with The University of British Columbia, Vancouver, BC, Canada. From 2019 to 2022, he was an Assistant Professor with the Department of Computer and Information Science, Korea University, Sejong, South Korea. He is currently an

![](images/e57484fb25abaa4bdf1d6b57222954bf5ff637ae431a9d58cbab0f3138c9f18e.jpg)

Assistant Professor with the Department of Electronic Engineering, Kyung Hee University, Yongin, South Korea. His research interests include 5G/6G networks, network automation, mobile cloud computing, SDN/NFV, and future internet. He was a recipient of the Ministry of Education Award, in 2019, the IEEE ComSoc APB Outstanding Young Researcher Award, in 2022, and the Korean Institute of Communications and Information Sciences (KICS) Haedong Young Engineer Award, in 2023. He is an Editor of IEEE TRANSACTIONS ON MACHINE LEARNING IN COMMUNICATIONS AND NETWORKING.

![](images/470131b599dfb92affb70c63eab95dee99a17996f255c2f136720c4de762c204.jpg)

SANGWON SEO (Graduate Student Member, IEEE) received the B.S. degree from the School of Computer Engineering, Chungbuk National University, Cheongju, South Korea, in 2020, and the M.S. degree from the School of Electrical Engineering, Korea University, Seoul, South Korea, in 2022. He is currently pursuing the Ph.D. degree with the Division of Information Science and Engineering, School of Electrical Engineering and Computer Science, KTH Royal Institute of

Technology, Stockholm, Sweden. His research interests include 5G/6G networks, latency prediction, the Internet of Things, and federated learning.

SANGHEON PACK (Senior Member, IEEE) received the B.S. and Ph.D. degrees in computer engineering from Seoul National University, Seoul, South Korea, in 2000 and 2005, respectively. In 2007, he joined Korea University, Seoul, as a Faculty Member, where he is currently a Professor with the School of Electrical Engineering. His research interests include softwarized networking (SDN/NFV), 5G/6G mobile core networks, mobile edge computing/programmable data plane, and vehicular networking. He was a recipient of the IEEE/Institute of Electronics and Information Engineers (IEIE) Joint Award for IT Young Engineers Award, in 2017, the Korean Institute of Information Scientists and Engineers (KIISE) Young Information Scientist Award, in 2017, the Korean Institute of Communications and Information Sciences (KICS) Haedong Young Scholar Award, in 2013, and the IEEE ComSoc APB Outstanding Young Researcher Award, in 2009. He is an Editor of IEEE INTERNET OF THINGS JOURNAL, Journal of Communications Networks (JCN), and IEEE TRANSACTIONS ON CONSUMER ELECTRONICS.

![](images/eed701caa39830e19f8559cdd084e8cce19154ed136ca3d73e9a57e7064edc95.jpg)
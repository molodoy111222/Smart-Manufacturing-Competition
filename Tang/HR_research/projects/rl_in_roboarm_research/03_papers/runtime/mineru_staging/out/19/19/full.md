# A Federated Learning Client Selection Method via Multi-Task Deep Reinforcement Learning

Le Hou   
School of Electronics and Information   
Northwestern Polytechnical University Xi’an, China houle@mail.nwpu.edu.cn Laisen Nie   
School of Electronics and Information   
Northwestern Polytechnical University Xi’an, China nielaisen@nwpu.edu.cn Xinyang Deng\*   
School of Electronics and Information   
Northwestern Polytechnical University Xi’an, China xinyang.deng@nwpu.edu.cn

Abstract—Federated Learning (FL) is a privacy-preserving paradigm for training machine learning (ML) models, crucial for data privacy and security protection. It has garnered significant attention from both industry and academia. Typically, clients are selected randomly for training and model aggregation in FL scenarios. However, heterogeneity in data distribution and hardware among devices leads to problems such as slow model convergence, low accuracy, and high computational overhead. To address the issues of statistical heterogeneity and system heterogeneity in FL, this paper proposes an intelligent client selection framework via multi-task deep reinforcement learning (DRL). Additionally, two reward functions are introduced to alleviate the heterogeneity problem by maximizing model performance and minimizing system latency. Experimental results on MNIST and CIFAR-10 datasets demonstrate the effectiveness of the proposed method.

Index Terms—federated learning, statistical heterogeneity, system heterogeneity, multi-task deep reinforcement learning, client selection.

# I. INTRODUCTION

The advancement of artificial i ntelligence h as m ade i t particularly important to pursue efficient m achine l earning and ensure data privacy. Federated Learning (FL) has emerged as a pivotal paradigm in the field of distributed machine learning, offering a unique approach to building collaborative models while preserving the privacy of individual data sources. Unlike traditional methods reliant on centralized data collection, FL empowers individual devices (e.g., smartphones, IoT [1]) known as edge devices to train models locally with their data. These locally trained models are aggregated to form a global model, avoiding the transmission of raw data to a central server. FL aims to leverage diverse data from edge devices and address concerns about data privacy and security by keeping data localized. It finds a pplications i n h ealthcare [2], facilitating privacy-preserving predictive modeling with patient data, and in smart homes [3], enabling personalized, contextaware services through sensor data integration.

In the FL process, most works [4–6] mainly focused on optimizing the model aggregation to improve the model performance. However, the effectiveness of FL also relies on the selection of appropriate clients for training, which is crucial to the overall performance and efficiency o f t he m odel. N ot all clients contribute equally: some have more relevant data, better computational resources, or more stable network connections. Effective client selection helps optimize the utilization of available resources, improve the convergence speed of the model, and enhance the quality of the trained model.

Despite its advantages, FL faces significant challenges due to statistical and system heterogeneity [7–9]. Statistical heterogeneity arises from the non-IID nature of client data, complicating the training process and impacting the generalization capability of the global model. On the other hand, system heterogeneity describes the differences in hardware capabilities, computational power and network bandwidth across various edge devices, leading to imbalances in training contributions and overall inefficiencies. Addressing these challenges is critical for the successful deployment and scalability of FL systems.

Fu et al. [10] proposed to consider factors such as data distribution characteristics and the computational capabilities of devices when selecting clients, which is very helpful in handling heterogeneity problems. However, most studies tend to address either statistical heterogeneity or system heterogeneity individually, with few efforts focusing on mitigating both issues simultaneously. Chang et al. [11] proposed the GraphCS framework to balance model accuracy and overall training progress, but their consideration of statistical heterogeneity is not comprehensive.

In recent works, reinforcement learning (RL) has played a crucial role in client selection for FL. Wang et al. [12] proposed a client selection strategy based on DDQN to consider statistical heterogeneity. Rjoub et al. [13] explored the application of RL to tackle the challenges of system heterogeneity in client selection. Although Maslamani et al. [14] proposed using a multi-agent algorithm to measure the reliability of FL clients, they focused on improving the performance and security of the model.

In this paper, a novel and effective method is proposed for client selection based on multi-task DRL. Firstly, this method separately addresses both types of heterogeneity by utilizing clients’ statistical and system characteristics to define two optimization tasks. Then a multi-task DRL framework is established to address the challenges of statistical and system heterogeneity by training an agent to select clients intelligently.

![](images/7cd1b1fefabfdd9e27ebcc69f6af89c5c317373b12be4b84adc5dbb640c7df6f.jpg)  
Fig. 1. The FL client selection framework of the method proposed in this paper.

Our contributions are as follows:

• Two reward functions are defined for RL. A utilitybased contribution function evaluates client performance by considering the similarity between local and global models. Additionally, a system latency-based function measures client characteristics based on computational and communication capabilities. These functions balance heterogeneity by maximizing model performance and minimizing system latency.   
• A Dueling DQN [15] algorithm based on multi-task learning and multi-action selection is designed to select clients intelligently.   
Experimental results demonstrate that the method effectively addresses statistical and system heterogeneity challenges.

The remainder of this paper is organized as follows: Section II introduces the proposed multi-task DRL framework in detail, including the optimization process based on Dueling-DQN, the RL formulation process, and the formulation of the reward function. Section III introduces the experimental setup and results. Finally, Section IV concludes and proposes directions for future research.

# II. METHODOLOGY

In this section, we first propose the multi-task DRL framework, and then introduce the details of multi-task DRL.

# A. Multi-Task DRL Framework Design

1) Reinforcement Learning Formulation: The FL client agent selection based on RL is modeled as a Markov Decision Process (MDP), which includes the state space $S$ , action space

$A$ , reward function $R$ , state transition probabilities $T$ , discount factor $\gamma$ . The formulation is defined as follows:

$$
M = < S , A , R , T , \gamma >
$$

2) Overall Framework: Statistical heterogeneity and system heterogeneity are considered as two tasks that the RL agent aims to optimize, making the selection of clients with high model performance and low system latency crucial for FL training and model aggregation. Fig. 1 shows the FL client selection process based on the multi-task DRL system framework. Additionally, by introducing multi-task learning into the client selection process based on Dueling DQN [15], establishing two distinct tasks: maximizing model performance and minimizing system latency. The agent achieves intelligent client selection through the joint Q-values of the two task networks. Fig. 2 shows the network of the multi-task Dueling DQN.

The network employs the Dueling-DQN algorithm to decompose the Q function into two parts: the state value $V ( s )$ and the action advantage function $A ( s , a )$ . $V ( s )$ reflects an estimate of the current state’s value, while $A ( s , a )$ describes the advantage of taking action $a$ in state $s$ relative to the average value of actions. This method narrows the range of Q-values, mitigates the overestimation of Q-values, and thus ensures the algorithm’s stability. The function is represented as follows:

$$
Q ( s , a ; \theta , \alpha , \beta ) = V ( s ; \theta , \beta ) + A ( s , a ; \theta , \alpha )
$$

where $\theta , \alpha , \beta$ are network parameters respectively. In addition, our DRL agent employs the $\epsilon$ -greedy strategy for explorationexploitation while using an experience replay to break the correlation between training data. and the RL problem can fundamentally be viewed as an optimization task, with the core objective being to minimize the gap between the target and the current approximations. This process is typically achieved by minimizing the MSE loss, which is defined as follows:

$$
L \left( \pmb \theta _ { t } \right) = \mathbb { E } \left[ \left( Y _ { i } - Q _ { a c t o r } ( s , a ; \theta ) \right) ^ { 2 } \right]
$$

where target value $Y _ { i }$ is defined as follows:

$$
Y _ { i } = r + \gamma Q _ { t a r g e t } ( s ^ { \prime } , \operatorname { a r g m a x } Q _ { a c t o r } ( s ^ { \prime } , a ; \theta _ { i } ) ; \theta _ { i } ^ { - } )
$$

where $r$ represents the client’s reward function, $\theta$ and $\theta ^ { \prime }$ represent the parameters of the main network and the target network, respectively. In our work, the RL loss $L _ { t o t a l }$ is composed of two parts, expressed as follows:

$$
{ \cal L } _ { t o t a l } = \lambda { \cal L } _ { p } + ( 1 - \lambda ) { \cal L } _ { s }
$$

where $L _ { p } , \ L _ { s }$ represent the model performance latency and system latency loss respectively. $\lambda$ is a hyperparameter used to balance the two tasks.

![](images/3b2ca5849f3f226efaabe8270b5718e3f335f4e25bfd2a049b0afbae844b2a09.jpg)  
Fig. 2. The network structure of the multi-task DQN.

# B. State Space

The design of the state space considers the information from $N$ clients at each training round $t$ as $s _ { t }$ , defined as follows:

$$
s _ { t } : \{ 1 , 2 , . . . , N \} \to S
$$

where $S$ represents the set of $s _ { t } ^ { k }$ , which is the state of client $k$ . The $s _ { t } ^ { k }$ is represented as

$$
\mathbf { s } _ { t } ^ { k } = ( w _ { t } ^ { k } , d _ { t } ^ { k } , f _ { t } ^ { k } , c _ { k } , B _ { t } ^ { k } )
$$

where $w _ { t } ^ { k } , D _ { t } ^ { k } , f _ { t } ^ { k } , c _ { k } , B _ { t } ^ { k }$ represent the model weights, data size, CPU frequency, number of processor cores, and the communication bandwidth of client $\mathrm { k }$ , respectively. The model weights $w$ are reduced in dimensionality using PCA.

# C. Action Space

In DRL, if an action $a _ { t }$ leads to the maximum expected return from the subsequent sequence starting from state $s _ { t }$ , it is referred to as the optimal action. Conversely, suboptimal actions, though not the best, can still yield significant returns. Their expected returns are lower than that of the optimal action but higher than or equal to those of all other non-optimal actions. Traditional RL strategies typically involve selecting a single action from the action space. However, in the client selection process for FL, it is common to choose $M$ clients from $N$ clients, necessitating a modification of the action space. Our method adapt this by considering the top- $M$ Qvalues as the actions for client selection, forming the optimal set of client actions.

The design of the action space is considered the combination of strategies for selecting from $N$ clients. The action space is represented as

$$
a _ { t } : \{ 1 , 2 , . . . , N \}  \mathcal { A }
$$

where $A$ represents the set of $a _ { t } ^ { k }$ , and $a _ { t } ^ { k } = \{ 0 , 1 \}$ represents the possible action state of client $k$ . $a _ { t } ^ { k } = 0$ means the client is not selected at this training round t, whereas $a _ { t } ^ { k } \ = \ 1$ means the client is selected. Our action consists of the clients corresponding to the top- $M$ ranked joint Q-values from the two tasks.

# D. Reward Function

The design of the reward function assigns multi-task reward functions to the $M$ clients selected during training round t as $r _ { t }$ , defined as follows:

$$
r _ { t } = ( r _ { t , p } , r _ { t , s } ) : \{ 1 , 2 , . . . , M \}  \mathcal { R }
$$

where $R$ represents the set of $r _ { t } ^ { k }$ , and $r _ { t } ^ { k }$ received by client $k$ is composed of two parts, $\boldsymbol { r } _ { t , p }$ and $\boldsymbol { r } _ { t , s }$ , representing the performance reward and latency reward of client $k$ , respectively. The specific expressions are as follows:

$$
\begin{array} { r l } & { r _ { t , p } ^ { k } = H _ { t } ^ { k } , } \\ & { r _ { t , s } ^ { k } = - N o r m ( T _ { t , k } ) } \end{array}
$$

where $H _ { t } ^ { k }$ and $T _ { t , k }$ represent the optimization problems for statistical heterogeneity and system heterogeneity respectively, as described in detail in II-D1 and II-D2. Additionally, to standardize the range of the reward function, the $r _ { t , s } ^ { k }$ is normalized to the range $( 0 , 1 )$ .

1) Statistical Heterogeneity: Different clients have varying feature distributions, leading to discrepancies in model training effects. A common method quantifies each client’s potential contribution to the global model using a Utility function.

a) Utility function: In each training round, the utility function measures the similarity between the client’s local models and the server’s global model, facilitating the selection of clients that make significant contributions. The normalized weight distance is used to represent the average difference between the above two models [16]. On this basis, incorporating Euclidean metric aims to quantify their potential contribution better. The normalized weight distance based on Euclidean metric is defined as follows:

$$
D ( w _ { t } ^ { k } , \overline { { w } } _ { t } ) = \frac { 1 } { N _ { \mathrm { p a r a m s } } } \times \sqrt { \sum _ { i = 1 } ^ { N _ { \mathrm { p a r a m s } } } \left( \frac { w _ { t , i } ^ { k } - \overline { { w } } _ { t , i } } { \overline { { w } } _ { t , i } } \right) ^ { 2 } }
$$

where $N _ { \mathrm { p a r a m s } }$ represents the total number of parameters in the model, $\overline { { w } } _ { t , i }$ an d wk are the $i$ -th weights of the global model and client $k$ respectively.

This equation shows that the smaller the distance between the local model and the global model, the higher the similarity. The aggregation of federated learning is essentially the weighted summation of local models from selected clients. Therefore, when the performance of the global model improves, it signals that the client has made a significant contribution to the aggregation. Specifically, this means that the client’s local model is close to the global model weights, and thus, a higher utility value should be assigned. After the model aggregation, the client with the smallest distance to the global model weights contributes the most in this training round, significantly influencing the performance enhancement of the global model. On the contrary, if the performance of the global model declines, clients whose local models are similar to the global model should be assigned lower utility values. Accuracy is set as the performance metric of the global model, and the utility function $U$ is represented as follows:

$$
U _ { t } ^ { k } = \left\{ \begin{array} { l l } { \frac { 1 } { 1 + D ( w _ { t } ^ { k } , w _ { t } ) ^ { 2 } } , } & { \mathrm { i f ~ } A c c _ { t } > A c c _ { t - 1 } } \\ { \quad } \\ { 1 - \frac { 1 } { 1 + D ( w _ { t } ^ { k } , w _ { t } ) ^ { 2 } } , } & { \mathrm { i f ~ } A c c _ { t } \leq A c c _ { t - 1 } } \end{array} \right.
$$

The Lorentz function is utilized to implement the above process, expressed as $\textstyle f ( x ) = { \frac { 1 } { 1 + x ^ { 2 } } }$ . It is used in physics to describe resonance phenomena. Therefore, when the distance $D ( w _ { t } ^ { k } , w _ { t } )$ approaches 0 and model performance improves, clients with close distances are assigned contribution values near 1. Conversely, when model performance declines, we use the function $g ( x ) \ = \ 1 - \ f ( x )$ , at which point clients are assigned contribution values close to 0. Fig. 3 shows the function plot of $f ( x )$ .

![](images/2d098b607b7054aa618d8fe5978d3802ebe8d862075765d157dc389f18a1cfbc.jpg)  
Fig. 3. The function plots of $f ( x )$ and $g ( x )$ .

$^ b$ ) Historical Contributions: During the FL training process, it is crucial to evaluate each client’s contribution during the current training round $t$ as well as their historical contributions. The complete contribution function is represented as follows:

$$
H _ { t } ^ { k } = \eta U _ { t } ^ { k } + ( 1 - \eta ) H _ { t - 1 } ^ { k }
$$

where $H _ { t } ^ { k }$ and $H _ { t - 1 } ^ { k }$ respectively represent the contributions of client $k$ in the current and previous training rounds. This equation is represented as a recursive function that considers the current utility values and historical contributions of the client, allowing for a more comprehensive assessment of the client’s performance. $\eta$ is the hyperparameter used to adjust the balance between current utility values and historical contributions.

2) System Heterogeneity: Different mobile devices have varying computational and communication capabilities, which are important indicators for measuring system heterogeneity. Therefore, in each training round, different FL clients will produce different system overheads (e.g., computation latency and transmission latency). Devices with higher latency typically increase the training times, thereby affecting the overall performance of the model. In this work, these two latencies are taken as optimization targets to minimize system latency. When selecting clients, those with low latency are assigned high contribution values, while those with high latency are assigned low contribution values. The system latency is defined as follows:

$$
T _ { t , k } = T _ { t , k } ^ { c o m p u } + T _ { t , k } ^ { t r a n s }
$$

where compu $T _ { t , k }$ consists of two nal latency, and ents: repr $T _ { t , k } ^ { c o m p u }$ represents thee transmission $T _ { t , k } ^ { t r a n s }$   
latency.

a) Computational latency: It depends on the hardware (e.g., CPU) of each client, where each client $k$ has its independent frequency $f _ { k }$ , the computation cycles consumed for trcores ing one bit of data . The formulation t $\varphi _ { k }$ and thtimate er of processoris proposed as $c _ { k }$ $T _ { t , k } ^ { c o m p u }$ follows [17]:

$$
T _ { t , k } ^ { c o m p u } = \frac { | D _ { k } | \varphi _ { k } } { f _ { k } c _ { k } }
$$

where $| D _ { k } |$ denotes the size of the data samples of client $k$ and the frequency $f _ { k }$ varies during the training rounds.

$b$ ) Transmission latency: It reflects the time each client takes to upload their local model parameters to the server, which is influenced by the client’s communication costs, such as bandwidth. The formulation to estimate $T _ { t , k } ^ { t r a n s }$ is defined

$$
T _ { t , k } ^ { t r a n s } = \frac { \theta _ { k } } { B _ { t , k } }
$$

where $\theta _ { k }$ and $B _ { t , k }$ represent the size of the local model parameters and the communication bandwidth of the client $k$ , respectively.

Table I. Accuracy and System Latency of different algorithms on datasets with different data distributions   

<table><tr><td rowspan=2 colspan=1>Dataset</td><td rowspan=2 colspan=1>Data Distribution</td><td rowspan=2 colspan=1>Training Rounds t</td><td rowspan=1 colspan=2>FedAvg [18]</td><td rowspan=1 colspan=2>FAVOR [12]</td><td rowspan=1 colspan=2>FLASH-RL [17]</td><td rowspan=1 colspan=2>Ours</td></tr><tr><td rowspan=1 colspan=1>Acc</td><td rowspan=1 colspan=1>Latency</td><td rowspan=1 colspan=1>Acc</td><td rowspan=1 colspan=1>Latency</td><td rowspan=1 colspan=1>Acc</td><td rowspan=1 colspan=1>Latency</td><td rowspan=1 colspan=1>Acc</td><td rowspan=1 colspan=1>Latency</td></tr><tr><td rowspan=3 colspan=1>CIFAR-10</td><td rowspan=1 colspan=1>Dirchlet α = 0.8</td><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>51.92</td><td rowspan=1 colspan=1>377.14</td><td rowspan=1 colspan=1>52.83</td><td rowspan=1 colspan=1>376.77</td><td rowspan=1 colspan=1>53.06</td><td rowspan=1 colspan=1>374.50</td><td rowspan=1 colspan=1>54.43</td><td rowspan=1 colspan=1>272.08</td></tr><tr><td rowspan=1 colspan=1>Dirchlet α = 0.5</td><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>51.92</td><td rowspan=1 colspan=1>376.89</td><td rowspan=1 colspan=1>53.02</td><td rowspan=1 colspan=1>376.77</td><td rowspan=1 colspan=1>52.91</td><td rowspan=1 colspan=1>352.28</td><td rowspan=1 colspan=1>53.06</td><td rowspan=1 colspan=1>276.78</td></tr><tr><td rowspan=1 colspan=1>Shards</td><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>51.19</td><td rowspan=1 colspan=1>371.39</td><td rowspan=1 colspan=1>52.62</td><td rowspan=1 colspan=1>374.81</td><td rowspan=1 colspan=1>50.24</td><td rowspan=1 colspan=1>365.29</td><td rowspan=1 colspan=1>50.38</td><td rowspan=1 colspan=1>272.74</td></tr><tr><td rowspan=3 colspan=1>MNIST</td><td rowspan=1 colspan=1>Dirchlet α = 0.8</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>99.06</td><td rowspan=1 colspan=1>692.66</td><td rowspan=1 colspan=1>99.12</td><td rowspan=1 colspan=1>694.30</td><td rowspan=1 colspan=1>98.92</td><td rowspan=1 colspan=1>677.49</td><td rowspan=1 colspan=1>99.03</td><td rowspan=1 colspan=1>512.75</td></tr><tr><td rowspan=1 colspan=1>Dirchlet α = 0.5</td><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>99.09</td><td rowspan=1 colspan=1>695.25</td><td rowspan=1 colspan=1>99.14</td><td rowspan=1 colspan=1>666.85</td><td rowspan=1 colspan=1>98.94</td><td rowspan=1 colspan=1>626.21</td><td rowspan=1 colspan=1>99.02</td><td rowspan=1 colspan=1>571.59</td></tr><tr><td rowspan=1 colspan=1>Non-IID label</td><td rowspan=1 colspan=1>150</td><td rowspan=1 colspan=1>98.79</td><td rowspan=1 colspan=1>1036.24</td><td rowspan=1 colspan=1>99.05</td><td rowspan=1 colspan=1>1039.88</td><td rowspan=1 colspan=1>98.92</td><td rowspan=1 colspan=1>1027.72</td><td rowspan=1 colspan=1>99.06</td><td rowspan=1 colspan=1>758.78</td></tr></table>

# III. EXPERIMENTS

In this section, we evaluate the performance and efficacy of our method using two public datasets and describe the relevant experimental content and settings. Our approach is compared with existing methods to demonstrate its advantages.

# A. Experimental Setting

1) Non-IID Data Division: To ensure data privacy and security while addressing heterogeneity in FL, the focus is placed on the non-IID data distribution of FL clients.

2) Dataset: Two datasets are used for the experiments.:

• MNIST [19]: consists of 70,000 images, with 60,000 designated for training and 10,000 for testing. Each image is a $2 8 \times 2 8$ pixel representation of handwritten digits ranging from 0 to 9. For the partition of MNIST, the dirichlet distribution with $\alpha$ values of 0.5 and 0.8 is employed. In addition, the non-IID labels partition is employed, where each client has 2 major classes.

• CIFAR-10 [20]: consists of 60,000 images, with 50,000 designated for training and 10,000 for testing. Each image is a $3 2 \times 3 2$ pixel RGB image. The dataset is categorized into 10 classes, with each class containing 6,000 images. For the Dirichlet partition of CIFAR-10, it is the same as MNIST. Additionally, the shards partitioning is employed, where each client has 2 major classes.

3) Networks: For the FL training, the global model consists of two $5 \times 5$ convolution layers followed by $2 \times 2$ max pooling. For the RL training, the model consists of two fully connected layers followed by a flattening layer. It splits into two separate heads for each task: performance and latency.

4) Heterogeneous Hardware Settings: We adopt the same settings as those described in [17], simulating real scenarios of different devices.

5) Hyperparameter Settings: The experiment sets the number of clients $N$ to 100, the number of selections $M$ to 10, the number of local epochs to 5, the RL replay buffer size to 50, and the contribution function $\eta$ to 0.6. All experiments were implemented under the Pytorch framework, running on an NVIDIA GeForce RTX 3080 GPU.

6) Experimental Results: Our approach is evaluated using model classification accuracy and system latency as metrics. Experiments are conducted comparing our method against the classical FedAvg [18] approach and two reinforcement learning-based methods: FAVOR [12] and FLASH-RL [17].

Table I presents experimental results on non-IID partitions of two datasets.

For the MNIST dataset, although FAVOR achieved the best accuracy under both dirichlet distributions, our method closely followed and outperformed others under the nonlabel condition. Additionally, our approach effectively reduced system latency. For instance, under the dirichlet distribution with $\alpha = 0 . 8$ , our latency reduces by $2 5 . 9 7 \%$ compared to FedAvg, by $2 6 . 1 5 \%$ compared to FAVOR, and by $2 4 . 3 2 \%$ compared to FLASH-RL. The graph specifically illustrates the variation in system latency across all communication rounds

![](images/780ba71043769ee90cf9ae654720265a89e3632c86f9cfb358dad0041bf8a956.jpg)  
Fig. 4. The training results of the CIFAR-10 dataset of different methods.

![](images/7421ae2d56b900458a6da32ce59592fe89ef855c4fcb6e643b25319c43684d15.jpg)  
Fig. 5. The system latency of the CIFAR-10 dataset of different methods.

For the CIFAR-10 dataset, Our method shows promising results in both model performance and system latency. Under the dirichlet distribution with $\alpha = 0 . 8$ , our accuracy improves by $2 . 5 1 \%$ compared to FedAvg, by $1 . 6 \%$ compared to FAVOR, by $2 . 1 8 \%$ compared to FLASH-RL, and our latency reduces by $2 7 . 8 6 \%$ compared to FedAvg, by $2 7 . 7 9 \%$ compared to FAVOR, and by $2 7 . 3 4 \%$ compared to FLASH-RL. Under the dirichlet distribution with $\alpha = 0 . 5$ , our latency reduces by $2 6 . 5 9 \%$ compared to FedAvg, by $2 6 . 5 4 \%$ compared to FAVOR, and by $2 1 . 4 3 \%$ compared to FLASH-RL. Under the shards division, our latency reduces by $2 6 . 5 6 \%$ compared to FedAvg, by $2 7 . 2 3 \%$ compared to FAVOR, and by $2 5 . 3 4 \%$ compared to FLASH-RL. Fig. 4 and Fig. 5 show the training results and system latency of different methods when the CIFAR-10 dataset is divided by the Dirichlet distribution with $\alpha = 0 . 8$ , respectively.

# IV. CONCLUSIONS

This paper has proposed a novel FL client selection method based on multi-task DRL, effectively addressing the challenges of statistical and system heterogeneity in FL. By designing two reward functions respectively, the agent selects clients based on the joint contribution of FL. Experiments are conducted on the MINST and CIFAR-10 public datasets. Experimental results have demonstrated the effectiveness of the method. In future work, we will attempt to combine DRL with the client model aggregation strategy, which also has broad research prospects for solving heterogeneous problems.

# REFERENCES

[1] M. Ficco, A. Guerriero, E. Milite, F. Palmieri, R. Pietrantuono, and S. Russo, “Federated learning for iot devices: Enhancing tinyml with on-board training,” Information Fusion, vol. 104, p. 102189, 2024.   
[2] S. Ghosh and S. K. Ghosh, “Feel: Federated learning framework for elderly healthcare using edge-iomt,” IEEE Transactions on Computational Social Systems, vol. 10, no. 4, pp. 1800–1809, 2023.   
[3] Y. Djenouri, T. P. Michalak, and J. C.-W. Lin, “Federated deep learning for smart city edge-based applications,” Future Generation Computer Systems, vol. 147, pp. 350–359, 2023.   
[4] P. Qi, D. Chiaro, A. Guzzo, M. Ianni, G. Fortino, and F. Piccialli, “Model aggregation techniques in federated learning: A comprehensive survey,” Future Generation Computer Systems, vol. 150, pp. 272–293, 2024.   
[5] Y. Wang, H. Fu, R. Kanagavelu, Q. Wei, Y. Liu, and R. S. M. Goh, “An aggregation-free federated learning for tackling data heterogeneity,” in Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2024, pp. 26 233–26 242.   
[6] C. H. Hu, Z. Chen, and E. G. Larsson, “Scheduling and aggregation design for asynchronous federated learning over wireless networks,” IEEE Journal on Selected Areas in Communications, vol. 41, no. 4, pp. 874–886, 2023.   
[7] W. Huang, M. Ye, and B. Du, “Learn from others and be yourself in heterogeneous federated learning,” in Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 2022, pp. 10 143–10 153.   
[8] X. Li, Z. Qu, B. Tang, and Z. Lu, “Fedlga: Toward system-heterogeneity of federated learning via local gradient approximation,” IEEE Transactions on Cybernetics, vol. 54, no. 1, pp. 401–414, 2023.   
[9] Y. Jiang, D. Wang, B. Song, and S. Luo, “Hdhrfl: A hierarchical robust federated learning framework for dual-heterogeneous and noisy clients,” Future Generation Computer Systems, vol. 160, pp. 185–196, 2024.   
[10] L. Fu, H. Zhang, G. Gao, M. Zhang, and X. Liu, “Client selection in federated learning: Principles, challenges, and opportunities,” IEEE Internet of Things Journal, vol. 10, no. 24, pp. 21 811–21 819, 2023.   
[11] T. Chang, L. Li, M. Wu, W. Yu, X. Wang, and C. Xu, “Graphcs: Graphbased client selection for heterogeneity in federated learning,” Journal of Parallel and Distributed Computing, vol. 177, pp. 131–143, 2023.   
[12] H. Wang, Z. Kaplan, D. Niu, and B. Li, “Optimizing federated learning on non-iid data with reinforcement learning,” in IEEE INFOCOM 2020- IEEE Conference on Computer Communications, 2020, pp. 1698–1707.   
[13] G. Rjoub, O. A. Wahab, J. Bentahar, R. Cohen, and A. S. Bataineh, “Trust-augmented deep reinforcement learning for federated learning client selection,” Information Systems Frontiers, pp. 1–18, 2022.   
[14] N. M. Al Maslamani, M. Abdallah, and B. S. Ciftler, “Reputation-aware multi-agent drl for secure hierarchical federated learning in iot,” IEEE Open Journal of the Communications Society, vol. 4, pp. 1274–1284, 2023.   
[15] Z. Wang, T. Schaul, M. Hessel, H. Hasselt, M. Lanctot, and N. Freitas, “Dueling network architectures for deep reinforcement learning,” in International Conference on Machine Learning, 2016, pp. 1995–2003.   
[16] K. Hsieh, A. Harlap, N. Vijaykumar, D. Konomis, G. R. Ganger, P. B. Gibbons, and O. Mutlu, “Gaia: geo-distributed machine learning approaching lan speeds,” in 14th USENIX Symposium on Networked Systems Design and Implementation (NSDI 17), 2017, pp. 629–647.   
[17] S. Bouaziz, H. Benmeziane, Y. Imine, L. Hamdad, S. Niar, and H. Ouarnoughi, “Flash-rl: Federated learning addressing system and static heterogeneity using reinforcement learning,” in International Conference on Computer Design (ICCD), 2023, pp. 444–447.   
[18] B. McMahan, E. Moore, D. Ramage, S. Hampson, and B. A. y Arcas, “Communication-efficient learning of deep networks from decentralized data,” in Artificial Intelligence and Statistics, 2017, pp. 1273–1282.   
[19] Y. LeCun, L. Bottou, Y. Bengio, and P. Haffner, “Gradient-based learning applied to document recognition,” Proceedings of the IEEE, vol. 86, no. 11, pp. 2278–2324, 1998.   
[20] A. Krizhevsky, “Learning multiple layers of features from tiny images,” Master’s thesis, Department of Computer Science, University of Toronto, 2009.
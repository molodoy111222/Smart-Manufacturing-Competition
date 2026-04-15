# Cross-Domain Fault Diagnosis for Rotating Machines with Multi-Scale Domain Adaptation

Yifei Ding   
School of Mechanical Engineering   
Southeast University   
Nanjing, PR China   
ifei.ting@outlook.com   
Minping Jia   
School of Mechanical Engineering   
Southeast University   
Nanjing, PR China   
mpjia@seu.edu.com

Abstract—Transfer learning (TL), especially domain adaptation (DA), has greatly enhanced the cross-domain fault diagnosis of rotating machines. However, the existing methods based on feature alignment at a single scale are still inadequate for complex cross-domain generalization, and thus have much room for improvement. Therefore, this work proposed a multi-scale domain adaptation network (MSDAN) to achieve representation alignment with multiple scales. By minimizing the uniquely designed combined mean maximum discrepancy (CoMMD) metrics, MSDAN is able to learn more domain-invariant representations on multi-scale branches. The case study that learns multi-scale domain adaptation (MSDN) with vibration signals of crossdomain bearings fully validates the feasibility of this method. Comparison with state-of-the-art methods also shows the necessity and advantages of simultaneous domain adaptation on multi-scale representations.

Keywords—Fault diagnosis, cross-domain, domain adaptation, multi-scale representation.

# I. INTRODUCTION

Rotating machinery, as the critical equipment in many industrial fields, often runs under complex working conditions, suffering from high temperature, heavy load and variable speed [1, 2]. As a result, rotating machinery is more susceptible to various failures and downtime, which in turn may lead to serious economic losses and even safety risks [3]. Therefore, health monitoring and fault diagnosis for rotating equipment has been a hot research topic of great interest.

Data-driven approaches, especially those based on deep learning (DL), have become a mainstream current research topic due to their less reliance on a priori knowledge $[ 4 -$ 6]. Wu et al. [7] investigated intelligent fault diagnosis of rotating machinery based on one-dimensional convolutional neural network (CNN). Zhao et al. [8] presented a fault diagnosis method based on long short-term memory (LSTM) neural network. Chen et al. [9] proposed an automatic feature learning model based on multi-scale CNN and LSTM for bearing fault diagnosis that utilizes raw vibration signals as inputs. Besides, other popular technologies, e.g., autoencoder (AE) [10], support matrix machine (SMM) [11], Transformer [12, 13] have also obtained satisfactory results in fault diagnosis.

However, the above methods are not well suited for crossdomain fault diagnosis due to the drawbacks of traditional deep learning theory. In other words, the models they learn in a certain context are difficult to generalize well over other domains once the work conditions and other factors change. Therefore, deep transfer learning (DTL), especially domain adaptation (DA) techniques are introduced to fault diagnosis. The goal of transfer learning is to exploit previous experiences and knowledge in order to improve learning in a novel domain [14]. Numerous studies based on DA have emerged. Wen et al. [15] used a sparse AE as the general feature extractor of the transfer learning network, and the maximum mean discrepancy (MMD) as DA measurement criteria. Qian et al. [16] put forward a new deep transfer learning network based on convolutional auto-encoder(CAE-DTLN), minimizing the CORrelation ALignment (CORAL) loss for DA. Zhu et al. [17] employed a local MMD (LMMD) to construct the simulation-data-driven subdomain adaptation adversarial transfer learning network (SAATLN). In addition to these metric-based approaches, adversarial training is also employed for DA fault diagnosis. Zhao and Shen [18] presented a novel open set domain adaptation network based on dual adversarial learning. Li et al. [19] introduced a novel weighted adversarial transfer network (WATN) for partial domain fault diagnosis. Most of these methods reduce domain differences by aligning the distribution of source and target domain features, and thus extract domain-invariant representations for cross-domain fault diagnosis.

Having said that, existing methods generally align only single-scale representations and ignore the multi-scale information present in the datasets, thus missing the opportunity to achieve domain adaptation in multiple scales to improve generalization to various operating conditions. To fill this research gap, this work introduces the multi-scale domain adaptation (MSDA) to fault diagnosis, and design a specific multi-scale domain adaptation network (MSDAN) that contains multiple branch representations. The contributions of this paper are summarized as follows.

1) This work proposes an MSDAN for fault diagnosis, which learns multi-scale representation from source and target domain. DA is achieved on branches with multiple scales to extract domain-invariant representations

2) MSDAN estimates and narrows the combined mean maximum discrepancy (CoMMD), which is designed to align marginal distribution and conditional distribution simultaneously for better generalization.

3) An experimental case study on self-built bearing datasets validates the effectiveness and superiority of MSDAN.

The rest of this article is arranged as follows. Section II details the proposed MSDN method. Section III describes the case study. Finally, this work is concluded in Section IV.

# II. MULTI-SCALE DOMAIN ADAPTATION

# A. Problem Description

For a common DA task, we give a source domain $\mathcal { D } _ { s } =$ $\left\{ \left( \mathbf { x } _ { i } ^ { s } , y _ { i } ^ { s } \right) \right\} _ { i = \pm } ^ { n ^ { s } }$ contains $n ^ { s }$ labeled samples and a target domain $\mathcal { D } ^ { t } = \{ \mathbf { x } _ { i } ^ { t } \} _ { i = 1 } ^ { n ^ { \ast } }$ with $n ^ { t }$ unlabeled samples. The two domains are sampled from different feature space with different probability distributions $p$ and $q$ $( p \neq q )$ , respectively. Then, the purpose is to train a discriminative function $y \ = \ f ( x )$ which learns supervision from source domain and generalizes to target domain. Here is the target risk bound [20] of DA,

$$
\epsilon ^ { t } ( f ) \leq \epsilon ^ { s } ( f ) + d _ { \mathcal { H } \Delta \mathcal { H } } ( P _ { X } ^ { s } , P _ { X } ^ { t } ) + \lambda _ { \mathcal { H } } ,
$$

where $\begin{array} { r } { d _ { \mathcal { H } \Delta \mathcal { H } } ( P _ { X } ^ { s } , P _ { X } ^ { t } ) = \operatorname* { s u p } _ { f , f ^ { \prime } \in \mathcal { H } } | \epsilon ^ { s } ( f , f ^ { \prime } ) \epsilon ^ { t } ( f , f ^ { \prime } ) | } \end{array}$ is the $\mathcal { H } \Delta \mathcal { H }$ divergence, and $\begin{array} { r } { \lambda _ { \mathcal { H } } = \operatorname* { i n f } _ { f \in \mathcal { H } } \left[ \epsilon ^ { s } ( f ) + \epsilon ^ { t } ( f ) \right] } \end{array}$ denotes the ideal joint risk. So, the way to effectively minimize the domain discrepancy is the core of DA.

# B. Method Overview

The proposed MSDAN framework contains a shared extractor $s ( \cdot )$ , $N$ different branch extractor $B = \{ b _ { 1 } ( \cdot ) , \ldots , b _ { N } ( \cdot ) \}$ , and a classifier $c ( \cdot )$ , as shown in Fig. 1. Both the shared and branch extractors are stacked by multiple layers, including convolutional layer, pooling layer, batch normalization, etc. In particular, the branch extractors have different structures with multiple scales, thus enabling the extraction of multi-scale representations from the shared features, which are obtained by the shared extractor.

Similar to most transfer learning methods, empirical risk minimization (ERM) on the source domain is the basis for MSDAN to acquire valid discrimination and historical domain knowledge,

$$
\operatorname* { m i n } _ { \theta } \epsilon ^ { s } = \operatorname* { m i n } _ { \theta } \sum _ { ( \mathbf { x } _ { i } ^ { s } , y _ { i } ^ { s } ) \in \mathcal { D } _ { s } } \mathcal { I } ( \hat { y } _ { i } , y _ { i } ) ,
$$

where $\theta$ denotes the parameters to be optimized in $f ( \cdot ) , \mathcal { I }$ stands for the loss function, e.g., cross-entropy (CE) function for classification. In addition, a penalty $p ( s , t )$ that measures the domain shift is added to the objective function as a regularization term, which contributes to the learning of domaininvariant features.

# C. Multi-Scale Domain Adaptation Network

Uniquely, MSDAN aims to learn domain-invariant representations at multiple scales with the help of multi-branch representations. It receives instances from source and target domains and learns to minimize multi-scale distribution discrepancies.

1) Structural Arrangement: Here, we first introduce the structure of MSDAN. The shared extractor $s$ is composed of multiple 1-D convolutional layers and 1-D pooling layers. Each instance $\mathbf { x } _ { i }$ is first input to the shared extractor $s$ to obtain a shared representation $s ( \mathbf { x } _ { i } )$ . Then, it passes through $N$ branches with multiple scales and global average pooling in order to extract branch representations (brc. rep.) $\left\{ \mathbf { h } _ { i } ^ { j } \right\} _ { j = 1 } ^ { \tilde { N } }$ , where $\mathbf { h } _ { i } ^ { j } \ = \ b _ { j } ( s ( \mathbf { x } _ { i } ) )$ . Specifically, each branch employs convolutional layers with different kernel sizes and zero padding. Note that the appropriate stride and padding need to be set so that the feature graphs output of each branch have the same dimensionality (although the number of channels can be different). Subsequently, the concatenated representation $\mathrm { C a t } ( b _ { 1 } ( s ( \mathbf { x } _ { i } ) , \ldots , b _ { N } ( s ( \mathbf { x } _ { i } ) )$ , denoted as multiscale hidden feature $\mathbf { h } _ { i } = ( B \circ s ) ( \mathbf { x } _ { i } ) ) = B ( s ( \mathbf { x } _ { i } ) )$ , is fed into the nonlinear classifier $c$ to output estimated probabilities $\hat { y } _ { i } = ( c o \textbf { B } \circ s ) ( \mathbf { x } _ { i } ) = c ( B ( s ( \mathbf { x } _ { i } ) ) )$ . Thus, we can denote the MSDAN as the function $f _ { \theta }$ parameterized with $\theta$ ,

$$
\hat { y } = f _ { \boldsymbol \theta } ( \mathbf { x } ) = c ( \operatorname { C a t } ( b _ { 1 } \circ s ( \mathbf { x } ) , \dots , b _ { N } \circ s ( \mathbf { x } ) ) ) .
$$

Instances from both source and target domains pass through this network to obtain predicted outputs.

In addition to the supervised learning on source domain as illustrated in eq. (2), MSDAN aligns the distributions of these multi-scale representations on each branch separately. In other words, we embed the domain adaptation module on each branch and accumulate these $N$ penalty terms to obtain the following minimization objective,

$$
\operatorname* { m i n } _ { \theta } \sum _ { j = 1 } ^ { N } p ( \mathbf { H } ^ { s j } , \mathbf { H } ^ { t j } ) = \sum _ { j = 1 } ^ { N } p ( ( b _ { j } \circ s ) ( \mathbf { X } ^ { s } ) , ( b _ { j } \circ s ) ( \mathbf { X } ^ { t } ) ) ,
$$

where $p ( \cdot , \cdot )$ denotes the penalty $p ( s , t )$ that measures the distribution distance, $X ^ { s }$ and $X ^ { t }$ are the sets of instance from source and target domain, respectively, and $H ^ { s j }$ and $H ^ { t j }$ are the corresponding $j$ -th branch representations sets.

2) Combined Maximum Mean Discrepancy: To measure the distance between two domains, Maximum mean discrepancy (MMD) is widely used in numerous domain adaptation solutions, as

$$
\hat { d } _ { \mathrm { M M D } } ( \mathbf { X } ^ { s } , \mathbf { X } ^ { t } ) = \left. \frac { 1 } { n ^ { s } } \sum _ { \mathbf { x } _ { i } ^ { s } \in \mathcal { D } ^ { s } } \phi \left( \mathbf { x } _ { i } ^ { s } \right) - \frac { 1 } { n ^ { t } } \sum _ { \mathbf { x } _ { j } ^ { t } \in \mathcal { D } ^ { t } } \phi \left( \mathbf { x } _ { j } ^ { t } \right) \right. _ { \mathcal { H } } ^ { 2 } .
$$

By minimizing this metric, the domain-invariance of the extracted features can be effectively improved. However, it only aligns the marginal probability distributions between sample sets, $P ( \mathbf { x } ^ { s } )$ and $P ( \mathbf { x } ^ { t } )$ , ignoring the difference in conditional probabilities.

Thus, we introduce the conditional maximum mean dis  
crepancy (CMMD) [21] to estimate the distance between the   
class-conditional distributions of source and target domain,   
$P ( \mathbf { x } ^ { s } | y ^ { s } )$ and $P ( \mathbf { x } ^ { t } | \boldsymbol { y } ^ { t } )$ . Suppose the categories number is $L$ ,   
and denottarget as sets and mples with category , respectively. CM $l$ from source andD estimates the $\mathcal { D } _ { ( l ) } ^ { s }$ $\mathcal { D } _ { ( l ) } ^ { t }$

![](images/334df12676af4c5f487c08eecdc288a0d41257fa5a660b183b109dfc18a8c2b4.jpg)  
Figure 1. Overview of the proposed MSDAN framework with samples from source and target domains as input.

conditional distributions discrepancies of each category and takes the average value as,

$$
\hat { d } _ { \mathrm { C M M D } } = \frac { 1 } { L } \sum _ { l = 1 } ^ { L } \left. \frac { 1 } { n _ { ( l ) } ^ { s } } \sum _ { \mathbf { x } _ { i } ^ { s } \in \mathcal { D } _ { ( l ) } ^ { s } } \phi \left( \mathbf { x } _ { i } ^ { s } \right) - \frac { 1 } { n _ { ( l ) } ^ { t } } \sum _ { \mathbf { x } _ { j } ^ { t } \in \mathcal { D } _ { ( l ) } ^ { t } } \phi \left( \mathbf { x } _ { j } ^ { t } \right) \right. _ { \mathcal { H } _ { \mathcal { A } } } ^ { 2 } ,
$$

where $n _ { ( l ) } ^ { s }$ and $n _ { ( l ) } ^ { t }$ are size of subsets $\mathcal { D } _ { ( l ) } ^ { s }$ and $\mathcal { D } _ { ( l ) } ^ { t }$ , respectively. It is important to note that the category to which the sample belongs is not always determined in advance. The samples on the target domain do not provide their category labels and thus require the help of pseudo-labels. Specifically, we employ the predicted categories of unlabeled samples through the network as pseudo-labels. This differs from the probabilistic output used in many methods, which require computing weighted distances on each category for each instance [22]. Thus, CMMD is more computationally efficient by sacrificing the estimation of the joint probability distribution.

To overcome this drawback, we combine marginal distribution alignment and conditional distribution alignment, similar to DTN [23]. Thus, we compute the combined maximum mean discrepancy (CoMMD) as,

$$
\hat { d } _ { \mathrm { C o M M D } } = \hat { d } _ { \mathrm { M M D } } + \beta \cdot \hat { d } _ { \mathrm { C M M D } } ,
$$

where $\beta$ balance the contribution of the two terms. By minimizing CoMMD, we can reduce the domain shift in terms of both marginal and conditional distribution, thus achieving domain adaptation considering category composition.

# D. Learning Strategy

Integrating supervised learning on the source domain and multiple domain adaptation on multi-scale branch representations, we introduce the learning strategy of MSDAN.

1) Objective Function: In addition to Eq. (2), we substitute Eq. (7) into Eq. (4). Thus, the MSDAN learns the supervision on the source domain while estimating the CoMMD distance

between the source and target domain representations on each branch $b _ { j }$ .

$$
\begin{array} { l } { { \displaystyle { \mathcal { L } } = \frac { 1 } { n ^ { s } } \sum _ { i = 1 } ^ { n ^ { s } } \mathcal { I } ( f ( \mathbf { x } _ { i } ^ { s } ) , y _ { i } ^ { s } ) + \lambda \sum _ { j = 1 } ^ { N } \hat { d } _ { \mathrm { C o M M D } } ( \mathbf { H } ^ { s j } , \mathbf { H } ^ { t j } ) } } \\ { ~ = \frac { 1 } { n ^ { s } } \sum _ { i = 1 } ^ { n ^ { s } } [ y _ { i } ^ { s } \ln f ( \mathbf { x } _ { i } ^ { s } ) + ( 1 - y _ { i } ^ { s } ) \ln ( 1 - f ( \mathbf { x } _ { i } ^ { s } ) ) ] } \\ { ~ + \lambda \sum _ { j = 1 } ^ { N } \hat { d } _ { \mathrm { C o M M D } } ( ( b _ { j } \circ s ) ( \mathbf { X } ^ { s } ) , ( b _ { j } \circ s ) ( \mathbf { X } ^ { t } ) ) , } \end{array}
$$

where $\mathcal { I }$ is the cross-entropy loss function for classification task. $\lambda$ is the trade-off.

2) Training Algorithm: MSDAN learns from the crossdomain datasets with a standard mini-batch stochastic gradient descent (SGD) algorithm. Specifically, each mini-batch contains $n _ { b }$ labeled samples from source domain and $n _ { b }$ unlabeled samples from target domain. Through multiple gradient descent, the network gradually converges to optimal, thus simultaneously minimizing the supervisory error on the source domain and minimizing the discrepancy between source and target domains. Detailed training procedures are shown in Algorithm 1.

# E. MSDAN for Fault Diagnosis

After detailing the network structure and training strategy of the proposed MSDAN, the implementation steps of fault diagnosis based on MSDAN are as follows.

1) Experimental sampling: Collect multi-channel vibration signals of bearings under different working conditions, and establish labeled source dataset $\mathcal { D } _ { s }$ , unlabeled target dataset $\mathcal { D } _ { t }$ and test dataset $\mathcal { D } _ { t e s t }$ .   
2) Network initialization: Construct an MSDAN $f _ { \theta }$ parameterized with random $\theta$ , which contains a shared extractor $s ( \cdot )$ , $N$ branch extractor $\{ b _ { j } ( \cdot ) \} _ { j = 1 } ^ { N }$ and a classifier $c ( \cdot )$ .   
3) MSDA training: Train the initialized $f _ { \theta }$ with crossdomain datasets $\mathcal { D } _ { s }$ and $\mathcal { D } _ { t }$ using the MSDA algorithm.   
4) Inference $\&$ evaluation: Classify the test dataset with the optimized $f _ { \theta } ^ { * }$ . Analysis and discuss the test results. Input: Labeled source dataset $\mathcal { D } _ { s } = \{ ( \mathbf { x } _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { n ^ { s } }$ ,   
unlabeled t et dataset $\mathcal { D } _ { i } ^ { t } = \left\{ { \bf x } _ { i } ^ { t } \right\} _ { i = 1 } ^ { n ^ { t } }$ i=1, batch size $n _ { b }$ $f _ { \theta }$ $\theta$   
2 for epoch $\mathit { \Theta } = \mathit { \Pi } _ { l , 2 , \mathit { \Theta } }$ ,. . . ,max epoch do   
3 for step $\ d s = \ d s _ { 1 , 2 , \dots }$ . ,max step do   
4 Randomly mini-batch samples $( \mathbf { X } ^ { s } , \mathbf { Y } ^ { s } )$ and $\mathbf { X } ^ { t }$ ; 5 Shared representations $s ( \mathbf { X } ^ { s } )$ and $s ( \mathbf { X } ^ { t } )$ ;   
6 for branch $j = I , 2 , \dots , N$ do   
7 Branch representation $\mathbf { H } ^ { s j } = ( b _ { j } \circ s ) ( \mathbf { X } ^ { s } )$ from source, and $\mathbf { H } ^ { t j } = ( b _ { j } \circ s ) ( \mathbf { X } ^ { t } )$ from target; 8 Estimate $j$ -th distance $\hat { d } _ { \mathrm { C o M M D } } ( \mathbf { H } ^ { s j } , \mathbf { H } ^ { t j } )$ ; 9 end   
10 Cat $N$ branches and reshape, get $\mathbf { H } ^ { s }$ and $\mathbf { H } ^ { t }$ ;   
11 Linear classifier, get $\hat { Y } ^ { s }$ and ${ \hat { Y } } ^ { t }$ ;   
12 Classification loss $\begin{array} { r } { \frac { 1 } { n ^ { s } } \sum _ { i = 1 } ^ { n ^ { s } } \mathcal { T } ( f ( \mathbf { x } _ { i } ^ { s } ) , y _ { i } ^ { s } ) } \end{array}$ ;   
13 Multi-scale CoMMD $\begin{array} { r } { \sum _ { j = 1 } ^ { N } \hat { d } _ { \mathrm { C o M M D } } ( \mathbf { H } ^ { s j } , \mathbf { H } ^ { t j } ) } \end{array}$ ; 14 Objective function $\mathcal { L }$ in Eq. (8);   
15 Gradient descent $\begin{array} { r } { \theta  \theta - \eta \cdot \frac { \partial \mathcal { T } } { \partial \theta } } \end{array}$ ;   
16 end   
17 end   
Output: Optimal network $f _ { \theta } ^ { * }$ .

![](images/8f50218b0cbf12d87def3049a408e301ff3b3157e4b0c3eff90bf5a306e65867.jpg)  
Figure 2. The ABLT-1A platform with test rolling bearings.

# III. CASE STUDY

# A. Experimental Setup

1) Datasets Description: We conducted a simulated fault experiment on the ABLT-1A platform, as shown in Fig. 2, and collected vibration signals from bearings running under different working conditions. Specifically, 6205 rolling bearings with 5 types of fault modes are simulated, i.e., normal (N), inner ring fault (IRF), outer ring fault (ORF), ball fault (BF), and inner and outer ring compound fault (IORF). All of these types run at 3 different speeds to simulate different operating conditions, i.e., A) $1 2 0 0 ~ \mathrm { r p m }$ , B) $1 5 0 0 \mathrm { r p m }$ , and C) $2 0 0 0 \mathrm { r p m }$ . Each segment of the sample was cut to a length of 2400, and a total of $3 \times 5 \times 1 6 0 0 = 2 4 { , } 0 0 0$ samples were collected.

We set 3 transfer scenarios to take case studies of crossdomain fault diagnosis, as listed in Table I.

2) Implementation Details: The constructed MSDAN takes 1-D vibration signals as input, thus details the structure in Table II, which contains a shared extractor with multiple 1-D convolutions, 4 branch extractor with multi-scale convolution or pooling, and a classifier with softmax activation.

TABLE I TRANSFER SCENARIOS FOR CROSS-DOMAIN FAULT DIAGNOSIS.   

<table><tr><td rowspan=1 colspan=1>Scenario</td><td rowspan=1 colspan=1>A</td><td rowspan=1 colspan=1>B</td><td rowspan=1 colspan=1>C</td></tr><tr><td rowspan=1 colspan=1>Source speed</td><td rowspan=1 colspan=1>1200 rpm</td><td rowspan=1 colspan=1>1500 rpm</td><td rowspan=1 colspan=1>1200 rpm</td></tr><tr><td rowspan=1 colspan=1>Target speed</td><td rowspan=1 colspan=1>1500 rpm</td><td rowspan=1 colspan=1>2000 rpm</td><td rowspan=1 colspan=1>2000 rpm</td></tr></table>

In additional, after grid search and cross validation, we determined the hyper-parameters for MSDAN training in Table III. Random Gaussian noise addition and early stopping are also employed for dataset augmentation to avoid over-fitting.

The case study was implemented based on Windows 10 and PyTorch 1.8, on a computer with the following configuration: AMD 5600X, NVIDIA 3080, 32GB RAM.

3) Comparison Methods: To verify the effectiveness and superiority of MSDAN in this paper, some state-of-the-art data-driven fault diagnosis methods are listed for comparison, as follows.

CNN: We employ a traditional CNN as the baseline, which removes the domain adaptation module in MS-DAN. That is, only the source domain dataset is used for training and the target domain is invisible before test phase. For a fair comparison, the structure and training parameters of this CNN are basically the same as those of MSDAN.   
DAN: The deep adaptation network (DAN) [15, 24] measures and minimums the domain distance with a multi-kernel MMD (MK-MMD) metric. We construct the same network structure as MSDAN, but only implement domain adaptation on the concatenated representations to apply this method. DANN: The domain adversarial neural network (DANN) [25, 26] employs an adversarial-based domain adaptation which makes it more complex than DAN. Thus, in addition to following the structure of MSDAN, we supplemented it with a domain discriminator and a gradient reversal layer for adversarial training.   
• JAN: The joint adaptation network (JAN) [27, 28] estimates the joint distribution of multi-layer features. Specifically, we take the joint distribution of shared representation and concatenated representations to apply this method.

# B. Results & Analysis

1) Comparison With Other Methods: For an accurate evaluation, all the case studies with different methods are repeated 20 times to obtain average results. The cross-domain fault diagnosis results are plotted in Fig. 3. With different methods in different colors, a comparison of the fault diagnosis accuracy of all the above methods in three cross-domain scenarios is given in the figure, along with the mean value. The detailed values are shown in the table under the bar chart.

Compared to the CNN based entirely on traditional deep learning, other approaches using domain adaptation techniques have shown better results. DAN and DANN are representative of metric-based and adversarial-based approaches, respectively, and thus gained significant improvements in crossdomain generalization. JAN is able to learn domain-invariant representations better at multiple layers because it reduces the joint distribution differences of multi-layer representations. Further, our MSDAN obtains the highest cross-domain accuracy due to simultaneously reducing marginal distribution discrepancy and conditional distribution discrepancy of the multi-scale representations.

<table><tr><td rowspan=1 colspan=1>Module</td><td rowspan=1 colspan=4>Layers&amp; Operations</td></tr><tr><td rowspan=1 colspan=1>Shared Extractor s</td><td rowspan=1 colspan=4>Conv1d(c=8,k=3,p=1),ReLU,MaxPool1d(k=2,s=2),Convld(c=16,k=3,p=1),ReLU,MaxPoolld(k=2,s=2),Conv1d(c=32,k=3,p=1),ReLU,MaxPool1d(k=2,s=2),Conv1d(c=64,k=3,p=1),ReLU,MaxPoolld(k=2,s=2),Conv1d(c=128,k=3,p=1),ReLU,MaxPoolld(k=2,s=2),AadptiveAvgPool1d(7)</td></tr><tr><td rowspan=5 colspan=1>Multi-branch extractor B</td><td rowspan=1 colspan=1>Branch1b1</td><td rowspan=1 colspan=1>Branch2b2</td><td rowspan=1 colspan=1>Branch3b3</td><td rowspan=1 colspan=1>Branch4b4</td></tr><tr><td rowspan=1 colspan=1>Conv1d(c=64,k=1),BachNormld,ReLU</td><td rowspan=1 colspan=1>Convld(c=64,k=1),BachNorm1d,ReLU,Convld(c=96,k=3,p=1),BachNormld,ReLUConvld(c=96,k=3,p=1),BachNormld,ReLU</td><td rowspan=1 colspan=1>Conv1d(c=48,k=1),BachNormld, ReLU,Convld(c=64,k=5,p=2),BachNormld,ReLU</td><td rowspan=1 colspan=1>AvgPool1d(k=3,p=1),Conv1d(c=64,k=1),BachNormld,ReLU</td></tr><tr><td rowspan=1 colspan=1>GlobalAvgPool1d (7,s=1)</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=1 colspan=1>Brc-rep.1</td><td rowspan=1 colspan=1>Brc-rep.2</td><td rowspan=1 colspan=1>Brc-rep.3</td><td rowspan=1 colspan=1>Brc-rep.4</td></tr><tr><td rowspan=1 colspan=1>ConcatRepresentation</td><td rowspan=1 colspan=1>h=Cat(bi(s(x)，....b4</td><td></td><td></td></tr><tr><td rowspan=1 colspan=1>Classifier</td><td rowspan=1 colspan=4>Linear(class_num)Softmax()</td></tr></table>

TABLE III HYPERPARAMETERS FOR MSDAN TRAINING.   

<table><tr><td rowspan=1 colspan=1>Hyperparameter</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>Input shape</td><td rowspan=1 colspan=1>[3,2400]</td></tr><tr><td rowspan=1 colspan=1>Batch size</td><td rowspan=1 colspan=1>64</td></tr><tr><td rowspan=1 colspan=1>Max epoch</td><td rowspan=1 colspan=1>50</td></tr><tr><td rowspan=1 colspan=1>Learningrate</td><td rowspan=1 colspan=1>1e-3</td></tr><tr><td rowspan=1 colspan=1>Weightdecay</td><td rowspan=1 colspan=1>1e-3</td></tr><tr><td rowspan=1 colspan=1>Balanced factorβ</td><td rowspan=1 colspan=1>1.0</td></tr><tr><td rowspan=1 colspan=1>Trade-off factor入</td><td rowspan=1 colspan=1>0.05</td></tr><tr><td rowspan=1 colspan=1>Gaussian noise std o</td><td rowspan=1 colspan=1>0.01</td></tr></table>

In addition, we found that all methods were slightly less accurate in scenario C than in the other two, which may be due to the greater domain shift associated with the greater differences in working conditions.

2) Feature Visualization: The concatenated representations in MSDAN are viewed as learned deep features, which should be domain-invariant but category discriminative. That is, the model should be aware of fault modes, but rarely affected by changes in operating conditions. The low-dimensional embeddings of the learned features are obtained through t-distributed stochastic neighbor embedding (t-SNE) and colored according to the fault types and domains, respectively, as shown in Fig 4. Fault samples of the same type are clustered with each other, while different types are separable from each other. Even samples from different domains show this similar distribution, which explains the powerful across-domain generalization ability of MSDAN from the perspective of feature distribution. This further validates the effectiveness of the proposed method for cross-domain fault diagnosis.

![](images/d6dbd1a41b90c0316b8e0923b8f81e5a0ca8596813b3f36f60780d277e7cd597.jpg)  
Figure 3. Cross-domain fault diagnosis results comparison.

# IV. CONCLUSION

To improve the cross-domain fault diagnosis of rotating machines, this research proposed a multi-scale domain adaption network and its implementation for fault diagnosis. By constructing a multi-branch feature learning structure, MSDAN is able to extract multi-scale representations from vibration signals and implement multi-scale domain adaptation based on them. In addition, we proposed a CoMMD for simultaneous evaluation of marginal distribution distance and conditional distribution distance among multi-scale representations by combining the MMD and CMMD metrics. Thereby, our proposed MSDAN-based fault diagnosis method can obtain better generalization in cross-domain scenarios. A case study on experimental bearing datasets under multiple working conditions fully validates its effectiveness and superiority.

![](images/0d02397d79a51ad6d86c085206645ba5a523abe4ff0c9e22a7631045fe9162f8.jpg)  
Figure 4. Visualization of features learned via MSDAN that colored with (a) fault modes, (b) domains.

# ACKNOWLEDGMENT

This work was supported by the National Natural Science Foundation of China (No. 52075095), and the Postgraduate Research & Practice Innovation Program of Jiangsu Province (grant number: KYCX21 0082).

# REFERENCES

[1] D.-T. Hoang and H.-J. Kang, “A survey on Deep Learning based bearing fault diagnosis,” Neurocomputing, vol. 335, pp. 327–335, Mar. 2019.   
[2] Y. Ding, J. Zhuang, P. Ding, and M. Jia, “Self-supervised pretraining via contrast learning for intelligent incipient fault detection of bearings,” Rel. Eng. Syst. Saf., vol. 218, p. 108126, Feb. 2022.   
[3] X. Zhao, M. Jia, P. Ding, C. Yang, D. She, and Z. Liu, “Intelligent Fault Diagnosis of Multichannel Motor–Rotor System Based on Multimanifold Deep Extreme Learning Machine,” IEEE/ASME Trans. Mechatron., vol. 25, no. 5, pp. 2177–2187, Oct. 2020.   
[4] M. Zhao, S. Zhong, X. Fu, B. Tang, S. Dong, and M. Pecht, “Deep Residual Networks With Adaptively Parametric Rectifier Linear Units for Fault Diagnosis,” IEEE Trans. Ind. Electron., vol. 68, no. 3, pp. 2587–2597, Mar. 2021.   
[5] H. Shao, M. Xia, G. Han, Y. Zhang, and J. Wan, “Intelligent Fault Diagnosis of Rotor-Bearing System Under Varying Working Conditions With Modified Transfer Convolutional Neural Network and Thermal Images,” IEEE Trans. Ind. Inf., vol. 17, no. 5, pp. 3488–3496, May 2021.   
[6] H. Jiang, H. Wang, W. Hu, D. Kakde, and A. Chaudhuri, “Fast Incremental SVDD Learning Algorithm with the Gaussian Kernel,” Proc. AAAI Conf. Artif. Intell., vol. 33, no. 01, pp. 3991–3998, Jul. 2019.   
[7] C. Wu, P. Jiang, C. Ding, F. Feng, and T. Chen, “Intelligent fault diagnosis of rotating machinery based on one-dimensional convolutional neural network,” Computers in Industry, vol. 108, pp. 53–61, Jun. 2019.   
[8] H. Zhao, S. Sun, and B. Jin, “Sequential Fault Diagnosis Based on LSTM Neural Network,” IEEE Access, vol. 6, pp. 12 929–12 939, 2018.   
[9] X. Chen, B. Zhang, and D. Gao, “Bearing fault diagnosis base on multiscale CNN and LSTM model,” J Intell Manuf, vol. 32, no. 4, pp. 971– 987, Apr. 2021.   
[10] H. Shao, M. Xia, J. Wan, and C. W. de Silva, “Modified Stacked Autoencoder Using Adaptive Morlet Wavelet for Intelligent Fault Diagnosis of Rotating Machinery,” IEEE/ASME Trans. Mechatron., vol. 27, no. 1, pp. 24–33, Feb. 2022.   
[11] X. Li, Y. Yang, H. Shao, X. Zhong, J. Cheng, and J. Cheng, “Symplectic weighted sparse support matrix machine for gear fault diagnosis,” Measurement, vol. 168, p. 108392, Jan. 2021.   
[12] Y. Ding, M. Jia, Q. Miao, and Y. Cao, “A novel time–frequency Transformer based on self–attention mechanism and its application in fault diagnosis of rolling bearings,” Mech. Syst. Signal Process., vol. 168, p. 108616, Apr. 2022.   
[13] Z. Bao, J. Du, W. Zhang, J. Wang, T. Qiu, and Y. Cao, “A Transformer Model-Based Approach to Bearing Fault Diagnosis,” in Data Science, ser. Communications in Computer and Information Science, J. Zeng, P. Qin, W. Jing, X. Song, and Z. Lu, Eds. Singapore: Springer, 2021, pp. 65–79.   
[14] S. J. Pan and Q. Yang, “A survey on transfer learning,” IEEE Trans. Knowl. Data Eng., vol. 22, no. 10, pp. 1345–1359, 2010.   
[15] L. Wen, L. Gao, and X. Li, “A New Deep Transfer Learning Based on Sparse Auto-Encoder for Fault Diagnosis,” IEEE Trans. Syst. Man Cybern, Syst., vol. 49, no. 1, pp. 136–144, Jan. 2019.   
[16] Q. Qian, Y. Qin, Y. Wang, and F. Liu, “A new deep transfer learning network based on convolutional auto-encoder for mechanical fault diagnosis,” Measurement, vol. 178, p. 109352, Jun. 2021.   
[17] P. Zhu, S. Dong, X. Pan, X. Hu, and S. Zhu, “A simulation-data-driven subdomain adaptation adversarial transfer learning network for rolling element bearing fault diagnosis,” Meas. Sci. Technol., vol. 33, no. 7, p. 075101, 2022.   
[18] C. Zhao and W. Shen, “Dual adversarial network for cross-domain open set fault diagnosis,” Rel. Eng. Syst. Saf., vol. 221, p. 108358, May 2022.   
[19] W. Li, Z. Chen, and G. He, “A Novel Weighted Adversarial Transfer Network for Partial Domain Fault Diagnosis of Machinery,” IEEE Trans. Ind. Inform., vol. 17, no. 3, pp. 1753–1762, Mar. 2021.   
[20] S. Ben-David, J. Blitzer, K. Crammer, A. Kulesza, F. Pereira, and J. W. Vaughan, “A theory of learning from different domains,” Mach Learn, vol. 79, no. 1, pp. 151–175, May 2010.   
[21] Y. Zhu, F. Zhuang, J. Wang, J. Chen, Z. Shi, W. Wu, and Q. He, “Multi-representation adaptation network for cross-domain image classification,” Neural Netw., vol. 119, pp. 214–221, Nov. 2019.   
[22] Y. Zhu, F. Zhuang, J. Wang, G. Ke, J. Chen, J. Bian, H. Xiong, and Q. He, “Deep Subdomain Adaptation Network for Image Classification,” IEEE Trans. Neural Netw. Learn. Syst., pp. 1–10, 2020.   
[23] X. Zhang, F. X. Yu, S.-F. Chang, and S. Wang, “Deep Transfer Network: Unsupervised Domain Adaptation,” Mar. 2015.   
[24] M. Long, Y. Cao, J. Wang, and M. I. Jordan, “Learning transferable features with deep adaptation networks,” in 32nd International Conference on Machine Learning, ICML 2015, vol. 1, 2015, pp. 97–105.   
[25] Y. Ganin, E. Ustinova, H. Ajakan, P. Germain, H. Larochelle, F. Laviolette, M. Marchand, and V. Lempitsky, “Domain-adversarial training of neural networks,” Adv. Comput. Vis. Pattern Recognit., vol. 17, pp. 189–209, 2017.   
[26] Z. Chen, G. He, J. Li, Y. Liao, K. Gryllias, and W. Li, “Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery,” IEEE Trans. Instrum. Meas., vol. 69, no. 11, pp. 8702–8712, 2020.   
[27] M. Long, H. Zhu, J. Wang, and M. I. Jordan, “Deep transfer learning with joint adaptation networks,” in 34th International Conference on Machine Learning, ICML 2017, vol. 5, 2017, pp. 3470–3479.   
[28] T. Han, C. Liu, W. Yang, and D. Jiang, “Deep transfer network with joint distribution adaptation: A new intelligent fault diagnosis framework for industry application,” ISA Transactions, vol. 97, pp. 269–281, Feb. 2020.
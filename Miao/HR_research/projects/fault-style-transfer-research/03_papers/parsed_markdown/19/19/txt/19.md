# Dynamic Regulation Domain Adaptation Network for Cross Domain Bearing Fault Diagnosis

$1 ^ { \mathrm { s t } }$ Jiajun Zhong   
Artificial Intelligence Institute   
Hangzhou Dianzi University   
Hangzhou, China   
$2 ^ { \mathrm { n d } }$ Peng Lin\*   
Artificial Intelligence Institute   
Hangzhou Dianzi University   
Hangzhou, China   
penglin@hdu.edu.cn   
\*Corresponding author

Abstract—Domain adaptation is an effective approach to address the discrepancies in probability distributions between source and target domains. In this paper, we propose a Dynamic Regulation Domain Adaptation Network (DRDAN), which features a novel feature fusion module within the feature extraction phase. This module not only targeted high-level abstract features but also delved into capturing low-level detailed features. The integration of these two types of features allowed the network to harvest a richer and more comprehensive set of information, thereby providing robust support for the subsequent domain adaptation processes. In the feature alignment phase, DRDAN implemented a dynamic regulation strategy that accounted for both the variances in marginal distributions and the implications of conditional distributions. This facilitated a more precise and adaptable adjustment of feature distributions, ensuring accurate alignment between source and target domains. Our evaluation, conducted using a bearing database as the experimental dataset, affirms that DRDAN significantly bridged the domain gap and enhanced the classification accuracy of data in the target domain.

Index Terms—Domain adaptation, Feature fusion, Feature alignment Fault diagnosis

# I. INTRODUCTION

The fault detection process plays a pivotal role in ensuring the continuity and reliability of industrial equipment [1]. Due to the variability of industrial operational environments and the complexity of equipment operational states, the distribution of data frequently changes, presenting challenges to traditional fault detection methods based on supervised learning. In this context, the domain adaptation approach becomes particularly crucial, as it enables models to learn and transfer knowledge from different but related domains to adapt to the data distribution in the target domain. To address the inconsistency in data distribution under different load conditions, domain adaptation minimizes the distribution differences between the source domain (e.g., data collected under a set of specific load conditions) and the target domain (e.g., data collected during actual operation under varied load conditions) [2]. This enhances the generalization capability and practical applicability of detection algorithms. In addition to enhancing the accuracy of fault detection, this approach also reduces the reliance on a substantial volume of labeled data, which is of significant importance in the context of mechanical maintenance and failure prevention.

In Domain Adaptation, approaches can be broadly classified into two categories: feature distribution alignment and the learning of domain-invariant features. The goal of feature distribution alignment strategies is to generalize the model by reducing the disparity between the feature distributions of the source and target domains. Tzeng et al. [3] utilized the conventional maximum mean difference metric (MMD) on deep networks. Han et al. [4] introduced a deep transmission network (DTN) that incorporates joint distribution adaptation (JDA) through the integration of marginal maximum mean discrepancy (MMD) and conditional MMD. The experiments done on three real-world datasets demonstrate that the JDA-based DTN outperforms classic deep learning and migration learning algorithms in application scenarios with various operational working conditions, achieving stateof-the-art diagnostic outcomes. Furthermore, Qian et al. [5] adopted KL dispersion to align discrepancies in first-order and higher-order moments, while Wang et al. [6] utilized CORAL to reduce the distribution between source and target WCs by aligning second-order statistics. The objective of learning domain-invariant features is to uncover and extract characteristics that are consistently present across the source and target domains. This process involves identifying shared attributes that are unaffected by shifts between domains. The Domain Adversarial Neural Network (DANN) employs a domain discriminator tasked with differentiating samples from the source and target domains, striving to isolate features that are invariant to domain changes. Shi et al. [8] implemented an innovative approach by embedding an auxiliary classifier within the discriminator. This tactic significantly improves the utilization of labeling information, leading to heightened diagnostic precision with reduced amounts of training data. Li et al. [9] introduced an adversarial adaptation network predicated on knowledge mapping that has shown remarkable efficacy in the context of experimental bearing data. Presently, certain researchers are refining their methodologies by categorizing features as domain-invariant, aiming to further elevate the performance of their models.

In this paper, a dynamic regulated domain adaptation network (DRDAN) is designed to perform feature distribution alignment. the feature extraction network is equipped with a Feature Fusion Module (FFM) that adeptly merges high- and low-level features. To minimize the distribution discrepancies, we utilize MK-MMD for aligning the marginal distribution, and CORAL for aligning the covariance. Furthermore, we enhance the precision of our method by dynamically aligning both marginal and conditional distributions, thus further refining the process.

The contributions of this paper are highlighted as follows: (1) The proposed DRDAN introduces a feature fusion module capable of integrating high-level and low-level features. enabling robust and effective feature alignment across different domains. (2) a dynamic loss adjustment strategy is implemented in DRDAN. This method fine-tunes the alignment of both marginal and conditional distributions in a dynamic manner, ensuring the highest efficacy of feature alignment throughout the training process.

# II. METHODOLOGY

# A. Formulation of Domain Adaptation

In cross-domain fault detection domain adaptation, the following definitions are commonly used. A source domain $D _ { s } = \{ ( x _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { n _ { s } }$ with $n _ { s }$ labeled data samples $( y _ { i } ^ { s } \subset \mathbb { R } ^ { c }$ is an one-hot vector indicating the label onumber of classes), and the target domain $\boldsymbol { x } _ { i } ^ { s }$ $c$ $D _ { t } \mathbf { \bar { \Pi } } = \{ ( x _ { i } ^ { t } , y _ { i } ^ { t } ) \} _ { i = 1 } ^ { n _ { t } }$ with $n _ { t }$ unlabelled data samples. Source domain and target domain have the same feature space and category space $( x _ { s } ~ = ~ x _ { t } , y _ { s } ~ = ~ y _ { t } )$ , but the joint distribution is different $\left( p _ { s } \left( x , y \right) \right. \left. \neq p _ { t } \left( x , y \right) \right)$ .Domain adaptation aims to learn a unified feature space to reduce the difference between the distributions of the source and target domains, allowing us to learn the predictive function $f \left( x \right)$ of the target domain from the knowledge of the source domain. The representation of domain adaptation based on domain distribution alignment can be defined as follows:

$$
f ^ { * } = \underset { f \subset \mathcal { H } } { a r g m i n } \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } l \left( f \left( x _ { i } \right) , y _ { i } \right) + \lambda R ( T ( D _ { s } , D _ { t } ) )
$$

where $R \left( \cdot , \cdot \right)$ donates the Distributional variance metric, and $T$ is the feature transformation function, $T$ is the feature transformation function, which is obtained by decreasing the distribution variance metric during network training to minimize the variance of the transformed distribution.l $( \cdot , \cdot )$ is the cross-entropy loss function (classification loss), $\mathcal { \lambda }$ is is the tradeoff parameter of the domain adaptation loss and the classification loss.

One of the primary methods for domain adaptation is aligning domain distributions, with the most crucial aspect being the distribution variance metric. Various metrics include Maximum Mean Discrepancy [10], Correlation Alignment [11], etc. Among them, MMD can be essentially understood as the difference between the means of two distributions mapped into Hilbert space, defined as follows:

$$
d _ { m m d } \left( p , q \right) = \left. E _ { p } [ \phi \left( x \right) ] - E _ { q } [ \phi ( x ) ] \right. _ { \mathcal { H } } ^ { 2 }
$$

where $\mathcal { H }$ denotes the reproducible Hilbert space, $\mathsf { p }$ and $\mathbf { q }$ represent the two distributions, and $\phi$ denotes the map to the Hilbert space.If $\mathfrak { p }$ equal to q,then $d _ { \mathcal { H } } \left( p , q \right) = 0$ .

Correlation Alignment aims to align the second-order statistical features of the distribution, defined as follows:

$$
l _ { c o r a l } = \frac { 1 } { 4 d ^ { 2 } } \left. C _ { p } - C _ { q } \right. _ { F } ^ { 2 }
$$

where $C _ { p } , C _ { q }$ stands for the covariance matrix, and $d$ is often assigned to the number of neurons in the present layer of the network.

# B. Overall Architecture of the Proposed DRDAN

![](images/93ffc88122b6f01031f0c9e46e8a41393edbf304fd31c7fbfe1aa901ad994f86.jpg)  
Fig. 1: Proposed framework for the DRDAN.

![](images/3962baafe7c2033dc1988530490832c7096277cb0294773da0778cd3bc5d42ed.jpg)  
Fig. 2: Feature extraction network.

The general framework of our proposed method is shown in Fig. 1, which consists of a feature extraction network and domain adaptation network. As shown in the Fig. 2 the CNN network works as the feature extraction network $f \left( \cdot , \varphi \right) , \varphi$ is the parameters of the network, with the Feature Fusion Module (FFM) created to merge the second and last layers of the feature extraction network. Subsequently, softmax is employed as the classifier. The domain adaptation network has three layers that are linked to the feature extraction network. The first layer aligns the edge distributions initially, the second layer aligns the second-order statistical features, and the third layer executes dynamic alignment of the edge distributions and the conditional distributions. Then the individual losses’ contribution is dynamically evaluated.

# C. Feature Fusion Module

Typically, domain feature alignment occurs at the deeper layers of the network due to the heightened sensitivity of highlevel features at these levels to domain differences. However, low-level features are also affected by domain bias. Furthermore, in the case of one-dimensional time-series signals, the lower layers of the network typically consist of domaininvariant features, such as the fundamental shape of the signal (e.g., undulations, crests). On the other hand, the higher layers of the network consist of domain-relevant features, such as more abstract semantic characteristics like periodicity and signal dependence [12], [13]. By including specific lowlevel characteristics, the network is able to acquire common properties right from the start, resulting in advantageous distributional alignment. To address the aforementioned issue, we suggest implementing the feature fusion module, as depicted in Fig. 3.

![](images/44b722e59eb0a7cb543b9bdfad37c3f2b46e397b6a5e8ed033356086f3276742.jpg)  
Fig. 3: Feature fusion module.

The key is to use the gated mechanism to achieve the network adaptation selection of the useful parts of features in the low-level layers and filter out the noise, and then use the centered kernel alignment(CKA) [14] to decide the proportion of the low- and high-level features in the fusion features. The following is a description of this process :

$$
\begin{array} { r l r } & { } & { F = s i g m o i d ( w _ { f } \times f _ { l } + u _ { f } \times f _ { h } + b _ { f } ) } \\ & { } & { \hat { c _ { t } } = t a n h ( w _ { c } \times f _ { h } + u _ { c } \times F \times f _ { l } + b _ { c } ) } \\ & { } & { c _ { t } = ( 1 - C K A ) \times \hat { c _ { t } } + C K A \times f _ { h } } \end{array}
$$

# D. Dynamic Domain Adaptation

we use three-layer distribution alignment with MMD and CORAL in the first and second layers of the domain adaptation network, respectively. MMD is a first-order statistic of the distributions and focuses on the global distribution differences between the source and target domains, while CORAL align the second-order statistic of the covariance, which focuses on the internal covariance consistency of the domain. By combining these two methods, the domain differences between the source and target domains can be taken into account more comprehensively, by first aligning the marginal distributions.

The third layer considers both marginal and conditional distributions and the network dynamically and quantitatively performs the alignment of the marginal and conditional distributions. Which in turn allows the network to better align the domain distributions. Define them as losses as follows:

$$
\begin{array} { r } { \displaystyle { L _ { D D A } = ( 1 - \mu ) \left\| \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi ( x _ { i } ^ { s } ) - \frac { 1 } { n _ { t } } \sum _ { i = 1 } ^ { n _ { t } } \phi ( x _ { i } ) \right\| + } } \\ { \displaystyle { \mu \sum _ { c = 1 } ^ { c } \left\| \frac { 1 } { n _ { s } ^ { ( c ) } } \sum _ { x _ { i } ^ { s } \subset D _ { s } ^ { ( c ) } } \phi ( x _ { i } ^ { s } ) - \frac { 1 } { n _ { t } ^ { ( c ) } } \sum _ { x _ { i } ^ { t } \subset D _ { t } ^ { ( c ) } } \phi ( x _ { i } ^ { t } ) \right\| } } \end{array}
$$

$\mu$ is the dynamic importance evaluation index,as $\mu$ approaches 1, the feature distribution of the relevant classes in the domains gets more and more different. This causes the network to give more importance to the conditional distribution during training. On the other hand, when the value of $\mu$ approaches 0, the distribution between the domains becomes increasingly different, and the network will prioritize the marginal distribution. We utilised the wasserstein distance [15]to calculate $\mu$ . Wasserstein distance is a direct metric used in optimal transportation to measure the minimum average distance that must be traveled when a distribution moves into another distribution. We let The source domain samples in layer 3 as $x _ { s }$ , where a particular class of samples is $x _ { s } ^ { c }$ , similarly, the target domain has $x _ { t }$ and $\ v x _ { t } ^ { c }$ , and $w ( \cdot , \cdot )$ is Wasserstein distance.The formula for $\mu$ is:

$$
\mu = \frac { \sum _ { c = 1 } ^ { C } w ( x _ { s } ^ { c } , x _ { t } ^ { c } ) } { \sum _ { c = 1 } ^ { C } w ( x _ { s } ^ { c } , x _ { t } ^ { c } ) + w ( x _ { s } , x _ { t } ) }
$$

The significance of various migration losses fluctuates during each iteration of training and while the model is handling different tasks, hence the design of a dynamic domain adaptation network that can flexibly adjust is a crucial concern. The network’s losses can be stated in the following manner:

$$
L _ { D A } = ( 1 - \alpha - \beta ) L _ { M M D } + \alpha L _ { C O R A L } + \beta L _ { D D A }
$$

Where $\alpha$ and $\beta$ are coefficients for assessing importance, we utilize global distribution information and apply the $A -$ distance [16] as a fundamental metric to indirectly estimate their values. The $A -$ distance is defined as the hinge loss of constructing a linear classifier that distinguishes between the two data domains. Based on whether the data came from the source domain or the target domain, a classifier was built to classify the features binary, and the maximum hinge loss was calculated as the $A -$ distance. When training the network, a greater $A -$ distance indicates a greater difference in distributions. For the source domain, set the samples to $x _ { s }$ , and for the target domain, set them to $x _ { t }$ . Subsequently, denote the $A -$ distance of the MMD loss in the initial layer of the domain adaptation network as $d _ { M M D } = d _ { A } ( x _ { s } , x _ { t } )$ . CORAL and DDA exhibit similarities. Lastly, employ the subsequent equations for $\alpha$ and $\beta$ :

$$
\begin{array} { c } { \alpha = \frac { d _ { C O R A L } } { d _ { M M D } + d _ { C O R A L } + d _ { D D A } } } \\ { \beta = \frac { d _ { D D A } } { d _ { M M D } + d _ { C O R A L } + d _ { D D A } } } \end{array}
$$

# E. Optimization of DRDAN

DRDAN optimizes four loss functions. Here, $L _ { c e }$ represents the categorical cross-entropy loss, $L _ { M M D }$ denotes the firstorder statistical alignment loss in the first layer of the domain adaptation network, ${ \cal L } _ { C O R A L }$ represents the second-order statistical alignment loss in the second layer, $L _ { D D A }$ stands for the dynamic alignment loss in the third layer. The final optimization objective is as follows:

$$
\jmath = L _ { c e } + ( 1 - \alpha - \beta ) L _ { M M D } + \alpha L _ { C O R A L } + \beta L _ { D D A }
$$

Let $\theta _ { f }$ and $\theta _ { d }$ be the parameters of the feature extraction network and domain adaptation network respectively. Therefore, the network optimization problem can be formulated as:

$$
\begin{array} { r } { \jmath ( \theta _ { f } , \theta _ { d } ) = m i n ( L _ { c e } ( \theta _ { f } ) + ( 1 - \alpha - \beta ) L _ { M M D } ( \theta _ { f } , \theta _ { d } ) + } \\ { \alpha L _ { C O R A L } ( \theta _ { f } , \theta _ { d } ) + \beta L _ { D D A } ( \theta _ { f } , \theta _ { d } ) ) \ / } \end{array}
$$

# III. SIMULATION AND ANALYSIS

# A. Dataset Description and Experimental Setup

The dataset included in this section is a publicly accessible dataset sourced from the Case Western Reserve University (CWRU) Bearing Data Center. The sample frequency is 12 kHz and the faults are classified into three categories based on their location: Inner Race, Outer Race, and Rolling Body problems. Each fault type is characterized by three distinct fault diameters: 0.007 inch, 0.014 inch, and 0.021 inch. These diameters correspond to varying levels of fault damage. Additionally, there is a category for the usual scenario, resulting in a total of 10 fault types. According to the four different loads, four data sets were constructed: data A, data B, data C, and data D. The experimental setup on the CWRU dataset is shown in Table I.

TABLE I: experimental setup   

<table><tr><td rowspan=1 colspan=1>Source domain</td><td rowspan=1 colspan=1>Target domain</td><td rowspan=1 colspan=1>Task</td></tr><tr><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>data_B</td><td rowspan=1 colspan=1>TW1</td></tr><tr><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>data_C</td><td rowspan=1 colspan=1>TW2</td></tr><tr><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>TW3</td></tr><tr><td rowspan=1 colspan=1>data_B</td><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>TW4</td></tr><tr><td rowspan=3 colspan=1>data_Bdata_Bdata_C</td><td rowspan=1 colspan=1>data_C</td><td rowspan=1 colspan=1>TW5</td></tr><tr><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>TW6</td></tr><tr><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>TW7</td></tr><tr><td rowspan=1 colspan=1>data_C</td><td rowspan=1 colspan=1>data_B</td><td rowspan=1 colspan=1>TW8</td></tr><tr><td rowspan=1 colspan=1>data_C</td><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>TW9</td></tr><tr><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>data_A</td><td rowspan=1 colspan=1>TW10</td></tr><tr><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>data_B</td><td rowspan=1 colspan=1>TW11</td></tr><tr><td rowspan=1 colspan=1>data_D</td><td rowspan=1 colspan=1>data_C</td><td rowspan=1 colspan=1>TW12</td></tr></table>

The optimizer of the network adopts the gradient descent method ( SGD ), the initial learning rate is set to 0.01, and the epochs are uniformly set to 70. It should be noted that this experiment uses a phased and learning rate exponential decay strategy. The phased refers to the convolutional layer using the learning rate exponential decay strategy, and the learning rate of the fully connected layer and the classification layer remains unchanged. The exponential decay of the learning rate means that the learning rate is adjusted according to the exponential rule after each epoch, our experiment is set to $l r \stackrel { - } { = } ( l r \div ( 1 + 1 0 \times ( e p o c h - \stackrel { . } { 1 } ) ) ) ^ { \frac { 3 } { 4 } }$ ,and $l r$ represents the learning rate.

For our comparative experimental analysis, we selected three models with distinct features and characteristics.

(1)The Deep Adaptation Network (DAN) [17]: The measure is incorporated into the classifier by embedding MK-MMD into the first three layers of the feature extraction network.

(2)The Dynamic Adversarial Adaptation Network (DAAN) [18]: This model presents a dynamic adversarial adaptation network that specifically aims to learn features that are invariant across different domains.

(3)Manifold Embedded Distribution Alignment (MEDA) [16]: It is a metric method that aims to dynamically modify the weights of edge distribution and conditional distribution by learning an ideal adaptive factor.

# B. Results of DRDAN on CWRU Dataset

The precise outcomes are displayed in Table II, where the most measured criterion is accuracy, and each task’s top performance is denoted in bold. As can be shown, our suggested DRDAN outperforms other models on the WCRU dataset for every job with the exception of TW11, and it attains $100 \%$ accuracy on TW5 and TW9. Compared to other models, the performance is noticeably better on tasks like TW1, TW3, TW8, and TW10 that have substantial domain distribution disparities. This indicates DRDAN has very strong performance and discriminative performance. It is also clear from the comparison of DAN and MEDA that taking into account both marginal and conditional distributions is preferable.

To provide a clear comparison of the migration performance and discriminative properties of the models, 30 samples per class are selected for presentation with t-SNE. The classification performance is shown in Fig. 4, all models except MEDA and DRDAN show confusion, i.e., the features of various classes are intertwined, which indicates that the model discriminability is poor and the classification ability is limited. As far as the migration performance is concerned, all except DRDAN show the situation that the features of the same class in the source and target domains do not overlap well together, which indicates that the model has limited migration capability. On the other hand, the aggregation of categories and category spacing of DRDAN are significantly improved and perform well compared to the other models.

# IV. CONCLUSION

An end-to-end DRDAN has been proposed for domain adaptation tasks. The DRDAN framework is composed of two principal components: a feature fusion module, which combines high- and low-level features to ensure feature alignment; and a dynamic loss adjustment strategy, which meticulously refines the alignment of distributions within a three-layer network. Following a comprehensive experimental evaluation on the CWRU dataset, DRDAN demonstrated exceptional migration and discriminative capacities when compared with other competing methodologies. These results demonstrate the efficacy and potential of our proposed approach in addressing the challenges of domain adaptation tasks.

# REFERENCES

[1] Yao, Siya, et al. ”A survey of transfer learning for machinery diagnostics and prognostics.” Artificial Intelligence Review 56.4 (2023): 2871-2922.   
[2] Zhou, Han, et al. ”Incremental learning and conditional drift adaptation for nonstationary industrial process fault diagnosis.” IEEE Transactions on Industrial Informatics 19.4 (2022): 5935-5944.   
[3] Tzeng, Eric , et al. ”Deep Domain Confusion: Maximizing for Domain Invariance.” Computer Science (2014).   
[4] Han, Te, et al. ”Deep transfer network with joint distribution adaptation: A new intelligent fault diagnosis framework for industry application.” ISA transactions 97 (2020): 269-281.   
[5] Qian, Weiwei, Shunming Li, and ${ \ast } { \ast } _ { \mathrm { r u i } }$ Wang. ”A new transfer learning method and its application on rotating machine fault diagnosis under variant working conditions.” Ieee Access 6 (2018): 69907-69917.   
[6] Wang, \*\*aoxia, Haibo He, and Lusi Li. ”A hierarchical deep domain adaptation approach for fault diagnosis of power plant thermal system.” IEEE Transactions on Industrial Informatics 15.9 (2019): 5139-5148.   
[7] Ganin, Yaroslav, et al. ”Domain-adversarial training of neural networks.” Journal of machine learning research 17.59 (2016): 1-35.   
[8] Shi, Zhen, et al. ”A novel multitask adversarial network via redundant lifting for multicomponent intelligent fault detection under sharp speed variation.” IEEE Transactions on Instrumentation and Measurement 70 (2021): 1-10.   
[9] Cai, Ruichu, et al. ”Learning disentangled semantic representation for domain adaptation.” IJCAI: proceedings of the conference. Vol. 2019. NIH Public Access, 2019.   
[10] Gretton, Arthur, et al. ”A kernel two-sample test.” The Journal of Machine Learning Research 13.1 (2012): 723-773.   
[11] Sun, Baochen, Jiashi Feng, and Kate Saenko. ”Return of frustratingly easy domain adaptation.” Proceedings of the AAAI conference on artificial intelligence. Vol. 30. No. 1. 2016.   
[12] Fawaz, Hassan Ismail. ”Deep learning for time series classification.” arxiv preprint arxiv:2010.00567 (2020).   
[13] Yang, Yan, et al. ”Deep ADMM-Net for compressive sensing MRI.” Proceedings of the 30th international conference on neural information processing systems. 2016.   
[14] Kornblith, Simon, et al. ”Similarity of neural network representations revisited.” International conference on machine learning. PMLR, 2019.   
[15] Panaretos, V.M., Zemel, Y., 2019. Statistical aspects of wasserstein distances. Annual review of statistics and its application 6, 405–431.   
[16] Wang, J., Feng, W., Chen, Y., Yu, H., Huang, M., Yu, P.S., 2018. Visual domain adaptation with manifold embedded distribution alignment,in: Proceedings of the 26th ACM international conference on Multimedia, pp. 402–410.   
[17] Long, M., Cao, Y., Wang, J., Jordan, M., 2015. Learning transferable features with deep adaptation networks, in: International conference on machine learning, PMLR. pp. 97–105.   
[18] Yu, C., Wang, J., Chen, Y., Huang, M., 2019a. Transfer learning with dynamic adversarial adaptation network, in: 2019 IEEE international conference on data mining (ICDM), IEEE. pp. 778–786.

TABLE II: Accuracy $( \% )$ using all methods for CWRU dataset   

<table><tr><td>Task</td><td>TW1</td><td>TW2</td><td>TW3</td><td>TW4</td><td>TW5</td><td>TW6</td><td>TW7</td><td>TW8</td><td>TW9</td><td>TW10</td><td>TW11</td><td>TW12</td><td>Avg</td></tr><tr><td>DAN</td><td>85.62</td><td>75.38</td><td>73.12</td><td>96.88</td><td>91.12</td><td>98.25</td><td>80.38</td><td>87.75</td><td>98.75</td><td>72.5</td><td>72</td><td>95.62</td><td>85.61</td></tr><tr><td>DAAN</td><td>83.62</td><td>80.88</td><td>68.75</td><td>87.75</td><td>92</td><td>91</td><td>83.87</td><td>89.62</td><td>98.75</td><td>72.62</td><td>79.75</td><td>81</td><td>84.13</td></tr><tr><td>MEDA</td><td>95.15</td><td>94.88</td><td>73</td><td>97.87</td><td>100</td><td>99.8</td><td>89.88</td><td>94.12</td><td>99.8</td><td>81</td><td>78.62</td><td>99.25</td><td>91.94</td></tr><tr><td>DRDAN</td><td>98.5</td><td>99.75</td><td>88.88</td><td>99.5</td><td>100</td><td>99.8</td><td>91</td><td>98.88</td><td>100</td><td>88.12</td><td>79</td><td>99.75</td><td>95.26</td></tr></table>

![](images/484863535e4d233e9d2c831502bb4746a092e81e238916683b6645dd28ed64a6.jpg)  
Fig. 4: Feature visualization of the TW2 testing results.
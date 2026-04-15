# Multi-scale Attention Convolution Subdomain Adaption Network for Cross-domain Fault Diagnosis of Machine

Zongliang Xie   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
zlxie2021@163.com   
Jinglong Chen   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
jlstrive@163.com

Abstract—Transfer learning method represented by domain adaptation has achieved great success in cross-domain fault diagnosis of machine. However, there are still some issues to be addressed to further improve diagnostic performance. First, most existing methods extract features from a single scale, which may lose useful multi-scale feature information from vibration signals. Second, most of the existing methods majorly align the source and target distributions from a global perspective to reduce distribution discrepancy across domains, which ignores the relationship of the corresponding subdomains from the same category in different domains and leads to unsatisfying transfer learning results. To solve these issues, a multi-scale attention convolution subdomain adaption network is proposed for mechanical fault diagnosis under cross-domain conditions. Firstly, a multi-scale attention convolution block is built to extract and adaptively fuse multi-scale fault features. Secondly, the local maximum mean discrepancy metric is introduced to align the subdomain distributions of the source and target domains. The proposed method is evaluated based on six different transfer diagnostic tasks under variable speeds in case study, and the experimental results verify its adaptability and advantage over other advanced methods.

Keywords—fault diagnosis, unsupervised domain adaption, multi-scale feature, attention mechanism, subdomain adaptation

# I. INTRODUCTION

Rotating machinery is essential in modern industry, which usually operates in complex and harsh working environments (such as high speed, heavy load, variable working conditions, etc.). Under long-term operation, the key components of rotating machinery (such as bearings, etc.) inevitably suffer deterioration or failure, which will lead to machinery downtime, economic losses and even cause safety risks. Thus, accurately detecting the fault of rotating machinery is vital to guarantee its reliable and safe operation.

Recently, data-driven intelligent methods have gained huge success in mechanical fault diagnosis. In particular, deep learning has received widespread attention owing to the strong feature learning capacity and non-dependence on experts and prior knowledge. Xue et al. developed a double-stream convolution neural network (CNN) with feature fusion mechanism, then obtained reliable diagnosis performance for rolling bearings [1]. Zhang et al. put forward an intelligent diagnostic method based on recurrent neural network (RNN) for rotating machinery [2]. In addition, other classic deep learning methods, e.g. auto-encoder, transformer, etc., have also been widely adopted and gained satisfactory results in mechanical fault diagnosis. Most traditional deep learning methods follow two main assumptions: 1) abundant labeled training data are available; 2) the training samples (source domain) and test samples (target domains) follow identical data distribution. However, the above assumptions are not always held in practice. First, it’s difficult, costly, and time-consuming to acquire massive labeled data in real-world industrial scenarios. Moreover, rotating machinery usually works under variable operating conditions in engineering environment, and the collected data will inevitably cause distribution deviation. Therefore, traditional deep learning models trained in a certain domain can’t generalize well when applied to a new domain, leading to poor diagnostic results.

Transfer learning is developed to tackle the aforementioned issues, which can apply knowledge learned in one domain (the source domain) to a different but related domain (the target domain). unsupervised domain adaptation (UDA) is an essential branch of transfer learning, which can reduce the distribution discrepancy across domains. Classical UDA method includes feature alignment based UDA method, e.g. maximum mean discrepancy (MMD), correlation alignment (Coral), etc., and adversarial learning based UDA method, e.g. domain adversarial neural network (DANN) [3]. Feature alignment based UDA methods adopt a shared feature extractor to map instances from different domains to a feature space and then reduce the distribution discrepancy with various moment matching techniques. Adversarial learning based UDA method reduces the distribution discrepancy based on an extra domain discriminator. Li et al. developed a transfer diagnosis method for bearing, that combines CNN and MMD [4]. Liu et al. developed a transfer learning approach with adversarial domain adaptive learning to reduce distribution discrepancy and identify fault of gas turbine rotors [5]. Although the existing methods have achieved certain success, there are still some issues to be tackled and further enhance the cross-domain diagnosis performance: 1) The vibration signal of rotating machinery presents complex patterns due to the change of working conditions. Most singlescale designed convolutional networks cannot effectively learn multi-scale feature representations, and extract discriminative features for fault diagnosis. 2) Most existing studies majorly align the source and target distributions from a global perspective and overlook the relationships of the subdomains (samples from the same category in two domains), which may lead to the overlap of classification boundaries of different subdomains and result in misclassification.

To address the aforementioned issues, a multi-scale attention convolution subdomain adaption network (MACSAN) for cross-domain fault diagnosis of machine. The major contributions of the work are summarized below:

1) A multi-scale attention convolutional (MAC) block is designed, which mainly consists of a multi-scale convolution layer and an efficient channel attention module, to learn fault feature information of different scales from vibration signals under different operating conditions, then adaptively fuse multiscale feature information.

2) The local maximum mean discrepancy (LMMD) metric is constructed to learn and utilize fine-grained information in the source and target domains and align the corresponding subdomain distributions, so as to obtain better generalization capacity for cross-domain fault diagnosis.

The rest of the article is arranged as follows: An introduction to MACSAN is given in detail in 6HFWLRQ ჟ. In 6HFWLRQრ, a case study is conducted. Then, 6HFWLRQსgives the conclusion of this work.

# II. MULTI-SCALE ATTENTION CONVOLUTION SUBDOMAINADAPTION NETWORK

# A. Problem Definition of UDA

In a common UDA task, there is a source domain $D _ { s } = \{ ( x _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { n _ { s } }$ containing $n _ { s }$ labeled samples and a target domain $D _ { s } = \{ ( x _ { i } ^ { s } ) \} _ { i = 1 } ^ { n _ { t } }$ with $n _ { t }$ unlabeled samples, the label space remains unchanged for both domains. $D _ { s }$ and $D _ { t }$ follow different probability distributions, i.e. $P$ and $\mathcal { Q }$ . The aim is to build a model $f ( \cdot )$ and apply it in target domain to identify the unlabeled samples $x$ :

$$
{ \hat { y } } = f ( x )
$$

where $\hat { y }$ is the perdition results. UDA aims to minimize the target risk $ { \varepsilon } _ { t } ( f )$ with the supervision of source data:

$$
\varepsilon _ { t } ( f ) = \operatorname* { P r } _ { ( x , y ) \sim Q } [ f ( x ) \neq y ]
$$

Generally, the total loss for a UDA task is denoted as follows:

$$
L = L _ { c l s } + \lambda L _ { { \scriptscriptstyle U D A } }
$$

where $L _ { c l s }$ is the classification loss in source domain as shown in Eq. (4). $L _ { U D A }$ is the domain adaption loss to reduce

domain distribution discrepancy. $\lambda$ is a trade-off parameter.

$$
L _ { c l c } = \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } J _ { c e } ( \hat { y } _ { i } ^ { s } , y _ { i } ^ { s } )
$$

where $J _ { c e } ( \cdot , \cdot )$ is cross-entropy loss. $\hat { y } _ { i } ^ { s }$ and $y _ { i } ^ { s }$ are the predicted and real labels of the $i .$ -th sample in source domain.

# B. Details of the Proposed MACSAN

MACSAN is aimed at learning discriminative and domaininvariant features to realize accurate fault transfer diagnosis. Table პ and Fig. 1 give the structure of MACSAN in detail, MACSAN mainly comprises a shared feature extractor, a classifier. The LMMD metric is constructed to achieve domain adaption.

TABLE I. STRUCTURE OF MACSAN. (OC: OUTPUT CHANNEL, KS: KERNEL SIZE, S: STRIDE, PD: PADDING, NC: NUMBER OF FAULT CLASSES)   

<table><tr><td rowspan=1 colspan=1>Components</td><td rowspan=1 colspan=1>Layersymbol</td><td rowspan=1 colspan=1>Operation</td><td rowspan=1 colspan=1>Outputfeaturesize</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>Input</td><td rowspan=1 colspan=1>=</td><td rowspan=1 colspan=1>1×2048</td></tr><tr><td rowspan=7 colspan=1>Shared featureextractor</td><td rowspan=1 colspan=1>CB</td><td rowspan=1 colspan=1>Convld(oc=4,ks=15,s=4,pd=7)-BN-Relu-Maxpoolingld (ks=2,s=2)</td><td rowspan=1 colspan=1>4×256</td></tr><tr><td rowspan=2 colspan=1>MACblock 1</td><td rowspan=1 colspan=1>Conv1d(oc=4,=3,2,pd=1)-BN-ReluConvld(oc=4,ks=5, s=2,pd=2)-BN-ReluConv1d(oc=4, ks=7,s=2,pd=3)-BN-ReluConvld(oc=4,ks=9,s=2,pd=4)-BN-Relu</td><td rowspan=1 colspan=1>16×128</td></tr><tr><td rowspan=1 colspan=1>ECA module-Maxpoolingld(ks=2,s=2)</td><td rowspan=1 colspan=1>16×64</td></tr><tr><td rowspan=2 colspan=1>MACblock 2</td><td rowspan=1 colspan=1>Convld(oc=8,ks=3,s=2,pd=1)-BN-ReluConv1d(oc=8,ks=5,s=2,pd=2)-BN-ReluConv1d(oc=8,ks=7,s2,pd=3)-BN-ReluConvld(oc=8,ks=9, s=2,pd=4)-BN-Relu</td><td rowspan=1 colspan=1>32×32</td></tr><tr><td rowspan=1 colspan=1>ECA module-Maxpoolingld(ks=2,s=2)</td><td rowspan=1 colspan=1>32×16</td></tr><tr><td rowspan=2 colspan=1>MACblock 3</td><td rowspan=1 colspan=1>Convld(oc=16,ks=3,=2,pd=1)-BN-ReluConvld(oc=16,ks=5,s=2,pd=2)-BN-ReluConvld(oc=16,ks=7,=2,pd=3)-BN-ReluConvld(oc=16,ks=9,s=2,pd=4)-BN-Relu</td><td rowspan=1 colspan=1>64×8</td></tr><tr><td rowspan=1 colspan=1>ECA module-Maxpoolld(ks=2,s=2)</td><td rowspan=1 colspan=1>64×4</td></tr><tr><td rowspan=1 colspan=1>Classifier</td><td rowspan=1 colspan=1>FC</td><td rowspan=1 colspan=1>Flatten-Linear(nc)-softmax()</td><td rowspan=1 colspan=1>nc</td></tr></table>

![](images/82a516617c82c406ce4ab193193ba17b2ac08ef7a7ab0a48675d1c6a0cf3d234.jpg)  
Fig. 1. Overall architecture of the proposed MACSAN.

1) Shared feature extractor: A shared feature extractor is built to learn deep fault features from the vibrational data. It is mainly composed of a convolution block (CB), and three multiscale attention convolution (MAC) blocks. The CB contains a convolution layer, a batch normalization (BN) layer, a Relu activation layer, and a max pooling layer. It is first used to learn some shallow features from the vibration data. Subsequently, three MAC blocks are built to adaptively extract and fuse multiscale features from vibration data from different operation conditions. Each MAC block contains a multi-scale convolution layer and an efficient channel attention (ECA) module [6]. The multi-scale convolution layer contains four branches with kernels of multiple sizes (the kernel sizes are set to 3, 5, 7, and 9) to learn multi-scale features. Subsequently, the learned multiscale features are concatenated, then processed by the ECA module for adaptive fusion to focus on useful features. The structure of ECA module can be seen in Fig. 1. Let $\boldsymbol { x } \in \mathbb { R } ^ { C \times W }$ be the input for the ECA module. First, the global average pooling (GAP) layer obtains the global spatial information of each channel as: $z = f _ { G A P } ( x )$ , where $f _ { G A P }$ is the global average pooling operation, $\boldsymbol { z } \in \mathbb { R } ^ { C \times 1 }$ is a scalar. Afterward, a convolution and a sigmoid activation layer are constructed to learn the channel-wise attention weight vector $w = f _ { s i g } f _ { c o n } ( z )$ , $f _ { c o n v }$ is the convolution operation, $f _ { s i g }$ is the sigmoid function, $\boldsymbol { w } \in \mathbb { R } ^ { C \times 1 }$ . Finally, the output is $y = x \otimes w$ , $\otimes$ is the elementwise multiplication.

Let $G _ { s }$ be the shared feature extractor, $X _ { s } = \{ x _ { i } ^ { s } \} _ { i = 1 } ^ { n _ { s } }$ and $X _ { t } = \{ x _ { j } ^ { t } \} _ { j = 1 } ^ { n _ { t } }$ be the sample set from source and target domains, $H _ { s } = G _ { s } ( \boldsymbol { X } _ { s } )$ and $H _ { t } = G _ { t } ( X _ { t } )$ are the learned features from $X _ { s }$ and $X _ { t }$ , where $H _ { s } = \{ h _ { i } ^ { s } \} _ { i = 1 } ^ { n _ { s } }$ and $H _ { t } = \{ h _ { j } ^ { t } \} _ { j = 1 } ^ { n _ { t } }$ .

2) Classifier: In UDA, the classifier is trained based on the labeled samples from the source domain to minimize the classification loss and guarantee the classification accuracy. After the shared feature extractor is trained to learn domaininvariant features, the classifier can be applied to the target domain. In the proposed MACSAN, the classifier comprises a linear layer and a softmax layer. Let $G _ { _ c }$ denote classifier, the prediction result for an instance $x$ is $\hat { y } = G _ { c } ( h )$ , where $h = G _ { s } \left( x \right)$ is the extracted feature from $G _ { s } .$ The loss function of the classifier is Cross-entropy loss.

3) LMMD: In UDA, MMD is commonly used to measure the discrepancy. Usually, the extracted features from feature extractor are utilized to construct the domain discrepancy metric, which can be expressed as:

$$
L _ { m m d } \left( H _ { s } , H _ { t } \right) = \left\| \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi \big ( h _ { i } ^ { s } \big ) - \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } \phi \big ( h _ { j } ^ { t } \big ) \right\| _ { \mathcal { H } } ^ { 2 }
$$

where $H _ { s }$ and $H _ { t }$ are the extracted features of the source and target samples from the shared feature extractor . $\mathcal { H }$ denotes the reproducing kernel Hilbert space (RKHS). $\phi ( \cdot )$ denotes a feature mapping function from the raw sample to RKHS. The model can improve the ability to learn domain-invariant features via minimizing this metric. However, most MMD-based or adversarial learning based UDA methods mainly align the global distributions of source and target domains, which ignores the relationship of corresponding subdomains with the same class and will lose fine-grained information.

Therefore, we adopt the LMMD [7], which considers the weights of the samples according to their class information, to measure the corresponding subdomain discrepancies of the source and target domain in RKHS. Also, features extracted from the shared feature extractor are utilized to construct LMMD metric:

$$
L _ { l m m d } \left( H _ { s } , H _ { t } \right) = \frac { 1 } { C } \sum _ { c = 1 } ^ { C } \left\| \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } w _ { i } ^ { s c } \phi \left( h _ { i } ^ { s } \right) - \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } w _ { j } ^ { t c } \phi \left( h _ { j } ^ { t } \right) \right\| _ { \mathcal { H } } ^ { 2 }
$$

where $C$ represents category number. $w _ { i } ^ { s c }$ and $\boldsymbol { w } _ { j } ^ { t c }$ is the weight of $x _ { i } ^ { s }$ and $\boldsymbol { x } _ { j } ^ { t }$ from the same category $c$ . It should be noted that both $\sum _ { i = 1 } ^ { n _ { s } } w _ { i } ^ { s c }$ and $\sum _ { i = 1 } ^ { n _ { s } } w _ { i } ^ { t c }$ are equal to 1. The corresponding labels of $x _ { i } ^ { s }$ and $\boldsymbol { x } _ { j } ^ { t }$ are needed to compute the weight $w _ { i } ^ { s c }$ and $\boldsymbol { w } _ { j } ^ { t c }$ . For the sample $x _ { i } ^ { s }$ in source domain, its real label $y _ { i } ^ { s }$ is utilized as a one-hot vector to compute $w _ { i } ^ { s c }$ as follows:

$$
w _ { i } ^ { s c } = \frac { y _ { i c } ^ { s } } { \sum _ { \left( x _ { i } ^ { s } , y _ { i } ^ { s } \right) \in D _ { s } } y _ { i c } ^ { s } }
$$

where $y _ { i c } ^ { s }$ is the $c$ -th element of $y _ { i } ^ { s } \ .$ . However, the label of the target sample $y _ { i } ^ { t }$ is not available in unsupervised adaption scenario. Thus, the pseudo-labeling strategy is utilized. The predicted result $\hat { y } _ { j } ^ { t } = G _ { c } G _ { s } ( x _ { j } ^ { t } )$ is a probability distribution, which represents the probability of sample $\boldsymbol { x } _ { j } ^ { t }$ belonging to each class among the total $C$ classes. It’s a natural idea to assign $\boldsymbol { x } _ { j } ^ { t }$ to each of the C categories based on the predicted probability $\hat { \boldsymbol y } _ { j } ^ { t } \mathrm { . }$ We can obtain the weight $\boldsymbol { w } _ { j } ^ { t c }$ as follows:

$$
w _ { j } ^ { t c } = \frac { y _ { j c } ^ { t } } { \sum _ { \left( x _ { j } ^ { t } , y _ { j } ^ { t } \right) \in D _ { t } } y _ { j c } ^ { t } }
$$

where $y _ { j c } ^ { t }$ represents the $c$ -th element of $y _ { j } ^ { t }$ .

By minimizing the LMMD in the training stage, the finegrained category information is leveraged and the corresponding subdomain distributions can be aligned to realize domain adaption. Then, the trained model can extract invariant features from different domains for fault transfer diagnosis.

# C. Learning Strategy

The proposed MACSAN integrates supervised learning on source domain and subdomain adaption on both source and target domains. This subsection introduces the learning strategy.

1) Loss function: the proposed MACSAN learns supervision on source data while estimating domain discrepancy using LMMD. The objective loss function has two parts: $L _ { c l s }$ and $L _ { l m m d } \ . \ L _ { c l s }$ is the classification loss on the source domain to guarantee the classification accuracy, while $L _ { l m m d }$ is the domain adaption loss based on LMMD to align the relevant subdomains distributions. The final loss function is:

$$
\begin{array} { l } { { \displaystyle { \cal L } = { \cal L } _ { { c l s } } + { \lambda } { \cal L } _ { { l m m d } } } \ ~ } \\ { { \displaystyle = \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } J _ { { c e } } ( \hat { y } _ { i } ^ { s } , y _ { i } ^ { s } ) + { \lambda } { \cal L } _ { { l m m d } } \left( H _ { s } , H _ { t } \right) } } \end{array}
$$

where $\lambda$ denotes a trade-off parameter set to 0.5.

2) Training algorithm: Like common deep neural networks, MACSAN is trained through the standard mini-batch gradient back-propagation algorithm. There are $n$ labeled source samples and $n$ unlabeled target samples in each mini-batch. The objective loss function is gradually minimized via multiple gradient descent, and the trained model is then applied for cross-domain diagnosis.

![](images/4695d7ce936ec8c460d833577dcd16093655abf1ca3108a0b57d0146551b398b.jpg)  
Fig. 2. The SQ experimental platform.

# A. Experimental Setup

1) Dataset introduction: The bearing fault simulation experiment is conducted on the Spectra Quest mechanical fault simulation platform, the type of bearing is NSK6203. As displayed in Fig. 2, the experimental platform mainly comprises three parts: a motor, a rotor, and a load device. Coco80 data recorder is used to acquire the vibrational data of the motor bearing through the acceleration sensor. The sampling frequency is $2 5 . 6 \mathrm { k H z }$ . Five types of bearing, including normal condition (NC), mild inner ring fault (IF1), severe inner ring fault (IF2), mild outer ring fault (OF1), and severe outer ring fault (OF2) are manufactured and tested. Three different working conditions with rotating frequencies of $1 9 \mathrm { H z }$ , $2 9 \mathrm { H z }$ , and 39Hz are simulated.

For the data collected from each operating condition, 300 samples are obtained from each health state, with 2048 sampling points for each sample. We randomly divided the samples of each state into the training and test set at a ratio of 1:1. A total of six transfer tasks are set, which are given in Table ჟ.

TABLE II. TRANSFER TASKS FOR CROSS-DOMAIN FAULT DIAGNOSIS   

<table><tr><td rowspan=1 colspan=1>Task</td><td rowspan=1 colspan=1>S1</td><td rowspan=1 colspan=1>S2</td><td rowspan=1 colspan=1>S3</td><td rowspan=1 colspan=1>S4</td><td rowspan=1 colspan=1>S5</td><td rowspan=1 colspan=1>S6</td></tr><tr><td rowspan=1 colspan=1>Source speed/Hz</td><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>29</td><td rowspan=1 colspan=1>29</td><td rowspan=1 colspan=1>39</td><td rowspan=1 colspan=1>39</td></tr><tr><td rowspan=1 colspan=1>Target speed/Hz</td><td rowspan=1 colspan=1>29</td><td rowspan=1 colspan=1>39</td><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>39</td><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>29</td></tr></table>

2) Comparison methods: To evaluate the performance of MACSAN and validate its robustness and superiority, other five state-of-the-art diagnosis models are adopted as comparison methods, which are introduced as follows:

The CNN, which has the same architecture with the proposed MACSAN but replaces the MAC blocks with sing-scale convolution blocks with a kernel size of 3, and the domain adaption metric is removed.   
x The MACNN, which removes the domain adaption metric in the proposed MACSAN.   
x The deep adaptation network (DAN) [8] is a classic method which uses a multi-kernel MMD metric to measure the domain discrepancy. The domain adversarial neural network (DANN) [9] reduces the domain discrepancy via adversarial learning with an additional domain discriminator.   
The joint adaptation network (JAN) [10] measures the empirical joint distribution of source and target domains with a joint MMD to reduce the domain shift.

Note that both CNN and MACNN only use labeled source samples to train the model and then are applied in the target domain. DAN, DANN, and JAN have identical network structures as MACSAN, but with their corresponding domain adaption techniques as introduced above. The training hypermeters for all the models are as follows: the batch size is 64, Adam optimizer is adopted, the initial learning rate is 1e-3. The max train epochs is 100. All the models and experiments are implemented based on a Windows 10 system with an Intel i5- 11400F CPU, Nvida1660s GPU, 16G RAM, and a Pytorch 1.8 library.

# B. Experimental Results and Analysis

7DEOHრ gives the test results in six transfer tasks of each method, all the methods are repeated five times on each task to get the average. The traditional CNN model only uses the samples of source domain for training and then it is directly applied to the target domain. It performs the poorest on each transfer task owing to the domain shift under different operating conditions. MACNN performs better than CNN with the ability to learn and fuse multi-scale features from different operating conditions, which validates the effectiveness of MAC block. DAN and DANN are classic UDA methods based on feature alignment and adversarial learning correspondingly, they obtain significant improvements on the transfer diagnosis accuracy compared to the two aforementioned traditional methods, which demonstrate that domain adaption is critical for cross-domain fault diagnosis. JAN further enhances transfer diagnostic performance, as it can better learn domain-invariant features by learning the representations of multiple layers across domains and then aligning the joint distribution.

However, DAN, DANN, and JAN only align the global distributions of different domains and overlook fine-grained information. MACSAN achieves the highest fault diagnosis accuracies on each transfer task, as it is able to leverage the finegrained information of the corresponding subdomains to better reduce domain shift and capture invariant features. Besides, the domain shifts between S2 $\bar { 1 } 9 \mathrm { H z } {  } 3 9 \mathrm { H z } ,$ ) and S5 $( 3 9 \mathrm { H z } {  } 1 9 \mathrm { H z } )$ are greater than other tasks due to the larger speed difference. We can see that the test results of all other methods have a large decline in task S2 and task S5, while the proposed MACSAN could obtain stable performance on each diagnostic task.

TABLE III. CROSS-DOMAIN DIAGNOSIS RESULTS OF DIFFERENT METHODS   

<table><tr><td rowspan=2 colspan=1>Task</td><td rowspan=1 colspan=6>Accuracy/%</td></tr><tr><td rowspan=1 colspan=1>CNN</td><td rowspan=1 colspan=1>MACNN</td><td rowspan=1 colspan=1>DAN</td><td rowspan=1 colspan=1>DANN</td><td rowspan=1 colspan=1>JAN</td><td rowspan=1 colspan=1>MACSAN</td></tr><tr><td rowspan=1 colspan=1>S1</td><td rowspan=1 colspan=1>56.85</td><td rowspan=1 colspan=1>78.71</td><td rowspan=1 colspan=1>90.99</td><td rowspan=1 colspan=1>84.72</td><td rowspan=1 colspan=1>95.69</td><td rowspan=1 colspan=1>99.89</td></tr><tr><td rowspan=1 colspan=1>S2</td><td rowspan=1 colspan=1>44.69</td><td rowspan=1 colspan=1>53.15</td><td rowspan=1 colspan=1>82.61</td><td rowspan=1 colspan=1>78.91</td><td rowspan=1 colspan=1>88.40</td><td rowspan=1 colspan=1>98.21</td></tr><tr><td rowspan=1 colspan=1>S3</td><td rowspan=1 colspan=1>68.13</td><td rowspan=1 colspan=1>77.05</td><td rowspan=1 colspan=1>93.92</td><td rowspan=1 colspan=1>92.24</td><td rowspan=1 colspan=1>96.05</td><td rowspan=1 colspan=1>99.65</td></tr><tr><td rowspan=1 colspan=1>S4</td><td rowspan=1 colspan=1>67.23</td><td rowspan=1 colspan=1>71.23</td><td rowspan=1 colspan=1>91.89</td><td rowspan=1 colspan=1>83.99</td><td rowspan=1 colspan=1>94.19</td><td rowspan=1 colspan=1>99.87</td></tr><tr><td rowspan=1 colspan=1>S5</td><td rowspan=1 colspan=1>42.08</td><td rowspan=1 colspan=1>56.27</td><td rowspan=1 colspan=1>80.88</td><td rowspan=1 colspan=1>72.37</td><td rowspan=1 colspan=1>90.16</td><td rowspan=1 colspan=1>98.99</td></tr><tr><td rowspan=1 colspan=1>S6</td><td rowspan=1 colspan=1>65.10</td><td rowspan=1 colspan=1>72.51</td><td rowspan=1 colspan=1>92.35</td><td rowspan=1 colspan=1>82.93</td><td rowspan=1 colspan=1>94.48</td><td rowspan=1 colspan=1>99.87</td></tr></table>

In addition, to further analyze the experimental results in an intuitive way, the t-distributed stochastic neighbor embedding (t-SNE) method is adopted. Take the transfer task S6 as an example, the output features of the classifier in each method are visualized using t-SNE in Fig. 3. The features learned by the two conventional methods CNN and MACNN from different domains have large distribution discrepancy, resulting in poor cross-domain diagnosis performance. DAN, DANN, and JAN can reduce distribution discrepancy with their corresponding domain adaption technique. However, there is still some distribution discrepancy in some of the subdomains. As can be seen in Fig. 3(f), MACSAN realizes domain adaptation via aligning the distributions of subdomains. and can learn better extracted domain-invariant features. Besides, compared with other methods, the learned features of different fault categories are more separable, while the features of the same category are more compact.

![](images/425ed0ae62da1c6c11221aaa4f89e74883b6a52a0b1446d31d80fd2fdfa05554.jpg)  
Fig. 3. Visualization results of each method using t-SNE.

# IV. CONCLUSION

To improve the diagnostic performance for rotating machinery in unsupervised cross-domain scenarios, a multiscale attention convolution subdomain adaption network (MACSAN) is proposed in this work. First, a multi-scale attention convolution block is built to extract fault features of multiple scales from the original vibrational signals and implement adaptive fusion. Besides, the Local maximum mean discrepancy metric is constructed to achieve better domain adaption, which can leverage the fine-grained category information to align the corresponding subdomain distributions and reduce the domain shift across domains. A case study is carried out on a bearing dataset with multiple operation conditions. The experimental results verify the adaptability and robustness of MACSAN for cross-domain fault diagnosis.

# ACKNOWLEDGMENT

This research is supported financially by the National Natural Science Foundation of China (No. 52275129), Guangxi Science and Technology Major Project(No. Guike AA23062031), Key Research and Development Program of Shaanxi(2022LL-JB-19) and Fundamental Research Funds for the Central Universities (No. XZY022023062).

# REFERENCES

[1] F. Xue, W. Zhang, F. Xue, D. Li, S. Xie, and J. Fleischer, “A novel intelligent fault diagnosis method of rolling bearing based on two-stream feature fusion convolutional neural network,” Measurement, vol. 176, p. 109226, May 2021, doi: 10.1016/j.measurement.2021.109226.   
[2] Y. Zhang, T. Zhou, X. Huang, L. Cao, and Q. Zhou, “Fault diagnosis of rotating machinery based on recurrent neural networks,” Measurement, vol. 171, p. 108774, Feb. 2021, doi: 10.1016/j.measurement.2020.108774.   
[3] Z. Zhao et al., “Applications of Unsupervised Deep Transfer Learning to Intelligent Fault Diagnosis: A Survey and Comparative Study,” IEEE Trans. Instrum. Meas., vol. 70, pp. 1–28, 2021, doi: 10.1109/TIM.2021.3116309.   
[4] X. Li, W. Zhang, Q. Ding, and J.-Q. Sun, “Multi-Layer domain adaptation method for rolling bearing fault diagnosis,” Signal Processing, vol. 157, pp. 180–197, Apr. 2019, doi: 10.1016/j.sigpro.2018.12.005.   
[5] S. Liu, H. Wang, J. Tang, and X. Zhang, “Research on fault diagnosis of gas turbine rotor based on adversarial discriminative domain adaption transfer learning,” Measurement, vol. 196, p. 111174, Jun. 2022, doi: 10.1016/j.measurement.2022.111174.   
[6] Q. Wang, B. Wu, P. Zhu, P. Li, W. Zuo, and Q. Hu, “ECA-Net: Efficient Channel Attention for Deep Convolutional Neural Networks,” arXiv:1910.03151 [cs], Apr. 2020, Accessed: Aug. 30, 2021. [Online]. Available: http://arxiv.org/abs/1910.03151   
[7] Y. Zhu et al., “Deep Subdomain Adaptation Network for Image Classification,” IEEE Trans. Neural Netw. Learning Syst., vol. 32, no. 4, pp. 1713–1722, Apr. 2021, doi: 10.1109/TNNLS.2020.2988928.   
[8] M. Long, Y. Cao, J. Wang, and M. I. Jordan, “Learning Transferable Features with Deep Adaptation Networks”.   
[9] Y. Ganin et al., “Domain-Adversarial Training of Neural Networks,” in Domain Adaptation in Computer Vision Applications, G. Csurka, Ed., in Advances in Computer Vision and Pattern Recognition. , Cham: Springer

International Publishing, 2017, pp. 189–209. doi: 10.1007/978-3-319- 58347-1_10. [10] M. Long, H. Zhu, J. Wang, and M. I. Jordan, “Deep Transfer Learning with Joint Adaptation Networks,” in Proceedings of the 34th International Conference on Machine Learning, PMLR, Jul. 2017, pp. 2208–2217. Accessed: Jan. 29, 2024. [Online]. Available: https://proceedings.mlr.press/v70/long17a.html
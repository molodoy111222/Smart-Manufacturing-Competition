# A deep partial adversarial transfer learning network for cross-domain fault diagnosis of machinery

Jiachen Kuang   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
kuangjc@126.com   
Guanghua Xu\*   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
ghxu@mail.xjtu.edu.cn   
Sicong Zhang   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
905837885@qq.com   
Tangfei Tao   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
taotangfei@mail.xjtu.edu.cn

# Fan Wei

School of Mechanical Engineering Xi’an Jiaotong University Xi’an, China   
wf3117370016@stu.xjtu.edu.cn   
Yunhui Yu   
School of Mechanical Engineering   
Xi’an Jiaotong University   
Xi’an, China   
yyh_xjtu@163.com

Abstract—Recently, the deep transfer learning-based methods have been widely applied in intelligent fault diagnosis of modern manufacturing equipment in real-industrial scenarios, which are capable of identifying the health conditions of unlabeled target samples under various working conditions. In transfer learningbased intelligent fault diagnosis, the source diagnostic knowledge, which is usually extracted by supervised learning approaches, is transferred and reused in related target fault identification tasks. However, the tremendous success of these transfer learning methods is mainly achieved in the field of close-set cross-domain fault diagnosis. But in practical applications, a partial crossdomain scenario is more common and difficult, where the health conditions of the target domain are less than that of the source domain. To address this issue, a deep partial adversarial transfer learning network (PATLN) based on convolutional neural networks and adversarial training is proposed. Experiments on a public rolling element bearing dataset verify the effectiveness of the PATLN method.

[5], and deep belief network (DBN) [6]. To address this crossdomain fault diagnosis (CFD), extensive transfer learning (TL) methods that leverage the diagnostic knowledge from the source domain to the target domain have been developed. For instance, Guo et al. [7] developed a deep CNN-driven transfer network with a feature extraction module, a condition recognition module, and a domain adaptation module, which was verified on three publicly available datasets. Motivated by the adversarial training [8], Jiao et al. [9] applied a domain-level and category-level feature alignment method for CFD of mechanical equipment. Based on the pretraining on source domain, Li et al. [10] introduced a two-stage transfer method to generalize diagnostic knowledge from one source fault identification task to another target one. To further promote the CFD under date imbalance, Kuang et al. [11] proposed a class-imbalance double-level domain adaptation network for intelligient CFD with imblanced data.

# I. INTRODUCTION

Keywords—adversarial training, cross-domain fault diagnosis, partial transfer learning

With the rapid advances in the Industrial Internet of Things (IIoT), intelligent fault diagnosis (FD) based on deep learning (DL) methods has gotten a lot of interest from academia and industry. In practice, any unanticipated failure of machinery in modern manufacturing can result in casualties as well as financial damage [1]. As a result, accurate fault identification of machinery, which is critical for equipment health management, is becoming a hot issue in real-industrial scenarios.

Owning to the various working conditions, background noise, and so on, the domain shift problem inevitably occurs when the training and test sets are not collected from the same distribution probability. Hence, most traditional DL-based FD methods in which a model is trained on the training set (i.e., source domain) are not capable of recognizing the health conditions of the test set (i.e., target domain) in practice [2], for instance, convolutional network (CNN) [3, 4], spare auto-encoder (SAE)

Through the literature review, standard CFD of machinery in which the label space of domains is identical has been welladdressed in the past few years. In this standard TL scenario, recent studies have revealed that all diagnostic knowledge acquired in the source domain is useful for fault identification in the target domain. However, the assumption that domains share the same label space does not usually hold because of the complex working conditions. Specifically, in the field of CFD, the source domain generally comprises a lot of labeled samples for each health condition of machinery whereas the target domain collected from another probability distribution (i.e., another working condition or machine) contains fewer categories than the source domain. In this paper, a more practical and difficult TL scenario, a.k.a. partial TL, in which the unlabeled target domain is composed of a subset of categories in the labeled source domain is taken into consideration. Due to the negative transfer, the standard TL methods are not capable of addressing this partial TL scenario directly.

To solve the above-mentioned issue, Long et al. [12] proposed a selective adversarial network (SAN) based on a CNN backbone to alleviate the negative transfer of irrelevant source categories and promote the cross-domain classification. Inspired by the idea of SAN, a partial adversarial domain adaptation (PADA) which reduces negative transfer by down-weighing source-only-class data while also promoting positive transfer by aligning share-class distributions is proposed [13]. Taken all together, these existing partial TL algorithms have made great progress in cross-domain classification tasks.

Inspired by the PADA, a novel deep partial adversarial transfer learning network (PATLN) for CFD of mechanical equipment based on CNN is developed. In addition, the PATLN is composed of these main parts: a stacked CNN-based feature extractor for high-level representation extraction, a classifier for fault recognition, and a domain discriminator for comprehensive domain adaptation.

The rest of the paper is laid out as follows. The theoretical background of CNN for FD and partial TL is provided in Section II. The extensive details on the proposed PATLN are given in Section III. The efficacy of the suggested approach is demonstrated in Section IV. Finally, the conclusion is elaborated in Section V.

# II. THEORETICAL BACKGROUND

# A. CNN for fault diagnosis

In the past few years, the standard feed-forward CNN has been acknowledged as a useful technique for end-to-end intelligent FD of machinery [3, 4, 6, 14, 15]. In general, CNN consists of multiple convolutional layers, pooling layers, activation functions, and a classification layer. It is noteworthy that the convolution-pool module is utilized to learn high-level features from raw signature, then classification layer which is usually composed of several fully-connected (FC) layers and a softmax layer recognize the health conditions after stacked convolution-pool modules. Furthermore, batch normalization (BN) [16] layers that aim to solve internal covariance shifts are embedded into these modules to alleviate the overfitting problem and promote the training process.

The convolutional layer convolves the input with a set of filters, a.k.a, kernels. Based on shared weight and sparse connection, each filter is capable of extracting local information in the feature map. Non-linear activation functions, e.g., tanh function, rectified linear unit (ReLU), and sigmoid function, are applied to transform the feature maps of convolutional layers and alleviate the gradient vanishing during the training procedure. To aggregate feature maps, pooling layers, e.g., max pooling, and average pooling, downsample in the pooling region and reduce the dimension of feature maps. In the classification layer, the flatten features are processed by stacked FC layers and then classified by the softmax layer.

# B. Partial Transfer Learning

Let $D _ { s } = \{ ( x _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { n _ { s } }$ and $D _ { t } = \{ x _ { i } ^ { t } \} _ { i = 1 } ^ { n _ { t } }$ denote the source dataset of $n _ { s }$ labeled samples and target dataset of $n _ { t }$ unlabeled samples, respectively. In CFD setting, $D _ { s }$ and $D _ { t }$ are respectively collected from two different working conditions or machines. In another word, the $D _ { s }$ and $D _ { t }$ are respectively collected from two diverse probability distributions $P _ { s }$ and $P _ { t }$ , which indicates that the model trianed on $D _ { s }$ is incapable of achieving fault identification task of $D _ { t }$ well. Note that the $Y _ { s }$ and $Y _ { t }$ mean the label space in the $D _ { s }$ and $D _ { t }$ . The comparison between $\mathrm { T L }$ and partial $\mathrm { T L }$ is shown in Fig.1. In a standard TL scenario, the $Y _ { s }$ is equal to $Y _ { t }$ and there is a domain shift between the $P _ { s }$ and $P _ { t }$ . Unlike the standard close-set TL, partial TL is introduced to solve a more practical fault identification problem in real industrial applications. In particular, the $Y _ { t }$ is a subset of the $Y _ { s }$ . Further, it is assumed that $P _ { s , t }$ and $P _ { t }$ are diverse owning to the domain shift where the $P _ { s , t }$ indicates the probability distribution of source samples belonging to the target label space $Y _ { t }$ . From this figure, it can be found that there are two main challenges in the partial C FD task: (1) Owning to the domain shift, the trained source classifier is not applicable in the target domain; (2) Due to the outlier label space $Y _ { s } \backslash Y _ { t }$ of source domain, the negative transfer will occur if the source distribution $P _ { s }$ and target distribution $P _ { t }$ are matched blindly.

![](images/cb98444c8d0336dc634386c83603ed15fc8c5bbdbe8f53587f13189d766a88e4.jpg)  
Fig. 1. Transfer learning and partial transfer learning.

# III. PROPOSED METHOD

# A. Scheme of PATLN

![](images/7021454d2dc42c5fa3e5b23b3e430fe3472c7b1896394419425482acffe739a6.jpg)  
Fig. 2. The scheme of proposed PATLN.

As shown in Fig.2, the scheme of applying the partial adversarial TL methods to accomplish CFD is introduced. It is worth pointing out that the proposed PATLN is an end-to-end approach for CFD of machinery. From this figure, the proposed PATLN mainly consists of three substructures: (1) a convolutional feature extractor $F E$ with which is made up of three convolution-pooling layers, is utilized to extract high-level representations from raw vibration signals and input them into subsequent networks; (2) a well-designed and double-layer classifier $C$ with input being the high-level representation for fault identification; (3) a double-layer and two-domain discriminator $D$ is degiend to be connected with the feature extractor by a gradient reversal layer (GRL) [17]. It should be pointed out that a reweighting module is designed to reweight the source classification loss and source discriminative loss.

# B. Optimization function

The proposed PATLN method, as shown in Fig.2, has three modules that must be updated in the training process: the feature extractor $F E$ with trainable parameters $\theta _ { F E }$ , the classifier $C$ with trainable parameters $\theta _ { C }$ , and the domain discriminator $D$ with trainable parameters $\theta _ { D }$ . Further, the training process of the proposed PATLN is comprised of two losses: classification loss $L _ { c }$ on source-domain samples and domain-discriminative loss $L _ { d }$ of two domains.

The classifier $C$ , trained with the input being high-level features from the feature extractor $F E$ , is designed to recognize the source-domain samples. Therefore, the labels of sourcedomain samples are utilized to optimize the classifier $C$ and the feature extractor $F E$ during the model training process. Given a CFD task with $K _ { s }$ health conditions of machinery and a source ௦dataset ܦ௦ ൌ ሼሺݔ௜௦ ௜ݕ ǡ ௦ሻሽ௜ୀଵ௡ೞ , the training objective function $L _ { c } ( \theta _ { F E } , \theta _ { C } )$ is minimized during training procedure and can be defined as follows.

$$
\begin{array} { r } { L _ { c } ( \theta _ { F E } , \theta _ { C } ) = \frac { 1 } { n _ { s } } \sum _ { x \in D _ { s } } l _ { c e l } \big ( C \big ( F E ( x _ { i } ) \big ) , y _ { i } \big ) } \end{array}
$$

Where $l _ { c e l }$ is the cross-entropy loss and measures the ௖௘௟empirical loss on the labeled source domain $D _ { s } = \{ ( x _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { n _ { s } }$

In order to match the marginal probability distributions between the source domain $\bar { D _ { s } } = \{ ( x _ { i } ^ { s } , y _ { i } ^ { s } ) \} _ { i = 1 } ^ { \bar { n _ { s } } }$ and target domain $D _ { t } = \{ x _ { i } ^ { t } \} _ { i = 1 } ^ { n _ { t } }$ ௜ ௜ ௜ୀଵ, the domain discriminator $D$ of the proposed method is designed to be linked to the feature extractor $F E$ via GRL. In detail, the domain discriminator $D$ is trained with the domain labels ${ \mathrm { d } } _ { \mathrm { i } }$ , and the parameters $\theta _ { F E }$ and $\theta _ { D }$ are updated during the adversarial training procedure. As a result, the domain-discriminative loss $L _ { d }$ can be described as follows.

$$
\begin{array} { r } { L _ { d } ( \theta _ { F E } , \theta _ { D } ) = \frac { 1 } { n _ { s } + n _ { t } } \sum _ { x _ { i } \in D _ { s } \cup D _ { t } } \ l _ { b c e l } \big ( D \big ( F E ( x _ { i } ) \big ) , d _ { i } \big ) } \end{array}
$$

Where $l _ { b c e l }$ is the binary cross-entropy loss.

To alleviate the negative transfer, a reweighting module is proposed to solve this issue. As shown in Fig.2, the classifier trained on a lot of source samples is implemented to predict the target samples and gives pseudo labels of all unlabeled target samples as follows.

$$
\begin{array} { r } { \widehat { y _ { l } } = \sum _ { x \in D _ { t } } C \big ( F E ( x _ { i } ) \big ) } \end{array}
$$

Then, all pseudo labels $\widehat { y _ { \imath } }$ are averaging for a reweighting factor $\gamma$ of reweighting module.

Note that the $\gamma$ is a $K _ { s }$ -dimensional weight vector, where each element represents the relative importance of the corresponding category in the source domain $D _ { s }$ for CFD task. Using the reweighting factor $\gamma$ , the trained model is capable of solving the partial domain adaptation problem in CFD tasks to some degree. Specifically, the source-domain classification loss can be reformulated as follows.

$$
\begin{array} { r } { L _ { c } ( \theta _ { F E } , \theta _ { C } ) = \frac { 1 } { n _ { s } } \displaystyle \sum _ { x \in D _ { s } } \gamma _ { y _ { i } } \ast l _ { c e l } \big ( C \big ( F E ( x _ { i } ) \big ) , y _ { i } \big ) } \end{array}
$$

Furthermore, the domain-discriminative loss $L _ { d s }$ on the source domain, which is a binary classification task, is redefined as follows.

$$
{ \cal L } _ { d s } ( \theta _ { F E } , \theta _ { D } ) = { \textstyle { \frac { 1 } { n _ { s } } } } \sum _ { x _ { i } \in D _ { s } } \gamma _ { y _ { i } } * l _ { b c e l } \bigl ( D \bigl ( F E ( x _ { i } ) \bigr ) , d _ { i } \bigr )
$$

Similarly, the domain-discriminative loss $L _ { d t }$ on the target domain is calculated as follows.

$$
\begin{array} { r } { L _ { d t } ( \theta _ { F E } , \theta _ { D } ) = \frac { 1 } { n _ { t } } \sum _ { x _ { i } \in D _ { t } } l _ { b c e l } \big ( D \big ( F E ( x _ { i } ) \big ) , d _ { i } \big ) } \end{array}
$$

Hence, the redefined and overall domain-discriminative loss ${ L _ { \mathrm { d } } } = { L _ { \mathrm { d } s } } + { L _ { d \mathrm { t } } }$ . Combined with those optimization objectives, the overall optimization goal of the PATLN can be rewritten as follows.

$$
L = L _ { c } - \mu * L _ { d }
$$

where $\mu$ denotes the trade-off parameter balancing the empirical loss and the domain-discriminative loss.

During the GRL-riven adversarial training of the PATLN, all trainable parameters $\theta _ { F E }$ of feature extractor $F E$ , $\theta _ { C }$ of the classifier $C$ , and $\theta _ { D }$ of domain discriminator $D$ are jointly updated by the losses $L _ { c }$ , $L _ { \mathrm { d } }$ .The optimization problem of the PATLN is summarized as follows.

$$
\begin{array} { r l } & { \widehat { \theta _ { F E } } = \arg \{ \operatorname* { m i n } L _ { c } \big ( \theta _ { F E } , \widehat { \theta _ { C } } \big ) , m a x L _ { d } \big ( \theta _ { F E } , \widehat { \theta _ { D } } \big ) \} } \\ & { \qquad \widehat { \theta _ { C } } = \arg \operatorname* { m i n } L _ { c } \big ( \widehat { \theta _ { F E } } , \theta _ { C } \big ) } \\ & { \qquad \widehat { \theta _ { D } } = \mathrm { a r g m i n } L _ { d } \big ( \widehat { \theta _ { F E } } , \theta _ { D } \big ) } \end{array}
$$

In each epoch of the training procedure, the trainable parameters $\theta _ { F E }$ , $\theta _ { C }$ , and $\theta _ { D }$ are updated as follows.

$$
\begin{array} { r l } & { \theta _ { F E } \to \theta _ { F E } - \alpha \ast \left( \frac { \partial L _ { c } } { \partial \theta _ { F E } } - \mu \frac { \partial L _ { d } } { \partial \theta _ { F E } } \right) } \\ & { \qquad \theta _ { C } \to \theta _ { C } - \alpha \ast \frac { \partial L _ { c } } { \partial \theta _ { C } } } \\ & { \qquad \theta _ { D } \to \theta _ { D } - \alpha \ast \frac { \partial L _ { d } } { \partial \theta _ { D } } } \end{array}
$$

$$
\begin{array} { r } { \gamma = \frac { 1 } { n _ { t } } \sum _ { i = 1 } ^ { n _ { t } } \widehat { y _ { i } } } \end{array}
$$

where $\alpha$ means the learning rate.

# A. Dataset description

As depicted in Fig.3, the rolling element bearing dataset, which is collected by Case Western Reserve University (CWRU) [18], is composed of extensive raw vibration signals under different working conditions. In detail, this rig is composed of six important parts as follows: 1, bearing at the end of fan; 2, induction motor; 3, bearing at the end of the drive shaft; 4, torque transducer; 5, load motor; 6, stand. In this dataset, there are ten health conditions including three typical faults (i.e., inner race fault, ball fault, and outer race fault) of rolling element bearings at the drive end and each kind of fault has three various degrees of artificial failure, i.e., 0.007 in, 0.014 in, and 0.021 in. Meanwhile, four different working loads (i.e., 0 hp, 1 hp, 2 hp, and $3 ~ \mathrm { h p }$ ) generated by the load motor are applied to stimulate the various working conditions in practice. More detailed information about this dataset is listed in Table I. For simplicity, ten categories of health conditions in CWRU are marked as shown in the last row of Table I.

To prove the efficacy of the well-designed PATLN, four partial CFD tasks are constructed and listed in Table II. Each sample consists of 1024 data points and each heath condition for CFD tasks contains 200 samples.

![](images/1a0c9b052146510508e8a33478abf5b0e483cb570013a5ed1b1fc17800e59b7f.jpg)  
Fig. 3. The CWRU test rig.

TABLE I. THE CWRU BEARING DATASET   

<table><tr><td rowspan=1 colspan=1>Categories</td><td rowspan=1 colspan=1>Fault diameter(.in)</td><td rowspan=1 colspan=1>Samples</td><td rowspan=1 colspan=1>Abbreviation</td></tr><tr><td rowspan=1 colspan=1>Normal</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>Nor</td></tr><tr><td rowspan=1 colspan=1>Inner race fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>I1</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>12</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>13</td></tr><tr><td rowspan=1 colspan=1>Ball fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>B1</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>B2</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>B3</td></tr><tr><td rowspan=1 colspan=1>Outer race fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>01</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>02</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>03</td></tr></table>

TABLE II. THE PARTIAL CFD TASKS   

<table><tr><td rowspan=1 colspan=1>Tasks</td><td rowspan=1 colspan=1>Source</td><td rowspan=1 colspan=1>Categories</td><td rowspan=1 colspan=1>Target</td><td rowspan=1 colspan=1>Categories</td></tr><tr><td rowspan=1 colspan=1>T1</td><td rowspan=1 colspan=1>0hp</td><td rowspan=1 colspan=1>All categories</td><td rowspan=1 colspan=1>3hp</td><td rowspan=1 colspan=1>Nor,I1,B1,O1</td></tr><tr><td rowspan=1 colspan=1>T2</td><td rowspan=1 colspan=1>0hp</td><td rowspan=1 colspan=1>All categories</td><td rowspan=1 colspan=1>3hp</td><td rowspan=1 colspan=1>Nor,I2,B2,O2</td></tr><tr><td rowspan=1 colspan=1>T3</td><td rowspan=1 colspan=1>3hp</td><td rowspan=1 colspan=1>All categories</td><td rowspan=1 colspan=1>0hp</td><td rowspan=1 colspan=1>Nor,I3,B3,O3</td></tr><tr><td rowspan=1 colspan=1>T4</td><td rowspan=1 colspan=1>3hp</td><td rowspan=1 colspan=1>All categories</td><td rowspan=1 colspan=1>0hp</td><td rowspan=1 colspan=1>Nor,I1,B1O1</td></tr></table>

# B. Implementation details

To identify the health conditions of the test bearings in a CFD task effectively, the detailed network structures of the feature extractor, the classifier, and the domain discriminator are shown in Table III, Table IV, and Table ${ \mathrm { V } } ,$ respectively. It is worth noting that the symbols “Conv”, “Pool”, and “FC” indicate one-dimensional convolutional layers, one-dimensional max-pooling layers, and FC layers. In addition, activation function ReLU and BN operation, which are implemented between the Conv and the Pool, increase the representational power of high-level features and make the training stage more steady, respectively.

During the model training process, the backpropagation (BP) algorithm with adam optimizer is used to optimize all trainable parameters of the PALTN. The total training number of epochs is set to 50. Moreover, a decay learning rate strategy with a decay rate being 0.1, the learning rate at the beginning of 0.001 is applied to obtain a stable training process. In addition, and decay epoch is set to [15, 30], respectively. It should be pointed out that the trade-off parameter is set as 1.

TABLE III. THE STRUCTURE OF FEATURE EXTRACTOR   

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Output size</td><td rowspan=1 colspan=1>Parameter setting</td></tr><tr><td rowspan=1 colspan=1>Input</td><td rowspan=1 colspan=1>[1×1024]</td><td rowspan=1 colspan=1>/</td></tr><tr><td rowspan=1 colspan=1>Conv1</td><td rowspan=1 colspan=1>[8x505]</td><td rowspan=1 colspan=1>Kernel size=16, stride=2,BN,ReLU</td></tr><tr><td rowspan=1 colspan=1>Pooll</td><td rowspan=1 colspan=1>[8×252]</td><td rowspan=1 colspan=1>Kernel size=2, stride=2</td></tr><tr><td rowspan=1 colspan=1>Conv2</td><td rowspan=1 colspan=1>[16x125]</td><td rowspan=1 colspan=1>Kernel size=3,stride=2,BN,ReLU</td></tr><tr><td rowspan=1 colspan=1>Pool2</td><td rowspan=1 colspan=1>[16×62]</td><td rowspan=1 colspan=1>Kernel size=2, stride=2</td></tr><tr><td rowspan=1 colspan=1>Conv3</td><td rowspan=1 colspan=1>[32×30]</td><td rowspan=1 colspan=1>Kernel size=3,stride=2,BN,ReLU</td></tr><tr><td rowspan=1 colspan=1>Pool3</td><td rowspan=1 colspan=1>[32x15]</td><td rowspan=1 colspan=1>Kernel size=2,stride=2</td></tr><tr><td rowspan=1 colspan=1>Output</td><td rowspan=1 colspan=1>[1x480]</td><td rowspan=1 colspan=1>/</td></tr></table>

TABLE IV. THE STRUCTURE OF CLASSIFIER   

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Output size</td><td rowspan=1 colspan=1>Parameter setting</td></tr><tr><td rowspan=1 colspan=1>FC1</td><td rowspan=1 colspan=1>[1×128]</td><td rowspan=1 colspan=1>In_features=480,out_features=128,ReLU</td></tr><tr><td rowspan=1 colspan=1>FC2</td><td rowspan=1 colspan=1>[1×10]</td><td rowspan=1 colspan=1>In_features=128,out_features=10</td></tr></table>

TABLE V. THE STRUCTURE OF DOMAIN DISCRIMINATOR   

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Output size</td><td rowspan=1 colspan=1>Parameter setting</td></tr><tr><td rowspan=1 colspan=1>FC1</td><td rowspan=1 colspan=1>[1x128]</td><td rowspan=1 colspan=1>In_features=480,out_features=128,ReLU</td></tr><tr><td rowspan=1 colspan=1>FC2</td><td rowspan=1 colspan=1>[1x1]</td><td rowspan=1 colspan=1>In_features=128,out_features=1</td></tr></table>

# C. Result and discussion

To demonstrate the efficacy of the PATLN, three existing and popular TL methods are implemented for comparison: (1) DDC: maximum mean discrepancy (MMD) is used to align the source and target high-level representations during the training process; (2) DCORAL: CORAL is embedded into a model with a feature extractor and a classifier for domain adaptation; (3) DANN: adversarial training based on a GRL and a domain discriminator is utilized to achieve domain adaptation.

TABLE VI. DIAGNOSIS ACCURACY USING ALL METHODS   

<table><tr><td rowspan=1 colspan=1>Tasks</td><td rowspan=1 colspan=1>DDC</td><td rowspan=1 colspan=1>DCORAL</td><td rowspan=1 colspan=1>DANN</td><td rowspan=1 colspan=1>PATLN</td></tr><tr><td rowspan=1 colspan=1>T1</td><td rowspan=1 colspan=1>86.38%</td><td rowspan=1 colspan=1>95.75%</td><td rowspan=1 colspan=1>95.62%</td><td rowspan=1 colspan=1>99.88%</td></tr><tr><td rowspan=1 colspan=1>T2</td><td rowspan=1 colspan=1>66.62%</td><td rowspan=1 colspan=1>75.00%</td><td rowspan=1 colspan=1>74.50%</td><td rowspan=1 colspan=1>91.25%</td></tr><tr><td rowspan=1 colspan=1>T3</td><td rowspan=1 colspan=1>70.62%</td><td rowspan=1 colspan=1>80.75%</td><td rowspan=1 colspan=1>74.88%</td><td rowspan=1 colspan=1>90.50%</td></tr><tr><td rowspan=1 colspan=1>T4</td><td rowspan=1 colspan=1>91.25%</td><td rowspan=1 colspan=1>88.50%</td><td rowspan=1 colspan=1>95.38%</td><td rowspan=1 colspan=1>99.88%</td></tr><tr><td rowspan=1 colspan=1>Average</td><td rowspan=1 colspan=1>78.72%</td><td rowspan=1 colspan=1>81.00%</td><td rowspan=1 colspan=1>85.01%</td><td rowspan=1 colspan=1>95.19%</td></tr></table>

The detailed CFD results of the four partial TL tasks are summarized in Table VI, and Some encouraging and interesting findings can be obtained. Firstly, the PATLN achieves the highest cross-domain diagnosis accuracy on all four tasks when compared with the other three methods. For instance, in partial CFD task T2, the DDC, DCORAL, DANN, and PATLN achieve $6 6 . 6 2 \%$ , $7 5 . 0 0 \%$ , $7 4 . 5 0 \%$ , and $9 1 . 2 5 \%$ CFD accuracy, which indicates the superiority and efficacy of the proposed PATLN. Secondly, it is apparent that the proposed method confirms $9 5 . 1 9 \%$ average accuracy, which is dramatically higher than other methods by at least $1 0 \%$ accuracy. These results indicate that the proposed method is promising to solve the partial CFD problem.

To further explain the excellent performance of the PATLN at the category level, all confusion matrices of four methods (i.e., DDC, CORAL, DANN, and PATLN) on task T4 are respectively shown in Fig.4, Fig.5, Fig.6, and Fig.7. The percentages of samples belonging to each category that are successfully and wrongly predicted are listed in the bottom row. As depicted in Fig.7, the proposed PATLN only mispredicted one sample belonging to category I1 as the category O3. Conversely, the contrastive methods DDC, DCORAL, and DANN misidentified 70 samples, 92 samples, 37 samples, respectively. Compared with the DDC, CORAL, and DANN, the PATLN have the potential to address the partial transfer fault identification in real industrial scenarios.

![](images/fddffa380f335070105a53933083bee48637fbfa8b7627d88bab1516bbed4819.jpg)  
Fig. 4. The confusion matrix of T4 using DDC

![](images/986b427448f6aa96af59de3c398e1adacd41b988376832909a56b8744033a564.jpg)  
Fig. 5. The confusion matrix of T4 using CORAL

![](images/2d3fd22485b62dba162b4ad6900cb720e0f4081afd2bbc746913b524514a8a61.jpg)  
Fig. 6. The confusion matrix of T4 using DANN

![](images/af1cc79e981822762a5b069dccfc481c3c06a81ea86bf7b499bc4771f1336dff.jpg)  
Fig. 7. The confusion matrix of T4 using PATLN

# V. CONCLUSION

For partial cross-domain fault diagnosis of machinery, an adversarial training-based and reweighting strategy-driven partial transfer learning network, which is formed of a convolution-pooling feature extractor, a health condition classifier, and a binary domain discriminator, is presented in this work. Diagnostic knowledge of source domain is mapped into the high-level representation space of target domain and helps promote the cross-domain diagnosis performance in realindustrial scenarios. The suggested method is capable of solving partial cross-domain fault diagnosis problems when compared to commonly used transfer learning methods in practice.

# ACKNOWLEDGEMENT

This study is supported by the National Key Research and

Development Program of China under Grant 2019YFB2004400 and the Ministry of Industry and Information Technology of China (Research and verification of remote operation and maintenance standards for TBM)

# REFERENCES

[1] J. Kuang, G. Xu, S. Zhang, and B. Wang, "Learning a superficial correlated representation using a local mapping strategy for bearing performance degradation assessment," Measurement Science and Technology, vol. 32, no. 6, p. 065003, 2021.   
[2] W. Li et al., "A perspective survey on deep transfer learning for fault diagnosis in industrial scenarios: Theories, applications and challenges," Mechanical Systems and Signal Processing, vol. 167, p. 108487, 2022.   
[3] K. B. Lee, S. Cheon, and C. O. Kim, "A convolutional neural network for fault classification and diagnosis in semiconductor manufacturing processes," IEEE Transactions on Semiconductor Manufacturing, vol. 30, no. 2, pp. 135-142, 2017.   
[4] J. Jiao, M. Zhao, J. Lin, and C. Ding, "Deep coupled dense convolutional network with complementary data for intelligent fault diagnosis," IEEE Transactions on Industrial Electronics, vol. 66, no. 12, pp. 9858-9867, 2019.   
[5] X. Zhao, M. Jia, and Z. Liu, "Semisupervised deep sparse auto-encoder with local and nonlocal information for intelligent fault diagnosis of rotating machinery," IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1-13, 2020.   
[6] J. Yu and G. Liu, "Knowledge extraction and insertion to deep belief network for gearbox fault diagnosis," Knowledge-Based Systems, vol. 197, p. 105883, 2020.   
[7] L. Guo, Y. Lei, S. Xing, T. Yan, and N. Li, "Deep Convolutional Transfer Learning Network: A New Method for Intelligent Fault Diagnosis of Machines With Unlabeled Data," IEEE Transactions on Industrial Electronics, vol. 66, no. 9, pp. 7316-7325, 2019.   
[8] I. Goodfellow et al., "Generative adversarial nets," Advances in neural information processing systems, vol. 27, 2014.   
[9] J. Jiao, J. Lin, M. Zhao, and K. Liang, "Double-level adversarial domain adaptation network for intelligent fault diagnosis," Knowledge-Based Systems, vol. 205, p. 106236, 2020.   
[10] Q. Li, C. Shen, L. Chen, and Z. Zhu, "Knowledge mapping-based adversarial domain adaptation: A novel fault diagnosis method with high generalizability under variable working conditions," Mechanical Systems and Signal Processing, vol. 147, p. 107095, 2021.   
[11] J. Kuang, G. Xu, T. Tao, and Q. Wu, "Class-Imbalance Adversarial Transfer Learning Network for Cross-domain Fault Diagnosis with Imbalanced Data," IEEE Transactions on Instrumentation and Measurement, 2021.   
[12] Z. Cao, M. Long, J. Wang, and M. I. Jordan, "Partial transfer learning with selective adversarial networks," 2018, pp. 2724-2732.   
[13] Z. Cao, L. Ma, M. Long, and J. Wang, "Partial adversarial domain adaptation," 2018, pp. 135-150.   
[14] F. Jia, Y. Lei, J. Lin, X. Zhou, and N. Lu, "Deep neural networks: A promising tool for fault characteristic mining and intelligent diagnosis of rotating machinery with massive data," Mechanical Systems and Signal Processing, vol. 72-73, pp. 303-315, 2016.   
[15] F. Jia, Y. Lei, J. Lin, X. Zhou, and N. Lu, "Deep neural networks: A promising tool for fault characteristic mining and intelligent diagnosis of rotating machinery with massive data," Mechanical Systems and Signal Processing, vol. 72, pp. 303-315, 2016.   
[16] S. Ioffe and C. Szegedy, "Batch normalization: Accelerating deep network training by reducing internal covariate shift," arXiv preprint arXiv:1502.03167, pp. 448-456, 2015.   
[17] H. Ajakan, P. Germain, H. Larochelle, F. Laviolette, and M. Marchand, "Domain-adversarial neural networks," arXiv preprint arXiv:1412.4446, 2014.   
[18] W. A. Smith and R. B. Randall, "Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study," Mechanical systems and signal processing, vol. 64, pp. 100-131, 2015.
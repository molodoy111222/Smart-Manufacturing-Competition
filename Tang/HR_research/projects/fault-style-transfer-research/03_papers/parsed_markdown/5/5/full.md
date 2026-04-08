# Evidential Deep Learning-Based Adversarial Network for Universal Cross-Domain Fault Diagnosis of Rotary Machinery

Zuqiang $\mathsf { S u } ^ { \mathbb { P } }$ , Weilong Jiang , Bo Zhang, Song Feng , Member, IEEE, Leiming Cui, and Yi Qin , Senior Member, IEEE

Abstract—In recent years, domain adaption (DA) in fault diagnosis of rotary machinery has been attracting considerable attention. Recent advancements in closed-set, partial, and open-set DA fault diagnosis, have well addressed the label inconsistent problem where the relationship of label spaces between the source and target domains are assumed to be certain; however, previous information on fault types in the target domain is unavailable in applications, denoted as universal cross-domain fault diagnosis, where the above three kinds of DA methods are rendered ineffective. To address this issue, a novel evidential deep learning (DL)-based adversarial network is proposed for universal cross-domain fault diagnosis without making explicit assumptions on the relationship of label spaces between the source and target domains. First, the adversarial training strategy is used for domain-invariant feature extraction. Second, an evidence-based fault identifier is adopted for known fault identification by judging the confidence and uncertainty of predictions of fault samples. Third, exponential evidence score-based unknown estimation is developed for underlying unknown fault recognition. At last, experimental results on both the bearing fault dataset and gearbox fault dataset validated the superiority of the proposed method over other DA-based methods.

![](images/ba3c6080eb78c127ac705bfc1e0d9af0518cf1212a2e7a1fe6ba1580cd572f8b.jpg)

Index Terms— Adversarial network, domain adaption (DA), evidential deep learning (DL), rotary machinery, universal cross-domain fault diagnosis.

# I. INTRODUCTION

R OTARY machinery plays a pivotal role in industrialapplications’ transmission equipment group [1]. As mechanical structures become increasingly complex, critical components of rotary machinery are exposed to higher failure risks, resulting in compromised production quality and safety

Manuscript received 1 August 2023; accepted 6 August 2023. Date of publication 15 August 2023; date of current version 2 October 2023. This work was supported in part by the National Natural Science Foundation of China under Grant 62136002, in part by the Natural Science Foundation of Chongqing under Grant cstc2019jcyj-cxttX0002 and Grant cstc2021ycjh-bgzxm0013, and in part by the Chongqing Postdoctoral Science Special Foundation under Grant 2021XM2013. The associate editor coordinating the review of this article and approving it for publication was Dr. Ke Feng. (Corresponding author: Zuqiang Su.)

Zuqiang Su, Weilong Jiang, and Song Feng are with the School of Advanced Manufacturing Engineering, Chongqing University of Posts and Telecommunications, Chongqing 400065, China (e-mail: suzq@cqupt.edu.cn; s212101006@stu.cqupt.edu.cn; fengsong@ cqupt.edu.cn).

Bo Zhang and Leiming Cui are with Chongqing Polycomp International Corporation, Chongqing 400082, China (e-mail: zhangbo@cpic.co; 15091194124@163.com).

Yi Qin is with the State Key Laboratory of Mechanical Transmission, College of Mechanical and Vehicle Engineering, Chongqing University, Chongqing 400044, China (e-mail: qy_808@cqu.edu.cn). Digital Object Identifier 10.1109/JSEN.2023.3303893

hazards [2], [3]. As a consequence, research on efficient fault diagnosis and condition monitoring methods is of great significance to ensure and maintain the safety of rotary machinery [4], [5].

With the rapid progress of artificial intelligence algorithms, data-driven fault diagnosis methods have been flourishing in recent years [6]. Among these methods, deep learning (DL)-based fault diagnosis methods have gained significant attention due to their remarkable data processing capacity; however, DL-based fault diagnosis methods often necessitate a substantial number of labeled fault samples and assume a similarity in data distribution between the training and testing datasets. Unfortunately, due to the distinct operating conditions of rotary machinery, labeling fault data for each unique operating condition proves to be expensive and timeconsuming. As a result, DL-based fault diagnosis methods are less practical in scenarios with the scarcity of labels and domain gaps [7], [8].

Recently, domain adaption (DA) techniques, as one of the typical transfer learning paradigms, have emerged as a promising solution to eliminate the discrepancy between domains and transfer knowledge from the label-rich source domain (training data) to the label-scare target domain (testing data) [9]. Hence, researchers have explored the applications of DA in cross-domain fault diagnosis under different operating conditions [10]. Despite the considerable progress for DA in fault diagnosis, existing methods have primarily concentrated on closed-set DA (CSDA) fault diagnosis, assuming that the label spaces of both the source and target domains are identical. This CSDA assumption, however, restricts the flexibility and applicability of cross-domain fault diagnosis methods. To overcome this limitation, researchers have expanded the closed-set assumption by introducing partial-set DA (PDA) [11] and open-set DA (OSDA) [12] fault diagnosis methods. The illustration of CSDA, PDA, and OSDA in fault diagnosis can be observed in Fig. 1.

![](images/e6f667f8114bc553290cdbe300f34339a379d8965aaa755e450fd4021f4feaf6.jpg)  
Fig. 1. Illustrations on CSDA, PDA, OSDA, and UniDA in fault diagnosis.

![](images/83e2fe713138f14847ada30b7f101907343acea54c849bea0915fe2d48688a23.jpg)  
Fig. 2. Illustrations on probability simplex with confidence (c) and uncertainty $( u )$ on prediction. $\delta$ is the evidence parameter based on logit prediction, and the bright area in yellow denotes the uncertainty. The calculations are described in Section III-C.

The aforementioned DA methods rely on the assumption that the relationship of label spaces between the source and target domains is certain. In practical applications, however, previous information on fault types is unavailable in the target domain, and this scenario is referred to as universal DA (UniDA) fault diagnosis; therefore, there is an urgent demand to develop universal cross-domain fault diagnosis methods capable of all kinds of DA scenarios. The illustration of UniDA in fault diagnosis is shown in Fig. 1.

In the UniDA scenario, the fault diagnosis methods should accurately identify the known fault types present in the source domain while also recognizing underlying unknown fault types. Furthermore, as depicted in Fig. 2, it is noted that a SoftMax-based classifier for known fault types and a predefined threshold for unknown fault types are commonly needed in related works, which easily leads to overconfident and suboptimal fault diagnosis performance. To tackle the aforementioned challenges, this study, therefore, proposed a novel evidential DL-based adversarial network for universal cross-domain fault diagnosis. The main contributions are listed as follows.

1) To avoid the overconfident and suboptimal prediction caused by Softmax-based classifier for known fault types, an evidence-based fault identifier is used to perform known fault identification by judging the confidence and uncertainty of predictions of fault samples.   
2) For highly reliable recognition of underlying unknown faults under UniDA scenarios, a novel exponential evidence score-based unknown estimation is developed, in which the distribution of evidence scores is adaptively fit for recognizing unknown faults rather than a manually set threshold.   
3) Without making any explicit assumption on the label spaces between domains, the proposed method is universal for all kinds of DA scenarios, and experimental results on both the bearing fault dataset and gearbox fault dataset demonstrate the efficacy of the proposed method.

The remainder of this study is structured as follows. Section II provides an overview of the related works. Section III presents the proposed EDLAN-based fault diagnosis method in detail. The experimental results and analysis are displayed in Section IV. Finally, Section V concludes.

# II. RELATED WORKS

DL algorithms have been proven to be effective in traditional fault diagnosis tasks, where training and testing data are collected from the same data distribution. Zhou et al. [13] proposed a DL fault diagnosis method based on global optimization GAN for unbalanced data. Hoang and Kang [14] used DL and information fusion to achieve bearing fault diagnosis based on motor current, where a decision-level information fusion technique is introduced to fuse fault feature information. Kaplan et al. [15] developed a hybrid DL method for fault diagnosis of rolling bearings, in which the gcForest classifier is adopted as the fault identifier.

The performance of DL-based fault diagnosis methods benefits from the large size of fault samples but may degrade under scenarios with the scarcity of labels and domain gaps. In contrast, DA-based fault diagnosis methods can transfer fault knowledge from a labeled source domain to an unlabeled target domain. For instance, Yu et al. [16] proposed a new cross-domain bearing fault diagnosis method based on transferable and manifold-embedded discriminative distribution adaption, in which adjusted rand index and the maximum mean discrepancy are applied for domain transferability evaluation to enhance DA performance. Chen et al. [17] proposed a multicondition fault diagnosis method for rotating machinery based on transfer learning with adaption regularization, where the local neighborhood relationship of fault samples is learned through manifold regularization for mining the local geometric characteristics of multicondition fault samples. Xiao et al. [18] proposed a joint transfer network for unsupervised bearing fault diagnosis, where an improved loss function embedded with joint maximum mean discrepancy is designed for aligning marginal and conditional distributions across domains. Qin et al. [19] proposed a joint distribution alignment DA mechanism for cross-domain fault diagnosis, in which a statistical metric is designed to match the marginal distributions between source and target domains.

The assumption of identical label space in both source and target domains, however, limits the flexibility and applicability of the above DA-based fault diagnosis (specifically CSDA) methods. Aiming at this issue, researchers have extended the relationship of the label space between domains, i.e., PDA and OSDA in fault diagnosis. For PDA in fault diagnosis, the objective is to minimize the impact of source private fault types during the transfer of knowledge across domains. Cao et al. [20] proposed a clustering-guided novel unsupervised domain adversarial network for partial transfer fault diagnosis, where domain-specific batch normalization and embedded clustering strategy are used to suppress negative transfer. Qian et al. [21] proposed a multiscale weight-selection adversarial network to enhance the effect of partial transfer fault diagnosis. For OSDA in fault diagnosis, the main task is to identify the known faults and recognize the unknown faults in the target domain. Su et al. [22] proposed a target domain slanted adversarial network for cross-domain open-set fault diagnosis, aiming to separate the unknown faults and identify the known faults in the target domain through an adaptive threshold. Yu et al. [23] proposed a statistical identification-guided mechanism for open-set DA in fault diagnosis.

Despite their success, prior DA-based fault diagnosis methods commonly obey the assumption that the relationship of label space across domains is certain. Previous information on fault types in the target domain is, however, not always available in practical applications; thus, it is of significance to develop cross-domain fault diagnosis methods that are universally applicable to all kinds of DA scenarios. Zhang et al. [24] first introduced UniDA in fault diagnosis and proposed a hybrid approach with a weighting mechanism based on source class-wise and target instance-wise adaption for selective adaptation. In this method, the known and unknown faults in the target domain are identified using a SoftMaxbased classifier and a manually set threshold, respectively.

Whereas, SoftMax-based fault prediction may trap in overconfidence while the manually set threshold is not always the global optimum for fault diagnosis. Aiming at those problems, this study proposed an EDLAN-based universal cross-domain fault diagnosis method. The proposed method used an evidence-based fault identifier to perform known fault identification by judging the confidence and uncertainty of predictions, effectively resolving the overconfidence issue associated with the SoftMax-based classifier; moreover, exponential evidence score-based unknown estimation is developed for underlying unknown fault recognition in which the distribution of evidence scores is adaptively fit for recognizing unknown faults rather than a manually set threshold.

# III. PROPOSED METHOD

# A. Problem Definition

Universal cross-domain fault diagnosis addresses the challenge of lacking prior information on fault types in the target

domain. That is to say, the relationship of label spaces between domains is uncertain. For UniDA in fault diagnosis, there is a source domain witprobability distributio $x _ { s }$   
$\mathcal { P } ( x _ { s } )$ $x _ { s }$ ${ \mathfrak { c } } _ { s } , { \overline { { y _ { s } } } } = \{ x _ { s } ^ { i } \} _ { i = 1 } ^ { \mathcal { N } _ { s } } , \{ y _ { s } ^ { i } \} _ { i = 1 } ^ { \mathcal { N } _ { s } }$ $\mathcal { D } _ { T } = \{ x _ { t } , \mathcal { P } ( x _ { t } ) \}$   
samples $x _ { t }$ , where $\boldsymbol { x } _ { t } ~ = ~ \{ \boldsymbol { x } _ { t } ^ { j } \} _ { j = 1 } ^ { \mathcal { N } _ { t } } .$ . $\mathcal { N } _ { s }$ and $\mathcal { N } _ { t }$ denote the number of fault samples in $\mathcal { D } _ { S }$ and $\mathcal { D } _ { T }$ . It is noted that $x _ { s }$ and $x _ { t }$ are collected under different operating conditions, and thus, $\mathcal { P } ( x _ { s } ) ~ \neq ~ \mathcal { P } ( x _ { t } )$ ; moreover, there are $\kappa$ “known” fault types in $\mathcal { D } _ { S }$ . Let $\mathcal { V }$ denote the relationship of label spaces between source and target domains. Under the UniDA scenario, $\mathcal { V }$ is uncertain without any prior information, which can be described as $ \le \{ Y _ { S } ~ \le ~ Y _ { T } , Y _ { S } ~ \ge ~ Y _ { T } , Y _ { S } ~ \le ~ \le$ $Y _ { T }$ , $( Y _ { S } \cap Y _ { T } ) \notin \emptyset \}$ , where $Y _ { S }$ and $Y _ { T }$ denote the label space of $\mathcal { D } _ { S }$ and $\mathcal { D } _ { T }$ , respectively. The proposed EDLANbased fault diagnosis method aims to classify “known” faults and recognize underlying “unknown” faults in $\mathcal { D } _ { T }$ , and such a scenairo is denoted as the universal cross-domain fault diagnosis.

# B. Adversarial Learning Between Domains

An adversarial network is constructed to bridge the gap between domains based on adversarial learning [25], [26]. There is a domain feature extractor $\mathcal { F } _ { \mathrm { d f e } }$ and a domain affiliation discriminator $\mathcal { F } _ { \mathrm { d a d } }$ in constructed adversarial network. During adversarial training, $\mathcal { F } _ { \mathrm { d f e } }$ is optimized to extract fault features for both source and target domains, whereas $\mathcal { F } _ { \mathrm { d a d } }$ is optimized to discriminate domain belonging of fault features. Initially, $\mathcal { F } _ { \mathrm { d a d } }$ can confidently distinguish the source and target fault samples, but $\mathcal { F } _ { \mathrm { d f e } }$ gradually confused $\mathcal { F } _ { \mathrm { d a d } }$ by increasing its domain affiliation error. As the iteration of the training process, $\mathcal { F } _ { \mathrm { d a d } }$ is confused by $\mathcal { F } _ { \mathrm { d f e } }$ , and the domain-invariant feature can be obtained, which promises that the fault knowledge transfers from the source to the target domain.

The adversarial training objective can be described as follows:

$$
\begin{array} { r l } & { \mathcal { L } _ { \mathrm { d a d } } = \mathbb { E } _ { x _ { s } \in \mathcal { D } _ { s } } [ \mathcal { L } _ { \mathrm { b c e } } ( \mathcal { F } _ { \mathrm { d a d } } ( \mathcal { F } _ { \mathrm { d f e } } ( x _ { s } ) ) , \ell _ { s } ) ] } \\ & { \qquad + \mathbb { E } _ { x _ { t } \in \mathcal { D } _ { T } } [ \mathcal { L } _ { \mathrm { b c e } } ( \mathcal { F } _ { \mathrm { d a d } } ( \mathcal { F } _ { \mathrm { d f e } } ( x _ { t } ) ) , \ell _ { t } ) ] } \end{array}
$$

where $\mathcal { L } _ { \mathrm { b c e } }$ is the binary cross-entropy function, and $\ell _ { s }$ and $\ell _ { t }$ denote the domain label with value within {0,1} separately.

# C. Evidential DL in Fault Prediction

Universal cross-domain fault diagnosis aims to classify “known” faults and recognize underlying “unknown” faults in $\mathcal { D } _ { T }$ . The commonly applied SoftMax-based classifier, however, forcibly flattens the denominator and ignores the variance of predictive probabilities, denoted as second-order uncertainty [27]. As a result, overconfident prediction is inevitable for universal cross-domain fault diagnosis; therefore, an evidencebased fault identifier is introduced, which adopts a Bayesian hierarchical model for second-order uncertainty estimation to overcome overconfident prediction. More detailed, Dirichlet distribution in the Bayesian hierarchical model allows evidence-based classifier a density of faults probability assignment $\mathcal { P }$ , and $\mathcal { P }$ is for second-order uncertainty estimation. Given the evidence parameter $\delta = [ \delta _ { i } ] _ { i = 1 } ^ { \kappa }$ , the assumption that $\mathcal { P }$ follows a prior Dirichlet distribution is described as follows:

$$
\mathrm { D i r i c h l e t } ( \mathcal { P } | \delta ) = \frac { 1 } { \mathcal { B } ( \delta ) } \prod _ { k } ^ { \kappa } \mathcal { P } _ { k } ^ { \delta _ { k } - 1 }
$$

where $\boldsymbol { B } ( \cdot )$ denotes the Multinomial Beta function. In this way, the evidence $s$ of a fault sample can be described as follows:

$$
\begin{array} { l } { \displaystyle \mathcal { S } = \sum _ { k = 1 } ^ { \kappa } \delta _ { k } } \\ { \displaystyle \delta = \mathrm { L o g i t s } ( x ) + 1 } \end{array}
$$

where Logits $( \cdot )$ is the logit output of the network. Based on the Dempster-Shafer Theory of Evidence [28], the probability of prediction of $k$ th fault type is denoted as $\mathcal { P } _ { k } = \delta _ { k } / S$ , and the uncertainty of prediction is denoted as $u = \kappa / S$ .

In universal cross-domain fault diagnosis, the evidence score of the source fault sample is denoted as $\begin{array} { r } { S _ { s } = \sum _ { k = 1 } ^ { K } \delta _ { s } ^ { k } } \end{array}$ , $\delta _ { s } = $ Logits $( \mathcal { F } _ { \mathrm { e f f } } ( \mathcal { F } _ { \mathrm { d f e } } ( x _ { s } ) ) ) \vdash 1$ , where $\mathcal { F } _ { \mathrm { e f } }$ is the evidence-based fault identifier. The training loss of evidence-based fault identifier on labeled source fault samples is designed by the negative log-marginal likelihood, described as follows:

$$
\begin{array} { r l } & { \mathcal { L } _ { \mathrm { e d l } } = \mathbb { E } _ { i \in \mathcal { N } _ { s } } \Bigg [ - \log \left( \int \prod _ { k = 1 } ^ { \mathcal { K } } \mathcal { P } _ { i , k } ^ { y _ { s } ^ { i , k } } \frac { 1 } { \mathcal { B } ( \delta _ { s } ^ { i } ) } \prod _ { k = 1 } ^ { \mathcal { K } } \mathcal { P } _ { i , k } ^ { \delta _ { s } ^ { i , k } - 1 } d \mathcal { P } _ { i } \right) \Bigg ] } \\ & { \quad \quad \quad = \mathbb { E } _ { i \in \mathcal { N } _ { s } , k \in \mathcal { K } } \Big [ y _ { s } ^ { i , k } \big ( \log \mathcal { S } _ { s } ^ { i } - \log \delta _ { s } ^ { i , k } \big ) \Big ] } \end{array}
$$

where $y _ { s } ^ { i , k }$ denotes the one-hot vector of the ground-truth label of source fault label, and $y _ { s } ^ { i , k } = 1 , y _ { s } ^ { i , m } = 0 , k \neq m$ $\mathcal { P } _ { i , k }$ denotes the probability of prediction of $k$ th fault type of i th fault sample. By minimizing $\mathcal { L } _ { \mathrm { e d l } }$ , the evidence of known source faults can be learned.

It is, moreover supposed that predicitons of “known” fault samples own high confidence and low uncertainty, achieving more reliable predictions. This study proposes a novel calibration loss $\mathcal { L } _ { \mathrm { c u } }$ of source domain. Let $c _ { s } ^ { i }$ denote prediction confidence of the $i$ th fault sample, and the formula is described as follows:

$$
\begin{array} { r } { \mathcal { L } _ { \mathrm { c u } } = \mathbb { E } _ { i \in \mathcal { N } _ { s } } \Big [ - c _ { s } ^ { i } \cdot e ^ { \big ( 1 - u _ { s } ^ { i } \big ) } \Big ] } \\ { c _ { s } ^ { i } = \operatorname* { m a x } \mathcal { P } _ { i } , u _ { s } ^ { i } = \mathcal { K } / S _ { s } ^ { i } . } \end{array}
$$

The fault identification loss of known faults in $\mathcal { D } _ { S }$ based on $\mathcal { F } _ { \mathrm { e f } }$ is, thus, described as follows:

$$
\mathcal { L } _ { \mathrm { e f i } } = \mathbb { E } _ { i \in \mathcal { N } _ { s } , k \in \mathcal { K } } \left[ - y _ { s } ^ { i , k } \log \mathcal { P } _ { i , k } \right]
$$

where $\mathcal { P } _ { i , k }$ denotes the probability of prediction of $i$ th fault sample in $k$ th fault type in $\mathcal { D } _ { S }$ .

# D. Exponential Evidence Score-Based Unknown Estimation

Compared with existing DA fault diagnosis methods, one main purpose of universal cross-domain fault diagnosis is to recognize the underlying “unknown” faults in $\mathcal { D } _ { T }$ ; thus, the corresponding evidence score of the target fault sample is derived as $\begin{array} { r c l } { S _ { t } } & { = } & { \sum _ { k = 1 } ^ { K } \delta _ { t } ^ { k } } \end{array}$ , where $\begin{array} { r l } { \delta _ { t } } & { { } = } \end{array}$ Logits $( \mathcal { F } _ { e c } ( \mathcal { F } _ { \mathrm { d f e } } ( x _ { t } ) ) ) + 1$ . In Section III-C, the calibration loss ${ \mathcal { L } } _ { \mathrm { c u } }$ guarantees that the evidence score $S _ { s }$ is relatively high for “known.” To enhance the discrimination of “unknown” faults, the exponential evidence score of the source fault sample is further proposed to enlarge the distribution scale of evidence scores and stored in a memory bank $\mathcal { M } _ { s }$ , denoted as follows:

$$
\mathcal { M } _ { s } = \left\{ e ^ { S _ { s } ^ { 1 } } , e ^ { S _ { s } ^ { 2 } } , \ldots , e ^ { S _ { s } ^ { \mathcal { N } _ { s } } } \right\} .
$$

It is noted that $S _ { t }$ of underlying “unknown” fault in $\mathcal { D } _ { T }$ is small for its huge uncertainty and relatively small confidence because “unknown” faults can not be observed in $\mathcal { D } _ { S }$ . Then, a Gaussian distribution is fit based on $\mathcal { M } _ { s }$ to obtain the mean estimation $\mu _ { s }$ and standard deviation estimation $\sigma _ { s }$ for “known” in $\mathcal { D } _ { S }$ . According to the three-sigma principle, the decision boundary between “known” and “unknown” is set at ${ \mathcal { T } } _ { \mathrm { u n k } } = \mu _ { s } - 2 \cdot \sigma _ { s }$ , which ensures that more than $9 5 \%$ of fault samples in $\mathcal { D } _ { S }$ are included in “known.” In this way, the unknown estimation mechanism is defined as follows:

$$
y _ { t } ^ { i } = \left\{ \begin{array} { l l } { k , k \in \{ 1 , 2 , \dots , \mathcal { K } \} , } & { \mathrm { i f ~ } e ^ { S _ { t } ^ { i } } \geq \mathcal { T } _ { \mathrm { u n k } } } \\ { \cdot \mathrm { c } _ { \mathrm { U n k n o w n } ^ { \prime , \prime } } } & { \mathrm { o t h e r w i s e } . } \end{array} \right.
$$

It is noted that the distribution of evidence scores is adaptively fit for recognizing unknown faults rather than a manually set threshold.

# E. Overall Framework

The framework of the proposed EDLAN-based fault diagnosis method is shown in Fig. 3, which mainly consists of a domain feature extractor, an evidence-based fault identifier, and a domain affiliation discriminator. The details of universal cross-domain fault diagnosis are depicted as follows.

1) Data Preprocessing: The collected fault vibration signals are divided into different domains concerning different operating conditions. Before model training, all raw fault samples are converted into the frequency domain by fast Fourier transformation. All labeled source fault samples and half of unlabeled target fault samples are divided into training datasets, while the remaining half of unlabeled target fault samples are divided into testing datasets.

2) Model Training: The training dataset is fed into the proposed EDLAN, and the training losses are constructed, respectively. By backpropagation, the network parameters are optimized, and the well-trained model parameters are preserved.

3) Model Testing: The network is loaded with well-trained model parameters, and the testing dataset is fed into the fault diagnosis model. Then, the fault diagnosis metrics are calculated, and the model performance is evaluated.

4) Model Optimization Objects: Let $\xi _ { \mathrm { d f e } }$ , $\xi _ { \mathrm { d a d } }$ , and $\xi _ { \mathrm { e f f } }$ denote the network parameters in $\mathcal { F } _ { \mathrm { d f e } }$ , $\mathcal { F } _ { \mathrm { d a d } }$ and $\mathcal { F } _ { \mathrm { e f } }$ , respectively. $\tilde { \xi } _ { \mathrm { d f e } } , ~ \tilde { \xi } _ { \mathrm { d a d } }$ , and $\tilde { \xi } _ { \mathrm { e f i } }$ are the optimal parameters of $\xi _ { \mathrm { d f e } } , \xi _ { \mathrm { d a d } }$ , and $\xi _ { \mathrm { e f f } }$ after training. The gradient reversal layer is introduced to realize adversarial learning in the proposed EDLAN-based fault diagnosis method. Then, the model optimization objects are as follows:

$$
\tilde { \xi } _ { \mathrm { d f e } } = \arg \operatorname* { m i n } ( \mathcal { L } _ { \mathrm { e d l } } + \mathcal { L } _ { \mathrm { e f f } } + \lambda \cdot \mathcal { L } _ { \mathrm { c u } } ) + \arg \operatorname* { m a x } \mathcal { L } _ { \mathrm { d a d } }
$$

![](images/673a9868495ed51faae036916fa553ac0aab260748f3a3a00f7f31a1d78cf2c7.jpg)  
Fig. 3. Overall framework of the proposed EDLAN method.

$$
\begin{array} { r l } & { \tilde { \xi } _ { \mathrm { d a d } } = \arg \operatorname* { m a x } \mathcal { L } _ { \mathrm { d a d } } } \\ & { \tilde { \xi } _ { \mathrm { e f f } } = \arg \operatorname* { m i n } ( \mathcal { L } _ { \mathrm { e d l } } + \mathcal { L } _ { \mathrm { e f f } } + \lambda \cdot \mathcal { L } _ { \mathrm { c u } } ) } \end{array}
$$

where $\lambda = 2 \big / ( 1 + e ^ { - 1 0 \cdot p } ) - 1$ , and $p$ is the ratio of the current epoch to all epochs. The model parameters are updated as follows:

$$
\xi _ { \mathrm { d f e } } \gets \xi _ { \mathrm { d f e } } - \eta \cdot \left( \frac { \partial \mathcal { L } _ { \mathrm { e d l } } } { \partial \xi _ { \mathrm { d f e } } } + \frac { \partial \mathcal { L } _ { \mathrm { e f l } } } { \partial \xi _ { \mathrm { d f e } } } + \lambda \cdot \frac { \partial \mathcal { L } _ { \mathrm { c u } } } { \partial \xi _ { \mathrm { d f e } } } - \frac { \partial \mathcal { L } _ { \mathrm { d a d } } } { \partial \xi _ { \mathrm { d f e } } } \right)
$$

$$
\begin{array} { r l } & { \xi _ { \mathrm { d a d } }  \xi _ { \mathrm { d a d } } - \eta \cdot \frac { \partial \mathcal { L } _ { \mathrm { d a d } } } { \partial \xi _ { \mathrm { d a d } } } } \\ & { \xi _ { \mathrm { e f f } }  \xi _ { \mathrm { e f f } } - \eta \cdot ( \frac { \partial \mathcal { L } _ { \mathrm { e d l } } } { \partial \xi _ { \mathrm { e f f } } } + \frac { \partial \mathcal { L } _ { \mathrm { e f f } } } { \partial \xi _ { \mathrm { e f f } } } + \lambda \cdot \frac { \partial \mathcal { L } _ { \mathrm { c u } } } { \partial \xi _ { \mathrm { e f f } } } ) } \end{array}
$$

$\eta$ is the learning rate, which is initially set at 0.001 and gradually adjusted by approach in [29]. The whole training process of the proposed EDLAN fault diagnosis method is concluded in Algorithm 1.

Input: Labeled fault samples $\{ x _ { s } ^ { i } , y _ { s } ^ { i } \} _ { i = 1 } ^ { \mathcal { N } _ { s } }$ in $\mathcal { D } _ { S }$ and unlabeled fault samples $\{ x _ { t } ^ { j } \} _ { j = 1 } ^ { \mathcal { N } _ { t } }$ in $\mathcal { D } _ { T }$ .

Output: Optimized model parameters $( \tilde { \xi } _ { d f e } , \tilde { \xi } _ { d a d }$ , and $\tilde { \xi } _ { e f i } )$ and “unknown” decision boundary threshold $\mathcal { T } _ { u n k }$ .

Start: Parameters initialization in each component of proposed EDLAN.

While not converged do

For training epoch do Calculate the logit output $\delta _ { s }$ and total evidence $S _ { s }$ of $x _ { s }$ Calculate $\mathcal { L } _ { e d l }$ with labeled source fault samples, described in (5). Calculate $\mathcal { L } _ { c u }$ with the confidence $c _ { s }$ and uncertainty $u _ { s }$ of $x _ { s }$ , described in (6). Calculate $\mathcal { L } _ { e f i }$ based on evidence-based fault identifier, described in (8). Generate exponential evidence scores of $x _ { s }$ and store them in a memory bank $\mathcal { M } _ { s }$ , described in (9). Fit $\mathcal { M } _ { s }$ with Gaussian distribution and calculate $\mathcal { T } _ { u n k }$ with three-sigma principle, described in (10).

# IV. EXPERIMENTS

# A. Dataset Description

1) Bearing Fault Dataset (CWRU): CWRU is a public bearing fault dataset from Case Western University [30]. The bearing fault vibration signals are collected from the motor-driven end under four different rotating speeds, i.e., 1730, 1750, 1772, and $1 7 9 7 ~ \mathrm { r / m i n }$ , representing four different domains. The fault types contain Health (H), inner race fault (IRF), outer race fault (ORF), and ball fault (BF); moreover, three different fault defect sizes are considered in IRF, ORF, and BF, i.e., 7, 14, and $2 1 \ \mathrm { m i }$ , respectively; 100 raw fault samples with a length of 1024 points are available per fault type. More details are tabulated in Table I.

# End for End

2) Gearbox Fault Dataset (DDS): As shown in Fig. 4, the gearbox fault vibration signals are collected from an experimental test bench under three different rotating speeds, i.e., 20, 30, and $4 0 \ \mathrm { \ H z }$ , representing three different domains. The test bench consists of an electric motor, a planetary gearbox, a parallel shaft gearbox, and a magnetic brake controller. Seven gearbox faults are simulated, i.e., Health (H), IRF, ORF, BF, gear eccentric fault (GE), gear root crack fault (GRC), and gear tooth broke fault (GTB); 200 raw fault samples with a length of 1024 points are available per fault type. More details are tabulated in Table II.

TABLE I DETAILS IN CWRU   

<table><tr><td>Fault types</td><td>H</td><td>IRF-1</td><td>IRF-2</td><td>IRF-3</td><td>ORF-1</td><td>ORF-2</td><td>ORF-3</td><td>BF-1</td><td>BF-2</td><td>BF-3</td></tr><tr><td>Fault diameter (mil)</td><td>/</td><td>7</td><td>14</td><td>21</td><td>7</td><td>14</td><td>21 7</td><td></td><td>14</td><td>21</td></tr><tr><td>Label</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td></tr><tr><td>Mark</td><td>co</td><td>c1</td><td>c2</td><td>c3</td><td>c4</td><td>c5</td><td>c6</td><td>c7</td><td>c8</td><td>c9</td></tr><tr><td>Tasks (CWRU)</td><td colspan="6">Source domain (rpm-fault types)</td><td colspan="2">Target domain (rpm-fault types)</td><td>Common</td><td>Scenario</td></tr><tr><td>C1</td><td>1797-c0,c1,c2,c3,c4,c5,c6,c7,c8,c9</td><td></td><td></td><td></td><td></td><td>1730-c0,c1,c2,c3,c4,c5,c6,c7,c8,c9</td><td></td><td></td><td>10</td><td>CSDA</td></tr><tr><td>C2</td><td></td><td>1730-c0,c1,c2,c3,c4,c5,c6,c7,c8,c9</td><td></td><td></td><td></td><td>1772-c0,c2,c3,c5,c6,c7,c9</td><td></td><td>7</td><td></td><td>PDA</td></tr><tr><td>C3</td><td></td><td>1750-c0,c1,c2,c5,c6,c7,c8</td><td></td><td></td><td></td><td>1797-c0,c1,c2,c3,c4,c5,c6,c7,c8,c9</td><td></td><td>7</td><td></td><td>OSDA</td></tr><tr><td>C4</td><td></td><td>1730-c0,c1,c3,c4,c5,c6,c9</td><td></td><td></td><td></td><td>1772-c0,c2,c3,c4,c5,c7,c8,c9</td><td></td><td>6</td><td></td><td>UniDA</td></tr><tr><td>C5</td><td></td><td>1797-c0,c1,c2,c4,c5,c6,c7,c8</td><td></td><td></td><td></td><td>1730-c0,c3,c4,c5,c6,c8,c9</td><td></td><td></td><td>5</td><td>UniDA</td></tr><tr><td>C6</td><td></td><td>1730-c0,c3,c4,c6,c7,c9</td><td></td><td></td><td></td><td>1797-c0,c1,c2,c3,c5,c9</td><td></td><td></td><td>3</td><td>UniDA</td></tr><tr><td>C7</td><td></td><td>1797-c1,c2,c4,c6,c7,c9</td><td></td><td></td><td></td><td>1750-c0,c1,c3,c5,c6,c7,c8</td><td></td><td></td><td>3</td><td>UniDA</td></tr></table>

TABLE II DETAILS IN DDS   

<table><tr><td>Fault types</td><td>H</td><td>IRF</td><td>ORF</td><td>BF</td><td>GE</td><td>GRC</td><td>GTB</td><td></td></tr><tr><td>Label</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td colspan="2">6</td></tr><tr><td>Mark</td><td>d0</td><td>d1</td><td>d2</td><td>d3</td><td>d4</td><td>d5</td><td colspan="2">d6</td></tr><tr><td>Tasks (DDS)</td><td colspan="3">Source domain (Hz-fault types)</td><td colspan="3">Target domain (Hz-fault types)</td><td>Common</td><td>Scenario</td></tr><tr><td>D1</td><td colspan="3">30-do,d1,d2,d3,d4,d5,d6</td><td colspan="3">20-d0,d1,d2,d3,d4,d5,d6</td><td>7</td><td>CSDA</td></tr><tr><td>D2</td><td colspan="3">40-d0,d1,d2,d3,d4,d5,d6</td><td colspan="3">30-d0,d1,d2,d3,d4</td><td>5</td><td>PDA</td></tr><tr><td>D3</td><td colspan="3">20-d0,d1,d2,d4,d5</td><td colspan="3">30-d0,d1,d2,d3,d4,d5,d6</td><td>5</td><td>OSDA</td></tr><tr><td>D4</td><td colspan="3">30-d0,d3,d4,d5</td><td colspan="3">40-d0,d1,d2,d3,d4</td><td>3</td><td>UniDA</td></tr><tr><td>D5</td><td colspan="3">20-do,d1,d2,d3,d4</td><td colspan="3">30-d0,d3,d4,d5</td><td>3</td><td>UniDA</td></tr><tr><td>D6</td><td colspan="3">30-d0,d3,d4,d6</td><td colspan="3">20-d0,d1,d2,d3,d4</td><td>3</td><td>UniDA</td></tr><tr><td>D7</td><td colspan="3">30-do,d1,d2,d3</td><td colspan="3">40-d0,d3,d4,d5</td><td>2</td><td>UniDA</td></tr></table>

![](images/69ad484da145793e0323155602ab6ce93f7964b4454d99d9d47465e219c9db6e.jpg)  
Fig. 4. Main structure of DDS.

# B. Comparison Methods

To show the performance of the proposed EDLAN-based fault diagnosis method, the CSDA, PDA, OSDA, and UniDAbased comparison methods are all considered. The following comparison methods all belong to DA methods in transfer learning. It is noted that the Basic method is used to prove that DA (or transfer learning) can solve cross-domain fault diagnosis tasks.

1) Basic: CNN is the basic method without DA for fault diagnosis. CNN is trained on the training dataset, and the testing dataset is directly input into CNN.   
2) Domain Adversarial Neural Network (DANN) [31]: DANN is one of the typical DA methods. It is also commonly used in CSDA-based fault diagnosis.   
3) Importance-Weighted Adversarial Nets (IWAN) [32]: IWAN is the typical PDA method in image classification,

where each class is weighted by an additional domain discriminator.

4) Open-Set DA by Backpropagation (OSBP) [33]: OSBP is the representative method in OSDA, where a fixed-threshold driven adversarial training loss is constructed for unknown class detection.

5) Hybrid Weighted Deep Adversarial Learning (HWDAL) [24]: HWDAL is an UniDA-based fault diagnosis method, where a hybrid approach with source class-wise and target instance-wise weighting mechanism is proposed for selective adaption.

# C. Implementation Details

The proposed method is built under the Pytorch framework, and all experiments are carried out on the PC with NVIDIA Geforce GTX 3060Ti GPU 8G. To alleviate the random error effect, each fault diagnosis task is repeated ten times, with 500 epochs each time. The components of the proposed method are listed in Table III. Besides, the batch size is 100, and the initial learning rate is set at 0.001. The total training epochs are 500 for each task, and the SGD algorithm is chosen for parameter optimization during training.

# D. Experimental Performance and Analysis

The numerical fault diagnosis results of the CWRU dataset and DDS dataset are presented in Tables IV and V. For the CSDA scenario, Basic shows the worst fault diagnosis performance and reaches $8 5 . 6 0 \%$ and $5 7 . 4 3 \%$ accuracy in tasks C1 and D1, respectively; that is because Basic is without DA. For the PDA fault diagnosis method, IWAN shows the best performance in task D2 and reaches $9 7 \%$ accuracy, owing to the importance-weighted mechanism. For the OSDA scenario, DANN and IWAN can not detect the unknown target fault samples and reach $70 \%$ and $6 9 . 2 \%$ accuracy in task C3, respectively. OSBP can reach $100 \%$ accuracy in C3 but $7 5 . 5 7 \%$ accuracy in D3. Compared to OSBP, the proposed EDLAN-based fault diagnosis method shows more stable fault diagnosis performance, reaching $9 7 . 0 0 \%$ and $9 3 . 5 7 \%$ accuracy under OSDA fault diagnosis tasks (C3 and D3). For the UniDA scenario, it is obvious that the proposed EDLANbased fault diagnosis method shows the best performance. That is because comparison methods are designed for specific scenarios and cannot adapt to the uncertain relationship of label spaces in universal cross-domain fault diagnosis. As a result, the proposed method shows promising fault diagnosis performance and superiority among all universal cross-domain fault diagnosis tasks.

TABLE IIICOMPONENTS OF PROPOSED METHOD  

<table><tr><td>Components</td><td>Layers</td><td>Parameter</td></tr><tr><td rowspan="3">Conv_ Block</td><td>Input</td><td>FFT1024→512 in_channels,</td></tr><tr><td>1-D Convolutional Layer (</td><td>out_channels,</td></tr><tr><td>LeakyReLUO</td><td>kernels, stride /</td></tr><tr><td rowspan="2">Dense_ Block</td><td>1-D BatchNormalization ( Fully Connected Layer ()</td><td>out_channels in_features,out_features</td></tr><tr><td>LeakyReLUO 1-D BatchNormalization Conv_Block-1</td><td>out_channels (1,20,5,1)</td></tr><tr><td>Domain feature extractor Fdfe Evidence-</td><td>1-D MaxPooling-1 Conv_Block-2 1-D MaxPooling-2 Dropout Dense_Block</td><td>size=2, stride=2 (20,50,5,1) size=2,stride=2 drop rate=0.5 (6250,256)</td></tr><tr><td>based fault identifier Fef Domain</td><td>Fully Connected Layer ()</td><td>(256,K)</td></tr><tr><td rowspan="3">affiliation discriminator Fdad</td><td>Dense Block-1 Dense_Block-2</td><td>(256,128)</td></tr><tr><td></td><td>(128,64)</td></tr><tr><td>Fully Connected Layer (</td><td>(64,2)</td></tr></table>

TABLE IV NUMERICAL DIAGNOSIS ACCURACY ON CWRU DATASET   

<table><tr><td rowspan="2">Comparison Methods</td><td colspan="7">Tasks in CWRU</td><td rowspan="2">Total Average</td></tr><tr><td>C1</td><td>C2</td><td>C3</td><td>C4</td><td>C5</td><td>C6</td><td>C7</td></tr><tr><td>Basic</td><td>85.60</td><td>100</td><td>65.70</td><td>75.00</td><td>58.43</td><td>50.00</td><td>39.57</td><td>67.76</td></tr><tr><td>DANN</td><td>100</td><td>100</td><td>70.00</td><td>75.00</td><td>71.43</td><td>50.00</td><td>39.71</td><td>72.31</td></tr><tr><td>IWAN</td><td>100</td><td>100</td><td>69.20</td><td>75.00</td><td>69.14</td><td>50.00</td><td>42.86</td><td>72.31</td></tr><tr><td>OSBP</td><td>100</td><td>100</td><td>100</td><td>87.50</td><td>83.71</td><td>74.67</td><td>57.71</td><td>86.23</td></tr><tr><td>HWDAL</td><td>100</td><td>100</td><td>96.00</td><td>89.50</td><td>89.43</td><td>94.00</td><td>85.54</td><td>93.50</td></tr><tr><td>Proposed</td><td>100</td><td>100</td><td>97.00</td><td>94.75</td><td>93.43</td><td>97.75</td><td>88.86</td><td>95.97</td></tr></table>

TABLE V NUMERICAL DIAGNOSIS ACCURACY ON DDS DATASET   

<table><tr><td rowspan="2">Comparison Methods</td><td colspan="7">Tasks in DDS</td><td rowspan="2">Total Average</td></tr><tr><td>D1</td><td>D2</td><td>D3</td><td>D4</td><td>D5</td><td>D6</td><td>D7</td></tr><tr><td>Basic</td><td>57.43</td><td>62.70</td><td>62.14</td><td>57.00</td><td>73.13</td><td>59.40</td><td>49.63</td><td>60.20</td></tr><tr><td>DANN</td><td>86.69</td><td>86.60</td><td>70.14</td><td>56.40</td><td>74.50</td><td>60.00</td><td>49.50</td><td>69.12</td></tr><tr><td>IWAN</td><td>87.57</td><td>97.00</td><td>71.29</td><td>58.60</td><td>64.75</td><td>60.00</td><td>50.00</td><td>69.89</td></tr><tr><td>OSBP</td><td>88.43</td><td>93.00</td><td>75.57</td><td>67.40</td><td>72.25</td><td>67.40</td><td>74.00</td><td>76.86</td></tr><tr><td>HWDAL</td><td>89.00</td><td>93.00</td><td>89.86</td><td>71.00</td><td>87.50</td><td>81.64</td><td>89.75</td><td>85.96</td></tr><tr><td>Proposed</td><td>91.43</td><td>95.60</td><td>93.57</td><td>84.20</td><td>90.00</td><td>83.00</td><td>93.75</td><td>90.22</td></tr></table>

![](images/bf971ba7a69d3159aa6a844476550d6fe1b34a42f5527b5a97d1efe138fa2e79.jpg)  
Fig. 5. Diagnosis results in a line chart. (a) CWRU. (b) DDS.

![](images/3cab246814a3c51b0fb2b94dc0aa9bd39af0834f7ec4be125d6f1d7d552d6bb3.jpg)  
Fig. 6. Feature visualization on task C7. The “circle” is for the source domain, and the “triangle” is for the target domain. Each color denotes a fault type, and the red one denotes “unknown” in the target domain. (a) HWDAL. (b) Proposed.

The fault diagnosis, furthermore, results in the line chart drawn in Fig. 5, Basic, DANN, and IWAN sharply decrease under the UniDA scenario with a decrease in the number of common fault types. HWDAL can achieve UniDA-based fault diagnosis tasks for a hybrid weighted mechanism and a manually set threshold to reject the “unknown” faults. In differing from that, the proposed EDLAN-based fault diagnosis method can identify known faults by judging the confidence and uncertainty of fault samples; moreover, exponential evidence score-based unknown estimation is developed, in which the distribution of evidence scores is adaptively fit for recognizing unknown faults rather than a manually set threshold.

To further show the performance of the proposed EDLANbased fault diagnosis method, feature visualization by $t$ -distributed neighbor embedding (t-SNE) [34] and the receiver operating curves (ROC) are adopted to map the high-dimensional features into 2-D space and reflect the fault diagnosis results of per fault type, respectively. For instance, task C7 and task D7, both in HWDAL and the proposed EDLAN method, are randomly selected and visualized in Figs. 6 and 7. In the experiments, it is obvious that the feature of each fault type in the proposed EDLAN-based fault diagnosis method is much more identifiable than that in HWDAL.

The experimental results also proved that identifying known fault types based on evidence-based fault identifiers can obtain better fault diagnosis performance; moreover, ROC in tasks C4 and D3 of the proposed method are presented in Fig. 8. The larger the area of certain faults means the better the fault diagnosis results.

Besides, the processing speed is further investigated for the proposed method. The computational costs of HWDAL and the proposed method in model training and model testing are tabulated in Table VI, in which tasks C3, C4, D3, and D4 are randomly selected. As shown in Table VI, it is found that the proposed method has a faster processing speed both in model training and testing (for one epoch) compared to HWDAL. For instance, it takes less time for processing all testing samples (500 samples) in task D4, which is practical for real industrial applications.

![](images/2fb958be19f2de50a28e9e845d10665a62ccf2ac52a2d4f159aa03455d3029ce.jpg)  
Fig. 7. Feature visualization on task D7. The “circle” is for the source domain, and the “triangle” is for the target domain. Each color denotes a fault type, and the red one denotes “unknown” in the target domain. (a) HWDAL. (b) Proposed.

![](images/6ec4d05be930866f20f9a6190143cada40bc39fdfb6fb59e348f0daa412f9e25.jpg)  
Fig. 8. ROC of the proposed EDLAN. (a) Task C4. (b) Task D3.

TABLE VI PROCESSING SPEED OF PROPOSED METHOD   

<table><tr><td>Methods</td><td>Time(seconds)</td><td>C3</td><td>C4</td><td>D3</td><td>D4</td></tr><tr><td rowspan="2">HWDAL</td><td>Model Training</td><td>8.21±0.15</td><td>7.29±0.22</td><td>8.69±0.14</td><td>5.21±0.25</td></tr><tr><td>Model testing</td><td>0.19±0.04</td><td>0.16±0.02</td><td>0.26±0.05</td><td>0.18±0.08</td></tr><tr><td rowspan="2">Proposed</td><td>Model Training</td><td>0.39±0.11</td><td>0.33±0.08</td><td>0.53±0.06</td><td>0.38±0.07</td></tr><tr><td>Model testing</td><td>0.15±0.03</td><td>0.09±0.04</td><td>0.18±0.05</td><td>0.08±0.04</td></tr></table>

Above all, experimental results can illustrate the superiority and effectiveness of the proposed EDLAN-based fault diagnosis method in universal cross-domain fault diagnosis.

# V. CONCLUSION

An evidential DL-based adversarial network is proposed for universal cross-domain fault diagnosis of rotary machinery in this study. Without any prior information on the relationship of label space across domains, the proposed EDLAN-based fault diagnosis method can identify the known target fault types with an evidence-based classifier and recognize the underlying unknown target faults with an exponential evidence-based score estimation. Besides, an adversarial training strategy is adopted between domains to extract domain-invariant fault knowledge. Compared to CNN, DANN, IWAN, OSBP, and HWDAL, the proposed EDLAN-based fault diagnosis method shows promising universal cross-domain fault diagnosis results.

Furthermore, some improvements can be further made based on the work in this study. The proposed method can only realize fault diagnosis on a certain unlabeled target domain but is unable to generalize fault knowledge to several target domains; thus, a universal domain generalization framework in cross-domain fault diagnosis is worth investigating in future studies.

# REFERENCES

[1] H. Li, X. Wu, T. Liu, and S. Li, “Rotating machinery fault diagnosis based on typical resonance demodulation methods: A review,” IEEE Sensors J., vol. 23, no. 7, pp. 6439–6459, Apr. 2023.   
[2] N. Jia, Y. Cheng, Y. Liu, and Y. Tian, “Intelligent fault diagnosis of rotating machines based on wavelet time-frequency diagram and optimized stacked denoising auto-encoder,” IEEE Sensors J., vol. 22, no. 17, pp. 17139–17150, Sep. 2022. [3] S. Gawde, S. Patil, S. Kumar, P. Kamat, K. Kotecha, and A. Abraham, “Multi-fault diagnosis of industrial rotating machines using data-driven approach: A review of two decades of research,” Eng. Appl. Artif. Intell., vol. 123, Aug. 2023, Art. no. 106139.   
[4] H. Zhou et al., “Construction of health indicators for condition monitoring of rotating machinery: A review of the research,” Exp. Syst. Appl., vol. 203, Oct. 2022, Art. no. 117297. [5] H. Liang, J. Cao, and X. Zhao, “Multibranch and multiscale dynamic convolutional network for small sample fault diagnosis of rotating machinery,” IEEE Sensors J., vol. 23, no. 8, pp. 8973–8988, Apr. 2023. [6] S. Maurya and N. K. Verma, “Intelligent hybrid scheme for health monitoring of degrading rotary machines: An adaptive fuzzy $c$ -means coupled with 1-D CNN,” IEEE Trans. Instrum. Meas., vol. 72, pp. 1–10, 2023.   
[7] C.-M. Tsai, C.-S. Wang, Y.-J. Chung, Y.-D. Sun, and J.-W. Perng, “Multisensor fusion time-frequency analysis of thruster blade fault diagnosis based on deep learning,” IEEE Sensors J., vol. 22, no. 20, pp. 19761–19771, Oct. 2022.   
[8] D.-T. Hoang and H.-J. Kang, “A survey on deep learning based bearing fault diagnosis,” Neurocomputing, vol. 335, pp. 327–335, Mar. 2019. [9] M. Kim, J. U. Ko, J. Lee, B. D. Youn, J. H. Jung, and K. H. Sun, “A domain adaptation with semantic clustering (DASC) method for fault diagnosis of rotating machinery,” ISA Trans., vol. 120, pp. 372–382, Jan. 2022.   
[10] R. Yan, F. Shen, C. Sun, and X. Chen, “Knowledge transfer for rotary machine fault diagnosis,” IEEE Sensors J., vol. 20, no. 15, pp. 8374–8393, Aug. 2020.   
[11] W. Li, Z. Chen, and G. He, “A novel weighted adversarial transfer network for partial domain fault diagnosis of machinery,” IEEE Trans. Ind. Informat., vol. 17, no. 3, pp. 1753–1762, Mar. 2021.   
[12] W. Zhang, X. Li, H. Ma, Z. Luo, and X. Li, “Open-set domain adaptation in machinery fault diagnostics using instance-level weighted adversarial learning,” IEEE Trans. Ind. Informat., vol. 17, no. 11, pp. 7445–7455, Nov. 2021.   
[13] F. Zhou, S. Yang, H. Fujita, D. Chen, and C. Wen, “Deep learning fault diagnosis method based on global optimization GAN for unbalanced data,” Knowl.-Based Syst., vol. 187, Jan. 2020, Art. no. 104837.   
[14] D. T. Hoang and H. J. Kang, “A motor current signal-based bearing fault diagnosis using deep learning and information fusion,” IEEE Trans. Instrum. Meas., vol. 69, no. 6, pp. 3325–3333, Jun. 2020.   
[15] H. Kaplan, K. Tehrani, and M. Jamshidi, “A fault diagnosis design based on deep learning approach for electric vehicle applications,” Energies, vol. 14, no. 20, p. 6599, Oct. 2021.   
[16] X. Yu et al., “A new cross-domain bearing fault diagnosis framework based on transferable features and manifold embedded discriminative distribution adaption under class imbalance,” IEEE Sensors J., vol. 23, no. 7, pp. 7525–7545, Apr. 2023.   
[17] R. Chen, Y. Zhu, L. Yang, X. Hu, and G. Chen, “Adaptation regularization based on transfer learning for fault diagnosis of rotating machinery under multiple operating conditions,” IEEE Sensors J., vol. 22, no. 11, pp. 10655–10662, Jun. 2022.   
[18] Y. Xiao, H. Shao, S. Han, Z. Huo, and J. Wan, “Novel joint transfer network for unsupervised bearing fault diagnosis from simulation domain to experimental domain,” IEEE/ASME Trans. Mechatronics, vol. 27, no. 6, pp. 5254–5263, Dec. 2022.   
[19] Y. Qin, Q. Qian, J. Luo, and H. Pu, “Deep joint distribution alignment: A novel enhanced-domain adaptation mechanism for fault transfer diagnosis,” IEEE Trans. Cybern., vol. 53, no. 5, pp. 3128–3138, May 2023.   
[20] H. Cao, H. Shao, B. Liu, B. Cai, and J. Cheng, “Clustering-guided novel unsupervised domain adversarial network for partial transfer fault diagnosis of rotating machinery,” IEEE Sensors J., vol. 22, no. 14, pp. 14387–14396, Jul. 2022.   
[21] Q. Qian, Y. Qin, J. Luo, and S. Wang, “Partial transfer fault diagnosis by multiscale weight-selection adversarial network,” IEEE/ASME Trans. Mechatronics, vol. 27, no. 6, pp. 4798–4806, Dec. 2022.   
[22] Z. Su, W. Jiang, Y. Zhao, S. Feng, S. Wang, and M. Luo, “Cross-domain open-set fault diagnosis based on target domain slanted adversarial network for rotating machinery,” IEEE Trans. Instrum. Meas., vol. 72, pp. 1–12, 2023.   
[23] X. Yu, Z. Zhao, X. Zhang, X. Chen, and J. Cai, “Statistical identification guided open-set domain adaptation in fault diagnosis,” Rel. Eng. Syst. Saf., vol. 232, Apr. 2023, Art. no. 109047.   
[24] W. Zhang, X. Li, H. Ma, Z. Luo, and X. Li, “Universal domain adaptation in fault diagnostics with hybrid weighted deep adversarial learning,” IEEE Trans. Ind. Informat., vol. 17, no. 12, pp. 7957–7967, Dec. 2021.   
[25] H. Ajakan, P. Germain, H. Larochelle, F. Laviolette, and M. Marchand, “Domain-adversarial neural networks,” 2014, arXiv:1412.4446.   
[26] Y. Ganin et al., “Domain-adversarial training of neural networks,” J. Mach. Learn. Res., vol. 17, no. 1, pp. 2030–2096, Apr. 2016.   
[27] M. Sensoy, L. Kaplan, and M. Kandemir, “Evidential deep learning to quantify classification uncertainty,” in Proc. Adv. Neural Inf. Process. Syst., vol. 31, 2018, pp. 1–11.   
[28] K. Sentz and S. Ferson, “Combination of evidence in Dempster– Shafer theory,” Sandia Nat. Lab., Albuquerque, NM, USA, Tech. Rep. SAND2002-0835, 2002, doi: 10.2172/800792.   
[29] I. Loshchilov and F. Hutter, “SGDR: Stochastic gradient descent with warm restarts,” 2016, arXiv:1608.03983.   
[30] W. A. Smith and R. B. Randall, “Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study,” Mech. Syst. Signal Process., vol. 64, pp. 100–131, Dec. 2015.   
[31] G. Yaroslav and V. Lempitsky, “Unsupervised domain adaptation by backpropagation,” in Proc. ICML, Jul. 2015, pp. 1180–1189.   
[32] J. Zhang, Z. Ding, W. Li, and P. Ogunbona, “Importance weighted adversarial nets for partial domain adaptation,” in Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit., Jun. 2018, pp. 8156–8164.   
[33] J. Fu, X. Wu, S. Zhang, and J. Yan, “Improved open set domain adaptation with backpropagation,” in Proc. IEEE Int. Conf. Image Process. (ICIP), Sep. 2019, pp. 153–168.   
[34] L. V. Maaten and G. E. Hinton, “Visualizing data using t-SNE,” J. Mach. Learn. Res., vol. 9, pp. 2579–2605, 2008.

![](images/0c43fd48869b7836a06881eb6d145641f416dbea500c62bb85a8a8d60dcade57.jpg)

![](images/3762c4bf4f7fae5fa3a21f1e99b3151d3620eaaa069e9643a44322a91e008947.jpg)

Bo Zhang received the B.S. degree in data and intelligence of manufacturing from Sichuan Agricultural University, Sichuan, China, in 2007.

He is currently a Professorate Senior Engineer at Chongqing Polycomp International Co., Ltd, Chongqing, China. He has been engaged in research on advanced and intelligent manufacturing since graduation.

Song Feng (Member, IEEE) received the Ph.D. degree from Xi’an Jiaotong University, China, in 2016.

He is currently an Associate Professor at the School of Advanced Manufacturing Engineering, Chongqing University of Posts and Telecommunications. His research is focused on real-time monitoring techniques of lube oil.

![](images/6d7c3276e1ffd9bfdaaa25f3369df6e649cfd2aad48672e58efa274d9d92c4e0.jpg)

![](images/fd530847b2541588374f9a920869c78231c95d02d8c2b8969296389fcfb0545b.jpg)

Zuqiang Su received the Ph.D. degree in mechanical engineering from Chongqing University, Chongqing, China, in 2015.

He is currently an Associate Professor at Chongqing University of Posts and Telecommunications, Chongqing, China. His main research interests include service safety and life prediction of mechanical and electrical equipment, and mechanical signal processing.

Leiming Cui received the master’s degree in mechanical engineering from Xi’an Jiaotong University, in 2013.

He is currently a Professorate Senior Engineer at Chongqing Polycomp International Co., Ltd, Chongqing, China. He has been engaged in research on advanced manufacturing and enterprise informatization since graduation.

![](images/4237e1772b5e79fe3b55c56bb5b986e0bdc71fe4a05d212fada248f594eb7ce8.jpg)

Weilong Jiang received the B.S. degree in mechanical and electronic engineering from Chongqing University of Posts and Telecommunications, Chongqing, China, in 2021, where he is currently pursuing the M.S. degree in mechanical engineering.

His research interests include intelligent fault diagnosis, health monitoring, and transfer learning.

![](images/ada3caf3810ebb82fa308c90ef6555eed09cea7b88e091f2b0c975d600f43eb8.jpg)

Yi Qin (Senior Member, IEEE) received the B.Eng. and Ph.D. degrees in mechanical engineering from Chongqing University, Chongqing, China, in 2004 and 2008, respectively.

He has been with Chongqing University, where he is currently a Professor at the College of Mechanical and Vehicle Engineering since January 2009. He has authored or coauthored more than 150 papers and holds 26 invention patents. His current research interests include deep learning, fault diagnosis, and prognosis.
# An open set compound fault diagnosis method for gearboxes based on weighted domain adaptation

Zhitao Xu   
School of Mechanical Engineering   
Beijing University of Chemical   
Technology   
Beijing, China   
18811362808@163.com   
Xingwei Tong   
School of Mechanical Engineering   
Beijing University of Chemical   
Technology   
Beijing, China   
tongxingwei123@163.com   
Liuyang Song   
School of Mechanical Engineering   
Beijing University of Chemical   
Technology   
Beijing, China   
xq_0703@163.com   
Huaqing Wang\*   
School of Mechanical Engineering   
Beijing University of Chemical   
Technology   
Beijing, China   
hqwang@mail.buct.edu.cn

Abstract—Due to long-term work under complex working conditions, gear wear, cracks, chipped teeth, bearing damage, and other faults easily occur in the gearbox, and different faults easily affect each other. Under the same working conditions, the fault diagnosis of gearbox using deep learning method has been widely studied. However, due to the variable and open working conditions of the gearbox, there is less labeled data available, and the fault category in the target domain is unknown, often including unknown fault categories outside the source domain, which makes the conventional deep learning model unable to achieve high diagnostic accuracy. To solve this problem, we propose an open set fault identification method based on adaptive weighting domain. By evaluating the similarity between the features of samples in each target domain and various features in the source domain, the weight is allocated to the samples in the target domain, to promote the separation of different classes in the target domain in the feature space, and correctly align the corresponding classes in the source domain, and achieving continuous fault diagnosis through continuous confrontation between various modules in the model. The method is verified in two rotating machinery datasets, and the results show that the method is effective and superior in the open set composite fault diagnosis of gearbox.

Keywords—compound fault diagnosis, deep learning, transfer learning, open set domain adaptation

# I. INTRODUCTION

In modern industrial production, the equipment is becoming more and more automatic and continuous with development. The fault of mechanical equipment parts during operation will lead to machine stops, production interruption, and even casualties. As one of the widely used mechanical connectors, the gearbox has the advantages of strong compression resistance and high transmission efficiency. However, due to the complex and harsh working environment, gears, bearings, and other components are prone to fault [1]. Therefore, accurate and efficient fault diagnosis methods for gearboxes under different working conditions are of great significance in maintaining the stable operation of equipment [2][3].

When deep learning is applied to fault diagnosis [4][5], data distribution under different working conditions or fault sizes is different, and the model performance is prone to be significantly reduced. To solve the above problems, many scholars have introduced domain adaptive models to learn the source domain feature information with labels to identify unknown samples under different working conditions.

Although transfer learning has made some achievements in cross working condition fault diagnosis, in the face of complex and open equipment operating environments and fault categories not included in source domain data, the closed set fault diagnosis model is no longer applicable, and how to achieve extraordinary results in open set fault diagnosis has become a new research hotspot. In [6], a deep learning method based on balanced adaptation regularization transfer is proposed. By minimizing the experiential risk loss of source domain and target domain, the goal of domain adaptation is realized, and the fault diagnosis problem under variable working conditions can be well solved. However, the feature extraction process of this method is greatly affected by human factors, which can not meet the requirements of the intelligent era. In [7], an adversarial learning framework is proposed to acquire unbalanced label information through a global discriminator and local discriminator to learn different features of the domain to solve the cross domain fault diagnosis problem of unbalanced data. However, this method involves many model parameters, so it is important to further analyze the influence of parameters on model performance. In [8], the attention mechanism is used to construct a new onedimensional convolutional neural network, which realizes subdomain adaptation through a few number of label samples, thus completing the purpose of fault diagnosis. However, this method needs some prior knowledge and cannot meet the needs of practical diagnosis.

Although transfer learning has made some achievements in cross working condition fault diagnosis, in the face of complex and open equipment operating environments and fault categories not included in source domain data, the closed set fault diagnosis model is no longer applicable, how to achieve extraordinary results in open set fault diagnosis has become a new research hotspot. Reference [9] proposed that the input samples' invariant features and the target domain's non-shared class features are learned using the bilateral weighted adversary network model. The fault category samples not included in the source domain are separated by combining the extreme value theory. Reference [10] proposes a domain generalization model for open set fault diagnosis, which uses outlier detection module to identify new fault category samples in the target domain. Although these methods have achieved many gratifying results, their performance still needs to be further explored for the complexity of compound faults.

Aiming at the gearbox open set compound fault diagnosis problem, we propose a weighted domain adaptation open set fault diagnosis method, which includes a feature extraction module, weighting module, and classification modules. The main contributions of this paper are as follows:

1) For the problem of negative migration in open set compound fault diagnosis, we designed weighting modules through different measurement methods to evaluate the similarity between the target domain samples and known categories, and to promote the separation of positive migration between shared classes and non shared class samples by allocating weights.

2) In order to achieve continuous and stable diagnosis, a weighted binary cross entropy loss function is constructed, and an open set compound fault diagnosis method based on weighted domain adaptation is proposed, which can realize open set compound fault diagnosis in different conditions.

3) The open set compound diagnosis performance of the model is verified in the gearbox data set, and the anti noise performance of the model is verified in the industrial pump data set, which proves that the method has superiority and applicability.

# II. PROPOSED METHOD

# A. Problem Description

In cross condition fault diagnosis, the source domain contains label information, and the target domain does not have label information. Set $\{ x _ { i } ^ { s } , y _ { i } ^ { s } \}$ and $\{ x _ { i } ^ { t } , y _ { i } ^ { t } \}$ t o represent the source domain, target domain sample, and labels. In the open set problem, there are fault categories in the target domain that does not exist in the source domain. The shared categories are represented by $Y$ , and set labels form 0 to M; The unknown category in the target domain is represented by $\overline { { Y } }$ , and the label is set to $\mathbf M + 1$ .

# B. Proposed Method

In the open set domain adaptation by backpropagation (OSBP) [11], this method can identify unknown class samples, but due to non-shared samples in the target domain, which will degrade the recognition accuracy. This paper assigns weights to the samples through the weighting module to separate unknown class samples, and promote the positive migration of the known classes in the target domain to the corresponding classes in the source domain. This method's training flow and network structure are shown in Fig. 1.

First, the samples are mapped to the feature space through the feature extraction module $G$ to obtain the highdimensional feature representation of the input samples, as shown in (1):

Where $F _ { i } ^ { s }$ and $F _ { i } ^ { t }$ are the high-dimensional features of the $i$ -th source and target domains.

For the features of the source domain samples, the standard cross entropy is calculated according to the label information, as shown in (2), which is used to train the model to correctly recognize the shared class samples.

$$
L _ { C } = \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } L _ { C E } ( F _ { i } ^ { s } , \mathbf { y } _ { i } ^ { s } )
$$

Where $n _ { s }$ is the number of samples in the source domain, and $L _ { C E }$ is the standard cross entropy.

For the sample features of the target domain, the similarity between them and the categories of the source domain is calculated by the weighting module $W$ and converted into weights. The weighting module is composed of a similarity classifier and Euclidean distance. The similarity classifier maintains the accurate recognition of the source domain samples as the training target. It calculates the probability that the target domain samples are recognized as shared classes through the leaky-softmax function [12], as shown in (3).

$$
w _ { 1 j } = \sum _ { i = 1 } ^ { M } C _ { 1 } ^ { i } ( F _ { j } ^ { t } )
$$

Where $w _ { I j }$ is the sum of the similarity between the $j \cdot$ -th target domain sample and the known classes, and $C _ { 1 } ^ { i } ( F _ { j } ^ { t } )$ is the likelihood that the target domain sample is recognized as the $i$ -th class by the classifier.

The expression of the leaky-softmax function is as follows,

$$
w _ { 1 } ( z ) = { \frac { \exp ( z ) } { M + \displaystyle \sum _ { k = 1 } ^ { M } \exp ( z _ { k } ) } }
$$

Where $z$ is the output of the classifier and $z _ { k }$ is the $k$ -th dimension of the vector $z$ . The sum of the output of this function is the probability that the target domain samples are recognized as known categories by the model, that is, the similarity with the source domain.

To adjust the weight and increase its stability, calculate the Euclidean distance between each target domain feature and the source domain sample, as shown in (5), and normalize the obtained results to [0,1].

$$
w _ { 2 k } = \sum _ { i = 1 } ^ { n _ { s } } \sqrt { \sum _ { m = 1 } ^ { n _ { F } } ( F _ { k , m } ^ { t } - F _ { i , m } ^ { s } ) ^ { 2 } }
$$

Where $n _ { F }$ is the dimension of feature. Then generate weights for samples of each target domain according to the calculated results, as shown in (6).

$$
\begin{array} { r } { F _ { i } ^ { t } = G ( \boldsymbol { x } _ { i } ^ { t } ) } \\ { F _ { i } ^ { s } = G ( \boldsymbol { x } _ { i } ^ { s } ) } \end{array}
$$

$$
w _ { j } = w _ { 1 j } ( 1 { - } w _ { 2 j } )
$$

Where $w _ { j }$ is the weight generated by the weighting module for the $j$ -th sample.

The classification module $C$ classifies the samples into $M { + } 1$ categories. By calculating the binary cross entropy loss

![](images/0595ceed428be697a07b09683b2239b2ce8afcfc0a464101ee5cc14b0a33f45a.jpg)  
Fig. 1. The training steps and model structure of the proposed method

of the probability that the sample is divided into unknown classes and the set threshold $t .$ , the function of separating unknown class samples is achieved, as shown in (7).

$$
\begin{array} { r l } & { L _ { t } ^ { i } = t \log ( p ( y = M + 1 | x _ { i } ^ { t } ) ) } \\ & { - ( 1 - t ) \log ( 1 - p ( y = M + 1 | x _ { i } ^ { t } ) ) } \end{array}
$$

Where $\scriptstyle { t = 0 . 5 }$ , $L _ { _ { t } } ^ { i }$ is the binary cross-entropy loss of the $i$ -th target domain sample, and $p = \left( y = M + 1 | x _ { i } ^ { t } \right)$ is the probability that the target domain sample is identified as a non-shared class.

Add weight to each sample in the backpropagation process to obtain the weighted binary cross entropy loss, as shown in (8).

$$
L _ { d } = ( \sum _ { i = 1 } ^ { n _ { t } } L _ { t } ^ { i } w _ { i } ) / ( n _ { t } \sum _ { i = 1 } ^ { n _ { t } } w _ { i } )
$$

Where $n _ { t }$ is the number of samples in the target domain, and $L _ { d }$ is the total loss.

The training objective of the proposed method is shown in (9). Through Gradient Reversal Layer (GRL), the classification and feature extraction modules form a confrontation to achieve a continuous and stable diagnosis.

$$
\begin{array} { l } { \displaystyle \operatorname* { m i n } _ { G } L _ { c } - L _ { d } } \\ { \displaystyle \operatorname* { m i n } _ { C } L _ { c } + L _ { d } } \\ { \displaystyle \operatorname* { m i n } _ { C 1 } L _ { c 1 } } \end{array}
$$

# III. EXPERIMENTS

In this part, the proposed method is verified by experimental verification on the gearbox fault dataset and comparison with other methods.

# A. Datasets description

As shown in Fig. 2, the laboratory gearbox test rig mainly includes gear and bearing. The state of the gear is divided into the chipped tooth, root wear, and normal, and the state of the bearing is divided into inner race fault and outer race fault. At three speeds of 1200rpm, 1500rpm, and $1 8 0 0 r p m$ , six state data of bearing inner race and gear root wear compound fault (IR), bearing inner race and gear chipped tooth compound fault (IT), bearing inner race fault (I), bearing outer race and gear root wear compound fault (OR), bearing outer race and gear chipped tooth compound fault (OT) and bearing outer race fault (O) are collected at a sampling frequency of $1 0 0 k H z$ .

![](images/57c7d9fc4ce4da247c4702794d609561b87f090b54714c224e4a1356d911cf3e.jpg)  
Fig. 2. The laboratory gearbox test rigs. （a）Gear chipped tooth, （b） Gear root wear, （c）Bearing outer race fault, （d）Bearing inner race fault

# B. Experiment settings

When designing transfer tasks, select different tasks to correspond to different shared classes to reduce the impact of fault types on experimental results, as shown in Table Ⅰ.

Normalize each type of data collected to [0,1]. A grayscale image sample is made with 1024 as a single sample length. In the source domain, the number of samples for each type of fault is 1500. In the target domain, the number of samples for each type of fault in the shared part with the source domain is 1000, and the number of samples for each type of fault in the unshared part is 500.

TABLE I. THE EXPERIMENTAL SETUP FOR THE GEARBOX DATASET   

<table><tr><td>Task</td><td>Source</td><td>Target</td><td>Shared Class</td></tr><tr><td>al</td><td>1200</td><td>1500</td><td>OT、IT、I</td></tr><tr><td>a2</td><td>1500</td><td>1200</td><td>OT、IT、I</td></tr><tr><td>a3</td><td>1500</td><td>1800</td><td>IR、IT、I</td></tr><tr><td>a4</td><td>1800</td><td>1500</td><td>IR、IT、I</td></tr><tr><td>a5</td><td>1200</td><td>1800</td><td>IR、 OT、I</td></tr><tr><td>a6</td><td>1800</td><td>1200</td><td>IR、OT、I</td></tr></table>

# C. Competitors

To verify the performance of the proposed method in open set compound fault diagnosis, some common domain adaptive methods are selected for comparison in experiments. (1) Deep CORAL: This method reduces the difference of feature distribution by aligning the statistical features of source domain and target domain in the feature space. (2) DANN: As a typical domain adaptive neural network, this method correctly identifies test samples through continuous confrontation between feature extractor and domain classifier in training. (3) OSBP: As the base model before improvement, this method has the function of separating the target domain non-shared samples while the shared samples are identified in the feature sample space.

# D. Experimental results

Table Ⅱ lists the accuracy of the diagnosis task of this method and the comparison method on the gearbox dataset. By comparing with Deep CORAL and DANN, it can be found that the diagnostic accuracy of this method is greater than that of the conventional domain adaptation method on six diagnostic tasks. The average accuracy of conventional domain adaptation methods is about $64 \%$ , which is close to the share of shared classes in the target domain samples. We will further explore whether these methods can separate unknown class samples through the results of feature visualization and the target domain confusion matrix diagram. Similarly, the accuracy rate of the proposed method in all diagnostic tasks is higher than that of OSBP. The accuracy rate of OSBP exceeds the proportion of shared samples in the target domain, which is greatly improved compared with the conventional domain adaptation method. The average accuracy rate exceeds $80 \%$ , and some non shared samples can be separated, but there is still a large room for improvement in the recognition accuracy rate.

In addition, it can be found that the accuracy of the proposed method in all diagnostic tasks is more than $90 \%$ which is more than $1 0 \%$ higher than the average accuracy rate of the method before improvement, and more than $2 5 \%$ higher than the accuracy rate of the conventional domain adaptation method, which can better realize the identification of gearbox compound faults.

TABLE II. THE CLASSIFICATION ACCURACY OF PROPOSED AND OTHER METHODS ON THE LAB GEARBOX DATASET $( \% )$   

<table><tr><td>Task</td><td>CORAL</td><td>DANN</td><td>OSBP</td><td>Proposed</td></tr><tr><td>al</td><td>65.84</td><td>65.27</td><td>84.62</td><td>91.09</td></tr><tr><td>a2</td><td>65.20</td><td>65.18</td><td>86.10</td><td>94.96</td></tr><tr><td>a3</td><td>65.36</td><td>63.90</td><td>81.00</td><td>90.07</td></tr><tr><td>a4</td><td>65.60</td><td>63.84</td><td>79.69</td><td>93.30</td></tr><tr><td>a5</td><td>62.69</td><td>63.22</td><td>78.73</td><td>91.51</td></tr><tr><td>a6</td><td>63.11</td><td>63.53</td><td>78.22</td><td>90.73</td></tr><tr><td>AVG</td><td>64.63</td><td>64.16</td><td>81.39</td><td>91.94</td></tr></table>

![](images/7f6d8df022e49253f66ed3cf78ad61a26009959fc672c3982be03783842451a6.jpg)  
Fig. 3. Confusion matrix of target domain results for transfer task a4

# E. Feature visualization and confusion matrix

Take diagnostic task a4 as an example. The confusion matrix of the diagnosis results of the target domain in task a4 is shown in Fig. 3. Randomly select some training and testing samples for feature visualization through the t-SNE algorithm, as shown in Fig. 4.

![](images/00198880ebc2f34552e7162ce18df961bffcd46dc3ef73658223485e30bd02c8.jpg)  
Fig. 4. Feature visualization for transfer task a4

It can be observed that the convention domain adaptation methods can only align the shared classes of the source domain and the target domain in the feature space, and the diagnostic accuracy In the sharing section can exceed $9 5 \%$ . Still, the models can not separate the shared class samples from the non-shared ones. For the OSBP, it can identify some unknown class samples, but the diagnostic accuracy of shared class samples is reduced due to the negative migration problem. In the proposed method, the weighting module promotes the positive migration of shared class samples in the target domain to the corresponding classes in the source domain in the feature space. The results show that the shared categories can be well aligned in the feature space, and the recognition accuracy reaches more than $94 \%$ . Moreover, the non-shared samples can be better separated, and their recognition accuracy can get $9 0 \%$ . The aliasing phenomenon of models in the feature space is significantly reduced.

# $F$ . Test on adaptability

In the actual project, the noise interference of the collected vibration signal is greater than that of the signal collected in the laboratory. To demonstrate the noise resistance and adaptability of the proposed model, the overhung impeller centrifugal pump dataset collected in the industrial scene is selected for verification. The overhung impeller centrifugal pump is shown in Fig. 5. The four state data of normal, bearing inner race fault, bearing outer race fault and bearing roller fault are collected at 743rpm and 1485rpm, The data processing method is consistent with the gearbox dataset, and the bearing roller fault is selected as the unshared part samples in the target domain.

![](images/dbd8d95567c688150a891032755d1b9a473b089b033deaa83ff0ce0e928c1f31.jpg)  
Fig. 5. The overhung impeller centrifugal pump

The target domain confusion matrix of the experimental results is shown in Fig. 6. Experiment b1 uses the data collected at 743rpm as the source domain and 1485rpm as the target domain, the accuracy of the proposed method in the target domain can over $9 7 \%$ . Similarly, The b2 uses the data collected at 1485rpm as source domain and 743rpm as the target domain, the accuracy of this method in the target domain is close to $94 \%$ . It can be inferred that the model of this method shows good adaptability under noise interference.

![](images/edacd141acd912ebd8bf7cd21ccc966dafe6aecef92e1a5fec892e4930415b38.jpg)  
Fig. 6. Confusion matrix of target domain results for the overhung impeller centrifugal pump dataset. (a)743rpm→1485rpm, (b)1485rpm→743rpm

# IV. CONCLUSION

Aiming at the problems existing in gearbox open set compound fault diagnosis, we propose an open set compound fault diagnosis method based on weighted domain adaptation, which calculates the similarity between the sample features in the target domain and source domain through the weighting module. It assigns significant weight to samples with high similarity to promote the forward migration between shared class samples in the source domain and target domain and the separation of non shared parts in test samples. The method is validated in the laboratory gearbox fault dataset, and the results show that the method is effective and superior in the gearbox open set compound fault diagnosis.

Although this method has achieved excellent results in open set fault diagnosis of the same equipment under different working conditions, there are significant differences in the datasets collected in different equipment in practical applications, which will have a great impact on the model performance. Therefore, this will be a problem to be solved in future research.

# ACKNOWLEDGMENTS

This work was supported by the National Natural Science Foundation of China (Grant NO.52075030), the Beijing Natural Science Foundation (Grant NO.3224067), the Joint Project of BRC-BC (XK2020-04), the Open Fund Project of Key Laboratory Hunan Province of Health Maintenance Mechanical Equipment (2021JXKFJJ01).

# REFERENCES

[1] J. Yu, X. Zhou, L. Lu and Z. Zhao, "Multiscale dynamic fusion global sparse network for gearbox fault diagnosis," IEEE Transactions on Instrumentation and Measuremen, vol. 70, pp. 1-11, 2021, Art no. 3516111, doi: 10.1109/TIM.2021.3076855.

[2] C. Han, W. Lu, P. Wang, L. Song, and H. Wang, “A recursive sparse representation strategy for bearing fault diagnosis,” Measurement., vol.187, Art no.110360, 2022.   
[3] J. Li, H. Wang, and L. Song, “A novel sparse feature extraction method based on sparse signal via dual-channel self-adaptive TQWT,” Chinese Journal of Aeronautics. J. vol. 34, pp.157–169, 2021.   
[4] P. Wang, L. Song, X. Guo, H. Wang and L. Cui, "A high-stability diagnosis model based on a multiscale feature fusion convolutional neural network," IEEE Transactions on Instrumentation and Measurement. J. vol. 70, pp. 1-9, 2021.   
[5] H. Tang, Z. Liao, P. Chen, D. Zuo and S. Yi, "A robust deep learning network for low-speed machinery fault diagnosis based on multikernel and RPCA," IEEE/ASME Transactions on Mechatronics. J. vol. 27, pp. 1522-1532, 2022.   
[6] Q. Hu, X. Si, A. Qin, Y. Lv and M. Liu, "Balanced adaptation regularization based transfer learning for unsupervised cross-domain fault diagnosis," IEEE Sensors Journal. J. vol. 22, pp. 12139-12151, 2022.   
[7] J. Kuang, G. Xu, T. Tao and Q. Wu, "Class-imbalance adversarial transfer learning network for cross-domain fault diagnosis with imbalanced data," IEEE Transactions on Instrumentation and Measurement. J. vol. 71, pp. 1-11, 2022.   
[8] Y. Wang, J. Yan, X. Ye, Q. Jing, J. Wang and Y. Geng, "Few-shot transfer learning with attention mechanism for high-voltage circuit breaker fault diagnosis," IEEE Transactions on Industry Applications. J. vol. 58, no. 3, pp. 3353-3360, 2022.   
[9] X. Yu, Z. Zhao, X. Zhang and Q. Zhang, "Deep-learning-based open set fault diagnosis by extreme value theory," IEEE Transactions on Industrial Informatics, vol. 18, no. 1, pp. 185-196, 2022.   
[10] C. Zhao and W. Shen, “Adaptive open set domain generalization network: Learning to diagnose unknown faults under unknown working conditions,” Reliability Engineering & System Safety, vol. 226, Art no.108672, 2022.   
[11] K. Saito, S. Yamamoto, Y. Ushiku and T. Harada, “Open set domain adaptation by backpropagation,” Computer Vision – ECCV 2018, pp. 156-171, 2018.   
[12] Z. Cao, K. You, M. Long, J. Wang and Q. Yang, "Learning to transfer examples for partial domain adaptation," 2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pp. 2980-2989, 2019.
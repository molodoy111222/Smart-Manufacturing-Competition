# Gearbox Fault Diagnosis Based on Local Domain Adaptation Network under Different Working Conditions

Zhuang Ye   
School of Mechanical Engineering   
Tongji University   
Shanghai, China   
yezhuang@tongji.edu.cn

Mingyan Ma COMAC Shanghai Aircraft Manufacturing Shanghai, China mamingyanmr@163.com

Peilun Liu COMAC Shanghai Aircraft Manufacturing Shanghai, China 906288851@qq.com

Jianbo Shao   
Pinghu Laboratory   
Zhejiang, China   
snowwind_hit@163.com

Jianbo $\mathrm { Y u } ^ { 1 , 2 }$ School of Mechanical Engineering1 Tongji University1, Longmen Laboratory2 Shanghai, China1,Henan, China2 jianboyu.bob@gmail.com

Abstract—Fault diagnosis is essential to ensure the reliability of the mechanical systems. However, the working conditions of mechanical systems are highly extreme and varying. This results in the significant domain shift between different domains. In this paper, a transfer learning method, named local domain adaptation network (LDANet) is proposed for fault classification. Firstly, a subdomain adaptation model is proposed to perform fault classification. Secondly, a local feature metric is adapted in LDANet to align the local features of two domains in the class level. Thirdly, a convolutional network-based generator is utilized to obtain common features and a fully connected layer-based generator is adopted to extract specific features. Finally, a gearbox fault diagnosis test is utilized to demonstrate the performance of LDANet. The comparison tests indicate that LDANet obtains the best fault diagnosis performance among other transfer learning methods.

Keywords—transfer learning, gearbox, fault diagnosis, deep learning, domain adaptation.

# I. INTRODUCTION

Gearbox plays a vital role in mechanical systems for transferring power. However, due to the long-time operation and the harsh working conditions, gearbox will inevitably fail, which will cause the machine shutdown even economic losses [1]. Thus, it is necessary to implement accurate health monitoring and fault diagnosis of gearbox. Many studies on the fault diagnosis of mechanical systems [2] are proposed in the past decades. Typical signal processing methods, such as wavelet transform, Fourier transform, etc. have been widely used to perform fault diagnosis. However, these methods are generally considered as the pre-processing methods. Because the signals obtained from machines are usually noised and non-linear. Generally, a classification method is required after signal processing method for fault diagnosis.

Compared with signal processing methods, deep learning methods can automatically implement feature learning and classification by using multiple nonlinear transformation. Thus, deep neural networks (DNNs) are adopted for fault diagnosis [3]. Gao et al. developed a deep belief network (DBN) model for fault recognition of bearings [4]. Mao et al. conducted a stacked autoencoder (SAE) for bearing fault classification [5]. Moreover, in order to implement wind turbine gearbox fault diagnosis, a novel SAE for multi-level denoising is proposed [6].

Among these DNNs, convolutional neural networks (CNNs) can adaptively implement feature learning due to the use of local connection and weight sharing. Gao et al. utilized empirical model decomposition (EMD) to remove the noises and extract impulses, then a one-dimension (1-D) CNN is developed to process the selected intrinsic mode functions (IMFs) and implement fault classification [7]. Ye et al. used CNN to extract impulses of vibration signals and applied it for fault diagnosis [8]. Moreover, a special CNN structure is proposed for gearbox fault recognition, where a morphological layer is adopted to process signals [9]. Yin et al. applied a multi-scale residual neural network (ResNet) and applicate it for wind turbine gearbox fault diagnosis [10]. However, these CNNs-based models only consider single working condition. In the real industrial application, the machinery generally work in varying working conditions. This results that these deep learning models will be invalid for different operation conditions [11].

Transfer learning is an effective tool [12] for fault classification under different operation conditions. By using domain adaptation methods, it can narrow the distribution shift between different domains. Lu et al. used a universal transfer learning method to handle the issue of distribution shift for machinery fault recognition [13]. Wang et al. applied a subdomain adaptation network for unlabeled-samples fault diagnosis [14]. Ye et al. used multi-source information to perform fault recognition under multiple conditions, where negative correlation learning is adopted to obtain the diverse features from multiple source domains [15].

In order to solve above issue, a transfer learning method, named local domain adaptation network (LDANet) is developed in this paper. The main contributions of this paper are listed as follows: (1) A subdomain adaptation model is applied for fault diagnosis considering data distribution discrepancy. (2) A feature transferring metric is used in LDANet to align subdomain features of source domain and target domain. (3) A two-stage feature extraction strategy is adapted in LDANet, where a convolutional network is utilized to extract common features and a fully connected layer is utilized to extract domainspecific features. A gearbox fault diagnosis case is utilized to validate the performance of LDANet. The experimental results demonstrate that LDANet provided a better fault diagnosis performance than other methods.

The rest of this article are presented as follows: The proposed method, LDANet is presented in Section II. Section III presents the fault diagnosis experiment analysis. Finally, Section IV provides the conclusion.

# II. LOCAL DOMAIN ADAPTATION NETWORK

Machineries are generally in varying working conditions. It is challenging to perform fault diagnosis considering varying working conditions. In this study, LDANet is presented for fault diagnosis of gearbox. Fig. 1 presents the architecture of LDANet. It consists of feature generator (common and specific), subdomain adaptor, i.e., local maximum mean discrepancy (LMMD) [16] and fault classifier. Common feature generator is used to extract universal features of two domains. Then the extracted features of two domains are input into subdomain adaptor to implement local feature alignment. After subdomain adaptation, the domain-invariant features are input into fault classifier for fault diagnosis.

![](images/858f30121594d5e1cc5b2ca3ab64f9dee94e83e68562781b78f8f1b11bdbfabb.jpg)  
Fig. 1. LDANet.

# A. Feature Generator

As presented in Fig. 2, the feature generator consists of common feature generator and specific feature generator. The former is constructed based on convolutional layer and max pooling layer. Besides, the latter constructed based on fully connected layers. It should be noted that the specific feature generators of two domains are mutually independent.

where $x _ { s , t }$ denotes the original signals from two domains. $K$ is the convolutional kernel and $^ { b }$ is the bias. $C _ { s , \ t }$ is the convolutional features of two domains. $F _ { s , t } ^ { c o m m o n }$ denotes the obtained common features of different domains.

Then, these obtained features are respectively feed into specific feature generator of source domain and target domain for further feature learning:

![](images/507cb71f25b96d96b2da5d0145aca5eb15e052c5c5f3ad1e002e48d68e6fffc2.jpg)  
Fig. 2. Feature generator of LDANet.

Firstly, the original signals of two domains are input into the common feature generator for feature extraction:

$$
\begin{array} { l } { { C _ { s , t } = f ( \sum K ^ { * } x _ { s , t } + b ) } } \\ { { F _ { s , t } ^ { c o m m o n } = \operatorname* { m a x p o o l } ( C _ { s , t } ) } } \end{array}
$$

$$
F _ { s } ^ { s p e c i f i c } = f ( w _ { s } F _ { s } ^ { c o m m o n } + b _ { s } )
$$

$$
F _ { t } ^ { s p e c i f i c } = f ( w _ { t } F _ { t } ^ { c o m m o n } + b _ { t } )
$$

where $w _ { s }$ and $w _ { t }$ are respectively the weight matrix of source and target domains. bs and bt are the bias. Fsspecifi c and Ftspecific are respectively obtained domain specific features of source and target domains.

# $B$ . Subdomain Adaptation

In order to perform feature transferring, MMD has been used in the field of domain adaptation, which is a applied to calculate the distribution shift of different domains. However, it mainly focus on the global distribution differences, the local distribution differences are ignored. Thus, LMMD is developed in order to align features from different domains considering global and local distribution simultaneously. The calculate process of LMMD is presented as follows:

$$
\begin{array} { r l } { \mathrm { L M M D } = \displaystyle \frac { 1 } { C } \sum _ { c = 1 } ^ { C } \Bigg \| \sum _ { x _ { i } ^ { \prime } \in D ^ { \prime } } w _ { i } ^ { c \times } \phi ( x _ { i } ^ { \prime } ) - \sum _ { x _ { j } ^ { \prime } \in D ^ { \prime } } w _ { j } ^ { c } \phi ( x _ { j } ^ { \prime } ) \Bigg \| _ { \mathbb { H } } ^ { 2 } } & { } \\ { = \displaystyle \frac { 1 } { C } \sum _ { c = 1 } ^ { C } \Bigg [ \sum _ { i = 1 } ^ { n _ { \ast } } \sum _ { j = 1 } ^ { n _ { \ast } } w _ { i } ^ { c \times } w _ { j } ^ { c \times } k \left( F _ { i } ^ { s } , F _ { j } ^ { s } \right) } & { } \\ { + \sum _ { i = 1 } ^ { n _ { \ast } } \sum _ { j = 1 } ^ { n _ { \ast } } w _ { i } ^ { c } w _ { j } ^ { K } k \left( F _ { i } ^ { t } , F _ { j } ^ { t } \right) } & { } \\ { - 2 \sum _ { i = 1 } ^ { n _ { \ast } } \sum _ { j = 1 } ^ { n _ { \ast } } w _ { i } ^ { c \times } w _ { j } ^ { \kappa } k \left( F _ { i } ^ { s } , F _ { j } ^ { t } \right) \Bigg ] } & { } \\ { w _ { i } ^ { c } = \displaystyle \frac { y _ { i \epsilon } } { \sum _ { ( x _ { i } , y _ { i } ) \in D } y _ { j \epsilon } } } & { } \end{array}
$$

where $w _ { i } ^ { s c }$ is the weights of $c$ th category in source domain, and $w _ { i } ^ { t c }$ is the weights in the target domain. $\boldsymbol { F } _ { i } ^ { s }$ and $F _ { j } ^ { t }$ respectively denote the learned specific features of the threse two domains.

# C. Fault Diagnosis

After implementing subdomain adaptation, the obtained domain-invariant features are input into fault classifier for classification. The fault classifier consists of fully connected layers, and the activate function is set as Softmax. The process of fault classification is presented as follows:

$$
y _ { i } = f ( w _ { i } F _ { i } + b _ { i } )
$$

where $w$ and $^ { b }$ are respectively the weights and bias in this classifier. $F$ is the domain-invariant features. $f ( )$ is the activation function, i.e., SoftMax function.

# III. EXPERIMENT VALIDATION

To demonstrate the performance of LDANet, a gearbox fault diagnosis test is performed in this section. Three different operation conditions are consider in this test.

# A. Experiment Introduction

Fig. 3 shows the gearbox test-rid, where the test-rid is composed of brake, gearbox, acceleration sensor and servo motor. Two acceleration sensors with the sampling frequency of $2 0 \mathrm { k H z }$ are installed on the gearbox. As presented in Fig. 4, five health conditions are considered in this section: health, compound fault, teeth pitting of the planet gear, teeth broken of the planet gear, and the teeth crack of the planet gear. Three working conditions (i.e., 1200, 1500, and $1 8 0 0 ~ \mathrm { { r p m } ) }$ are conducted. Table I lists the details about the gearbox dataset. Six transfer directions are considered in this section, as shown in Table II.

![](images/e8ce195a3b7749bc2a3318b9ee9e7346f445fecf902faa86eb77cfeac9fd6cb6.jpg)  
Fig. 3. Gearbox test-bed.

![](images/48d75677b241c6c7ecef47921159f57fb456ad2146b980e0a109c7d2642b20a5.jpg)  
Fig. 4. Gears with different defects.

TABLE I. DETAILS ABOUT THE FIVE HEALTH STATES.   

<table><tr><td>Label</td><td>Health states</td><td>Sample length</td></tr><tr><td>L1</td><td>Health</td><td>1024×2</td></tr><tr><td>L2</td><td>Compound fault</td><td>1024×2</td></tr><tr><td>L3</td><td>Teeth broken</td><td>1024×2</td></tr><tr><td>L4</td><td>Teeth pitting</td><td>1024×2</td></tr><tr><td>L5</td><td>Teeth crack</td><td>1024×2</td></tr></table>

TABLE II. TRANSFER DIRECTIONS.   

<table><tr><td>Num.</td><td>Direction</td><td>Source domain</td><td>Target domain</td></tr><tr><td>1</td><td>C1-C2</td><td>Condition 1</td><td>Condition 2</td></tr><tr><td>2</td><td>C1-C3</td><td>Condition 1</td><td>Condition 3</td></tr><tr><td>3</td><td>C2-C1</td><td>Condition 2</td><td>Condition 1</td></tr><tr><td>4</td><td>C2-C3</td><td>Condition 2</td><td>Condition 3</td></tr><tr><td>5</td><td>C3-C1</td><td>Condition 3</td><td>Condition 1</td></tr><tr><td>6</td><td>C2-C2</td><td>Condition 3</td><td>Condition 2</td></tr></table>

# B. Parameter Setup

Table III presents the structure of LDANet. It consists of three key components: feature generator (common and specific), subdomain adaptor, fault classifier. Common feature generator consists of convolutional layer and max pooling layer, and the convolutional kernel width is set as 3, the stride of max pooling layer is set 2. Specific feature generator consists of fully connected layer, and the input and output neural number is respectively set as 2048 and 512. LMMD is a nonparametric metric. The structure of fault classifier is set as $" 5 1 2 - 5 "$ , where 5 is health conditions number of the gearbox.

TABLE III. STRUCTURE OF LDANET.   

<table><tr><td rowspan=1 colspan=2>Structure</td><td rowspan=1 colspan=1>Parameters setup</td></tr><tr><td rowspan=1 colspan=2>Input</td><td rowspan=1 colspan=1>Signals</td></tr><tr><td rowspan=1 colspan=1>CommonFeaturegenerator</td><td rowspan=1 colspan=1>Convolutional 1Max pool 1Convolutional 2Max pool 2Convolutional 3Max pool 3</td><td rowspan=1 colspan=1>Kernel width=3Stride=2Kernel width=3Stride=2Kernel width=3Stride=2</td></tr><tr><td rowspan=1 colspan=2>Domain-specific feature generator</td><td rowspan=1 colspan=1>2048-512</td></tr><tr><td rowspan=1 colspan=2>Subdomain adaptor</td><td rowspan=1 colspan=1>LMMD</td></tr><tr><td rowspan=1 colspan=2>Fault classifier</td><td rowspan=1 colspan=1>512-5</td></tr><tr><td rowspan=1 colspan=3>Learning rate:0.001,Batch size:100</td></tr></table>

![](images/59b1613b1dacb46c8ae44108fab8c8ef860c854b29dd9509e2fb482ff0a9731b.jpg)  
Fig. 5. Fault diagnosis results. (a) C1-C2, (b) C1-C3, (c) C2-C1, (d) C2-C3, (e) C3-C1, (f) C3-C2.

![](images/b968526a15105435e79ef43818bf31329270b259a9cd1e31d06c83758f17748a.jpg)  
Fig. 6. Feature visualization for C1-C2. (a) Original signals, (b) After domain adaptation.   
Fig. 5 presents the fault classification performance of LDANet in different transfer directions. It can be found that LDANet can accurately classify the health condition of gearbox. This illustrates that LDANet is an effective tool to perform fault

diagnosis considering varying working conditions, and it can narrow the domain shift of different conditions. Fig. 6 presents the feature visualization results using t-distributed stochastic neighbor embedding (t-SNE) [17], where S_L1 is the “health” condition of source domain. The original signals are in two dimensional space disorderly. After feature learning and domain adaptation, the fault conditions are accurately classified. Moreover, the same categories of two domains are divided into a cluster. This indicates the effectiveness of subdomain adaptation strategy.

# D. Compaison results

Furthermore, in this section, a comparison analysis is performed to validate the superiority of LDANet. Domain adaptation network (DAN) [18] and domain adversarial neural network (DANN) [19] are considered to demonstrate the superiority of LDANet. Moreover, in order to verify the effectiveness of LMMD, LMMD is removed from LDANet. As the Fig. 7 presented, LDANet gets the best fault diagnosis results among other methods. Further, when LMMD is removed from LDANet, the fault diagnosis performance is declined obviously. These comparison results illustrate that LDANet can implement fault diagnosis well. Moreover, LMMD can enhance the feature adaptation capacity of LDANet significantly.

![](images/c9b4f6ccb34fa347fee075f458b6fa1e58d6db9028d119bdd58206ef43f9c501.jpg)  
Fig. 7. Comparison results of LDANet and other methods.

# IV. CONCLUSION

In this paper, a subdomain adaptation method is proposed for gearbox fault diagnosis. Firstly, a local domain adaptation network (LDANet) is developed in this study to reduce the domain differences of source and target domains. Secondly, a local feature transferring indicator is adapted in LDANet to align the same category in subdomain. Thirdly, a two-stage feature extraction strategy is used in LDANet, where convolutional layer and max pooling layer are used to extract the common features by weight sharing and a fully connected layer is adopted to obtain specific features of source and target domains. A fault diagnosis test is applied to validate the capacity of the proposed method. The results demonstrate that LDANet obtain a better fault diagnosis performance than other transfer learning method, e.g., DAN and DANN. Future research direction will focus on virtual data augmentation based on physical model to solve the problem of limited samples.

# ACKNOWLEDGMENT

This research was supported by National key research and development program (No. 2022YFF0605700), the National

Natural Science Foundation of China (92167107, 71771173), Fundamental Research Funds for the Central Universities (22120220575), Innovation Fund of the National Commercial Aircraft Manufacturing Engineering Technology Research Center(3-0410300-027), Pinghu Laboratory Open Fund, Longmen Laboratory Frontier Exploration Project Fund (LMQYTSKT028).

# REFERENCES

[1] X. Yu, Z. Zhao, X. Zhang, S. Tian, C. Kwoh, X. Li, X. Chen, “A universal transfer network for machinery fault diagnosis,” Computers in Industry, vol. 151, 2023, 103976,   
[2] Y. Lei, B. Yang, X. Jiang, and A. Nandi, “Applications of machine learning to machine fault diagnosis: A review and roadmap,” Mechanical Systems and Signal Processing, vol. 138, pp. 106587, Apr. 2020.   
[3] R. Zhao, R. Yan, Z. Chen, K. Mao, P. Wang, R. X. Gao. “Deep learning and its applications to machine health monitoring,” Mechanical Systems and Signal Processing, vol. 115, pp. 213-237, 2019.   
[4] S. Gao, L. Xu, Y. Zhang, Z. Pei. “Rolling bearing fault diagnosis based on SSA optimized self-adaptive DBN,” ISA Transactions, Dec. 2021. doi: 10.1016/j.isatra.2021.11.024.   
[5] W. Mao, W. Feng, Y. Liu, D. Zhang, and X. Liang, “A new deep autoencoder method with fusing discriminant information for bearing fault diagnosis,” Mechanical Systems and Signal Processing. vol. 150, 107233, Mar. 2021.   
[6] G. Jiang, H. He, P. Xie, Y. Tang. “Stacked multilevel-denoising autoencoders: A new representation learning approach for wind turbine gearbox fault diagnosis” IEEE Transactions on Instrumentation and Measurement, vol. 66, no. 9, pp. 2391–2402, 2017.   
[7] S. Gao, T. Li, Y. Zhang, Z. Pei, “Fault diagnosis method of rolling bearings based on adaptive modified CEEMD and 1DCNN model,” ISA Transactions, doi: org/10.1016/j.isatra.2023.05.014, 2023.   
[8] Z. Ye, and J. Yu, “AKRNet: A novel convolutional neural network with attentive kernel residual learning for feature learning of gearbox vibration signals,” Neurocomputing, vol. 447, pp. 23-37, Aug. 2021.   
[9] Z. Ye and J. Yu, “Multi-scale Weighted Morphological Network-based Feature Learning of Vibration Signals for Machinery Fault Diagnosis,” IEEE/ASME Transactions on Mechatronics, vol. 27, no. 3, pp. 1692-1703, June 2022.   
[10] X. Yin, Z. Mou and Y. Wang, “Fault Diagnosis of Wind Turbine Gearbox Based on Multiscale Residual Features and ECA-Stacked ResNet,” IEEE Sensors Journal, vol. 23, no. 7, pp. 7320-7333, 1 April, 2023.   
[11] X. Chen, R. Yang, Y. Xue, M. Huang, R. Ferrero and Z. Wang, “Deep Transfer Learning for Bearing Fault Diagnosis: A Systematic Review Since 2016,” IEEE Transactions on Instrumentation and Measurement, vol. 72, pp. 1-21, Feb. 2023, Art no. 3508221..   
[12] S. J. Pan and Q. Yang, “A survey on transfer learning,” IEEE Transactions on Knowledge and Data Engineering, vol. 22, no. 10, pp. 1345-1359, Oct. 2010.   
[13] X. Lu, Z. Zhao, X. Zhang, S. Tian, C. Kwoh, X. Li, X. Chen, “A universal transfer network for machinery fault diagnosis,” Computers in Industry, vol. 151, 103976, 2023.   
[14] Z. Wang, X. He, B. Yang and N. Li, “Subdomain Adaptation Transfer Learning Network for Fault Diagnosis of Roller Bearings,” IEEE Transactions on Industrial Electronics, vol. 69, no. 8, pp. 8430-8439, Aug. 2022, doi: 10.1109/TIE.2021.3108726.   
[15] Z. Ye and J. Yu, “Deep Negative Correlation Multisource Domains Adaptation Network for Machinery Fault Diagnosis Under Different Working Conditions,” IEEE/ASME Transactions on Mechatronics, vol. 27, no. 6, pp. 5914-5925, Dec. 2022.   
[16] Y. Zhu, F. Zhuang, J. Wang, G. Ke, J. Chen, J. Bian, H. Xiong, Q. He, “Deep Subdomain Adaptation Network for Image Classification,” IEEE Transactions on Neural Networks and Learning Systems, vol. 32, no. 4, pp. 1713-1722, April 2021.   
[17] L. J. P. van der Maaten and G. E. Hinton, “Visualizing high-dimensional data using t-SNE,” J. Mach. Learn. Res., vol. 9, pp. 2579–2605, Jan. 2008.   
[18] M. Long, Y. Cao, J. Wang, and M. Jordan “Learning transferable features with deep adaptation networks,” Proceedings of Machine Learning Research (PMLR), vol.37, pp.97-105. 2015.   
[19] Y. Ganin and V. Lempitsky, “Unsupervised domain adaptation by backpropagation,” in Proc. Int. Conf. Mach. Learn., 2015, pp. 325-333.
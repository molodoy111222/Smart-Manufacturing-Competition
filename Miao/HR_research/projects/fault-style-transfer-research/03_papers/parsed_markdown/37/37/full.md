# A Novel Hybrid Transfer Learning Approach for Small-Sample High-Voltage Circuit Breaker Fault Diagnosis On-site

Yanxin Wang, Jing Yan, Jianhua Wang, Yingsan Geng State Key Laboratory of Electrical Insulation and Power Equipment Xi'an Jiaotong University Xi'an 710049, China yanjing@mail.xjtu.edu.cn

Abstract—Although the data-driven fault diagnosis method canachieve satisfactory diagnosis of high-voltage circuit breakers (HVCBs) under the massive data built in the laboratory,it is still a challenge to train a high-precision and robust diagnosis model under the condition of small samples on-site at this stage.To this end,this paper proposes a novel hybrid transfer learning to realize small-sample HVCB fault diagnosis on-site.To fully learn domain discriminative features and domain matching,this paper simultaneously introduces domain adaptation transfer learning and domain adversarial training into small-sample HVCB diagnosis on-site.At the same time,the two kinds of feature transfer learning are combined through ensemble learning to get the final diagnosis.In order to extract discriminative features that characterize HVCB faults,this paper constructs a onedimensional attention residual convolutional neural network, which can ensure that the network pays attention to important features while fully extracting temporal fine-grained information. The experimental results show that the hybrid transfer learning approach proposed in this paper achieves $9 4 . 6 9 \%$ accuracy of small-sample HVCB fault diagnosis on-site,which is significantly higher than other methods.It has laid a solid foundation for small-sample HVCB fault diagnosis on-site.

Keywords-fault diagnosis；hybrid transfer learning;domain adaptation; domain adversarial; high-voltage circuit breaker

# I. INTRODUCTION

As an important protection and control device in the power system, the operating state of high-voltage circuit breakers (HVCBs) is directly related to the safe and stable operation of the entire power grid [1,2]. In order to ensure the reliable operation of HVCB,a series of online monitoring and fault diagnosis methods are studied.Among them, data-driven fault diagnosis methods are widely used in online monitoring and fault diagnosis of HVCBs.

With the rapid development of artificial intelligence, datadriven diagnosis methods represented by deep learning have attracted extensive attention because they can automatically learn the nonlinear relationship between fault samples and fault labels.W.Gao et al. [3] used stacked autoencoder and extreme learning machine to build multi-level classification to achieve unknown fault classification. The experimental results show that the method has strong robustness. S. Zhao et al. [4] used convolutional neural network (CNN) as a classifier to achieve high-precision and generalized diagnosis of HVCB, which solved the problem of excessive dependence of traditional diagnosis methods on expert experience. J. Yan et al.[5] developed a variety of lightweight CNNs for terminal HVCB fault diagnosis based on the background of big data under the Internet of Things,and achieved excellent results. However, the above methods all rely on massive data, and the performance of the methods decreases seriously when the amount of data is small. Due to the low switching frequency and low failure probability of HVCBs in actual operation, it is hard to collect massive data. Therefore, it is urgent to develop a high-precision and robust HVCB diagnostic model with small samples.

As an effective solution for small sample learning, transfer learning (TL） has become a research hotspot at this stage because it can transfer knowledge learned from massive data to small samples [6].Among the many TL methods,the feature-based TL method is more conducive to solving the problem of lower sample diagnosis. Y.Wang et al. [7] built a novel domain adaptive transfer CNN for GIS insulation defect diagnosis,which achieved effective diagnosis of small samples on-site.Z.Wang et al.[8] established a subdomain adaptation model to simultaneously adapt the classification boundary and feature space to achieve high-accuracy crossdomain faults diagnosis. J. Kuang et al. [9] proposed domain adversarial transfer learning to realize fault diagnosis of crossdomainunbalancedsmal-samplegearboxes.The experimental results illustrate the superiority of this method. Y.Wang et al. [1O] introduced ä DATL into the fault diagnosis of HVCB,and realized the deployment of the model trained under massive samples into the small samples on-site. However,current feature transfer learning methods either focus on global domain alignment, which leads to the neglect of inter-category relationships,or focus on local domain alignmentwhileignoringtherelationshipbetween classification boundaries. How to achieve more perfect domain matching needs to be solved urgently.

To achieve high-accuracy and robust diagnosis of highvoltage circuit breaker faults with small samples,a novel hybrid TL method is proposed in this paper.First, domain adaptation TL is used to achieve global feature alignment, and domain adversarial training is used to achieve local feature alignment, which can achieve perfect feature matching while avoiding negative transfer. The final diagnosis of small sample HVCB is then achieved through ensemble learning. Due to the complementary domain matching of the two branches,multirepresentation domain features that characterize HVCB faults can also be extracted. The experimental results show that the hybrid transfer learning proposed in this paper can achieve high-precision and robust diagnosis of HVCB.The remainder of this paper is organized as follows. Section I introduces the proposed method. Section III analyzes and verifies the cases. Finally, the conclusions is presented in Section IV.

# II．THE PROPOSED METHOD

# A.The overall structure

To achieve high-accuracy and robust diagnosis of smallsample HVCB on-site, this paper proposes a novel hybrid TL. Specifically, the hybrid TL in this paper mainly consists of parallel domain-adaptive transfer networks and domainadversarial transfer networksand an ensemble learning module. The overall structure of hybrid TL is shown in Fig.1. Specifically,a domain adaptive transfer network is used to learn global feature alignment, which achieves source and target domain matching via maximum mean discrepancy (MMD)[7].Domain adversarial networks are used for local domain feature alignment, which takes into account feature matching between classes. Two parallel feature alignments ensure that the hybrid transfer learning network can learn more appropriate matching features.In each TL network, in order to extract discriminative features that characterize

HVCB faults, thispaper constructs a one-dimensional attention residual CNN, which can focus on key features while extracting discriminative features.Finally, the final result of small sample HVCB diagnosis is obtained by ensemble learning.

# B. One-dimensional attention residual CNN

In order to extract discriminative features that characterize HVCB faults and improve the feature extraction ability of the network,a one-dimensional attention residual CNN is built in this paper. Since the one-dimensional convolution can fully exploit the temporal fine-grained information of the vibration signal,it can effectively alleviate the problem of CNN's dependence on sample size and unbalanced samples [1O].For this reason,we choose one-dimensional CNN to build a feature extractor.Different from the [1O]，the attention mechanism is introduced to focus on the key features that characterize HVCB,and a residual structure is introduced to further improve the feature extraction and classification capabilities of the network.

The residual unit establishes a direct correlation channel between input and output through the introduction of identity mapping,so that the powerful parameterized layer can focus on learning the residual between input and output [11]. The Residual Block is based on a feedforward CNN with an identity skip connection, as shown in Fig.2. Formally, $\operatorname { H } ( \mathbf { x } )$ is used to denote the actual mapping expected, and the stacked nonlinear multi-layernetwork is fitted to another residual mapping function $\mathrm { F } ( \mathbf { x } )$ ，where x is the input of the residual block of the i-th layer.The actual mapping relationship can be expressed as follows:

![](images/cb41d46cd37ab5666641ccf8596d18c478435e4b058f298bdba1e0316c6d699e.jpg)  
Fig.1．The overall structure of hybrid TL

$$
H { \bigl ( } x { \bigr ) } = F { \bigl ( } x { \bigr ) } + x
$$

![](images/ef0e5854db79a38348e638b30a943b5692614ee680824d39e881a39841d314fb.jpg)  
Fig.2．The Residual Block

In order to improve the efficiency of the attention mechanism [12],this paper proposes a non-dimensionality reduction attention mechanism based on the channel change idea of compression-excitation-transformation. It maps the input feature map $X$ to the weight-reassigned feature map $Y$ in the following 3 steps.

1）Channel compression.The non-dimensionality-reduced attention module uses a global max-pooling of all channels of the input feature map $X$ to perform a compressive transformation,resulting in a set of inactive neurons $z$

2）Network layer incentives.The output $z$ of channel compressionisachievedbylocalcross-channel communicationthroughafixed-sizeone-dimensional convolution kernel to achieve non-dimensionality reduction effect. Then, the fully-connected layer is used to perform fullchannel global communication on the non-dimensionalityreduced features,adding nonlinearity to obtain the attention weight of the input feature map channel to the faulty sample.

3）Scale transformation. Multiply the input $X$ by the attention score and map it to the feature space with the same output dimension to get the feature map $Y$ fused with the nondimensionality reduction attention mechanism.

# C. Domain adaptive transfer network

The domain adaptation transfer network mainly consists of three parts: feature extraction，domain classification and MMD‘domain adaptation. The feature extractionand classification adopts the one-dimensional attention residual CNN constructed. The most critical part of the domain adaptive transfer network is the MMD domain adaptation. The MMDdistancemetric isthemostcommonlyused measurement method in domain adaptation problems.It maps the source and the target domains to the regenerated Hilbert space to measure the distance between the two distributions, and calculates it in the form of a kernel function.The specific optimization function of MMD is:

$$
\mathrm { M M D } \big ( X _ { s } , X _ { t } \big ) = \left. \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi \big ( x _ { i } ^ { s } \big ) - \frac { 1 } { n _ { t } } \sum _ { i = 1 } ^ { n _ { t } } \phi \big ( x _ { i } ^ { t } \big ) \right. _ { H } ^ { 2 } =
$$

$$
\frac { 1 } { n _ { s } ^ { 2 } } \sum _ { i = 1 } ^ { n _ { s } } \sum _ { j = 1 } ^ { n _ { s } } k \left( x _ { i } ^ { s } , x _ { j } ^ { s } \right) + \frac { 1 } { n _ { t } ^ { 2 } } \sum _ { i = 1 } ^ { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } k \left( x _ { i } ^ { t } , x _ { j } ^ { t } \right) -
$$

$$
\frac { 2 } { n _ { s } n _ { t } } { \sum _ { i = 1 } ^ { n _ { s } } } { \sum _ { j = 1 } ^ { n _ { t } } } k \left( x _ { i } ^ { s } , x _ { j } ^ { t } \right)
$$

where $X _ { s }$ and $X _ { t }$ is the source and target domains samples, respectively, $k ( )$ is a kernel function.

MMD can optimize the network and make classification decisions according to the domain-invariant characteristics, that is, the source domain and the target domain have the same or similar distribution,so as to achieve the purpose of applying the model trained on the source data to the target data.

# $D$ Domain adversarial network

Adversarial learning strategies are one of the important techniques in TL methods. Domain adversarial strategy, inspired by the mutual adversarial mechanism of generative adversarial networks (GANs）[13]，hasgained extensive attention in the field of intelligent fault diagnosis.The domain adversarial network consists of three sub-networks:a feature extractor (F) shared across domains,a label classifier (C) for source domain classification,and a domain discriminator (D). The feature extractor $\mathrm { F }$ is used to extract high-dimensional transferable features in the source and target domains,and the domain discriminator $\mathrm { D }$ is used to determine whether the samples come from the source or target domains.

The basic principle of the adversarial learning strategy is to minimize the training loss function of the feature extractor F on the one hand, so as to ensure that the feature extractor F can extract as similar features as possible from the source and target domains.On the other hand, the training loss function of the domain discriminator D is maximized to maximize its discriminative ability. Through such a dynamic process,the feature extractor F and the domain discriminator D are urged to achieve optimal performance. Therefore,this mutual adversarial mechanism enables the trained feature extractor to effectively extract transferable features from the source and target domains,thereby reducing the distribution differences between different working conditions.At the same time, the loss of the label classifier C should also be as small as possible.The parameters of the feature extractor $\mathrm { F }$ and the domain discriminator $\mathrm { D }$ are set as $\theta _ { G }$ and $\theta _ { D }$ respectively. According to the above principles, the overall loss function can be expressed as:

$$
\begin{array} { l } { { \displaystyle { \cal L } \left( \theta _ { _ { F } } , \theta _ { c } , \theta _ { d } \right) = \frac { 1 } { n _ { s } } \sum _ { x _ { i } \in { \cal D } _ { S } } { \cal L } _ { f } \left( G _ { f } \left( G _ { f } \left( x _ { i } \right) \right) , y _ { i } \right) } } \\ { { \displaystyle - \frac { \lambda } { n _ { s } + n _ { t } } \sum _ { x _ { i } \in { \cal D } _ { S } \cup { \cal D } _ { t } } { \cal L } _ { d } \left( G _ { d } \left( G _ { f } \left( x _ { i } \right) \right) , d _ { i } \right) } } \end{array}
$$

where $L _ { f }$ and $L _ { d }$ represent the label classifier loss and domain discriminator loss,respectively; $\lambda$ is the adjustment factor; $d _ { i }$ is the label of the input sample.

# $E$ Ensemble learning

Ensemble learning trains different classifier individuals through the construction of different training samples,so that there are differences between individuals,and combines the decisions of multiple classifiers in a certain way to obtain the final decision,and the performance is better than the best one individual [14].In this paper, the diagnostic results of the above two transfer networks are used as a small sample in the way of ensemble learning.At present, the common classical ensemble learning algorithms are Bagging，Boosting and Stacking.

The integration principle of Stacking is to combine multiple models in layers,iteratively learn the classification bias‘of the previous model,and improve the overall performance of the model [15]; the Stacking model has not yet been optimally implemented, and the model structure needs to be designed according to the application scenarios and experimental effects. Compared to Bagging and Boosting, the Stacking algorithm can integrate different types of models and integrate the classification characteristics of various models, and the integration effect is often better [16]; at the same time, the layered structure of Stacking can be further learned on the basis of the first layer of the base model, training meta-models , the final output result.

The stacking ensemble learning model is generally a twolayer structure.The first layer combines multiple base models with high classification performance and large differences, trains on the original data set,and outputs the classification results of each model. The second layer combines the output results of the previous layer into new data features, trains a single meta-model on the newly constructed dataset,and outputs the final classification results.

# III.CASE STUDY

# A. Data acquisition

To obtain massive source domain samples to assist the effective diagnosis of small sample target domain, this paper builds a fault simulation and signal acquisition system based on ZN63A-12 vacuum circuit breaker in the laboratory,as shown in Fig.3.In terms of signal acquisition and storage, this paper selects DH5922N dynamic signal test and analysis system and 1A102E acceleration sensor. The range of this type of accelerometer is $0 { \sim } 5 ~ 0 0 0 ~ \mathrm { m / s } ^ { 2 }$ and the frequency range is $1 { \sim } 1 0 4 ~ \mathrm { H z }$ Considering the position of the vibration source, the sensor is installed on the beam of the circuit breaker,and the installation method adopts the magnetic suction type. During the whole closing process of the circuit breaker, the action time of the operating mechanism is about $8 0 { \pm } 1 5 \ \mathrm { m s }$ Therefore,to ensure the sufficient acquisition of the vibration signal, the signal acquisition time is set to $4 0 0 ~ \mathrm { { m s } }$ ，and the sampling frequency is set to $1 0 \mathrm { k H z }$

In this paper, three typical mechanical faults are simulated on this platform: iron core jamming (type I fault),closing spring fatigue (type II fault) and opening spring fatigue (type II fault). 20o samples were collected for each type of failure. At the same time, 200 samples were collected from the normal state (type IV fault). Four mechanical state signals are obtained on multiple prototypes, and typical signals are shown in Fig. 4.

![](images/6e7f5107f9008abc407d37298b575e5531c084587f0942bbb550508752ad9d28.jpg)  
Fig.3．The fault simulation and signal acquisition system

To verify the performance of the proposed method in fault diagnosis of HVCBs with small samples on-site,this paper uses the mechanical fault data of circuit breakers in field operation accumulated by a power company for many years as a test set for verification. Through preprocessing, 40 groups of four state signals are obtained.

# B. Results and analysis

To verify the superiority of the hybrid TL proposed in this paper，domain adaptation (DAT） and domain adversarial (DAL) networks are used for comparison.At the same time, to verify the excellent feature extraction ability of onedimensional attention residual CNN (1DARCNN)，onedimensional CNN (1DCNN), one-dimensional main attention CNN(1DACNN)andone-dimensional residual CNN (1DRCNN) are used for comparison. In addition, Bagging and Boosting are also used to compare with Stacking.All method validation environments in this paper use Python 3.7 language, PyTorch 1.6 machine learning framework and CUDA 10.1 GPU acceleration library, and the computer operating system is Windows 10. The training samples are divided into 5 subsets equally,one subset is used as the validation set, and the remaining 4 are training sets.In this paper, the five-fold cross-validation method is used to train the network,and then the optimal network model is determined.The test set is input into the network model for analysis, the test processis repeated 1O times,and the final test results are averaged.

Fig.5 presents the HVCB fault diagnosis results for different feature extractors under source and target domain data.As can be seen from Fig. 5,all feature extractors struggle to achieve effective diagnosis for small sample target domains. From the source domain data, the diagnostic accuracy of 1DARCNN reaches $9 8 . 6 9 \%$ ，whichis $3 . 0 7 \%$ ， $1 . 6 8 \%$ and $1 . 9 1 \%$ higher than that of 1DCNN, 1DACNN and 1DRCNN, respectively.From the comparison results,it can be seen that both attention and residual help to improve the diagnostic performance of the network,and the combination of the two has the greatest improvement. Focusing on key features while extracting discriminative featureshasobviousguiding significance for improving diagnostic performance.

![](images/3ea5e8d1d43de9d3990a59031a5440d3d4da0140f1d75dc5cdd0f30292625569.jpg)  
Fig.4.The typical signals

![](images/68f73136991cb12ae38712651701c7eb4f27305c1f2cc7effbdb29ef539f1646.jpg)  
Fig.5．The HVCB fault diagnosis results for different feature extractors

Table 1 presents the diagnostic results of small samples of HVCB under different methods.As can be seen from Table 1, the diagnostic accuracy of the method proposed in this paper is $9 4 . 3 6 \%$ in the field of small samples,which is significantly higher than other methods.. Compared with the single TL method, the diagnostic accuracy of HTL is greatly improved. This is mainly because HTL focuses on local and global feature alignment at the same time,and achieves more perfect feature matching.In addition, from the ensemble learning method, the method in this paper has obvious improvement compared with Bagging and Boosting.In addition, from the perspective of standard deviation, the method in this paper has a smaller standard deviation, which means that the method in this paper has the strongest robustness.

TABLE I. THEDIAGNOSTICRESULTSUNDERDIFFERENTMETHODS   

<table><tr><td rowspan="2">Method</td><td colspan="2">Diagnostic results</td></tr><tr><td>Accuracy(%)</td><td>Standard deviation (%)</td></tr><tr><td>HTL</td><td>94.36</td><td>0.43</td></tr><tr><td>DAT</td><td>92.64</td><td>0.67</td></tr><tr><td>DAL</td><td>93.08</td><td>0.78</td></tr><tr><td>HTL+ Bagging</td><td>93.67</td><td>0.64</td></tr><tr><td>HEL+ Boosting</td><td>93.57</td><td>0.66</td></tr></table>

To intuitively give the advantages of this method in small sample fault diagnosis, the t-distributed stochastic neighbor embedding (t-SNE） visualization results are given in this paper,as shown in Fig.6.As can be seen from Fig.6, the method in this paper can effectively cluster each category cluster,and its intra-class spacing is small; the classification boundary is clearer,and the out-of-class spacing is larger. Compared with DAT that only considers global alignment and DAL that only considers local alignment, the method proposed has obvious advantages in feature display,which further highlights the superiority of HTL. It provides an effective reference for the small sample HVCB fault diagnosis on-site.

![](images/7c4f1ca7f1f6ae58b5dd5ca2ff58777aaee1228e10e256848c24a0963076f95b.jpg)  
Fig.6．The t-SNE visualization results

# IV．CONCLUSION

In this paper,a novel hybrid transfer learning method is proposed to achieve high-precision and robust diagnosis of high-voltage circuit breaker faults with small samples in the field.In the feature extraction stage,a one-dimensional attention residual convolutional neural network is constructed to extract discriminative features while paying more attention to key features,effectively improving the feature extraction and classification capabilities of the model,and laying a foundation for accurate diagnosis of high-voltage circuit breakers.Then,a hybrid transfer learning is constructed, which makes full use of the global feature alignment of the domain adaptation method and effectively utilizes the local feature alignment of domain confrontation, thereby achieving a more perfect feature matching,thus high-precision and robust diagnosis of small-sample high-voltage circuit breakers isrealized. The superiority of hybrid transfer learning is further intuitively given from the feature visualization results. In addition, stacking ensemble learning is introduced, which improves the diagnostic accuracy and reduces the standard deviation compared to Bagging and Boosting,which further illustrates its advantages. It provides an effective solution and reference for high-precision and robust diagnosis of highvoltage circuit breaker faults with small samples in the field.

# References

[1]L. Chen,and S.Wan,“Intelligent fault diagnosis of high-voltage circuit breakersusing_triangularglobal alignment kernel extreme learing machine,”ISA Trans.,vol.109,pp.368-379,March 2021.   
[2] L.Chen，and S.Wan,“Mechanical fault diagnosis of high-voltage circuit breakers using multi-segment permutation entropy and a densityweighted one-class extreme learning machine,”Meas.Sci. Technol., vol. 31,p.085107,May 2020.   
[3] W.Gao, S. Qiao,R. Wai and M. Guo,“A Newly Designed Diagnostic Method for Mechanical Faults of High-Voltage Circuit Breakers via SSAE and IELM,”IEEE Trans. Instrum.Meas.,vol.70,pp.1-13, July 2021.   
[4] S. Zhao，E.Wang and J. Hao,“Fault diagnosis method for energy storage mechanism of high voltage circuit breaker based on CNN characteristicmatrixconstructed bysound-vibrationsignal,”J. Vibroeng.,vol.21,pp.1665-1678,September 2019.   
[5] J.Yan and Y.Wang,“HVCB Intelligent Diagnosis Technology for Mechanical Faults under Power Internet of Things Context,”2020 IEEE International Conference on High Voltage Engineering and Application (ICHVE), pp.1-4,2020.   
[6] Z. Chen,K. Gryllias and W.Li,“Intelligent Fault Diagnosis for Rotary Machinery Using Transferable Convolutional Neural Network,”IEEE Trans.Ind.Informat.,vol.16,pp.339-349,January 2020.   
[7] Y.Wang,J.Yan,Z.Yang,Q. Jing,Z.Qi,J.Wang and Y.Geng,“A Domain Adaptive Deep Transfer Learning Method for Gas-Insulated Switchgear Partial Discharge Diagnosis,” IEEE Trans. Power Del., 2021, in press.   
[8] Z.Wang,X.He,B.Yang and N.Li,“Subdomain Adaptation Transfer Learning Network for Fault Diagnosis ofRoller Bearings,”IEEE Trans. Ind. Electron.,2021,in press.   
[9] J.Kuang,G.Xu,T. Tao and Q.Wu,“Class-Imbalance Adversarial Transfer Learning Network for Cross-domain Fault Diagnosis with Imbalanced Data,” IEEE Trans. Instrum. Meas.,in press.   
[10]Y.Wang,J.Yan,Z.Yang,Q. Jing,Z.Qi,J.Wang and Y.Geng,“A novel 1DCNN and domain adversarial transfer strategy for smallsample GIS partial discharge pattern recognition,”Meas. Sci. Technol., vol. 32, p.125118, September 2021.   
[11] Y. Jin, C.Qin, Y. Huang and C. Liu,“Actual bearing compound fault diagnosis based on active learning and decoupling attentional residual network,”Measurment,vol.173,p.108500,March 2021.   
[12] C.Yan et al.,“STAT: Spatial-temporal attention mechanism for video captioning,”IEEE Trans.Multimedia,vol.22,pp.229-241, January. 2020.   
[13]Y.Wang,J.Yan,Q. Jing,Z.Qi,J.Wang.and Y. Geng,“A novel adversarial transfer learning in deep convolutional neural network for intelligent diagnosis of gas-insulated switchgear insulation defect,” IET Gener. Transm. Distrib.,vol.15,pp.3229-3241,December 2021.   
[14] Y.Li, Y. Song,L. Jia,S. Gao, Q. Li and M. Qiu,“Intelligent Fault Diagnosis by Fusing Domain Adversarial Training and Maximum Mean Discrepancy via Ensemble Learning,” IEEE Trans. Ind. Inform., vol.17, pp.2833-2841,April 2021   
[15] Q. Sun and Z. Ge,“Deep Learning for Industrial KPI Prediction: When Ensemble Learning Meets Semi-Supervised Data,”IEEE Trans.Ind. Inform.,vol.17,pp.260-269,Jan.2021   
[16] S.Stefenon et al.,“Time series forecasting using ensemble learning methods for emergency prevention in hydroelectric power plants with dam,"Elec.Pow. Syst.Res.,vol.202,p.107584,January 2022.
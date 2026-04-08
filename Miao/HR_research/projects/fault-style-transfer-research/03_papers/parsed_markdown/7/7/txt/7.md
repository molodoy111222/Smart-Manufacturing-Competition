# A Multi-Discriminator Weighted Adversarial Network for Cross-Domain Unknown Wind Turbine Fault Diagnosis

Yinghua Han School of Computer and Communication Engineering Northeastern University at Qinhuangdao Qinhuangdao, China yhhan723@126.com

Huaiyuan Qi School of Control Engineering Notheastern University at Qinhuangdao Qinhuangdao, China 2172105@stu.neu.edu.cn

Fangyuan Si   
Department of Electrical Engineering   
Tsinghua University   
Beijing, China   
sifangyuan@mail.tsinghua.edu.cn   
Kangping Li   
the College of Smart Energy   
Shanghai Jiao Tong University   
Shanghai, China   
kangpingli@sjtu.edu.cn

Qiang Zhao School of Control Engineering Notheastern University at Qinhuangdao Qinhuangdao, China zhaoqiang@neuq.edu.cn

Abstract—The practical cross-domain fault diagnosis methods in wind turbines based on transfer learning have been widely studied, where most of the existing transfer learning methods assume that test data and training data have the same label space. However, this assumption is not realistic in practical wind turbines because the data in the target domain wind turbine often presents new fault categories during the testing phase, which can affect the accuracy of the model. A multi-discriminator weighted adversarial network (MWAN) is proposed here to handle the above problem. The proposed method can automatically identify outliers in the source domain and unknown fault classes in the target domain by introducing a hybrid weighting balanced strategy and using an auxiliary discriminator to weigh source and target domain samples. Adversarial training is introduced to achieve shared class-level alignment in the two domains. Experiments verify that the proposed method outperforms stateof-the-art methods for wind turbine fault diagnosis applications.

Index Terms—Adversarial training, domain adaptation (DA), fault diagnosis, transfer learning (TL)

# I. INTRODUCTION

Wind energy plays an important role in renewable energy. There are a great many wind farms around the world that are built in areas such as mountaintops, coastlines, and deserts. The terrain is high, and wind energy is often abundant, where the conditions at these installation sites are often harsh, and often encounter severe weather. The abominable working environment increases the risk of wind turbine faults, such as blade faults, gearbox faults, bearings faults, spindle faults, generators faults, etc. More operation and maintenance costs inevitably incur.Therefore, an efficient fault diagnosis method for wind turbines is certainly beneficial at a good time.

Effective condition monitoring systems are needed in practice for wind turbines. Supervisory control and data acquisition (SCADA) is applied to gather operational data and monitor the working conditions of wind turbines, which can also real-time control and monitoring of wind turbines. The data acquisition system can read data from sensors and actuators for a wind turbine. So the SCADA system data includes amounts of information related to the status of the wind turbine. The SCADA data can be applied to identify possible failures by appropriate data analysis methods. An efficient method is to monitor the SCADA data collected in the real-time monitoring system and then automatically analyze whether the SCADA data is abnormal. When an abnormality or malfunction is detected, the wind turbine is automatically stopped and then workers are dispatched for maintenance. Therefore, the fault diagnosis algorithm based on SCADA data analysis plays a crucial role in the maintenance of wind turbines.

Deep learning (DL) has recently received extensive attention from academics and the industry. It provides a theoretical basis for intelligent fault diagnosis technology.Many methods could be applied to detect failures by mining and learning the implicit relationship among the history data, such as autoencoder (AE), convolutional neural network (CNN), and long short term memory network (LSTM) [1, 2]. Lu et al. [3] applied a CNN to identify the failure by the multiscale features extracted from the rotary machinery data. Chen et al. [4] extracted the frequency features by the LSTM to detect the faults. In [5], a Residual Convolutional Autoencoder (DRCAE) was suggested, which utilized an AE to reconstruct input data to enhance the generalization ability of the propsed model. However, the fault diagnosis techniques mentioned above typically require significant data in the training phase and rely on the implicit assumption that the training and test data follow the same distribution. In wind farms, when the working condition of the wind turbine changes, there is a distribution difference between the collected training and testing datasets, so the above assumption cannot be met in practice. Therefore, traditional fault diagnosis models cannot perform effectively [6], so it is crucial to propose effective methods considering the variable working conditions.

DA provides a solution to solve the above issues, which can apply the knowledge learned from a specific source domain to some tasks of a target domain [7]. In the application of wind turbine fault diagnosis by analyzing the SCADA data, DA learns the knowledge from a source wind turbine and then apply it to a target wind turbine. Han et al. [8] dianosed the bearing fault proposed under different working conditions by an adversarial CNN. A deep sub-domain leading adaptive network was proposed for wind turbines under varying conditions in [9]. [10] proposed an adaptive domain network with adversarial training. A domain adaptation network combined with a pair-wise orthogonal classifier was proposed in [11], which could be applied in fault diagnosis in rotating machinery.

However, the above methods have the assumption that the label space in the source and target domain is the same and that knowledge is transferred to the same target domain. In practice, the SCADA data of wind turbines may contain more complex factors, so that the current model can only recognize fault classes in the source domain. It can not be able to identify those that are unknown in the target domain. However, new fault may appear in the target domain wind turbine during the testing process. These new classes are not presented in the source domain, leading to an open-set identifying problem when the target domain has different categories from the source domain with different data distributions. In this case, the traditional DA methods cannot solve the emergence of unknown categories, which may lead to negative transfer. A multi-discriminator weighted adversarial network (MWAN) is proposed to address the above issues.

# II. DOMAIN ADAPTIVE NETWORK

For the DA problems, let $D = \{ ( x _ { s } ^ { i } , y _ { s } ^ { i } ) \} _ { i = 1 } ^ { n _ { s } }$ and $T =$ $\{ ( x _ { t } ^ { i } ) \} _ { i = 1 } ^ { n _ { t } }$ represent the source and target domain data, and $n _ { s }$ and $n _ { t }$ are the number of samples. $p ( x _ { s } | y _ { s } )$ and $p ( x _ { t } | y _ { t } )$ denote the conditional distribution of the source and target domain characteristics. $y _ { s }$ and $y _ { t }$ are the label space in the source and target domain, respectively. $p ( x _ { s } )$ and $p ( x _ { t } )$ are the marginal distributions of the source and target domain characteristics, and $p ( x _ { s } ) ~ \neq ~ p ( x _ { t } )$ . The reason is that the data from the source and target domain may follow different distributions.

A novel unsupervised adversarial network is proposed. The unsupervised adversarial network is consisted of one feature extractor $T ^ { f }$ , one domain discriminator $D _ { o } ^ { d }$ , one label classifier $B ^ { y }$ ,inspired by the GAN [12]. The domain invariant feature is extracted by $T ^ { f }$ to confuse $D _ { o } ^ { d }$ , while the source or target features are differentiated by the domain discriminator $D _ { o } ^ { d }$ through adversarial training. Therefore, the parameters of $T ^ { f }$ and $D _ { o } ^ { d }$ are obtained by maximizing and minimizing the loss of $T ^ { f }$ and $D _ { o } ^ { d }$ , respectively.By doing this, an adversarial training between $T ^ { f }$ and $D _ { o } ^ { d }$ can be written as

$$
\begin{array} { r } { E ( \alpha ^ { f } , \alpha ^ { y } , \alpha ^ { d } ) = \displaystyle \frac { 1 } { n _ { s } } \sum _ { x ^ { i } \in D } J ^ { y } ( B ^ { y } ( T ^ { f } ( x ^ { i } ) ) , y ^ { i } ) } \\ { \displaystyle - \frac { 1 } { n _ { s } + n _ { t } } \sum _ { x ^ { i } \in D \cup T } J ^ { d } ( D _ { o } ^ { d } ( T ^ { f } ( x ^ { i } ) ) , d ^ { i } ) } \end{array}
$$

where $\alpha ^ { f } , \alpha ^ { y } , \alpha ^ { d }$ denote parameters of $T ^ { f } , \ B ^ { y }$ and $D _ { o } ^ { d } . \ d ^ { i }$ is the domain label. $J ^ { y }$ and $J ^ { d }$ are the cross entropy loss functions. The parameters $\alpha ^ { f }$ is obtained by maximizing the discriminator loss, which makes $p ( x _ { s } | y _ { s } )$ and $p ( x _ { t } | y _ { t } )$ similar. The classifier loss of the source domain data is then trained by $\alpha ^ { f }$ and $\alpha ^ { y }$ . The loss functions can be written as follows,

$$
\left( \hat { \alpha } ^ { f } , \hat { \alpha } ^ { y } \right) = \underset { \alpha ^ { f } , \alpha ^ { y } } { \arg \mathrm { ~ m i n } } E \left( \alpha ^ { f } , \alpha ^ { y } , \hat { \alpha } ^ { d } \right)
$$

$$
( \hat { \alpha } ^ { d } ) = \arg m i n E ( \hat { \alpha } ^ { f } , \hat { \alpha } ^ { y } , \alpha ^ { d } )
$$

# III. THE PROPOSED SCHEME BASED ONMULTI-DISCRIMINATOR WEIGHTED ADVERSARIALTRAINING

# A. Problem Formulation

• Let $\{ ( x _ { s } ^ { i } , y _ { s } ^ { i } ) \} _ { i = 1 } ^ { n _ { s } }$ and $\{ ( x _ { t } ^ { i } ) \} _ { i = 1 } ^ { n _ { t } }$ are the labeled and unlabeled wind turbine SCADA data from the source and target domain, respectively.   
• $Y _ { s }$ and $Y _ { t }$ denote the label space of the two wind turbines,respectively. $Y = Y _ { s } \cap Y _ { t }$ . $\overline { { Y _ { s } } }$ represents labels in source domain. $\overline { { Y _ { t } } }$ represents outlier labels in target domain.

A multi-discriminator weighted adversarial network (MWAN) is proposed that can accurately classify the target domain shared label spacewith the source domain and detect outliers. It can be seen from Fig. 1 that the MWAN involves one feature extractor, one classifier, and two discriminators. The feature extractor learns the features from the SCADA data by applying SAE. Then, the source and target domain share the same category distribution by applying the auxiliary and domain discriminator. The classifier is applied to label the target data. The function is expressed as follows,

$$
E _ { C } = \frac { 1 } { n _ { s } } \sum _ { i } ^ { n _ { s } } J ^ { y } \left( C \left( F \left( x _ { s } ^ { i } \right) \right) , y _ { s } ^ { i } \right)
$$

Two discriminators are applied in the DA part of this paper. The outlier data is identified by the auxiliary discriminator assigned weights to both the source and target domain data. Afterward, the domain discriminator is trained by weighing the source and target domain data.

![](images/c08f8256f10c2c7beb5c2ab22c9ae69286124115f647970488ca7cd40ab2f743.jpg)  
Fig. 1: Overview of MWAN in training, testing, and network details

# B. Source Class Weighting

We introduce an auxiliary discriminator $M _ { 0 }$ that utilizes Softmax activation to learn the weights $w _ { z }$ of all source data. The extracted feature is passed to the Softmax as follows,

$$
\sigma ( z _ { i } ) = \frac { \exp ( z _ { i } ) } { \displaystyle \sum _ { c = 1 } ^ { \infty } \exp ( z _ { c } ) }
$$

where $C _ { s }$ is the number of wind turbine fault categories, $\sigma$ is the Softmax function.So for $x _ { i }$ of a wind turbine, the output of the auxiliary discriminator is

$$
G _ { 0 } ( F ( x _ { i } ) ) = \sigma ( \varphi ( F ( x _ { i } ) ) )
$$

where $M _ { 0 } \left( F \left( x _ { i } \right) \right)$ is the probability falling into the source domain. So the weight $w ( x _ { s } ^ { i } )$ for the source sample is expressed as

$$
w ( x _ { s } ^ { i } ) = 1 - M _ { 0 } ( F ( x _ { s } ^ { i } ) )
$$

# C. Target Class Weighting

The auxiliary discriminator is used to weight outliers for the target domain data. The output value of the auxiliary discriminator also provides a similarity index. For each target

domain data sample, a large output indicates that the sample is likely derived from the source domain. The weighting function is as follows,

$$
w _ { 1 } ( x _ { t } ^ { i } ) = M _ { 0 } ( F ( x _ { t } ^ { i } ) )
$$

In addition, the classifier can also be used to calculate the sample weights for target domain. Samples from the source and target source are fed into SAE to extract feature $z$ , then $z$ is transmitted into the classifier to estimate the classification probability. The probabilities of source samples are corrected by cross-entropy loss, whereas the highest probability of target samples can be used to calculate the weights, the function can be defined as

$$
w _ { 2 } ( x _ { t } ^ { i } ) = \operatorname* { m a x } _ { c \in C _ { s } } C ( z , c )
$$

The two weights are normalized as follows.

$$
w ( x _ { t } ^ { i } ) = \frac { w _ { 1 } ( x _ { t } ^ { i } ) + w _ { 2 } ( x _ { t } ^ { i } ) } { \operatorname* { m a x } ( w _ { 1 } ( x _ { t } ^ { i } ) ) + \operatorname* { m a x } ( w _ { 2 } ( x _ { t } ^ { i } ) ) }
$$

A larger weight usually means that the target domain sample is within the shared category of the source and target domain, while a smaller weight means that the sample is likely to be an outlier. Therefore, in the test process, $w _ { t h }$ is set as the dividing line, samples smaller than $w _ { t h }$ are attached with the label of unknown fault, while samples larger than $w _ { t h }$ are identified by the model as specific fault category. $w _ { t h }$ is obtained by taking the average weights of target domain samples during the training process.

Finally, the test samples are classified according to the following rules,

$$
y ( x ) = \left\{ \begin{array} { l l } { \underset { c \in c _ { s } } { \arg \operatorname* { m a x } } C ( x , c ) , w ( x _ { t } ^ { i } ) > = w _ { t h } } \\ { \underset { \mathrm { u n k n o w n ~ f a u l t , ~ o t h e r w i s e } } { \operatorname { u n k n o w n } } \mathrm { f a u l t , } \mathrm { o t h e r w i s e } } \end{array} \right.
$$

where $y ( x )$ and $c$ are the prediction and category label, respectively.

# $D$ . Training Strategy

At the start of training, the auxiliary discriminator needs to improve in identifying source and target domain outlier samples. when the iterations increases, the auxiliary discriminator has gradually improved its performance in identifying abnormal samples and the shared classes. Therefore, the outliers are excluded derived from the source and target domain by the learnable weighs. The loss function is written as

$$
E _ { C } = \frac { 1 } { n _ { s } } \sum _ { i } ^ { n _ { s } } w ( x _ { s } ^ { i } ) J ^ { y } ( C ( F ( x _ { s } ^ { i } ) ) , y _ { s } ^ { i } )
$$

$$
\begin{array} { r } { E _ { G _ { 1 } } = - \displaystyle \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } w ( x _ { s } ^ { i } ) \log ( G _ { 1 } ( F ( x _ { s } ^ { i } ) ) ) } \\ { - \displaystyle \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } w ( x _ { t } ^ { j } ) \log ( 1 - G _ { 1 } ( F ( x _ { t } ^ { i } ) ) ) } \end{array}
$$

where $G _ { 1 }$ is used for adversarial training of the discriminator.

The training process can be conducted by maximizing the domain discriminator loss and minimizing the classifier losss. The following conditions (12)-(15) should be satisfied,

$$
\begin{array} { c } { { ( { \hat { \alpha } ^ { f } } , { \hat { \alpha } ^ { y } } ) = \arg \operatorname* { m i n } E _ { C } - E _ { G _ { 1 } } } } \\ { { { } } } \\ { { ( { \hat { \alpha } ^ { d } } ) = \arg \operatorname* { m i n } E _ { G _ { 1 } } } } \end{array}
$$

The parameters $\left( \hat { \alpha } ^ { f } , \hat { \alpha } ^ { d } , \hat { \alpha } ^ { y } \right)$ can be learned by minimizing the functions (13)-(15). During this pre-training process designed, the parameters of the feature extractor and classifier are learned. The pre-trained network parameters are applied as the initial parameters for the new training process.

# IV. CASE STUDY

# A. Dataset Description

The SCADA data is with $2 . 0  { \mathrm { M W } }$ rated power wind turbines in a specific part of China at 10-min intervals from 10/01/2014 at 00:00 to 31/12/2014 at 23:50. The collected data are marked according to the fault records, including four fault categories and one normal state. The fault components are hydraulic fault, converter fault, inverter fault, and generator brush fault, as shown in Table I.

TABLE I: Description of the wind turbine SCADA data   

<table><tr><td>Wind turbines</td><td>Fault categories</td><td>Labels</td></tr><tr><td rowspan="3">A1</td><td>Generator brush fault</td><td>S1</td></tr><tr><td>Inverter fault</td><td>S2</td></tr><tr><td>Hydraulic fault</td><td>S3</td></tr><tr><td rowspan="3">A2</td><td>Inverter fault</td><td>T2</td></tr><tr><td>Hydraulic fault</td><td>T3</td></tr><tr><td>Converter fault</td><td>T4</td></tr></table>

# B. Evaluation Index

To better assess the capability of the proposed model in recognizing unknown faults in the target domain, the $H _ { \mathrm { s c o r e } }$ evaluation metric is introduced, in addition to test accuracy and precision. The $H _ { \mathrm { s c o r e } }$ is expressed as follows,

$$
H _ { \mathrm { s c o r e } } = 2 \cdot { \frac { A c c _ { \mathrm { k n o w n } } \cdot A c c _ { \mathrm { u n k n o w n } } } { A c c _ { \mathrm { k n o w n } } + A c c _ { \mathrm { u n k n o w n } } } }
$$

where $A c c _ { \mathrm { k n o w n } }$ and $A c c _ { \mathrm { u n k n o w n } }$ denote the accuracy of classifying samples with shared categories and unknown categories in the target domain, respectively. Both $A c c _ { \mathrm { k n o w n } }$ and $A c c _ { \mathrm { u n k n o w n } }$ range from 0 to 1. The $H _ { s c o r e }$ evaluation metric is equal to 0 if the model only correctly identifies known faults or unknown faults that it has encountered before. The $H _ { s c o r e }$ value is improved only when known and unknown faults are identified simultaneously, which will truly reflect the ability of the model to identify known and unknown faults.

# C. Experimental Results Analysis

Two cross-domain transfer tasks are created on the experimental dataset, namely $\mathbf { A } 1 \to \mathbf { A } 2$ and $\mathrm { A } 2 {  } \mathrm { A } 1$ . For example, $\mathbf { A } 1 \to \mathbf { A } 2$ represents the model that transfers the diagnostic knowledge from A1 to the diagnostic task of A2, where A1 is the wind turbine dataset in the source domain, and A2 is the wind turbine dataset in the target domain. Some state-of-theart DA methods are compared to evaluate the performance of the proposed method, which are parameter transfer method prposed in [13], maximum mean discrepancy for domain adaptation (MMD-DA) in [14], domain adversarial neural network (DANN) in [15] and open-set DA by backpropagation (OSBP) in [16]. Table II and Fig. 2 show the classification result accuracy. It is seen that the test accuracy of the proposed method reaches more than 0.90. The existence of unknown fault classes in the target domain leads to negative transfer in the closed-set DA model, which affects the performance of the conventional DA methods. Although OSBP is a practical approach for resolving the Open-set DA problem and shows remarkable improvements compared to MMD-DA and DANN, it does not account for source outliers, resulting in a lower performance compared to our proposed method. Furthermore, our method achieves higher diagnostic accuracy, as measured by the $H _ { s c o r e }$ , highlighting the weighting strategy’s effectiveness. The $H _ { s c o r e }$ of OSBP and the proposed method are shown in Table III.

TABLE II: Accuracy of fault diagnosis model on the test set   

<table><tr><td></td><td>CNN</td><td>MMD-DA</td><td>DANN</td><td>OSBP</td><td>Proposed</td></tr><tr><td>A1→A2</td><td>62.41</td><td>70.53</td><td>70.71</td><td>84.64</td><td>93.61</td></tr><tr><td>A2→A1</td><td>63.19</td><td>71.07</td><td>71.13</td><td>85.65</td><td>94.17</td></tr><tr><td>Average</td><td>62.80</td><td>70.80</td><td>70.92</td><td>85.15</td><td>93.89</td></tr></table>

TABLE III: $H _ { s c o r e }$ of fault diagnosis model   

<table><tr><td colspan="2">OSBP</td><td rowspan="2">Proposed</td></tr><tr><td></td><td></td></tr><tr><td rowspan="2">A1→A2 A2→A1</td><td>0.842</td><td>0.926</td></tr><tr><td>0.852</td><td>0.937</td></tr><tr><td>Average</td><td>0.847</td><td>0.932</td></tr></table>

![](images/bebb00ea7fd5802ae5da4c8539dd0bb3864b09bf77ee2bc13843255360cb8991.jpg)  
Fig. 2: Confusion matrix of the test set.(a) OSBP( $\mathbf { A } 1 {  } \mathbf { A } 2$ ) (b) Proposed method $_ { \mathrm { A l } \to \mathrm { A } 2 }$ ) (c) OSBP ${ \bf A } 2 {  } { \bf A } 1$ ) (d) Proposed method $\mathrm { \bf ~ A } 2 \mathrm {  } \mathrm { \bf A } 1$ )

[2] L. Xu, K. Ding, G. He, Y. Li, and Z. Chen, “Resonance modulationvibration mechanism of equally-spaced planetary gearbox with a localized fault on sun gear,” Mech. Syst. Signal Process., vol. 166, Mar. 2022, Art. no. 108450. [3] C. Lu, Z.-Y. Wang, W. L. Qin et al., “Fault diagnosis of rotary machinery components using a stacked denoising autoencoder-based health state identification,” Signal Processing, vol. 130, pp. 377-388, Jan, 2017.   
[4] J. Chen, W. Hu, D. Cao et al., “An Imbalance Fault Detection Algorithm for Variable-Speed Wind Turbines: A Deep Learning Approach,” Energies, vol. 12, no. 14, Jul 2, 2019.   
[5] J. Yu and X. Zhou, ”One-Dimensional Residual Convolutional Autoencoder Based Feature Learning for Gearbox Fault Diagnosis,” IEEE Transactions on Industrial Informatics, Article vol. 16, no. 10, pp. 6347- 6358, Oct. 2020. [6] R. Huang, J. Li, Y. Liao, J. Chen, Z. Wang, and W. Li, ”Deep Adversarial Capsule Network for Compound Fault Diagnosis of Machinery Toward Multidomain Generalization Task,” IEEE Transactions on Instrumentation and Measurement, Article vol. 70, 2021 2021, Art. no. 3506311. [7] M. Wang and W. Deng, ”Deep visual domain adaptation: A survey,” Neurocomputing, Article vol. 312, pp. 135-153, Oct 27 2018. [8] T. Han, C. Liu, W. Yang, and D. Jiang, “A novel adversarial learning framework in deep convolutional neural network for intelligent diagnosis of mechanical faults,” Knowl. Based Syst., vol. 165, pp. 474–487, Feb. 2019. [9] X. Li, W. Zhang, Q. Ding, and J.-Q. Sun, “Multi-layer domain adaptation method for rolling bearing fault diagnosis,” Signal Process., vol. 157, pp. 180–197, Apr. 2019.   
[10] Z. Wu, H. Zhang, J. Guo et al., “Imbalanced bearing fault diagnosis under variant working conditions using cost-sensitive deep domain adaptation network,” Expert Systems with Applications, vol. 193, May 1, 2022.   
[11] Z. Chen, W. Yu, X. Ding et al., “Pair-Wise Orthogonal Classifier Based Domain Adaptation Network for Fault Diagnosis in Rotating Machinery,” IEEE Sensors Journal, vol. 22, no. 12, pp. 12086-12097, Jun 15, 2022.   
[12] A. Qin, H. Mao, K. Sun et al., “Cross-Domain Fault Diagnosis Based on Improved Multi-Scale Fuzzy Measure Entropy and Enhanced Joint Distribution Adaptation,” IEEE Sensors Journal, vol. 22, no. 10, pp. 9649-9664, May 15, 2022.   
[13] J. Si, H. Shi, T. Han et al., “Learn Generalized Features Via Multi-Source Domain Adaptation: Intelligent Diagnosis Under Variable/Constant Machine Conditions,” IEEE Sensors Journal, vol. 22, no. 1, pp. 510-519, Jan 1, 2022.   
[14] M. Long, Y. Cao, J. Wang, and M. Jordan, “Learning transferable features with deep adaptation networks,” in Proc. Int. Conf. Mach. Learn., 2015, pp. 97–105.   
[15] J. Li, R. Huang, G. He, S. Wang, G. Li, and W. Li, “A deep adversarial transfer learning network for machinery emerging fault detection,” IEEE Sensors J., vol. 20, no. 15, pp. 8413–8422, Aug. 2020.   
[16] K. Saito, S. Yamamoto, Y. Ushiku, and T. Harada, “Open set domain adaptation by backpropagation,” in Proc. Eur. Conf. Comput. Vis., 2018, pp. 153–168.

# V. CONCLUSION

A fault diagnosis model has benn proposed for cross-domain wind turbine fault diagnosis. The approach emphasizes a practical scenario where the target domain contains unknown fault classes that do not occur in the source domain. The source and target class weighting has been proposed to assign different weights to known and unknown target data before adversarial learning. Experiments on SCADA data sets from different wind turbines show the effectiveness and advantages of the proposed method.

# REFERENCES

[1] H. Chen, B. Jiang, S. X. Ding, and B. Huang, “Data-driven fault diagnosis for traction systems in high-speed trains: A survey, challenges, and perspectives,” IEEE Trans. Intell. Transp. Syst., vol. 23, no. 3, pp. 1700–1716, Mar. 2022.
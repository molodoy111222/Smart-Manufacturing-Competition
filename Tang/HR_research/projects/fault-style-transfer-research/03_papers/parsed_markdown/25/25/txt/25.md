# Cross-Domain Fault Diagnosis Method for Rotating Machinery Based on Multi-Representation Adaptation Neural Network

Kaifeng Zhang   
School of Artificial   
Intelligence and Automation   
Huazhong University of   
Science and Technology   
Wuhan, China   
z_kf@hust.edu.cn   
Guannan Cao   
School of Artificial   
Intelligence and Automation   
Huazhong University of   
Science and Technology   
Wuhan, China   
c_gn@hust.edu.cn   
Kaibo Zhou   
School of Artificial   
Intelligence and Automation   
Huazhong University of   
Science and Technology   
Wuhan, China   
zhoukb@hust.edu.cn Jie Liu   
School of Hydropower and   
Information Engineering   
Huazhong University of   
Science and Technology Wuhan, China jie_liu@hust.edu.cn

Abstract—The success of the fault diagnosis method based on deep learning depends on two conditions: 1) The training and test data sets must come from the same data distribution. 2) A large amount of labeled data with fault information is required. However, the working environment of rotating machinery is usually harsh and complex, the speed and load will change constantly, and it is very difficult to obtain plenty of labeled data with fault information. To solve these problems, a cross-domain rotating machinery fault diagnosis method is proposed. Firstly, the vibration signal of time series is transformed into a timefrequency image by continuous wavelet transform. Then the multi-representation adaptation network model is used for crossdomain fault diagnosis. Finally, the effectiveness of the proposed method is verified by six transfer fault diagnosis tasks.

Keywords—rotary machinery, fault diagnosis, domain adaptation, multi-representation adaptation network.

# I. INTRODUCTION

Rotating machinery is extensively used in industrial machinery equipment, and it plays an absolutely essential role in modern industrial production. Fault diagnosis of it is of vital importance to ensure the safety of industrial production. Recently, deep learning methods have attracted increasing research attention, because they can extract representative features from data automatically without requiring too much professional knowledge [1-2]. Now, the most widely used deep learning models are as follows: convolutional neural network, GoogLeNet, deep autoencoder, recurrent neural network and generative adversarial network. Sun et al. [3] designed a neural network based on autoencoder for the diagnosis of induction motors. Ding et al. [4] proposed a spindle bearing fault diagnosis system, which used wavelet packet energy as the input of the deep convolutional neural network, and it achieved good performance in diagnosing diverse machine faults. Zhao et al. [5] used the improved recurrent neural network to predict the residual life of the machine equipment, and diagnose the faults in the gearbox and bearings.

Despite the deep learning models have been applied successfully in the fault identification of rotary machinery, the deep learning model still has two deficiencies: (1) Deep learning methods usually assume the same data distribution of training and testing. However, the working environment of rotating machinery is usually harsh and complex, and the speed and load change constantly. They lead to different distributions of training data and testing data, which degrades the diagnostic performance. (2) Deep learning methods require amounts of labeled data with fault characteristic. But in actual industrial production the machine equipment cannot be in a fault state for a long time, and it is difficult to obtain enough fault data.

Domain adaptation is a transfer learning method, and it has been used to solve the deficiencies of the above deep learning models. Qian et al. [6] proposed a modified joint distribution adaptive (JDA) algorithm to align the conditional distribution and edge distribution of the vibration signal data sets. Zhu et al. [7] constructed a new convolutional neural network based on deep transfer learning to settle the problem of migration fault diagnosis under multi-work condition. Tong et al. [8] proposed an improved gearbox fault diagnosis approach based on the domain adaptation of migratable features, and it can realize fault diagnosis of rotary machinery under different working conditions. The primary goal of the domain adaptive approach is to transfer knowledge learned from source domain to a different but related target domain by reducing the differences between these two domains. This type of method requires labeled samples in source domain and unlabeled samples in target domain. The overall process of this method is as follows: firstly, the labeled data in the source domain is used to train network model to classify source domain samples. Secondly, some strategies are used to minimize the difference between two domains so that the trained model processes the samples in the target domain. Finally, the trained model can handle all samples well.

Different models can be applied to different domain adaptive methods. Due to the excellent performance of deep learning in automatic feature extraction, this paper will use multi-representation adaptation network to complete multiple migration fault diagnosis tasks under complex working conditions. The main innovations are as follows:

(1) Time-frequency analysis method is adopted for converting one-dimensional time-domain signal into twodimensional time-frequency images. The converted twodimensional signal contains more information than original signal and it reflects the relationship between the vibration signal frequency and time, which brings convenience to feature extraction.

(2) Multi-representation adaptation network (MRAN) is proposed to realize cross-domain rotary machinery fault diagnosis under complex working conditions. The network can extract multiple representations from a time-frequency image through multiple sub-structures. Maximum mean discrepancy (MMD) is used to decrease the difference between distribution of multiple representations extracted from different domains, so as to achieve cross-domain fault diagnosis. Compared with the conventional single-representation adaptation method, this method can extract more information in the two-dimensional time-frequency image and improve the fault diagnosis results.

# II. BASIC THEORY

# A. Continuous Wavelet Transform

Time-frequency imaging is an algorithm which converts time-series signal into the time-frequency signal. The original one-dimensional vibration signal is usually non-stationary and non-linear. Therefore, using the raw signal will affect the diagnosis result. One-dimensional signals can be converted into two-dimensional time-frequency images by the timefrequency analysis algorithm. The converted two-dimensional signal reflects the relationship between the vibration signal frequency and time, which can extract more fault feature information.

Basic wavelet is expressed as $\psi \left( t \right)$ , then the continuous wavelet function can be expressed as:

$$
\psi _ { a , b } \left( t \right) = \frac { 1 } { \sqrt { \left| a \right| } } \psi \left( \frac { t - b } { a } \right) a , b \in R , a \neq 0
$$

where $^ { a }$ denotes the scaling factor and $b$ denotes the timeshift factor. For signal $f \left( t \right) \in L ^ { 2 } \left( R \right)$ , CWT is defined as:

$$
W { \left( a , b \right) } = \frac { 1 } { \sqrt { \left| a \right| } } { \int _ { - \infty } ^ { + \infty } f { \left( t \right) } \psi ^ { \ast } \left( \frac { t - b } { a } \right) } d t
$$

where $^ *$ denotes conjugate.

According to (2), CWT has two variables: $^ { a }$ and $b$ , so the CWT result can be mapped to a two-dimensional image.

# B. Domain Adaptation

Domain adaptation is a hot research branch in transfer learning field. Knowledge transfer can be completed superbly without labeling target domain by reducing the difference between the source and target domains. There are two basic concepts in domain adaptation: domain and task. The domain is the main body of learning, which is mainly composed of data and the probability distribution of generating these data. The source domain consists of plentiful labeled data samples, and the target domain is a domain to be labeled with data. Completing the transfer task means the transfer of knowledge between these two domains. Task is the goal of learning, and it is mainly composed of two parts: data label and data to category mapping function.

According to the above two basic concepts, the domain adaptation can be visually described as follows: (1) Give a labeled source domain $D _ { s } = \left\{ x _ { i } , y _ { i } \right\} _ { i = 1 } ^ { n }$ denotes a and an unlabeled target domain $D _ { t } = \left\{ x _ { j } \right\} _ { j = 1 } ^ { m }$ . (2) Assume that their feature spaces are same, that $\boldsymbol { \chi } _ { s } = \boldsymbol { \chi } _ { t }$ , and the category space is also Same, that $\gamma _ { s } = \gamma _ { t }$ , but the category space is different, that $P _ { s } \left( x _ { s } \right) \neq P _ { t } \left( x _ { t } \right)$ . The goal of domain adaptation is to make the most of the information in labeled source domain, so that it can help finishing the target domain learn. In other words, it means using source domain datasets to train a classifier to classify target domain datasets.

# C. Maximum Mean Discrepancy

Decreasing the discrepancy is essential in transfer field. MMD is an algorithm with the highest frequency of usage, which measures the distance distributed in the regenerated Hilbert space. Suppose there are a dataset with distribution $X ^ { s } = \left\{ x _ { 1 } ^ { s } , . . . , x _ { n } ^ { s } \right\}$ and a dataset with distribution $X ^ { t } = \left\{ x _ { 1 } ^ { t } , . . . , x _ { m } ^ { t } \right\}$ . Then, a regenerated Hilbert space and a mapping function $\phi ( \bullet ) : X  H$ are given, which represents the map from the original space to the Hilbert space. MMD algorithm is represented as:

$$
M M D \left( X ^ { s } , X ^ { t } \right) = \left. \sum _ { i = 1 } ^ { n } \phi \left( x _ { i } ^ { s } \right) - \sum _ { j = 1 } ^ { m } \phi \left( x _ { j } ^ { t } \right) \right. _ { H }
$$

# III. CROSS-DOMAIN FAULT DIAGNOSIS BASED ON MRAN

# A. Method Flow

This paper proposes a cross-domain rotary machinery fault diagnosis approach, and the process chart is shown in Fig.1. Firstly, CWT is used to convert the original condition monitoring data under different working conditions into twodimensional images. These images are used to train subsequent models. Secondly, the MRAN model is used for cross-domain fault diagnosis. It extracts multiple representations from the two-dimensional image through multiple substructures. Then MMD is used to decrease the difference between the distribution of multi-representations extracted from these two domains, so as to achieve fault identification. Finally, the effectiveness of the proposed method is verified through six transfer fault diagnosis tasks.

![](images/922e7ff5fdadf6a436ee9af174ed6c386ab0162ad32a7d6674db76fd8d868f37.jpg)  
Fig. 1. The flow chart of the proposed method.

# B. Multiple-representation adaptation neural network

Deep transfer network methods have achieved acceptable results in fault identification in recent years. However, most present deep transfer methods only align the distribution of representations extracted by a single configuration. Therefore, the representation extracted by this method only contains local information, and the alignment method also focuses on local information, so it leads to reduced performance of transfer learning. In order to extract more information, more representations should be considered when aligning the distribution. Therefore, MRAN is used for rotary equipment fault diagnosis [9]. The model extracts multiple representations from the image through multiple substructures, so that more information can be extracted from the image. Then, MMD is used to decrease the difference between the distribution of multi-representations, which are extracted from the source domain and the target domain.

# C. Network Construction

In the unsupervised domain adaptation field, give a source domain $D _ { s } = \left\{ x _ { i } ^ { s } , y _ { i } ^ { s } \right\} _ { i = 1 } ^ { n _ { s } }$ with $n _ { s }$ labeled samples and a target domain $D _ { t } = \left\{ x _ { j } ^ { t } \right\} _ { j = 1 } ^ { n _ { t } }$ with $n _ { t }$ unlabeled samples, where $y _ { i } ^ { s } \in \left\{ 1 , 2 , . . . , C \right\}$ . The above domains samples come from different probability distributions $P$ and $\mathcal { Q }$ separately. Then, a deep neural network $y = f ( x )$ is constructed, which can decrease the shifts of cross-domain distribution and make it possible to learn multiple transferable representations.

More specifically, the network module can be partitioned into three subparts $g ( \bullet ) , h ( \bullet ) , s ( \bullet )$ ˈ where $g ( \bullet )$ denotes convolutional neural network, which can reduce image pixels and improve computational efficiency. Then, $h ( \cdot )$ is used to extract the information in the image. Finally, the label is predicted by the classifier $s ( \bullet )$ to obtain the fault diagnosis result. So, $y = f \bigl ( x \bigr )$ can be denoted as $y = s { \bigl ( } h { \bigl ( } g { \bigl ( } x { \bigr ) } { \bigr ) } { \bigr ) }$ . Different structures can extract different representations from the image. Therefore, a hybrid structure composed of multiple sub-structures is used to extract multiple representations from the processed image. The second subpart $h ( \cdot )$ consists of multiple substructures $h _ { 1 } ( \bullet ) , . . . , h _ { n _ { r } } ( \bullet )$ , where $n _ { r }$ denotes number of substructures. Multiple representations $h _ { 1 } ( g ( X ) ) , . . . , h _ { n _ { r } } ( g ( X ) )$ of the two-dimensional timefrequency image can be obtained through the second part. Domain adaptation tasks can be achieved by minimizing distribution differences based on multiple representations:

$$
\operatorname* { m i n } _ { f } \sum _ { i } ^ { n _ { r } } \hat { d } \big ( h _ { i } \big ( g \big ( X _ { s } \big ) \big ) , h _ { i } \big ( g \big ( X _ { t } \big ) \big ) \big )
$$

where $X$ denotes the set of data sequence, and $\hat { d } \big ( \cdot , \bullet \big )$

denotes the estimates of the difference between the two distributions. In order to realize the classification task, the connection vector $\left[ h _ { 1 } \left( g \left( X \right) \right) ; . . . ; h _ { n _ { r } } \left( g \left( X \right) \right) \right]$ is input into the classifier $s ( \cdot )$ , where the classifier consists of a fully connection layer and a softmax layer. The former reorganizes multi-representations, while the latter is used to output the tag of prediction. Eventually, the formula network is deduced as:

$$
y = f { \bigl ( } x { \bigr ) } = s { \bigl ( } { \Bigl [ } h _ { 1 } { \bigl ( } g { \bigl ( } X { \bigr ) } { \bigr ) } ; . . . ; h _ { n _ { r } } { \bigl ( } g { \bigl ( } X { \bigr ) } { \bigr ) } { \Bigr ] } { \Bigr ) } (
$$

# A. Data description

In order to verify the availability of the proposed method, this paper uses the mechanical-bearing data set provided by the University of Paderborn in Germany [10]. The experimental platform is shown in Fig. 2. The data set contains signal data obtained from healthy bearings, manually damaged bearings and actual damaged bearings. All of these bearings operate under different loads at $1 5 0 0 ~ \mathrm { r p m }$ , which is shown in Table I. The data set has three kinds of bearing health conditions: normal (n), inner ring fault (IRF) and outer ring fault (ORF). The sampling frequency of signal is $6 4 0 0 0 ~ \mathrm { H z }$ . According to different operating conditions, the data set can be divided into A, B and C.

# IV. EXPERIMENTAL VERIFICATION

![](images/84e8495c9b733a13e3e48342574417d6fbae2f2828af93ff01f8bed3e9c8a429.jpg)  
Fig. 2. Experimental platform.

TABLE II. PARAMETER SETTING   

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=1 colspan=1>batch size</td><td rowspan=1 colspan=1>32</td></tr><tr><td rowspan=1 colspan=1> iterations</td><td rowspan=1 colspan=1>200</td></tr><tr><td rowspan=1 colspan=1> learning rate</td><td rowspan=1 colspan=1>0.01</td></tr><tr><td rowspan=1 colspan=1>momentum</td><td rowspan=1 colspan=1>0.9</td></tr></table>

The proposed unsupervised transfer method is to complete mechanical-bearing fault diagnosis task under complex working conditions. As shown in Table I, each dataset contains 300 samples in the same working condition, which means the same load and speed, and each sample contains 2,560 timing points. In this paper, six transfer verification tasks were performed: $\mathrm { A } {  } \mathrm { B }$ , $\mathbf { A } {  } \mathbf { C }$ , $\mathrm { B } {  } \mathrm { C }$ , $\mathrm { B } \to \mathrm { A }$ , $\mathrm { C } \to \mathbf { A }$ and $\mathrm { C } \to \mathrm { B }$ . MRAN training follows the standard small batch random gradient descent algorithm. The same amount of data are extracted from source domain and target domain, so that the deviation caused by the domain size can be removed in each small batch. The specific network parameter settings are shown in Table II. This paper uses Python 3.7 to design and develop the algorithm. The experimental computer is configured with Intel $\mathrm { i } 7 { - } 8 7 0 0 \mathrm { k }$ CPU and 32G RAM.

TABLE I. DATA DESCRIPTION   

<table><tr><td rowspan=1 colspan=1>Datasets</td><td rowspan=1 colspan=1>HealthConditions</td><td rowspan=1 colspan=1>Number ofSamples</td><td rowspan=1 colspan=1>LoadTorque[Nm]</td><td rowspan=1 colspan=1>RadicalForce [N]</td></tr><tr><td rowspan=1 colspan=1>A</td><td rowspan=1 colspan=1>N/IRF/ORF</td><td rowspan=1 colspan=1>3×100</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>1000</td></tr><tr><td rowspan=1 colspan=1>B</td><td rowspan=1 colspan=1>N/IRF/ORF</td><td rowspan=1 colspan=1>3×100</td><td rowspan=1 colspan=1>0.7</td><td rowspan=1 colspan=1>400</td></tr><tr><td rowspan=1 colspan=1>C</td><td rowspan=1 colspan=1>N/IRF/ORF</td><td rowspan=1 colspan=1>3×100</td><td rowspan=1 colspan=1>0.7</td><td rowspan=1 colspan=1>1000</td></tr></table>

# B. Data preprocessing

After the data set is divided into A, B and C, it is necessary to transform the data into two-dimensional images, which contains time-frequency information. Then they can be used to train MRAN model. Figure 3 shows three kinds of health pictures obtained by continuous wavelet transform of data set A.

![](images/b169d7b88c4d53928699452efaf64fd34c3374615755ab44cf81ab2ceea5055f.jpg)  
Fig. 3. Time-frequency images of different healthy conditions.

# C. Experiment Results and Discussion

In order to validate the superiority of the proposed method, it is compared with other methods in the same experimental platform, and the setting of experimental parameters is reasonable and fair. The comparison methods are: joint distribution adaptation (JDA) [11], geodesic flow kernel (GFK) [12] and transfer joint matching (TJM) [13]. In order to avoid errors and contingencies of results, each method carries out five repeated experiments under each transfer fault diagnosis task, and takes the average value of the experimental results. As shown in Table III, the test results can be seen that the average test accuracy of proposed method reaches $9 8 . 4 9 \%$ , which is better than the other three methods.

TABLE III. EXPERIMENTAL RESULT   

<table><tr><td rowspan=1 colspan=1>Method</td><td rowspan=1 colspan=1>JDA</td><td rowspan=1 colspan=1>GFK</td><td rowspan=1 colspan=1>TJM</td><td rowspan=1 colspan=1>Proposedmethod</td></tr><tr><td rowspan=1 colspan=1>A→B</td><td rowspan=1 colspan=1>62.67%</td><td rowspan=1 colspan=1>71.33%</td><td rowspan=1 colspan=1>69.00%</td><td rowspan=1 colspan=1>98.33%</td></tr><tr><td rowspan=1 colspan=1>A→C</td><td rowspan=1 colspan=1>59.67%</td><td rowspan=1 colspan=1>70.67%</td><td rowspan=1 colspan=1>71.00%</td><td rowspan=1 colspan=1>99.53%</td></tr><tr><td rowspan=1 colspan=1>B→C</td><td rowspan=1 colspan=1>60.00%</td><td rowspan=1 colspan=1>69.33%</td><td rowspan=1 colspan=1>67.67%</td><td rowspan=1 colspan=1>97.60%</td></tr><tr><td rowspan=1 colspan=1>B→A</td><td rowspan=1 colspan=1>62.33%</td><td rowspan=1 colspan=1>67.33%</td><td rowspan=1 colspan=1>69.33%</td><td rowspan=1 colspan=1>99.20%</td></tr><tr><td rowspan=1 colspan=1>C→A</td><td rowspan=1 colspan=1>69.33%</td><td rowspan=1 colspan=1>75.00%</td><td rowspan=1 colspan=1>77.00%</td><td rowspan=1 colspan=1>100.00%</td></tr><tr><td rowspan=1 colspan=1>C→B</td><td rowspan=1 colspan=1>66.33%</td><td rowspan=1 colspan=1>68.33%</td><td rowspan=1 colspan=1>67.33%</td><td rowspan=1 colspan=1>96.27%</td></tr><tr><td rowspan=1 colspan=1>average</td><td rowspan=1 colspan=1>63.39%</td><td rowspan=1 colspan=1>70.33%</td><td rowspan=1 colspan=1>70.22%</td><td rowspan=1 colspan=1>98.49%</td></tr></table>

# V. CONCLUSION

This paper proposes a cross-domain method for rotary machinery fault detection. Firstly, the signal of time series is transformed into time-frequency image through continuous wavelet transform. The time-frequency image contains reflects the relationship between frequency and time, which is convenient for fault feature extraction. Then, MRAN is used to achieve cross-domain fault diagnosis under complex working conditions. The network extracts multiple representations from time-frequency images through multiple substructures, and MMD is used to decrease the difference between the distribution of multi-representations extracted from source domain and target domain, so as to achieve cross domain fault identification. Finally, the effectiveness of the proposed method is verified by six transfer fault diagnosis tasks. In the future work, we will further verify the more complex working conditions.

# ACKNOWLEDGEMENT

Supported by the National Key Research and Development Program of China (No.2018YFB2003303), the Fundamental Research Funds for the Central Universities (No. 2019kfyXJJS137) and the research fund (No. 61400020401).

# REFERENCES

[1] F濁 Zhou, S. Yang, H. Fujita, D. Chen, and C. Wen, “Deep learning fault diagnosis method based on global optimization GAN for unbalanced data,” Knowledge-Based Systems, 187, 104837, 2020.   
[2] Y. Wang, Z. Pan, X. Yuan, C. Yang, and W. Gui, “A novel deep learning based fault diagnosis approach for chemical process with extended deep belief network,” ISA transactions, 96, 457-467, 2020.   
[3] W. Sun, S. Shao, R. Zhao, Yan, X. Zhang, and X. Chen, “A sparse auto-

encoder-based deep neural network approach for induction motor faults classification,” J. Measurement, 89: 171-178, 2016.

[4] X. Ding, Q. He, “Energy-fluctuated multiscale feature learning with deep convnet for intelligent spindle bearing fault diagnosis,” J. IEEE Transactions on Instrumentation and Measurement, 66(8): 1926-1935, 2017.   
[5] R. Zhao, D. Wang, R. Yan, K. Mao, and J. Wang, “Machine health monitoring using local feature-based gated recurrent unit networks,” J. IEEE Transactions on Industrial Electronics, 65(2): 1539-1548, 2018.   
[6] W. Qian, S. Li, P. Yi, and K. Zhang, “A novel transfer learning method for robust fault diagnosis of rotating machines under variable working conditions,” J. Measurement, 138: 514-525, 2019.   
[7] J. Zhu, N. Chen, C. Shen, “A new deep transfer learning method for bearing fault diagnosis under different working conditions,” J. IEEE Sensors Journal, 2019.   
[8] Z. Tong, W. Li, B. Zhang, and M. Zhang, “Bearing fault diagnosis based on domain adaptation using transferable features under different working conditions,” J. Shock and Vibration, 2018: 1-12, 2018.   
[9] Y. Zhu, F. Zhuang, J. Wang, Z. Chen, Z. Shi, W. Wu, “Multirepresentation adaptation network for cross-domain image classification,” J. Neural Networks, 119: 214-221, 2019.   
[10] https://mb.uni-paderborn.de/kat/forschung/datacenter/bearing-atacenter/   
[11] M. Long, J. Wang, G. Ding, J. Sun, and P. S Yu, “Transfer feature learning with joint distribution adaptation” C. Proceedings of the 2013 IEEE International Conference on Computer Vision, 2013, 2200–2207.   
[12] B. Gong, Y. Shi, F. Sha, and K. Grauman, “Geodesic flow kernel for unsupervised domain adaptation” C. IEEE Conference on Computer Vision & Pattern Recognition, 2012, 2066–2073.   
[13] M. Long, J. Wang, G. Ding, J. Sun, and P. S Yu, “Transfer Joint Matching for Unsupervised Domain Adaptation” 2014 IEEE Conference on Computer Vision and Pattern Recognition, 2014, 1410–1417.
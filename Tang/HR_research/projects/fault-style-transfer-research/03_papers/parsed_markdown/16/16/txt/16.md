# Intelligent Fault Diagnosis of Rolling Bearing Based on Deep Transfer Learning

Lei Fang   
School of Communications and   
Information Engineering   
Xi'an University of Posts and   
Telecommunications   
Xi'an, China   
1101214009@qq.com

Yao Liu\* School of Communications and Information Engineering Xi'an University of Posts and Telecommunications Xi'an, China yaoliu@xupt.edu.cn \*Corresponding author

Xuan Li   
School of Communications and   
Information Engineering   
Xi'an University of Posts   
and Telecommunications   
Xi'an, China   
lixiwit@163.com   
Jiantao Chang   
School of Mechano-Electronic   
Engineering   
Xidian University   
Xi'an, China   
taocj@xidian.edu.cn

Abstract—Aiming at the problem of poor effect of traditional machine learning and deep learning fault diagnosis methods in actual industrial scenarios, which is caused by the data distribution difference due to the change of equipment working conditions, an intelligent fault diagnosis method for rolling bearing based on deep transfer learning is proposed. Firstly, the original time domain vibration signal is preprocessed using a sliding window to construct a sample dataset; Secondly, a Deep Residual Shrinkage Network (DRSN) is used to filter out the sample noise and automatically extract the data features; Then, the marginal distribution and conditional distribution between the domains are aligned by Maximum Mean Discrepancy (MMD) and Local Maximum Mean Discrepancy (LMMD), and the difference of data feature distribution between different working conditions is weakened; Finally, experimental verification is carried out on two multi-condition rolling bearing datasets. The results show that the proposed method has a good fault diagnosis capability under variable working conditions.

Keywords—rolling bearing fault diagnosis, deep residual shrinkage network, deep transfer learning, unsupervised domain adaptation

# I. INTRODUCTION

Rolling bearing is one of the core components of rotating equipment, which plays an important role in ensuring the normal operation of equipment. Under the complex working conditions of high load and strong impact, rolling bearings are prone to failure, resulting in equipment damage, production interruption and other problems, causing serious economic losses and even threatening personal safety [1]. Therefore, it is significant to carry out safety monitoring of the working environment of rolling bearings and fault diagnosis of the operating state, especially to determine the fault types of rolling bearings [2].

At present, data-driven rolling bearing fault diagnosis methods are widely used by virtue of their fast and accurate characteristics, but most of the data-driven fault diagnosis methods need to satisfy two basic conditions: there are sufficiently available labeled samples; the data satisfy the same distribution. However, in real industrial scenarios, the working speed and load of the running bearings usually change [3], and the data generally cannot meet the same distribution condition. In addition, the equipment is in a healthy operating state in most cases, the fault data is difficult to obtain, and the traditional machine learning and deep learning fault diagnosis methods are limited. In order to solve the problem of variable working conditions and few labels, transfer learning has been introduced in the field of fault diagnosis, in which the unsupervised domain adaptation technique can solve the problem of inconsistent data distribution of labeled and unlabeled samples by extracting domain invariant features, so it has been widely studied. For example, WEN [4] et al. use self-encoders combined with MMD to minimize the distribution discrepancy between domains; An [5] et al. extract domain invariant features to improve crossdomain diagnosis performance by adding MK-MMD loss to the feature layer.

Although the above methods have solved the limitations of traditional machine learning and deep learning in the field of fault diagnosis and achieved good results in the diagnosis task of variable working conditions, they all focus only on the marginal distribution discrepancy and ignore the conditional distribution discrepancy, and it is difficult to ensure that the extracted features contain effective category information. Based on the above background, this paper proposes a deep transfer rolling bearing fault diagnosis method with joint distribution alignment, which achieves a more accurate fault diagnosis under variable working conditions by both considering the marginal distribution and the conditional distribution alignment.

# II. BASIC THEORY

# A. Deep Residual Shrinkage Network

Deep Residual Shrinkage Network (DRSN) is improved on the basis of deep residual network, which is an integration of deep residual network, attention mechanism and soft threshold function, the basic structure of DRSN is shown in Figure. 1. It works by noticing unimportant features through the attention mechanism and setting them to 0 with the soft threshold function, thus enhancing the ability of deep neural networks to extract useful features from noisy signals.

DRSN adds a soft threshold function and a threshold acquisition sub-network to the residual module of the deep residual network to form a new module, which is called Residual Shrinkage Building Unit (RSBU), and its structure is shown in Fig. 2.

Soft threshold function has been widely used in many noise reduction algorithms, its role is to set the absolute value of the eigenvalue below a threshold to 0, the rest of the eigenvalue contraction in the direction of 0. The soft threshold function formula is shown in equation (1).

$$
y = \left\{ { \begin{array} { l l } { x - \tau \quad } & { x > \tau } \\ { 0 \quad - \tau \leq x \leq - \tau } \\ { x + \tau \quad } & { x < - \tau } \end{array} } \right.
$$

where $x$ is the input feature value; $y$ is the output; $\tau$ is the threshold.

$\tau$ is automatically learned by the threshold acquisition subnetwork. In Fig. 2, C is the number of channels of the input feature map, W is the width, and 1 is the height. The role of the threshold acquisition sub-network is to automatically determine the threshold value for each sample, and its detailed process is to take the absolute value of the feature map $x$ , and through the GAP, BN, ReLU and the two fully connected layers, and the final scaling parameter is given by equation (2):

$$
\alpha = \frac { 1 } { 1 + e ^ { - z } }
$$

where, $z$ and $\alpha$ are the feature and scaling parameters of neurons respectively. The further threshold $\tau$ can be calculated by the following equation:

$$
\tau = \alpha \bullet a \nu e r a g e | x |
$$

where $x$ is the feature mapping and $\tau$ is the threshold of the feature mapping.

![](images/5a0c032aeee4bd5d8f15c1662fc9fc9c54647bb6239a1af17d9ab1a981b4b6c9.jpg)  
Fig. 1. Deep Residual Shrinkage Network structure

![](images/94cd0d635005055835a9b1d15cc2ae8f486b41746c8e2ab44b2a23453f973a6f.jpg)  
Fig. 2. Residual Shrinkage Building Unit

# B. Maximum Mean Discrepancy

Maximum Mean Discrepancy (MMD) is used to measure the distance between two different but related distributions of random variables. In transfer learning, the expression for the MMD distance between the source and target domains is:

$$
M M D \big ( x _ { s } , x _ { t } \big ) = \left\| \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi \big ( x _ { s _ { i } } \big ) - \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } \phi \big ( x _ { t _ { j } } \big ) \right\| _ { H }
$$

$\boldsymbol { x } _ { s } = [ x _ { s _ { 1 } } , \cdots , x _ { s _ { n } } ]$ represents the source domain dataset, $\boldsymbol { x } _ { t } = [ x _ { t _ { 1 } } , \cdots , x _ { t _ { j } } ]$ represents the target domain dataset, $n _ { s }$ and $n _ { t }$ represents the number of samples in the source and target domain respectively, $\left\| \cdot \right\| _ { H }$ represents the regenerated Hilbert space, $\phi ( \cdot )$ represents a mapping from the original space to the Hilbert space.

# C. Local Maximum Mean Discrepancy

The goal of Local Maximum Mean Discrepancy (LMMD) is to align the feature distributions under the same category in the source and target domain. LMMD is calculated as follows:

$$
\begin{array} { c } { { { \cal L M M D } ( X , Y ) = \displaystyle \frac { 1 } { C } \sum _ { c = 1 } ^ { C } \left\| \displaystyle \sum _ { s ^ { \prime } = D _ { s } } { \cal W } _ { i } ^ { c s } { \phi } ( x _ { i } ^ { s } ) - \displaystyle \sum _ { s ^ { \prime } \geq D _ { s ^ { \prime } } } { \cal W } _ { j } ^ { c s } { \phi } ( x _ { j } ^ { s } ) \right\| _ { F } ^ { 2 } } } \\  { { \cal \Bigg [ \displaystyle \sum _ { i = 1 } ^ { D _ { s } } \displaystyle \sum _ { j = 1 } ^ { D _ { s ^ { \prime } } } { \cal W } _ { i } ^ { c s } { \cal W } _ { j } ^ { s c } { \cal k } ( z _ { i } ^ { s } , z _ { i } ^ { s } ) \mathrm {  ~ \Bigg ] } } } \\  { { \mathrm { = } \displaystyle \frac { 1 } { C } \displaystyle \sum _ { c = 1 } ^ { C } - 2 \displaystyle \sum _ { i = 1 } ^ { D _ { s } } \displaystyle \sum _ { j = 1 } ^ { n _ { s ^ { \prime } } } { \cal W } _ { i } ^ { c s } { \cal W } _ { j } ^ { c s } { \cal k } ( z _ { i } ^ { s } , z _ { i } ^ { t } ) } } \\  { { \mathrm { + } \displaystyle \sum _ { i = 1 } ^ { D _ { s } } \displaystyle \sum _ { j = 1 } ^ { D _ { s } } { \cal W } _ { i } ^ { c s } { \cal W } _ { j } ^ { c s } { \cal k } ( z _ { i } ^ { t } , z _ { i } ^ { t } ) } } \end{array}
$$

where $x _ { i } ^ { s }$ and $\boldsymbol { x } _ { j } ^ { t }$ respectively represent the ith sample of the source domain and the jth sample of the target domain, $\boldsymbol { W } _ { i } ^ { s c }$ and ${ \cal W } _ { j } ^ { s c }$ respectively represent $x _ { i } ^ { s } \ , \ x _ { j } ^ { t }$ samples belonging to the weight of class C, $\sum _ { i = 1 } ^ { n _ { s } } W _ { i } ^ { s c }$ and $\sum _ { j = 1 } ^ { n _ { t } } W _ { j } ^ { t c }$ are both equal to 1, $z _ { i } ^ { s }$ and $\boldsymbol { z } _ { i } ^ { t }$ respectively represent the source domain feature and target domain feature output by the ith sample in the model. Definition $\textstyle W _ { i } ^ { c }$ represents the weight of the current sample label to the label of class C, which can be calculated by equation (6):

$$
\mathcal { W } _ { i } ^ { c } = \frac { y _ { i c } } { \sum _ { ( x _ { j } , y _ { j } ) \in D } y _ { j c } }
$$

where $y _ { i c }$ represents the value of class $\textrm { C }$ in vector y, the source domain data label is known, $W _ { i } ^ { c }$ can be calculated with the known label $y _ { i c }$ , and the target domain label is unknowable, then the weight is calculated with the pseudo-label output ${ \hat { y } } _ { i } = f ( x _ { i } )$ of the network.

# III. FAULT DIAGNOSIS MODEL OF ROLLING BEARINGS UNDER VARIABLE WORKING CONDITIONS BASED ON JOINT DISTRIBUTION ALIGNMENT

# A. Network Model Architecture

The network is mainly composed of a feature extractor layer and a domain adaptation layer, as shown in Fig. 3. Among them, the feature extractor layer uses a one-dimensional deep residual shrinkage network based on ResNet18, which is mainly composed of 1 convolution layer and 4 residual shrinkage modules, which can effectively reduce noise on the input data. The domain adaptation module is embedded in the fully connected layer FC2, and the marginal distribution and conditional distribution of the source domain and target domain are aligned by minimizing the MMD distance and LMMD distance. The specific structural parameters of the network model are shown in Table I.

![](images/316e77c749f34f4c9315de434caaaede957a638e38fcef8eb7271ced111867ff.jpg)  
Fig. 3. Deep transfer rolling bearing fault diagnosis network architecture based on joint distribution alignment

# B. Network Model Training Optimization

The optimization objective of the network model consists of three components, which are:

1) Minimize the source domain classification loss $L _ { c }$ .

2) Minimize the MMD loss between source and target domains.

3) Minimize the LMMD loss between source and target domains.

the overall optimization objective is:

$$
\begin{array} { c } { { L = L _ { c } + \lambda L _ { m n d } + \eta L _ { l m m . } } } \\ { { { } } } \\ { { \lambda = \displaystyle \frac { 2 } { 1 + \exp ^ { - 1 0 t / T } } - 1 } } \\ { { { } } } \\ { { \eta = \displaystyle \frac { 2 } { 1 + \exp ^ { - 1 0 t / T } } - 1 } } \end{array}
$$

where $t$ is the number of current training iterations and $\mathrm { T }$ is the total number of iterations

# C. Fault Diagnosis Process

Step 1: Dataset construction, the data length of this paper is set to 1024.

Step 2: Input labeled source domain data and unlabeled target domain data into the model for feature extraction.

Step 3: Calculate the classification loss of source domain, MMD loss and LMMD loss between source domain and target domain.

Step 4: Update the model by backpropagation.

Step 5: Input the test dataset into the trained fault diagnosis model to obtain the diagnosis result and complete the fault diagnosis.

TABLE I. NETWORK MODEL STRUCTURE PARAMETERS   

<table><tr><td rowspan=1 colspan=1>Network LayerName</td><td rowspan=1 colspan=3>Kernel size, Stepsize,Padding</td><td rowspan=1 colspan=1>Output Size</td></tr><tr><td rowspan=1 colspan=1>Input</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1>(1024,1)</td></tr><tr><td rowspan=1 colspan=1>Convld</td><td rowspan=1 colspan=3>[7,2,3]</td><td rowspan=1 colspan=1>(512.8)</td></tr><tr><td rowspan=1 colspan=1>Layer1</td><td rowspan=1 colspan=3>[3,1,1]×4</td><td rowspan=1 colspan=1>(512.8)</td></tr><tr><td rowspan=1 colspan=1>Layer2</td><td rowspan=1 colspan=3>[3,2,1][3,1,1][3,2,1][3,1,1]</td><td rowspan=1 colspan=1>(256,16)</td></tr><tr><td rowspan=1 colspan=1>Layer3</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>[3,2,1][3,1,1][3,2,1][3,1,1]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>(128,32)</td></tr><tr><td rowspan=1 colspan=1>Layer4</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>[3,2,1][3,1,1][3,2,1][3,1,1]</td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>(64,64)</td></tr><tr><td rowspan=1 colspan=1>Average pool</td><td rowspan=1 colspan=3>[2,2,0]</td><td rowspan=1 colspan=1>(32,64)</td></tr><tr><td rowspan=1 colspan=1>Flatten</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1>2048</td></tr><tr><td rowspan=1 colspan=1>Fc1</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1>512</td></tr><tr><td rowspan=1 colspan=1>Fc2，Softmax</td><td rowspan=1 colspan=3></td><td rowspan=1 colspan=1>5/4</td></tr></table>

# A. Dataset Description

In this paper, the bearing datasets of Paderborn University and Jiangnan University are used for experimental verification.

Paderborn University Bearing Dataset: The test rig consists of an electric motor, torque measuring shaft, rolling bearing test module, flywheel and load motor, as shown in Fig. 4, and the test bearings are all model 6203 rolling bearings with a sampling frequency of $6 4 ~ \mathrm { k H z }$ . According to the different rotational speeds, loads and radial forces can be classified into four different working conditions, as shown in Table 2. The fault bearing is divided into two types of artificial and real damage, and the health state is divided into three types of inner ring damage, outer ring damage and normal. In this paper, four accelerated test damaged bearings and one healthy bearing are selected to verify the performance of the proposed fault diagnosis model. The information of the accelerated test damaged bearings and healthy bearings is shown in Table 3, the damage pattern is fatigue pitting, the fault types are outer ring damage and inner ring damage, and there are two fault levels for each fault type, so there are five fault classes for each condition.

![](images/a9765250498b369e5c810c64da5383eccee24e65905b95d4c56344765da6298d.jpg)  
Fig. 4. Paderborn University bearing fault test platform

TABLE II. PADERBORN UNIVERSITY BEARING DATASET WORKING CONDITION CLASSIFICATION   

<table><tr><td rowspan=1 colspan=1>WorkingCondition</td><td rowspan=1 colspan=1>Rotation Speed/(r/min)</td><td rowspan=1 colspan=1>Load /Nm</td><td rowspan=1 colspan=1>Radial Force/N</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>1500</td><td rowspan=1 colspan=1>0.7</td><td rowspan=1 colspan=1>1000</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>900</td><td rowspan=1 colspan=1>0.7</td><td rowspan=1 colspan=1>1000</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>1500</td><td rowspan=1 colspan=1>0.1</td><td rowspan=1 colspan=1>1000</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>1500</td><td rowspan=1 colspan=1>0.7</td><td rowspan=1 colspan=1>400</td></tr></table>

TABLE III. SINGLE CONDITION FAULT BEARING INFORMATION   

<table><tr><td rowspan=1 colspan=1>BearingNumber</td><td rowspan=1 colspan=1>DamagePattern</td><td rowspan=1 colspan=1>Fault Type</td><td rowspan=1 colspan=1>FaultLevel</td></tr><tr><td rowspan=1 colspan=1>KA04</td><td rowspan=1 colspan=1>fatigue pitting</td><td rowspan=1 colspan=1>Outer ringdamage</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>KA16</td><td rowspan=1 colspan=1>fatigue pitting</td><td rowspan=1 colspan=1>Outer ringdamage</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>KI04</td><td rowspan=1 colspan=1>fatigue pitting</td><td rowspan=1 colspan=1>Inner ringdamage</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>KI18</td><td rowspan=1 colspan=1>fatigue pitting</td><td rowspan=1 colspan=1>Inner ringdamage</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>K001</td><td rowspan=1 colspan=1>none</td><td rowspan=1 colspan=1>HealthyBearing</td><td rowspan=1 colspan=1>none</td></tr></table>

Jiangnan University Bearing Dataset: The bearing dataset of Jiangnan University has four health states: normal, inner ring damage, outer ring damage and rolling element damage. The accelerometer was used to collect vibration signals at three different speeds ( $1 0 \ \mathrm { H z }$ , $1 3 . 3 ~ \mathrm { H z }$ and $1 6 . 7 ~ \mathrm { H z }$ ) at a sampling frequency of $5 0 ~ \mathrm { k H z }$ , The working conditions are shown in Table 4. Fig. 5 shows the illustration and photo of the experimental setup for rolling bearing fault diagnosis.

![](images/d225f1336c23a5b25c3b831d4351eefda0df40bf87c9a49a8a9bb61e81f9c21d.jpg)  
Fig. 5. Experimental setup for the rolling bearing fault diagnosis. (a) illustration of the rotation machinery and (b) the motor in the field

TABLE IV. JNU BEARING DATASET WORKING CONDITION CLASSIFICATION   

<table><tr><td rowspan=1 colspan=1>WorkingCondition</td><td rowspan=1 colspan=1>Rotation Speed/(r/min)</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>600</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>800</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>1000</td></tr></table>

# B. Comparison Benchmark and Experimental Parameters

In order to verify the effectiveness of the joint distribution alignment method proposed in this paper, the same feature extraction network is used to compare with the LMMD and MMD methods. Using the Pytorch deep learning framework, the training batch is 64, momentum SGD is used for model optimization, the initial momentum is 0.9, the learning rate is 0.001, and the number of iterations is 100.

# C. Comparative Experiments and Analysis

The proposed method was experimentally verified on the bearing datasets of Paderborn University and Jiangnan University. The transfer was carried out between different working conditions, and the accuracy of each transfer and the average value of multiple experiments were calculated. The results are shown in Table 5 and Table 6 respectively. It can be seen from the results that using LMMD alone, that is, aligning the conditional distribution of the source domain and the target domain is better than using MMD alone, that is, aligning the marginal distribution, and aligning the marginal distribution and the conditional distribution at the same time can further improve the performance of the model, and obtain the highest accuracy in most experiments and average results. The results show that the fine-grained information of each category can be mined while the sample is globally aligned by using joint distribution alignment, thus improving the accuracy of fault diagnosis.

TABLE V. DIAGNOSTIC RESULTS OF PADERBORN UNIVERSITY BEARING DATASET   

<table><tr><td rowspan=1 colspan=1>WorkingCondition</td><td rowspan=1 colspan=1>LMMD+MMD</td><td rowspan=1 colspan=1>LMMD</td><td rowspan=1 colspan=1>MMD</td></tr><tr><td rowspan=1 colspan=1>0-1</td><td rowspan=1 colspan=1>91.52%</td><td rowspan=1 colspan=1>90.56%</td><td rowspan=1 colspan=1>83.52%</td></tr><tr><td rowspan=1 colspan=1>0-2</td><td rowspan=1 colspan=1>98.88%</td><td rowspan=1 colspan=1>98.56%</td><td rowspan=1 colspan=1>96.16%</td></tr><tr><td rowspan=1 colspan=1>0-3</td><td rowspan=1 colspan=1>97.12%</td><td rowspan=1 colspan=1>96.24%</td><td rowspan=1 colspan=1>89.44%</td></tr><tr><td rowspan=1 colspan=1>1-0</td><td rowspan=1 colspan=1>95.76%</td><td rowspan=1 colspan=1>95.20%</td><td rowspan=1 colspan=1>88.88%</td></tr><tr><td rowspan=1 colspan=1>1-2</td><td rowspan=1 colspan=1>94.32%</td><td rowspan=1 colspan=1>94.08%</td><td rowspan=1 colspan=1>83.20%</td></tr><tr><td rowspan=1 colspan=1>1-3</td><td rowspan=1 colspan=1>89.12%</td><td rowspan=1 colspan=1>87.92%</td><td rowspan=1 colspan=1>78.08%</td></tr><tr><td rowspan=1 colspan=1>2-0</td><td rowspan=1 colspan=1>99.12%</td><td rowspan=1 colspan=1>98.72%</td><td rowspan=1 colspan=1>96.72%</td></tr><tr><td rowspan=1 colspan=1>2-1</td><td rowspan=1 colspan=1>90.80%</td><td rowspan=1 colspan=1>90.64%</td><td rowspan=1 colspan=1>81.60%</td></tr><tr><td rowspan=1 colspan=1>2-3</td><td rowspan=1 colspan=1>97.76%</td><td rowspan=1 colspan=1>97.92%</td><td rowspan=1 colspan=1>83.76%</td></tr><tr><td rowspan=1 colspan=1>3-0</td><td rowspan=1 colspan=1>97.36%</td><td rowspan=1 colspan=1>96.88%</td><td rowspan=1 colspan=1>83.36%</td></tr><tr><td rowspan=1 colspan=1>3-1</td><td rowspan=1 colspan=1>90.80%</td><td rowspan=1 colspan=1>90.00%</td><td rowspan=1 colspan=1>80.24%</td></tr><tr><td rowspan=1 colspan=1>3-2</td><td rowspan=1 colspan=1>98.64%</td><td rowspan=1 colspan=1>98.08%</td><td rowspan=1 colspan=1>81.44%</td></tr><tr><td rowspan=1 colspan=1>AverageValue</td><td rowspan=1 colspan=1>95.10%</td><td rowspan=1 colspan=1>94.57%</td><td rowspan=1 colspan=1>85.53%</td></tr></table>

TABLE VI. DIAGNOSTIC RESULTS OF JIANGNAN UNIVERSITY BEARING DATASET   

<table><tr><td rowspan=1 colspan=1>WorkingCondition</td><td rowspan=1 colspan=1>LMMD+MMD</td><td rowspan=1 colspan=1>LMMD</td><td rowspan=1 colspan=1>MMD</td></tr><tr><td rowspan=1 colspan=1>0-1</td><td rowspan=1 colspan=1>97.50%</td><td rowspan=1 colspan=1>97.08%</td><td rowspan=1 colspan=1>95.63%</td></tr><tr><td rowspan=1 colspan=1>0-2</td><td rowspan=1 colspan=1>88.85%</td><td rowspan=1 colspan=1>65.42%</td><td rowspan=1 colspan=1>87.71%</td></tr><tr><td rowspan=1 colspan=1>1-0</td><td rowspan=1 colspan=1>90.94%</td><td rowspan=1 colspan=1>90.63%</td><td rowspan=1 colspan=1>89.38%</td></tr><tr><td rowspan=1 colspan=1>1-2</td><td rowspan=1 colspan=1>97.81%</td><td rowspan=1 colspan=1>98.02%</td><td rowspan=1 colspan=1>97.19%</td></tr><tr><td rowspan=1 colspan=1>2-0</td><td rowspan=1 colspan=1>88.54%</td><td rowspan=1 colspan=1>88.33%</td><td rowspan=1 colspan=1>79.17%</td></tr><tr><td rowspan=1 colspan=1>2-1</td><td rowspan=1 colspan=1>98.33%</td><td rowspan=1 colspan=1>97.71%</td><td rowspan=1 colspan=1>95.10%</td></tr><tr><td rowspan=1 colspan=1>AverageValue</td><td rowspan=1 colspan=1>93.66%</td><td rowspan=1 colspan=1>89.53%</td><td rowspan=1 colspan=1>90.70%</td></tr></table>

# V. CONCLUSION

Aiming at the problem of poor diagnosis effect of traditional machine learning and deep learning fault diagnosis methods in variable working condition scenarios, this paper proposes a deep transfer fault diagnosis method based on joint distribution alignment. Through experiments on two variable working condition bearing datasets, it is proved that the deep transfer fault diagnosis method based on joint distribution alignment, that is, aligning the marginal distribution and conditional distribution in different domains at the same time can mine more fine-grained information of each category while aligning the samples globally, which can further improve the accuracy of fault diagnosis compared with single distribution alignment.

# REFERENCES

[1] YU Yang, MA Jun, WANG Xiaodong, et al. Intelligent fault diagnosis of rolling bearings based on GST and improved CNN[J]. Journal of Railway Science and Engineering, 2022, 19(07): 2050-2060.

[2] GU H, LIU W Y, ZHANG Y, et al. A novel fault diagnosis method of wind turbine bearings based on compressed sensing and AlexNet[J]. Measurement Science and Technology, 2022, 33(11): 115011.   
[3] Gao Xuexue, Li Hu, Han Huayun, et al. Fault diagnosis of rolling bearing based on domain adaption residual shrinkage network[J]. Modular Machine Tool and Automatic Manufacturing Technique, 2023, 65(05): $1 6 4 - 1 6 8 + 1 7 3$ .   
[4] WEN Long, GAO Liang, LI Xinyu. A new deep transfer learning based on sparse auto-encoder for fault diagnosis[J]. IEEE Transactions on Systems Man Cybernetics-Systems, 2019, 49(1): 136-144.   
[5] An Z, Li S, Wang J, et al. Generalization of deep neural network for bearing fault diagnosis under different working conditions using multiple kernel method[J]. Neurocomputing, 2019, 352(8): 42-53.   
[6] Zhao M, Zhong S, Fu X, et al. Deep residual shrinkage networks for fault diagnosis[J]. IEEE Transactions on Industrial Informatics, 2020, 16(7): 4681-4690.   
[7] Borgwardt, K.M., et al. Integrating structured biological data by Kernel Maximum Mean Discrepancy[J]. Bioinformatics, 2006, 22(14): e49-e57.   
[8] Zhu, Y., et al. Deep subdomain adaptation network for image classification[J]. IEEE Transactions on Neural Networks and Learning Systems, 2021, 32(4): 1713-1722.   
[9] Tong Z, Li W, Zhang B, Zhang M. Bearing Fault Diagnosis Based on Domain Adaptation Using Transferable Features under Different Working Conditions[J]. Shock and Vibration, 2018, 2018(6): 6714520.   
[10] Zhang Z, Chen H, Li S, An Z. Unsupervised domain adaptation via enhanced transfer joint matching for bearing fault diagnosis[J]. Measurement, 2020, 165(12): 108071.   
[11] Li X, Zhang W, Ding Q, et al. Multi-layer domain adaptation method for rolling bearing fault diagnosis[J]. Signal Processing, 2019, 157(4): 180- 197.   
[12] Xue-yang Z, Lang H, Xiao-kang W, et al. Transfer fault diagnosis based on local maximum mean difference and K-means[J]. Computers & Industrial Engineering, 2022, 172(10): 108568.
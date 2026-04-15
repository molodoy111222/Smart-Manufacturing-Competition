# A Fault Diagnosis Method for Wind Turbines of New Wind Farm Based on Joint Matching Adaptive Network

Guangyao Zhang   
School ofMechanical   
Engineering   
Shanghai Jiao Tong University   
Shanghai, China   
zhanggy23@sjtu.edu.cn   
Yanting Li (\*)   
School of Mechanical   
Engineering   
Shanghai Jiao Tong University   
Shanghai, China   
ytli@sjtu.edu.cn

Abstract-Traditional machine learning or deep learning methods rely on large amounts of data for model training.For new wind farms,they often face the challenge of lack of sufficient labeled data.In addition,due to the different data distribution between different wind farms,it is impossible to directly use the wind turbine data of other existing wind farms for construction of fault diagnosis model for wind turbines in new wind farms.Many wind turbine fault diagnosis methods based on machine learning and deep learning are no longer applicable.Therefore,in view of the lack of labeled data in new wind farms,this paper proposed a new domain adaptive method: joint matching adaptive network (JMAN).This method is improved based on the existing joint adaptive network.The experimental results show that the proposed JMAN has higher diagnostic accuracy than common transfer learning methods.

Keywords-domain adaptation,wind turbine, fault diagnosis, transfer learning,SCADA

# I. INTRODUCTION

In order to cope with the climate crisis,many countries or regions have begun to implement net-zero plans in earnest. As a kind of clean energy, wind energy plays a key role on the road to net zero.According to the Global Wind Energy Report 2021 issued by the Global Wind Energy Council,202O has witnessed global wind power installations exceeding 9oGW,an increase of $53 \%$ compared to 2019 [1]. As the core equipment of wind power,wind turbines have a bad working environment and cause frequent failures [2]. As the load of wind turbines increases, the maintenance costs and downtime losses caused by failures increase rapidly. Therefore,the research on fault diagnosis of wind turbines based on status data can realize remote fault location and type identification, which has great practical value.

In recent years,with the development of the field of artificial intelligence,the introduction of artificial intelligence algorithms into wind turbine fault diagnosis research has become one of the popular research directions in academia and industry. As a typical artificial intelligence algorithm,deep learning has an excellent ability to extract deep features. Common deep learning models,such as convolutional neural networks (CNN) [3,4], deep autoencoders (DAE) [5,6],recurrent neural networks (RNN) [7],deep belief networks (DBN) [8] etc.,have been applied to wind turbine fault diagnosis research and achieved good results. The challenge of wind turbine fault diagnosis research is that the existing deep learning-based fault diagnosis methods for wind turbines all rely on a large amount of data to train the model. However, compared to old wind farms, the total working time of the wind turbines in the new wind farm is shorter, which leads to a smaller amount of data collected, and because most of the installed wind turbines are new ones, they are less prone to failure,which makes the collection of fault data less and the fault types are incomplete.New wind farms often have fewer wind turbine data, rare fault data,and incomplete fault types.This brings difficulties to the deep learning-based fault diagnosis of wind turbines in the new wind farm.

The essence of solving the problem of fault diagnosis of wind turbines in new wind farms is to solve the problem of small samples. The domain adaptive method is a transfer learning method that can better solve the problem of small samples.It constructs invariant feature spaces of different domains, so that the data of these domains with different distributions in the regular space can have the same distribution in the feature space. Domain adaptive methods are also widely used in fault diagnosis. Guo et al.[9] proposed a new intelligent diagnosis method called deep convolutional transfer learning network (DCTLN). The method relies on the convolutional neural network to automatically learn features and recognize the health of the machine.At the same time, the domain adaptive module in the method helps the convolutional neural network learn domain invariant features by minimizing the distance of the domain distribution. Wen et al. [10] proposed a deep transfer learning (DTL） method based on domain adaptation and sparse autoencoder. Experiments show that compared to other common machine learning and deep learning methods, this method has better diagnostic accuracy on the Case Western Reserve University data set.Li et al.[11] combined ensemble learning and domain adaptive methods to propose a new method with higher diagnostic accuracy for unlabeled data of rotating bearings. Although these methods have good performance in fault diagnosis, there are still shortcomings: First, these methods are often for fault diagnosis of high-frequency vibration signals, and cannot handle medium and low frequency data or have poor fault diagnosis for medium and low frequency data; Second, in the face of extremely small amounts of data, the accuracy of fault diagnosis needs to be improved.

Considering that the status data of wind turbines are mostly collected by the supervisory control and data acquisition (SCADA) systems,and SCADA data are usually lowdimensional data.Moreover, the total amount of data in the new wind farm is small,and the failure data is even rarer.We propose a joint matching adaptive network (JMAN).By constructing a joint fault diagnosis model of the new wind farm and other wind farms,this method can solve the problem of insufficient fault diagnosis data for the new wind farm to a certain extent.

The rest of the paper is organized as follows.In Section II, related work on domain adaptive methods is discussed.In Section III, the overall structural framework and key modules of the proposed method are introduced. In Section IV, the proposed method is validated by 3 real wind turbine datasets,and the results and analysis are discussed.Finally,the summary of the article is in Section V.

# II.RELATED WORKS

# A. Maximum Mean Discrepancy

As mentioned earlier, the domain adaptive method transfers the information from the source domain to the target domain by constructing an invariant feature space.The invariant feature space can usually be realized by adaptively minimizing the distance of the feature distribution of the two domains.Domain adaptation generally includes three types of distributed adaptation: marginal distribution adaptation (MDA）[12], conditional distribution adaptation (CDA）[13] and joint distribution adaptation (JDA) [14]. These three distribution adaptations respectively express the difference of two domain through distanceofmarginal distribution, distanceof conditional distribution and distance of joint distribution of two domain. Joint distribution means that both marginal distribution and conditional distribution are considered at the same time.

The key of the distributed adaptation is to obtain the distributed distances between different domains.Maximum mean discrepancy (MMD)[15] is one of the most common standard metric used to measure the distribution distance between different domains.

# B.Deep Domain Adaptive Mrthod

The deep domain adaptive (DDA） method that combines distributed adaptation and deep learning model not only has the advantage of the excellent automatic learning ability of deep learning,but also can better obtain the invariant feature space. In 2014, Ghifary et al.[16] combined distributed adaptation and deep learning models for the first time,and proposed a domainadaptive neural network model. However, the model relies on a shallow neural network to extract features, so the effect is not ideal for complex data. Some later researchers followed this idea and proposed many better DDA methods.Tzeng et al.[17] proposed a DDA model called deep domain confusion (DDC).

DDC is based on trained AlexNet [18] model and inserts an MMD-based adaptive layer in the following fully connected layer,which has a good effect on domain adaptation of the ImageNet dataset. Long et al. [19] introduced the idea of JDA into deep domain adaptation,and proposed a method called joint adaptive network (JAN),which uses a new distributed distance metric: joint maximum mean discrepancy (JMMD).After experimental verification,JAN can reduce the problem of negative transfer to a certain extent, and has a beter classification effect. Moreover, the proposed new distribution distance metric JMMD can effectively represent the distribution difference between different domains.

# III.METHODOLOGY

In order to solve the problem of the small amount of wind turbine data in the new wind farm, we were inspired by JAN and proposed the JMAN model. Among them, the JMAN model includes three main modules: data matching, CNN-based feature extraction, and JMMD-based loss function.The model structure framework of JMAN is shown in the Fig.1.Considering that the convolutional neural network is a common deep learning method,it will not be specifically introduced here. The following describes the data matching, the JMMD-based loss function and the MMD solution process.

# A. Data Matching

The object of the method proposed in this paper is the new wind farm. Therefore, the new wind farm data set is used as the sourcedomanLet target domain,and the old wind farm data set is used as the $D _ { S } = \{ x _ { i } ^ { S } , y _ { i } ^ { S } \} _ { i = 1 } ^ { n _ { S } } = \{ X _ { S } , Y _ { S } \} , \ i =$ $1 , 2 , \dots , n _ { s }$ $D _ { T } =$ $\left\{ x _ { j } ^ { T } , y _ { j } ^ { T } \right\} _ { j = 1 } ^ { n _ { T } } = \{ X _ { T } , Y _ { T } \} , j = 1 , 2 , \ldots , n _ { T } ,$ the target domain, specifically the target training dataset, where both $x _ { i } ^ { S }$ and $x _ { j } ^ { T }$ are the data in form of one-dimensional vectors, both $y _ { i } ^ { S }$ and $y _ { j } ^ { T }$ are the labels of the data,and some data of $D _ { T }$ have no labels. So it is necessary to make preliminary predictions on unlabeled data, which will get pseudo-labels.The te da abesss $D _ { T } ^ { \prime } =$ $\bigl \{ x _ { j } ^ { \bar { T } } , \hat { y } _ { j } ^ { T } \bigr \} _ { j = 1 } ^ { n _ { T } } = \{ X _ { T } , Y _ { T } ^ { \prime } \} , j = 1 , 2 , \ldots , \bar { n } _ { T } .$

The data from the source domain and the target domain are matched according to the same label to obtain a matching data set $D _ { M }$ ,and then the matched data is input into the model, which can accelerate the convergence of the model and improve the classification effect of the model. The matching data set $D _ { M }$ and its element acquisition rules are represented as follows:

$$
D _ { M } = \{ x _ { i } ^ { M S } , x _ { i } ^ { M T } , y _ { i } ^ { M } \} _ { i = 1 } ^ { n _ { M } } = \{ X _ { M S } , X _ { M T } , Y _ { M } \}
$$

$$
\begin{array} { r } { i f y _ { i } ^ { S } = \hat { y } _ { j } ^ { T } , t h e n \left\{ { x _ { i } ^ { M S } = x _ { i } ^ { S } } \right. } \\ { y _ { i } ^ { M T } = x _ { j } ^ { T } , } \end{array}
$$

$$
a n d \forall a , b \in \{ 1 , 2 , \cdots , n _ { M } \} , i f a \neq b , t h e n \left\{ x _ { a } ^ { M S } \neq x _ { b } ^ { M S } \right.
$$

where $y _ { i } ^ { S } , x _ { i } ^ { S } \in D _ { s } = \{ x _ { i } ^ { S } , y _ { i } ^ { S } \} _ { i = 1 } ^ { n _ { S } } = \{ X _ { S } , Y _ { S } \}$ and 9T,xT $\in { D _ { T } } ^ { \prime } = \bigl \{ x _ { j } ^ { T } , \hat { y } _ { j } ^ { T } \bigr \} _ { j = 1 } ^ { n _ { T } } = \bigl \{ X _ { T } , \hat { Y } _ { T } \bigr \} .$

![](images/700e36b1c37f1a285ceccdec6debdc66cb6c8fe9230cb68f77deb558f455d90c.jpg)  
Fig.1．The proposed joint matching adaptive network overall structure

# B. Jointc Maximum Mean Discrepancy

The proposed JMAN method uses JMMD to measure the distribution distance between source domain and target domain. JMMD includes the marginal distribution distance and conditional distribution distance,which are defined as follows:

$$
\begin{array} { l } { { J ( D _ { M } ) = \| p ( X _ { M S } ) - q ( X _ { M T } ) \| } } \\ { { \ \qquad + \| p ( X _ { M S } | Y _ { M } ) - q ( X _ { M T } | Y _ { M } ) \| } } \\ { { \ \qquad = M M D ^ { 2 } [ X _ { M S } , X _ { M T } ] } } \\ { { \ \qquad + \sum _ { c = 1 } ^ { C } M M D ^ { 2 } \bigl [ X _ { M S } ^ { ( c ) } , X _ { M T } ^ { ( c ) } \bigr ] } } \end{array}
$$

Where source data $X _ { M S }$ and target data $X _ { M T }$ follow distribution $p$ and $q$ respectively. It is noted that $p ( X _ { M S } ) \neq$ $q ( X _ { M T } )$ ,which means source domain and target domain have different marginal distributions. $\| p ( X _ { M S } ) - \mathbf { \bar { q } } ( X _ { M T } ) \|$ is the marginal probability distribution distance between source domain and target domain, and $\| p ( X _ { M S } | Y _ { M } ) - q ( X _ { M T } | Y _ { M } ) \|$ is the distance of conditional probability distribution between source domain and target domain.For the convenience of subsequent calculations,the square of the MMD is often used as the distance between the two distribution spaces. $C$ indicates the number of states, $X _ { M S } ^ { ( c ) }$ and $X _ { M T } ^ { ( c ) }$ respectively represent the data labeled $c$ of two domains.

The ultimate goal of the model is to have a better classification ability for the data of target domain. It is not enough to minimize the distribution distance between the two domian.It is also necessary to train the model's ability to classify the source domain. The proposed method uses a final loss function that takes both into account:

where $L$ isthe total loss function of the network, $l _ { c } ( X _ { M S } , Y _ { M } )$ is the conventional classification loss on the source domain data,and here the classification loss chooses cross-entropy loss; the JMMD $J ( D _ { M } )$ is also the adaptive loss of the network; $\gamma$ is the balance factor that balances the weights of the two parts of the loss function.

# C. MMD solution process

$$
L = l _ { c } ( X _ { M S } , Y _ { M } ) + \gamma J ( D _ { M } )
$$

JMMD is a distribution metric based on MMD.The premise of solving JMMD is to solve MMD.The key to solving MMD is to find a mapping function $\varnothing$ that maximizes the difference between the mean values of the mappings in the two domains of the mapping space. According to Borgwardt's interpretation of MMD [20] and the previous data match, the definition of MMD in this paper is given as follows:

$$
\begin{array} { r } { M M D [ X _ { M S } , X _ { M T } ] = \left. \frac { 1 } { n _ { M } } \sum _ { i = 1 } ^ { n _ { M } } \emptyset ( x _ { i } ^ { M S } ) - \frac { 1 } { n _ { M } } \sum _ { j = 1 } ^ { n _ { M } } \emptyset \big ( x _ { j } ^ { M T } \big ) \right. _ { B } } \end{array}
$$

where $\varnothing$ is a nonlinear mapping function in a reproducing Kernel Hilbert space $H \left( \mathrm { R K H S } \right)$ .When the value of MMD approaches zero,it means that the distributions of the two domains are the same, that is, the features of the two domains are in the invariant feature space.

# IV.CASE STUDY

# A. Data Description and Data Preprocessing

The operation status data of wind turbine is usually collected by the supervisory control and data acquisition (SCADA) system. SCADA data in wind turbine are time-series data that record a large amount of wind turbine operation information, such as wind energy output and sub-potential stress etc.And there are also environmental data in SCADA data, such as ambient temperature and wind speed etc.

The SCADA data used in this paper originates from 19 wind turbines with 2.0MW output power in 3 wind farms.The 3 wind farms are located in Jiangsu, Tianjin,and Hubei, China.And the overview of the three wind farms is shown in the TABLEI.For convenience, the datasets from these 3 wind farms are called dataset A, dataset B and dataset C respectively. This paper selects three fault states (hydraulic fault, converter fault and electric generator fault) and normal states in the wind turbine state data collected from three wind farms to verify the proposed model.The amount of data in different states from the 3 datasets are shown in TABLE II.What needs to be emphasized here is that the total amount of data collected by the wind farm is very large, most of which are normal operating state data. According to the needs of the experiment, the amount of normal operating data is only a small part of the collected data, but the three types of fault data are all the data collected by the wind farm.

TABLE I OVERVIEW OF3 WINDFARMS   

<table><tr><td rowspan=1 colspan=1>Wind farms</td><td rowspan=1 colspan=1>Wind turbines</td><td rowspan=1 colspan=1>Acquisition time</td><td rowspan=1 colspan=1>Data size</td></tr><tr><td rowspan=1 colspan=1>Jiangsu</td><td rowspan=1 colspan=1>#4#6#10#12#15#23#24#26</td><td rowspan=1 colspan=1>2019/1/1 -2019/11/25</td><td rowspan=1 colspan=1>334869</td></tr><tr><td rowspan=1 colspan=1>Tianjin</td><td rowspan=1 colspan=1>#1#3#7#13#14#16#19</td><td rowspan=1 colspan=1>2019/1/1 - 2019/12/30</td><td rowspan=1 colspan=1>349003</td></tr><tr><td rowspan=1 colspan=1>Hubei</td><td rowspan=1 colspan=1>#2#6#15#19</td><td rowspan=1 colspan=1>2019/1/1-2019/11/20</td><td rowspan=1 colspan=1>167766</td></tr></table>

TABLE II. THE AMOUNTOFDATA OF3DATA SETSINTHE4STATES  

<table><tr><td rowspan=1 colspan=1>States</td><td rowspan=1 colspan=1>Dataset A</td><td rowspan=1 colspan=1>Dataset B</td><td rowspan=1 colspan=1>Dataset C</td></tr><tr><td rowspan=1 colspan=1>Normal</td><td rowspan=1 colspan=1>963</td><td rowspan=1 colspan=1>649</td><td rowspan=1 colspan=1>646</td></tr><tr><td rowspan=1 colspan=1>Hydraulic fault</td><td rowspan=1 colspan=1>158 (0.047%)</td><td rowspan=1 colspan=1>160 (0.046%)</td><td rowspan=1 colspan=1>34 (0.020%)</td></tr><tr><td rowspan=1 colspan=1>Converter fault</td><td rowspan=1 colspan=1>110 (0.033%)</td><td rowspan=1 colspan=1>324 (0.093%)</td><td rowspan=1 colspan=1>53 (0.031%)</td></tr><tr><td rowspan=1 colspan=1>Ele-gen fault</td><td rowspan=1 colspan=1>60 (0.018%)</td><td rowspan=1 colspan=1>59 (0.017%)</td><td rowspan=1 colspan=1>172 (0.103%)</td></tr><tr><td rowspan=1 colspan=1>Al</td><td rowspan=1 colspan=1>1291</td><td rowspan=1 colspan=1>1192</td><td rowspan=1 colspan=1>905</td></tr></table>

In order to deal with the unbalanced data, the data of the 4 states need be balanced, we adopted the synthetic minority oversampling technique (SMOTE) method to balance the data. Meanwhile, in order to reduce the influence between different variables,each variable is standardized by O-1 normalization. The normalization formula is as follows:

$$
\begin{array} { r } { X _ { n o r m } = \frac { X - X _ { m i n } } { X _ { m a x } - X _ { m i n } } } \end{array}
$$

where $X$ represent a group data, $X _ { m a x }$ is the maximum values in data $X$ and $X _ { m i n }$ is the and minimum values in data $X$ ，and $X _ { n o r m }$ represents the standardized value of this group of data.

# B. Evaluations and Model Setup

Confusion matrix is an evaluation index that can intuitively indicate the effect of classification model. And the other common evaluation indicators of classification models, such as accuracy,precision, recall, F1-score,can be calculated by the confusion matrix.TABLE III shows the confusion matrix of the two-class problem for a certain state (normal state or a certain type of fault).

TABLE III. CONFUSION MATRIX OF THE TWO-CLASS PROBLEM   

<table><tr><td rowspan=2 colspan=2>Confusion matrix</td><td rowspan=1 colspan=2>Predicted class</td></tr><tr><td rowspan=1 colspan=1>Positive</td><td rowspan=1 colspan=1>Negative</td></tr><tr><td rowspan=2 colspan=1>True class</td><td rowspan=1 colspan=1>Positive</td><td rowspan=1 colspan=1>True Positive (TP)</td><td rowspan=1 colspan=1>False Negative (FN)</td></tr><tr><td rowspan=1 colspan=1>Negative</td><td rowspan=1 colspan=1>False Positive (FP)</td><td rowspan=1 colspan=1>True Negative (TN)</td></tr></table>

Accuracy is the percentage of the sample that is predicted correctly.Precision is the percentage of the predicted samples which are correctly predicted. Recall is the percentage of actual samples are correctly predicted.Fl-score is the harmonic average ofPrecision and Recall. It also takes into account both the precision and recall of the classification model. The definitions of these evaluation indicators are as follows:

$$
\begin{array} { r } { A c c u r a c y = \frac { T P + T N } { T P + T N + F P + F N } } \end{array}
$$

$$
\begin{array} { r } { P r e c i s i o n = \frac { T P } { T P + F P } } \end{array}
$$

$$
\begin{array} { r } { R e c a l l = \frac { T P } { T P + F N } } \end{array}
$$

$$
\begin{array} { r } { \frac { 2 } { F _ { 1 } - s c o r e } = \frac { 1 } { P r e c i s i o n } + \frac { 1 } { R e c a l l } } \end{array}
$$

$$
\begin{array} { r } { F _ { 1 } - s c o r e = \frac { 2 * T P } { 2 * T P + F P + F N } } \end{array}
$$

The proposed JMAN model has been verified by many experiments,and the optimal structure obtained is shown in TABLE IV.In order to test the fault diagnosis effect of JMAN, common domain adaptive models JAN, DDC,and DaNN are selected as comparison methods.

TABLE IV. STRUCTUREPARAMETERS OFJMAN   

<table><tr><td rowspan=1 colspan=1>Parameters</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>Conv2D</td><td rowspan=1 colspan=1>1-32；kernel=2x2；padding=0</td></tr><tr><td rowspan=1 colspan=1>Conv2D</td><td rowspan=1 colspan=1>32-128；kernel=3x3；padding=1</td></tr><tr><td rowspan=1 colspan=1>MaxPool2D</td><td rowspan=1 colspan=1>kernel=2；stride=2</td></tr><tr><td rowspan=1 colspan=1>Conv2D</td><td rowspan=1 colspan=1>128-256；kernel=3x3；padding=1</td></tr><tr><td rowspan=1 colspan=1>MaxPool2D</td><td rowspan=1 colspan=1>kernel=2；stride=2</td></tr><tr><td rowspan=1 colspan=1>FC layer</td><td rowspan=1 colspan=1>256*3*2-64；ReLU；Dropout=0.2</td></tr><tr><td rowspan=1 colspan=1>FC layer</td><td rowspan=1 colspan=1>64-16；ReLU；Dropout=0.2</td></tr><tr><td rowspan=1 colspan=1>Y</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>Classifier layer</td><td rowspan=1 colspan=1>16-4</td></tr></table>

![](images/f325ec123dca93b54c9d7ee4e9f6c77e353e9cceb3323d8ee79cecce8b36c59d.jpg)  
Fig.2．The t-SNE visualization of raw data and features extracted by JMAN

TABLE V. THE DETAILED DIAGNOSISRESULT OF THE PROPOSED METHOD   

<table><tr><td rowspan=1 colspan=1>Transfer direction</td><td rowspan=1 colspan=1>Accuracy</td><td rowspan=1 colspan=1>F1-score(normal)</td><td rowspan=1 colspan=1>F1-score(hydraulic)</td><td rowspan=1 colspan=1>F1-score(converter)</td><td rowspan=1 colspan=1>F1-score(Ele-gen)</td></tr><tr><td rowspan=1 colspan=1>A→B</td><td rowspan=1 colspan=1>0.984</td><td rowspan=1 colspan=1>0.975</td><td rowspan=1 colspan=1>0.998</td><td rowspan=1 colspan=1>0.969</td><td rowspan=1 colspan=1>0.993</td></tr><tr><td rowspan=1 colspan=1>A→C</td><td rowspan=1 colspan=1>0.781</td><td rowspan=1 colspan=1>0.722</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>0.836</td><td rowspan=1 colspan=1>0.578</td></tr><tr><td rowspan=1 colspan=1>B→A</td><td rowspan=1 colspan=1>0.746</td><td rowspan=1 colspan=1>0.622</td><td rowspan=1 colspan=1>0.964</td><td rowspan=1 colspan=1>0.651</td><td rowspan=1 colspan=1>0.765</td></tr><tr><td rowspan=1 colspan=1>B→C</td><td rowspan=1 colspan=1>0.882</td><td rowspan=1 colspan=1>0.987</td><td rowspan=1 colspan=1>0.973</td><td rowspan=1 colspan=1>0.78</td><td rowspan=1 colspan=1>0.787</td></tr><tr><td rowspan=1 colspan=1>C→A</td><td rowspan=1 colspan=1>0.854</td><td rowspan=1 colspan=1>0.968</td><td rowspan=1 colspan=1>0.985</td><td rowspan=1 colspan=1>0.711</td><td rowspan=1 colspan=1>0.746</td></tr><tr><td rowspan=1 colspan=1>C→B</td><td rowspan=1 colspan=1>0.968</td><td rowspan=1 colspan=1>0.99</td><td rowspan=1 colspan=1>0.995</td><td rowspan=1 colspan=1>0.947</td><td rowspan=1 colspan=1>0.938</td></tr></table>

# C. Results and Analysis

In order to clearly show the effect of JMAN, taking the mutual transferring process of dataset A and dataset B as an example, the t-SNE visualization of the features extracted by JMAN and the raw data is shown in the Fig.2. It can be clearly found that the source domain and target domain obtained by JMAN extraction have similar feature distributions,which shows that JMAN can effectively construct an invariant feature space.More specifically,Fig.2(a) and Fig.2(c) respectively represent the raw data t-SNE visualization of the mutual migration process of Data Set A and Data Set B.It can be clearly found that the distinction between different states of the same data set is not obvious,and the original data distribution of the two data sets is quite different.As shown in Fig.2 (b) and Fig. 2 (d),after JMAN learning,not only the boundary of the different state features of the same data set is obvious,but the features of the same state of the two data sets are highly overlapped.

The detailed results of JMAN's experiment on the mutual transfer of the three data sets are shown in the TABLE IV.For hydraulic fault, JMAN has excellent detection results in six experiments,and theirF1 scores are all over O.96.For the normal state, the JMAN detection effect is better, except that the data set A is transferred to the data set C and the data set B is transferred to the data set A experiment F1-score is not good, the other four experiments all exceed O.96.For converter fault and generator fault, JMAN's F1-score is higher in the experiment with only data set B as the target domain,and the F1 scores of the other five experiments are lower.

TABLEVI. DIAGNOSTIC ACCURACY OF JMANAND COMPARISON METHOD   

<table><tr><td rowspan=2 colspan=1>TransferDirection</td><td rowspan=1 colspan=4>Methods</td></tr><tr><td rowspan=1 colspan=1>JMAN</td><td rowspan=1 colspan=1>JAN</td><td rowspan=1 colspan=1>DDC</td><td rowspan=1 colspan=1>DaNN</td></tr><tr><td rowspan=1 colspan=1>A→B</td><td rowspan=1 colspan=1>0.984</td><td rowspan=1 colspan=1>0.615</td><td rowspan=1 colspan=1>0.435</td><td rowspan=1 colspan=1>0.600</td></tr><tr><td rowspan=1 colspan=1>A→C</td><td rowspan=1 colspan=1>0.781</td><td rowspan=1 colspan=1>0.574</td><td rowspan=1 colspan=1>0.532</td><td rowspan=1 colspan=1>0.670</td></tr><tr><td rowspan=1 colspan=1>B→A</td><td rowspan=1 colspan=1>0.746</td><td rowspan=1 colspan=1>0.571</td><td rowspan=1 colspan=1>0.376</td><td rowspan=1 colspan=1>0.530</td></tr><tr><td rowspan=1 colspan=1>B→C</td><td rowspan=1 colspan=1>0.882</td><td rowspan=1 colspan=1>0.605</td><td rowspan=1 colspan=1>0.581</td><td rowspan=1 colspan=1>0.699</td></tr><tr><td rowspan=1 colspan=1>C→A</td><td rowspan=1 colspan=1>0.854</td><td rowspan=1 colspan=1>0.583</td><td rowspan=1 colspan=1>0.341</td><td rowspan=1 colspan=1>0.469</td></tr><tr><td rowspan=1 colspan=1>C→B</td><td rowspan=1 colspan=1>0.968</td><td rowspan=1 colspan=1>0.643</td><td rowspan=1 colspan=1>0.550</td><td rowspan=1 colspan=1>0.754</td></tr><tr><td rowspan=1 colspan=1>Average</td><td rowspan=1 colspan=1>0.869</td><td rowspan=1 colspan=1>0.599</td><td rowspan=1 colspan=1>0.469</td><td rowspan=1 colspan=1>0.620</td></tr></table>

The experimental results of the proposed JMAN and the comparison methods are shown in TABLE VI and Fig.3. Obviously, the JMAN has the best diagnostic accuracy during the mutual transferring of the three data sets.Among the other three comparison methods, the diagnostic effect of JAN is not excellent,and it is close to DaNN,which is around 0.6.DDC has the worst diagnostic effect. For the transferring process of the three data sets, the diagnostic accuracy is between O.34-0.58.

![](images/6e56004ca4abddc02557856f97cb7787eb9986cdb888374d432d1af3f600c88d.jpg)  
Fig. 3．Diagnosis accuracy histogram of JMAN and comparison method

# V.CONCLUSION

This paper takes into account the problem of insufficient labeled data for wind turbines in new wind farms,and proposes a new domain adaptive method. This method can transfer information from other wind farms with different data distributions to the target new wind farm, this method can better construct the invariant feature space of the target new wind farm and other wind farms,which also means that this method can solve the problem of poor fault diagnosis accuracy caused by the lack of labeled data to a certain extent.

# ACKNOWLEDGMENT

This work was supported by the National Natural Science Foundation of China under Grant 72072114.

# REFERENCES

[1] G.W.E.Council,Global Wind Report2018.No.1,Global WindEergy Council, 2019.   
[2] Y.Ding,Data Science for Wind Energy.No.1,CRC Press,2019.   
[3] J.Fu,J. C.Chu,P.Guo,and Z.Y. Chen,“Condition monitoring of wind turbine gearbox bearing based on deep learning model,”IEEE Access, vol. 7,no.99,pp.57078-57087,2019.   
[4] L.Wen, X. Li,L. Gao,and Y. Zhang,“A new convolutional neural network-based data-driven fault diagnosis method,” IEEE Transactions on Industrial Electronics,vol. 65,no.99,pp.5990-5998,2018.   
[5] C.Lu, Z.-Y.Wang,W.L.Qin,and J.Ma,“Fault diagnosis of rotary machinery components using a stacked denoising autoencoder-based health state identification,”Signal Processing,vol. 130,pp.377- 388, 2017.   
[6] X.Fu,H. Chen, G. Zhang,and T. Tao,“A new point anomaly detection method about aero engine based on deep learning,”In 2O18 Internatinal ConferenceonSensing,Diagnostics,Prognostics,and Control (C), pp. 176-181,2018.   
[7] H.Liu,J. Zhou, Y. Zheng,W. Jiang,and Y. Zhang,‘Fault diagnosis of rolling bearings with recurrent neural network-based autoencoders,” Isa Transactions,vol.77,pp.167-178,2018.   
[8] P.Tamilselvan and P.Wang,“Failure diagnosis using deep belieflearning based health state clasification,”Reliability Engineering & System Safety,vol.115,pp.124-135,2013.   
[9] L.Guo,et al."Deep Convolutional Transfer Learning Network:A New Method for Intelligent Fault Diagnosis of Machines With Unlabeled Data."IEEE Transactions on Industrial Electronics 66.9(2019):7316- 7325.   
[10] L.Wen,L. Gao,and X.Li,“A new deep transfer learning based on sparse auto-encoder for fault diagnosis,” IEEE Transactions on Systems,Man, and Cybernetics: Systems,vol.49,no.1,pp.136-144,2019.   
[11] X.Li, H. Jiang,R.Wang,and M. Niu,‘Rolling bearing fault diagnosis using optimal ensemble deep transfer network,”Knowledge-Based Systems,vol.213,p.106695,2020.   
[12] P. S.J, T. I. W, K. J. T, and Y. Q,“Domain adaptation via transfer componentanalysis,”IEEE Transactions on Neural Networks,vol.22,no. 2,pp.199-210,2011.   
[13]K.Saito,Y.Ushiku,and T.Harada,“Asymmetric tri-training for unsupervised domain adaptation,”in International Conferenceon Machine Learning,pp.2988-2997,PMLR,2017.   
[14]M.Long,J.Wang,G.Ding,J. Sun,and P.S.Yu,“Transfer feature learning with joint distribution adaptation,”in 2013 IEEE International Conference on Computer Vision,pp.2200-2207,2014.   
[15]K.M. Borgwardt,A. Gretton,M.J.Rasch,H.-P.Kriegel,B.Scholkopf, and A.J.Smola,“Integratingstructured biological_data by kemel maximum meandiscrepancy,"ioinformatics (Oxford,England),ol.22, no.14,pp.49-57,2006.   
[16] M.Ghifary,W.B. Kleijn,and M. Zhang,“Domain adaptive neural networks for object recognition,”in Pacific Rim International Conference on Artificial Intelligence,pp.898-904,Springer,2014.   
[17]E.Tzeng,J.Hoffman,N.Zhang,K.Saenko,and T.Darrell,“Deep domain confusion: Maximizing for domain invariance,”arXiv preprint arXiv:1412.3474,2014.   
[18] A. Krizhevsky,I. Sutskever,and G.E. Hinton,“Imagenet classification withdeepconvolutionalneural networks,”Advancesin Neural Information Processing Systems 25,pp.1097-1105,2012.   
[19] M.Long and J.Wang,‘Learning transferable features with deep adaptation networks,”Proceedings of the 32nd International Conference on Machine Learning,PMLR,pp.37:97-105,2015.   
[20] K.M.Borgwardt,A. Greton, M.J.Rasch,H.-P.Kriegel,B.Scholkopf, and A.J. Smola,“Integrating structured biological_data by kernel maximum mean discrepancy,”Bioinformatics (Oxford,England),vol.22, no.14,pp.49-57,2006.
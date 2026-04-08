# A fault diagnosis method based on data feature reconstruction and deep transfer learning

Zongyao Wang1 , Wei Shangguan1,2,3,\*, Cong Peng1 , Baigen Cai1,2,3 1 School of Electronic and Information Engineering, Beijing Jiaotong University, Beijing, China 2 State Key Laboratory of Rail Traffic Control, Beijing, China 3 Beijing Engineering Research Center of EMC and GNSS Technology for Rail Transportation, Beijing, China 20120258@bjtu.edu.cn, wshg@bjtu.edu.cn, 19111064@bjtu.edu.cn, bgcai@bjtu.edu.cn \*Corresponding author: wshg@bjtu.edu.cn

Abstract—The ability to quickly and accurately diagnose the fault type of equipment is the key to ensure its safe and efficient operation. In this paper, a fault diagnosis method based on data feature reconstruction and deep transfer learning is proposed, and the feasibility of the proposed method is verified by using bearings as the experimental object. Firstly, the original bearing vibration signal is converted into a two-dimensional scalogram using wavelet transform; secondly, GoogLeNet is pre-trained using Image Net Data, the network structure is fine-tuned using transfer learning, and the two-dimensional scalogram is used as the input of the deep neural network; finally, the model was validated and analyzed several times with the MFPT bearing fault data set, and the average diagnostic accuracy of the proposed method reached $9 9 . 4 \%$ , which verified its feasibility and superiority and provided a theoretical basis for guiding bearing maintenance decisions.

Keywords—Fault Diagnosis, Wavelet Transform, Transfer Learning, GoogLeNet, Bearings

# I. INTRODUCTION

With the increasing equipment complexity and large scale of modern control systems, abnormality detection and fault diagnosis of key equipment has been a key research issue in academia research. If the fault category of the equipment can be detected in time, it will effectively avoid the occurrence of abnormal events and thus prevent the occurrence of safety accidents. Therefore, there is an urgent requirement for fast and accurate fault diagnosis in different areas.

In recent years, many researchers have devoted themselves to the research of fault diagnosis and have achieved notable achievements. Wu et al. [1] proposed an adaptive deep transfer learning bearing fault diagnosis method for the problems of little fault data and difficult fault labeling, constructs a long and short-term memory recurrent neural network to generate the auxiliary data set, while uses a feature transfer method to reduce the difference between the auxiliary data set and the data set to be diagnosed, and uses the gray wolf algorithm for optimization. Liu et al. [2] used harmonic algorithm optimized support vector machine for fault classification in the small sample case, and achieved the desired results. Li et al. [3] proposed a singular value decomposition (SVD) reconstruction method based on accumulative component kurtosis, which can effectively extract early fault features in the environment with high background noise. Xiang et al. [4] proposed a rolling bearing fault diagnosis method based on double-wide convolutional neural network (WCNN), which has higher diagnosis accuracy compared with machine learning methods and other shallow convolutional neural networks.

With the continuous development of deep learning, the accuracy of convolutional neural networks on classification problems is gradually improving. Wu et al. [5] achieved good classification accuracy and saved training time in breast cancer image recognition by fine-tuning the pre-trained AlexNet. Bouti et al. [6] proposed an improved LeNet model for the road sign detection and recognition problem, compared to other researchers' proposed The classification model has higher accuracy on both the training and test sets. Cai et al. [7] proposed a cotton waste classification method based on $\mathrm { V g g l } 6$ convolutional neural network using deep separable convolutions to enrich the features of deep neural networks, and verified the superiority of the proposed method by comparison experiments. Eren et al. [8] proposed a performance of a generic real-time induction bearing fault diagnosis system employing compact adaptive 1D CNN classifier. In [9], a deep learning model considering motor speed is developed and a CNN-BP diagnostic model is established, which has better classification effect compared with a simple shallow convolutional neural network.

This paper proposes a fault diagnosis method of key equipment based on data feature reconstruction and deep transfer learning, which can accomplish efficient classification of bearing faults by using the original vibration signal. The remainder of this paper is as follows. In Section Ⅱ, the fault diagnosis we proposed is introduced. The Section Ⅲ, we takes the MFPT [10] dataset as the experimental object to verify the reliability and superiority of the proposed method. In Section Ⅳ, this paper draws conclusions and makes future perspectives.

![](images/b45779c4c97154f77978473460f36f483698e98b87f5278055d224b2863b66c2.jpg)  
Fig. 1. Proposed Method.

# II. PROPOSED METHOD

In this section, a fault diagnosis method based on data feature reconstruction with deep transfer learning is proposed as shown in Fig. 1. The method consists of two main parts, firstly, extracting the features of the original vibration signal of key equipment, reconstructing it into 2D scalograms for the input of the deep learning network, and using the transfer learning method to get a better convergence model. The specific details of the method will be developed in the rest of this section.

# A. Data Feature Reconstruction

Usually, the data collected by the sensors are stored in a database as one-dimensional signals. Although the onedimensional vibration signal has a simple structure, its intrinsic features are fuzzy and not conducive to the application of artificial intelligence methods such as deep learning, so this paper converts it into the form of a twodimensional scalogram, which not only deepens the degree of extraction of signal features, but also lays a good foundation for fault diagnosis in the later paper.

Wavelet transform [11] is a classical time-frequency analysis method, using wavelet basis to extract the frequency and time information of the original signal at the same time, which has higher resolution compared with Fourier transform. For the original signal $f ( t )$ , the expression of the continuous wavelet transform is shown in (1):

$$
\begin{array} { l } { { \displaystyle c w t _ { f } ( a , \tau ) = \lbrack f ( t ) , \psi _ { a , \tau } ( t ) \rbrack } } \\ { { \displaystyle = \frac { 1 } { \sqrt { a } } \int _ { - \infty } ^ { + \infty } f ( t ) \psi ^ { \ast } ( \frac { t - \tau } { a } ) d t } } \end{array}
$$

where $a$ is the scale factor, $\tau$ is the translation factor, $\psi _ { a , \tau } ( t )$ is the wavelet basis function, and Amor wavelet basis function is selected in this paper.

![](images/ad42e73277190947f9ac5baefd54c2482356e4525a11bcba5c5481285390ef1c.jpg)  
B. Fault Diagnosis Method Based On Transfer Learning And GoogLeNet   
Fig. 2. The basic structure of Inception.

# 1) GoogLeNet

GoogLeNet [12] is a deep convolutional neural network with a 22-layer structure, which differs from the traditional AlexNet or LeNet in that GoogLeNet has a smaller network size and superior performance, thanks to its unique Inception base module unit, the basic composition of which is shown in Figure 2. The Inception module is mainly composed of $1 \times 1$ convolutional layer, $3 { \times } 3$ convolutional layer, $5 { \times } 5$ convolutional layer and $3 { \times } 3$ pooling layer. The Inception module cascades through parallel processing of different scales and functional branches to form the output of the Inception module, realizing multi-scale feature fusion, which can effectively improve the accuracy of the model. Meanwhile, GoogLeNet uses a modular structure that facilitates the addition, removal or replacement of a layer in transfer learning.

# 2) Deep Transfer Learning Based on GoogLeNet

Transfer learning is a machine learning method that uses prior learning from other domains to improve the speed and accuracy of solving problems in the target domain. The GoogLeNet used in this paper is first pre-trained on image net dataset to obtain the initialized deep model, and then the subsequent layers, pool5-7x7_s1, loss3-classifier, prob and output, are modified and replaced to obtain the final deep model, which is trained and validated on the 2D scalogram dataset. The proposed method is shown in Fig.3.

![](images/8c4b8c663f2e26da9eeb81bc23f8799a4c77c64672d7a73c43407527135254a5.jpg)  
Fig. 3. Proposed Deep Transfer Method.

The remaining structures except the last three layers are transferred to the new data set environment, which are called Frozen Layer, and add pooling layer, fully connected layer, softmax layer and new classification output layer in Pretrained GoogLeNet, and set number of class in the fully connected layer to 3, which corresponds to the normal state, inner circle fault and outer circle fault in this paper. The initial learning rate is reduced as much as possible to ensure that the initial weights of the frozen layer remain unchanged while the training speed of the network is guaranteed. The traditional way of transfer learning is to change the last fully connected layer with changeable weights or convolutional layer, the last output layer and the number of layers connected to it. In this paper, based on this, the global average pooling layer (GMP) of pool5- ${ \bf \nabla } \cdot 7 { \bf x } 7 _ { . }$ _s1 of GoogLeNet is replaced by the global maximum pooling layer (GAP). In the case of limited data sets, GMP performs unstable and is prone to overfitting, and choosing GAP as the pooling layer can better ensure the accuracy of diagnosis. Traditional transfer learning usually uses sgdm as the optimizer of the training network in order to improve the speed of computing. In order to improve the diagnostic accuracy as much as possible, the proposed model in this paper uses adam optimizer.

The 2D scalogram dataset is divided into a training set and a test set, with the training set used to improve the accuracy of the model and the test set used to verify the effectiveness and superiority of the proposed method.

# III. EXPERIMENTS AND RESULT ANALYSIS

In order to verify the effectiveness and superiority of the proposed method, this paper selects the MFPT bearing fault diagnosis dataset as the experimental object, AlexNet, Resnet50, $\mathrm { V g g 1 6 }$ and SqueezeNet as the comparison objects, and uses the diagnosis accuracy (Acc) as the evaluation index to evaluate the good or bad classification results of different methods.

# A. Experiment Subjects

As one of the important components of rotating machinery, bearings are widely used in modern industrial systems. Therefore, the high demand for bearing reliability in industrial control systems requires rapid and accurate determination of the cause of failure in the event of its failure, in order to effectively prevent major safety accidents from occurring. The fault diagnosis problem of rolling bearings is essentially a fusion problem of feature extraction and fault classification. Hence, effective extraction of fault features and advanced classification methods are the necessary prerequisites and basic methods to solve the bearing fault diagnosis problem.

# B. Performance Metrics

Acc is used as the performance metrics to evaluate the advantages and disadvantages of different methods, and the closer the value of Acc is to 1, the higher its classification accuracy is. Define Acc as shown in (2):

$$
A c c = \frac { T P } { T P + F P } { \times } 1 0 0 \%
$$

where $T P$ denotes a correctly classified positive sample and $F P$ denotes a positive sample classified as a negative sample.

# C. Dataset And Data Feature Reconstruction

The MFPT data set selected for this paper provides bearing test data for known good and fault conditions to facilitate the study of diagnostic analysis. The data set includes rated bearing data, outer ring failures under various loads, inner ring failures, etc. The dataset consists of 23 datasets collected from various failure conditions. The first 20 datasets are from the bearing test bench, which is chosen to verify the superiority of the proposed method. This data contains 3 normal data sets, 7 inner ring failure data sets, and 10 outer ring failure data sets. The training set contains 2 sets of normal data, 5 sets of inner ring failure data, and 7 sets of outer ring failure data, totaling 14 sets of data, and the test set contains 1 set of normal data, 2 sets of inner ring failure data, and 3 sets of outer ring failure data, totaling 6 sets of data.

Firstly, Amor function is used as the wavelet base to convert the original vibration signal into a scale map for better extraction of time-frequency features and as the input for deep learning. All vibration signals from the training and test sets are wavelet transformed to obtain the scale maps of the normal state, inner ring fault state, and outer ring fault state of the bearing as shown in Fig. 4(a)-(c).

![](images/a5e7d0b16fe976349d13f3f88d5a73494e8582c1a1eea878f5c0f562db444a0b.jpg)  
Fig. 4. Original diagnostic signals of the three states of the bearing and their scalograms.

# D. Fault Diagnosis

Neural networks have different classification effects for different training samples, so several experiments are needed to compare the strengths and weaknesses of their classification accuracy.

The Image Net Dataset is first applied to pre-train the network and fine-tune the network according to the difference in output classification. For GoogLeNet, AlexNet, ResNet50, and $\mathrm { V g g 1 6 }$ , the classification number of their last fully connected layer is set to 3, and for SqueezeNet, the classification number of the last convolutional layer is set to 3, making the network suitable for the classification of the dataset used in this paper.

The initial learning rate of GoogLeNet, AlexNet, ResNet50, $\mathrm { V g g l } 6$ , and SqueezeNet is 0.0001, and the lower learning rate is beneficial to the learning of transfer layer; set the optimizer as sgdm, which usually has faster training speed; and train the neural network with Image Net as the pretraining dataset. As a comparison, the GoogLeNet with the places365 dataset as the pre-training dataset is denoted as googlenet-365, the proposed method is denoted as IGoogLeNet. And the neural network is transferred to the wavelet transformed two-dimensional fault dataset by transfer learning, and The relationship between the loss function and the number of iterations for IGoogLeNet and GoogLeNet is shown in Fig. 5.

![](images/517e4fb3836fe0b1636b7bb055021352cb1d19ec1492e1e0a555c21829136176.jpg)  
Fig. 5. The relationship between the loss function and the number of iterations for IGoogLeNet and GoogLeNet.

As shown in Fig. 5, the Loss function of GoogLeNet with sgdm as the network training optimizer fails to converge to 0, while the Loss function of IGoogLeNet with adam optimization converges fast and converges close to 0.

Five experiments were conducted separately for different neural networks, and the diagnostic accuracy of each method is shown in Fig. 6. It is noted that the IGoogLeNet proposed in this paper possesses a relatively smooth diagnostic accuracy interval, and the diagnostic accuracy reaches $100 \%$ in the 3rd and 4th experiments, which has a significant advantage over other diagnostic methods.

![](images/42eb5e2f72fa1d168403588a90adbfae916a9fe6c7ecb6d60a72f3431bfaeba8.jpg)  
Fig. 6. Fault Diagnosis Accuracy of Different Method.

TABLE I. PERFORMANCE METRICS RESULT   

<table><tr><td rowspan=1 colspan=1>DifferentMethod</td><td rowspan=1 colspan=1>Acc (100%)</td><td rowspan=1 colspan=1>Running Time (s)</td></tr><tr><td rowspan=1 colspan=1>IGo0gLeNet</td><td rowspan=1 colspan=1>99.4</td><td rowspan=1 colspan=1>52.2</td></tr><tr><td rowspan=1 colspan=1>GoogLeNet-365</td><td rowspan=1 colspan=1>95.706</td><td rowspan=1 colspan=1>42.4</td></tr><tr><td rowspan=1 colspan=1>GoogLeNet</td><td rowspan=1 colspan=1>98.412</td><td rowspan=1 colspan=1>39.6</td></tr><tr><td rowspan=1 colspan=1>AlexNet</td><td rowspan=1 colspan=1>92.06</td><td rowspan=1 colspan=1>20</td></tr><tr><td rowspan=1 colspan=1>ResNet50</td><td rowspan=1 colspan=1>92.318</td><td rowspan=1 colspan=1>87.6</td></tr><tr><td rowspan=1 colspan=1>Vgg16</td><td rowspan=1 colspan=1>96.396</td><td rowspan=1 colspan=1>237.8</td></tr><tr><td rowspan=1 colspan=1>SqueezeNet</td><td rowspan=1 colspan=1>97.51</td><td rowspan=1 colspan=1>20.4</td></tr></table>

The average diagnostic accuracy and network training time for 5 experiments of different methods are shown in Table 1. From Table I, the main conclusion is that GoogLeNet has higher prediction accuracy compared with other neural networks, and meanwhile, the prediction accuracy of IGoogLeNet is $9 9 . 4 \%$ . Compared with AlexNet, ResNet50, $\mathrm { V g g l } 6$ , and SqueezeNet, the average prediction accuracy of IGoogLeNet is $7 . 3 4 \%$ , $7 . 0 8 2 \%$ , $3 . 0 0 4 \%$ , and $1 . 8 9 \%$ higher, respectively. Second, the training time of IGoogLeNet is not the fastest, but still at a fast level.

The confusion matrix of IGoogLeNet five experiments is shown in Fig. 7 (a)-(e), which clearly shows that the number of fault misdiagnosis samples is small or zero, indicating that the proposed method has a reliable diagnostic accuracy.

![](images/fff212de82a1dca7b280b66783383938142d4e204d703d201732aef4676cc2f2.jpg)

(a) Task 1 (e) Task 5

![](images/d2f30e9c06901592705059e60d3eebdc289eb81fe7171ede5403beae9387a955.jpg)

![](images/6756f9648371c1b5e3d9c6a8fa1cc37f460e93ab1296c6896907b62cf1ea639b.jpg)  
Fig. 7. Confusion matrix for IGoogLeNet's multiple tasks.

# IV. CONCLUSION

In this paper, we proposed a precise fault diagnosis method based on data feature reconstruction and deep transfer learning and took bearings as the experiment subject. Since the original vibration signals of the bearings are difficult to be combined with advanced deep learning methods, two-dimensional scalograms are acquired by using wavelet transform.

At the same time, a transfer learning approach is used to replace certain layers with GoogLeNet as the core, and a network architecture applicable to the research object of this paper is proposed. The feasibility and superiority of the proposed method in this paper are proved through experiments.

The proposed method also has some limitations. First, it fails to traverse all hyperparameters of GoogLeNet to find the best, and there is some room for improving the classification accuracy. Second, how to optimize the training time of the model to improve the speed of fault diagnosis under the premise of guaranteeing the classification accuracy is a key challenge to be tackled in the future.

# ACKNOWLEDGMENT

This work was support by the Beijing Municipal Natural Science Foundation(L191013). The achievement in this paper can be applied to fault mechanism research of function and performance under man-machine cooperation environment.

# REFERENCES

[1] Wu Z, Jiang H, Zhao K, et al. An adaptive deep transfer learning method for bearing fault diagnosis[J]. Measurement, 2020, 151: 107227.   
[2] Liu L, Sha Y, Zhang Q. Bearing fault diagnosis analysis based on improved adaptive search algorithms and SVMs[C]//2020 5th International Conference on Automation, Control and Robotics Engineering (CACRE). IEEE, 2020: 680-684.   
[3] Li X, He J, Cheng Y, et al. The Accumulative Component Kurtosis in the SVD Based Denoising of the Fault Diagnosis for Rolling Element Bearing of Generator[C]//IOP Conference Series: Materials Science and Engineering. IOP Publishing, 2019, 563(3): 032054.   
[4] Xiang C, Ren Z. An Intelligent Fault Diagnosis Method of Rolling Bearing with Wide Convolution Kernel Network[C]//2020 5th International Conference on Automation, Control and Robotics Engineering (CACRE). IEEE, 2020: 620-624.   
[5] Nawaz W, Ahmed S, Tahir A, et al. Classification of breast cancer histology images using alexnet[C]//International conference image analysis and recognition. Springer, Cham, 2018: 869-876.   
[6] Bouti A, Mahraz M A, Riffi J, et al. A robust system for road sign detection and classification using LeNet architecture based on convolutional neural network[J]. Soft Computing, 2019: 1-13.   
[7] Cai Y, Wu J, Zhang C. Classification of Trash Types in Cotton Based on Deep Learning[C]//2019 Chinese Control Conference (CCC). IEEE, 2019: 8783-8788.   
[8] Eren L, Ince T, Kiranyaz S. A generic intelligent bearing fault diagnosis system using compact adaptive 1D CNN classifier[J]. Journal of Signal Processing Systems, 2019, 91(2): 179-189.   
[9] Han J H, Choi D J, Hong S K, et al. Motor fault diagnosis using CNN based deep learning algorithm considering motor rotating speed[C]//2019 IEEE 6th International Conference on Industrial Engineering and Applications (ICIEA). IEEE, 2019: 440-445.   
[10] Verstraete D B, Droguett E L, Meruane V, et al. Deep semi-supervised generative adversarial fault diagnostics of rolling element bearings[J]. Structural Health Monitoring, 2020, 19(2): 390-411.   
[11] Rhif M, Ben Abbes A, Farah I R, et al. Wavelet transform application for/in non-stationary time-series analysis: a review[J]. Applied Sciences, 2019, 9(7): 1345.   
[12] Al-Qizwini M, Barjasteh I, Al-Qassab H, et al. Deep learning algorithm for autonomous driving using GoogLeNet[C]//2017 IEEE Intelligent Vehicles Symposium (IV). IEEE, 2017: 89-96
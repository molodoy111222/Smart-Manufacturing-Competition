# Novel Preprocessing and Data Augmentation Method for Bearing Fault Diagnosis

Mohammad Mahdi Montasseri School of Electrical and Computer Engineering University of Tehran Tehran, Iran m.montaseri@ut.ac.ir

Jawad Faiz School of Electrical and Computer Engineering University of Tehran Tehran, Iran jfaiz@ut.ac.ir

Farbod Parvin School of Electrical and Computer Engineering University of Tehran Tehran, Iran farbod.parvin@ut.ac.ir

Ahmad Kalhor School of Electrical and Computer Engineering University of Tehran Tehran, Iran akalhor@ut.ac.ir

Abstract—To avoid financial and life risks, early diagnose of bearing faults is particularly important, and this has made intelligent fault diagnosis popular. Intelligent fault diagnosis faces challenges such as the need for sufficient data and suitable performance for noisy data. This paper presents a preprocessing and data augmentation method to improve the performance of a few-shot learning method based on these two challenges. In this method first vibration signal is converted to twodimensional images by means of mel spectrogram, then two image processing methods, namely, histogram equalization and gamma correction are applied. Finally, a data augmentation method based on gamma correction method is used. By using the Case Western Reserve University dataset, it is shown that the proposed method can improve the fault diagnosis process.

Keywords—bearing fault detection, signal processing, image enhancement, few-shot learning, deep learning

# I. INTRODUCTION

Bearings are an important part of rotating equipment in industry that are easily damaged due to exposure to forces on them. In general, fault detection methods include: methods based on physical models, methods based on signal processing, data-driven methods, and hybrid methods. Datadriven methods have attracted a lot of attention. Deep learning methods are one of the data-driven methods that are a branch of machine learning and have grown strongly in recent years and achieved many achievements in different fields such as image processing, machine vision, and speech recognition. Compared with traditional fault detection methods that require feature engineering and expertise, deep learning-based methods can achieve higher accuracy [1].

Fault detection using deep learning faces challenges such as the small number of fault data, the noise of the vibration signal, and the variability of the operating conditions of electric machines.

Deep neural networks need a large number of data to perform properly, but electric machines cannot be used in fault conditions, and it is not possible to collect a large number of fault data. To solve this problem, solutions have been proposed, which include data augmentation, transfer learning, and few-shot learning [2]. In data augmentation methods, it is tried to generate additional data using different methods based on the existing data to increase the amount of data. One of the data generation methods is the use of generative adversarial network (GAN), which use existing data to produce artificial data; in this case, the proper performance of the network depends on the quality of the generated data. In transfer learning, pre-trained networks are used. In this case, a network should be used that is trained on a similar task with a large amount of data. In the few-shot learning method, a method is used based on learning similarity of input pairs that can be trained well with a small amount of data, which is also used in this paper and will be more explained further.

In data-driven methods, one of the important challenges to achieve the desired results is the used type. By applying appropriate pre-processing, the collected raw data can be transferred into data that can achieve more favorable results for various reasons. For example, by using signal processing methods, the signal can be converted from the time domain to the frequency domain. The advantage of frequency-domain over the time-domain analysis is that the frequency-domain method can detect the required specific frequency components effortlessly [3]. The bearing vibration signals are the combination of periodic components, which are cyclic, time invariance and non-stationary, leading to the development of time-frequency analysis approaches [3]. Some data preprocessing techniques have been discussed in [4].

A bearing fault detection method based on a pattern recognition technique for time-domain features through the artificial neural networks (ANNs) has been proposed in [5]. Wavelet packet transform (WPT) energy of stator current of induction motor can be used for bearing fault detection [6]. A method based on Park’s vector approach for bearing fault detection using three-phase stator current analysis has been introduced in [7]. Time-domain features of the vibration signal for bearing fault detection using an intelligent filter which is a cascade neural network, has been used in [8]. A fusion model has been presented in [9] to increase the classification accuracy of support vector machines (SVMs) for induction motor bearing fault detection in which time-domain features of stator current signals has been used. The siamese network has been presented in [10], for the one-shot image recognition. A siamese neural network as an ANN contains two identical networks uses the same weights to compute comparable output vectors for two different inputs [11]. Few-shot learning methods have been successfully applied to a wide variety of tasks, including fault detection [12-15]. The challenge of the limited number of data has been considered in [15] and presented a few-shot learning method based on the Siamese neural network, which is based on a deep convolutional neural network with wide first layer kernels.

In the present paper, according to the challenges raised, a data pre-processing and a data augmentation method for the few-shot learning method introduced in [15] are used aiming to improve the performance of the method.

The rest of the paper is organized as follows: section Ⅱ explains some theoretical concepts, required prerequisites, the proposed method and implementation of desired model in details. In section Ⅲ experiments and results are discussed. Finally, section Ⅳ concludes the paper.

# II. THEORETICAL BACKGROUNDS AND PROPOSED METHOD

# A. Few-shot learning

In few-shot learning, the model is trained using pairs of similar pairs of different class data, and the output of the model is the probability that the pairs of data are similar [5]. To determine the class of the query data in the testing process, first it is paired with each data of the support set, then, each pair given to the model, and according to the obtained probabilities, class of query data determined as follows [15]:

$$
C { \big ( } { \hat { x } } , ( S _ { 1 } , \ldots , S _ { N } ) { \big ) } = a r g m a x ( \sum _ { n = 1 } ^ { N } P ( { \hat { x } } , x _ { c n } ) ) , x _ { c n } \in S _ { n }
$$

where $S$ is the support set, $C$ is the number of classes, $N$ is the number of shots, and $\widehat { x }$ is the query data. The support set contains $N$ data of each class, each data of $S$ forms a pair with the query data and that pair given as input to the Siamese network. The following equation shows support set for $N { = } 1$ [15].

$$
S = \{ ( x _ { 1 } , y _ { 1 } ) , \dots , ( x _ { K } , y _ { K } ) \}
$$

# B. Prepared dataset

Similar to [15], the 12k drive side sensor data related to the drive end bearing fault from the Case Western Reserve University (CWRU) dataset [16] is used as input data. A half of the signal is considered for training and a half for testing. In the training part, a sliding window with a size of 2048 points and a sliding size of 80 points is used, and in the testing part, a window with a size of 2048 and a sliding size of 2048 points is employed. By applying this method, a set according to Table Ⅰ is obtained. The input data of the model is a set of pairs that are from the same class or from different classes.

# III. DATA PREPROCESSING

Fig. 1 shows the data processing stage. In the proposed method, the raw signal is first converted to the time-frequency domain using the Mel Spectrogram used [17-19]. Then, the obtained two-dimensional (2D) array (a gray level image) is converted to better quality images by using two histogram equalization and gamma correction transformations respectively. Finally, data augmentation is performed based on the gamma correction method. Table Ⅱ presents the parameters used to calculate the mel-spectrogram; these parameters are optimized based on Table Ⅳ.

Table Ⅰ. DESCRIPTION OF ROLLING BEARING DATASETS [15]   

<table><tr><td colspan="2">Fault Location</td><td>None</td><td></td><td>Ball</td><td></td><td>Inner Race</td><td></td><td></td><td>Outer Race</td><td></td><td></td><td>Load</td></tr><tr><td colspan="2">Fault Diameter (inch) Fault Labels</td><td>0 1</td><td>2</td><td>0.007 0.014 0.021 0.0070.014 0.021 0.0070.014 0.021 3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td></td></tr><tr><td rowspan="2">Dataset A</td><td>Train Test</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>1</td></tr><tr><td></td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td></td></tr><tr><td rowspan="2">Dataset B</td><td>Train</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>2</td></tr><tr><td>Test</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td></td></tr><tr><td rowspan="2">Dataset C</td><td>Train</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td></td></tr><tr><td>Test</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>3</td></tr><tr><td rowspan="2">Dataset D</td><td>Train</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td>1980</td><td></td></tr><tr><td>Test</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>75</td><td>1,2.3</td></tr></table>

TABLE Ⅱ. PARAMETERS USED FOR CALCULATION OF MEL-SPECTROGRAM   

<table><tr><td>sr</td><td>hop length</td><td>n_mels</td><td>window</td><td>n_FFT</td></tr><tr><td>6000</td><td>64</td><td>33</td><td>Hanning window</td><td>2048</td></tr></table>

![](images/a40a175074560340b47b9f5b2cd04a79b1dca79afb6d39522bac0530115c6b77.jpg)  
Fig. 1. Preprocess of each data

In Table Ⅱ, sr is the sampling rate, hop length is the number of samples between successive frames, n_mels is the number of generated Mel bands, window is the window that is considered to calculate the Fourier transform., and n_FFT is the length of the FFT window.

After obtaining Mel-spectrogram in the data preprocessing, the values are scaled to the range of 0 to 255

numbers to reach a 2D array, or a grayscale image. Considering that only the parameters from the training data can be used and there is no information from the test data, the minimum and maximum values in all training data are used as the minimum and maximum values in following equation:

$$
\begin{array} { r } { X _ { n e w } = \frac { X - \operatorname* { m i n } ( X ) } { \operatorname* { m a x } ( X ) - \operatorname* { m i n } ( X ) } ( 2 5 5 ) } \end{array}
$$

for each data entered into this process. Finally, the resulting values are clip between 0 and 255.

After performing the mentioned transformations, our data transforms to grayscale images and now the image processing methods can be used to improve the quality of the images.

# C. Histogram equalization

Histogram equalization is an image processing method that results in better quality and high contrast [20]. To perform the histogram equalization, the histogram of the image and its cumulative distribution function (CDF) are obtained and then the following equation is applied:

$$
\begin{array} { r } { h ( \nu ) = \mathrm { r o u n d } ( \frac { C D F ( \nu ) - \operatorname* { m i n } ( C D F ) } { \operatorname* { m a x } ( C D F ) - \operatorname* { m i n } ( C D F ) } ( 2 5 5 ) ) } \end{array}
$$

Fig. Ⅱ shows the effect of histogram equalization on image contrast.

# D. Gamma correction

Gamma correction is a non-linear transformation that change the luminance of image and in our application, it acts as a filter that reduces the effect of low or high frequencies based on the gamma parameter value. The following equation shows this non-linear transformation [21]:

$$
\begin{array} { r } { V _ { o u t } = \left( \frac { V _ { i n } } { 2 5 5 } \right) ^ { \gamma } * 2 5 5 } \end{array}
$$

Finally, all values are divided by 255, so, the values are scaled between 0 and 1, and the network can perform learning better. Fig. Ⅲ presents the effect of some gamma values on an image.

# $E$ . Data augmentation

Based on the gamma correction method, a data augmentation method is used in this paper. In this method, for each data, gamma correction is applied to that data with gamma values between 1.1 and 2.9 and steps of 0.05 and all are added to the dataset, all have the same label as the label of that data. Using this method, 37 data are generated for each data. The use of gamma values in the range of 1.1 to 2.9 and steps of 0.05 has been obtained by trial and error.

# A. Implementing deep learning model

Fig. 4 shows the proposed model, which is a Siamese neural network inspired by the model used in [15]. A Siamese neural network is an artificial neural network contain two identical networks uses the same weights to compute comparable output vectors for two different inputs [11]. This network is designed based on the architecture used in [2]. Table Ⅲ shows the architecture used here. The total number of parameters of this network is 38643, which is less compared to [15], which is 51897. In the output of each convolutional layer and first two fully connected layers of the model, the SELU activation function, introduced in [22], is used. After first two fully connected layer, drop out layer is used with 0.2 and 0.1 rates respectively. Convolutional networks are optimized based on the distance between their outputs. The distance of the outputs is as follows:

$$
d _ { f } ^ { 2 } \bigl ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } \bigr ) = \bigl \| f \bigl ( x _ { 1 } ^ { i } \bigr ) - f \bigl ( x _ { 2 } ^ { i } \bigr ) \bigr \|
$$

where $f$ is the network used and $i$ is the $i$ -th mini batch. The output of the model is distance of the feature vectors, which determines the degree of similarity of the feature vectors. This measure is calculated as follows [15]:

$$
P \big ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } \big ) = s i g m ( F C ( d _ { f } ^ { 2 } \big ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } \big ) ) )
$$

where sigm is sigmoid function and $F C$ is fully connected layer. Eqn. (7) gives the probability of similarity of input pair.

Binary cross entropy is used for loss function and RMSprop optimizer is utilized for network optimization, as presented in [23], and l2 regularization method with $1 2 \mathrm { = } \ 0 . 0 5$ is used to avoid overfitting.

Table Ⅳ shows some optimizations made for some hyperparameters, which were tried to select the appropriate values for the hyper-parameters by trial and error to achieve the best results. To perform the optimization, first the parameter value of the first row of Table Ⅳ has been selected by trial and error, then we have considered this parameter constant and adjusted the parameter of the second row, and in the same way each parameter is adjusted according to the table. This method does not necessarily give the best parameters and there may be better values, but it is a simple method that gives suitable values. It should be noted that about the number of neurons in fully connected layers, after examining several different architectures, the architecture was considered in such a way that first there is a connected layer with n neurons, then a layer with half that number and finally a layer with a quarter of that number. This architecture was chosen only by trial and error and checking the results, and that is why only the number of neurons of the first fully connected layer is shown in Table Ⅳ.

TABLE Ⅲ PROPOSED MODEL ARCHITECTURE   

<table><tr><td rowspan="2">N 0.</td><td rowspan="2">Layer Type</td><td rowspan="2">Kernel Size/ Stride</td><td rowspan="2">Kerne 1 Numb er</td><td rowspan="2">Output</td><td rowspan="2">Paddi ng</td><td rowspan="2">Paramet ers</td></tr><tr><td>Size</td></tr><tr><td>1</td><td>Convoluti onl</td><td>11*11/1 *1</td><td>16</td><td>33*33* 16</td><td>Same</td><td>1952</td></tr><tr><td>2</td><td>Max Pooling1</td><td>2*2/2*2</td><td>16</td><td>16*16* 16</td><td>Valid</td><td>0</td></tr><tr><td>3</td><td>Convoluti on2</td><td>3*3/1*1</td><td>16</td><td>16*16* 16</td><td>Same</td><td>2320</td></tr><tr><td>4</td><td>Max Pooling2</td><td>2*2/2*2</td><td>16</td><td>8*8*16</td><td>Valid</td><td>0</td></tr><tr><td>5</td><td>Convoluti on3</td><td>3*3/1*1</td><td>16</td><td>8*8*16</td><td>Same</td><td>2320</td></tr><tr><td>6</td><td>Max Pooling3</td><td>2*2/2*2</td><td>16</td><td>4*4*16</td><td>Valid</td><td>0</td></tr><tr><td>7</td><td>Fully connected</td><td>100</td><td>1</td><td>100*1</td><td></td><td>25700</td></tr><tr><td>8</td><td>Fully connected</td><td>50</td><td>1</td><td>50*1</td><td></td><td>5050</td></tr><tr><td>9</td><td>Fully connected</td><td>25</td><td>1</td><td>25*1</td><td></td><td>1275</td></tr></table>

![](images/9e685cd12ec2240717c411ec05b15c1e5f4a368a902b8d0e505ce3c5161dfeaf.jpg)  
Fig. 2. Histogram equation (a) original image (b) after equalization [24]

![](images/29ba8429b254aeb62acb2cc21c98e6908a75719cf444de3e6e0786e3a7718de7.jpg)  
Fig. 3. Examples of gamma corrections [25]

TABLE IV DETERMINING OPTIMAL VALUE FOR HYPERPARAMETERS   

<table><tr><td>Hyper parameter</td><td>Search space</td><td>Selected</td></tr><tr><td>y (for gamma correction)</td><td>0.5,1,1.7,2.5,3</td><td>2.5</td></tr><tr><td>Neurons of first fully</td><td>52,80,100,120,148,200</td><td>100</td></tr><tr><td>Batch size</td><td>8,16,32,64</td><td>32</td></tr><tr><td>activation function</td><td>ReLU,ELU,SELU</td><td>SELU</td></tr><tr><td>12 (for l2 regularization)</td><td>0,0.05,0.1, 0.2</td><td>0.05</td></tr><tr><td>Optimizer</td><td>Adam,Nadam,RMSProp,</td><td>RMSprop</td></tr><tr><td>Learning rate</td><td>fe-2, 1e-3,1e-4</td><td>1e-3</td></tr><tr><td>Sampling rate (sr)</td><td>3000,6000,7000,8000,</td><td>6000</td></tr><tr><td>Hop length</td><td>32,64,100,128</td><td>64</td></tr><tr><td>n_mels</td><td>17,21,30,33,65</td><td>33</td></tr><tr><td>n_fft</td><td>256,512,1024,2048</td><td>2048</td></tr></table>

In this section, based on the challenges that were raised, the superiority of the presented method compared to [15] is shown. To validate the results, each test is performed 10 times and the results are reported as the mean and standard deviation of the results from different runs. Accuracy of all reported in the tables and graphs refer to the accuracy of the models for the test data. Experiments are executed under Windows10 and Tensorflow 2.6 through running on a laptop with an Intel Core i7-6500U, GeForce 940MX, and 16G RAM.

Considering the challenge of the shortage of fault data and the impossibility of operating electric machines in fault conditions, the performance of the proposed method is demonstrated by selecting different numbers of data. The desired number of data is randomly selected from the existing dataset and the network performance is evaluated. In this experiment, the number of training and validation data used in each experiment is shown in Table V.

Considering the noise of industrial environments and the noise from data acquisition, the performance of the proposed method is demonstrated by applying different levels of the noise. The signal-to-noise ratio (SNR) calculated as follows:

$$
S N R _ { d B } = 1 0 l o g _ { 1 0 } ( P _ { s i g n a l } / P _ { n o i s e } )
$$

TABLE V NUMBER OF TRAIN AND VALIDATION SAMPLES IN EACHEXPERIMENT  

<table><tr><td rowspan="2">Experiment with 60 training data</td><td>Train</td><td>30</td><td>Train per each class</td><td>3</td></tr><tr><td>Validation</td><td>30</td><td>Validation per each class</td><td>3</td></tr><tr><td rowspan="2">Experiment with 90 training data</td><td>Train</td><td>50</td><td>Train per each class</td><td>5</td></tr><tr><td>Validation</td><td>40</td><td>Validation per each class</td><td>4</td></tr><tr><td rowspan="2">Experiment with 600 training data</td><td>Train</td><td>360</td><td>Train per each class</td><td>36</td></tr><tr><td>Validation</td><td>240</td><td>Validation per each class</td><td>24</td></tr></table>

different levels of noise are added to the data and the performance is evaluated in each case.

![](images/e46d17e04c629dbcd23fadff4ae4d5370e9dbd94bfbef138bbcb03ad43861d99.jpg)  
Fig. 4. Proposed deep learning model.

Fig. 5 shows results in different dataset size and different levels of noise. Word ‘RefPaper’ in figures means reference [15]. In figures MS shows the results of Mel-spectrogram, MSHE means MS $^ +$ Histogram Equalization, MSG means MS $^ +$ Gamma correction, MSHEG means $\mathrm { M S { + } H E { + } G }$ , MSHEGA means MSHEG $^ +$ data augmentation. All tests are done for the 5-shot method.

As seen in Fig. 5 and Fig. 6, the performance of the network becomes weaker with increasing noise level, and the more the number of data, the better the performance of the network. The proposed method clearly achieves better results than [15] and can reach to accuracy of $9 7 . 1 \%$ with only three training data from each fault classes. The superiority of the proposed method is more prominent in less data and higher noise level. For $\mathrm { S N R } = - 4$ dB, the proposed method is about $30 \%$ more accurate than [15]. For higher noise level, the use of Mel Spectrogram offers better results than the proposed pre-processing, but considering that adding a small amount of noise, the proposed method gives much better results, the superiority of the proposed method is clear.

Fig. 7 shows the features extracted by the proposed method and the method [15] using the t-SNE visualization method. This figure is obtained for testing with a dataset that has 90 data. The t-SNE is a statistical method for visualizing highdimensional data in lower dimensions, which was first introduced in [26]. Fig. 7 presents the features in 2D by this method. Fig. 8 shows the confusion matrix related to these two methods. The superiority of the proposed method can be clearly seen from Fig. 7 and 8. Fig. 7 clearly shows that the proposed method separates different fault classes well and their classification becomes simple, and in Fig. 7, it is clear that the confusion matrix of the proposed method is more diagonal and has much less error. Fig. 8 shows the fault detection accuracy of each class. Fig. 7 and 8 show the method used in [15] cannot distinguish classes 2 and 5, which are related to ball damage and inner race damage, respectively. So, it has no good accuracy in detecting these two classes and classes 2 and 3, which are both related to ball damage and correspond to $0 . 0 1 4 "$ and $0 . 0 2 1 "$ severities, respectively. It means that it does not perform well. It should be noted that the images related to the model [15] used in Figs. 7 and 8 taken from [15]. The labels in Fig. VII are from 0 to 9, which are equivalent to the values in Fig. Ⅰ that are from 1 to 10.

![](images/a05bffdb713312e950079dcedf5f8c30c602026a23488b3a5482f9d169a55867.jpg)  
Fig. 5. Comparison of different methods’ performance under noisy condition

![](images/8079ca40d1fcd0f9c6acda4d2a0ccffbeb4b78b36d77e202a573f74099c89f1b.jpg)  
Fig. 6. Comparison of different methods’ performance under noisy condition (A) without additional noise (b) $\mathrm { S N R } { = } 6 \mathrm { d B }$ (c) $\scriptstyle \operatorname { s n r } = 0 \mathrm { d b }$ (D) SNR=-4dB

![](images/a48ff9264f4bfc4e090e4d7919ac3aa094ddc79e9d75273dc8dbaf88b9c33081.jpg)  
Fig. 7. Extracted features visualizing in two dimensions by t_SNE for (a) proposed method , (b) [15].

![](images/84dc843735daad80ce0b2e16f716426ee59dd544ee2158dd72e5a513a998592a.jpg)  
Fig. 8. Confusion matrix for (a) proposed method, (b) [15].

In this paper, a pre-processing method and a data augmentation method were presented, which can be used for bearing fault detection using the few-shot learning method. CWRU dataset was used to check the performance of the proposed method. The proposed method outperforms similar few-shot learning studies in numerous criteria such as number of network parameters, performance in noisy environment, discrepancy in the extracted features. The performance of the proposed method is clearly outstanding, especially with a small amount of data and with a large amount of noise.

# REFERENCES

[1] J. Jiao, M. Zhao, J. Lin, and K. Liang, "A comprehensive review on convolutional neural network in machine fault diagnosis," Neurocomputing, vol. 417, pp. 36-63, 2020.   
[2] C. Li, S. Li, A. Zhang, Q. He, Z. Liao, and J. Hu, "Meta-learning for few-shot bearing fault diagnosis under complex working conditions," Neurocomputing, vol. 439, pp. 197-211, 2021.   
[3] D. Neupane and J. Seok, "Bearing fault detection and diagnosis using case western reserve university dataset with deep learning approaches: A review," IEEE Access, vol. 8, pp. 93155-93178, 2020.   
[4] S. Tang, S. Yuan, and Y. Zhu, "Data preprocessing techniques in convolutional neural network based on fault diagnosis towards rotating machinery," IEEE Access, vol. 8, pp. 149487-149496, 2020.   
[5] J. Zarei, "Induction motors bearing fault detection using pattern recognition techniques," Expert systems with Applications, vol. 39, no. 1, pp. 68-73, 2012.   
[6] J. Zarei and J. Poshtan, "Bearing fault detection using wavelet packet transform of induction motor stator current," Tribology international, vol. 40, no. 5, pp. 763-769, 2007.   
[7] J. Zarei and J. Poshtan, "An advanced Park's vectors approach for bearing fault detection," Tribology International, vol. 42, no. 2, pp. 213-219, 2009.   
[8] J. Zarei, M. A. Tajeddini, and H. R. Karimi, "Vibration analysis for bearing fault detection and classification using an intelligent filter," Mechatronics, vol. 24, no. 2, pp. 151-157, 2014.   
[9] H. Hassani, J. Zarei, M. M. Arefi, and R. Razavi-Far, "zSlicesbased general type-2 fuzzy fusion of support vector machines with application to bearing fault detection," IEEE Transactions on Industrial Electronics, vol. 64, no. 9, pp. 7210-7217, 2017.   
[10] G. Koch, R. Zemel, and R. Salakhutdinov, "Siamese neural networks for one-shot image recognition," in ICML deep learning workshop, Jul. 2015, vol. 2, no. 1, pp. 1-30.   
[11] D. Chicco, "Siamese neural networks: An overview," Artificial neural networks, vol. 2190, pp. 73-94, 2021.   
[12] T. Hu, T. Tang, R. Lin, M. Chen, S. Han, and J. Wu, "A simple data augmentation algorithm and a self-adaptive convolutional architecture for few-shot fault diagnosis under different working conditions," Measurement, vol. 156, May 2020, Art no. 107539, doi: 10.1016/j.measurement.2020.107539.   
[13] Z. Ren et al., "A novel model with the ability of few-shot learning and quick updating for intelligent fault diagnosis," Mechanical Systems and Signal Processing, vol. 138, Apr. 2020, Art no. 106608.   
[14] H. Wang, X. Bai, J. Tan, and J. Yang, "Deep prototypical networks based domain adaptation for fault diagnosis," Journal of Intelligent Manufacturing, vol. 33, pp. 973-983, Nov. 2022, doi: 10.1007/s10845-020-01709-4.   
[15] A. Zhang, S. Li, Y. Cui, W. Yang, R. Dong, and J. Hu, "Limited data rolling bearing fault diagnosis with few-shot learning," IEEE Access, vol. 7, pp. 110895-110904, Aug. 2019, doi: 10.1109/ACCESS.2019.2934233.   
[16] "Case Western Reserve University Bearing Data Center." https://engineering.case.edu/bearingdatacenter (accessed 6 Jan 2023).   
[17] G. Hong and D. Suh, "Mel Spectrogram-based advanced deep temporal clustering model with unsupervised data for fault diagnosis," Expert Systems with Applications, vol. 217, p. 119551, 2023.   
[18] M. S. Hossain and G. Muhammad, "Emotion recognition using deep learning approach from audio–visual emotional big data," Information Fusion, vol. 49, pp. 69-78, 2019.   
[19] T. Tran and J. Lundgren, "Drill fault diagnosis based on the scalogram and mel spectrogram of sound signals using artificial intelligence," IEEE Access, vol. 8, pp. 203655-203666, 2020.   
[20] R. C. Gonzalez, Digital image processing, 2 ed. Pearson education india, 2009, pp. 91-94.   
[21] F. Z. David R. Bull, Intelligent Image and Video Compression, 2 ed. Academic Press, 2021, pp. 121-122.   
[22] G. Klambauer, T. Unterthiner, A. Mayr, and S. Hochreiter, "Selfnormalizing neural networks," Advances in neural information processing systems, vol. 30, 2017.   
[23] G. Hinton, N. Srivastava, and K. Swersky, "Neural networks for machine learning lecture 6a overview of mini-batch gradient descent," vol. 14, no. 8, p. 2, Feb 2012.   
[24] J. C. Russ and F. B. Neal, The Image Processing Handbook, Seventh Edition. Taylor & Francis, 2015, p. 254.   
[25] D. Bull and F. Zhang, Intelligent Image and Video Compression: Communicating Pictures. Elsevier Science, 2021, p. 123.   
[26] L. Van der Maaten and G. Hinton, "Visualizing data using t-SNE," Journal of machine learning research, vol. 9, no. 11, Nov. 2008.
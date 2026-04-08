# A Deep Learning Based Fault Diagnosis Method Combining Domain Knowledge and Transfer Learning

Madhurjya Dev Choudhury1, W. Bastiaan Kleijn1, Kelly Blincoe2, and Jaspreet Singh Dhupia3

Abstract— Deep learning (DL) based fault diagnosis methods have gained considerable attention in the field of machine health monitoring due to their powerful feature learning capabilities. However, embedding domain diagnosis knowledge into the DL framework to obtain enhanced features having better correlation with the exact health conditions of machine elements for improved fault predictions is still an open challenge. In this paper, a fault diagnosis method combining two-dimensional (2D) image representations of squared envelop spectrum (SES) of vibration signals of bearings, a critical machine element, and a pretrained convolutional neural network (CNN) is proposed. SES is one of the most efficient indicator for the assessment of second order cyclostationary symptoms of damages, which are typically observed in bearings. In this paper, we integrate this knowledge in designing a DL framework for efficient fault diagnosis in bearings. The proposed method is tested and evaluated on an experimental bearing vibration dataset collected under different operating and fault conditions. Experimental results demonstrate that the proposed method can achieve a high diagnosis accuracy and present a better generalization ability both in balanced and imbalanced data scenarios.

Index Terms— deep learning, fault diagnosis, domain knowledge, transfer learning, pattern recognition.

# I. INTRODUCTION

Fault diagnosis using sensor data plays an important role in maximizing the utilization of industrial machines as they normally work in harsh environments and are prone to failure [1]. A sudden failure in any machine element, like a bearing, usually leads to breakdown causing severe loss [1], [2]. Therefore, it is necessary to develop reliable fault diagnosis methods to monitor the health of the industrial machines to minimize loss and support effective decision-making.

Recently, DL-based fault diagnosis methods have received increased attention due to their capability of learning hierarchical representations directly from raw sensor data [3]. Guo et al., [4] converted raw data into input matrices for a CNN hierarchical framework with adaptive learning rate to classify bearing health states and fault sizes. Zhao et al., [5] proposed a signal-to-image mapping method to convert the onedimensional bearing vibration signals into two-dimensional gray images followed by using a CNN model to extract fault features from the 2D images for fault classification. Other methods focused on utilizing data augmentation methods to improve fault prediction accuracy of DL models using generative adversarial network (GAN) based approaches to generate artificial data to mimic bearing fault conditions [6], [7]. Guo et al., [6] showed that integrating GAN with the fault diagnosis methods can help to automatically generate effective fault features that have similarities to the original fault features in different operating conditions. However, these approaches don’t consider the domain diagnosis knowledge while building the fault diagnosis frameworks. Recent studies have emphasized the importance of domain knowledge for intelligent learning methods [8], [9]. These works have achieved better performance by introducing prior knowledge in the DL framework.

The field of machine health monitoring has been in development over the last few decades leading to the generation of a rich resource of domain knowledge that can be integrated with state-of-the-art DL methods to reap maximum benefits for reliable fault prediction and decision-making. A defect in a bearing leads to the generation of impacts due to the passing of the rolling elements over the defect [10], [11]. This leads to generation of the system resonance frequency which is modulated by the cyclic fault frequencies. Several studies have shown that bearing signals exhibit cyclostationary characteristics and hence can be effectively diagnosed using an envelope analysis [12]. The use of raw bearing signals usually don’t reveal the exact bearing health conditions as valuable information related to defect periodicity and other correlations to the defects are easily masked by background noise and other unwanted signal components. Most DL-based methods don’t consider this knowledge while designing the fault diagnosis frameworks.

In this paper, we tackle the above-mentioned issue by integrating an effective cyclostationary tool known as the squared envelop spectrum (SES) into the fault diagnosis framework. SES is a powerful tool to reveal the intrinsic characteristics of a cyclostationary signal typically observed in bearings [13]. In the proposed method, first the measured bearing signals are transformed to compute their SES followed by converting them to 2D images which are then fed as inputs to a DL model. However, DL models generally require a huge amount of quality data to achieve high classification accuracy whereas the datasets in the field of machine health monitoring are generally of small sizes. Traditional approaches tackle this issue by adopting transfer learning where they leverage the information from labeled natural images to achieve classification of bearing health [14]. In this study, we adopt the pretrained AlexNet model [15] to classify 2D SES images of bearings, thereby integrating the benefits of both domain diagnosis knowledge and transfer learning. The aim of this paper is to demonstrate that SES of bearing vibration signals can be used as an input to CNN models for effective diagnosis of their health conditions.

The rest of the paper is arranged as follows. Section II discusses the preliminaries of SES analysis of bearings and pretarined CNN models followed by the introduction of the proposed DL based fault diagnosis method in Section III. Section IV presents the results of the validation analysis using a real-world bearing dataset. Finally, the paper is concluded in Section V.

# II. PRELIMINARIES

This section overviews the characteristics of bearing vibration signals and SES analysis along with providing a brief discussion on pretrained CNN models.

# A. Bearing signal and SES

The vibration signal of a localized bearing defect can be modeled as a second-order cyclostationary process as a chain of pseudo-periodic impulses [10],

$$
x ( t ) = \sum _ { i = - \infty } ^ { i = + \infty } A ( i T ) s ( t - i T - \tau ) ,
$$

where $s ( t )$ is the impulse response of the impacts that excite the system resonance, $i$ is the number of impacts, $T$ is time interval between impacts, $A ( t )$ is the cyclic modulation generated by the load distribution and $\tau$ is the randomness parameter. The cyclic modulation frequencies are unique to the fault location in the bearing and can be utilized to differentiate the signals coming from the inner race (BPFI), the outer race (BPFO) or the rolling element ball (BSF) [10]. Figure 1 illustrates typical modulation patterns for vertical load on the bearing, at the rotating shaft speed for inner race faults, and the cage speed for rolling element ball faults. The squared envelope spectrum (SES) can be utilized to reveal these modulation patterns in a bearing signal. SES has gained popularity in the field of bearing diagnostics due to its simplicity and fast computation becoming one of the most commonly used tool. SES of the bearing signal $x ( t )$ can be described as [13],

$$
\mathrm { S E S } _ { x } = | \mathrm { D F T } \{ x _ { e n v } ( t ) ^ { 2 } \} | ^ { 2 } ,
$$

where DFT is the discrete Fourier transform and $x _ { e n v } ( t )$ is the envelop signal of $x ( t )$ obtained from the analytical signal extracted using the Hilbert transform. Figure 2 shows the SES of bearing vibration signals according to the location of the defects. A clear difference can be observed in the SES based on whether the defect in present in the inner race, the outer race or the rolling element.

# B. Pretrained CNN

Training a deep CNN architecture from scratch is laborious because of the presence of large number of weights which are randomly initialized and updated based on labeled data and some loss function during the training process.

![](images/63b2defcfc9b62677fb07219635f21d950c0cde82bd560f9f4a77d4a11fcddb7.jpg)  
Fig. 1. Typical characteristics of vibration signals and their respective envelope signals due to local defects in different parts of a bearing. Reproduced from [10].

![](images/eed77a9cc105ff51a486e0a481fe43d0971f6edded2ff8fd2c5215fac62b1681.jpg)  
Fig. 2. SES of the bearing vibration signal for defect in (a) inner race, (b) outer race, and (c) rolling element.

Moreover, weight updates in a data scarce scenario give rise to the possibility of model overfitting on the training data.

Transfer learning (TL) provides a promising alternative that makes use of a pretrained deep CNN which is already trained by another dataset. It is a common practice to first train a deep CNN model on natural image datasets like ImageNet, and then fine tune them on a target dataset in a different application domain. In simple terms, TL tries to apply knowledge previously learned in a source domain $\mathcal { D } _ { s }$ to a target domain $\mathcal { D } _ { t }$ . Figure 3 shows a generic pipeline of a bearing fault diagnosis method using TL. In literature several pretrained deep CNN models for image classification are available [16]. For the classification task discussed in this paper any one of these models can be selected, however, for our analysis, AlexNet was adopted because of its relatively simple architecture.

![](images/16fc5bbdbbd59e50c3da11047ba4b744ddc3aa2cdb8a744c483db1254e0d165b.jpg)  
Fig. 3. Schematic of a bearing fault diagnosis pipeline based on fine tuning a pretrained CNN model.

![](images/c7ae04c6586b63a97f8e092df4a679c5d894529551c3555a5ca21e725852bc79.jpg)  
Fig. 4. Proposed DL based bearing fault diagnosis method.

# III. PROPOSED METHODOLOGY

In this paper, domain diagnosis knowledge of bearings in the form of transforming the bearing vibration signals into SES is combined with a pretrained deep CNN model known as AlexNet for classification of health condition states. This section discusses the proposed methodology in detail. The framework of the proposed fault diagnosis method is shown in Fig. 4. The proposed method consist of two major steps, viz., (1) transformation of the 1D vibration signal into 2D image using domain knowledge, and (2) retraining of a pretrained deep CNN model for bearing fault classification.

# A. Signal transformation

The first step in the proposed methodology is to transform the 1D bearing vibration signals. As discussed in the previous sections, the SES of the bearing signals is calculated using the formula in (2). A normalizing step is applied on the calculated SES to scale the values for different health conditions in the range of [0, 1]. The normalizing step is performed as,

$$
\mathrm { S E S } _ { x } ^ { N } = \frac { \mathrm { S E S } _ { x } - \operatorname* { m i n } ( \mathrm { S E S } _ { x } ) } { \operatorname* { m a x } ( \mathrm { S E S } _ { x } ) - \operatorname* { m i n } ( \mathrm { S E S } _ { x } ) } .
$$

The normalized SES is then converted to a 2D image by applying a simple array to 2D image conversion using the imagesc command in MATLAB. The imagesc command converts an array $\mathbf { K }$ into a 2D figure by using the full span of colors in the color map [17]. Figure 5 shows a few of the 2D images of the SES obtained for the experimental bearing dataset (described in detail in Section IV) considered in this paper. It is evident from the images that the four distinct health conditions (healthy, inner race fault, outer race fault and rolling element fault) of the bearing under observation is clearly differentiable by the observed characteristics of the SES values. A detailed description regarding the SES characteristics under different fault conditions is provided in Section II(A).

![](images/3960c0ca6e197cfe3a0e095463f6b400e36d181505aab35990457a895ac43d3a.jpg)  
Fig. 5. 2D grayscale images of SES for bearing in (a) healthy, (b) inner race fault, (c) outer race fault, and (d) rolling element ball fault conditions, respectively.

# B. Model architecture

Pretrained CNNs have previously been successfully utilized for fault diagnosis by Shao et al. [14]. In this study, a pretrained CNN called AlexNet [15] is considered for automatically classifying the 2D images of the SES. AlexNet has five convolutional (Conv) layers and three fully connected (FC) layers, as shown in Fig. 4, that have been trained on more than a million natural images from the ImageNet database. AlexNet has a total of 62,378,344 trainable parameters. In the proposed methodology, the last fully connected layer (FC8) of AlexNet, which can classify 1000 classes, is replaced with the classes of the target domain task. The other two FC layers (FC6 and FC7) and the last Conv layer (Conv5) are also set to be retrained. The weights of the other four layers are locked and transferred as it is. The detailed configuration of the AlexNet architecture is given in Table I.

This section discusses the validation of the proposed DL based fault diagnosis method with a bearing vibration signal dataset.

# A. Dataset description

The well-known Case Western Reserve University (CWRU) bearing dataset [18] was used for validation. The basic layout of the test rig is shown in Fig. 6. It consists of an electric motor, a drive shaft on which a torque transducer and encoder are mounted, and a dynamometer. For data collection, faults ranging in diameter from 0.007 to 0.028 inches were artificially seeded on the drive-end (DE) and the fan-end (FE) bearings of the electric motor using electrodischarge machining (EDM). Accelerometers were mounted on the DE and FE to measure vibration signals. A detailed description of the test-rig is provided in [18].

TABLE I DETAILED ARCHITECTURE OF ALEXNET [15]   

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Size</td><td rowspan=1 colspan=1>NumberofParameters</td></tr><tr><td rowspan=1 colspan=1>Input Image</td><td rowspan=1 colspan=1>227× 227×3</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>Convolution</td><td rowspan=1 colspan=1>55×55×96</td><td rowspan=1 colspan=1>34,944</td></tr><tr><td rowspan=1 colspan=1>Max Pooling</td><td rowspan=1 colspan=1>27×27×96</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>Convolution</td><td rowspan=1 colspan=1>27×27×256</td><td rowspan=1 colspan=1>614,656</td></tr><tr><td rowspan=1 colspan=1>Max Pooling</td><td rowspan=1 colspan=1>13×13×256</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>Convolution</td><td rowspan=1 colspan=1>13×13×384</td><td rowspan=1 colspan=1>885,120</td></tr><tr><td rowspan=1 colspan=1>Convolution</td><td rowspan=1 colspan=1>13×13×384</td><td rowspan=1 colspan=1>1,327,488</td></tr><tr><td rowspan=1 colspan=1>Convolution</td><td rowspan=1 colspan=1>13×13×256</td><td rowspan=1 colspan=1>884,992</td></tr><tr><td rowspan=1 colspan=1>Max Pooling</td><td rowspan=1 colspan=1>6×6×256</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>Fully Connected</td><td rowspan=1 colspan=1>1×1×4096</td><td rowspan=1 colspan=1>137,752,832</td></tr><tr><td rowspan=1 colspan=1>Fully Connected</td><td rowspan=1 colspan=1>1×1×4096</td><td rowspan=1 colspan=1>16,781,312</td></tr><tr><td rowspan=1 colspan=1>Fully Connected</td><td rowspan=1 colspan=1>1×1×1000</td><td rowspan=1 colspan=1>4,097,000</td></tr></table>

![](images/b39d782918342907342a7446e47910a3b807ee6b234830486bd7052064f33b8f.jpg)  
Fig. 6. CWRU bearing test-rig.

For this study, data from the DE accelerometer of 12 kHz sampling frequency is used. Data corresponding to fault diameters of 0.007 inches and 0.021 inches are only considered in this study. We considered four health conditions or classes for the classification task. The four classes are: healthy $\mathrm { ( H ) }$ , inner race fault (IF), outer race fault (OF), and rolling element ball fault (BF). We grouped the subfault types of different fault diameters together and for each health class we sampled 600 segments. This resulted in 2400 samples or images of which $7 0 \%$ samples were randomly selected for training and the rest were set for testing.

![](images/07ffd825403dd1a09fa7d7d0fb6d65cd7d77883ac111f89f813ba7827b49cff2.jpg)  
Fig. 7. Confusion matrix of the test data for the trial with highest classification accuracy.

![](images/7d93443c816a6d4636b5b36ace09f0406d2a73bec725a6dee3f75bd4b762d35c.jpg)  
Fig. 8. Visualization of the feature space of the test data using t-SNE for the trial with highest classification accuracy.

# B. Model set up

The AlexNet model retraining was carried out for 100 epochs with a learning rate of 0.0001 using a stochastic gradient descent with momentum (sgdm) optimizer. Training was carried out by allowing the last four layers to be retained and transferring the parameters of the first four layers of AlexNet as it is. The experiments have been performed using MATLAB on a computer with Apple M1 pro processor with 32 GB RAM.

# C. Results

The proposed method was used to process the CWRU dataset to solve a 4-class classification problem. Five independent trials were conducted. The proposed method achieved an average classification accuracy of $9 9 . 2 \% \pm 0 . 2 0$ . The confusion matrix and the feature visualization plot of the test data (180 samples from each class) for the trial with the highest classification percentage for the proposed framework are shown in Fig. 7 and Fig. 8, respectively, It can be observed from Fig. 7 that 1 rolling element ball fault has been misclassified as healthy, and 2 rolling element ball faults have been misclassified as inner race faults. Moreover, 1 healthy case has been misclassified as rolling element ball fault. The misclassification of some of the ball faults can be explained by the discussion provided in [18]. Smith et al., [18] observed that for the CWRU dataset ball fault cases were the most difficult to diagnose using three established bearing diagnostic techniques because of the presence of random impulse modulations. Some unexpected presence of fault frequency components, generally seen in inner race and outer race faults, were also observed in the ball fault signals due to the presence of random slip. Thus, the diagnosis results achieved with the proposed method is consistent with the observations using domain diagnosis knowledge.

# D. Comparison with other methods

In this section, the proposed method is compared with results obtained by published studies using the same CWRU dataset for solving a 4-class classification problem. Eren et al., [19] proposed a compact adaptive 1D CNN classifier that extracted features directly from the raw sensor data. They obatined an average classification accuracy of $9 3 . 2 \%$ . The proposed method is also compared with a traditional machine learning classifier, KNN that is used in combination with the transformed sensor data to achieve bearing health diagnosis [19], [20]. The detailed results are summarized in Table II. The proposed method manages to achieve an improvement of $6 \%$ as compared to the 1D CNN classifier.

TABLE II COMPARISON OF DIAGNOSIS ACCURACY WITH OTHER METHODS AVAILABLE IN LITERATURE   

<table><tr><td rowspan=1 colspan=1>Classifier</td><td rowspan=1 colspan=1>Diagnosisaccuracy</td></tr><tr><td rowspan=1 colspan=1>KNN+HOCsandWT[20]</td><td rowspan=1 colspan=1>91.2%</td></tr><tr><td rowspan=1 colspan=1>1D CNN+raw data[19]</td><td rowspan=1 colspan=1>93.2%</td></tr><tr><td rowspan=1 colspan=1>Proposed method</td><td rowspan=1 colspan=1>99.2%</td></tr></table>

# E. Diagnosis accuracy under imbalanced data

![](images/5b9b3fce31ea5fdfee3cc0120ed3eb8b1d72734e9a9fb691510e6ec2cc0e43f4.jpg)  
Fig. 9. Confusion matrix of the test data after classification under imbalanced data.

In practical industrial scenarios, data imbalance is generally observed as the machines don’t fail frequently leading to normal condition samples being more than other fault types. In order to validate the effectiveness of the proposed method under realistic industrial scenario of data imbalance, a new dataset is generated from the CWRU data. Here we still consider a total of 2400 samples, however, $5 0 \%$ of those samples are now from healthy condition, whereas the other three health states contribute the remaining $5 0 \%$ of the samples. The parameters of the CNN model is kept same as described in Section IV(B). The confusion matrix and the t-SNE based feature visualization plot are shown in Fig. 9 and Fig. 10, respectively. The proposed method achieved a diagnosis accuracy of $9 8 . 0 6 \%$ . Thus, this experiment shows that the proposed method is able to perform well even under data imbalance scenario which is quite common in real-world situations.

![](images/cc181e7678a0e550086b9ba3f27234bc5ae9a059f0f0a0f325ac9ee87a656e65.jpg)  
Fig. 10. Visualization of the feature space of the test data after classification using t-SNE under imbalanced data.

# V. CONCLUSION & FUTURE WORK

In this paper, a new deep learning based method is proposed for bearing fault diagnosis. The proposed method combines domain knowledge prevalent in bearing diagnosis and deep transfer learning to achieve an average diagnosis accuracy of $9 9 . 2 \% \pm \ : 0 . 2 0$ under balanced class samples scenario. The proposed method was also able to achieve an accuracy of $9 8 . 0 6 \%$ when tested under a data imbalance scenario. The obtained results demonstrate that integrating SES of the bearing vibration signals with pretrained deep CNN models aid in achieving excellent fault diagnosis accuracy for bearings under different fault and operating conditions.

As part of the future work, efforts will be made to validate the proposed method with datasets obtained when bearing defects occur naturally instead of seeded faults. Analysis will also be carried out to test the proposed method under fine classification scenarios where high number of health states are present.

# ACKNOWLEDGEMENT

The authors would like to acknowledge the Case Western Reserve University (CWRU) Bearing Data Center for providing the dataset for this study.

# REFERENCES

[1] M. D. Choudhury, K. Blincoe, and J. S. Dhupia, “An overview of fault diagnosis of industrial machines operating under variable speeds,” Acoustics Australia, vol. 49, no. 2, pp. 229–238, 2021.   
[2] M. D. Choudhury, L. Hong, and J. S. Dhupia, “A methodology to handle spectral smearing in gearboxes using adaptive mode decomposition and dynamic time warping,” IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1–10, 2021.   
[3] M. D. Choudhury, K. Blincoe, and J. S. Dhupia, “Deep learning based time-frequency image enhancement method for machinery health monitoring,” in 2023 IEEE/ASME International Conference on Advanced Intelligent Mechatronics (AIM). IEEE, 2023, pp. 852–857.   
[4] X. Guo, L. Chen, and C. Shen, “Hierarchical adaptive deep convolution neural network and its application to bearing fault diagnosis,” Measurement, vol. 93, pp. 490–502, 2016.   
[5] J. Zhao, S. Yang, Q. Li, Y. Liu, X. Gu, and W. Liu, “A new bearing fault diagnosis method based on signal-to-image mapping and convolutional neural network,” Measurement, vol. 176, p. 109088, 2021.   
[6] Q. Guo, Y. Li, Y. Song, D. Wang, and W. Chen, “Intelligent fault diagnosis method based on full 1-d convolutional generative adversarial network,” IEEE Transactions on Industrial Informatics, vol. 16, no. 3, pp. 2044–2053, 2020.   
[7] W. Li, X. Zhong, H. Shao, B. Cai, and X. Yang, “Multi-mode data augmentation and fault diagnosis of rotating machinery using modified acgan designed with new framework,” Advanced Engineering Informatics, vol. 52, p. 101552, 2022.   
[8] Z. Ren and E. B. Sudderth, “3d object detection with latent support surfaces,” in Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, 2018, pp. 937–946.   
[9] M. Johnson, A. Albizri, A. Harfouche, and S. Fosso-Wamba, “Integrating human knowledge into artificial intelligence for complex and ill-structured problems: Informed artificial intelligence,” International Journal of Information Management, vol. 64, p. 102479, 2022.   
[10] R. B. Randall and J. Antoni, “Rolling element bearing diagnostics—a tutorial,” Mechanical systems and signal processing, vol. 25, no. 2, pp. 485–520, 2011.   
[11] M. D. Choudhury, L. Hong, and J. S. Dhupia, “A novel tacholess order analysis method for bearings operating under time-varying speed conditions,” Measurement, vol. 186, p. 110127, 2021.   
[12] P. Borghesani, W. A. Smith, R. B. Randall, J. Antoni, M. El Badaoui, and Z. Peng, “Bearing signal models and their effect on bearing diagnostics,” Mechanical Systems and Signal Processing, vol. 174, p. 109077, 2022.   
[13] P. Borghesani, P. Pennacchi, R. Ricci, and S. Chatterton, “Testing second order cyclostationarity in the squared envelope spectrum of nonwhite vibration signals,” Mechanical Systems and Signal Processing, vol. 40, no. 1, pp. 38–55, 2013.   
[14] S. Shao, S. McAleer, R. Yan, and P. Baldi, “Highly accurate machine fault diagnosis using deep transfer learning,” IEEE Transactions on Industrial Informatics, vol. 15, no. 4, pp. 2446–2455, 2018.   
[15] A. Krizhevsky, I. Sutskever, and G. E. Hinton, “Imagenet classification with deep convolutional neural networks,” Advances in neural information processing systems, vol. 25, 2012.   
[16] B. Jena, G. K. Nayak, and S. Saxena, “Convolutional neural network and its pretrained models for image classification and object detection: A survey,” Concurrency and Computation: Practice and Experience, vol. 34, no. 6, p. e6767, 2022.   
[17] Matlab imagesc command. [Online]. Available: https://au.mathworks.com/help/matlab/ref/imagesc.html   
[18] W. A. Smith and R. B. Randall, “Rolling element bearing diagnostics using the case western reserve university data: A benchmark study,” Mechanical systems and signal processing, vol. 64, pp. 100–131, 2015.   
[19] L. Eren, T. Ince, and S. Kiranyaz, “A generic intelligent bearing fault diagnosis system using compact adaptive 1d cnn classifier,” Journal of Signal Processing Systems, vol. 91, pp. 179–189, 2019.   
[20] M. F. Yaqub, I. Gondal, and J. Kamruzzaman, “Inchoate fault detection framework: Adaptive selection of wavelet nodes and cumulant orders,” IEEE Transactions on instrumentation and Measurement, vol. 61, no. 3, pp. 685–695, 2011.
# Fault Diagnosis for Hybrid AC/DC Power System Based on Convolutional Neural Network with Transfer Learning

Chang Sun, Yifan Zuo, Jinyue Lu, Yongxiang Xia, Haicheng Tu, Chunshan Liu School of Communication Engineering, Hangzhou Dianzi University, Hangzhou, China E-mail: sunchang@hdu.edu.cn, and xiayx@hdu.edu.cn

Abstract—Deep learning methods have exhibited remarkable perforamance for fault diagnosis in power grid transmission lines. However, specific power systems often demand dedicated classifiers. Alterations to the structure of grid can negatively impact the accuracy of the previously trained models. Retraining a new model will cost a lot of time and sacrifice more economic resources. In such cases, transfer learning is able to transfer the knowledge acquired from a previous task to a new target task. Consequently, this notably decreases the training costs. In this study, a convolutional neural network (CNN) with transfer learning is implemented for fault diagnosis in AC/DC hybrid power systems with various structures. Through a series of simulations, feasibility and efficiency of this method for fault diagnosis are proved. This method also shows strong robustness in fault detection with varying fault inception angle, fault resistance, fault location, and system frequency shuffling. Moreover, the improved CNN model in this paper exhibits powerful generalization ability on test data. The aforementioned advantages illustrate the potentiality of this method for fault diagnosis in real power grid.

Index Terms—Fault diagnosis, convolutional neural network, transmission line, transfer learning.

# I. INTRODUCTION

With extensive data monitoring devices deployed in power grids, an increasing number of researchers are employing machine learning for power grid fault diagnosis with the solid data foundation. In these studies, multiple methods, such as support vector machine (SVM) [1] and $k$ -nearest neighbors (KNN) [2], exhibit exceptional classification performance [3]. However, most machine learning methods in the previous studies cannot ensure a balance between short training time and favorable generalization ability simultaneously compared to deep learning.

To address this issue, deep learning become research hotspots for fault diagnosis in power systems [4]. Xu et al. [5] proposed a fault detection method for power transmission lines based on extreme learning machine (ELM) optimized by the whale algorithm. The improved ELM method allows for rapid and easy differentiation between fault and normal data. Zhang et al. [6] used an optimized backpropagation neural network (BPNN) to process voltage and current data for fault diagnosis of electrical machine. The BPNN method can accurately classify the fault samples with reducing training time. Mirzaei et al. [7] proposed an algorithm based on deep neural networks for fault location in transmission lines with the influence of parallel flexible alternating current transmission systems (FACTS) devices. This approach achieves outstanding precision and flexibility without the need for sophisticated data transformations, such as wavelet transforms [8]. Liang et al. [9] introduced an adaptive convolutional neural network (CNN) to solve the fault line selection problem in electrical distribution systems. Fault inception angle and high fault resistance are considered in the study, which improve the generalization ability of CNN.

Multiple excellent fault diagnosis methods for a specific power grid have been proposed in previous studies. However, the structure of the network is not fixed. For the real grids, it is uncertain which lines will be added or removed in the future. When the network structure changes, the classification model applied for the previous grid cannot accurately differentiate fault data in the new network. In order to retain the fault classification performance, a new classifier must be built for the network with varying structures or parameters from the original network. Given the significant time and economic costs involved in the training process, retraining a classification model for the varied network is not a wise choice [10]. In this view, transfer learning is proposed to solve this problem due to its flexibility and efficiency [11]– [13]. This approach is able to transfer classification knowledge from the previous task to a new target task. In [13], Shakiba et al. proposed a generalized fault diagnosis method with transfer learning for transmission lines of different lengths. The classification models retrained with transferred knowledge needs less training time and still produces accurate fault diagnosis results.

Not only the fault diagnosis knowledge of transmission lines with different length can be transferred, but also the fault classification knowledge of power grids with different structures. In this paper, a method with transfer learning is proposed for the fault diagnosis of hybrid AC/DC power systems with varying constructures. This method is robust for fault data generated with multiple fault inception angles, varied fault resistances, precise fault locations and system frequency shufflings. Compared to a classifier built for a specific network, the proposed method requires less time for training and diagnosis. The method also shows great generalization ability with accurate classification results for unlearned data in test set. Consequently, the proposed method can be well applied for the fault diagnosis of actual power grid.

![](images/4d1057db8ac6beb4b5c5ced6035f8a14d60a0713f80b5e90075b2bee3a0c5e4c.jpg)  
Fig. 1. Training process of CNN model with transfer learning.

![](images/5d88a92b9bc31d993da6bb9f4713a2da8480f336793c4f725cc7078c51d66188.jpg)  
Fig. 3. AC/DC hybrid power system with nonparallel operation mode.

![](images/abf0e0bcb21e67c3dd831c26d90093759522580f2b76eda6df5dc3f58d3bd719.jpg)  
Fig. 2. AC/DC hybrid power system with parallel operation mode.

# II. FAULT DIAGNOSIS APPROACH AND DATA GENERATION

This section is divided into two parts. Basic theory of transfer learning and the presentation about the fault diagnosis approach proposed in this paper will be introduced in the first part. Settings and parameters for the data generation with the hybrid AC/DC power systems in MATLAB/Simulink [14] will be illustrated in the second part.

# A. Process of Transfer Learning

In previous studies, the training process for a classifier always starts with a randomly initialized model. The weigths of model and other model hyperparameters will be determined during the training process and manual tuning. However, transfer learning begins with a pre-trained model which contains classification knowledge from a finished training process. During the training process already completed, some data samples from the data space should be fed to the initial model and the data space is defined as source domain. After the learning process, this model can fulfill the task for prediction, classification or regression and the task is denoted as source task. For transfer learing with fine tuning, the weights of the pre-trained model, except for the feature extraction part, will be updated for a new task known as the target task. The new data fed to the model are sampled from the target domain. The transfer step saves a lot of time compared to training an initial model. Though it is also feasible to transfer the feature extraction part, the former approach is performed in this paper. Futhermore, the whole training process for CNN with transfer learning is shown in Fig. 1.

# B. Data Generation

Due to the uncertainty of structural changes, fault data from AC/DC hybrid power systems with different operation modes are generated for the simulation experiments. The operation modes can be divided into parallel operation mode and nonparallel operation mode. In this paper, both models will be developed in Matlab/Simulink platform and most parameters of the two models are consistent, only the connection of the AC transmission line and the DC transmission line is different. Both circuit diagrams can be found in Fig. 2 and Fig. 3.

Compared to the faults occurred in the DC line, faults appeared in the AC line are more complex. Therefore, the identification of short-circuit faults in AC line is the focus of this paper. Futhermore, these faults will be generated by a three-phase fault block set in the AC transmission line of hybrid AC/DC power system. The fault types include single Line-to-Ground (LG), Line-to-Line (LL), double Lineto-Ground (LLG), and all-Lines-connected (LLL) [16]. For a three-phase transmission line, the three phases are usually respectively represented by A, B and C. In Table I, these letters are used to indicate fault types. For example, AB indicates a LL fault for phase A and phase B. In addition, normal data will be generated for fault detection. During the data collection process, three-phase voltage signals, threephase current signals, zero-sequence voltage signal and zerosequence current signal will be collected for the training of fault classification model. The sampling frequency is set to $2 . 5 \ \mathrm { k H z }$ . Hence, there are 50 sample points in one period when the system frequency is $5 0 ~ \mathrm { H z }$ . When a short-circuit fault occurs at 0.02 s and cleared at $0 . 1 2 \mathrm { ~ s ~ }$ , sample collection starts from 0 s and ends at $0 . 0 4 \mathrm { ~ s ~ }$ . The collected fault data is eight time series with shape (1,100). Before used in the training of CNN, the fault data needs to be converted into a tensor of shape (10,10,8). In addition, the last dimension of tensor is the signal attribute.

To enrich the fault circumstance, five fault parameters are tuned in the simulation, i.e., fault type, fault resistance, fault inception angle, fault location and shuffling of system frequency. The specific parameter values for data generation are listed in Table I. Since these parameters are traversed in data generation, there are totaling 28,512 samples will be collected at bus 2. The whole data set is divided into training set, validation set and test set with a ratio of 7:2:1.

TABLE I TRAVERSAL PARAMETERS OF DATA SET   

<table><tr><td rowspan=1 colspan=1>Parameter Type</td><td rowspan=1 colspan=1>Parameter Value</td></tr><tr><td rowspan=1 colspan=1>Data Type</td><td rowspan=1 colspan=1>AG, BG, CG,AB,AC, BC, ABG,ACG,BCG,ABC, Noraml</td></tr><tr><td rowspan=1 colspan=1>Fault Resistance/Ω</td><td rowspan=1 colspan=1>0.01,10,50,100,150, 200</td></tr><tr><td rowspan=1 colspan=1>Fault Inception Angle/deg</td><td rowspan=1 colspan=1>0,15,30,45,60,75,90,105,120,135,150,165,180,195,210,225,240,255,270,285,300,315,330, 345</td></tr><tr><td rowspan=1 colspan=1>Fault Location/km</td><td rowspan=1 colspan=1>0.01,50,100,200,250,299.99</td></tr><tr><td rowspan=1 colspan=1>System Frequency/Hz</td><td rowspan=1 colspan=1>49.7,50,50.3</td></tr></table>

# III. SIMULATION RESULTS AND ANALYSIS

In this section, results of various comparative experiments are presented and discussed. The proposed method is compared to multiple classical approaches and a dedicated CNN trained for a specific task. Furthermore, these experiments are conducted on a computer with Windows 10. The computer equips with an 11th Gen Intel Core i7 $- 1 1 7 0 0 @ 2 . 5 0$ GHz CPU with $3 2 \mathrm { G B }$ of RAM, and an NVIDIA Geforce RTX2060 GPU. Additionally, the models are designed using TensorFlow 2.4 and Scikit-learn library.

TABLE II PERFORMANCE COMPARISON   

<table><tr><td rowspan=1 colspan=1>Method</td><td rowspan=1 colspan=1>SVM</td><td rowspan=1 colspan=1>KNN</td><td rowspan=1 colspan=1>BPNN</td><td rowspan=1 colspan=1>CNN</td><td rowspan=1 colspan=1>TL-CNN</td></tr><tr><td rowspan=1 colspan=1>Training Time/s</td><td rowspan=1 colspan=1>132.56</td><td rowspan=1 colspan=1>0.02</td><td rowspan=1 colspan=1>93.49</td><td rowspan=1 colspan=1>87.60</td><td rowspan=1 colspan=1>88.65</td></tr><tr><td rowspan=1 colspan=1>Diagnosis Time/s</td><td rowspan=1 colspan=1>252.95</td><td rowspan=1 colspan=1>21.93</td><td rowspan=1 colspan=1>1.09</td><td rowspan=1 colspan=1>0.15</td><td rowspan=1 colspan=1>0.16</td></tr><tr><td rowspan=1 colspan=1>TrainingAccuracy</td><td rowspan=1 colspan=1>83.93%</td><td rowspan=1 colspan=1>81.13%</td><td rowspan=1 colspan=1>93.47%</td><td rowspan=1 colspan=1>99.84%</td><td rowspan=1 colspan=1>99.37%</td></tr><tr><td rowspan=1 colspan=1> Testing Accuracy</td><td rowspan=1 colspan=1>79.97%</td><td rowspan=1 colspan=1>56.54%</td><td rowspan=1 colspan=1>92.58%</td><td rowspan=1 colspan=1>98.00%</td><td rowspan=1 colspan=1>98.69%</td></tr></table>

For the parameters of AC/DC hybrid power system with parallel operation mode, a 1000 MW DC interconnection is utilized to transmit power from a $5 0 ~ \mathrm { H z }$ , $5 0 0 ~ \mathrm { k V } ,$ , 5000 MVA power source to a $5 0 ~ \mathrm { H z }$ , $3 4 5 \ \mathrm { k V } .$ , 10,000 MVA grid. The DC line length spans $3 0 0 ~ \mathrm { k m }$ with a line resistance of 0.015 $\Omega / \mathrm { k m }$ , a line inductance of $0 . 7 9 2 ~ \mathrm { m H / k m }$ , and a line capacity of $1 4 . 4 ~ \mathrm { n F / k m }$ . As for the AC line of the hybrid AC/DC power system, the line length spans $3 0 0 ~ \mathrm { k m }$ with a line resistance of $0 . 0 1 2 7 3 \Omega / \mathrm { k m }$ , a line inductance of $0 . 9 3 3 7 ~ \mathrm { m H / k m }$ , and a line capacity of $1 2 . 7 4 ~ \mathrm { n F / k m }$ . These parameters are used for the generation and acquisition of fault and normal data. As for necessary data preprocessing, voltage data and current data generated in Matlab/Simulink are normalized separately utilizing min-max normalization [15]. The formulation for min-max normalization can be represented as the following equation:

$$
x _ { n o r m } = \frac { x - m i n ( x ) } { m a x ( x ) - m i n ( x ) }
$$

and $x$ represents data should be normalized with its minimum value $x _ { m i n }$ and maximum value $x _ { m a x }$ . In the comparative experiments, all of the classifiers are trained with the same training set and evaluated with the same test set. Besides, CNN with transfer learning is denoted as TL-CNN in the table. For the fairness of performance comparisons, hyperparameters of TL-CNN are kept the same as the dedicated CNN, where the batch size is 64, the learning rate is 0.0001, and the optimizer is Adam optimizer. For the stable classification performance, twenty groups of comparison experiments are conducted for different models. The average experiment results are displayed in Table II. For TL-CNN in Table II, classification knowledge is transferred to the fault diagnosis for a parallel AC/DC hybrid power system from a nonparallel system. Furthermore, the entire training process of TL-CNN is organized as follow.

• An initial CNN model will be trained for 30 epochs using data generated from the nonparallel AC/DC hybrid power system.   
• The parameters of the feature extraction layers of the CNN model are frozen, and only the parameters of the fully connected layers can be trained.   
• Train the fully connected layers of the trained CNN for another 20 epochs utilizing the data from the parallel AC/DC hybrid power system.

For the methods in Table II, SVM costs the longest training and diagnosis time while KNN costs the shortest training time, and they are not accurate. BPNN is more accurate than SVM and KNN but less effective than CNN and TL-CNN. For comparison with TL-CNN, a dedicated CNN model is trained with data from the parallel AC/DC hybrid power system for 50 epochs. The simulation results in Table II show that CNN and TL-CNN both have high accuracy for rapid fault diagnosis with similar training time. Actually, the average training time for TL-CNN in 20 epochs is $3 6 . 2 2 \mathrm { ~ s ~ }$ , the training time in Table II appends the training time for source task. Hence, TL-CNN and CNN have the same effect in classification and TL-CNN needs less training time. The reason for this result is that the freezing of some model layers reduces the number of parameters need to be trained. Moreover, since the number of samples in the test set is 2,860, the average fault diagnosis time per sample is $0 . 0 5 ~ \mathrm { { m s } }$ which will facilitate fast and accurate fault elimination for real power grids.

Due to the uncertainty of the structural changes, an extra TL-CNN model with exchanged source task and target task is trained to compare with the TL-CNN in Table II. The results of training and validation accuracy curves for different TL-CNNs are shown in Fig. 4(a) and Fig. 4(b) respectively. In addition, the training process of a TL-CNN comes from experiments for Table II is shown in Fig. 4(a). The source task and target task of TL-CNN for Fig. 4(b) is reversed compared to the TL-CNN for Fig. 4(a). The results prove that the proposed method is applicable for fault classification of AC/DC hybrid power grids with different structural changes.

TABLE III PERFORMACE EVALUATION PARAMETERS   

<table><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1>Accuracy</td><td rowspan=1 colspan=1>Precision</td><td rowspan=1 colspan=1>Recall</td><td rowspan=1 colspan=1>F1 Score</td></tr><tr><td rowspan=1 colspan=1>Normal</td><td rowspan=1 colspan=1>99.86%</td><td rowspan=1 colspan=1>98.48%</td><td rowspan=1 colspan=1>100%</td><td rowspan=1 colspan=1>99.24%</td></tr><tr><td rowspan=1 colspan=1>Fault</td><td rowspan=1 colspan=1>99.58%</td><td rowspan=1 colspan=1>97.86%</td><td rowspan=1 colspan=1>97.65%</td><td rowspan=1 colspan=1>97.73%</td></tr></table>

![](images/eca023a23325c4a3571583df9c02b73a501f6e2055827a3a154fb64282c24829.jpg)  
Fig. 4. Training and validation accuracy of TL-CNNs. (a) Knowledge is transferred from the nonparallel system to the parallel system. (b) Knowledge is transferred from the parallel system to the nonparallel system.

and other short-circuit faults data are regarded as negative samples. The average calculation for the other fault data is given in the second row. For parameter calculation of a single fault type, samples of the fault are considered positive while samples of the other classes are considered negative. Besides, the calculation formulas are defined as follows:

$$
A c c u r a c y = { \frac { T P + T N } { T P + T N + F P + F N } }
$$

$$
P r e c i s i o n = \frac { T P } { T P + F P }
$$

$$
R e c a l l = { \frac { T P } { T P + F N } }
$$

$$
F 1 ~ S c o r e = 2 \times \frac { R e c a l l \times P r e c i s i o n } { R e c a l l + P r e c i s i o n }
$$

![](images/df323b7e4fce7f38ff9a2454e6d4c256d088ef7d0b3f848b4489ecac869f7217.jpg)  
Fig. 5. Confusion matrix for prediction results of test set.

where TP and TN denote positive and negative samples of correct predictions, respectively, while FP and FN are negative and positive samples of incorrect predictions. The results in Table III show that TL-CNN classifies normal samples better than fault samples. The high precision in the second row implies a low probability of misclassifying fault data as normal and reduces false alarms. High recall minimizes the risk from undetected faults and indicates the classification reliability. These indices confirm the superiority of TL-CNN for fault diagnosis of AC/DC hybrid power systems.

# IV. CONCLUSION

In Fig. 4(a), there is a significant drop in both the training and validation accuracy curves at the 31st epoch when the CNN is applied for the target task. It is trained with unlearned data from target domain at that epoch. As the training process continues, only parameters of the fully connected layers of CNN can be modified, which makes the model more applicable for the target classification task. For data in test set, the model shows a high prediction accuracy of $9 7 . 8 6 \%$ , which examines the prominent generaliztion ability of TL-CNN. Moreover, the specific classification results of test set are shown as a confusion matrix in Fig. 5.

Further, several evaluation parameters are calculated in Table III to analyze the prediction results shown in Fig. 5. In the calculations, normal data are selected as positive samples

In this paper, a fine tuned CNN model employing transfer learning is introduced to solve the fault classification problem in AC/DC hybrid power systems with different operation modes. Various comparison experiments prove that the method proposed in this paper presents the following advangtages.

• The classification results are robust and independent of fault inception angle, fault resistance, fault location, and system frequency shuffling.   
Compared to classification models and dedicated CNN, the proposed method can achieve high accuracy with less computational resources and short training time.   
• Compared to classification models which can only be applied to a specific power system, the proposed method is more flexible and better adapted to the evolving real power grid.

As a possible future work, it will be practical to study CNN with transfer learning for the fault diagnosis of more complex power systems.

# V. ACKNOWLEDGMENT

This work was supported by the Science and Technology Project of State Grid Corporation of China (Research on system situation prediction and evaluation technology based on non-ideal massive operation data) under Grant SGJSWX00KJJS220847.

# REFERENCES

[1] W. Hu et al., “Real-time transient stability assessment in power system based on improved SVM,” Journal of Modern Power Systems and Clean Energy, vol. 7, no. 1, pp. 26–37, January 2019.   
[2] L. Cai, N. F. Thornhill, S. Kuenzel, and B. C. Pal, “Wide-area monitoring of power systems using principal component analysis and $k$ -nearest neighbor analysis,” IEEE Transactions on Power Systems, vol. 33, no. 5, pp. 4913–4923, September 2018.   
[3] F. M. Shakiba, S. M. Azizi, M. Zhou, and A. Abusorrah, “Application of machine learning methods in fault detection and classification of power transmission lines: a survey,” Artificial Intelligence Review, vol. 56, no. 7, pp. 5799–5836, July 2023.   
[4] M. Khodayar, G. Liu, J. Wang and M. E. Khodayar, “Deep learning in power systems research: a review,” CSEE Journal of Power and Energy Systems, vol. 7, no. 2, pp. 209–220, March 2021.   
[5] F. Xu, Y. Liu, and L. Wang, “An improved ELM-WOA–based fault diagnosis for electric power,” Frontiers in Energy Research, vol. 11, p. 1135741, February 2023.   
[6] P. Zhang, Z. Cui, Y. Wang, and S. Ding, “Application of BPNN optimized by chaotic adaptive gravity search and particle swarm optimization algorithms for fault diagnosis of electrical machine drive system,” Electrical Engineering, vol. 104, no. 2, pp. 819–831, April 2022.   
[7] M. Mirzaei, B. Vahidi and S. H. Hosseinian, “Accurate fault location and faulted section determination based on deep learning for a parallel-compensated three-terminal transmission line,” IET Generation, Transmission and Distribution, vol. 13, no. 13, pp. 2770–2778, May 2019.   
[8] T. S. Abdelgayed, W. G. Morsi and T. S. Sidhu, “Fault detection and classification based on co-training of semisupervised machine learning,” IEEE Transactions on Industrial Electronics, vol. 65, no. 2, pp. 1595– 1605, February 2018.   
[9] J. Liang, T. Jing, H. Niu and J. Wang, “Two-terminal fault location method of distribution network based on adaptive convolution neural network,” IEEE Access, vol. 8, pp. 54035–54043, March 2020.   
[10] F. Zhuang et al., “A comprehensive survey on transfer learning,” Proceedings of the IEEE, vol. 109, no. 1, pp. 43–76, January 2021.   
[11] C. Ren, Y. Xu, B. Dai, and R. Zhang, “An integrated transfer learning method for power system dynamic security assessment of unlearned faults with missing data,” IEEE Transactions on Power Systems, vol. 36, no. 5, pp. 4856–4859, September 2021.   
[12] A. Abbas, M. M. Abdelsamea and M. M. Gaber, “4S-DT: self-supervised super sample decomposition for transfer learning with application to COVID-19 detection,” IEEE Transactions on Neural Networks and Learning Systems, vol. 32, no. 7, pp. 2798–2808, July 2021.   
[13] F. M. Shakiba, M. Shojaee, S. M. Azizi, M. C. Zhou, “Generalized fault diagnosis method of transmission lines using transfer learning technique,” Neurocomputing, vol. 500, pp. 556–566, May 2022.   
[14] K. Zhao and L. Shi, “Application of deep neural networks for fault diagnosis in a hybrid AC/DC power system,” The 16th IET International Conference on AC and DC Power Transmission (ACDC 2020), Online Conference, pp. 903–908, July 2020.   
[15] M. Xiang, J. Yu, Z. Yang, Y. Yang, H. Yu, and H. He, “Probabilistic power flow with topology changes based on deep neural network,” International Journal of Electrical Power and Energy Systems, vol. 117, p. 105650, May 2020.   
[16] H. G. Liang, C. Zuo, and W. M. Wei, “Detection and evaluation method of transmission line defects based on deep learning,” IEEE Access, vol. 8, pp. 38448–38458, February 2020.
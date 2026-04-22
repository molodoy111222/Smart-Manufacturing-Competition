# research-project

- domain: 
- problem_statement: 
- writing_goal: (not set)

## Initial Idea

# Enhanced Meta-transfer Learning for Few-shot Fault Diagnosis of Bearings with Variable Conditions



1st Xindi Wang College of Automation Nanjing University of Aeronautics and Astronautic Nanjing, Jiangsu, China wangxindi@nuaa.edu.cn



2nd Bin Jiang College of Automation Nanjing University of Aeronautics and Astronautic Nanjing, Jiangsu, China binjiang@nuaa.edu.cn



$3 ^ { \mathrm { r d } }$ Lingfei Xiao College of Energy and Power Nanjing University of Aeronautics and Astronautic Nanjing, Jiangsu, China lfxiao@nuaa.edu.cn



4th Leiming Ma College of Automation Nanjing University of Aeronautics and Astronautic Nanjing, Jiangsu, China maleiming@nuaa.edu.cn



Abstract—The transfer learning method performs better than conventional deep learning when dealing with the few-shot diagnosis situation where obtaining the true bearing defect signal is challenging. In order to leverage transfer learning to overcome the few-shot challenge of variable-condition bearing failure diagnosis, we propose the few-shot fault diagnosis approach based on enhanced meta-transfer learning. First, the network parameters are optimized based on a meta-learner. Second, a meta-learningbased transfer network model is constructed, combined with domain-adaptive methods to obtain a meta-learner with strong generalization ability. Meanwhile, the channel attention module is applied to the feature layer to strengthen the model’s feature expression ability. The proposed method Take advantage of the limited fault feature on small-sample data, while avoiding overfitting and improving the generalization ability. The performance of the proposed approach is verified on the fault data from the low-speed dynamic balance test bench. The consequences indicate that the diagnosis approach based on meta-transfer learning can accurately classify the bearing failures under variable conditions. Contrasted to other approaches, the proposed approaches possess better accuracy and generalization capability.



Index Terms—meta learning, transfer learning, few-shot learning, bearing fault diagnosis



# I. INTRODUCTION



Aero-engine bearings are one of the core components of an aeroengine, and they directly affect the performance and safety of the engine. If the bearing fails, it may cause the engine to fail or even explode, which poses a great threat to flight safety. Therefore, it is very necessary to diagnose bearing faults accurately and timely. However, due to the complex working environment, strong signal interference, and various types of faults, the fault diagnosis of aero-engine bearings still faces problems such as the scarcity of fault samples and the poor quality of fault signal [1]. Modern intelligent fault diagnosis combines deep learning technology to solve few-shot fault diagnosis problems, and has achieved excellent results in various mechanical diagnostic tasks. Zhang Ansi et al. [2] proposed a Siamese neural network diagnosis framework for rolling bearing few-shot fault, and verified the model performance on the CWRU dataset. Zhang Tianci et al. [3] proposed a prior-knowledge enhanced self-supervised feature extraction method, and verified the feasibility of the proposed method through mechanical simulation fault diagnosis experiments.



Recently, transfer learning has become one of the mainstream development trends of deep diagnostic methods due to its high efficiency. Different from common deep neural network methods [4], transfer learning aims to use prior knowledge in related fields to enhance the effectiveness and speed of target tasks. This type of method provides a good solution for few-shot problems. Considering few-shot diagnosis, Xing Saibo et al. [5] constructed an adaptive multiclassifier transfer learning paradigm (AKTME) for continuous feature learning system. Experiments have verified that the model has extremely high diagnostic accuracy. Wu Jingyao et al. [6] built a meta-learning-based few-shot transfer diagnosis approach, and verified the algorithm effectiveness for diagnosis tasks of rotating machinery under variable conditions. For the small-sample problem and multi-label qualities of singlepoint failures, Yu Chongchong et al. [7] presented a rolling bearing fault detection approach based on time-frequency feature matrices and multi-label convolutional neural networks with meta-learning. Lu Na et al. [8] introduced MK-MMD into the feature extraction layer with different trade-off parameters to achieve efficient domain feature transfer of different feature attributes, which significantly improved the accuracy of model diagnosis. Hu Yao et al. [9] improved the capability of the diagnostic model by applying self-attention mechanism to reduce the global feature variance.



However, the existing transfer diagnosis algorithms have low tolerance to the source domain, poor generalization ability of the source domain network, weak correlation of source domain data or insufficient data volume will have a negative impact on the transfer results. Considering the few-shot bearing fault diagnosis problem under variable conditions, the metalearning-based transfer diagnosis network is used to extract deep shared features and complete the diagnosis task. This method effectively improves the few-shot diagnostic accuracy, greatly reducing the probability of over-fitting phenomenon and improving the efficiency of fault diagnosis.



# II. META-TRANSFER LEARNING THEORY



# A. Meta-learning principle



Compared with general transfer learning method, metalearning is a more general model that centers on the acquisition of meta-knowledge. Meta-knowledge is defined as the general knowledge concerning a series of tasks, which has a very powerful representation ability to be generalized to more tasks [10].



Meta-learning assumes that M source tasks can be sampled from the task distribution $p ( T )$ , indicated as $\begin{array} { r l } { T _ { s o u r c e } } & { { } = } \end{array}$ $\left\{ \left( T _ { s o u r c e } ^ { t r a i n } , T _ { s o u r c e } ^ { v a l } \right) _ { , } ^ { ( i ) } \right\} _ { i = 1 } ^ { M }$ , two of which represent the training set and verification set on a certain task, which are usually called support sets and query set in meta-learning.



Based on the current hypothesis, a meta-learner is learned from $M$ source tasks via meta-training. For each source task, meta-training consists of two optimization sections. The first section is basic learning, which updates the parameters of the base learner by cross-entropy loss. The second section focuses on feed-forward testing on query dataset, which update the parameters of the meta-learner using the test loss .



Specifically, given a source task $T _ { s o u r c e } \in p ( T )$ , the base learner $\theta _ { T }$ uses the support dataset $T _ { s o u r c e } ^ { t r a i n }$ and the corresponding loss $L _ { T } \left( \theta _ { T } , T _ { s o u r c e } ^ { t r a i n } \right)$ sourceto obtain the final parameter . At this point, the meta-learner is optimized with the query set loss $L _ { T } \left( \tilde { \theta } _ { T } , T _ { s o u r c e } ^ { v a l } \right)$ . After carrying out all source tasks with formed by the query set loss nLT ˜θT , T valsourceoTsource∈p(T )



# B. Meta-transfer network



Transfer learning (TL) can be broadly defined as using existing knowledge, models, and structures (called source domains) to achieve learning tasks on target domain data [11]. It can be subdivided into sample weight transfer, feature transformation transfer, model pre-training transfer, etc. Model-based transfer learning refers to the transfer of the structure or parameters of the network model obtained by source domain data training. Among them, the pre-train & fine-tune paradigm is the most widely used method. The principle is that after training a network with great generalization performance in the source domain, the network is fine-tuned on the target domain data to adapt to the new task, as shown in Fig. 1. In the transfer network based on meta-learning, firstly, the whole training set is used to pre-train the Deep Neural Network (DNN) model, and secondly, the model parameters are continuously optimized through meta-training, and the classifier is finetuned. Before testing on the target domain test set, it is still necessary to use the target domain training set (called verification data set) for classifier fine-tuning.



![](images/fcd759bc26838c6950f731ab7387aa65b70de81bba191599718fa6aa71c226b2.jpg)  

Fig. 1. Fine-tune Schematic diagram



The optimization process of the weight transformation parameters in the meta-training stage is shown in Fig. 2. Given a task $T$ , optimize the current base learner $\theta ^ { \prime }$ by gradient descent according to the $T _ { s o u r c e } ^ { t r a i n }$ training loss as



$$

\theta ^ { \prime } \gets \theta - \beta \nabla _ { \theta } L _ { T _ { s o u r c e } ^ { t r a i n } } \left( [ \Theta ; \theta ] , \Phi _ { S _ { \{ 1 , 2 \} } } \right)

$$



where, $\Theta$ represents the feature extractor, $\beta$ represents the optimization coefficient, $L _ { T } \left( \bullet \right)$ represents the empirical loss function on the task $T$ , $\theta$ and $\Phi _ { S _ { \{ 1 , 2 \} } }$ represent the classifier and weight transformation parameters generated in the last iteration. Second, the weight transformation parameters $\Phi _ { S _ { i } }$ are updated by the $T _ { s o u r c e } ^ { t e s t }$ test loss as



$$

\Phi _ { S _ { i } } \gets \Phi _ { S _ { i } } - \gamma \nabla _ { \Phi _ { S _ { i } } } L _ { T _ { s o u r c e } ^ { t e s t } } \left( [ \Theta ; \theta ^ { \prime } ] , \Phi _ { S _ { \{ 1 , 2 \} } } \right)

$$



where, $\gamma$ represents the learning rate. At the same time, the learner is updated with the same learning rate $\gamma$ as



$$

\theta \gets \theta - \gamma \nabla _ { \theta } L _ { T _ { s o u r c e } ^ { t e s t } } \left( [ \Theta ; \theta ^ { \prime } ] , \Phi _ { S _ { \{ 1 , 2 \} } } \right)

$$



At this point, an iterative optimization is completed. Through continuous iterative optimization, the optimized neural network weight coefficients are finally obtained as



$$

S S \left( X ; W ; b ; \Phi _ { S _ { \left\{ 1 , 2 \right\} } } \right) = \left( W \otimes \Phi _ { S _ { 1 } } \right) X + \left( b + \Phi _ { S _ { 2 } } \right)

$$



where, $X$ represents the network input, $W$ and $b$ represent the weight and bias of the neural network before optimization.



![](images/1ce0fe5f245381d2a44dc19c9f2d3c8e6ed9f0eb553684f3a0fa4aba2c9789cd.jpg)  

Fig. 2. Schematic diagram of meta-training parameters optimization



This method starts from the strong initialization of DNN training, which can improve the rapidity of network convergence. At the same time, it does not change the training parameters of DNN on a large scale, thus avoiding the “catastrophic forgetting” problem that occurs when learning a specific task. In addition, the lightweight network weight transformation can avoid the occurrence of over-fitting problems.



# III. BEARING FAULT TRANSFER DIAGNOSIS METHOD ON THE BASIS OF META-LEARNING



Utilizing the advantages of the DNN model to mine deeplevel features of data, DNN is used for fault diagnosis transfer learning feature extraction, and thus a bearing fault diagnosis method on the basis of meta-transfer learning is proposed. The fault diagnosis model is displayed in Fig. 3. The fault diagnosis model based on meta-learning deep transfer learning mainly consists of three parts: deep feature extraction network, metalearning transfer network and feature classifier. Firstly, the source domain training set is used to pre-train the DNN model to obtain the initial deep network weights. Secondly, domain invariant features are further analyzed based on meta-learning to enhance the generalization performance of meta-learners. Moreover, a module for the channel-attention is introduced to enhance the feature expression of effective information. Considering the data characteristics of the target domain, the domain adaptive method is used in the network fine-tuning stage to reduce the gap in feature distribution between the source domain and the target domain. Finally, after extracting domain-invariant features, the meta-learner obtained by training in the source domain is used for fault diagnosis in the target domain.



![](images/70ed0ff8942305835bc5007b0fb520dccaf7a08e20d10907d50babb53d271d71.jpg)  

Fig. 3. Algorithm architecture of bearing fault transfer diagnosis on the basis of meta-learning



# A. Domain Adaption (DA) method



The characteristic distribution of bearing normal data and fault data exists difference. Therefore, a domain adaptive method needs to be introduced during the model fine-tuning to reduce the domain gap. The maximum mean discrepancy (MMD) is a non-parametric distance measure, which is used to measure the distribution difference between two datasets. MMD is a common loss function for transfer learning, which is mainly used to measure the distance between two distributions that are different, but related to each other. According to domain adaptation theory, the distributed distance MMD between source domain $X _ { S }$ and target domain $X _ { T }$ is defined as



$$

\mathrm { M M D } ( X _ { S } , X _ { T } ) =   | \begin{array} { l } { \frac { 1 } { | X _ { S } | } \displaystyle \sum _ { x _ { s } \in X _ { S } } \phi ( x _ { s } ) } \\ { - \frac { 1 } { | X _ { T } | } \displaystyle \sum _ { x _ { t } \in X _ { T } } \phi ( x _ { t } ) } \end{array} | | _ { H }

$$



where $\phi ( \bullet )$ represents the mapping, which is used to map the original variable into the regenerated kernel Hilbert space. The loss function of the source domain is modified to consider the error of the target domain, and the distance constraint among the source domain and the target domain is added to the model. Determine the loss function as [12]



$$

L = L _ { c } ( X _ { L } , y ) + \lambda \mathrm { M M D } ^ { 2 } ( X _ { S } , X _ { T } )

$$



where $L _ { c } ( X _ { L } , y )$ represents the classification loss on the labeled data $X _ { L }$ and its label $y$ , $\mathrm { M M D } ( X _ { S } , X _ { T } )$ represents the interval between the source domain data $X _ { S }$ and the target domain data $X _ { T }$ , and the hyperparameter $\lambda$ determines the desired confusion domain strength, typically $\lambda = 0 . 2 5$ . The classification loss term can guarantee the classification ability of the model, and the MMD loss term can reduction of the difference in the distribution of different domain features and improve the similarity and invariance of domain features. Using domain adaptive methods to optimize model parameters can further enhance model transfer performance.



# B. Channel Attention Mechanism



The attention module is a resource allocation scheme that allocates computational resources to more important tasks and solves the problem of information overload when computational resources are limited [13]. For the bearing fault diagnosis network whose input sample type is a time-frequency graph, the importance of each channel of the initial input sample is not the same. For example, in the three channels of the RGB image, the fault information is more displayed in the red high-intensity area. The diagnostic network uses the channel attention mechanism to focus on certain feature channels with more effective information. The main process of the channel attention mechanism [14] is as follows.



First, convolution kernels of different sizes are used to convolve the same input $X$ to obtain multiple feature maps. For purpose of reduce the amount of calculation, the convolution operation uses the “hole convolution” of the smaller convolution kernel to obtain a large convolution kernel, which can obtain a larger receptive field without increasing the amount of calculation. Secondly, all the feature maps are superimposed, and the global average of the pooling operation is used to finish the compression of the feature map s in the spatial dimension to receive the global receptive field.



$$

U = \tilde { U } + \hat { U }

$$



$$

s = \mathcal { F } _ { g p } ( U ) = \frac { 1 } { H \times W } \sum _ { i = 1 } ^ { H } \sum _ { j = 1 } ^ { W } U ( i , j )

$$



Then, employ FC & BN & ReLU operation on $s$ to obtain feature code $z$



$$

z = \mathcal { F } _ { f c } ( s ) = \delta ( \beta ( W _ { s } ) )

$$



Attention normalization transformation is used to capture the relationship between the feature maps of each convolution kernel as



$$

a _ { c } = \frac { e ^ { A _ { c } z } } { e ^ { A _ { c } z } + e ^ { B _ { c } z } } , b _ { c } = \frac { e ^ { B _ { c } z } } { e ^ { A _ { c } z } + e ^ { B _ { c } z } }

$$



In the end, output feature map $V$ is obtained by weighted summation as



$$

V _ { c } = a _ { c } \tilde { U } _ { c } + b _ { c } \hat { U } _ { c }

$$



C. Bearing failure diagnosis process on the basis of metatransfer learning



The specific steps of the fault diagnosing method proposed in this article are the follows:



a) Data processing: The vibration signals at both ends of the bearing test platform are collected by sensors, and preprocessing operations such as data denoising and timefrequency domain conversion are performed respectively. The comparative bearing end signal is taken as the source domain data set, and the experimental bearing end signal is taken as the target domain data set. After the dataset is constructed, it is divided into training set, verification set and test set. The onedimensional vibration signal is randomly sampled to obtain a $5 1 2 0 0 \times 1$ slice, and then a $1 2 8 \times 1 2 8$ two-dimensional timefrequency image is obtained through STFT transformation as the network input sample.



b) Model training: Initialize the parameters of the diagnosis model that are to be trained, and set the learning rate $\gamma$ . Feed the source domain training set $T _ { s o u r c e } ^ { t r a i n }$ and the target domain training set After the initial trai $T _ { t a r } ^ { t r a i n }$ for DNN initial parameter training. completed, the source domain and target domain training data are used as input again, and the shared features are further extracted through meta-training to complete the construction of the migration diagnosis model.



c) Fault classification: . The target domain test set $T _ { t a r } ^ { t e s t }$ is input to the final trained model to exam the performance of the diagnosis model. Facing the fault data under different conditions, the model can effectively identify the fault type and return predicted health status.



# IV. META-TRANSFER NETWORK DIAGNOSIS EXPERIMENT FOR BEARING FAULTS UNDER VARIABLE CONDITIONS



# A. Dataset introduction and experiment setup



For verification purposes, the proposed model is applied to the low-speed dynamic balance bearing experimental platform, as shown in Fig. 4. Both ends of the shaft of the test platform are equipped with faulty bearings (experimental bearings) and normal bearings of the same type (comparison bearings). Both ends are equipped with 3-channel data recorders, the sampling frequency $f = 5 1 2 0 0 H z$ . The experimental bearing data set contains three types of faults: normal state and outer ring fault, inner ring fault, and rolling element fault. The bearing fault size includes 1mm, $2 \mathrm { m m }$ , and $3 \mathrm { m m }$ . In summary, there are 10 different health states. In the data acquisition test, 3 different working conditions were set according to the different speed states: $1 5 0 0 \mathrm { r p m }$ , 1500-2500rpm, 2500rpm, and all health status data were collected in each working condition. Finally, a total of 30 types of signals were obtained.



Through data preprocessing, 30 experimental bearing data sets and 30 comparative bearing data sets were obtained, and each data set included 64 time-frequency image samples. In the diagnostic test, 30 types of comparative bearing data sets are used as the source domain training set, and several types of data sets are randomly selected from the 30 types of fault states as the target domain training set and test set. Set Batchsize $_ { = 6 4 }$ , learning rate $\gamma = 0 . 0 0 1$ , iteration number Epoch $= 2 0 0$ .



![](images/ea9d0de138b44f3ca5502a8567755fd02ffdaf66f276f3703620bd42098bb1a8.jpg)  

Fig. 4. Low-speed dynamic balance bearing test bench



# B. Experimental results and analysis



In order to take full advantage of the benefits of the deep neural network on the basis of ensuring the integrity of the data information, the time-frequency diagram of the vibration signal is extracted as the network input sample, and the conversion process is displayed in Fig. 5.



![](images/1ccec2e4174339b4959f64cc680df196f81a58f840a9193ecb266b351789a971.jpg)  

Fig. 5. Data sample generation



The time-frequency diagram of the signal domain comparison signal and the time-frequency diagram of the target domain experimental signal are respectively obtained, as displayed in Fig. 6. It will be seen that the comparison signal and the experimental signal are not consistent, and the signal characteristics are difficult to distinguish. Therefore, the migration diagnosis algorithm on the basis of meta-learning is used to transfer the two types of bearing fault signals in a variety of working conditions, with the comparison signal as the source domain and the experimental signal as the target domain, aiming to use the fault characteristics of the comparison signal to diagnose the fault corresponding to the experimental signal.



![](images/d8d3f8dcdfbf206ec6a8089a76d1c6960ddb270850beb708f5f4b8bf9eda321a.jpg)  

Fig. 6. Low-speed dynamic balance bearing test bench



The data set includes a total of 30 types of faults, where $T _ { s o u r c e } ^ { t r a i n }$ e includes all comparative bearing data, T traitar includes 15 types of experimental bearing data, $T _ { t a r } ^ { t e s t }$ includes the remaining 15 types of experimental bearing data. The transfer diagnosis network only takes 10 shot samples for each type in the training phase of the target domain. The specific description of the experimental data is displayed in Table I, and the test results are displayed in Fig. 7. It can be seen that the algorithm has a high diagnostic accuracy. When there are many types of detected data at the same time, the amount of misclassified samples is far lower than the amount of correct samples. Moreover, the algorithm has good diagnostic accuracy and stability, and there is no phenomenon that the misclassification rate of certain two types of faults is substantially more than that of other types because of the similarity of two types of faults. In summary, the transfer diagnosis network performs excellent.



For further verification of the effect of the process algorithm, we used other transfer learning algorithms to diagnose the same data set, and selected 3 types of faults, 10 types of faults and 15 types of faults for experiments. The results appear in the Table II. For the bearing fault diagnosis of the same equipment under various conditions, the proposal method has a higher degree of accuracy than other algorithms, and its applicability to multi-category discrimination is better than other methods.



# V. CONCLUSION



Facing the problem that the real bearing fault signals are difficult to collect on a large scale, this paper proposes a few-shot fault diagnosis method for bearings with variable conditions based on meta-transfer learning. The method mainly includes the following measures:



a) Aiming at the optimization problem of transfer network parameters, a meta-learner parameter optimization method is designed based on the basic principles of metalearning.   

b) Construct a transfer network model based on metalearning, deepen the learning of domain-invariant features through source task learning, and introduce domain adaptive methods to enhance the generalization ability of meta-learners.   

c) Introduce the channel-based attention module in the feature layer to strengthen the feature expression ability.



TABLE I DATA DESCRIPTION   



<table><tr><td>Bearingspeed (rpm)</td><td>Fault type</td><td>Fault size (mm)</td><td>Label</td></tr><tr><td rowspan="9">1500</td><td rowspan="2">Inner ring fault</td><td>1</td><td>I1A</td></tr><tr><td>2</td><td>I2A</td></tr><tr><td rowspan="3">Outer ring fault</td><td>3</td><td>I3A</td></tr><tr><td>1</td><td>01A</td></tr><tr><td>2</td><td>02A</td></tr><tr><td rowspan="9">Roller fault</td><td>3</td><td>03A</td></tr><tr><td>1</td><td>R1A</td></tr><tr><td>2</td><td>R2A</td></tr><tr><td>3</td><td>R3A NA</td></tr><tr><td rowspan="2">Normal</td><td>/</td></tr><tr><td>1 I1B</td></tr><tr><td>Inner ring fault 2 3</td><td>I2B</td></tr><tr><td></td><td>I3B O1B</td></tr><tr><td rowspan="3">Outer ring fault</td><td>1</td><td>O2B</td></tr><tr><td>2</td><td></td></tr><tr><td>1</td><td>R1B</td></tr><tr><td rowspan="12">Roller fault</td><td>3</td><td>O3B</td></tr><tr><td rowspan="2">Roller fault</td><td>2</td><td>R2B</td></tr><tr><td>3</td><td>R3B</td></tr><tr><td rowspan="2">Normal</td><td>/</td><td>NB</td></tr><tr><td>1</td><td>I1C</td></tr><tr><td rowspan="3">Inner ring fault</td><td>2</td><td>I2C</td></tr><tr><td>3</td><td>I3C</td></tr><tr><td>1</td><td>01C</td></tr><tr><td rowspan="4">Outer ring fault 2500</td><td>2</td><td>02C</td></tr><tr><td>3</td><td>03C</td></tr><tr><td>1</td><td>R1C</td></tr><tr><td>2</td><td>R2C</td></tr><tr><td rowspan="2">Normal</td><td>3</td><td>R3C</td></tr><tr><td>/</td><td>NC</td></tr></table>



![](images/2fc0e7fa55adb7edd5ade444d44be818710235216e308089b49563f5db6c354d.jpg)  

Fig. 7. Confusion matrix of bearing fault diagnosis



TABLE IIDIAGNOSIS ACCURACY  



<table><tr><td>Amount of fault categories</td><td>DANN[15]</td><td>DSAN[16]</td><td>Proposed method</td></tr><tr><td>3</td><td>68.32%</td><td>82.73%</td><td>97.85%</td></tr><tr><td>10</td><td>50.38%</td><td>62.82%</td><td>94.95%</td></tr><tr><td>15</td><td>45.63%</td><td>54.47%</td><td>91.57%</td></tr></table>



The characteristics of small sample data can be effectively extracted by the proposed method, and solve the common problems of “network overfitting” and “catastrophic forgetting” in small sample problems. The experiment is carried out using the fault data of the low-speed dynamic balance test bench. The results show that the proposed method possesses a high fault diagnosis accuracy for limited data of bearings with variable conditions. Compared with the existing methods, the proposed method has improvement in accuracy and ability to generalize, which verifies the effectiveness of the method.



# REFERENCES



[1] M. Hamadache, J. H. Jung, J. Park, and B. D. Youn, “A comprehensive review of artificial intelligence-based approaches for rolling element bearing phm: shallow and deep learning,” JMST Advances, vol. 1, pp. 125–151, 2019.   

[2] A. Zhang, S. Li, Y. Cui, W. Yang, R. Dong, and J. Hu, “Limited data rolling bearing fault diagnosis with few-shot learning,” Ieee Access, vol. 7, pp. 110 895–110 904, 2019.   

[3] T. Zhang, J. Chen, S. He, and Z. Zhou, “Prior knowledge-augmented self-supervised feature learning for few-shot intelligent fault diagnosis of machines,” IEEE Transactions on Industrial Electronics, vol. 69, no. 10, pp. 10 573–10 584, 2022.   

[4] M. Xia, Z. Mao, R. Zhang, B. Jiang, and M. Wei, “A new compound fault diagnosis method for gearbox based on convolutional neural network,” in 2020 IEEE 9th Data Driven Control and Learning Systems Conference (DDCLS). IEEE, 2020, pp. 1077–1083.   

[5] S. Xing, Y. Lei, B. Yang, and N. Lu, “Adaptive knowledge transfer by continual weighted updating of filter kernels for few-shot fault diagnosis of machines,” IEEE Transactions on Industrial Electronics, vol. 69, no. 2, pp. 1968–1976, 2021.   

[6] J. Wu, Z. Zhao, C. Sun, R. Yan, and X. Chen, “Few-shot transfer learning for intelligent fault diagnosis of machine,” Measurement, vol. 166, p. 108202, 2020.   

[7] C. Yu, Y. Ning, Y. Qin, W. Su, and X. Zhao, “Multi-label fault diagnosis of rolling bearing based on meta-learning,” Neural Computing and Applications, vol. 33, pp. 5393–5407, 2021.   

[8] N. Lu, H. Hu, T. Yin, Y. Lei, and S. Wang, “Transfer relation network for fault diagnosis of rotating machinery with small data,” IEEE Transactions on Cybernetics, vol. 52, no. 11, pp. 11 927–11 941, 2021.   

[9] Y. Hu, Q. Xiong, Q. Zhu, Z. Yang, Z. Zhang, D. Wu, and Z. Wu, “Few-shot transfer learning with attention for intelligent fault diagnosis of bearing,” Journal of Mechanical Science and Technology, vol. 36, no. 12, pp. 6181–6192, 2022.   

[10] T. Munkhdalai and H. Yu, “Meta networks,” in International conference on machine learning. PMLR, 2017, pp. 2554–2563.   

[11] S. J. Pan and Q. Yang, “A survey on transfer learning,” IEEE Transactions on knowledge and data engineering, vol. 22, no. 10, pp. 1345– 1359, 2010.   

[12] E. Tzeng, J. Hoffman, N. Zhang, K. Saenko, and T. Darrell, “Deep domain confusion: Maximizing for domain invariance,” arXiv preprint arXiv:1412.3474, 2014.   

[13] S. Chaudhari, V. Mithal, G. Polatkan, and R. Ramanath, “An attentive survey of attention models,” ACM Transactions on Intelligent Systems and Technology (TIST), vol. 12, no. 5, pp. 1–32, 2021.   

[14] X. Li, W. Wang, X. Hu, and J. Yang, “Selective kernel networks,” in Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, 2019, pp. 510–519.   

[15] Y. Ganin, E. Ustinova, H. Ajakan, P. Germain, H. Larochelle, F. Laviolette, M. Marchand, and V. Lempitsky, “Domain-adversarial training of neural networks,” The journal of machine learning research, vol. 17, no. 1, pp. 2096–2030, 2016.   

[16] Y. Zhu, F. Zhuang, J. Wang, G. Ke, J. Chen, J. Bian, H. Xiong, and Q. He, “Deep subdomain adaptation network for image classification,” IEEE transactions on neural networks and learning systems, vol. 32, no. 4, pp. 1713–1722, 2020.

## Desired Outcomes

- (empty)

## Positive Keywords

- (empty)

## Negative Keywords

- (empty)

## Candidate Methods

- (empty)

## Available Assets

- (empty)

## Seed Papers

- (empty)

## Preferred Venues

- (empty)

## Evaluation Targets

- (empty)

## Questions For Agent

- (empty)

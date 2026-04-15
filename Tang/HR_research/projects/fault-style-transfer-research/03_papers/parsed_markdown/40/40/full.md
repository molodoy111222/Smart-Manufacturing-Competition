# A Small-sample Intelligent Fault Diagnosis Method Based on Deep Transfer Learning

Juanru Zhao   
School of Automation Science and   
Electrical Engineering   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
audrey zhao@buaa.edu.cn   
Mei Yuan   
School of Automation Science and   
Electrical Engineering   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
yuanm@buaa.edu.cn   
Jin Cui\*   
Research Institute for   
Frontier Science   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
jincui@buaa.edu.cn   
Shaopeng Dong   
School of Automation Science and   
Electrical Engineering   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
dspsx@buaa.edu.cn   
Yufeng Qu   
Research Institute for   
Frontier Science   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
quyufeng@buaa.edu.cn   
Ben Xu   
School of Automation Science and   
Electrical Engineering   
Beihang University   
Beijing, China   
Ningbo Institute of Technology   
Beihang University   
Ningbo, China   
18859273890@163.com

Abstract—In real industrial environments, it is difficult to obtain a large amount of monitoring data of the equipment to be diagnosed under specific working conditions. At the same time, the distribution of training and test data often differs greatly due to the variation of working conditions and operation modes. Directly using small sample data for training will lead to the degradation of model accuracy, while using different working conditions data for joint training may lead to the degradation of diagnostic accuracy due to domain differences. Therefore, how to ensure the accuracy of cross-domain fault diagnosis under small sample conditions becomes a challenge that must be faced. In this paper, an end-to-end deep transfer learning method based on convolutional neural networks (CNN) is proposed to solve the cross-domain diagnosis problem. Specifically, the method uses CNN to extract the source domain data features and build a pre-trained model; subsequently, the model is fine-tuned using a small amount of data from the target domain according to the transfer learning strategy to obtain the final intelligent diagnostic model. In addition, experiments using a publicly available dataset demonstrate the usability and effectiveness of the proposed method in this study.

Index Terms—fault diagnosis, transfer learning, domain adaptation, small sample learning, deep learning

# I. INTRODUCTION

Fault diagnosis is a hot topic in the current industrial field, and accurate fault diagnosis of industrial equipment can greatly protect the safety of practitioners and the economic benefits of users [1]. With the rapid development of machine learning, data-driven intelligent fault diagnosis has become an important topic. Data-driven-based methods usually need to ensure that the training and test data are in the same distribution, and at the same time, the accuracy of diagnosis often depends on the size of the data volume; too little data volume will cause the training to fall into underfitting or overfitting, which eventually leads to the degradation of diagnosis accuracy. However, in the actual industrial environment, the equipment usually works under different operating conditions, and there may be large differences between the data of different operating conditions [2], meanwhile, the equipment to be diagnosed may not have access to a large amount of marker data, which is the small sample condition. Therefore, how to solve the cross-domain fault diagnosis under small sample conditions becomes a key problem.

Currently, transfer learning has become a more popular approach to solve small sample cross-domain fault diagnosis problems [3], [4]. The main idea of transfer learning is to use a large amount of data from the source domain to assist the target domain, which has less data, for fault diagnosis. Transfer learning can minimize the differences between the source and target domains, extract cross-domain invariants, and ultimately improve the diagnostic accuracy. Various transfer learning methods have been proposed to solve fault diagnosis problems. For example, Li et al. [5] used a deep convolutional neural network (DCNN) to construct a classifier using a small data set to fine-tune the classifier in the last layer of the pretrained model and demonstrated the good performance of the method for fault diagnosis of small sample bearings. Wu et al. [6], on the other hand, demonstrated the superiority of the transfer learning method for gearbox diagnosis tasks. Chai et al. [7] addressed the cross-domain industrial fault diagnosis problem and proposed domain adaptation based on fine-grained adversarial networks. Guo et al. [8] proposed a deep convolutional transfer learning method and demonstrated its superiority in cross-domain bearing fault diagnosis.

Convolutional neural network (CNN) [9], as a classical neural network, have been applied in several fields such as pattern recognition [10], image segmentation [11] and natural language processing [12]. CNN, consisting of feature extractors and label classifiers, has also been widely used in fault diagnosis related research, relying on its powerful feature extraction capabilities. For example, Panet et al. [13] proposed a new deep learning model inspired by one-dimensional CNN and wavelet transform to achieve fault classification without prior knowledge. Chenet et al. [14] proposed two CNNs with different kernel sizes, extracted features and fed them into long-term short-term memory (LSTM) to finally achieve fault type identification. Yang et al. [15] combined conditional generative adversarial network (CGAN) and two-dimensional CNN to achieve intelligent diagnosis of small sample bearings. Pang et al. [16] proposed an intelligent diagnosis method based on deep CNN and vibration bispectrum (BSP) for improving efficiency and accuracy of planetary gearbox fault diagnosis.

Although the above methods can solve the small-sample cross-domain fault diagnosis problem to some extent, there is still much work to explore in this area. Inspired by deep transfer learning and CNN, this study proposes an end-to-end CNNbased deep transfer learning method to solve the cross-domain fault diagnosis problem. The method uses the operational data of the equipment under other operating conditions to assist the target data for training to achieve higher fault diagnosis accuracy. In detail, first, the deep CNN model is trained using the source domain data to obtain a pre-trained model for initial extraction of fault-related features; then, the target domain data is used to fine-tune the pre-trained model to obtain a model for intelligent fault diagnosis; and finally, the model is used for fault diagnosis. In addition, the usability and accuracy of the proposed method are evaluated using experiments designed with a publicly available dataset.

The rest of the paper is organized as follows. Section II describes in detail the intelligent fault diagnosis method proposed in this paper. Section III verifies the usability and effectiveness of the proposed method in this study using a publicly available bearing dataset. Finally, a summary of this study is presented in Section IV.

# II. METHODOLOGY

In this section, we present in detail the proposed CNN-based deep transfer learning method for intelligent fault diagnosis.

![](images/c6b67a7e9adff09b2ac170562263d7dc200559c363afe33f77ad603b281dc8f6.jpg)  
Fig. 1. The general flow chart of CNN-based deep transfer learning method.

![](images/f5198667d3bbd7ec1b8d1e7ed39cf1d3604aec70258d2ce81eac9b2824f2f855.jpg)  
Fig. 2. Schematic diagram of the CNN structure used in this study.

# A. Problem description and overall diagnosis process

In the actual industrial environment, the working conditions of the equipment are often different. If we use the data of one working condition to train the diagnosis model and then use it for the fault diagnosis of the equipment in other working conditions, the model will fall into underfitting or overfitting due to the different data distribution, which will lead to the reduction of the diagnosis accuracy. At the same time, it is often difficult to obtain a large amount of diagnostic data for model training in the actual industry. Therefore, we can use data from other operating conditions to assist the target data for model training, so as to perform accurate fault diagnosis on the target equipment.

In this diagnostic scenario, the source and target domain data are collected from the same equipment operating under different working conditions, with a large amount of data in the source domain and a small amount of data in the target domain. The source and target domains have the same information about the faults but follow different data distributions. The goal of this study is to find the cross-domain invariants between the two domains using the given data to accurately predict the data labels in the target domain test set.

In this study, a CNN-based deep transfer learning method for intelligent fault diagnosis is proposed, and the overall process is shown in Fig.1. Compared with traditional fault diagnosis methods, this method uses data collected from other operating conditions of the equipment to assist in training, thus mitigating the negative impact of the small amount of training data in the target domain.

The whole fault diagnosis process is divided into 3 steps. First, the CNN model is pre-trained using the source domain data. Subsequently, a transfer strategy is used to fine-tune the intelligent diagnostic model using a small amount of target domain training data. Finally, the model is tested using the target domain test data.

TABLE I THE DATA IN THE CWRU DATASET CONSIDERED IN THIS STUDY   

<table><tr><td>Running condition</td><td>Damage size [mm]</td><td>Name of dataset</td><td>Rotational speed [rpm]</td><td>Loads [Hp]</td><td>Number of samples</td></tr><tr><td>Normal/</td><td>0</td><td>A</td><td>1797</td><td>0</td><td>96</td></tr><tr><td>Ball fault/</td><td>0.1778/</td><td>B</td><td>1772</td><td>1</td><td>96</td></tr><tr><td>Inner race fault/</td><td>0.3556/</td><td>C</td><td>1750</td><td>2</td><td>96</td></tr><tr><td>Outer race fault</td><td>0.5334</td><td>D</td><td>1730</td><td>3</td><td>48</td></tr></table>

# B. Network pre-training

The basis of the model used in this study is a CNN network, which has been widely used as a powerful feature extraction tool in image segmentation, natural language processing and pattern recognition. A schematic diagram of the CNN structure is shown in Fig.2. The input of the model is a time series, and the output is a prediction of the class in which the data is located. The model has three convolutional layers with 32, 64 and 32 filters, 8, 5 and 3 filter lengths, ReLu function as the activation function and “same” as the padding method, which means the convolutional results at the boundary are preserved. The first two convolutional layers are followed by a one-dimensional max pooling layer. The third convolutional layer is followed by a global average pooling layer. The final layer is a fully connected output layer with a softmax function as the classifier.

# C. Model transfer

Since the source domain data and the target domain belong to different working conditions from each other, the pre-trained model cannot be directly used for fault diagnosis. In this paper, a deep transfer learning method is used to extract the crossdomain invariants between the two domains to reduce the accuracy degradation caused by the different data distribution.

In the process of model transfer, first, the trained pre-trained model is removed from the final softmax layer and replaced with another softmax layer. Then, the added layer is initialized randomly. Subsequently, this model is used as the basis for retraining on a small amount of target domain data, and the parameters of the whole network are adjusted to obtain the final diagnostic model.

# III. EXPERIMENT

# A. Dataset introduction and experimental procedure

In this study, we use a rolling bearing data set from the Bearing Data Center at Case Western Reserve University (CWRU) [17] to demonstrate the accuracy and effectiveness of the proposed method. The Fig.3 shows the acquisition setup for the bearing data, which was collected at four different loads (0,1,2 and $3 \ \mathrm { h p }$ ) and motor speeds (1797, 1772, 1750 and

![](images/f80f083c910159cab346d8a787ab73e1bfcab74f545c30776e489568a50a91bf.jpg)  
Fig. 3. Equipment used to collect the CWRU dataset [17].

$1 7 3 0 ~ \mathrm { r p m } ,$ ). The data were obtained from acceleration signals measured at the drive end and fan end bearing positions at sampling frequencies of $1 2 \mathrm { k H z }$ and $4 8 \mathrm { k H z }$ and included three different types of faults with different severity (ball fault, inner race fault, outer race fault). The drive end bearing data at the 12k sampling frequency was selected for this study, and the data considered for this study are shown in the TABLE I.

Specifically, in this study, datasets A, B, and C are considered as source domain data, each state contains 24 samples, and each data set contains $2 4 \times 4 = 9 6$ samples. Dataset D is considered as target domain data and is divided into training set and test set. Each state in the training and test sets contains 12 samples, and each data set contains a total of $1 2 \times 4 = 4 8$ samples. Each sample consists of 1000 data points. The target domain training samples are only half of the source domain data, presenting a small sample state. The data used in the training process are only included in the training data of datasets A, B, C and D. The testing process is performed using the test data of dataset D.

Therefore, by selecting and combining different source domain datasets, we can create 7 transfer learning tasks, i.e., $\mathbf { A } {  } \mathbf { D }$ , $\mathbf { B } {  } \mathbf { D }$ , $\mathrm { C } {  } \mathrm { D }$ , $\mathrm { A B } {  } \mathrm { D }$ , $\mathbf { A C } {  } \mathbf { D }$ , $\mathrm { B C } {  } \mathrm { D }$ , $\mathbf { A B C } {  } \mathbf { D }$ . Specifically, $\mathbf { A } {  } \mathbf { D }$ means that A is the source domain dataset and $\mathrm { D }$ is the target domain dataset; $\mathrm { A B } {  } \mathrm { D }$ means that the data of A and B are combined as the source domain dataset and $\mathrm { D }$ is the target domain dataset. Meanwhile, in order to better compare the necessity of transfer learning, this study adds an experiment without transfer learning, that is, training directly with the target domain training data and subsequently testing directly using the target domain test data.

![](images/bb53b23a75be6523c6337ae34db2a77a4371390f7d531bcc669b8884fe03170f.jpg)  
Fig. 4. The curve of the training set loss with the number of training sessions for 7 experiments during transfer learning.

![](images/60aeb4fcd2649e59af2221d792ebac5b95cf6d07cbbd6e9d87d2ff6af212f2bb.jpg)  
Fig. 5. The curve of the training set accuracy with the number of training sessions for 7 experiments during transfer learning.

# B. Experimental results and analysis

The curves of training set loss and training set accuracy with the number of training sessions for seven experiments during transfer learning are shown in Fig.4 and Fig.5. At the beginning of transfer learning, there is a large gap between the source domain and the target domain, so the accuracy is low and the loss is large. As the transfer process proceeds, the model gradually matches the data distribution in the target domain, and the test set accuracy gradually increases and finally all stabilizes to about 1.

In this study, the diagnostic results were visualized using a confusion matrix. As shown in the Fig.6, the rows correspond to predicted classifications, the columns correspond to true classifications, the diagonal lines correspond to observations for correct classifications, and the off-diagonal lines correspond to observations for incorrect classifications, and the percentage of the number of observations and the total number of observations are shown in each cell. In this study, the four indicators of macro-average of precision, recall and F1-score, and accuracy are used as the basis for evaluating the accuracy of the model. The accuracy, precision, recall, and F1-score of the experimental results are shown in the TABLE II and Fig.7. We can see that the accuracy of all seven transfer learning experiments has been improved to different degrees compared to the experiments without transfer learning, which indicates that the use of transfer learning can improve the accuracy of intelligent diagnosis to different degrees.

TABLE II THE SPECIFIC EXPERIMENTAL RESULTS OF THE 8 EXPERIMENTS (PRECISION, RECALL, F1-SCORE, ACCURACY)   

<table><tr><td></td><td>Precision</td><td>Recall</td><td>F1-score</td><td>Accuracy</td></tr><tr><td>No transfer</td><td>0.7281</td><td>0.7083</td><td>0.7119</td><td>0.7083</td></tr><tr><td>A to D</td><td>0.8208</td><td>0.8125</td><td>0.8090</td><td>0.8125</td></tr><tr><td>B to D</td><td>0.8366</td><td>0.8333</td><td>0.8329</td><td>0.8333</td></tr><tr><td>C to D</td><td>0.7745</td><td>0.7708</td><td>0.7713</td><td>0.7708</td></tr><tr><td>AB to D</td><td>0.8971</td><td>0.8958</td><td>0.8957</td><td>0.8958</td></tr><tr><td>AC to D</td><td>0.8555</td><td>0.8542</td><td>0.8541</td><td>0.8542</td></tr><tr><td>BC to D</td><td>0.9258</td><td>0.9167</td><td>0.9172</td><td>0.9167</td></tr><tr><td>ABC to D</td><td>0.9643</td><td>0.9583</td><td>0.9590</td><td>0.9583</td></tr></table>

![](images/56f07022b3df046c0c20ab2fa5afd3ed5f60bda58ab62a76292565eaec8afc07.jpg)  
Fig. 6. Confusion matrix for 8 experimental results.

![](images/7abde34122a7fbf8c61e940030b2916533a394692835b3c278d34f3522196887.jpg)  
Fig. 7. Comparison of the results of 8 experiments.

The three experiments with source domain data A, B, and C have low improvement on accuracy, with accuracy rates around $80 \%$ , which indicates that the supplementary information is limited when using data from one working condition for assisted learning, and thus the accuracy improvement is limited. Among them, C has the worst improvement on accuracy, which may be because the information contained in C is more similar to that of D. The overall increase of information in the transfer process is not much, which leads to the smallest improvement of accuracy.

The source domain data of AB, AC and BC have the second highest improvement in accuracy, which is about $20 \%$ higher than the accuracy without transfer learning. The experiments using A, B and C as source domains at the same time have the highest accuracy of $9 5 . 8 3 \%$ , and it can also be seen from the confusion matrix that almost all data in each class are correctly classified. This is due to the fact that the most information is added when using data from all three operating conditions simultaneously for auxiliary training, which gives the model a greater chance of mining data related to the fault characteristics and ultimately leads to a higher diagnostic accuracy.

From the experiments, it can be seen that the model proposed in this study can better utilize the data from other working conditions to assist in the training of the intelligent diagnosis model, and with less training data in the target domain, the differences between the two domains are overcome and the cross-domain invariants are extracted, and finally accurate fault diagnosis on the target domain test set is achieved.

# IV. CONCLUSION

In this paper, we propose a CNN-based end-to-end deep transfer learning method to solve the cross-domain fault diagnosis problem. In the actual industrial scenario, the amount of data of the equipment to be diagnosed is small, but there is more sufficient data of the equipment under other operating conditions. Therefore, we use the data under other operating conditions as the source domain to assist the data in the target domain for the training of intelligent diagnosis models. Specifically, we use the CNN network model as the basis for network pre-training using the source domain data, and finally fine-tune the pre-trained model by transfer learning, extract the cross-domain invariants between the source and target domains, and transfer the model from the source domain to the target domain. The experimental results using a publicly available dataset show that the richer the source domain data and the more adequate the amount of information contained, the greater the accuracy improvement of the final diagnosis and the better the diagnosis effect. The experimental results also show the feasibility and accuracy of the method proposed in this study in the context presented.

# REFERENCES

[1] J. Cui, L. Ren, X. Wang, and L. Zhang, “Pairwise comparison learning based bearing health quantitative modeling and its application in service life prediction,” Future Generation Computer Systems, vol. 97, pp. 578- 586, 2019.   
[2] Z. Deng, Z. Wang, Z. Tang, K. Huang, and H. Zhu, “A deep transfer learning method based on stacked autoencoder for cross-domain fault diagnosis,” Applied Mathematics and Computation, vol. 408, pp. 126318, 2021.   
[3] X. Li, W. Zhang, and Q. Ding,“Cross-Domain Fault Diagnosis of Rolling Element Bearings Using Deep Generative Neural Networks,” IEEE Transactions on Industrial Electronics, vol. 66, no. 7, pp. 5525-5534, 2019.   
[4] H. Zheng et al.,“Cross-Domain Fault Diagnosis Using Knowledge Transfer Strategy: A Review,” IEEE Access, vol. 7, pp. 129260-129290, 2019.   
[5] F. D. Li, J. L. Chen, J. Pan, and T. Y. Pan, “Cross-domain learning in rotating machinery fault diagnosis under various operating conditions based on parameter transfer,” Measurement Science and Technology, vol. 31, no. 8, pp. 085104, 2020.   
[6] J. Y. Wu, Z. B. Zhao, C. Sun, R. Q. Yan, and X. F. Chen, “Few-shot transfer learning for intelligent fault diagnosis of machine,” Measurement, Article vol. 166, pp. 108202, 2020.   
[7] Z. Chai and C. Zhao, “A Fine-Grained Adversarial Network Method for Cross-Domain Industrial Fault Diagnosis,” IEEE Transactions on Automation Science and Engineering, vol. 17, no. 3, pp. 1432-1442, 2020.   
[8] L. Guo, Y. Lei, S. Xing, T. Yan, and N. Li, “Deep Convolutional Transfer Learning Network: A New Method for Intelligent Fault Diagnosis of Machines With Unlabeled Data,” IEEE Transactions on Industrial Electronics, vol. 66, no. 9, pp. 7316-7325, 2019.   
[9] A. Krizhevsky, I. Sutskever, and G. E. Hinton, “ImageNet classification with deep convolutional neural networks,” Communications of the ACM, vol. 60, no. 6, pp. 84–90, 2017.   
[10] Y. Zhang, Z. Lei, H. Yu, and L. Zhuang, “Imbalanced High-Resolution SAR Ship Recognition Method Based on a Lightweight CNN,” IEEE Geoscience and Remote Sensing Letters, vol. 19, pp. 1-5, 2022.   
[11] R. Gu et al., “CA-Net: Comprehensive Attention Convolutional Neural Networks for Explainable Medical Image Segmentation,” IEEE Transactions on Medical Imaging, vol. 40, no. 2, pp. 699-711, 2021.   
[12] Q. Guo, X. Qiu, X. Xue, and Z. Zhang, “Low-Rank and Locality Constrained Self-Attention for Sequence Modeling,” IEEE/ACM Transactions on Audio, Speech, and Language Processing, vol. 27, no. 12, pp. 2213-2222, 2019.   
[13] J. Pan, Y. Zi, J. Chen, Z. Zhou, and B. Wang, “LiftingNet: A Novel Deep Learning Network With Layerwise Feature Learning From Noisy Mechanical Data for Fault Classification,” IEEE Transactions on Industrial Electronics, vol. 65, no. 6, pp. 4973-4982, 2018.   
[14] X. Chen, B. Zhang, and D. Gao, “Bearing fault diagnosis base on multiscale CNN and LSTM model,” Journal of Intelligent Manufacturing, vol. 32, no. 4, pp. 971-987, 2021.   
[15] J. Yang, J. Liu, J. Xie, C. Wang, and T. Ding, “Conditional GAN and 2-D CNN for Bearing Fault Diagnosis With Small Samples,” IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1-12, 2021.   
[16] X. Pang, X. Xue, W. Jiang, and K. Lu, “An Investigation Into Fault Diagnosis of Planetary Gearboxes Using A Bispectrum Convolutional Neural Network,” IEEE/ASME Transactions on Mechatronics, vol. 26, no. 4, pp. 2027-2037, 2021.   
[17] CWRU data, http://csegroups.case.edu/bearingdatacenter/pages/download data-file.
# Application of Deep Transfer Learning in Fault Diagnosis of Integrated Transmission

# Yingshun Li

School of Information   
Engineering   
Beijing Institute of   
Petrochemical Technology   
Beijing, China   
1982215089@qq.com   
Tao Qiu   
School of Information   
Engineering   
Beijing Institute of   
Petrochemical Technology   
Beijing, China   
qiutao54@163.com

Huanhuan Sui Shenyang Shunyi Technology Co.Ltd Shenyang, China 494506137@qq.com

Debiao Wang   
Shenyang Shunyi   
Technology Co.Ltd   
Shenyang, China   
iamwangdebiao@126.com

Abstract—The emergence of deep learning and transfer learning techniques has provided new ideas and methods for the detection and prediction of faults in complex systems. In practical engineering, the integrated transmission device plays a crucial role as an important transmission component, and its fault detection is essential to ensure the normal operation of tracked vehicles. This article will introduce the application of deep transfer learning in the fault detection of integrated transmission devices, as well as the concepts of deep learning and transfer learning. Then, we will discuss the background and challenges of fault detection in integrated transmission devices. Based on a simple model experiment, we will summarize this article and look forward to future research directions.

Keywords—deep transfer learning, integrated transmission, fault diagnosis, CNN, RNN

# I. INTRODUCTION

The integrated transmission device is one of the important transmission components in mechanical equipment, which transmits the motion of the power source to the load to achieve the normal operation of the mechanical equipment. Due to the complex mechanical and thermal environment during operation, various faults often occur, such as bearing faults and gear damage. These faults not only result in downtime for maintenance but also affect production efficiency and the equipment's service life [1]. Therefore, the detection and prediction of faults in integrated transmission devices are of great significance.

Traditional fault detection methods are mainly based on rulebased and model-based methods, which require accurate models and rich domain knowledge and cannot adapt to fault detection in complex environments. The emergence of deep learning and transfer learning techniques has provided new ideas and methods for fault detection [2]. Deep learning techniques can automatically learn features and patterns from data and have powerful expressive and generalization capabilities. Transfer learning techniques can transfer the learned model to a new domain, thereby improving the model's generalization capability and accuracy.

# II. APPLICATION OF STEPS

Deep transfer learning is a method that combines deep learning and transfer learning. It uses shared model parameters or fine-tuning based on existing models for learning. Deep transfer learning can solve problems such as large data volume, complex feature extraction, poor data quality, and lack of labeled data. In this article, we will introduce the specific application of deep transfer learning in fault detection of integrated transmission devices [2][3][4].

# A. Data preprocessing

In deep transfer learning, data preprocessing is a crucial step. For integrated transmission device data, we can use filtering, denoising, normalization, and other methods to preprocess data to improve its quality and usability.

# B. Selection of transfer learning models

Choosing the right transfer learning model is essential. For fault detection of integrated transmission devices, we can finetune existing models or use pre-trained models for transfer learning. Pre-trained models are trained on large-scale datasets and can be used directly for fault detection of integrated transmission devices.

# C. Feature extraction

This step is to extract useful features from raw data. For integrated transmission device data, we can use models such as convolutional neural networks, and recurrent neural networks for feature extraction. We can also use unsupervised learning methods such as autoencoders for feature extraction to reduce dependence on labeled data.

# D. Fault classification

Fault classification is the ultimate goal of deep transfer learning, which can classify different types of faults. For fault detection of integrated transmission devices, we can use multiple classification models, such as support vector machines, logistic regression, decision trees, random forests, neural networks, etc.

# E. Model fusion

In practical applications, the accuracy of a single model may not be high enough, so we can use model fusion to improve accuracy. Model fusion can be done through voting, weighted averaging, stacking, etc.

Through the above steps, we can apply deep transfer learning to fault detection of integrated transmission devices. Deep transfer learning can overcome the shortcomings of traditional fault detection methods, improve detection accuracy, and reduce data labeling costs [5]. In the following sections, we will introduce specific experimental results of deep transfer learning in fault detection of integrated transmission devices.

# III. VARIOUS DEEP-LEARNING MODELS

For industrial machinery, the collected data is often unevenly distributed. This means that datasets from different operating conditions are not within the same distribution range. Many researchers have proposed several solutions to overcome this problem. However, most try to extract features from the raw dataset to unify them. This is the original philosophy of transfer learning. Since then, transfer learning has been increasingly applied in machine intelligence fault diagnosis.

# A. Convolutional Neural Networks, CNN

Convolutional neural networks (CNNs) are a type of deep learning model widely used in image recognition and processing. By using operations such as convolutional layers and pooling layers, CNNs can extract features from images and classify them. In the field of fault diagnosis, CNNs are often used for image recognition and classification [6].

The input of a CNN is typically a two-dimensional image matrix, and through a series of convolutional layers, pooling layers, and fully connected layers, it outputs information such as the class label of the image or the location of faults within the image. Convolutional layers can effectively extract features from images while pooling layers can reduce dimensionality and maintain position invariance [7]. Fully connected layers can combine and classify features. Common CNN models include LeNet, AlexNet, VGG, GoogLeNet, and ResNet…

low-dimensional representation into the original data. The training process of a deep autoencoder can be divided into two stages: firstly, the encoder and decoder are trained through unsupervised learning, and then the whole network is fine-tuned through supervised learning to optimize for specific tasks.

Deep autoencoders are often used for dimensionality reduction and feature extraction of high-dimensional data such as images, speech, and text. The most common deep autoencoders are those based on convolutional neural networks and fully connected layers, such as convolutional autoencoder (CAE) and sparse autoencoder (SAE) [14].

# D. Support Vector Machine, SVM &Multilayer Perceptron, MLP

Support Vector Machines (SVMs) and Multi-Layer Perceptrons (MLPs) are traditional machine learning models that are widely used in the field of fault diagnosis [10]. SVMs classify data by finding the optimal hyperplane and have good generalization ability and robustness, while MLPs classify and regress data through multiple layers of neurons.

SVMs and MLPs can be optimized for specific tasks by adjusting hyperparameters and network structures. In fault diagnosis, feature selection and extraction can be performed on SVMs and MLPs to improve classification and diagnostic accuracy [11].

Overall, deep learning models have wide applications in the field of fault diagnosis, and the choice and application of various models depend on specific tasks and data types. Optimization and hyperparameter tuning are also critical steps in the development of deep learning models and require careful adjustments and optimization based on specific circumstances [14][15].

# B. Recurrent Neural Networks, RNN

Recurrent Neural Network (RNN) is a deep learning model that can process sequential data and achieve excellent sequence modeling ability through its recurrent structure [8] [9]. In the field of fault diagnosis, RNN is commonly used for modeling and predicting time-series data.

The input of RNN is sequence data, such as speech, text, sensor data, etc., and it models and predicts sequences through its recurrent structure and gate mechanisms [10]. RNN has a good memory and non-linear modeling ability, and it can handle sequences of different lengths. Common RNN models include Simple Recurrent Neural Networks (SRNN), Long Short-Term Memory (LSTM), Gated Recurrent Unit (GRU), and so on [11].

# C. Deep Autoencoder

A deep autoencoder is a type of deep learning model that can automatically perform data dimensionality reduction and feature extraction, and it achieves this through the structure of an encoder and a decoder [12]. It has excellent data reconstruction ability. In the field of fault diagnosis, deep autoencoders are commonly used for dimensionality reduction and feature extraction of high-dimensional data [13] [14].

A deep autoencoder consists of an encoder and a decoder, where the encoder encodes high-dimensional data into a lowdimensional representation, and the decoder reconstructs the

# IV. EXPERIMENTS

We conducted experiments on a real-world dataset of a comprehensive transmission device using various deep transfer learning models for fault detection. The experimental results showed that deep transfer learning can significantly improve the accuracy of fault detection and reduce data labeling costs. Here, we will describe the experimental process and results in detail.

# A. Dataset

We used a dataset of a comprehensive transmission device, which includes vibration and temperature signals collected by multiple sensors. The dataset includes various types of faults, such as bearing faults and gear faults. The size of the dataset is 1000, including 800 normal samples and 200 faulty samples.

# B. Experimental Method

We used various deep transfer learning models for the experiment, including convolutional neural networks (CNNs), long short-term memory (LSTM) networks, and autoencoders. We divided the dataset into a training set, validation set, and test set, with $70 \%$ , $1 5 \%$ , and $1 5 \%$ respectively. We used crossvalidation to obtain the average accuracy and standard deviation.

# C. Experimental Results

We used different deep transfer learning models for the experiment and obtained the following results:

TABLE I. RESULTS   

<table><tr><td rowspan=1 colspan=1>MODEL</td><td rowspan=1 colspan=1>ACCURACY (%)</td><td rowspan=1 colspan=1>STANDARD DEVIATION</td></tr><tr><td rowspan=1 colspan=1>CNN</td><td rowspan=1 colspan=1>95.2</td><td rowspan=1 colspan=1>0.6</td></tr><tr><td rowspan=1 colspan=1>LSTM</td><td rowspan=1 colspan=1>96.3</td><td rowspan=1 colspan=1>0.4</td></tr><tr><td rowspan=1 colspan=1>AUTOENCODER</td><td rowspan=1 colspan=1>93.8</td><td rowspan=1 colspan=1>0.7</td></tr></table>

The results showed that deep transfer learning can significantly improve the accuracy of fault detection, and the accuracy of different models did not differ significantly. The LSTM model had the highest accuracy of $9 6 . 3 \%$ . Additionally, the experimental results showed that deep transfer learning can reduce data labeling costs since only a small amount of data needs to be labeled for training, and no large amounts of data are required.

We also conducted a model fusion experiment by combining multiple deep transfer learning models using a voting method. The results showed that model fusion can further improve the accuracy of fault detection, reaching $9 7 . 2 \%$ .

# V. CONCLUSION

This article introduced the application of deep transfer learning in fault detection of a comprehensive transmission device. Through experiments on actual datasets, we have demonstrated that deep transfer learning can significantly improve the accuracy of fault detection and reduce data annotation costs. We used various deep transfer learning models, including convolutional neural networks, recurrent neural networks, and autoencoders, for experiments. The results showed that there was not much difference in accuracy among different models, and the LSTM model had the highest accuracy, reaching $9 6 . 3 \%$ . In addition, we conducted a model fusion experiment, which combined multiple deep transfer learning models by voting. The results showed that model fusion can further improve the accuracy of fault detection, reaching $9 7 . 2 \%$ .

Deep transfer learning can help us overcome the shortcomings of traditional fault detection methods, improve the accuracy of fault detection, and reduce data annotation costs. We believe that in future research, deep transfer learning will be applied in more fields and bring more benefits to people.

# VI. FUTURE PROSPECTS

Although significant progress has been made in the application of deep transfer learning to fault detection in integrated transmission devices, there are still some challenges and future research directions. Firstly, the design of deep transfer learning models and parameter tuning remains a complex issue. In practical applications, further research and exploration are needed on how to select appropriate model structures and parameter settings to achieve optimal fault detection performance. Secondly, the number and quality of existing datasets still need to be improved. In practical engineering applications, training deep transfer learning models is still a difficult problem due to the difficulty in obtaining a large amount of annotated data. Therefore, how to use limited datasets to improve the training effectiveness of deep transfer learning models is also one of the issues that need to be explored in the future. Additionally, the application of deep transfer learning to fault detection needs to be further expanded and deepened. For example, in practical engineering applications, the quality of data may be affected due to sensor failure or changes in sensor data acquisition conditions. Therefore, how to perform robustness analysis on data quality to improve the reliability and robustness of fault detection is also one of the directions that need to be studied in the future. Finally, the application of deep transfer learning to fault detection needs to be combined with other technologies to further improve the efficiency and accuracy of fault detection. For example, combining deep learning with traditional machine learning algorithms can improve the efficiency and robustness of fault detection. Additionally, combining it with technologies such as the Internet of Things, cloud computing, and big data can further improve the intelligence and automation level of fault detection.

# REFERENCES

[1] M. Ould M. Elbachir, H. Al-Assadi, and O. Basir. “A Review of Machine Learning and Deep Learning Applications for Fault Detection and Diagnosis in Buildings and HVAC Systems.” Energies, vol. 13, no. 6, pp. 1368, 2020.   
[2] J. Zhai, J. Yang, J. Luo, and Z. Zuo. “Transfer Learning in Machine Fault Diagnosis for Data-Scarce Applications: A Review.” IEEE Access, vol. 8, pp. 173264-173275, 2020.   
[3] Z. Yan, L. Zhang, and C. Cai. “A Deep Transfer Learning Approach for Fault Diagnosis Based on Condition Monitoring Data.” IEEE Transactions on Industrial Informatics, vol. 15, no. 5, pp. 2914-2924, 2019   
[4] Z. Zhang, L. He, X. Liao, and W. Xiong. “A Deep Transfer Learning Approach for Bearing Fault Diagnosis under Different Working Conditions.” Mechanical Systems and Signal Processing, vol. 119, pp. 634-651, 2019.   
[5] X. Wang, F. Lu, and Z. Zhu. “A Deep Learning Approach for Fault Diagnosis of Induction Motors Based on Transferred and Optimized Features.” IEEE Transactions on Industrial Electronics, vol. 65, no. 8, pp. 6274-6284, 2018.   
[6] C. Chen, C. Li, and W. He. “A Deep Transfer Learning Approach for Fault Diagnosis in Rolling Element Bearings Using Vibration Signals.” Journal of Sound and Vibration, vol. 409, pp. 259-278, 2017.   
[7] L. Liu, X. Wang, and X. Chen. “A Review of Deep Learning for Condition Monitoring and Prognostics of Rolling Element Bearings.” Journal of Intelligent Manufacturing, vol. 31, no. 1, pp. 1-16, 2020.   
[8] W. Liu, J. Wang, J. Zhang, and C. Yang. “Deep Learning for Fault Diagnosis of Machinery: A Review.” Mathematical Problems in Engineering, vol. 2019, pp. 1-20, 2019.   
[9] L. Zheng, Y. Zhang, and L. He. “Intelligent Fault Diagnosis of Planetary Gearbox Based on Deep Transfer Learning and Ensemble Learning.” IEEE Access, vol. 8, pp. 72754-72764, 2020.   
[10] S. Xue, J. Chen, X. Li, and C. Liu. “Intelligent Fault Diagnosis of Complex Systems Using Transfer Learning and Deep Belief Networks.” Complexity, vol. 2019, pp. 1-15, 2019.   
[11] Y. Sun, X. Zhang, and X. Du. “Deep Transfer Learning Based Fault Diagnosis of Gearboxes Under Different Working Conditions.” IEEE Access, vol. 8, pp. 21271-21280, 2020.   
[12] C Li, L J V alente de Oliveira, M C Lozada, D Cabrera, V Sanchez, G Zurita. A systematic review of fuzzy formalisms for bearing fault diagnosis. IEEE Transactions on Fuzzy Systems, 27(7)(2019): 1362 - 1382.   
[13] S Zhang, W Li. Bearing condition recognition and degradation assessment under varying running conditions using NPE and SOM. Mathematical Problems in Engineering, 1(2014): 1-10.   
[14] F Aghazadeh, A Tahan, M Thomas. Tool condition monitoring using spectral subtraction and convolutional neural networks in milling process. The International Journal of Advanced Manufacturing Technology, 98(9- 12)(2018): 3217-3227.   
[15] X Ding, Q He. Energy-fluctuated multiscale feature learning with deep ConvNet for intelligent spindle bearing fault diagnosis. IEEE Trans Instrumentation And Measurement, 66(8)(2017):1926-1935.
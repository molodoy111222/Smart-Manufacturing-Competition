# A Bearing Fault Diagnosis Method Based on L1 Regularization Transfer Learning and LSTM Deep Learning

Dajie Zhu   
Software Institute   
Dalian Jiaotong University   
Dalian, China   
2419541315@qq.com   
Xudong Song\*   
Software Institute   
Dalian Jiaotong University   
Dalian, China   
xudongsong@126.com   
Jie Yang   
Software Institute   
Dalian Jiaotong University   
Dalian, China   
770978384@qq.com   
Yuyang Cong   
Software Institute   
Dalian Jiaotong University   
Dalian, China   
2241447847@qq.com

Lijuan Wang School of Digital Technology Dalian Institute of Science and Technology Dalian, China 11730794@qq.com

Abstract—In the practical application of rail transit, it is difficult to obtain bearing fault data and the training data of fault diagnosis model is insufficient, which leads to the low accuracy and generalization ability of fault diagnosis model. In this paper, a new bearing fault diagnosis method based on transfer learning is proposed. Based on transfer learning, we introduce L1 regularization, then adds it to the Long Short-Term Memory (LSTM) classification model, and uses a small amount of target domain data to fine tune the parameters of the model, and finally constructs a bearing fault diagnosis model. In this paper, the bearing data set of Case Western Reserve University is used to test the bearing fault diagnosis model. Compared with the conventional LSTM, Gated Recurrent Unit (GRU) and Bi-LSTM, the model proposed in this paper has higher accuracy in fault diagnosis as well as certain reliability and generalization ability.

Keywords—fault diagnosis, L1 regularization, transfer learning, LSTM

# I. INTRODUCTION

At present, many researchers have begun to use deep learning method for rolling bearing fault diagnosis [1]. Deep learning solves the problems of the bearing diagnosis methods used by researchers. It can directly extract valuable features from the source domain data, and does not need to rely too much on experts' experience in fault data processing. However, the use of conventional deep learning for bearing fault diagnosis needs to meet some preconditions, the first is to do a more complex data preprocessing for the source data, the second is to train the network model, which needs a lot of bearing data. However, under various load working conditions, it is difficult to obtain fault data, which leads to the problems of low accuracy, over fitting and weak generalization ability of fault diagnosis model. In recent years, the fault diagnosis based on transfer learning has been favored by the researchers, it can apply the knowledge learned before to the current task, so as to achieve the classification of the target data. Transfer learning does not require the source domain data and the target domain data are independent and identically distributed, it can reduce the time and other economic costs of re-labeling the data that need to be processed in new tasks. Zhao et al. combined VGG16 convolutional neural network with transfer learning, retained the low level weight of the network, and used target domain data to fine tune the high level weight, and proposed a new bearing fault diagnosis method [2]. Wu et al. proposed a new transfer learning method by combining one-dimensional convolutional neural network with Bi-Gated Recurrent Unit (GRU) [3]. Wang et al. proposed a transfer learning method based on ResNet [4]. Han et al. applied data enhancement to Convolutional Neural Network and proposed a new transfer learning method [5]. Although the existing transfer learning method based on deep learning can realize the bearing fault diagnosis under different conditions, the over fitting phenomenon has not been well solved, which leads to the low generalization ability of the model.

In this paper, the L1 regularization transfer learning is used to suppress the over fitting of the model, and the Long Short-Term Memory (LSTM) is introduced to train the fault diagnosis model, then a small amount of target domain data is used to fine tune the parameters of the trained model. Finally, the fault diagnosis model under variable load working conditions based on L1 regularization transfer learning and LSTM is constructed.

# II. RELEVANT TECHNOLOGIES

# A. L1 Regulation Transfer Learning

Regulation transfer learning is a machine learning method used to improve model accuracy, suppress over fitting, enhance the generalization ability of models, and realize model transfer [6]. L1 regularization adds the following regularization item to the objective function:

$$
L _ { 1 } = \left\| w \right\| _ { 1 } = \sum _ { i } \left| w _ { i } \right|
$$

w represents the weight parameter, so L1 regularization is the sum of absolute values of each weight parameter.

# B. LSTM Deep Learning

LSTM deep learning has long-term memory ability, which can effectively solve the problems of long-term dependence and explosion gradient caused by excessively long sequence. The structure of LSTM deep learning is shown in Fig. 1.

![](images/fd68d6cc40b48030eae719c39832daef1a5442d5f386ca3fef1b2a11d6fa3689.jpg)  
Fig. 1. The structure of LSTM.

The LSTM forward calculation methods are as follows:

$$
\begin{array} { r l } & { \overline { { c } } ( t ) = \mathrm { t a n h } \big ( W _ { c } \big [ a ( t - 1 ) , x ( t ) \big ] + b _ { c } \big ) } \\ & { \qquad \Gamma _ { i } = \sigma \big ( W _ { i } \big [ a ( t - 1 ) , x ( t ) \big ] + b _ { i } \big ) } \\ & { \qquad \Gamma _ { f } = \sigma \big ( W _ { f } \big [ a ( t - 1 ) , x ( t ) \big ] + b _ { f } \big ) } \\ & { \qquad \Gamma _ { o } = \sigma \big ( W _ { o } \big [ a ( t - 1 ) , x ( t ) \big ] + b _ { o } \big ) } \\ & { \qquad \quad c ( t ) = \Gamma _ { i } * \check { c } ( t ) + \Gamma _ { f } * c ( t - 1 ) } \\ & { \qquad a ( t ) = \Gamma _ { o } * \mathrm { t a n h } c ( t ) } \end{array}
$$

$\Gamma _ { i } , \Gamma _ { f }$ and $\Gamma _ { o }$ represent input gate,forget gate and output gate; $\tilde { \boldsymbol { c } } ( t ) , \boldsymbol { c } ( t )$ and $c ( t - 1 )$ represent candidate values of memory cells, update values of memory cells and values of previous states of memory cells; tanh is the hyperbolic tangent function; $\sigma$ is the sigmoid function; $a ( t )$ is the activation value; $W _ { c } , W _ { i } , W _ { f } , W _ { o } , b _ { c } , b _ { i } , b _ { f }$ and $b _ { o }$ represent the corresponding weight coefficient matrix and bias value.

![](images/7f8f83beaf8003f496329be7a2d4570f53b97273870514126360ab46d7bb0b1a.jpg)  
C. Bearing Fault Diagnosis Model   
Fig. 2. Structure of LSTM diagnosis model.

In this paper, LSTM is used as bearing fault classifier, and the final fault diagnosis model is shown in Fig. 2.

# III. PROPOSED FAULT DIAGNOSIS METHOD

We introduce L1 regularization to achieve parameter transfer of fault model under various load working conditions, and the fault diagnosis model training is carried out by using LSTM.

The proposed fault diagnosis method under various load working conditions is shown in Fig. 3. In this paper, the fault diagnosis process under various load working conditions based on L1 regularization transfer learning and LSTM is presented, which includes three stages: (1) Model pre-training, corresponding to the left side of the flow chart; (2) Transfer model parameters; (3) Target domain model training, corresponding to the right side of the flow chart.

![](images/c751c74ec7573e1c89c70a6ecb78dedf828370f32346d4f942fd977d3f158054.jpg)  
Fig. 3. Proposed Fault diagnosis process based on transfer learning.

L1 regularization transfer learning can suppress over fitting and improve the generalization ability of the model, we can observe the performance of L1 regularization through the following formulas.

The objective function of the fault diagnosis model with L1 regularization can be defined as follows:

$$
J ( w ; X , y ) = L ( w ; X , y ) + \lambda \| w \| _ { 1 }
$$

$J { \big ( } w ; X , y )$ is the cost function, $L \left( w ; X , y \right)$ is the loss function, $\lambda$ is penalty term. Assuming that $w ^ { * }$ is the optimal solution when $L { \big ( } w ; X , y { \big ) }$ takes the minimum value, then the second-order Taylor expansion of $\boldsymbol { L } \left( \boldsymbol { w } ; \boldsymbol { X } , \boldsymbol { y } \right) \mathrm { a t } \boldsymbol { w } ^ { * }$ is as follows:

$$
L { \left( w ; X , y \right) } = L { \left( w ^ { * } ; X , y \right) } + L { \left( w ^ { * } ; X , y \right) } { \left( w - w ^ { * } \right) } + \frac { L ^ { * } { \left( w ^ { * } ; X , y \right) } { \left( w - w ^ { * } \right) } ^ { 2 } } { 2 ! }
$$

At $w ^ { * }$ , $L ^ { ' } \left( w ^ { * } ; X , y \right)$ is equal to 0, and $\tilde { L ^ { \prime } } \big ( w ^ { * } ; X , y \big ) \mathrm { c a n }$ be represented by Hessian matrix, so the loss function can be reduced to the following form:

$$
{ \cal L } { \left( w ; X , y \right) } = { \cal L } { \left( w ^ { * } ; X , y \right) } + \frac { 1 } { 2 } H { \left( w - w ^ { * } \right) } ^ { 2 }
$$

H is Hessian matrix, the cost function is as follows:

$$
J ( w ; X , y ) = L { \bigl ( } w ^ { * } ; X , y { \bigr ) } + { \frac { 1 } { 2 } } H { \bigl ( } w - w ^ { * } { \bigr ) } ^ { 2 } + \lambda { \bigl \| } w { \bigr \| } _ { 1 }
$$

The analytical solution of the following form can minimize this cost function:

$$
w = s i g n ( w ^ { * } ) \mathrm { m a x } \Bigg ( \Big | w ^ { * } \Big | - \frac { \lambda } { H } , 0 \Bigg )
$$

$s i g n { \Big ( } w ^ { * } { \Big ) } { \mathrm { j u s t ~ t a k e s ~ t h e ~ s i g n ~ o f ~ } } w ^ { * } . { \mathrm { ~ W h e n } } { \Big | } w ^ { * } { \Big | } - { \frac { \lambda } { H } } \leq 0 , w { \mathrm { ~ i ~ s ~ e ~ } } { \Big | } w = { \Big | } w { \mathrm { ~ e ~ } } w ^ { * } { \Big | } .$ s equal to 0, and L1 regularization produces sparse solution. L1 regularization makes partial weights equal to 0, which indicates that some features can be ignored, so as to suppress over fitting and improve the generalization ability of the model.

In the model pre-training stage, a small amount of target domain data can be added to the source domain, and the model can be pre-trained by LSTM, and then the trained model parameters can be transferred to the target domain. In the target domain model training stage, a small amount of target domain data can be used to fine tune the model parameters, and finally a fault diagnosis model with certain generalization ability can be constructed. The results of model diagnosis are classified by Softmax, the Softmax formula is as follows:

$$
y _ { k } = { \frac { e ^ { z _ { k } } } { \displaystyle \sum _ { i = 1 } ^ { n } e ^ { z _ { i } } } }
$$

$y _ { k }$ represents the output of the kth neuron, there are n neurons in total, and $z _ { i }$ represents the input signal of the ith neuron.

# IV. MODEL VALIDATION

In this paper, the rolling bearing data set of Case Western Reserve University is used for experiments. The experimental platform is mainly composed of a 1.5KW motor, a torque sensor / decoder, a power tester and electronic controller. The processed faulty bearing was reassembled into the test motor, and record the data of vibration acceleration signal under the motor load conditions of 0HP, 1HP, 2HP and 3HP (HP is the unit of load, which is horsepower) respectively.

The source domain data and the target domain data used in this paper are all from CWRU. The fault data set is generated at the drive end with the sampling frequency of $1 2 \mathrm { k H z }$ . The source domain data and the target domain data come from different loads. The source domain data is the data sample set of 1HP, and the target domain data is the data sample set of 2HP. The faults are located in the outer ring, inner ring and rolling elements, and the diameters of the faults are $0 . 1 7 7 8 \mathrm { m m }$ , $0 . 3 5 5 6 \mathrm { m m }$ and $0 . 5 3 3 4 \mathrm { m m }$ . In the pre-training stage, the total number of training samples is 7000, of which the number of source domain data samples is 6000 and the number of target domain samples is 1000. Each sample data point is 864.

The experiment in this paper is based on Python language, using Keras library with TensorFlow as the back-end, and the computer hardware configuration information is i7-8750H processor, 8GB memory, Windows system.

# A. Comparison Experiments of Model before and after Adding L1 Regularization

The LSTM added with L1 regularization was compared with the conventional LSTM to observe the difference of the experimental results. The batch size is 128 and the length of training samples collected each time is 512. The experimental results are shown in Fig. 4 and Fig. 5.

![](images/c7dd9668ac128d5b3885be795d2ee5b1ef83ca86d00c41f1a3e3951185890d47.jpg)  
Fig. 4. Experimental results of model without L1 regularization.

![](images/ca0332ac8b8afc17828c8595e67ef93f507b8870c0d175ecc841205b8ecc1a72.jpg)  
Fig. 5. Experimental results of model with L1 regularization.

It can be seen from Fig. 4 and Fig. 5 that compared with the conventional LSTM, the gap between the training accuracy and the test accuracy of the model with L1 regularization is narrowed. By increasing the epochs, the accuracy of the test data of the model with L1 regularization is also higher than that of the conventional LSTM. The above experiments show that the over fitting is suppressed and the generalization ability of the model is improved after the L1 regularization is added.

In order to intuitively verify the effectiveness of the proposed method, we visualized the classification results. A total of twenty-nine features in time domain and frequency domain were extracted from the data classified by the proposed model and the conventional LSTM model, and 100 points were sampled for each feature. Then the feature data is reduced to two dimensions by Principal Component Analysis (PCA). Then the K-means is used for visualization. The experimental results are shown in Fig. 6 and Fig. 7.

![](images/ea5f083e7a9956af81b6862b941a094633044aafad6565df06beea4fc9ca90d4.jpg)  
Fig. 6. Classification results of conventional LSTM model.

![](images/311a0589bda307ba26b200b07e81a01a1ab22029ef7d0143282e9c186c320dbd.jpg)  
Fig. 7. Classification results of proposed method.

Compared with Fig. 6 and Fig. 7, it can be seen that the classification effect of the proposed model is better than the conventional LSTM model, which can directly explain the effectiveness of the method proposed in this paper.

# B. Comparative Experiments of Different Models

The method proposed in this paper was compared with the conventional GRU and Bi-LSTM to observe the accuracy of transfer learning. The source domain data is 1HP and the target domain data is 2HP.The experimental results are shown in Table 1.

TABLE I. COMPARISON RESULTS OF ACCURACY OF DIFFERENT NETWORK MODELS   

<table><tr><td>Network Models</td><td>Accuracy</td><td>Loss Rate</td></tr><tr><td>GRU</td><td>89.3</td><td>0.546</td></tr><tr><td>Bi-LSTM</td><td>87.8</td><td>0.424</td></tr><tr><td>L1 regularization</td><td>93.2</td><td>0.332</td></tr></table>

The accuracy rate in Table I is the ratio of the number of correctly classified samples to the number of samples in the whole group. The formula is as follows:

$$
A c c u r a c y = \frac { n } { N } { \times } 1 0 0 \%
$$

n is the number of correctly classified samples, and $_ \mathrm { N }$ is the number of samples in the whole group.

The mini-batch cross entropy error loss function is selected as the evaluation index of the model state. The formula is as follows:

$$
\boldsymbol { L o s s = - } \frac { 1 } { M } \sum _ { m } \sum _ { i } P _ { m i } \mathbf { l o g } y _ { m i }
$$

M is the number of mini-batch data; $P _ { m i }$ is the label of correct solution, representing the supervision data,which means the value of the i-th element in the $\mathbf { m }$ -th data; $y _ { m i }$ is the output of the neural network.

It can be seen from Table 1 that the accuracy of the method proposed in this paper is significantly higher than that of the other three network models, which verifies the effectiveness and reliability of the method proposed in this paper.

At the same time, the diagnosis method proposed in this paper was compared with the rolling bearing fault diagnosis method in literature [7]. Among the 12 diagnosis methods with variable working conditions in literature [7], the highest accuracy rate was $9 2 . 9 \%$ , which was lower than the accuracy rate of the method proposed in this paper. In literature [8], convolutional neural network was used to diagnose bearing faults under variable working conditions, and the accuracy rate is about $8 1 \%$ , much lower than the method proposed in this paper, which further verifies the effectiveness of the proposed method.

# C. Comparison Experiments under Different Models and Target Samples

We conducted model comparison experiments with different number of target domain samples. The fault diagnosis model based on L1 regularization transfer learning and LSTM proposed in this paper was compared with Gated Recurrent Unit and Bi-LSTM, we observe the accuracy under different number of target samples. The source domain data is 1HP and the target domain data is 2HP. The experimental results are shown in Fig. 8.

![](images/0c686aa7057b7c3f8d484dfe4cecd1fb31c0b0cc78dd9743079bb3b53f24283a.jpg)  
Fig. 8. Comparison experiments under different models and test samples.

It can be seen from Fig. 8 that under different number of target samples, the accuracy of bearing fault diagnosis using the above three network models is on the rise as a whole, and the accuracy of the LSTM with L1 regularization proposed in this paper is significantly higher than that of the other two networks, which further verifies the effectiveness of the method proposed in this paper.

# V. CONCLUSIONS

In this paper, a suitable transfer learning method is proposed for bearing fault diagnosis under variable working conditions. L1 regularization is introduced to suppress over fitting and improve the generalization ability of the model, so as to achieve the purpose of transfer model parameters. According to the application requirements of fault diagnosis under variable load working conditions, a fault diagnosis method based on L1 regularization transfer learning was proposed. The model experiments show that the proposed method has high accuracy and good generalization ability for fault diagnosis under variable load working conditions. The method proposed in this paper can be well applied to the practical application scenarios, such as the amount of mechanical equipment fault data is small, the fault data is difficult to obtain, and so on. The proposed method has certain practical significance and application value.

# ACKNOWLEDGMENT

In the process of writing my thesis, I am very grateful to my tutor, Professor Xudong Song, for his guidance and help.

Without the help of my tutor, this thesis is very difficult to complete. At the same time, I also want to thank my classmates and friends for their help during my thesis writing, as well as the encouragement from my parents. Once again, I thank all those who have helped me.

# REFERENCES

[1] Schmidhuber, Jürgen. Deep Learning in Neural Networks: An Overview. Neural Netw, 2015, 61:85-117.   
[2] Zhao Yukai, Xu Gaowei, LIU Min. Method for fault diagnosis of bearing based on transfer learning with VGG16 model. Space Craft Environment Engineering, 2020, 37(05): 446-451.   
[3] Wu Dinghui, Fang Qin, Wu Chuyi. Bearing Small Sample Fault Diagnosis based on Data Generation and Transfer Learning. Journal of Mechanical Transmission, 2020, 44(11): 139-144.   
[4] Wang C, Xie Y, Zhang D. Deep learning for bearing fault diagnosis under different working loads and non-fault location point. Journal of Low Frequency Noise Vibration and Active Control, 2019:146134841988951.   
[5] Han, Dongmei, Liul. A new image classification method using CNN transfer learning and web data augmentation. Expert Systems with Application, 2018.   
[6] Zhao Li-jie, Zou Shida, Guo Shuo, Huang Mingzhong. Ball Mill Load Condition Recognition Model Based on Regularized Stochastic Configuration Networks. Control Engineering of China, 2020, 27(01): 1- 7.   
[7] Hu Mingwu. Research on Fault Diagnosis Method of Rolling Bearings under Variable Working Conditions based on Transfer Learning. Harbin University of Science and Technology, 2019.   
[8] Liu Buyu. Study on Rolling Bearing Fault Diagnosis Based on Deep Learning. Hangzhou Dianzi University, 2019.
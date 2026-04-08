# A domain mapping transfer learning method for fault diagnosis based on current signal

Zhenzhen He OPT Machine Vision Tech Co.， Ltd. Dongguan, China hezhenzhen@optmv.com

Weiqi Lin   
School of Mechanical Engineering   
Dongguan University of Technology Dongguan, China 221204033@dgut.edu.cn   
Shaohui Zhang   
School of Mechanical Engineering   
Dongguan University of Technology   
Dongguan, China   
zhangsh@dgut.edu.cn Zhaoqian Wu   
School of Mechanical Engineering   
Dongguan University of Technology Dongguan, China wuzhaoq@dgut.edu.cn   
Fei Jiang\*   
School of Mechanical Engineering   
Dongguan University of Technology   
Dongguan, China   
jiangfei@dgut.edu.cn   
Tel: $+ 8 6$ 18588573716

Abstract—Deep learning technology has been widely used in fault diagnosis to ensure the stable operation of equipment. However, the excellent performance of deep learning-based fault diagnosis highly depends on a large number of high-quality training samples. And most of existing methods are based on vibration signals, which are difficult to obtain. Therefore, a domain mapping transfer learning method is proposed to achieve high precision fault diagnosis based on current signals under variable operating conditions. Firstly, the distribution alignment of cross-domain sample is achieved by optimizing a mapping function, so as to reduce the influence of domain offset effect on the accuracy of the model. And this process is thought of as mapping the source domain sample to the target domain. Secondly, the one-dimensional convolutional neural network model is trained using mapped source domain sample, achieving high diagnostic accuracy on target domain. The experiment on gearbox datasets shows feasibility and superiority of the proposed method.

Keywords—fault diagnosis, domain mapping, convolutional neural network, transfer learning

# I. INTRODUCTION

Rotating equipment is a vital component of industrial systems [1,2]. And the damage and failure of components may cause serious losses during operation [3]. In order to preserve the stable operation of industrial systems, developing effective and accurate fault diagnosis methods is of great significance.

Recently, deep learning technologies have been widely used for fault diagnosis due to their powerful modeling and characterization abilities [4]. However, excellent performance of deep learning-based fault diagnosis method dependent on the assumption that the training set and the test set obey the same distribution. In practical industrial applications, it is difficult to collect enough data that obey a single distribution due to the complex and changeable working environment. Consequently, traditional deep learning methods show poor generalization performance in practical industrial applications. Aiming this problem, transfer learning-based fault diagnosis methods are developed. Transfer learning can learn the knowledge of the data in the source domain and transfer it to a related but different distributed target domain for relearning, reducing the empirical risk of the model on the target domain. And they have received a lot of attention in the field of fault diagnosis. Wu et al. [5] combined the long-short term memory recurrent neural network model and the joint distribution adaptation method for bearing fault diagnosis. Cheng et al. [6] proposed a novel Wasserstein distance-based transfer learning model to learn domain feature representations and minimize distributions between the source and target domains. Li et al. [7] developed a partial deep transfer diagnosis model based on multi-representation structure intraclass compact and doublealigned domain adaptation. Guo et al [8] proposed a deep convolutional transfer learning network, which consists of condition recognition module and domain adaptation module. Li et al [9] proposed a domain adversarial graph convolutional network, which comprehensively consider the structural information of the data, so as to achieve high-precision diagnosis under the condition of variable speed. Transfer learning methods have achieved good achievements in the field of fault diagnosis, and it still has the potential to develop, especially for processing driver end signals.

Existing fault diagnosis methods are mainly based on vibration signals, but they have some obvious disadvantages: (1) susceptible to external noise [10]; (2) the equipment to collect the signal is expensive; (3) limited to easily accessible systems. However, the stator current of the motor can be collected without additional sensors and is not easily affected by the external environment [11]. This provides a new idea for developing low cost and high precision fault diagnosis methods, and some related studies have also appeared. Chai et al. [12] proposed a dual parameters optimized resonancebased signal sparse decomposition method to decompose a complex signal into a high and low resonance component, achieving gear fault diagnosis. Li et al. [13] built a deep learning model with modified current spectrum by exponential coefficient as training data, thus accurate fault classification results can be obtained. Gong et al. [14] proposed a method consisting of appropriate current frequency and amplitude demodulation algorithms and a 1Pinvariant power spectrum density algorithm for bearing fault diagnosis. However, limited by the inconspicuous current fault characteristics, the performance of fault diagnosis methods based on current signals is still not ideal. It is important to improve the performance of models based on current signals, especially the data-driven methods.

In this paper, a domain mapping transfer learning method is proposed to realize fault diagnosis based on current signal under varying working conditions. Firstly, the proposed method eliminates the influence of domain shift effect through the domain mapping method, so that the data distribution of source domain and target domain is consistent. And the mapped source domain data is used as training data, and the target domain is used as test data, which are input into the 1D convolutional neural network to achieve effective fault classification.

# II. APPROACH

# A. Problem Definition

In this paper, $\pmb { D } ^ { s }$ and $\pmb { D } ^ { t }$ represent the source and target domains respectively. Sample in the source and target domain are respectively expressed $\pmb { x } ^ { s } \in \pmb { D } ^ { s }$ , $\mathbf { \boldsymbol { x } } ^ { t } \in \mathbf { \boldsymbol { D } } ^ { t }$ . Specially, the source and target domains are subject to different data distributions, $P ( x ^ { s } ) { \neq } P ( x ^ { t } )$ . And the i- $t h$ sample is represented as $x _ { i }$ . The label space is denoted as $\gamma { = } \{ 1 , 2 , . . . , k \}$ , which contains $k$ classification. And the main purpose of this paper is to reduce the influence of domain shift effect and train a deep learning diagnostic model with low empirical risk on the target domain through source domain samples.

# B. Domain mapping method

In order to reduce the impact of domain shift effect on deep learning model, an alignment function, shown in Eq (1) was designed to align the data distribution by constructing a mapping matrix. And the mapping matrix $\pmb { A }$ can be computed by optimizing Eq. (1).

$$
F ( A ) = \left\| X ^ { t } A - X ^ { s } \right\| _ { F } ^ { 2 }
$$

where $X ^ { t }$ is the target domain data, $X ^ { s }$ is the source domain data.

When Eq. (2) is satisfied, the optimal solution of Eq. (1) is found. And the mapping matrix that makes Eq. (2) valid derived as follows.

$$
\begin{array} { c } { { X ^ { t } A = X ^ { s } } } \\ { { \ } } \\ { { ( X ^ { t } ) ^ { T } X ^ { t } A = ( X ^ { t } ) ^ { T } X ^ { s } } } \\ { { \ } } \\ { { A = [ ( X ^ { t } ) ^ { T } X ^ { t } ] ^ { - 1 } ( X ^ { t } ) ^ { T } X ^ { s } } } \end{array}
$$

In order to improve the generalization performance of the model, a penalty coefficient term is added to the Eq. (4):

$$
\ b { A } = [ ( \ b { X } ^ { t } ) ^ { T } \ b { X } ^ { t } + \lambda \ b { I } ] ^ { - 1 } ( \ b { X } ^ { t } ) ^ { T } \ b { X } ^ { s }
$$

where $\lambda$ is the penalty coefficient.

Through the expression of mapping matrix $\pmb { A }$ , we redefine Eq. (5) to Eq. (2), which is the proposed domain mapping method. And the expression for the final source domain data is as follows.

$$
X _ { m } ^ { s } = X ^ { t } [ ( X ^ { t } ) ^ { T } X ^ { t } + \lambda I ] ^ { - 1 } ( X ^ { t } ) ^ { T } X ^ { s }
$$

where $X _ { m } ^ { s }$ is the mapped source domain data.

# $C .$ . 1D convolutional neural network

Convolutional neural network (CNN) is one of the most important structures in deep learning. 1D CNN has received a lot of attention in the field of fault diagnosis, which often deals with one dimensional signal. Put it in a general context, we introduce the 1D CNN model as follows, and Fig.1 shows the basic structure.

The most basic components of a CNN are a convolutional layer and a pooling layer. The main role of the convolutional layer is to extract useful features of the signal through the convolution operation. Input data is processed by stacking trainable convolution layers to learn the appropriate representation of the input. According to the "local connectivity" theorem, neurons in one layer are only connected to a small region of the previous layer. Simply, it is

just a sliding dot product between the input and the kernel.   
And convolution operation is defined as follows.

$$
x \otimes k = \sum _ { j = 1 } ^ { n } x ( i + j ) \cdot k ( j )
$$

where $j$ is a dummy variable and $\circledast$ denotes the convolution operation, $x$ is the input data and $k$ is the convolution kernel.

Pooling layers are often used to reduce data dimensionality, which helps to reduce information redundancy and model complexity. It also provides the translation invariant property of the CNN model, which is needed for signal analysis [15]. The pooling layer fixes a sliding window in the data dimension direction, and retains or replaces the data in the original position by some data filtering method.

In a classification task, the number of neurons in the output layer is the number of sample classes. Softmax is often used as an activation function for the output layer, where each output neuron represents the probability that the input sample belongs to a certain class. During the training process, the parameters of the network are optimized according to the backpropagation algorithm to minimize the loss function.

![](images/91202d23be1eced39c4d31a42efa26d1ddb5ad5de25a67dd86d5c3c7075fafdf.jpg)  
Fig. 1 One-dimensional convolutional neural network structure

# D. Domain mapping transfer learning method

In order to realize effective fault diagnosis based on current signal under varying working conditions. A domain mapping method is proposed to reduce the impact of domain shift effect between signals in different working conditions. And the 1D-CNN model is applied to extract current signal features, achieving high-accuracy fault diagnosis. The specific algorithm implementation steps are as follows, and the model flow chart is shown in Fig. 2.

![](images/07476e5a92a6dca819b7e1a715940b49972a63732946562d5b81e4496e4a09ab.jpg)  
Fig.2 Domain mapping transfer learning model

Step 1. Data mapping: The mapping matrix required to map cross-domain data is constructed based on Eq. (5). Then, based on formula 6, the corresponding optimization problem is solved at this time. And this process is considered to map the source domain data to the target domain, so that the data distribution is consistent.

Step 2. Training 1D-CNN model: The mapped source domain data as the training sample, and the target domain data as the test sample, are input into the 1D-CNN model. The model parameters are optimized by feedback of gradient descent algorithm to obtain the model with minimum empirical risk on the target domain data.

# III. EXPERIMENTS

In this section, feasibility and superiority of the proposed model are proved on two datasets, the first dataset came from the fan gearbox platform and the other is an open-source dataset from University of Paderborn. And the performance of five other models (CDANN+E [16], DANN [17], CORAL [18], MK-MMD [19], and DAGCN [20]) is compared under the same experimental settings and data sets. In addition, five experiments are performed to reduce the error caused by randomness, and the mean value is provided.

# A. Fan gearbox dataset description

The experimental platform is shown in Fig. 3, which consists of a drive motor, a gearbox, a torque sensor, a planetary gearbox, and a turbine dynamometer. Five different health conditions set on the fan gearbox test bench, namely normal, plane gear broken, ring fault left, ring fault right, and sun gear broken.

![](images/63c824c864a0d420180a07d497fa5df1d19326d884e5a283ec6835c29bc82c1d.jpg)  
Fig. 3 Fan gearbox test bench

Besides, the fan speed and load are taken as variables to collect data of length 51200. The first group of data is collected by fixing the fan speed to $3 0 0 \ \mathrm { r p m }$ and using different loads $( 0 , 2 ,$ , and $4 \mathrm { N / m } \mathrm { \Omega }$ ). In the second group, the load of the fan is fixed as $0 ~ \mathrm { N / m }$ , and the data is collected under different speed (300, 480, and $6 0 0 ~ \mathrm { r p m }$ ). And one working condition represents a data domain and a transfer task, for example, in the same speed data set, with task 1 as the source domain and task 2 as the target domain, it is denoted by $T _ { 1 , 2 }$ . The specific data situation is shown in Table 1.

Table 1 Specific data situation   

<table><tr><td rowspan=2 colspan=1>Data set</td><td rowspan=1 colspan=2>Working condition</td><td rowspan=2 colspan=1>Task</td></tr><tr><td rowspan=1 colspan=1>Load(N/m)</td><td rowspan=1 colspan=1>Speed(rpm)</td></tr><tr><td rowspan=3 colspan=1> same speed</td><td rowspan=1 colspan=1>0</td><td rowspan=3 colspan=1>300</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=3 colspan=1>same load</td><td rowspan=3 colspan=1>0</td><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>0</td></tr><tr><td rowspan=1 colspan=1>480</td><td rowspan=1 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>600</td><td rowspan=1 colspan=1>2</td></tr></table>

All the model structure and parameters are set to the same, which are the same five convolution layers, but different loss functions. Besides, the training epoch is set to 200, and the initial learning rate is 0.001, but the learning rate decays to 0.0001 when the epoch is 150.

# B. Experiment results of fan gearbox dataset analysis

It can be seen from Fig. 4 that the proposed model DMTLM has the highest average diagnostic accuracy for all transfer tasks in both datasets, the diagnostic accuracy for the same speed and load case is $84 \%$ and $8 1 \%$ , respectively. And the diagnostic accuracies of other comparable models are CDANN $+ \mathrm { E }$ , $51 \%$ and $3 8 \%$ , DANN, $50 \%$ and $3 9 \%$ , CORAL, $42 \%$ and $3 3 \%$ , MK-MMD, $4 7 \%$ and $34 \%$ , DAGCN $5 5 \%$ , and $4 1 \%$ respectively, at the same speed and working condition. Moreover, the diagnostic accuracy of the proposed model is about $2 9 \%$ and $40 \%$ higher than that of the second model DAGCN. And it outperforms CORAL, the least accurate model, by $42 \%$ and $4 8 \%$ . Compared with other transfer learning models, even though the same backbone network structure is used, the proposed domain mapping method can reduce the influence of domain shift effect on the diagnostic model more effectively, so as to obtain the highest diagnostic accuracy.

![](images/96a24b1d0f1f7dc966c932936e5d95d6e87f4c187a7c29091420b84995384265.jpg)  
Fig. 4 Diagnostic accuracy for all models: (a) accuracy in same speed condition; (b) accuracy in same load condition.

Fig. 5 and Fig. 6 show that diagnostic accuracy results of all transfer task in same speed and load condition. It can be seen that the diagnostic accuracies of the proposed model are almost above $80 \%$ , except for $\mathrm { T } _ { 2 , 1 }$ , $78 \%$ under the same load condition. But the accuracy of other comparison models under the same task $\mathrm { T } _ { 2 , 1 }$ , the highest accuracy is only $4 6 \%$ , and the lowest is even $1 9 \%$ . In addition, it can be seen from the results that all models perform poorly under $\mathrm { T _ { 0 , 1 } }$ , but the proposed DMTLM can achieve $8 1 \%$ and $8 3 \%$ diagnostic accuracy respectively under the same speed and load conditions. Importantly, the performance of the proposed model is the most stable in all transfer tasks. The difference between the highest and lowest accuracy on each task is only $1 1 \%$ and $14 \%$ respectively. And in the task without the domain shift effect, the difference is only $4 \%$ and $3 \%$ . The difference of the maximum and minimum accuracy of other models is more than $50 \%$ , regardless of the influence of domain shift effect. Due to the high harmonic content and noise of the current signal and the low fault signal, the fault characteristics are difficult to extract, and the traditional deep learning model is difficult to achieve an ideal performance. However, the above experimental results can effectively prove that the proposed model can be effectively applied in fault diagnosis based on current signals and shows strong robustness.

![](images/129ac3d5de81eb41d1d16d5ea4ecda2ff5a28f1db9c5f7eb4fede2f895cb2e5c.jpg)  
Fig. 5 Diagnostic accuracy results of all transfer task in the same speed.

![](images/f53441a065600272b0ff119a2a28bd1bfae87cf5ed8d6ca1214005befe021504.jpg)  
Fig. 6 Diagnostic accuracy results of all transfer task in the same load.

# C. Bearing dataset description

In bearing experiment, there are also two group of experimental datasets used to verify the superiority of the proposed model. And each group of the datasets has three different working conditions and five different states of health, and their specific parameters are shown in Table 2 and Table 3. In addition, raw signals will be divided into subsamples of 1024 in length. Different from the previous experiment, the length of data was 256000. And training parameters of models were also set as same as previous experiment.

Table 2 Specific data situation   

<table><tr><td colspan="3">Working condition</td><td rowspan="2">Task</td></tr><tr><td>Load(N/m)</td><td>Radial force/N</td><td>Speed(rpm)</td></tr><tr><td>0.1</td><td>1000</td><td rowspan="3">1500</td><td>0</td></tr><tr><td>0.7</td><td>400</td><td>1</td></tr><tr><td>0.7</td><td>1000</td><td>2</td></tr></table>

Table 3 Bearing health status   

<table><tr><td rowspan=1 colspan=1>Status</td><td rowspan=1 colspan=1>Location</td><td rowspan=1 colspan=1>Extent</td><td rowspan=1 colspan=1>Method</td><td rowspan=1 colspan=1>Condition</td></tr><tr><td rowspan=1 colspan=1>K001</td><td rowspan=1 colspan=1>/</td><td rowspan=1 colspan=1>health</td><td rowspan=1 colspan=1>/</td><td rowspan=5 colspan=1>1</td></tr><tr><td rowspan=1 colspan=1>KA03</td><td rowspan=1 colspan=1>OR</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>electric engraver</td></tr><tr><td rowspan=1 colspan=1>KA05</td><td rowspan=1 colspan=1>OR</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>electric engraver</td></tr><tr><td rowspan=1 colspan=1>KI03</td><td rowspan=1 colspan=1>IR</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>electric engraver</td></tr><tr><td rowspan=1 colspan=1>KI07</td><td rowspan=1 colspan=1>IR</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>electric engraver</td></tr><tr><td rowspan=1 colspan=1>K001</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>health</td><td rowspan=1 colspan=1>/</td><td rowspan=5 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>KA01</td><td rowspan=1 colspan=1>OR</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>EDM</td></tr><tr><td rowspan=1 colspan=1>KA03</td><td rowspan=1 colspan=1>OR</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>electric engraver</td></tr><tr><td rowspan=1 colspan=1>KI01</td><td rowspan=1 colspan=1>IR</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>EDM</td></tr><tr><td rowspan=1 colspan=1>KI07</td><td rowspan=1 colspan=1>IR</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>electric engraver</td></tr></table>

# D. Experiment results of bearing dataset analysis

Fig. 7 illustrates that the proposed DMTLM outperformed the other five transfer models, achieving the highest diagnostic accuracy $8 8 \%$ and $89 \%$ in condition 1 and condition 2. And the diagnostic accuracies of other models are $\mathrm { C D A N N + E }$ , $3 8 \%$ and $3 9 \%$ , DANN, $40 \%$ and $3 9 \%$ , CORAL, $3 7 \%$ and $3 9 \%$ , MK-MMD, $3 8 \%$ and $3 9 \%$ , DAGCN $3 7 \%$ , and $3 8 \%$ respectively. More obviously, diagnostic accuracy of DMTLM is about $50 \%$ higher than the other five models. These results fully demonstrate the superiority of the proposed DMTLM in diagnostic accuracy.

![](images/a67e80352fa1b5c2521abf771a4af6df874bccebb9a4f0364cb040c1b5443011.jpg)  
Fig. 7 Diagnostic accuracy for all models: (a) accuracy in condition 1; (b) accuracy in condition 2.

Fig. 8 and Fig. 9 show that diagnostic results of all transfer tasks in condition 1 and 2. It can be seen that the accuracy of the proposed model can reach more than $80 \%$ for each transfer tasks in both condition 1 and condition 2. And the difference between the highest and lowest accuracy is no more than $10 \%$ in all transfer tasks. However, the diagnostic accuracy of other comparison models varies greatly on each transfer task, even up to $90 \%$ difference. Like the previous experimental results, these results can also well demonstrate the strong robustness of the proposed model.

![](images/933b628721221633f49bbe7f623beef2f1f3ad0a39b2fd6d6525048df6d6f2d9.jpg)  
Fig. 8 Diagnostic accuracy results of all transfer task in condition 1

![](images/fa2e4cbe10eec353868a595e9e009743dff2a82dd78f10a63c94d96dd5a72984.jpg)  
Fig. 9 Diagnostic accuracy results of all transfer task in condition 2

# IV. CONCLUSION

In this paper, a domain mapping transfer learning model, is proposed for improving the accuracy based on the current signal under varying conditions. Through comparison with the other five models, the superiority and feasibility of this model is demonstrated. In general, the proposed DMTLM model shows high diagnostic accuracy and strong generalization performance in different fault diagnosis tasks. The main contributions of this paper are as follows:

(1) A domain mapping method is proposed to achieve the distribution alignment of cross-domain data, thus the influence of domain transfer effect on model accuracy due to different working conditions is reduced.   
(2) A novel model called domain mapping transfer learning model is proposed to improve the accuracy of fault diagnosis based on current signals, and the proposed model shows strong robustness in different transfer tasks.

# ACKNOWLEDGMENT

This work was supported by the National Natural Science Foundation of China under Grant 51975121.

# REFERENCES

[1] F. Jiang, K. Ding, S. Zhang, Z. Wu, and G. He, “Vibration response mechanism of fixed-shaft gear train with cracks based on rigid-flexible coupling dynamics and signal convolution model,” Mechanical Systems and Signal Processing, vol. 198, p. 110417, Sep. 2023.

[2] J. Zhang, J.S. Dhupia, C.J. Gajanayake, Stator Current Analysis From Electrical Machines Using Resonance Residual Technique to Detect Faults in Planetary Gearboxes, IEEE Trans. Ind. Electron. 62 (2015).   
[3] Y. Qin, Y. Mao, B. Tang, Y. Wang, and H. Chen, “M-band flexible wavelet transform and its application to the fault diagnosis of planetary gear transmission systems,” Mechanical Systems and Signal Processing, vol. 134, p. 106298, Dec. 2019.   
[4] R. Liu, F. Wang, B. Yang, and S. J. Qin, “Multiscale Kernel Based Residual Convolutional Neural Network for Motor Fault Diagnosis Under Nonstationary Conditions,” IEEE Trans. Ind. Inf., vol. 16, no. 6, pp. 3797–3806, Jun. 2020.   
[5] Z. Wu, H. Jiang, K. Zhao, and X. Li, “An adaptive deep transfer learning method for bearing fault diagnosis,” Measurement, vol. 151, p. 107227, Feb. 2020.   
[6] C. Cheng, B. Zhou, G. Ma, D. Wu, and Y. Yuan, “Wasserstein distance based deep adversarial transfer learning for intelligent fault diagnosis with unlabeled or insufficient labeled data,” Neurocomputing, vol. 409, pp. 35–45, Oct. 2020.   
[7] W. Li, Z. Shang, M. Gao, F. Liu, and H. Liu, “Intelligent fault diagnosis of partial deep transfer based on multi-representation structural intraclass compact and double-aligned domain adaptation,” Mechanical Systems and Signal Processing, vol. 197, p. 110412, Aug. 2023.   
[8] L. Guo, Y. Lei, S. Xing, T. Yan, and N. Li, “Deep Convolutional Transfer Learning Network: A New Method for Intelligent Fault Diagnosis of Machines With Unlabeled Data,” IEEE Trans. Ind. Electron., vol. 66, no. 9, pp. 7316–7325, Sep. 2019.   
[9] T. Li, Z. Zhao, C. Sun, R. Yan, and X. Chen, “Domain Adversarial Graph Convolutional Network for Fault Diagnosis Under Variable Working Conditions,” IEEE Trans. Instrum. Meas., vol. 70, pp. 1–10, 2021.   
[10] T. Han, B.-S. Yang, W.-H. Choi, and J.-S. Kim, “Fault Diagnosis System of Induction Motors Based on Neural Network and Genetic Algorithm Using Stator Current Signals,” International Journal of Rotating Machinery, vol. 2006, pp. 1–13, 2006.   
[11] D. T. Hoang and H. J. Kang, “A Motor Current Signal-Based Bearing Fault Diagnosis Using Deep Learning and Information Fusion,” IEEE Trans. Instrum. Meas., vol. 69, no. 6, pp. 3325–3333, Jun. 2020.   
[12] N. Chai, M. Yang, Q. Ni, and D. Xu, “Gear Fault Diagnosis Based on Dual Parameter Optimized Resonance-Based Sparse Signal Decomposition of Motor Current,” IEEE Trans. on Ind. Applicat., vol. 54, no. 4, pp. 3782–3792, Jul. 2018.   
[13] F. Li, X. Pang, and Z. Yang, “Motor current signal analysis using deep neural networks for planetary gear fault diagnosis,” Measurement, vol. 145, pp. 45–54, Oct. 2019.   
[14] X. Gong and W. Qiao, “Bearing Fault Diagnosis for Direct-Drive Wind Turbines via Current-Demodulated Signals,” Industrial Electronics, IEEE Transactions on, vol. 60, no. 8, pp. 3419–3428, Apr. 2013.   
[15] L. Zhang, Q. Fan, J. Lin, Z. Zhang, X. Yan, and C. Li, “A nearly endto-end deep learning approach to fault diagnosis of wind turbine gearboxes under nonstationary conditions,” Engineering Applications of Artificial Intelligence, vol. 119, p. 105735, Mar. 2023.   
[16] M. Long, Z. Cao, J. Wang, and M. I. Jordan, "Conditional Adversarial Domain Adaptation," Advances in neural information processing systems, vol. 31, pp. 1640-1650, 2018.   
[17] Y. Ganin, E. Ustinova, H. Ajakan,P. Germain, H. Larochelle, and F. Laviolette, "Domain-adversarial training of neural networks," The Journal of Machine Learning Research, vol. 17, no.1, pp. 2096–2030, 2016   
[18] B. Sun and K. Saenko, "Deep CORAL: Correlation Alignment for Deep Domain Adaptation." European conference on computer vision, vol. 9915, pp. 443-450, 2016.   
[19] M. Long, Y. Cao, Z. Cao, J. Wang, and M. I. Jordan, "Transferable Representation Learning with Deep Adaptation Networks," IEEE Transactions on Pattern Analysis Machine Intelligence, vol. 41, no. 12, pp. 3071-3085. 2019   
[20] T. Li, Z. Zhao, C. Sun, R. Yan, and X. Chen, "Domain Adversarial Graph Convolutional Network for Fault Diagnosis Under Variable Working Conditions," IEEE Transactions on Instrumentation and Measurement, vol. 70, pp. 1-10, 2021.
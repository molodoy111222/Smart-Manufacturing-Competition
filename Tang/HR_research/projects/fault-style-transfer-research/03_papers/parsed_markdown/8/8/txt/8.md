# A Signal-End Data Augmentation Method for Mechanical Fault Diagnosis Based on Self-Sensing Motor Driver

Yuan Yao   
College of Electrical Engineering   
Henan University of Technology Zhengzhou, China yuanyaoscholar@haut.edu.cn   
Bin Xie   
School of Artifical Intelligence and   
Automation   
Huazhong University of Science and   
Technology   
Wuhan, China   
xiebintill@hust.edu.cn   
Yu Hao   
Department of Criminal Science and   
Technology   
Henan Police College   
Zhengzhou, China   
1bobhy1@163.com   
Bing Li   
College of Electrical Engineering   
Henan University of Technology   
Zhengzhou, China   
bing_l@haut.edu.cn   
Binquan Li   
College of Electrical Engineering   
Henan University of Technology   
Zhengzhou, China   
lbq@haut.edu.cn   
Yesong Li   
School of Artificial Intelligence and   
Automation   
Huazhong University of Science and   
Technology   
Wuhan, China   
d201980758@hust.edu.cn

Abstract—The performance of diagnosis model highly depends on the amount and quality of data used in training. However, it is difficult to collect sufficient fault data in practical applications, especially under different operation conditions. To overcome this problem, a signal-end data augmentation method is proposed to provide adequate fault data for mechanical fault diagnosis under different speeds. Firstly, the self-sensing motor driver is used to collect monitoring signals, which not only contains faulty information but also operation conditions. Secondly, based on the dynamics of mechatronic system and mechanism of fault, the monitoring signals are decomposed into three components, and utilized to augment synthetic data. Finally, the proposed method is validated by signals obtained from a test rig with self-sensing motor driver under different speeds. Experimental results show that the proposed method can effectively bridge the gap between different working conditions and solve the few-shot problem.

Keywords—data augmentation, Self-sensing motor driver, fault diagnosis, few-shot learning

# I. INTRODUCTION

The condition monitoring and fault diagnosis of mechatronic systems can reduce unexpected breakdowns of machinery and improve manufacturing efficiency. Modelbased and data-driven methods are two main approaches for diagnosis [1]. Model-based methods provide insights into fault mechanisms and operational principles based on physical models. Thus, the performance of model-based method highly depends on the prior knowledge and modeling accuracy. While data-driven approaches are built based on machine learning technologies and highly data-dependent [2].

Nowadays, data-driven method has become the main direction of fault diagnosis research. Traditional artificial intelligence (AI) methods, including principal component analysis (PCA) and support vectors machines (SVM), have been applied in fault diagnosis, as well as more complex deep neural network (DNN) models. With the improvements and increases in algorithmic approaches, computational power and data volumes, deep neural networks can automatically extract features from large volume of data with little prior knowledge. Lots of studies have been conducted to investigate model optimizations and training strategies of DNNs, such as domain adaption [3], multimodal fusion [4] and attention mechanism [5]. While in recent years, more and more AI pioneers have paid attention on the data used in deep learning models [6].

In industrial applications, the data problem has increasingly become an important research field that limits the performance and effectiveness of data-driven fault diagnosis [7]. The problem can be divide into three aspects, including data acquisition, model training and evaluation stages. The signal acquisition and model training stages are concerned in this paper.

Firstly, in data acquisition stage, traditional data acquisition approaches based on external sensor can only collect one-fold signal [8]. Therefore, multi-sensor monitoring and data fusion methods have been employed to comprehensively percept the condition of mechatronic systems. In [9], the degradation information from multisensor signals have been used in remaining useful life prediction. However, more sensors may affect normal operation, and bring additional cost, as well as the heterogeneous types of data collected. Moreover, the missing values and outliers caused by unpredictable disturbances in signal acquisition stage also degrade the performance. To solve this problem, some researchers [8], [10] used the motor drive system as a sensor to monitoring the condition of its mechanical load. In this way, the current, torque, power, speed and position signals can be obtained in the motor control process, which makes the motor driver becomes a multi-physical sensor.

Secondly, in model training stage, various deep learning models, such as convolutional neural network (CNN), recurrent neural network (RNN) and deep belief network (DBN), have been implemented to explore the intrinsic information embedded in data. However, the data collected may have inherent defects, including limited quantity, imbalanced categories, and unpredictable operation conditions, due to the fact that fault state only play a short duration. These factors are formulated as the few-shot problem [11], which reduces the generalizability of diagnostic models. Thus, efforts have been made on both model architecture optimization and data augmentation. For model architecture optimization, the self-supervised feature learning [12] and meta learning [13] has been used in gearbox and bearing fault diagnosis. For data augmentation, the adversarial network is used by Zhou et al [14] and Zhao et al [15] to rebalance the samples in each classes based on the data distribution. Moreover, in bearing fault diagnosis, the phenomenological model is developed to generate simulated vibration signals with high interpretability [16].

Thirdly, in the evaluation of AI models, the correct labels or annotations of data are necessary. But in manufacturing, the human manual labelling can be expensive, while data annotation errors are unavoidable. Though, unsupervised learning methods, like broad learning [17] and auto-encoder [18], are utilized to deal with the problem of insufficient labels. The interpretability and confidence of obtained labels and annotations need more validation.

In this paper, the ball screw feed drive system is concerned, and efforts have been devoted in the data augmentation for different working conditions. Firstly, the self-sensing motor driver is leveraged to sample signals with the same storage format and sampling rate. Second, a signal-end data augmentation method is proposed to synthetize sufficient data for different working conditions. The main contribution of this work is the proposal of a novel data augmentation method for AI models in in real scenarios, in which theoretical analysis of operation states and fault mechanism are combined with measured data to synthetize training data.

# II. CONDITION MONITORING BASED ON SELF-SENSING MOTOR DRIVER

In this paper, a permanent magnet synchronous motor (PMSM) under field-oriented control strategy is used as the self-sensing monitor to monitor the working conditions of mechanical loads and drivetrains. According to former studies [7], [8], the mechanical faults can be reflected on the load torque $\mathrm { T } _ { l }$ and electromagnetic torque $\mathrm { T } _ { e }$ :

$$
\mathrm { T } _ { l } = \mathrm { T } _ { l h } + \mathrm { T } _ { l f }
$$

$$
\mathrm { T } _ { e } = J \cdot d \Omega / d t + \mathrm { T } _ { l } + \mathrm { T } _ { 0 }
$$

where $\mathrm { T } _ { l h }$ is the healthy torque component and $\mathrm { T } _ { l f }$ is the faulty torque component, $J$ is the inertia, $\Omega$ is the rotational speed and $\mathrm { T } _ { 0 }$ is the no-load torque of motor. When the $\mathrm { d }$ -axis current is assigned to 0, a linear relationship between $\mathrm { T } _ { e }$ and the q-axis current $i _ { q }$ can be obtained:

$$
\mathrm { T } _ { e } = n _ { p } \psi _ { f } i _ { q }
$$

where $n _ { p }$ is the number of pole pairs, $\psi _ { f }$ is the flux linkage which is supposed to be constant in ideal condition. It can be seen from (1) to (3) that the faulty torque component $\mathrm { T } _ { l f }$ can be directly reflected on $i _ { q }$ , which can be extracted from motor control process:

$$
i _ { q } = \left( 1 / n _ { p } / \psi _ { f } \right) \cdot \left( J \cdot d \Omega / d t + \mathrm { T } _ { 0 } + \mathrm { T } _ { l h } + \mathrm { T } _ { l f } \right)
$$

On the basis of $\mathbf { q }$ -axis current, various kinds of signals, including motor torque, power, and position, can be extracted or observed from motor control process and employed in condition monitoring. In this way, the motor driver not only acts as the actuator, but also can be used as a sensor for mechatronic systems.

# III. SIGNAL-END DATA AUGMENTATION METHOD

# A. Overview of proposed method

In industrial applications, there are often limit fault samples, and the changes in working conditions are frequent. With a limit amount of fault samples in few working conditions, it is difficult for AI models to learn discriminative and representative fault features. Therefore, in this article, a signal-end data augmentation method is proposed to directly generate data for diagnosis models. The basic ideal of proposed method lies on (4) that $\mathsf { q }$ -axis current is composed of multiple sub-signals with clear physical meanings. Therefore, the q-axis current is decomposed into three subsignals:

(1) Operation state signal: The signal stands for normal operation state, including the components related to no-load torque $\mathrm { T } _ { 0 }$ , healthy torque $\mathrm { T } _ { l h }$ , and the production of the differential of speed and inertia $( J \cdot d \Omega / d t )$ .

(2) Faulty signal: The signal reflects all the abnormal factors, including the mechanical failures, electrical abnormalities and sensor faults.

(3) Noise component: The noise component represents the signal from environment noise, sampling noise, quantization noise and other noise sources. Moreover, other unpredictable disturbances also contribute to the noise component.

The schematic diagram of fault diagnosis with proposed method is shown in Fig. 1. New ${ \bf q }$ -axis current signals are augmented by two real measured signals based on the decomposition and synthesis of operation state signal, faulty signal and noise component. According to combinations and permutations, $2 n$ measured $\mathsf { q }$ -axis current samples at two different speeds can synthetize $n ^ { 2 }$ augmented samples at completely new working conditions. Then, a larger dataset can be generated and later fed into the model training process.

# $B _ { \cdot }$ . The extraction of operation state signal

According to (4) and former analysis, the operation state signal $O _ { c }$ can be derived as:

![](images/7441d1dbbde1e494611325d0cbcb08f2371d6fda956406676bf81566ba01bad9.jpg)  
Fig. 1. The schematic diagram of fault diagnosis with signal-end data augmentation method

$$
O _ { c } = \left( 1 / n _ { p } / \psi _ { f } \right) \cdot \left( J \cdot d \Omega / d t + \mathrm { T } _ { 0 } + \mathrm { T } _ { l h } \right)
$$

Under stable operation condition with constant speed, the $\mathrm { T } _ { 0 }$ and $\mathrm { T } _ { l h }$ are constant torque component. Meanwhile, $d \Omega / d t$ can be approximate to 0, if the speed fluctuations is neglected. In this way, the operation state signal can be supposed to a constant value.

Based on these assumption and theoretical analysis, the mean values of two measured $\mathbf { q }$ -axis current signal at different rotational frequencies, $f _ { r 1 }$ for the first one and $f _ { r 2 }$ for the second one, are utilized to calculated the operation state signals. Then, these operation state signals are used to synthetize a new operation state signal:

$$
O _ { c 3 } = ( O _ { c 2 } - O _ { c 1 } ) / ( f _ { r 2 } - f _ { r 1 } ) \cdot ( f _ { r 3 } - f _ { r 1 } ) + O _ { c 1 }
$$

where $O _ { c 1 }$ and $O _ { c 2 }$ are the mean values of measured q-axis current $i _ { q 1 }$ and $i _ { q 2 }$ at rotational frequencies $f _ { r 1 }$ and $f _ { r 2 }$ , and the operation state signal is represented as $O _ { c 3 }$ at rotational frequency $f _ { r 3 }$ . Therefore, the augmented operation state signal is obtained.

# $C .$ . The extraction of faulty signal

In mechatronic systems, faulty signals originated from the mechanical failures, electrical abnormalities and sensor faults. Based on former studies, most mechanical faults can be observed in spectrum. Meanwhile, the electrical abnormalities, such as the rotor slot effect [19], and sensor faults [20] can also be formulated as unexpected harmonics in frequency domain. Thus, the dominant components at specific frequencies in spectrum should be concerned. In this paper, the periodic mechanical failures are considered. Thus, the spectrum of target signal is calculated and the first five dominant components in frequency domain are measured to established the synthetic spectrum to formulate the augmented faulty signal. With the assumption that all dominant components are related to rotational frequency, the frequencies of dominant components can be settled as:

$$
f _ { d 3 } ^ { i } = f _ { d 1 } ^ { i } \cdot f _ { r 3 } / f _ { r 1 } \qquad i = 1 , 2 , 3 , 4 , 5
$$

where $f _ { d 1 } ^ { i }$ is the $i$ th dominant component in the frequency domain of the first measured $\mathbf { q }$ -axis current, and $f _ { d 3 } ^ { i }$ is the $i$ th dominant component in the frequency domain of the augmented q-axis current. The amplitude of $f _ { d 3 } ^ { i }$ can also be obtained as:

$$
A _ { d 3 } ^ { i } = \left( A _ { d 2 } ^ { i } - A _ { d 1 } ^ { i } \right) / \left( f _ { d 2 } ^ { i } - f _ { d 1 } ^ { i } \right) \cdot \left( f _ { d 3 } ^ { i } - f _ { d 1 } ^ { i } \right) + A _ { d 1 } ^ { i }
$$

where $A _ { d 3 } ^ { i }$ is the amplitude of $f _ { d 3 } ^ { i }$ . In this way, the dominant component of faulty signal in frequency domain can be reconstructed. Then, using the inverse Fourier transform, the spectrum obtained can be converted into time domain and served as the faulty signal:

$$
F _ { c 3 } ( n ) = \operatorname { i F F T } ( f ( n ) )
$$

where in $f ( n )$ , the value at frequency $f _ { d 3 } ^ { i }$ is $A _ { d 3 } ^ { i }$ , and the other frequency components are fixed to 0. In this way, $F _ { c 3 } ( n )$ can be used to represent the faulty signal in augmented $\mathsf { q }$ -axis current.

# $D$ . The estimation of noise component

The noise component accounts for the environment noise, sampling noise, quantization noise and other noises. According to former studies, these noises usually exist in high frequency band [21]. In this paper, the energy of signal component in high frequency of measured $\mathsf { q }$ -axis current is estimated to form the noise component. Specifically, the spectrum around half of the sampling frequency are considered, when estimating the energy coefficient $E _ { 1 }$ and $E _ { 2 }$

$$
\left\{ \begin{array} { l l } { E _ { 1 } = 1 / ( 2 ^ { - k } N ) \cdot \sum _ { j = 0 } ^ { j = 2 ^ { - k } N } \bigl ( A _ { 1 } ( N / 2 - j ) \bigr ) } \\ { E _ { 2 } = 1 / ( 2 ^ { - k } N ) \cdot \sum _ { j = 0 } ^ { j = 2 ^ { - k } N } \bigl ( A _ { 2 } ( N / 2 - j ) \bigr ) } \end{array} \right.
$$

where $A _ { 1 , 2 } ( \mathrm { ~  ~ \Gamma ~ } )$ represents the original spectrum after Fourier transform of two measured $\mathbf { q }$ -axis current, $N$ is the data length of original signal, $k$ expresses the decomposition coefficient. Generally, $k$ is larger than 2. Then, a univariate Gaussian distribution $U _ { 3 } ( n )$ of mean 0 and standard deviation $E _ { 3 }$ is generated to form the noise component:

$$
U _ { 3 } ( n | 0 , E _ { 3 } ) = 1 / s q r t { \left( 2 \pi { E _ { 3 } } ^ { 2 } \right) } \cdot e x p { \left( - n ^ { 2 } / 2 / { E _ { 3 } } ^ { 2 } \right) }
$$

where ${ E _ { 3 } } = { E _ { 1 } } / { 2 } + { E _ { 2 } } / { 2 }$ . It is the estimation of energy coefficient for the noise component of augmented $\mathsf { q }$ -axis current signal.

Based on the aforementioned analysis, the augmented qaxis current can be obtained:

$$
i _ { q 3 } ( n ) = O _ { c 3 } + F _ { c 3 } ( n ) + U _ { 3 } ( n )
$$

For the reason that $i _ { q 3 }$ accounts for the completely new data at different working condition, the accuracy and generalization performance of deep neural networks can be improved, especially when the system is operating at rotational frequency $f _ { r 3 }$ .

# IV. EXPERIMENTAL RESULTS AND ANALYSIS

In experiment, periodic mechanical faults with different rotational speeds are considered, and the proposed signal-end data augmentation method is implemented to synthetize data at target speed. Then, the performance of LSTM network trained by dataset at different speeds and augmented dataset is compared to validate the effectiveness of proposed method.

An experimental setup with two PMSMs connected by a long shaft is employed as shown in Fig. 2. It is fabricated as a simulation platform for industrial standard mechatronic systems with periodic fault. During operations, the second motor is used to excite periodic torque harmonic to simulate fault conditions. Meanwhile, the q-axis current signals are sampled by the first motor from control process at the sampling rate of $1 . 6 \mathrm { k H z }$ , as well as the rotational speed. Then, signals are transmitted to a personal computer through the communication module. In the monitoring process, no extra sensor is used, so that the diagnosis of mechanical load with non-invasive self-sensing motor driver is achieved. In experiment, one healthy state and three different faulty state are generated by the second motor, and the first motor provides three different rotational speeds, $3 0 0 ~ \mathrm { r p m }$ , $4 0 0 \ \mathrm { r p m }$ and $5 4 0 \mathrm { r p m }$ .

![](images/61fe5ca19d464f9900d15c31024e4c1a75b10ebccde6d848dedbb34410b872cc.jpg)  
Fig. 2. The experimental setup composed by two PMSMs.

For the four states and three rotational speeds, 15 samples are collected at each condition, so that 180 samples are collected. Generally, DNN models can hardly be built based on this limit dataset. However, with the help of proposed method, signals at $3 0 0 \mathrm { r p m }$ and $5 4 0 \mathrm { r p m }$ are used to synthetic augmented signals at $4 0 0 \mathrm { r p m }$ to train AI model, when the real measured data at $4 0 0 \ \mathrm { r p m }$ is employed as the testing dataset. In this way, the model can be built by zero real measured samples, which is a challenging for few-shot learning. According to combinations and permutations, 225 samples at $4 0 0 \mathrm { r p m }$ can be augmented at each healthy and faulty state.

The original measured q-axis current signal at $4 0 0 \ \mathrm { r p m } ,$ , from one of the three faulty states is shown in Fig. 3 (in blue line), as well as the augmented signal (in red line). It can be seen that these signals have the same dc component. Meanwhile, the harmonics in these signals have similar amplitudes and frequencies. Though the phases of these harmonics are slightly different, they did not affect the detection and severity assessment of mechanical faults. Moreover, the corrcoef function [22] is used to measure the similarity of these two signals, and the value is 0.65.

![](images/ffecf2c714a1bff5193c7899d7ab0b2cdd640547575f906e38c4583d1d4549d7.jpg)  
Fig. 3. The measured and augmented signals at $4 0 0 \mathrm { r p m }$

In model training stage, the BiLSTM network [7] with 128 hidden units is used to classify the healthy state and three faulty states. The mean accuracies after 10 repeated times are shown in Table I. When using the augmented ${ \bf q }$ -axis current signals at $4 0 0 \mathrm { r p m }$ as the input data, the training and validation accuracy is $9 8 . 6 3 \%$ and $9 9 . 0 6 \%$ , while the testing accuracy is $9 4 . 6 7 \%$ . Because both the augmented training dataset and testing test dataset formulate the working condition at $4 0 0 \mathrm { r p m }$ the DNN model can achieve significant classification results. Thus, the effectiveness of proposed method is verified. For comparison, the dataset consists of samples at $3 0 0 ~ \mathrm { r p m }$ and

$5 4 0 \mathrm { r p m }$ are also used to train the same model, and the testing accuracy is $8 9 . 6 7 \%$ , which is lower than the dataset generated by the proposed method.

TABLE I. THE RESULTS OBTAINED FROM AI MODELS TRAINED BY SYNTHETIC DATA AND DATA AT DIFFERENT SPEEDS   

<table><tr><td rowspan=1 colspan=1>Data Set</td><td rowspan=1 colspan=1>TrainingAccuracy</td><td rowspan=1 colspan=1>ValidationAccuracy</td><td rowspan=1 colspan=1>TestingAccuracy</td></tr><tr><td rowspan=1 colspan=1>Augmented dataset</td><td rowspan=1 colspan=1>98.63%</td><td rowspan=1 colspan=1>99.06%</td><td rowspan=1 colspan=1>94.67%</td></tr><tr><td rowspan=1 colspan=1>dataset at DifferentSpeeds</td><td rowspan=1 colspan=1>91.46%</td><td rowspan=1 colspan=1>88.33%</td><td rowspan=1 colspan=1>89.67%</td></tr></table>

# V. CONCLUSION

In this study, a signal-end data augmentation method is proposed to deal with the data problem for fault diagnosis based on data-driven models. The proposed method decomposes the $\mathbf { q }$ -axis current into operation state signal, faulty signal, and noise component. Then, the real measured signal are utilized to augment $\mathsf { q }$ -axis current signals at completely new speed. The effectiveness and superiority of proposed method are validate by experiment.

The contribution of this paper lies in a new technique of data augmentation with fault mechanism and operation principles for data-driven diagnosis models. The proposed method provides a way to solve the few-shot problem. It can also be employed to balance datasets, impute missing values and manage outliers.

In the future, more working conditions would be considered, rather than the limitation of constant speed, with more advanced signal processing methods. Meanwhile, a comparative study on the proposed method and other state-ofthe-art methods would be considered. Moreover, the efforts on the combination of data augmentation and domain adaption will be made.

# REFERENCES

[1] Y. Yuan, G. Ma, C. Cheng, B. Zhou, H. Zhao, H.-T. Zhang, et al., "A general end-to-end diagnosis framework for manufacturing systems," Natl. Sci. Rev., vol. 7, pp, 2020.   
[2] Y. Cheng, Y. Li, X. Liu, and Y. Cai, "Mechanism-based structured deep neural network for cutting force forecasting using cnc inherent monitoring signals," IEEE/ASME Trans. Mechatron., vol. 27, pp. 2235-2245, Aug 2022.   
[3] T. Yin, N. Lu, G. Guo, Y. Lei, S. Wang, and X. Guan, "Knowledge and data dual-driven transfer network for industrial robot fault diagnosis," Mech. Syst. Signal Process., vol. 182, Jan 2023.   
[4] Y. Ma and X. Wu, "Discriminant sparse and collaborative preserving embedding for bearing fault diagnosis," Neurocomputing, vol. 313, pp. 259-270, Nov 2018.   
[5] Y. Xu, X. Yan, B. Sun, and Z. Liu, "Deep coupled visual perceptual networks for motor fault diagnosis under nonstationary conditions," IEEE/ASME Trans. Mechatron., vol. 27, pp. 4840-4850, Dec 2022.   
[6] W. Liang, G. A. Tadesse, D. Ho, L. Fei-Fei, M. Zaharia, C. Zhang, et al., "Advances, challenges and opportunities in creating data for trustworthy AI," Nat. Mach. Intell., vol. 4, pp. 669-677, Aug 2022.   
[7] Y. Yao, L. Wu, B. Xie, L. Lei, Z. Wang, and Y. Li, "A two-stage data quality improvement strategy for deep neural networks in fault severity estimation," Mech. Syst. Signal Process., vol. 200, p. 110588, Oct 2023.   
[8] Y. Yao, Y. Li, and Q. Yin, "A novel method based on self-sensing motor drive system for misalignment detection," Mech. Syst. Signal Process., vol. 116, pp. 217-229, Feb 2019.   
[9] N. Li, Y. Lei, N. Gebraeel, Z. Wang, X. Cai, P. Xu, et al., "Multi-sensor data-driven remaining useful life prediction of semi-observable systems," IEEE Trans. Ind. Electron., vol. 68, pp. 11482-11491, Nov 2021.   
[10] K. K. Huh, R. D. Lorenz, and N. J. Nagel, "Gear fault diagnostics integrated in the motion servo drive for electromechanical actuators," IEEE Trans. Ind. Appl., vol. 48, pp. 142-150, Jan/Feb 2012.   
[11] L. Ma, B. Jiang, L. Xiao, and N. Lu, "Digital twin-assisted enhanced meta-transfer learning for rolling bearing fault diagnosis," Mech. Syst. Signal Process., vol. 200, p. 110490, June 2023.   
[12] T. Zhang, J. Chen, S. He, and Z. Zhou, "Prior knowledge-augmented self-supervised feature learning for few-shot intelligent fault diagnosis of machines," IEEE Trans. Ind. Electron., vol. 69, pp. 10573-10584, Oct 2022.   
[13] Y. Hu, R. Liu, X. Li, D. Chen, and Q. Hu, "Task-sequencing meta learning for intelligent few-shot fault diagnosis with limited data," IEEE Trans. Ind. Informat., vol. 18, pp. 3894-3904, June 2022.   
[14] X. K. Zhou, Y. Y. Hu, J. Y. Wu, W. Liang, J. H. Ma, and Q. Jin, "Distribution bias aware collaborative generative adversarial network for imbalanced deep learning in industrial IoT," IEEE Trans. Ind. Informat., vol. 19, pp. 570-580, Jan 2023.   
[15] B. Zhao, Z. Niu, Q. Liang, Y. Xin, T. Qian, W. Tang, et al., "Signal-tosignal translation for fault diagnosis of bearings and gears with few fault samples," IEEE Trans. Instrum. Meas., vol. 70, pp. 1-10, Nov 2021.   
[16] C. Liu and K. Gryllias, "Simulation-driven domain adaptation for rolling element bearing fault diagnosis," IEEE Trans. Ind. Informat., vol. 18, pp. 5760-5770, Sept 2022.   
[17] J. Feng, Y. Yao, S. Lu, and Y. Liu, "Domain knowledge-based deepbroad learning framework for fault diagnosis," IEEE Trans. Ind. Electron., vol. 68, pp. 3454-3464, April 2021.   
[18] Y. Zhang and J. Ji, "Intelligent fault diagnosis of a reciprocating compressor using mode isolation convolutional deep belief networks," IEEE/ASME Trans. Mechatron., vol. 26, pp. 1668-1677, June 2021.   
[19] C. Concari, G. Franceschini, and C. Tassoni, "Toward practical quantification of induction drive mixed eccentricity," IEEE Trans. Ind. Appl., vol. 47, pp. 1232-1239, May/Jun 2011.   
[20] I. Jlassi and A. J. M. Cardoso, "A single method for multiple igbt, current, and speed sensor faults diagnosis in regenerative pmsm drives," IEEE J. Emerg. Sel. Topics Power Electron., vol. 8, pp. 2583- 2599, Sept 2020.   
[21] F. Cheng, L. Qu, and W. Qiao, "Fault prognosis and remaining useful life prediction of wind turbine gearboxes using current signal analysis," IEEE Trans. Sustain. Energy, vol. 9, pp. 157-167, Jan 2018.   
[22] P. Baraldi, G. Bonfanti, and E. Zio, "Differential evolution-based multi-objective optimization for the definition of a health indicator for fault diagnostics and prognostics," Mech. Syst. Signal Process., vol. 102, pp. 382-400, Mar 2018.
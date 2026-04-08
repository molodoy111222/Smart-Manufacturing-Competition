# A method of fault diagnosis for rotary equipment based on deep learning

Cheng Zhang, Liqing Xu, Xingwang Li, Huiyun Wang Aviation Key Laboratory of Science and Technology on Fault Diagnosis and Health Management Shanghai Aero Measurement-Controlling Research Institute Shanghai 201601, China zhangcheng901219@126.com

Abstract—In traditional fault diagnosis, the effect of fault diagnosis is determined by the features directly, and almost features are depended on expert’s experience and knowledge. For a new object or field, it’s very difficult to extract features manually, while it’s indispensable. With the development of digital information and the internet of everything, the data of equipment monitoring such as rotor machinery will tend to mass. In the face of mass data, the traditional feature extraction is more difficult to adapt. However, with deep learning driven by big data, the mapping from the input to output without feature extraction can be achieved. And deep learning has the transfer learning ability, which can be applied for imbalance samples. In this paper, a brief introduction for deep learning is described firstly. Secondly, a deep learning application for fault diagnosis is illustrated. Thirdly, the good performance of deep learning is verified by bearing test data. Finally, the application of transfer learning capability of deep learning on fault diagnosis of rotary equipment with scarce fault condition samples is represented.

Keywords—deep learning; fault diagnosis; feature extraction; deep neural network; transfer learning

# I. INTRODUCTION

With the development of science and technology, the rotary equipment in aviation, aerospace and other fields is becoming more and more complicated, internet, data huge and intelligent. The complexity of cross-linking between equipment systems is increasingly. With the arrival and advancement of internet, the critical degree of real-time information acquisition from equipment is becoming more and more prominent. As more data acquisition devices are equipped and the promotion of digital information, the equipment has become more and more big data-oriented. These changes lead that traditional manual analysis are difficult to adapt. It needs help of computer and artificial intelligence to get accurate information in time, the demand for intelligence is higher and higher.

In traditional fault diagnosis, feature extraction is the most critical step, which directly determines the effect of fault diagnosis. After years of development, fault diagnosis has many features, such as time domain features, frequency domain features, wavelet energy entropy, empirical mode decomposition, etc. Unfortunately, mostly these features are obtained after a large number of experiments and experiences, which need a long time. And are overly dependent on expert experience knowledge. For a new or particular object, which kind of features for its fault diagnosis is very difficult to choose, while it's absolutely necessary. For complex and coupled rotary equipment just like helicopters, the traditional fault diagnosis methods seem to be weakness, cause the features are difficult to extracting by manual, and the generality of the feature is poor.

In recent years, deep learning has well performance in image recognition, speech processing and text processing. First of all, compared to the traditional fault diagnosis methods, the deep learning has strong ability of learning features, which can learn the features from large amounts of data, so it reduce or eliminate the reliance of expert knowledge for fault diagnosis. Secondly, deep learning has the ability to express complex relationships, which can describe the complex mapping from sensor signals to equipment health status accurately. Furthermore, deep learning is very suitable for condition monitoring and fault diagnosis of equipment systems in the background of big data. Finally, deep learning has the ability of transfer learning, which can reuse models for similar fields or equipment through keeping or grafting parts from those models. Therefore, deep learning with these advantages will be widely studied and applied in fault diagnosis.

Since the deep belief network was applied to aircraft engine fault diagnosis by Tamilselvan [1] in 2013, more and more scholars had applied deep learning to the field of fault diagnosis and prognosis, and obtained many research results. Such as a deep belief network was used for fault classification recognition of vehicle transmission by Shan[2], and a deep learning was used for fault diagnosis in running gear of the high speed train by Xie[3]. A deep belief network was used in fault feature extraction and diagnosis by Zhao[4]. A review about the art and challenge of deep learning for fault diagnosis was delivered by Hao[5]. Through the above literature, the deep learning has been applied in fault diagnosis field frequently, but the study is not very mature, especially for rotary equipment, such as helicopters, where failure data are scarce and samples are imbalance. It is necessary to study the modeling ability and transfer learning ability of deep learning in those fields.

# II. DIAGNOSIS AND DEEP LEARNING

In fault diagnosis of rotary equipment, feature extraction and classification are required from signal collection to fault classification, and the key of features determines the feature extraction occupies most of the research time. Common feature extraction methods include time domain analysis method, frequency domain analysis method and time-frequency domain analysis method. The time domain analysis methods mainly extract the waveform parameters of time domain signals and their statistical parameters, such as amplitude, variance, standard deviation, mean and probability density, etc. The frequency domain analysis methods transfer the signal from time domain to frequency domain, which get more information, Fourier transform is the most common tool, which can extract the main point of amplitude, harmonic amplitude, cepstrum, sideband etc. The time-frequency domain analysis method is short for joint time analysis and frequency analysis, which can provide joint distribution of information in detail for signals, mainly including the wavelet transform, HHT transform. These methods can get the wavelet energy entropy, envelope, etc.

speech signals which exist million years of stimulation and evolution, but also cannot directly received by the brain. For time series signals just like vibration signals, a suitable learning network structure and an appropriate network input need to be chosen. In this paper, deep neural is chosen as network structure on the basis of scholars' research.

For the time series signals in the field of fault diagnosis, original data segmentation, typical feature combination and time-frequency transform are usually used as input to the deep learning model. Due to the space and content limitation, the effect of human participation is eliminated, and the original data segmentation is selected as input to the deep neural network. In fault diagnosis of rotary equipment, the vibration signal per 1 second has tens of thousands or even millions of points, but a restrictions on the number of input is in deep learning, the number of input must be appropriate. The number of points around a rotating period of the monitoring object can be selected as input according to the rotate speed.

![](images/bc1f4a3b3eb5fda3029b5c2e17eaf117bb0bd21bc2c363349ca4c2dd9450114a.jpg)  
Fig. 1. Diagnosis based on classical method VS based on deep learning

The classical fault diagnosis algorithms mentioned above all need two steps of feature extraction and fault classification, which is shown in Fig.1. But, deep learning can directly complete the mapping from the original signal (input) to the fault category (output), and directly complete the end-to-end mapping, which is one step method. Deep learning can also extract the features of typical processes, and the weight of the hidden layer can be transformed into features from deep model which has been trained.

# III. DIAGNOSIS BASE ON DEEP LEARNING

# A. Model input of deep learning

Vibration signals is usually used for monitoring the state of rotary equipment in fault diagnosis, and the signals are formed by time series. Deep learning is a kind of "imitation brain" method, which is closely related to the information processing mechanism of biological brain. The vision of the eyes and the sound of ears are the main input of the biological brain. There is a certain evidence for deep learning’s outstanding performance on image processing and speech recognition. However, the vibration signals in the equipment state monitoring are not only different from the image signals or

# B. The model parameter of deep learning

In deep learning, the "deep" refers to the network has many layers and the structure is deep. In general, if the conditions permit, the more layers of the network, the more possibility of the network mining essential features from data. But how deep the deep learning network needs to be, there is no convincing conclusion. Secondly, deep learning network is not the deeper the better, when the network layer is increased and the structure is deeper, the network computing time is increased, and a giant accumulated error may appear. Therefore, the choice of network structure needs to be balanced between the deep learning performance and calculation speed. For the equipment fault diagnosis, the selection of network layer depth and node size of deep learning are strong subjectivity, and the research is less. In this paper, the select is referred to the empirical formula of BP neural network setting hidden layer, and optimize the model in the training process.

# IV. EXPERIMENTAL VERIFICATION

# A. Experimental data

Bearings, shafts, and gears are the important parts of rotary equipment. In order to verify the effectiveness of deep learning in fault classification and recognition of rotary equipment, the bearing database of Case Western Reserve University (CWRU) [6] is chosen as validation data in this paper. The CWRU experimental device is shown in Fig.2. The bearings are set in four sizes of fault diameters by electro sparking, 0.007, 0.014, 0.021 and 0.028 inches respectively. In the experiment, acceleration sensors are used to collect the vibration signals, and the sensors are placed in the motor drive end and the fan end respectively. Because the vibration signal data collected by the driver is comprehensive, and there is less interference from other parts and ambient noise, the vibration signals collected by the driving end are selected as experimental data. Experimental data are vibration signals were collected under four states of bearings, there are normal state (Normal, N ), ball fault state (Ball Fault, BF), outer ring fault state (Outer Race Fault, ORF), and inner ring fault state (Inner Race Fault, IRF). In each state, signals were collected and classified according to the size of the load and the diameter of faults. The load is from $0 \mathrm { H p }$ to 3Hp $( 1 \mathrm { H p } { = } 7 4 6 \mathrm { W }$ , corresponding to $1 7 9 7 \mathrm { r p m } ,$ $1 7 7 2 \mathrm { r p m }$ , $1 7 5 0 \mathrm { r p m }$ , $1 7 3 0 \mathrm { r p m }$ . The sample time domain waveform of the vibration signals collected under four working conditions with the load of $0 \mathrm { H p }$ and the fault diameter of 0.007 inch is shown in Fig.3. The signals with $1 2 \mathrm { k } \ \mathrm { H z }$ sampling frequency and under various states are selected as verification data in this paper. A model based on deep learning is established for fault diagnosis, and four faults of motor bearings are classified and identified.

![](images/67a8ab484679363bec07664df187d2c4f323364cd809bad8770f376c84cc7c17.jpg)  
Fig. 2. bear test-bed

![](images/86a1b1fefc3342ece2fc14c82642d576e39c4c24826e1a9633ad02f9c47fd664.jpg)  
Fig. 3. The vibration signals collected under different bearing conditions when load is $0 \mathrm { H p }$

# B. Experimental result

Due to the different load, the revolving speed is not constant, but around $1 8 0 0 \mathrm { r p m }$ . The sampling frequency is $1 2 \mathrm { k H z } ,$ , approximate 400 $6 0 / 1 8 0 0 ^ { * } ~ 1 2 , 0 0 0 = 4 0 0 )$ data points are acquired in a rotation period. The original data segmentation method is adopted, the appropriate length of segmentation is a little more than one period, 500 data point of 1.25 times period (400 data points/ period) are selected in this paper, than the original vibrations will be segment with the length of 500 data points. Only 4 kinds of states of the normal, the ball fault, the inner ring fault and the outer ring fault are taken and recognized in this paper. So the input size of deep neural network is 500, and the output size is 4. The structure of the network contains 4 layer and node size of each layer is set by node design experience formula of BP neural network, as follows.

$$
s = \sqrt { m n } + k / 2
$$

Where $\mathbf { m }$ is the number of input nodes, n is the number of output nodes, and $\mathbf { k }$ is a constant within [0,10]. The layer of the design network is 4, and the network nodes with [500, 50, 20, 4] can be obtained by the empirical formula.

TABLE I. THE TRAINING PARAMETER OF THE DNN WITH OVERLAP RATE $=$ $0 \%$   

<table><tr><td rowspan=1 colspan=1>NUM</td><td rowspan=1 colspan=1>Train parameters</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>L2 regularization</td><td rowspan=1 colspan=1>5e-5</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>dropout</td><td rowspan=1 colspan=1>0.05</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>batch size</td><td rowspan=1 colspan=1>40</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>epochs</td><td rowspan=1 colspan=1>100</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>initial value of learning rate</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>learning rate</td><td rowspan=1 colspan=1>decreases per epoch</td></tr><tr><td rowspan=1 colspan=1>7</td><td rowspan=1 colspan=1>node size</td><td rowspan=1 colspan=1>[500 50 20 4]</td></tr></table>

![](images/6e27f9cbb576a2f43a4e2d4bdeb4d85ed23fdeda492a0ddd8353841e2d80f579.jpg)  
Fig. 4. A results of the DNN training and test with overlap rate $= 0 \%$

The segmentation length is 500, and the data overlap rate is $0 \%$ , 2880 data samples are got for an original vibration signal with 10 second. The training samples and test samples are divided into 3:1. The training parameters are set as shown in Tab.. The results of training and test are shown in Fig.4. The final result of test error is $4 0 . 9 7 \%$ , which shows that the deviation is very large.

Considering that the deep learning has a requirement for the sample quantity, the larger the sample quantity, the better the performance of deep learning usually. However, the length of test data is fixed, in order to meet the requirement of sample quantity, and the samples’ size can be increased by adjusting the data overlap rate, which can reduce the setting error of the network input size in a certain probability. The training parameters need to be adjusted along with the increase of samples. When the overlap rate of data is set to $50 \%$ , $70 \%$ , $8 0 \%$ , $90 \%$ , the size is changed from 2880 to 5760, 9600, 14400 and 28800 respectively. To illustrate the effect of increasing data overlap to enhancement the performance of deep neural network, only the data overlap of $80 \%$ and $90 \%$ are enumerated.

When the data overlap is $80 \%$ , the training parameters of DNN are set as shown in Tab., 9 results of training and test are shown in Fig.5, and the mean error of 9 tests is $3 . 0 4 \%$ .

![](images/0f8a581d2abd3913b9b3532b453e552fdacd474c5f4a5baecaec70a68b76f4fb.jpg)  
Fig. 5. 9 results of the DNN training and test with overlap rate $= 8 0 \%$

When the data overlap is $90 \%$ , the training parameters of DNN are set as shown in Tab., 9 results of training and test are shown in Fig.6, and the mean error of 9 tests is $1 . 4 5 \%$ , is very small.

TABLE II. THE TRAINING PARAMETER OF THE DNN WITH OVERLAP RATE $=$ $8 0 \%$   
TABLE III. THE TRAINING PARAMETER OF THE DNN WITH OVERLAP RATE $= 9 0 \%$   

<table><tr><td rowspan=1 colspan=1>NUM</td><td rowspan=1 colspan=1>Trainparameters</td><td rowspan=1 colspan=1>Values</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>L2 regularization</td><td rowspan=1 colspan=1>10e-5</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>dropout</td><td rowspan=1 colspan=1>0.05</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>batch size</td><td rowspan=1 colspan=1>40</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>epochs</td><td rowspan=1 colspan=1>100</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>initial value of learning rate</td><td rowspan=1 colspan=1>2</td></tr><tr><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>learningrate</td><td rowspan=1 colspan=1>decreasesper epoch</td></tr><tr><td rowspan=1 colspan=1>7</td><td rowspan=1 colspan=1>node size</td><td rowspan=1 colspan=1>[5002001004]</td></tr></table>

![](images/d301e3ca641b35c0275f9132a2c7ef940848c485f71e98e5ee00a04fb83aaf2d.jpg)  
Fig. 6. 9 results of the DNN training and test with overlap rate $= 9 0 \%$

# V. EQUIPMENT FAULT DIAGNOSIS AND TRANSFER LEARNING

The combination of mass data, computing power and algorithm (deep learning) leads to the hot and large application of artificial intelligence nowadays, especially in image recognition and speech processing. In this two fields, large number of data are labeled and the species are abundant, and there will not be too little or too much for a category of data. Those large and varied data are particularly suitable for deep learning modeling.

However, in the field of equipment condition monitoring and fault diagnosis, especially in the aerospace, such as aircrafts, helicopters. Data in fault state of those fields can't be obtained, once a faulty may occur a fatal crash. And the condition monitoring data are serious imbalance, most of the data are normal or slight fault (unknown), only sporadic data are in clear fault condition, such as HUMS data. A lot of data has been collected by HUMS currently, but most of the data are on the condition of normal or unknown usually, and only a little data are on the condition of failure. It is difficult to find sufficient training data, which is a common phenomenon in equipment fault diagnosis. Too little or an imbalance in the data samples result in a data-driven methods of machinelearning are difficult to apply.

However, thanks to the development of technology, a method about reusing the model from other data sources in similar fields after a certain way of modification, grafting, etc, as shown in Fig.7, to alleviate the problem caused by insufficient data source, this key technology is transfer learning, and deep learning has this ability.

Benefit from the transfer learning ability of deep learning, the model can be transferred from simulation data to real data, and it can be used in equipment condition monitoring and fault diagnosis, such as HUMS. A accurate deep learning model has been trained through simulation data of the ground test, most of the model parameters has been maintained, such as parameters in front layers, then the rest parameters of the model will be trained by a small amount of fault samples from the onboard data, a fault diagnosis model will be established for the equipment.

![](images/30bab038c131c54f673dfa7d9f88a0623b053f976859e3bb1cdc9241bdb09c86.jpg)  
Fig. 7. Transfer learning diagram of deep learning for diagnosis

# VI. CONCLUSION

It can be concluded from the experimental data that the deep neural network can be modeled for fault classification well. In the field of fault diagnosis, the time for extracting feature could be saved by setting appropriate parameters of deep learning network. The map can be set up from original data to failure classification point-to-point, therefore the artificial feature extraction could be easier. When the helicopters and other equipment lack of fault samples, the advantage of the migration ability of deep learning are obvious. The condition of scarce can be reused by efficient deep learning model, such as the rotating machinery ground test bed which could be established by a small amount of sample, and it can be used for state recognition, fault diagnosis, etc.

# ACKNOWLEDGEMENT

This work was supported by the advanced research field fund of "13th-Five-Year-Plan" (6140004030116HK63002).

# REFERENCES

[1] P. Tamilselvan and P. Wang, "Failure diagnosis using deep belief learning based health state classification," Reliability Engineering & System Safety, vol. 115, pp. 124-135, 2013.   
[2] Shan Waiping, Classification and Recognition of Transmission Fault Based on Deep Belief Network, South China University of Technology, 2015.   
[3] Xie Jipeng, Research On Fault Diagnosis Of High Speed Running Gear Based On Deep Learning Under Cloud Platform, Southwest Jiaotong University, 2015.   
[4] G. Zhao, Q. Ge, X. Liu, and X. Peng, "Fault feature extraction and diagnosis method based on deep belief network," Chinese Journal of Scientific Instrument, 2016.   
[5] R. Hao, Q. U. Jian-Feng, C. Yi, T. Qiu, Y. E. Xin, S. O. Automation, et al., "Deep learning for fault diagnosis:The state of the art and challenge," Control & Decision, vol. 32, pp. 1345-1358, 2017.   
[6] Case Western Reserve University bearing data center website, available online: <http://csegroups.case.edu/bearingdatacenter/ home>, last accessed 18.12.13.
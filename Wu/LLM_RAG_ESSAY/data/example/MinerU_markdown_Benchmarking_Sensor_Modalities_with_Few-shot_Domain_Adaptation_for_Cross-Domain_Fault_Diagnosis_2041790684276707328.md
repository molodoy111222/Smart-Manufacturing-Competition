# Benchmarking Sensor Modalities with Few-shot Domain Adaptation for Cross-Domain Fault Diagnosis*

Muhammad Usman<sup>1</sup>, Tenta Komatsu<sup>2</sup>, Kyaw Myo Htun<sup>1</sup>, Zhiqi Liu<sup>2</sup>, Aryel Beck<sup>1</sup> 

Abstract—Rotating machine fault diagnosis is challenging due to the inevitable differences in the operating conditions of source and target machines which significantly impact diagnostic performance. Therefore, it is essential to evaluate sensor modalities for intelligent fault diagnosis methods in various cross-domain cases to ensure robust performance. In this study, the performance of current and vibration modalities is benchmarked in cross-domain scenarios of variable machine operating conditions by employing one-dimensional convolutional neural network (1D CNN) model without any additional training on target data as a baseline. The impact of few-shot domain adaptation on their relative performance is also studied. Each sensor modality is analysed individually followed by an evaluation of their fusion. For few-shot domain adaptation in each case, a contrastive learning based framework is adopted and compared against traditional fine-tuning. The experimental results show that vibration is more effective than current for both baseline and domain adapted cross-domain fault diagnosis. The results also indicate that few-shot domain adaptation can alleviate the potential negative impact of fusion with underperforming modality and enable sensor fusion to have better cross-domain performance as compared to standalone modalities. 

# I. INTRODUCTION

Intelligent fault diagnosis of rotating machines is important for timely maintenance to avoid product quality degradation or any major machine breakdowns, which can lead to economic losses in various industries [1]. Recently, numerous studies have explored both conventional machine learning as well as deep learning methods for fault diagnosis in rotating machines [1]. In a real industrial use case, the differences in the distribution of the sensor data used to train and test these models are inevitable due to the varying operating conditions or characteristics of the rotating machines. Therefore, transfer learning or domain adaptation between various machine conditions plays a significant role in effectively utilizing these intelligent fault diagnosis models in the industry [2]. It is also well-known that acquisition of sufficient diverse fault data in an industrial equipment is generally infeasible as it costs a lot of time and resources. This scarcity of data makes few-shot techniques, which rely on a limited amount of labelled data, extremely relevant to industrial use cases of deep learning diagnostic systems [3]. 

The advancement of sensor technologies has led to the incorporation of various types of raw input, such as vibration, 

current, temperature and sound, in numerous fault diagnosis studies [2]. These inputs are referred to as modalities in this study. Among these modalities, vibration sensor has been the most widely explored in terms of different kinds of deep learning models, transfer learning methods and extensive evaluation scenarios [1], [2]. Few-shot transfer learning based on bidirectional gated recurrent unit (Bi-GRU) network across vibration data of different machines was achieved in [4]. An improved one-dimensional LeNet-5 was proposed [5] and evaluated on a cross-domain dataset formed by combining eight diverse datasets. For adapting to different operating conditions of the same machine, Han et al. [6] compared different fine-tuning strategies for a 1D CNN. Meta-learning was compared against fine-tuning [3] for few-shot transfer learning across operating conditions in four different motor vibration signal datasets. Wu et al. [3] concluded that the advantage of meta-learning over finetuning depends upon the amount of target data available and the complexity of the transfer learning task. Despite the industrial relevance of few-shot transfer learning, it is much less explored in the cross-domain fault diagnosis literature and there is no well-established few-shot framework [2]. 

Current sensor has been the second most prominent in fault diagnosis research. A 1D CNN model was developed in [7] for real-time motor fault detection through stator current but consideration of only a single operating condition is insufficient for evaluation of the model's utility in industrial setting. Multiple phases of current signal were individually converted into grayscale images which were processed through separate 2D CNNs and a decision level data fusion was adopted in [8]. Hoang et al. [8] evaluated their proposed method for each of the motor operating condition separately which does not capture the impact of changing operating conditions in practical scenarios. Stator current signals were preprocessed by the maximal overlap discrete wavelet transform (MODWT) and fed into a lightweight 1D CNN in [9] but in this study as well, the authors did not consider any change of sensor data distribution. Cross-domain analysis of a diagnostic model is extremely important to check its performance in varying industrial machine conditions but there is a lack of such analysis in current sensor based studies. 

There also have been some studies which considered sensor fusion for a subset of these modalities. Principal Component Analysis (PCA) was utilized to combine multi-sensor data into three-channel images in [10]. Results were reported for various operating conditions separately and no standalone performance of current or vibration sensor was determined. An attention mechanism was proposed [11] 

to effectively fuse information from current and vibration sensors but the cross-domain model performance was not evaluated. Vibration and current sensor data were processed through separate 1D CNNs followed by feature fusion via Long Short-Term Memory (LSTM) in [12]. The model evaluation was performed with the combined data of all operating conditions and such evaluation fails to test the model on an unseen data distribution. Saucedo et al. [13] performed statistical feature extraction of vibration and current signals which undergo dimension reduction followed by feature fusion. Four different motor operating conditions were present in the data but no testing across them was performed which could have analysed the suitability of the model for industrial application. 

Although various fault diagnosis methods have been proposed which utilize vibration, current or a fusion of these sensor modalities, the relevant works do not analyse the model performance across various machine operating conditions especially when current sensor or sensor fusion is involved. Furthermore, there are only a few studies that explore few-shot domain adaptation which can tackle the practical issue of fault data scarcity. The main objective of our study is to investigate the efficacy of sensor modalities for industrial fault diagnostic system. Therefore, we evaluate the performance of vibration, current and their fusion across multiple machine operating conditions. The baseline evaluation does not involve any additional training on target data. A 1D CNN is selected as the backbone model based on the recommendation of thorough analysis in literature [14]. For each sensor modality, the cross-domain model performance is also evaluated after additional training on few-shot target data by adopting the latest supervised contrastive few-shot learning (SCFSL) technique [15] for domain adaptation (see rationale in Section II-A) and compared against traditional fine-tuning. It should be noted that as our study mainly focuses on the impact of sensor modalities, we do not perform extensive benchmarking of domain adaptation methods and such benchmarking will be done in a future study. 

The rest of this paper is organized as follows. Section II describes the background knowledge of the methods involved in this study. Section III provides the details of the experiments and analyses carried out for benchmarking the sensor modalities. Brief summary and conclusion of the study are mentioned in Section IV. 

# II. RESEARCH METHODOLOGY

# A. SCFSL

SCFSL [15] is the latest contrastive learning technique dedicated for high-frequency time series such as vibration sensor data of rotating machines. The authors specifically address the limited data scenario which is directly applicable to few-shot domain adaptation that is further explained in Section II-C. Moreover, the analysis of augmentations for diverse fault diagnostic data, and easily extensible framework made this approach an ideal candidate for our experiments. The authors introduced a new variant of supervised contrastive loss that accommodates multiple augmentations as 

well as induces spread in each class. Consider $B$ as a batch of data in which each original sample of the preprocessed data will have its feature representation obtained through the model. $z_{i}^{p}$ represents similarity between $i^{th}$ sample and all its positive pairs, $z_{i}^{pa}$ is its similarity only with its augmentations, and $z_{i}^{a}$ is its similarity with all other samples where $a \in A(i) \equiv B \setminus i$ . Two kinds of data sample pairs were incorporated in the proposed loss as defined in (1). Global pairs were defined based on the class label regardless of whether the sample is original or augmented and were considered in (2) to avoid sampling bias. Class-conditional pairs were defined within each class category based on whether the sample is original or augmented. Their component of the loss in (3) was shown to prevent class collapse and increase robustness. 

$$
L ^ {s u p} = \frac {1}{\left| B _ {a u g} \right|} \sum_ {i \in B _ {a u g}} \alpha l _ {i} ^ {s u p} + \frac {1}{\left| B \right|} \sum_ {i \in B} (1 - \alpha) l _ {i} ^ {a u g} \tag {1}
$$

where $B_{\text{aug}}$ is augmented batch of data and $\alpha \in [0,1]$ is a weight factor. 

$$
l _ {i} ^ {\text {s u p}} = - \frac {1}{| P (i) |} \sum_ {p \in P (i)} \log \frac {e ^ {z _ {i} ^ {p}}}{\sum_ {a \in A (i)} e ^ {z _ {i} ^ {a}}} \tag {2}
$$

where $P(i) \equiv p \in A_{\text{aug}}(i) : y_p = y_i, A_{\text{aug}}(i) \equiv B_{\text{aug}} \setminus i$ in which $y$ is the label of the sample and $|P(i)|$ is the cardinality. 

$$
l _ {i} ^ {a u g} = - \frac {1}{\left| P _ {a u g} (i) \right|} \sum_ {p a \in P _ {a u g} (i)} \log \frac {e ^ {z _ {i} ^ {p a}}}{\sum_ {p \in P (i)} e ^ {z _ {i} ^ {p}}} \tag {3}
$$

where $P_{aug}(i) \equiv pa \in P(i) \setminus i$ and $|P_{aug}(i)|$ is the cardinality. 

SCFSL outperformed direct supervised learning and self-supervised learning in the study [15], particularly when the number of few-shot data samples from the target domain were small. For the classification task, inference is done through similarity measurement and classical machine learning models in the original study. In our experiments, dot product based similarity measurement is utilized in which similarity of a test sample is calculated with learned representations form training data and prediction is based on the highest similarity label. 

# B. Sensor Fusion

Sensor fusion involves combining the information from multiple sensor modalities and it has been shown to improve the performance of fault diagnosis deep learning models specifically for same-domain scenarios [10], [11], [12]. It is mainly achieved by combining sensor data before being processed by the model, by combining features extracted from various sensor data or by combining the decisions made based on individual sensors [10]. Among these approaches, feature-level fusion has been the most prevalent [1]. For 1D CNN in particular, feeding the processed data from multiple sensors as multiple input channels of the model has been 

a strong benchmark method for sensor fusion [16] and the same approach has been implemented in our study as well. 

# C. Few-shot Domain Adaptation

Domain adaptation is a type of transfer learning technique that deals with change in distribution of data between source and target domains [17]. There can be multiple categories of domain adaptation based on whether the label space differs among the domains or not [17]. In our study, each machine operating condition is referred as a separate domain because the change in distribution of sensor data is caused by the change of machine operating conditions. It is assumed that the label space remains the same among domains. Few-shot learning methods [18] have shown some promising results for domain adaptation. Therefore, we adopt a few-shot learning technique for domain adaptation in which few-shot target domain data is utilized to fine-tune the model using a contrastive loss. This approach is different from typical few-shot learning as done in SCFSL study [15] where the few-shot data is used to learn new classes. 

# D. Benchmarked Methods

Cross-domain fault diagnosis efficacy for vibration, current and their fusion is evaluated separately in various single source domain to single target domain scenarios. Two baseline methods are defined to evaluate the intrinsic cross-domain robustness of each sensor modality. First baseline is termed as same-domain in which the model is trained and tested on the data from the same domain. Second baseline, namely cross-domain, is where the model is trained on source domain data and directly evaluated on the target domain without any additional fine-tuning. There are also two methods implemented for few-shot domain adaptation, fine-tuning and SCFSL. For both methods, the model is initially trained on the source domain data and then refined on few-shot target domain data. In fine-tuning method, weights of the source trained model are updated by using traditional cross-entropy loss. In SCFSL method, weights of the model are refined based on SCFSL loss that is defined in (1). Two augmentations are employed for both domain adaptation methods, smoothing by a hanning window of size 16 and maximum pooling with a size of 4. 

# E. Model Details

In recent years, 1D variant of the CNN has also become a popular choice for models developed for 1D data including in the field of machine fault diagnosis research [1]. 1D CNN has been shown to be extremely effective by comprehensively comparing it against other deep learning models along with relevant preprocessing methods and evaluation on nine fault diagnosis datasets [14]. Therefore, we selected 1D CNN as the deep learning model in this study as well and it consists of three convolutional blocks. Each convolutional block consists of a 1D convolutional layer, batch normalization layer, ReLU activation layer and a MaxPool layer, and details are given in Table I. The last MaxPool layer is followed by an AdaptivePool layer from which the output is reshaped to 

have a size of 128. This 128 dimensional feature vector is then fed into a ReLU activated fully connected layer of size 100 and finally an output layer gives class predictions. In case of SCFSL, this 128 dimensional feature vector is used for similarity measurement after being L2 normalized. 


TABLEI 1D CNN NETWORK ARCHITECTURE


<table><tr><td>Layers</td><td>Kernel Size</td><td>Stride</td><td>Output Channels</td></tr><tr><td>Conv</td><td>33</td><td>6</td><td>32</td></tr><tr><td>MaxPool</td><td>3</td><td>3</td><td>32</td></tr><tr><td>Conv</td><td>9</td><td>3</td><td>64</td></tr><tr><td>MaxPool</td><td>3</td><td>3</td><td>64</td></tr><tr><td>Conv</td><td>3</td><td>1</td><td>128</td></tr><tr><td>MaxPool</td><td>2</td><td>2</td><td>128</td></tr></table>

# III. EXPERIMENTS

# A. Data Description

Two motor fault diagnosis datasets are analysed in this study. First dataset is from Paderborn University (PU) [19] and it comprises of 32 kinds of bearings. There are three classes in the dataset: normal, outer ring bearing damage and inner ring bearing damage. It contains 2 current sensors and a single vibration sensor. The sampling frequency of all sensors is $64\mathrm{kHz}$ . The data were collected under four different operating conditions and the corresponding four domains are defined in Table II. 

The second dataset is from Korea Advanced Institute of Science and Technology (KAIST) [20]. Originally there are four kinds of fault categories: inner race bearing, outer race bearing, shaft misalignment and unbalanced rotor, and a normal category. In this study, outer race bearing fault was excluded as it did not have the same amount of sensor data as other categories. The dataset contains 3 current sensors and 4 vibration sensors where each sensor has a sampling frequency of $25.6\mathrm{kHz}$ . The data were collected under a constant rotating speed with varying load conditions and the domains are listed in Table III. 


TABLE II OPERATING CONDITIONS OF PU DATASET


<table><tr><td>Domain</td><td>Rotating speed (rpm)</td><td>Load torque (Nm)</td><td>Radial force (N)</td><td>Data size</td></tr><tr><td>A</td><td>1500</td><td>0.7</td><td>1000</td><td>40960</td></tr><tr><td>B</td><td>900</td><td>0.7</td><td>1000</td><td>40960</td></tr><tr><td>C</td><td>1500</td><td>0.1</td><td>1000</td><td>40960</td></tr><tr><td>D</td><td>1500</td><td>0.7</td><td>400</td><td>40960</td></tr></table>


TABLE III OPERATING CONDITIONS OF KAIST DATASET


<table><tr><td>Domain</td><td>Rotating speed (rpm)</td><td>Load torque (Nm)</td><td>Data size</td></tr><tr><td>0</td><td>3100</td><td>0</td><td>7200</td></tr><tr><td>1</td><td>3100</td><td>2</td><td>6300</td></tr><tr><td>2</td><td>3100</td><td>4</td><td>6300</td></tr></table>

# B. Data Preprocessing

For each sensor signal in both datasets, segmentation with an appropriate window size is performed so that more non-overlapping samples can be obtained for model training, and z-score normalization is applied to each segmented sample. Window sizes for PU and KAIST dataset are 4000 and 5120 respectively. Fast-Fourier Transformation (FFT) is conducted to obtain frequency spectrum for each sample as it has been shown to be the most effective preprocessing technique for fault diagnosis [14]. For vibration data, envelope of the signal is obtained through Hilbert transform prior to FFT following the recommendation in relevant literature [19]. After this preprocessing, the final amount of samples for each domain in each dataset are given in Table II and Table III. 

# C. Setup

The architecture of the 1D CNN model is kept the same for all experiments as described in Section II-E. All available sensor data for each modality are utilized and input as multiple channels to the 1D CNN model for each experiment. For PU dataset, out of 12 possible cross-domain scenarios, 7 scenarios were chosen at random for our experiments. Ratio of test set for each data is set at $30\%$ and stratified splitting is utilized to keep the class proportion same as training data. Macro F1-score is adopted as the performance evaluation metric to take into account the class imbalance present in the datasets. Adam optimizer with a learning rate of 0.00001 is employed for model training in all cases for a total of 400 epochs. 

Firstly same-domain baseline is trained with a batch size of 32 and model weights from the last epoch are used to determine performance. Same model weights are utilized for determining cross-domain baseline performance and loaded before domain adaptation through either finetuning or SCFSL. Number of few-shot target data samples per class is set to 8 for both domain adaptation methods and the batch size is set so that each class category in the dataset has 2 samples in every batch during training. The tunable hyperparameters for SCFSL loss (1) are kept same as the original study [15]. For selection of the best model during few-shot training of the domain adaptation methods, we adopt the approach of target risk as proposed in [21]. This approach assumes that a large set of labelled target domain samples are available for model selection and is considered as an upper bound of performance for the domain adaptation algorithm being evaluated. 

# D. Same-Domain Baseline Performance

Same-domain baseline results are shown in Table IV and Table V. For both datasets, it can be observed that sensor fusion has the highest performance followed by vibration modality and the lowest performing model is based on current data. Difference between average current and vibration model performance is larger for KAIST dataset. This can be partly attributed to the smaller size of KAIST dataset as compared to PU dataset mentioned in Table II and Table III. Moreover, different amount of sensors and the variety 

of relevant diagnostic information provided by them also contributes to the absolute same-domain performance. 

Learning curves for same-domain training for one domain in each dataset are shown in Fig. 1 and Fig. 2. It can be seen that apart from having a higher performance, vibration modality model also has a more stable learning than current modality. Additionally, even though sensor fusion results in a better model performance, it slightly decreases the stability of the learning. 

Stability of learning is an important factor for performance of deep learning models as it reduces the influence of model selection approach. Higher stability allows the usage of simple selection approach during model training such as fixed number of training epochs. Taking into account such stability and performance factors, the above findings suggest that, with a fixed network size and identical data amounts, deep learning models may be trained more efficiently on vibration data. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-08/0ab61605-9664-4d41-af6c-489d81465b36/c32c7ac719c52f954b799630cefe2896bb11241293c2ab14d32e31c2a64617fe.jpg)



Fig. 1. Learning curve for domain A in PU dataset


![image](https://cdn-mineru.openxlab.org.cn/result/2026-04-08/0ab61605-9664-4d41-af6c-489d81465b36/e8a46b9bc5fb817178312a4043dee57db48f83924d0ff9eabae7ac8c274d8a97.jpg)



Fig. 2. Learning curve for domain 0 in KAIST dataset


# E. Cross-Domain Baseline Performance

Cross-domain baseline results are presented in Table VI and Table VII. These results show that even though the performance decreases for all modality scenarios, the current 


TABLE IV SAME-DOMAIN BASELINES FOR PU DATASET


<table><tr><td>Domain</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>A</td><td>0.60</td><td>0.93</td><td>0.96</td></tr><tr><td>B</td><td>0.76</td><td>0.86</td><td>0.92</td></tr><tr><td>C</td><td>0.82</td><td>0.90</td><td>0.98</td></tr><tr><td>D</td><td>0.63</td><td>0.92</td><td>0.95</td></tr><tr><td>Average</td><td>0.70</td><td>0.90</td><td>0.95</td></tr></table>


TABLEV SAME-DOMAIN BASELINES FOR KAIST DATASET


<table><tr><td>Domain</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>0</td><td>0.62</td><td>1.00</td><td>1.00</td></tr><tr><td>1</td><td>0.06</td><td>0.78</td><td>0.91</td></tr><tr><td>2</td><td>0.46</td><td>1.00</td><td>1.00</td></tr><tr><td>Average</td><td>0.38</td><td>0.93</td><td>0.97</td></tr></table>

modality suffers the biggest drop and the current model predicts majority of the target test samples as one of the class categories. It is interesting to note that for PU dataset, cross-domain baseline performance for sensor fusion is lower than that of vibration modality for most scenarios. Sensor fusion has the highest performance in $\mathrm{D} \rightarrow \mathrm{A}$ scenario in which the performance of current is highest as well. These observations imply that cross-domain baseline performance of sensor fusion model is influenced by that of standalone modalities being fused. 

For KAIST dataset, cross-domain baseline performance for both vibration and sensor fusion are similar. This can be attributed to the larger difference in same-domain baseline performance of current and vibration in KAIST dataset as compared to that in PU dataset mentioned in Section III-D. Such same-domain performance gap, which indicates the amount of diagnostic information provided by individual sensors, will cause the sensor fusion model to rely more on vibration data inputs during training. Consequently, poorly performing current sensor will not adversely affect the cross-domain baseline performance of sensor fusion model as much as that observed for PU dataset. 

# F. Few-Shot Domain Adaptation Analysis

The results of the domain adaptation methods for PU dataset in Table VIII and Table IX show that the performance ranking of all modality scenarios becomes the same as that for same-domain baseline. This also indicates that, regardless of method, domain adaptation can alleviate the negative impact of incorporating poorly performing standalone sensor data that was observed in Section III-E. Overall performance of fine-tuning method is better than SCFSL for PU dataset. In case of vibration and sensor fusion results, it is noteworthy that SCFSL outperforms fine-tuning in scenarios such as $\mathrm{A}\rightarrow \mathrm{B}$ and $\mathrm{D}\rightarrow \mathrm{B}$ where the cross-domain baseline performance is among the lowest. On the other hand, SCFSL has lower performance than even cross-domain baseline in scenarios such as $\mathrm{C}\rightarrow \mathrm{A}$ and $\mathrm{D}\rightarrow \mathrm{A}$ where the cross-domain baseline performance is already high. 

Comparison of domain adaptation methods for KAIST dataset can be done by considering Table X and Table XI. The performance ranking of all modality scenarios is the 


TABLE VI CROSS-DOMAIN BASELINES FOR PU DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>A→B</td><td>0.18</td><td>0.31</td><td>0.21</td></tr><tr><td>B→C</td><td>0.11</td><td>0.54</td><td>0.27</td></tr><tr><td>B→D</td><td>0.30</td><td>0.52</td><td>0.46</td></tr><tr><td>C→A</td><td>0.10</td><td>0.92</td><td>0.36</td></tr><tr><td>C→D</td><td>0.10</td><td>0.75</td><td>0.32</td></tr><tr><td>D→A</td><td>0.56</td><td>0.84</td><td>0.87</td></tr><tr><td>D→B</td><td>0.21</td><td>0.39</td><td>0.38</td></tr><tr><td>Average</td><td>0.22</td><td>0.61</td><td>0.41</td></tr></table>


TABLE VII CROSS-DOMAIN BASELINES FOR KAIST DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>0→1</td><td>0.12</td><td>0.51</td><td>0.57</td></tr><tr><td>0→2</td><td>0.14</td><td>0.46</td><td>0.44</td></tr><tr><td>1→0</td><td>0.06</td><td>0.64</td><td>0.70</td></tr><tr><td>1→2</td><td>0.27</td><td>0.65</td><td>0.68</td></tr><tr><td>2→0</td><td>0.10</td><td>0.42</td><td>0.36</td></tr><tr><td>2→1</td><td>0.12</td><td>0.38</td><td>0.37</td></tr><tr><td>Average</td><td>0.13</td><td>0.51</td><td>0.52</td></tr></table>

same as that observed for baselines. SCFSL outperforms fine-tuning for all modalities in each cross-domain scenario. The average cross-domain baseline performance in KAIST dataset is lower than that in PU dataset for current and vibration modalities which can be correlated to the higher rank of SCFSL, similar to the observations made in a couple of scenarios for PU dataset. 

All sensor modalities benefit from both few-shot domain adaptation methods and the increments in cross-domain performance correlate with their cross-domain baseline performances. Optimal method for domain adaptation is the same for all sensor modalities in each dataset. Even with improved performances via few-shot domain adaptation, the relative efficacy for each sensor modality remains the same for cross-domain fault diagnosis. 


TABLE VIII FINE-TUNING RESULTS FOR PU DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>A→B</td><td>0.53</td><td>0.59</td><td>0.65</td></tr><tr><td>B→C</td><td>0.53</td><td>0.68</td><td>0.70</td></tr><tr><td>B→D</td><td>0.44</td><td>0.60</td><td>0.64</td></tr><tr><td>C→A</td><td>0.56</td><td>0.93</td><td>0.90</td></tr><tr><td>C→D</td><td>0.52</td><td>0.77</td><td>0.77</td></tr><tr><td>D→A</td><td>0.62</td><td>0.84</td><td>0.88</td></tr><tr><td>D→B</td><td>0.36</td><td>0.67</td><td>0.70</td></tr><tr><td>Average</td><td>0.51</td><td>0.72</td><td>0.75</td></tr></table>


TABLE IX SCFSL RESULTS FOR PU DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>A→B</td><td>0.37</td><td>0.64</td><td>0.69</td></tr><tr><td>B→C</td><td>0.49</td><td>0.63</td><td>0.68</td></tr><tr><td>B→D</td><td>0.40</td><td>0.62</td><td>0.61</td></tr><tr><td>C→A</td><td>0.54</td><td>0.73</td><td>0.73</td></tr><tr><td>C→D</td><td>0.44</td><td>0.72</td><td>0.65</td></tr><tr><td>D→A</td><td>0.55</td><td>0.69</td><td>0.73</td></tr><tr><td>D→B</td><td>0.39</td><td>0.68</td><td>0.70</td></tr><tr><td>Average</td><td>0.46</td><td>0.67</td><td>0.68</td></tr></table>


TABLEX FINE-TUNING RESULTS FOR KAIST DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>0→1</td><td>0.38</td><td>0.75</td><td>0.70</td></tr><tr><td>0→2</td><td>0.43</td><td>0.82</td><td>0.80</td></tr><tr><td>1→0</td><td>0.36</td><td>0.78</td><td>0.76</td></tr><tr><td>1→2</td><td>0.40</td><td>0.73</td><td>0.84</td></tr><tr><td>2→0</td><td>0.28</td><td>0.84</td><td>0.84</td></tr><tr><td>2→1</td><td>0.41</td><td>0.70</td><td>0.68</td></tr><tr><td>Average</td><td>0.38</td><td>0.77</td><td>0.77</td></tr></table>


TABLE XI SCFSL RESULTS FOR KAIST DATASET


<table><tr><td>Scenario</td><td>Current</td><td>Vibration</td><td>Sensor Fusion</td></tr><tr><td>0→1</td><td>0.48</td><td>0.76</td><td>0.78</td></tr><tr><td>0→2</td><td>0.48</td><td>0.96</td><td>0.98</td></tr><tr><td>1→0</td><td>0.49</td><td>0.90</td><td>0.91</td></tr><tr><td>1→2</td><td>0.51</td><td>0.97</td><td>0.97</td></tr><tr><td>2→0</td><td>0.39</td><td>0.94</td><td>0.95</td></tr><tr><td>2→1</td><td>0.49</td><td>0.73</td><td>0.76</td></tr><tr><td>Average</td><td>0.48</td><td>0.88</td><td>0.89</td></tr></table>

# IV. CONCLUSION

This research work benchmarks two most common sensor modalities as well as their fusion for cross-domain fault diagnosis performance by considering various machine operating conditions. The two considered datasets, with different types of faults, sampling frequency and amount of sensors, provide diversity for detailed analysis. Baseline as well as domain adapted performance is benchmarked. The results showed that vibration modality outperformed current modality in all cases and deep learning fault diagnostic models were more efficiently trained on vibration sensor data. For sensor fusion, the observations imply that the baseline model performance can be degraded because of incorporating poorly performing sensor modality but this can be rectified by few-shot domain adaptation that enables sensor fusion to outperform both current and vibration modalities. Analysis of domain adaptation methods revealed improved cross-domain performance for all sensor modalities and the magnitude of improvement correlated with the cross-domain baseline performance. 

The benchmarking done in this study can aid in appropriate selection of sensor modalities and development of fault diagnosis models aimed for cross-domain scenarios which are extremely relevant to industrial applications. Further investigation of relative performance of certain kinds of domain adaptation methods and their relation with domain gap defined by approaches such as cross-domain baseline will be done in a future study. 

# REFERENCES



[1] C. Lou, M. Atoui, and X. Li, "Recent deep learning models for diagnosis and health monitoring: a review of researches and future challenges," Transactions of the Institute of Measurement and Control, 2023. 





[2] X. Chen, R. Yang, Y. Xue, M. Huang, R. Ferrero, and Z. Wang, "Deep transfer learning for bearing fault diagnosis: A systematic review since 2016," IEEE Transactions on Instrumentation and Measurement, 2023. 





[3] J. Wu, Z. Zhao, C. Sun, R. Yan, and X. Chen, “Few-shot transfer learning for intelligent fault diagnosis of machine,” Measurement, vol. 166, p. 108202, 2020. 





[4] Z. Wu, H. Jiang, S. Zhang, X. Wang, H. Shao, and H. Dou, "Intelligent fault diagnosis of rolling bearing based on a deep transfer learning network," in 2023 IEEE International Conference on Prognostics and Health Management (ICPHM). IEEE, 2023, pp. 105-111. 





[5] Z. Wang, G. Xu, J. Wang, M. Liu, and Y. Ma, "Cross-domain fault diagnosis with one-dimensional convolutional neural network," in 2020 IEEE 16th International Conference on Automation Science and Engineering (CASE). IEEE, 2020, pp. 494-499. 





[6] T. Han, C. Liu, W. Yang, and D. Jiang, "Learning transferable features in deep convolutional neural networks for diagnosing unseen machine conditions," ISA transactions, vol. 93, pp. 341-353, 2019. 





[7] T. Ince, S. Kiranyaz, L. Eren, M. Askar, and M. Gabbouj, “Real-time motor fault detection by 1-d convolutional neural networks,” IEEE Transactions on Industrial Electronics, vol. 63, no. 11, pp. 7067–7075, 2016. 





[8] D. T. Hoang and H. J. Kang, “A motor current signal-based bearing fault diagnosis using deep learning and information fusion,” IEEE Transactions on Instrumentation and Measurement, vol. 69, no. 6, pp. 3325–3333, 2019. 





[9] M. Jiménez-Guarneros, C. Morales-Perez, and J. de Jesus Rangel-Magdaleno, "Diagnostic of combined mechanical and electrical faults in asd-powered induction motor using modwt and a lightweight 1-d cnn," IEEE Transactions on Industrial Informatics, vol. 18, no. 7, pp. 4688-4697, 2021. 





[10] T. Xie, X. Huang, and S.-K. Choi, "Intelligent mechanical fault diagnosis using multisensor fusion and convolution neural network," IEEE Transactions on Industrial Informatics, vol. 18, no. 5, pp. 3213-3223, 2021. 





[11] L. Guan, X. Zhai, X. Tu, and F. Qiao, “A novel approach of fault diagnosis based on multi-source signals and attention mechanism,” in 2021 IEEE 17th International Conference on Automation Science and Engineering (CASE). IEEE, 2021, pp. 1213–1218. 





[12] J. Wang, P. Fu, L. Zhang, R. X. Gao, and R. Zhao, "Multilevel information fusion for induction motor fault diagnosis," IEEE/ASME Transactions on Mechatronics, vol. 24, no. 5, pp. 2139-2150, 2019. 





[13] J.-J. Saucedo-Dorantes, I. Zamudio-Ramirez, J. Cureno-Osornio, R. A. Osornio-Rios, and J. A. Antonino-Daviu, "Condition monitoring method for the detection of fault graduality in outer race bearing based on vibration-current fusion, statistical features and neural network," Applied Sciences, vol. 11, no. 17, p. 8033, 2021. 





[14] Z. Zhao, T. Li, J. Wu, C. Sun, S. Wang, R. Yan, and X. Chen, "Deep learning algorithms for rotating machinery intelligent diagnosis: An open source benchmark study," ISA transactions, vol. 107, pp. 224-255, 2020. 





[15] X. Chen, C. Ge, M. Wang, and J. Wang, "Supervised contrastive few-shot learning for high-frequency time series," in Proceedings of the AAAI Conference on Artificial Intelligence, vol. 37, no. 6, 2023, pp. 7069-7077. 





[16] J. Wang, D. Wang, and X. Wang, "Fault diagnosis of industrial robots based on multi-sensor information fusion and 1d convolutional neural network," in 2020 39th Chinese Control Conference (CCC). IEEE, 2020, pp. 3087-3091. 





[17] A. Farahani, S. Voghoei, K. Rasheed, and H. R. Arabnia, “A brief review of domain adaptation,” Advances in data science and information engineering: proceedings from ICDATA 2020 and IKE 2020, pp. 877–894, 2021. 





[18] A. Zhang, S. Li, Y. Cui, W. Yang, R. Dong, and J. Hu, “Limited data rolling bearing fault diagnosis with few-shot learning,” *IEEE Access*, vol. 7, pp. 110-895-110-904, 2019. 





[19] C. Lessmeier, J. K. Kimotho, D. Zimmer, and W. Sextro, "Condition monitoring of bearing damage in electromechanical drive systems by using motor current signals of electric motors: A benchmark data set for data-driven classification," in PHM Society European Conference, vol. 3, no. 1, 2016. 





[20] W. Jung, S.-H. Kim, S.-H. Yun, J. Bae, and Y.-H. Park, "Vibration, acoustic, temperature, and motor current dataset of rotating machine under varying operating conditions for fault diagnosis," Data in Brief, vol. 48, p. 109049, 2023. 





[21] M. Ragab, E. Eldele, W. L. Tan, C.-S. Foo, Z. Chen, M. Wu, C.- K. Kwoh, and X. Li, "Adatime: A benchmarking suite for domain adaptation on time series data," ACM Transactions on Knowledge Discovery from Data, vol. 17, no. 8, pp. 1-18, 2023. 


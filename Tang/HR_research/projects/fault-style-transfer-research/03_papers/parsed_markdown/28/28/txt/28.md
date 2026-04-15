# Few-shot Learning for Rolling Bearing Fault Diagnosis Based on Residual Convolutional Neural Network

Zihao Cui   
Software College   
Northeastern University   
Shenyang, China   
2647149246@qq.com   
Xiangwei Kong1,2,3   
1 School of Mechanical Engineering &   
Automation   
$^ 2$ Key Laboratory of Vibration and Control of   
Aero-Propulsion System, Ministry of   
Education   
3 Liaoning Province Key Laboratory of   
Multidisciplinary Design Optimization of   
Complex Equipment   
Northeastern University   
Shenyang, China   
xwkong@me.neu.edu.cn   
Peifeng Hao   
Software College   
Northeastern University   
Shenyang, China   
haoPeifeng@ise.neu.edu.cn

Abstract—This paper proposes a new Siamese network model for fault diagnosis with limited training samples. We introduce residual blocks to the Siamese network model for few-shot learning. By using the same or different types of sample pairs to learn, our model further improves the accuracy of the Siamese network in bearing fault diagnosis under different workloads and noisy environments. Experiments on the CWRU and MFPT data set showed that the proposed model outperforms the convolutional Siamese network in bearing fault diagnosis. The accuracy of our model has achieved more than $9 3 \%$ accuracy with 90 training samples on the CWRU and MFPT data set. All our models and experiments are available from https://github.com/WunaiDczh/Few_data_Learing.

# Keywords—few-shot learning, Siamese network, residual block, noise-robust, bearing fault diagnosis

# I. INTRODUCTION

The degree of automation and integration of modern electromechanical equipment is getting higher and higher. According to the survey conducted by the IEEE Industry Application Society (IEEE-IAS), bearing fault is the most often occurring fault type which accounts for $30 \%$ to $40 \%$ of all the machine failures [1]. Due to the complex working condition and long-time operation, rolling bearings are also easily damaged. The unexpected failure may harm the production and stability of machines [2]. In today's mechanical and electrical equipment, once the bearing failure occurs and is not quickly diagnosed, it will produce immeasurable losses. Therefore, the correct identification of bearing faults is essential to ensure the normal operation of electromechanical equipment and the production of enterprises.

However, many deep learning methods currently are based on huge amounts of data. In the domain of fault diagnosis, it is an enormous challenge to obtain sufficient labeled training samples. This brings many difficulties to fault diagnosis and hinders the development of a new deep learning method in practical production. The reasons for this problem are concluded as follows.

In actual production, the probability of occurrence of bearing fault types is different, and the number of training samples collected for different fault categories is not balanced. Therefore, it is often challenging to collect enough samples for each failure type.

The working environment of bearing is very complex, and there are many influencing factors. It is difficult to collect enough training samples in a certain condition.

Since the classification of fault categories requires corresponding professional knowledge, manually labeling massive data may be an arduous task.

There are many applications of deep learning in fault diagnosis, including convolutional neural network (CNN) [3]- [5], recurrent network (RNN) [6], and auto-encoders. Li et al. [7] applied a convolution neural network to bearing fault diagnosis and asynchronous motor. Zhang et al. [8] proposed a WDCNN model, which uses a wide convolution kernel for more feature extraction, suppresses noise to a certain extent, and improves the accuracy of the convolution model in fault diagnosis. Salim [9] uses the discrete wavelet transform (DWT) to obtain the category characteristics of the signal. Zhao et al. [10] proposed a deep residual shrinkage network based on the deep residual network, which can notice the important feature through the attention mechanism. Zhou et al. [11] proposed an improved stacked RNN model using RNN to extract temporal features and solved the problem of gradient disappearance in the stacking process by GRU. Lei et al. [12] used SAE to diagnose rolling bearings and achieved much better results than traditional methods. Zhang et al. [13] proposed a convolutional neural network with training Interference for fault diagnosis.

The above research has made a lot of progress, but these methods are based on sufficient training samples, which does not solve the problem of training with limited data availability. To solve the problem, Bromley J et al. [14] use two convolutional neural networks to verify whether the signature on the check is consistent with the reserved signature of the bank. Koch et al. [15] proposed a Siamese neural network for pattern recognition. Zhang et al. [16] established a few-shot learning model based on CNN, which is used for bearing fault diagnosis.

The main contributions of this paper are as follows:

• A new Siamese network model for few-shot learning is proposed for tackling the problem of limited data availability. • To better extract the different characteristics of the signal, residual blocks are introduced into the Siamese network. • The proposed method achieves higher accuracy under the noise environment with limited data availability.

![](images/c8fb4610102ac056ca68c033d6a8a00498925161ff8c3906502cef641db1e261.jpg)  
Fig. 1. The architecture of the few-shot learning model based on WRCNN.

# II. FEW-SHOT LEARNING

# A. Franmework

Fig. 1 shows the architecture of the few-shot learning model proposed in this paper.

Our model is based on a convolutional neural network with residual blocks (WRCNN), in which two identical WRCNN networks share weights. The WRCNN network architecture is described in detail in Table I. Firstly, it uses a wide kernel to extract features. This design strategy avoids the problem that small kernels are not suitable for noisy environments. Then multiple residual blocks are used to avoid overfitting and degradation with the increase of network layers. Our model with residual blocks can obtain better feature representation with limited data availability, which improves the performance of the proposed new Siamese network.

# B. Input

The input of our model is the same or different types of sample pairs. For an $_ \mathrm { N }$ categories classification task, there are $N ( N { - } 1 ) / 2$ sample pairs are selected as inputs of the Siamese network, while the traditional classification neural networks only have $( N - 1 ) / 2$ samples. Therefore, this strategy greatly improves the number of input samples.

# C. DisTance Metric

When input pairs pass through the fully connected layer in WRCNN, the extracted feature vectors are denoted as vectors

$\mathrm { X }$ and $\mathrm { Y }$ respectively. In Our model, the similarity between vectors $\mathrm { X }$ and $\mathrm { Y }$ is measured by the L2 distance. The similarity of the input pair is calculated by (1).

$$
\operatorname { d i s t } ( X , Y ) = { \sqrt { \sum _ { i = 1 } ^ { n } ( x _ { i } - y _ { i } ) ^ { 2 } } }
$$

The feature vectors $\mathrm { X }$ and Y got from WRCNN are input to a distance measurement layer for similarity measurement. In this paper, The distance between the vectors $\mathrm { X }$ and $\mathrm { Y }$ is computed by the Euclidean distance.

TABLE I. FEW-SHOT LEARNING MODEL DETAILS BASED ON WRCNN   

<table><tr><td></td><td>Layer Type</td><td>Kernel Size/Stride</td><td>Kernel Number</td><td>Output Size</td><td>Padding</td></tr><tr><td>1</td><td>Convolution1</td><td>64x1/16x1</td><td>16</td><td>128x16</td><td>same</td></tr><tr><td>2</td><td>Pooling1</td><td>2x1/2x1</td><td>16</td><td>64x16</td><td>valid</td></tr><tr><td>3</td><td>Residual Block 1</td><td>3x1/1x1</td><td>32</td><td>64x32</td><td>same</td></tr><tr><td>4</td><td>Pooling2</td><td>2x1/2x1</td><td>32</td><td>32x32</td><td>valid</td></tr><tr><td>5</td><td>Residual Block 2</td><td>3x1/1x1</td><td>64</td><td>32x64</td><td>same</td></tr><tr><td>6</td><td>Pooling3</td><td>2x1/2x1</td><td>64</td><td>16x64</td><td>valid</td></tr><tr><td>7</td><td>Residual Block 3</td><td>3x1/1x1</td><td>64</td><td>16x64</td><td>same</td></tr><tr><td>8</td><td>Pooling4</td><td>2x1/2x1</td><td>64</td><td>8x64</td><td>valid</td></tr><tr><td>9</td><td>Residual Block 4</td><td>3x1/1x1</td><td>64</td><td>8x64</td><td>same</td></tr><tr><td>10</td><td>Pooling5</td><td>2x1/2x1</td><td>16</td><td>4x64</td><td>valid</td></tr><tr><td>11</td><td>Fully- connected</td><td>100</td><td>1</td><td>100x1</td><td></td></tr></table>

# D. Contrastive Loss

The loss function used in our model is contrastive loss [17], which can effectively deal with the relationship between paired samples in the Siamese neural network. The expression of the contrast loss is shown in (2).

$$
L { = } \frac { 1 } { 2 N } \sum _ { n = 1 } ^ { N } Y D ^ { 2 } + ( 1 - Y ) \operatorname* { m a x } ( \operatorname* { m a x } { ( } \mathbf { m } \arg \operatorname* { i n } - D , 0 ) ^ { 2 }
$$

Where D denotes the sigmoid function defined as (3).

$$
\mathbf { d } = \left\| a _ { n } - b _ { n } \right\| _ { 2 }
$$

Y represents whether the input pair is of the same type of fault. $\mathrm { Y } { = } 1$ denotes that the input pair is similar, ${ \mathrm { Y } } { = } 0$ means not dissimilarity, and margin is the set threshold. M is a margin and defines a radius around the embedding space of a sample.

![](images/09438711b9fcd539bb851daf980ddcc0f1e9184d809d45c6f114767116339c12.jpg)  
Fig. 2. Workflow for the few-shot learning model.

# E. Training

The workflow of fault diagnosis based on the few-shot learning model is represented in Fig. 2. The same or different types of sample pairs are used as the input of this model. The output data is the similarity of each pair of samples, as shown in (1). The loss is computed by (2), and our model is optimized by an RMS optimizer.

# III. EXPERIMENTS AND RESULTS ON CWRU DATASET

# A. Data Description

In this experiment, the performance of the proposed model is evaluated by using the data set of CWRU [18]. The original data of the experiment in this paper are 12K fault data of the drive end bearing in the CWRU data set. This data set has four categories of the bearing fault location. Each category of the bearing fault position has three types of fault diameter. There are ten categories of fault data in our experiments.

During the experiment, the input sample contains signals extracted from two vibration signals. As shown in Fig. 3, the input pair is produced by a sliding window. Data set A, B and C denote different load conditions, containing 660 training pairs and 25 test pairs.

![](images/b0094d3b9846c42cc67f04a20274621f4262ab8b569d09d700108f06b5636983.jpg)  
Fig. 3. Workflow for sample generation.

# B. Performance Under Different Training Samples

In this part, we will evaluate the accuracy of our model with different numbers of training pairs, and compare it with other learning models. The comparison models include SVM, WDCNN, and the Siamese network model based on WDCNN. We extract 6, 9, 12, 20, 30, 60, 90, 150, and 600 samples for each type of bearing failure to form different training sets. We set $60 \%$ of each set as the training set. Finally, the whole testing set (750 test samples) is used to verify the performance of the models.

The result of this experiment is shown in Fig. 4. Using more training samples can improve the accuracy of all models. And under all experimental conditions, the deep learning model has higher accuracy than SVM. With 60 training samples, WDCNN, five-shot models based on WDCNN and WRCNN have reached $7 3 . 9 7 \%$ , $8 2 . 8 0 \%$ , and $8 5 . 3 3 \%$ accuracies, which is much better than the accuracy of SVM.

By comparing the accuracy of the WDCNN and five-shot model based on WDCNN in a different number of training samples, we can find that the diagnostic rate of the five-shot model is nearly $1 0 \%$ higher than that of WDCNN with limited data availability.

![](images/5a2637a5d446faba7f651b4c60f1b5224977e5b758153a0d0c879406c7b4d558.jpg)  
Fig. 4. Diagnosis results with a different number of training samples.

We can also find that the proposed five-shot model based on WRCNN has $3 \%$ performance improvement compared with WDCNN with 60, 90, 120, 300, and 600 training samples. When 900 and 1500 training samples are available, the accuracies of the two five-shot models are very close and reach $9 8 \%$ . This result shows that our five-shot model based on WRCNN has better performance with limited data availability.

![](images/36591893437eccab4fa53ed548107b1b73d5b6c6a212c28a5823b77771972f7d.jpg)  
Fig. 5. Feature visualization via t-SNE.

Fig. 5 (a), (b) present the feature visualization of our model via t-SNE with 60 training samples. Fig. 6 (a), (b) are confusion matrices of 60 training pairs. It can be seen from Fig. 5 (a), (b) that our model can extract features more accurately than the five-shot model based on WDCNN, especially 2, 3, and 8 categories of fault. Fig. 6 (a), (b) show that the five-shot model based on WRCNN has a higher diagnostic rate for 2, 3, and 8 categories.

![](images/810e662ffd7a0f0be64bc66447f4ac7c61939a407d1fe39855a17824e02d818a.jpg)  
Fig. 6. Confusion matrix of 60 training pairs.

# C. Performance under Noise Environment

We will evaluate the accuracy of our model in a complex working environment. We add Gaussian white noise to the

primitive signal to simulate the noise environment of the bearing, and the noise is measured by the Signal-to-noise ratio (SNR), which is defined as (6).

$$
S N R _ { d B } = 1 0 \log _ { 1 0 } ( P _ { s i g n a l } / P _ { n o i s e } )
$$

$\mathrm { \Delta P _ { s i g n a l } }$ and $\mathrm { { P _ { n o i s e } } }$ represent the power of signal and noise respectively. The SNR range of noise is between $- 4 \ \mathrm { d B }$ and 10 dB.

TABLE II. PERFORMANCE UNDER NOISE ENVIRONMENTS   

<table><tr><td rowspan="2">MODEL</td><td rowspan="2">EXP</td><td colspan="8">SNR (dB)</td></tr><tr><td>-4</td><td>-2</td><td>0</td><td>2</td><td>4</td><td>6</td><td>8</td><td>10</td></tr><tr><td rowspan="8">Five-shot (WRCNN)</td><td>60</td><td>41.28</td><td>56.56</td><td>72.37</td><td>79.80</td><td>82.76</td><td>84.29</td><td>84.49</td><td>85.44</td></tr><tr><td>90</td><td>44.15</td><td>59.51</td><td>75.92</td><td>86.03</td><td>90.05</td><td>91.89</td><td>92.81</td><td>93.29</td></tr><tr><td>120</td><td>44.72</td><td>60.76</td><td>77.59</td><td>88.24</td><td>92.43</td><td>94.09</td><td>95.11</td><td>95.44</td></tr><tr><td>200</td><td>44.39</td><td>59.04</td><td>79.32</td><td>91.73</td><td>96.37</td><td>97.72</td><td>97.91</td><td>98.13</td></tr><tr><td>300</td><td>46.04</td><td>60.33</td><td>78.68</td><td>90.87</td><td>95.24</td><td>96.92</td><td>97.52</td><td>97.76</td></tr><tr><td>600</td><td>38.24</td><td>57.69</td><td>76.77</td><td>90.87</td><td>95.79</td><td>97.47</td><td>97.87</td><td>98.08</td></tr><tr><td>900</td><td>24.80</td><td>43.35</td><td>65.89</td><td>80.57</td><td>90.96</td><td>95.13</td><td>96.68</td><td>97.48</td></tr><tr><td>1500</td><td>28.65</td><td>47.08</td><td>75.13</td><td>93.00</td><td>98.27</td><td>99.25</td><td>99.47</td><td>99.53</td></tr><tr><td rowspan="8">Five-shot （WDCNN)</td><td>60</td><td>31.83</td><td>47.64</td><td>63.39</td><td>73.91</td><td>78.39</td><td>80.69</td><td>81.74</td><td>82.35</td></tr><tr><td>90</td><td>34.70</td><td>50.08</td><td>66.53</td><td>79.93</td><td>86.44</td><td>89.24</td><td>90.26</td><td>90.95</td></tr><tr><td>120</td><td>31.87</td><td>49.04</td><td>67.08</td><td>81.42</td><td>88. 12</td><td>91.05</td><td>91.69</td><td>92.29</td></tr><tr><td>200</td><td>29.91</td><td>45.52</td><td>61.32</td><td>76.55</td><td>85.69</td><td>90.79</td><td>92.70</td><td>93.72</td></tr><tr><td>300</td><td>29.30</td><td>44.25</td><td>62.13</td><td>77.88</td><td>86.63</td><td>91.33</td><td>93.63</td><td>94.55</td></tr><tr><td>600</td><td>28.75</td><td>45.77</td><td>65.63</td><td>80.39</td><td>88.63</td><td>92.49</td><td>94.34</td><td>95.22</td></tr><tr><td>900</td><td>38.95</td><td>54.09</td><td>72.59</td><td>87.59</td><td>94.20</td><td>96.92</td><td>97.87</td><td></td></tr><tr><td>1500</td><td>35.05</td><td>49.61</td><td>66.33</td><td>82.17</td><td>92.65</td><td>96.48</td><td>98.10</td><td>98.21 98.81</td></tr><tr><td rowspan="11">WDCNN</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>60</td><td>31.43</td><td>45.13</td><td>58.11</td><td>66.07</td><td>70.12</td><td>72.56</td><td>72.82</td><td>73.26</td></tr><tr><td>90</td><td>39.78</td><td>56. 64</td><td>67.12</td><td>71.86</td><td>74. 74</td><td>75.84</td><td>76.75</td><td>77. 09</td></tr><tr><td>120</td><td>37.27</td><td>56.02</td><td>70.84</td><td>77.21</td><td>80.06</td><td>81.65</td><td>82.81</td><td>83.70</td></tr><tr><td>200</td><td>42. 42</td><td>64.59</td><td>82. 87</td><td>89.13</td><td>92.02</td><td>93.20</td><td>93.84</td><td>94.10</td></tr><tr><td>300</td><td>44.57</td><td>71. 68</td><td>87.39</td><td>93.31</td><td>94.98</td><td>96.06</td><td>96.41</td><td>96.61</td></tr><tr><td>600</td><td></td><td>35.17</td><td>59.19</td><td>78.21</td><td>89.62</td><td>93.95</td><td>95.67</td><td>96.61 96.89</td></tr><tr><td>900</td><td></td><td>47.77</td><td>68.85</td><td>87.95</td><td>95.09 97.25</td><td>98.00</td><td>98.29</td><td>98.50</td></tr><tr><td>1500</td><td>37.81</td><td>63.99</td><td>90.49</td><td>97.35</td><td>98.63</td><td>98.79</td><td>98.78</td><td>98.92</td></tr></table>

Table II shows the results of diagnosis by WDCNN and few-shot learning models. It can be seen from Table II that the noise has a bad influence on the classification accuracy. At the same time, improving the number of samples can reduce this influence.

To better compare the performance of the three models under the different intensities of noise, Fig. 7 is plotted.

![](images/7ed2c4f589c53e25efa79af2c5c4585edfcc9884f8631be448fc9c8a9795d8a6.jpg)  
Fig. 7. Results of different training samples under noisy environments.

As shown in Fig. 7, the proposed model always achieves higher accuracies than the few-shot model based on WDCNN. Especially in a small number of input pairs, this advantage is more obvious, and it achieves an accuracy improvement of $9 \%$ in a noise environment of 0 dB. With the increase of training pairs, the accuracy of the few-shot model based on WDCNN approaches $9 8 \%$ . However, our proposed model still has a high accuracy rate in all experimental conditions. For example, our model can still improve the accuracy by $5 \%$ with 600 training samples.

![](images/eb7f0f08a326f016bd48da8092580a88758dadf2521e4f81513273c178ea6bbc.jpg)  
Fig. 8. Diagnosis results with a different number of training samples.

# IV. EXPERIMENTS AND RESULTS ON MFPT DATASET

# A. Data Description

The MFPT dataset [19] is another commonly used dataset for bearing fault diagnosis. This dataset consists of the baseline set, inner race fault set, and outer race fault set. The baseline set named data set A has three baseline conditions. The inner race fault set named data set B includes seven inner race fault conditions. The outer race fault set named data set C contains seven outer race fault conditions. Each bearing condition randomly generates 660 training samples and 25 test samples.

In this experiment, the input pair is also produced by a sliding window. Data sets A, B and C denotes different bearing fault.

TABLE III. PERFORMANCE UNDER NOISE ENVIRONMENTS   

<table><tr><td rowspan=2 colspan=9>SNR(dB)MODEL   EXP  -4  -2  0   2    4    6    8   10</td></tr><tr><td rowspan=1 colspan=2>0   2</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=3>6    8   10</td></tr><tr><td rowspan=1 colspan=1>60</td><td rowspan=1 colspan=1>67.12</td><td rowspan=1 colspan=1>73.73</td><td rowspan=1 colspan=1>84.72</td><td rowspan=1 colspan=1>92.35</td><td rowspan=1 colspan=1>93.84</td><td rowspan=1 colspan=3>94.37 94.53 94.67</td></tr><tr><td rowspan=1 colspan=1>90</td><td rowspan=1 colspan=1>67.33</td><td rowspan=1 colspan=1>75.65</td><td rowspan=1 colspan=1>86.77</td><td rowspan=1 colspan=1>94.51</td><td rowspan=1 colspan=1>97.65</td><td rowspan=1 colspan=3>98.08 98.11 98.19</td></tr><tr><td rowspan=1 colspan=1>120</td><td rowspan=1 colspan=1>71.89</td><td rowspan=1 colspan=1>81.01</td><td rowspan=1 colspan=1>92.83</td><td rowspan=1 colspan=1>96.96</td><td rowspan=1 colspan=1>98.05</td><td rowspan=1 colspan=1>98.59</td><td rowspan=1 colspan=2>98.40 98.45</td></tr><tr><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>71.17</td><td rowspan=1 colspan=1>78.24</td><td rowspan=1 colspan=1>90.27</td><td rowspan=1 colspan=1>97.25</td><td rowspan=1 colspan=1>99.09</td><td rowspan=1 colspan=1>99.36</td><td rowspan=1 colspan=2>99.47 99.49</td></tr><tr><td rowspan=1 colspan=1>Five-shot  300</td><td rowspan=1 colspan=1>74.48</td><td rowspan=1 colspan=1>82.11</td><td rowspan=1 colspan=1>93.17</td><td rowspan=1 colspan=1>97.52</td><td rowspan=1 colspan=1>99.12</td><td rowspan=1 colspan=1>99.28</td><td rowspan=1 colspan=2>99.47 99.55</td></tr><tr><td rowspan=1 colspan=1>（WRCNN）    600</td><td rowspan=1 colspan=1>73.31</td><td rowspan=1 colspan=1>79.55</td><td rowspan=1 colspan=1>92.40</td><td rowspan=1 colspan=1>97.87</td><td rowspan=1 colspan=1>99.07</td><td rowspan=1 colspan=1>99.31</td><td rowspan=1 colspan=2>99.47 99.57</td></tr><tr><td rowspan=1 colspan=1>900</td><td rowspan=1 colspan=1>72.59</td><td rowspan=1 colspan=1>76.96</td><td rowspan=1 colspan=1>88.32</td><td rowspan=1 colspan=1>97.71</td><td rowspan=1 colspan=1>99.07</td><td rowspan=1 colspan=1>99.36</td><td rowspan=1 colspan=2>99.81 99.79</td></tr><tr><td rowspan=1 colspan=1>1500</td><td rowspan=1 colspan=1>73.27</td><td rowspan=1 colspan=1>78.37</td><td rowspan=1 colspan=1>93.76</td><td rowspan=1 colspan=1>98.48</td><td rowspan=1 colspan=1>99.25</td><td rowspan=1 colspan=1>99.76</td><td rowspan=1 colspan=2>99.92 99.97</td></tr><tr><td rowspan=1 colspan=1>60</td><td rowspan=1 colspan=1>45.63</td><td rowspan=1 colspan=1>53.31</td><td rowspan=1 colspan=1>59.87</td><td rowspan=1 colspan=1>64.83</td><td rowspan=1 colspan=1>70.72</td><td rowspan=1 colspan=1>76.24</td><td rowspan=1 colspan=2>78.75 79.92</td></tr><tr><td rowspan=1 colspan=1>90</td><td rowspan=1 colspan=1>47.39</td><td rowspan=1 colspan=1>53.31</td><td rowspan=1 colspan=1>61.31</td><td rowspan=1 colspan=1>72.16</td><td rowspan=1 colspan=1>81.49</td><td rowspan=1 colspan=1>86.53</td><td rowspan=1 colspan=1>89.95</td><td rowspan=1 colspan=1>89.92</td></tr><tr><td rowspan=1 colspan=1>120</td><td rowspan=1 colspan=1>40.48</td><td rowspan=1 colspan=1>48.88</td><td rowspan=1 colspan=1>57.92</td><td rowspan=1 colspan=1>68.77</td><td rowspan=1 colspan=1>79.92</td><td rowspan=1 colspan=1>88.16</td><td rowspan=1 colspan=1>90.99</td><td rowspan=1 colspan=1>93.23</td></tr><tr><td rowspan=1 colspan=1>Five-shot  200</td><td rowspan=1 colspan=1>30.99</td><td rowspan=1 colspan=1>39.23</td><td rowspan=1 colspan=1>48.77</td><td rowspan=1 colspan=1>63.15</td><td rowspan=1 colspan=1>72.99</td><td rowspan=1 colspan=1>82.61</td><td rowspan=1 colspan=1>88.35</td><td rowspan=1 colspan=1>92.24</td></tr><tr><td rowspan=1 colspan=1>（WDCNN）   300</td><td rowspan=1 colspan=1>28.24</td><td rowspan=1 colspan=1>33.33</td><td rowspan=1 colspan=1>45.73</td><td rowspan=1 colspan=1>58.96</td><td rowspan=1 colspan=1>74.96</td><td rowspan=1 colspan=1>83.79</td><td rowspan=1 colspan=1>91.01</td><td rowspan=1 colspan=1>93.76</td></tr><tr><td rowspan=1 colspan=1>600</td><td rowspan=1 colspan=1>30.48</td><td rowspan=1 colspan=1>35.95</td><td rowspan=1 colspan=1>50.48</td><td rowspan=1 colspan=1>65.87</td><td rowspan=1 colspan=1>79.87</td><td rowspan=1 colspan=1>89.31</td><td rowspan=1 colspan=1>93.97</td><td rowspan=1 colspan=1>96.75</td></tr><tr><td rowspan=1 colspan=1>900</td><td rowspan=1 colspan=1>38.53</td><td rowspan=1 colspan=1>44.45</td><td rowspan=1 colspan=1>55.87</td><td rowspan=1 colspan=1>68.32</td><td rowspan=1 colspan=1>80.64</td><td rowspan=1 colspan=1>88.29</td><td rowspan=1 colspan=1>93.44</td><td rowspan=1 colspan=1>96.29</td></tr><tr><td rowspan=1 colspan=1>1500</td><td rowspan=1 colspan=1>40.67</td><td rowspan=1 colspan=1>46.48</td><td rowspan=1 colspan=1>55.49</td><td rowspan=1 colspan=1>69.68</td><td rowspan=1 colspan=1>83.31</td><td rowspan=1 colspan=1>90.77</td><td rowspan=1 colspan=1>95.84</td><td rowspan=1 colspan=1>97.39</td></tr><tr><td rowspan=1 colspan=1>60</td><td rowspan=1 colspan=1>73.73</td><td rowspan=1 colspan=1>66.88</td><td rowspan=1 colspan=1>75.87</td><td rowspan=1 colspan=1>85.25</td><td rowspan=1 colspan=1>91.07</td><td rowspan=1 colspan=1>93.47</td><td rowspan=1 colspan=1>94.35</td><td rowspan=1 colspan=1>94.37</td></tr><tr><td rowspan=1 colspan=1>90</td><td rowspan=1 colspan=1>75.28</td><td rowspan=1 colspan=1>80.32</td><td rowspan=1 colspan=1>86.77</td><td rowspan=1 colspan=1>91.79</td><td rowspan=1 colspan=1>93.60</td><td rowspan=1 colspan=1>93.92</td><td rowspan=1 colspan=1>94.35</td><td rowspan=1 colspan=1>94.77</td></tr><tr><td rowspan=1 colspan=1>120</td><td rowspan=1 colspan=1>71.73</td><td rowspan=1 colspan=1>83.07</td><td rowspan=1 colspan=1>91.33</td><td rowspan=1 colspan=1>94.05</td><td rowspan=1 colspan=1>93.97</td><td rowspan=1 colspan=1>95.33</td><td rowspan=1 colspan=1>95.84</td><td rowspan=1 colspan=1>95.55</td></tr><tr><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>75.71</td><td rowspan=1 colspan=1>86.19</td><td rowspan=1 colspan=1>93.76</td><td rowspan=1 colspan=1>95.68</td><td rowspan=1 colspan=1>96.96</td><td rowspan=1 colspan=1>97.73</td><td rowspan=1 colspan=1>98.03</td><td rowspan=1 colspan=1>98.08</td></tr><tr><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>70.69</td><td rowspan=1 colspan=1>82.51</td><td rowspan=1 colspan=1>90.85</td><td rowspan=1 colspan=1>95.31</td><td rowspan=1 colspan=1>97.97</td><td rowspan=1 colspan=1>98.51</td><td rowspan=1 colspan=1>98.99</td><td rowspan=1 colspan=1>99.33</td></tr><tr><td rowspan=1 colspan=1>WDCNN     600</td><td rowspan=1 colspan=1>69.33</td><td rowspan=1 colspan=1>81.20</td><td rowspan=1 colspan=1>90.16</td><td rowspan=1 colspan=1>95.39</td><td rowspan=1 colspan=1>98.19</td><td rowspan=1 colspan=1>99.71</td><td rowspan=1 colspan=1>99.81</td><td rowspan=1 colspan=1>99.81</td></tr><tr><td rowspan=1 colspan=1>900</td><td rowspan=1 colspan=1>71.15</td><td rowspan=1 colspan=1>81.81</td><td rowspan=1 colspan=1>90.61</td><td rowspan=1 colspan=1>94.77</td><td rowspan=1 colspan=1>97.28</td><td rowspan=1 colspan=1>98.72</td><td rowspan=1 colspan=1>99.41</td><td rowspan=1 colspan=1>99.52</td></tr><tr><td rowspan=1 colspan=1>1500</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

# B. Performance Under Different Training Samples

During this experiment, We will evaluate the accuracy of our model with different numbers of training pairs on the MFPT dataset.

The result of this experiment is presented in Fig. 8. It is consistent with the result of the experiment on the CWRU dataset that the few-shot learning model has higher accuracy than SVM. The diagnostic accuracy of SVM is under $60 \%$ with 60 input samples, while the recognition rate of deep learning models can reach $80 \%$ .

The proposed model and WDCNN always achieve higher diagnostic accuracies than the few-shot model based on WDCNN with 60, 90, 120, and 300 training samples. By comparing the accuracy of the WDCNN and five-shot model based on WRCNN in a different number of training samples, we can find that the accuracy of the five-shot model has a $7 \%$ performance improvement compared with WDCNN with limited data availability.

# C. Performance Under Noise Environment

In this experiment, we will verify the performance of our model in a complex working environment. The complex working environment is simulated by adding Gaussian white noise to the primitive signal.

Table III shows the results of diagnosis by WDCNN model and the few-shot models under noise environment. The proposed model and WDCNN always achieve higher accuracies than the few-shot model based on WDCNN. Especially in a noise environment of -4 dB, the accuracy of the few-shot model based on WDCNN is under $40 \%$ , while the accuracy of the proposed model and WDCNN achieve over $70 \%$ accuracy.

The fault diagnosis accuracy of the proposed model is nearly $4 \%$ higher than that of WDCNN with 60 and 90 training data. Our proposed model can extract features more accurately than the other models and has better generalization ability with limited data availability.

# V. CONCLUSION

This paper concentrates on the problem of data scarcity in the fault diagnosis of bearings, we propose a new Siamese network model based on WRCNN. This model obtains a better feature representation of the input pair by introducing the residual blocks and achieves better recognition accuracy. The proposed model was evaluated on CWRU and MFPT bearing datasets. To compare with the WDCNN model and the fewshot learning model based on WDCNN, four experiments were carried out. The experiment shows that the performance of our model performs better under the noise environment with limited data availability, which proves the effectiveness of the proposed few-shot learning model.

# ACKNOWLEDGMENT

This work was supported in part by the State Ministry of Science and Technology Innovation Fund of China under Grant 2018IM030200, in part by the National Key Research and Development Program of China under Grant SQ2019YFB170107, in part by the National Natural Foundation of China under Grant U1708255.

# REFERENCES

[1] C. Heising, "IEEE recommended practice for the design of reliable industrial and commercial power systems." IEEE Inc., New York (2007).

[2] A. Rai, and S. H. Upadhyay. "A review on signal processing techniques utilized in the fault diagnosis of rolling element bearings." Tribology International (2016):289-306.   
[3] L. Wen, X. Li, L. Gao, and Y. Zhang, "A new convolutional neural network-based data-driven fault diagnosis method." IEEE Transactions on Industrial Electronics 65.7 (2017): 5990-5998.   
[4] H. Wang, Z. Liu, D. Peng, Y. Qin, ''Understanding and learning discriminant features based on multiattention 1DCNN for wheelset bearing fault diagnosis,'' IEEE Transactions on Industrial Informatics, vol. 16, pp. 5735-5745, 2019.   
[5] D. Peng, H. Wang, Z. Liu, W. Zhang, and J. Chen, ''Multibranch and multiscale CNN for fault diagnosis of wheelset bearings under strong noise and variable load condition,'' IEEE Transactions on Industrial Informatics, vol. 16, pp. 4949-4960, 2020.   
[6] Z. Peng, X. Cheng, and D. D. Fu, ''RNN-based method for fault Ddagnosis of grinding system,'' 2017 IEEE 7th Annual International Conference on CYBER Technology in Automation, Control, and Intelligent Systems (CYBER), IEEE, pp. 673-678,2017.   
[7] H. Li, Q. Zhang, X. Qin, and Y. Sun, "Fault diagnosis method for rolling bearings based on short-time Fourier transform and convolution neural network." J. Vib. Shock 37.19 (2018): 124-131.   
[8] W. Zhang, G. Peng, C. Li, Y. Chen, and Z. Zhang, ''A new deep learning model for fault diagnosis with good anti-noise and domain adaptation ability on raw vibration signals,'' Sensors, vol. 17, pp. 425, 2017.   
[9] S. Lahmiri, "Features extraction from high frequency domain for retina digital images classification." Journal of Advances in Information Technology 4.4 (2013): 194-198.   
[10] M. Zhao, S. Zhong, X. Fu, B. Tang, amd M. Pecht, ''Deep residual shrinkage networks for fault diagnosis,'' IEEE Transactions on Industrial Informatics, vol. 16, pp. 4681-4690, 2019.   
[11] Q. C. Zhou, H. H. Shen, J. Zhao, and X. Liu, ''Bearing fault diagnosis based on improved stacked recurrent neural network,'' Tongji Univ, vol. 47, pp. 1500-1507, 2019.   
[12] F. Jia, Y. Lei, J. Lin, X. Zhou, and N. Lu, ''Deep neural networks: A promising tool for fault characteristic mining and intelligent diagnosis of rotating machinery with massive data,'' Mechanical Systems and Signal Processing, vol. 72, pp. 303-315, 2016.   
[13] Z. Wei, C. Li, G. Peng, Y. Chen, and Z. Zhang, ''A deep convolutional neural network with new training methods for bearing fault diagnosis under noisy environment and different working load,'' Mechanical Systems and Signal Processing, vol. 100, pp. 439-453, 2018.   
[14] J. Bromley, I. Guyon, Y. LeCun, and R. Shah, "Signature verification using a" siamese" time delay neural network." Advances in neural information processing systems 6 (1993): 737-744.   
[15] G. Koch, R. Zemel, and R. Salakhutdinov, ''Siamese neural networks for one-shot image recognition,'' ICML deep learning workshop. pp. 2,2015.   
[16] A. Zhang, S. Li, Y. Cui, W. Yang, and J. Hu, ''Limited data rolling bearing fault diagnosis with few-shot learning,'' IEEE Access, vol. 7, pp. 110895-110904, 2019.   
[17] R. Hadsell, S. Chopra, and Y. LeCun. ''Dimensionality reduction by learning an invariant mapping,'' 2006 IEEE Computer Society Conference on Computer Vision and Pattern Recognition (CVPR'06). IEEE, vol. 2, pp. 1735-1742, 2006.   
[18] W. A. Smith, and B. Robert, ''Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study,'' Mechanical Systems and Signal Processing, vol.64-65, pp. 100-131, 2015.   
[19] L. Yuan, D. Lian, and X Kang, "Rolling bearing fault diagnosis based on convolutional neural network and support vector machine." IEEE Access 8 (2020): 137395-137406.
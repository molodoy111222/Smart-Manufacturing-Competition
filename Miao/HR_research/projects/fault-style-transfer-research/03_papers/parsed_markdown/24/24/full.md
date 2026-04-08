# Few-shot Learning for Rolling Bearing Fault Diagnosis Via Siamese Two-dimensional Convolutional Neural Network

Yizhuo Yang   
Glasgow Colledge   
University of Electronic   
Science and Technology of   
China   
Chengdu, PR China   
yangyizhuo@std.uestc.edu.cn Huan Wang   
School of Mechanical and Electrical Engineering   
University of Electronic   
Science and Technology of China Chengdu, PR China   
wh.huanwang@gmail.com Corresponding authors Zhiliang Liu   
School of Mechanical and Electrical Engineering   
University of Electronic   
Science and Technology of China Chengdu, PR China   
zhiliang_liu@uestc.edu.cn   
Corresponding authors   
Zeyu Yang   
Glasgow Colledge   
University of Electronic   
Science and Technology of   
China   
Chengdu, PR China   
zeyuyang8@gmail.com

Abstract—Data-driven approaches such as deep learning have made great achievements in the field of fault diagnosis. However, most deep learning models acquire a large number of annotated samples to support their training. And for bearing fault detection, it is often difficult or even impossible to collect enough signals for each fault type. In this paper, we demonstrate how a few-shot learning method can be applied in fault diagnosis to lower the amounts of data required to make meaningful predictions. Specifically, we first use a Siamese two-dimensional convolutional neural network to extract the feature vectors of the input fault signal pairs. Second, the absolute difference (L1 distance) between the feature vectors is computed and then input to a fully connected layer with a sigmoid activation function to assess whether the input signal pairs belong to the same class. The Case Western Reserve University bearing data set is used to test the performance of the proposed method. Experimental results show that the proposed few-shot learning approach can obtain good accuracy when training samples are limited.

Keywords—few-shot learning, convolutional neural network, limited data, bearing fault diagnosis

# I. INTRODUCTION

Rolling bearing is one of the most important parts of a mechanical system. Due to the complex working condition and long-time operation, rolling bearings are also easily damaged. The unexpected failure may harm the production and stability of machines [1]. Therefore, detecting the faults in rolling bearings is essential to ensure the mechanical system works in normal conditions.

In recent years, many intelligent methods have been developed for the field of fault diagnosis. Among them, deep learning-based methods have developed rapidly and gained increasing popularity. Different from traditional intelligent models, deep learning can learn high-level representations of the input data automatically through multiple nonlinear layers, which could avoid signal processing and heavy manual feature extraction work [2]. Commonly used deep learning techniques include convolutional neural networks (CNN) [3-6], recurrent networks (RNN) [7], and auto-encoders. For example, Wen et al. [3] proposed a LeNet-5 based two-dimensional convolutional network to perform feature extraction for fault diagnosis. Qu et al. [7] applied an RNN-LSTM based network to realize the intelligent fault diagnosis of a grinding system. Although deep neural networks (DNN) have a strong ability to extract features and have achieved remarkable results in the field of fault diagnosis, most of the intelligent fault diagnosis methods base on DNN need a large number of samples to train the model.

However, in a practical situation, it is difficult to gather sufficient labeled training samples for each fault type. The reasons are concluded as follows: (1) Mechanical system usually works in normal condition while working in the fault condition is not allowed. Therefore, most of the collected data are healthy data and the collected fault data are limited. (2) The working conditions and fault types are unbalanced. As a result, it is unrealistic to gather sufficient samples for each fault type. (3) Manually labeling massive data can be a tough work since it needs corresponding knowledge and huge human labor. Thus, most of the sampled data are unlabeled [8].

To solve the problem of data scarcity, few-shot learning based deep learning methods are addressed and show great potential in many areas. Finn et al. [9] proposed a Model-Agnostic Meta-Learning model, which can learn how to initialize parameters from various few-shot learning tasks, so the trained model can find the optimal mapping function for a new task with few training samples. Snell et al. [10] designed a Prototypical network for few-shot learning, which maps inputs into embedding space, and then it uses the distance between samples to do classification. Xiong et al. [11] developed a multi-modal one-shot learning method and applied the model in the field of texture recognition. Zhang et al. [12] built a Siamese neural network model based on one-dimensional CNN for few-shot learning to realize fault diagnosis.

Inspired by the work of Zhang et al. [12] and the neural network developed by Wen et al. [3]. In this paper, a few-shot learning method is developed for rolling bearing fault diagnosis with limited training data. The contributions of this paper are summarized below:

(1) A few-shot learning method is developed for rolling bearing fault diagnosis to deal with the data scarcity problem via a Siamese neural network based on two-dimensional (2D) CNN.

(2) A novel 2D CNN is proposed to better learn high-level features of different fault types’ signals.

(3) The proposed model can effectively improve the fault diagnosis accuracy with limited training samples compared with other methods.

# II. PROPOSED METHOD

# A. Siamese network based few-shot learning framework

The proposed few-shot learning model architecture is shown in Fig. 1. The input of the model is a sample pair from the same or different categories. Then a Siamese network is set up to obtain the feature vectors and measure the similarity for the input sample pair. The output of the model is the probability that two samples are from the same category. The whole learning process can be divided into four stages in total, including the input stage, feature extraction, distance measurement, and the output stage. This subsection gives a detailed explanation for each stage.

![](images/6e892528b52a69b1e3cce02168b8e58b7aeb1a202f1a7463048c8de44b9a709d.jpg)  
Fig. 1. The structure of the Siamese network-based few-shot learning mode

# 1) Input stage:

Unlike traditional classification networks, the input for the proposed network is a sample pair $( x _ { i } , x _ { j } )$ which contains two samples from the same or different classes, instead of a single sample $x _ { i }$ and its corresponding category’s label $c _ { i }$ . Thus, for a training set $X$ contains $N$ training data, the total number of training sample pairs can be input into the Siamese network is $C _ { N } ^ { 2 } = N \big ( N { - } 1 \big ) \big / 2$ , which is $( N - 1 ) / 2$ times than that of traditional classification neural networks. For example, for a ten categories classification task, if the number of training samples for each category is 5. Then, there are 50 samples for training a traditional classification network, while the amount of training data for the proposed few-shot learning architecture is 1225. Therefore, adopting this strategy can significantly increase the amount of data used to train the model.

In the proposed few-shot learning model, 2D CNNs are used to extract feature vectors, so reshape operation is involved in the input stage to covert one-dimensional signals into images with the shape of $3 2 ~ 6 4$ . The conversion method is shown in Fig. 2. For a time-domain signal with the length of 2048, the whole signal is divided into 32 blocks, and each block contains 64 data points. Then the nth block forms the nth row of the image.

![](images/72df723e21a36a0bd66bc34abcd2c4d07e824ddd90a3b34dfa27540949b38320.jpg)  
Fig. 2. The signal to image conversion method used for processing data

2) Feature extraction:

In this stage, a Siamese network architecture is used to extract features for the input sample pairs. The Siamese network consists of two identical CNNs with the same network structure. For a sample pair $( x _ { i } ^ { k } , x _ { j } ^ { k } )$ , the two samples are fed into two CNNs to generate $F \left( x _ { i } ^ { k } \right)$ and $F \left( x _ { j } ^ { k } \right)$ respectively, where $k$ denotes the kth sample pair and $F ( x )$ represents the feature vector got by one of the CNN when the input is $x$ . The weights are shared between two twine CNNs. Thus, the feature mapping functions are also the same. As a result, for samples with high similarity, the output vector features are also similar even if they are input into different sub-networks.

TABLE I. DETAILS OF THE PROPOSED 2D CNN   

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Kernel size/stride</td><td rowspan=1 colspan=1>Kernelnumber</td><td rowspan=1 colspan=1>Output size</td></tr><tr><td rowspan=1 colspan=1>Covolutionl 1</td><td rowspan=1 colspan=1>3×3/1×1</td><td rowspan=1 colspan=1>32</td><td rowspan=1 colspan=1>30×62×32</td></tr><tr><td rowspan=1 colspan=1>Covolutionl 2</td><td rowspan=1 colspan=1>3×3/1X1</td><td rowspan=1 colspan=1>32</td><td rowspan=1 colspan=1>28×60×32</td></tr><tr><td rowspan=1 colspan=1>Maxpooling1</td><td rowspan=1 colspan=1>4×4</td><td rowspan=1 colspan=1>32</td><td rowspan=1 colspan=1>7×15×32</td></tr><tr><td rowspan=1 colspan=1>Convolution 3</td><td rowspan=1 colspan=1>3×3/1×1</td><td rowspan=1 colspan=1>64</td><td rowspan=1 colspan=1>5×13×64</td></tr><tr><td rowspan=1 colspan=1>Convolution 4</td><td rowspan=1 colspan=1>3×3/1×1</td><td rowspan=1 colspan=1>128</td><td rowspan=1 colspan=1>3×11×128</td></tr><tr><td rowspan=1 colspan=1>Maxpooling2</td><td rowspan=1 colspan=1>2×2</td><td rowspan=1 colspan=1>128</td><td rowspan=1 colspan=1>2×6×128</td></tr><tr><td rowspan=1 colspan=1>Fully connected</td><td rowspan=1 colspan=1>512</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>512×1</td></tr></table>

Inspired by the work of Wen et al. [3], in this paper, we proposed a 2D CNN as the sub-network to extract features for each sample. The proposed network architecture consists of a sequence of convolutional layers with varying kernel numbers and a fixed stride of 1 as shown in TABLE I. In the network, two convolutional layers are connected to compute the feature map. And a pooling layer is followed by two convolutional layers to improve the computation efficiency and make features more robust. The typical pooling operations are averagepooling and max pooling. To optimize the performance of the network, we adopt maxpooling to complete the pooling operation. The feature map in the final maxpooling layer is flattened into a single vector and then fed into a fully connected layer to generate the final feature vector $F ( x )$ for the input $x$ .

In addition, each convolutional layer is followed by a batch normalization layer to avoid gradient vanishing and accelerate training speed. For the choice of activation function, we use -	
-			-		

	
-	  sigmoidal function for the fully connected layer.

# 3) Distance measurement:

The feature vectors $F \left( x _ { i } ^ { k } \right)$ and $F { \left( x _ { j } ^ { k } \right) }$ got from twin subnetworks are then input into a layer to compute the distance between them.

In the proposed network, we adopt L1 distance as our distance matrix. The distance between the input vectors $D _ { i , j } ^ { k }$ is calculated by Eq. (1).

$$
D _ { i , j } ^ { k } = \left\| F \big ( x _ { i } ^ { k } \big ) - F \big ( x _ { j } ^ { k } \big ) \right\|
$$

4) Output stage:

After the distance $D _ { i , j } ^ { k }$ is measured, a fully connected layer with one neural is applied on $D _ { i , j } ^ { k }$ to convert it to a scaler $H _ { i , j } ^ { k }$ . And a sigmoid function is used to compute the similarity $P _ { i , j } ^ { k }$ for the sample pair. The calculation is given by Eq. (2).

$$
\begin{array} { r } { P _ { i , j } ^ { k } = \sigma \Big ( H _ { i , j } ^ { k } \Big ) } \end{array}
$$

Where $\sigma ( . )$ denotes the sigmoid function, which is defined as Eq. (3).

$$
\sigma ( x ) = \frac { 1 } { 1 + e ^ { - x } }
$$

The output $P _ { i , j } ^ { k }$ ranges from 0 to 1, and the closer $P _ { i , j } ^ { k }$ is to 1, the higher the probability that two samples belong to the same category.

# B. Model training and testing

As shown in Fig. 3, the general workflow for the Siamese network-based few-shot learning method can be summarized as three main steps: data preparation, model training, and model testing. In this subsection, the detailed explanation for model training and testing is given, while the detailed information of data preparation will be presented 		

# 1) Model training:

The input for model training is a sample pair with samples from different or the same categories. The output of the model is a probability $P _ { i , j } ^ { k }$ calculated by Eq. (2), which used to judge whether the input sample pair is from the same class. Let the ground truth $T _ { i , j } ^ { k }$ defined as follow: if $x _ { i } ^ { j }$ and $\boldsymbol { x } _ { j } ^ { k }$ have the same fault type, $T _ { i , j } ^ { k } { = } 1$ , and $T _ { i , j } ^ { k } { = } 0$ otherwise. Then by calculating the loss $L$ between $P _ { i , j } ^ { k }$ and the ground truth $T _ { i , j } ^ { k }$ , the weights of the network can be updated using the gradient descent algorithm.

![](images/b8b28d5ac3361b47586eeb2a93aabc194b5a4f728980d1b293014edcd5d74406.jpg)  
Fig. 3. General workflow for Siamese network-based few-shot learning model

In the proposed network, we use Adam optimizer to optimize the network and adopt cross-entropy loss as our loss function, which is calculated by Eq. (4).

$$
L \left( x _ { i } ^ { k } , x _ { j } ^ { k } \right) = T _ { i , j } ^ { k } \log ( P _ { i , j } ^ { k } ) + \left( 1 - T _ { i , j } ^ { k } \right) \log \left( 1 - P _ { i , j } ^ { k } \right)
$$

# 2) Model testing:

Different from the traditional classification network, the test strategy for $\mathrm { K }$ -way few-shot learning is shown on the bottom of Fig. 3, where K-way means there are K fault types in total. Firstly, a support set $S$ , which contains $\mathrm { K }$ samples is established as shown in Eq. (5), and all the samples in the support set are from different categories.

$$
{ \cal { S } } = \left\{ s _ { 1 } , s _ { 2 } , . . . , s _ { k } \right\}
$$

For a given test sample $x _ { t }$ , it will combine with each

sample in the support set to create the test set $S _ { t }$ , which contains K test pairs as shown in Eq. (6).

$$
{ \cal { S } } _ { t } = \left\{ \left( x _ { t } , s _ { 1 } \right) , \left( x _ { t } , s _ { 2 } \right) , . . . , \left( x _ { t } , s _ { K } \right) \right\}
$$

Then the sample pairs in the test set are input into the Siamese network to get a probability vector $P$ as shown in Eq. (7), where $p _ { k }$ represents the probability that $x _ { t }$ and $s _ { k }$ belong to the same class.

$$
P = \left\{ p _ { 1 } , p _ { 2 } , . . . , p _ { K } \right\}
$$

Finally, the predicted category $C ^ { * }$ for the test sample $x _ { t }$ is calculated by Eq. (8).

$$
C ^ { * } = \arg \operatorname* { m a x } _ { c } \left( P \right)
$$

# III. EXPERIMENTS AND RESULTS

To verify the effectiveness of the proposed method, we designed two experiments and validate the performances under Case Western Reserve University (CWRU) Bearing Datasets [13]. In this section, the description of the dataset is first given. Then the experimental results and analysis are presented.

# A. Dataset description

The experimental rolling bearings in CWRU bearing dataset have four conditions: normal, inner race fault, outer race fault, and ball fault. For every fault condition, there are three fault diameters: 0.007inch, 0.014inch, and 0.021 inch respectively. Thus, the dataset contains ten types of fault labels in total as shown in 	, where C1, C2, … and C10 are corresponding to ten fault types.

TABLE II. THE FAULT TYPE IN CWRU BEARING DATASET   

<table><tr><td rowspan=1 colspan=1>Fault type</td><td rowspan=1 colspan=1>Faultdiameter(inch)</td><td rowspan=1 colspan=1>Class label</td></tr><tr><td rowspan=1 colspan=1>Normal</td><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>C1</td></tr><tr><td rowspan=1 colspan=1>Ball fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>C2</td></tr><tr><td rowspan=1 colspan=1>Ball fault</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>C3</td></tr><tr><td rowspan=1 colspan=1>Ball fault</td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>C4</td></tr><tr><td rowspan=1 colspan=1>Innner race fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>C5</td></tr><tr><td rowspan=1 colspan=1>Innner race fault</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>C6</td></tr><tr><td rowspan=1 colspan=1>Innner race fault</td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>C7</td></tr><tr><td rowspan=1 colspan=1>Outer race fault</td><td rowspan=1 colspan=1>0.007</td><td rowspan=1 colspan=1>C8</td></tr><tr><td rowspan=1 colspan=1>Outer race fault</td><td rowspan=1 colspan=1>0.014</td><td rowspan=1 colspan=1>C9</td></tr><tr><td rowspan=1 colspan=1>Outer race fault</td><td rowspan=1 colspan=1>0.021</td><td rowspan=1 colspan=1>C10</td></tr></table>

In experiments, we collected the data under four load conditions from 0 to $3 ~ \mathrm { h p }$ at a sampling frequency of $1 2 \mathrm { k H z }$ . Then all the samples are obtained by a sliding window with the length of 2048. For each fault type, 60 samples are selected to create the training set, while 75 samples are collected to create the test set. Therefore, the overall data used in experiments contain 600 samples for training and 750 samples for testing.

# B. Performance under different training samples

In this experiment, we tested the performance of the proposed few-shot learning model under different training samples. The results were then compared with other machine learning and deep learning models, which include support vector machines (SVM) [12], WDCNN [14], and the proposed 2D CNN. We selected 5, 10, 20, 30, 40, and 60 training samples for each fault type respectively from the training dataset to create six sub-training sets. Each model will be fitted under these six sub-training sets and the whole test set (750 test samples) is then used to evaluate the classification accuracy. When training WDCNN, 2D CNN and few-shot learning model, we use Adam optimizer and set the learning rate as 0.0006. The batch size is determined to be 32. For WDCNN and 2D CNN, the models are trained for 100 epochs, while for few-shot learning, the model is trained for 5000 epochs.

![](images/7925f8f501af015785c05656de55c580076f0417dc84faadd8980fc5c4afbee6.jpg)  
Fig. 4. The comparison results under different training samples in noise-free environment

Firstly, we made a comparison between the performance of the proposed few-shot learning model and the traditional machine learning algorithm SVM. In the experiment, we set the decision function shape of SVM into one versus one (ovo). As shown in Fig. 4, the classification accuracy of SVM is much lower compared with that of the proposed method and other deep learning models. For the sub-training set with 50 training samples (5 samples for each fault type), the accuracies of WDCNN, 2D CNN, and few-shot learning model are $5 6 . 8 \%$ $6 4 . 9 \%$ , and $7 1 . 8 \%$ respectively, while the accuracy for SVM is only $3 5 . 7 \%$ . When using 600 training samples to fit the model, the few-shot learning method achieved an accuracy of $9 6 . 2 \%$ which is $2 7 \%$ higher than that of SVM.

Next, we verified whether the proposed method has a better performance compared with 2D CNN and WDCNN. When using the sub-training set that contains 50 samples to fit the models, the few-shot learning method could achieve accuracy of $7 1 . 8 \%$ , which is $6 . 9 \%$ higher than that of 2D CNN and $1 5 \%$ higher than that of WDCNN. When the number of training samples is set to 100, the classification accuracy of the proposed method is $8 . 7 \%$ higher than 2D CNN and $1 9 . 6 \%$ higher than that of WDCNN. As the number of training samples adds to 300, the classification accuracy of the few-shot learning model and 2D CNN are very close, with the figure of $9 5 . 4 \%$ and $9 4 . 9 \%$ . When the training samples finally increase to 600, these three algorithms all achieved accuracies over $9 5 \%$ and 2D CNN outperforms few-shot learning model by $2 . 2 \%$ in accuracy.

The experimental results show that the proposed few-shot learning model achieves much higher accuracy than SVM and has a better performance compared with traditional deep learning classification networks when training data are limited.

# C. Performance under different noise

To simulate the complex working environment of rolling bearings, white Gaussian noise is added to the original signal with different signal-noise ratio (SNR), where a smaller value of SNR represents a stronger noise. In this experiment, the effectiveness of the proposed few-shot learning model is verified in different noise environment with SNR ranges from $0 { \mathrm { ~ d B } }$ to $6 { \mathrm { ~ d B ~ } }$ and the results will be compared with the 2D CNN. For each noise environment, the model will also be trained under different training samples as the first experiment.

The experimental results are shown in 	 . It is clearly shown that the stronger the noise is, the lower the classification accuracy will be. Under the 0 dB noise environment, the few-shot learning model achieves $8 4 . 0 \%$ accuracy in 600 training samples while the accuracy for the 6 dB noise environment is much larger, with the figure of $9 4 . 4 \%$ .

TABLE III. THE CLASSIFICATION ACCURACY UNDER DIFFERENT NOISE   

<table><tr><td rowspan=2 colspan=1>model</td><td rowspan=2 colspan=1>Trainingsamples</td><td rowspan=1 colspan=5>SNR (dB)</td></tr><tr><td rowspan=1 colspan=1>0</td><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>None</td></tr><tr><td rowspan=6 colspan=1>2DCNN</td><td rowspan=1 colspan=1>50</td><td rowspan=1 colspan=1>47.3</td><td rowspan=1 colspan=1>55.3</td><td rowspan=1 colspan=1>59.2</td><td rowspan=1 colspan=1>61.2</td><td rowspan=1 colspan=1>64.9</td></tr><tr><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>57.7</td><td rowspan=1 colspan=1>61.7</td><td rowspan=1 colspan=1>66.4</td><td rowspan=1 colspan=1>70.6</td><td rowspan=1 colspan=1>76.3</td></tr><tr><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>75.1</td><td rowspan=1 colspan=1>77.1</td><td rowspan=1 colspan=1>79.3</td><td rowspan=1 colspan=1>82.3</td><td rowspan=1 colspan=1>91.7</td></tr><tr><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>76.4</td><td rowspan=1 colspan=1>84.0</td><td rowspan=1 colspan=1>88.7</td><td rowspan=1 colspan=1>89.5</td><td rowspan=1 colspan=1>94.9</td></tr><tr><td rowspan=1 colspan=1>400</td><td rowspan=1 colspan=1>80.7</td><td rowspan=1 colspan=1>85.9</td><td rowspan=1 colspan=1>89.1</td><td rowspan=1 colspan=1>90.3</td><td rowspan=1 colspan=1>95.7</td></tr><tr><td rowspan=1 colspan=1>600</td><td rowspan=1 colspan=1>81.7</td><td rowspan=1 colspan=1>86.1</td><td rowspan=1 colspan=1>91.6</td><td rowspan=1 colspan=1>92.2</td><td rowspan=1 colspan=1>98.4</td></tr><tr><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td><td rowspan=1 colspan=1></td></tr><tr><td rowspan=6 colspan=1>Few-shot</td><td rowspan=1 colspan=1>50</td><td rowspan=1 colspan=1>60.2</td><td rowspan=1 colspan=1>71.8</td><td rowspan=1 colspan=1>64.0</td><td rowspan=1 colspan=1>65.2</td><td rowspan=1 colspan=1>71.8</td></tr><tr><td rowspan=1 colspan=1>100</td><td rowspan=1 colspan=1>65.0</td><td rowspan=1 colspan=1>67.1</td><td rowspan=1 colspan=1>74.6</td><td rowspan=1 colspan=1>76.6</td><td rowspan=1 colspan=1>87.6</td></tr><tr><td rowspan=1 colspan=1>200</td><td rowspan=1 colspan=1>75.0</td><td rowspan=1 colspan=1>80.4</td><td rowspan=1 colspan=1>85.0</td><td rowspan=1 colspan=1>89.6</td><td rowspan=1 colspan=1>93.4</td></tr><tr><td rowspan=1 colspan=1>300</td><td rowspan=1 colspan=1>80.1</td><td rowspan=1 colspan=1>83.1</td><td rowspan=1 colspan=1>89.0</td><td rowspan=1 colspan=1>91.0</td><td rowspan=1 colspan=1>95.4</td></tr><tr><td rowspan=1 colspan=1>400</td><td rowspan=1 colspan=1>81.8</td><td rowspan=1 colspan=1>85.2</td><td rowspan=1 colspan=1>89.6</td><td rowspan=1 colspan=1>93.8</td><td rowspan=1 colspan=1>96.0</td></tr><tr><td rowspan=1 colspan=1>600</td><td rowspan=1 colspan=1>84.0</td><td rowspan=1 colspan=1>89.0</td><td rowspan=1 colspan=1>92.0</td><td rowspan=1 colspan=1>94.4</td><td rowspan=1 colspan=1>96.2</td></tr></table>

![](images/f5f1d095270e11a18f64d40d95014f7be9b01f973c5e29a7f5b8435947db127a.jpg)  
Fig. 5. The comparison results under different noise environment

To have a better insight into the comparison results of two models when different intensity of noise is added, Fig. 5 is plotted. As Fig.5 shows, the few-shot learning model always obtains higher accuracies than 2D CNN when using subtraining sets which contain 50 to 200 samples to fit the model. Especially, under 0 dB noise environment with 50 training samples, the proposed model performs $1 2 . 9 \%$ higher in accuracy with 2D CNN. However, when the number of samples used to train the model adds to 300, the accuracies got by two models are close under all noise environments.

# IV. CONCLUSIONS

In this paper, a Siamese network-based few-shot learning method is proposed to address the data scarcity problem for rolling bearing fault diagnosis. The model is trained to judge whether two samples belong to the same category, which is achieved by measuring the distance between the feature vectors of the sample pair input into the Siamese 2D CNN network.

Our model was validated on CWRU bearing datasets and two experiments are conducted to compare its performance with other machine learning and deep learning algorithms. The experimental results show that the proposed model has higher classification accuracies under different noise environment for bearing fault diagnosis with limited training samples, proving the effectiveness of our few-shot learning method.

# ACKNOWLEDGMENT

This work was supported by The National Key Research and Development Program of China (2018YFB1702401).

# REFERENCES

[1] A. Rai and S.H. Upadhyay, "A Review On Signal Processing Techniques Utilized in the Fault Diagnosis of Rolling Element Bearings," Tribol. Int., vol. 96, pp. 289-306, 2016.   
[2] Y. LeCun, Y. Bengio and G. Hinton, "Deep Learning," Nature, vol. 521, no. 7553, pp. 436-444, 2015.   
[3] L. Wen, X. Li, L. Gao and Y. Zhang, "A New Convolutional Neural Network-Based Data-Driven Fault Diagnosis Method," IEEE T. Ind. Electron., vol. 65, no. 7, pp. 5990-5998, 2018.   
[4] H. Wang, Z. Liu, D. Peng and Y. Qin, "Understanding and Learning Discriminant Features based on Multiattention 1DCNN for Wheelset Bearing Fault Diagnosis," in IEEE Transactions on Industrial Informatics, vol. 16, no. 9, pp. 5735-5745, Sept. 2020.   
[5] D. Peng, Z. Liu, H. Wang, Y. Qin and L. Jia, "A Novel Deeper One-Dimensional CNN With Residual Learning for Fault Diagnosis of Wheelset Bearings in High-Speed Trains," in IEEE Access, vol. 7, pp. 10278-10293, 2019.   
[6] D. Peng, H. Wang, Z. Liu, W. Zhang, M.J. Zuo and J. Chen, "Multibranch and Multiscale CNN for Fault Diagnosis of Wheelset Bearings Under Strong Noise and Variable Load Condition," IEEE Transactions on Industrial Informatics, vol. 16; no. 7, pp. 4949-4960, 2020.   
[7] Q. Xing-yu, Z. Peng, X. Chengcheng and F. Dong-dong, "RNN-Based Method for Fault Diagnosis of Grinding System," in, 2017, pp. 673-678.   
[8] B. Yang, Y. Lei, F. Jia and S. Xing, "An Intelligent Fault Diagnosis Approach Based On Transfer Learning From Laboratory Bearings to Locomotive Bearings," Mech. Syst. Signal $P r$ ., vol. 122, pp. 692-706, 2019.   
[9] C. Finn, P. Abbeel and S. Levine, "Model-agnostic meta-learning for fast adaptation of deep networks", Proceedings of the 34th International Conference on Machine Learning (ICML), vol. 70, pp. 1126-1135, 2017.   
[10] Snell Jake, Kevin Swersky and Richard Zemel, "Prototypical networks for few-shot learning", Advances in Neural Information Processing Systems, pp. 4080-4090, 2017.   
[11] P. Xiong, K. He, A. Song and P.X. Liu, "A Novel Multi-Modal One-Shot Learning Method for Texture Recognition," IEEE Access, vol. 7, pp. 182538-182547, 2019.   
[12] A. Zhang, S. Li, Y. Cui, W. Yang, R. Dong and J. Hu, "Limited Data Rolling Bearing Fault Diagnosis with Few-Shot Learning," IEEE Access, vol. 7, pp. 110895-110904, 2019.   
[13] X. Lou and K.A. Loparo, "Bearing Fault Diagnosis Based On Wavelet

Transform and Fuzzy Inference," Mechanical Systems & Signal Processing, vol. 18, no. 5, pp. 1077-1095, 2004. [14] W. Zhang, G. Peng, C. Li, Y. Chen and Z. Zhang, "A New Deep
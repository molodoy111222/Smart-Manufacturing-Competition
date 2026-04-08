# Limited Data Rolling Bearing Fault Diagnosis With Few-Shot Learning

ANSI ZHANG 1,2, SHAOBO LI1,3,4, YUXIN CUI2, WANLI YANG3, RONGZHI DONG3, AND JIANJUN HU 2,3

1Key Laboratory of Advanced Manufacturing Technology of Ministry of Education, Guizhou University, Guiyang 550025,   
2Department of Computer Science and Engineering, University of South Carolina, Columbia, SC 29208, USA   
3School of Mechanical Engineering, Guizhou University, Guiyang 550025, China   
4Guizhou Provincial Key Laboratory of Public Big Data, Guizhou University, Guiyang 550025, China

Corresponding authors: Shaobo Li (lishaobo@gzu.edu.cn) and Jianjun Hu (jianjunh@cse.sc.edu)

This work was supported in part by the National Natural Science Foundation of China under Grant 91746116, in part by the New Model Application Project of National Intelligent Manufacturing under Grant [2017]468, and in part by the Science and Technology Project of Guizhou Province under Grant [2015]4011, Grant [2016]5013, and Grant [2017]5788.

ABSTRACT This paper focuses on bearing fault diagnosis with limited training data. A major challenge in fault diagnosis is the infeasibility of obtaining sufficient training samples for every fault type under all working conditions. Recently deep learning based fault diagnosis methods have achieved promising results. However, most of these methods require large amount of training data. In this study, we propose a deep neural network based few-shot learning approach for rolling bearing fault diagnosis with limited data. Our model is based on the siamese neural network, which learns by exploiting sample pairs of the same or different categories. Experimental results over the standard Case Western Reserve University (CWRU) bearing fault diagnosis benchmark dataset showed that our few-shot learning approach is more effective in fault diagnosis with limited data availability. When tested over different noise environments with minimal amount of training data, the performance of our few-shot learning model surpasses the one of the baseline with reasonable noise level. When evaluated over test sets with new fault types or new working conditions, few-shot models work better than the baseline trained with all fault types. All our models and datasets in this study are open sourced and can be downloaded from https://mekhub.cn/as/fault_diagnosis_with_few-shot_learning/.

INDEX TERMS Deep learning, few-shot learning, bearing fault diagnosis, limited data.

# I. INTRODUCTION

Fault diagnosis is widely applied in diverse areas such as manufacturing, aerospace, automotive, power generation, and transportation [1]–[4]. Recently, intelligent fault diagnosis techniques with deep learning have attracted a lot of attention due to their avoidance of dependency on the time-consuming and unreliable human analysis and increased efficiency in fault diagnosis [5], [6]. However, most of these techniques require a large amount of training data. In real-world fault diagnosis, the signals of the same faults often bear large difference between different working conditions, leading to a major challenge in fault diagnosis: it is often impossible to obtain sufficient samples to make the classifier robust for every fault types. This situation can arise for several reasons: (1) industry systems are not allowed to run into faulty states due to the consequences, especially for critical systems and failures; (2) most electro-mechanical failures occur slowly and follow a degradation path such that failure degradation of a system might take months or even years, which makes it difficult to collect related datasets [7]. (3) working conditions of mechanical systems are very complicated and frequently change from time to time according to production requirements. It is unrealistic to collect and label enough training samples [8]. (4) especially in real-world applications, fault categories and working conditions are usually unbalanced. It is thus difficult to collect enough samples for every fault type under different working conditions.

There are some studies about limited data fault diagnosis. Hang et al. [9] proposed the principal component analysis (PCA) and applied it in the field of high-dimensional unbalanced fault diagnosis data. Duan et al. [10] applied a new support vector data description method for machinery fault diagnosis with unbalanced datasets. In recent years, deep learning has achieved impressive results in application areas such as computer vision, image and video processing, speech recognition, and natural language processing [11]. Deep learning methods have also been applied to fault diagnosis and obtained state-of-the-art results [6] using techniques such as auto-encoders (AE) [12]–[15], restricted boltzmann machine (RBM) [16]–[19], convolutional neural networks (CNNs) [20]–[24], recurrent neural networks (RNNs) [25]–[27], transfer learning based neural networks [28]–[31]. and generative adversary networks GANs e.g. Sun et al. [12] applied sparse auto-encoder (SAE) neural network and achieve superior performance for feature learning and classification in the field of induction motor fault diagnosis. Li et al. [16] applied two-layer deep Boltzmann machines (DBMs) to learn deep representations of the statistical parameters for gearbox fault diagnosis. Zhang et al. [22] proposed CNN with Training Interference (TICNN) for bearing fault diagnosis whose input is raw time-series signal. Zhao et al. [27] designed a deep learning model named Convolutional Bi-directional Long Short-Term Memory Networks (CBLSTM) by combining CNN and LSTM. To address the varying working conditions issues in fault diagnosis, Shao et al. [14] proposed a transfer learning based approach for fault diagnosis. Lu et al. [30] applied a novel deep neural network model with domain adaptation for fault diagnosis. Yang et al. [32] proposed a feature-based transfer neural network (FTNN). To address the unbalanced data in fault diagnosis, Cabrera et al. [33] use GANs model to assess the data distribution for every minority faulty mode to synthetically increase its size.

The ability of deep neural networks to learn low-level and high-level features from abundant datasets has been well known and has been widely exploited in fault diagnosis [5], [6]. However, except transfer learning based methods which can address the time-changing working conditions issue and GANs methods which can address the unbalanced data issue, most of these intelligent fault diagnosis methods based on deep neural networks have not addressed one of the major challenges: limited fault samples for one or more fault types under all working conditions.

Recently, few-shot learning based deep neural networks have made great progress in addressing the data scarcity issue [34]–[37] and has become an exciting field of machine learning. Few-shot learning was first addressed in the 1980s [38]. Fei-Fei et al. [34] developed a variational Bayesian framework for one-shot image classification using the premise that previously learned classes could be leveraged to help forecast future ones when very few examples are available from a given category. Wolf et al. [35] chose to focus on a metric learning approach using a standard bag of features representation to learn a similarity kernel for image classification of insects. Wu et al. [36] address one-shot learning in the context of path planning algorithms for robotic actuation. Koch et al. [37] proposed siamese neural networks for one-shot image recognition. Vinyals et al. [39] applied matching networks for one-shot learning by employing the ideas from metric learning based on deep neural features and from recent advances that augment neural networks with external memories. Altae-Tran et al. [40] applied one-Shot learning for limited data drug discovery. Snell et al. [41] proposed prototypical networks for few-shot learning by learning a metric space in which classification can be performed by computing distances to prototype representations of each class. Qiao et al. [42] proposed few-shot image recognition by Predicting Parameters from activations. Zhang et al. [43] proposed a conceptually simple and general framework called MetaGAN for few-shot learning problems. Different from semi-supervised few-shot learning, their algorithms can deal with semi-supervision at both sample-level and task-level. However, despite the success of one-shot and few-shoting learning in other applications, to our knowledge, these methods have not been applied to solving the critical sample scarcity issue in rolling bearing fault diagnosis.

![](images/08f02040402ab4d4fab1e90a1431757ce26d02ab36754e09ef2ae58ccd249c48.jpg)  
FIGURE 1. Few-shot learning general strategy.

In this paper, we proposed a few-shot learning neural network approach for rolling bearing fault diagnosis with limited data. Our contribution in this paper includes:

(1) We proposed a few-shot learning approach for bearing fault diagnosis with limited data, which is achieved by developing a siamese neural network model based on deep convolutional neural networks with wide firstlayer kernels (WDCNN) [8].   
(2) We demonstrated for the first time that few-shot learning based diagnosis models can boost the performance of fault diagnosis by making full use of the same or different class sample pairs and recognize the test sample from the classes that have only a single or few samples. For example, in small training set with 90 training samples, our method can achieve an accuracy of $9 2 . 5 6 \%$ compared to $8 0 . 3 6 \%$ without using few-shot learning strategy.   
(3) As the number of training samples increases, the test performance does not monotonically increase when the test data set has a significant difference from training data set.

This rest of the paper is organized as follows: Section II describes the few-shot learning based fault diagnosis algorithm. Section III presents the experiments, results and discussion. Section IV concludes the paper.

![](images/861746717af57788fc55350d8da0097a810864ae999bc4722aceecffa6b75199.jpg)  
FIGURE 2. Flowchart of the few-shot learning based fault diagnosis.

# II. METHODS

# A. FEW-SHOT LEARNING GENERAL STRATEGY

The few-shot learning general strategy is shown in Figure 1. It is based on multiple applications of one-shot learning. First, it trains a model with a collection of sample pairs with the same or different categories. Input is a sample pair with the same or different classes $( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } )$ . Output is the probability $p ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } )$ that two input samples are the same. Unlike traditional classification, the performance of few-shot learning is typically measured by $N$ -shot $K$ -way testing as shown in Figure 1(c).

In one-shot $K$ -way testing, it is given a test sample $\widehat { x }$ to classify and a support set $s$ as shown in Equation 1, which contains $K$ samples and each sample has a distinct label $y$ .

$$
S = \{ ( x _ { 1 } , y _ { 1 } ) , \dots , ( x _ { K } , y _ { K } ) \}
$$

And then it classifies the test sample according to the most similar sample in the support set as shown in Equation 2.

$$
C ( \hat { x } , S ) = \underset { c } { \operatorname { a r g m a x } } ( P ( \hat { x } , x _ { c } ) ) , x _ { c } \in S
$$

In $N$ -shot $K$ -way testing, the model is given a support set consisting of $K$ different classes each having $N$ samples $( S _ { 1 } , \ldots , S _ { N } )$ . And then the model has to determine which of the support set classes the test sample should belong to as shown in Equation 3.

$$
C ( \hat { x } , ( S _ { 1 } , \ldots , S _ { N } ) ) = \underset { c } { \operatorname { a r g m a x } } ( \sum _ { n = 1 } ^ { N } P ( \hat { x } , x _ { c n } ) ) , x _ { c n } \in S _ { n }
$$

# B. FEW-SHOT LEARNING FRAMEWORK FOR BEARING FAULT DIAGNOSIS

The few-shot learning for bearing fault diagnosis is based on multiple applications of one-shot learning. As shown in Figure 2, there are three steps in few-shot learning: data preparation (top), model training (left), and model testing (right). The details of data preparation will be introduced in Section III. The input of model training is the collection of samples pair with the same or different category labels. The output of model training is a probability distance to judge if the pair are of the same or different category. The details of model testing will be explained in below subsection.

![](images/ec75a0d983a9753165df9fa04f5fdc6f479be18512a05580a3046781c0051a8d.jpg)  
FIGURE 3. Few-shot learning model based on CNNs (WDCNN).

Figure 3 shows our few-shot learning model for bearing fault diagnosis, which is a siamese neural network [37] based on deep convolutional neural networks with wide first-layer kernels (WDCNN) [8]. In this network model, two identical WDCNN networks are set up with the same network architecture and shared weights. The WDCNN network architecture as detailed in Table 1 is setup the same as [8]. It first uses wide kernels to extract features, and then uses small kernels to acquire better feature representation. This design strategy is due to the fact that designing a model with all small kernels is unrealistic and small kernels at the first layer can be easily disturbed by high frequency noise common in industrial environments.

# 1) INPUT

The input data is a sample pair of the same or different classes. We directly use the deep convolutional neural network (WDCNN) to extract features from the raw vibration signals. This is called end-to-end deep learning approach.

TABLE 1. Detail of few-shot learning model based on CNNs (WDCNN).   

<table><tr><td>No.</td><td>Layer Type</td><td>Kernel Size/Stride</td><td>Kernel Number</td><td>Output Size (Width x Depth)</td><td>Padding</td></tr><tr><td>1</td><td>Convolution1</td><td>64 x 1/16 x 1</td><td>16</td><td>128 x 16</td><td>same</td></tr><tr><td>2</td><td>Pooling1</td><td>2 x 1/2 x 1</td><td>16</td><td>64 x 16</td><td>valid</td></tr><tr><td>3</td><td>Convolution2</td><td>3 x 1/1 x1</td><td>32</td><td>64 x 32</td><td>same</td></tr><tr><td>4</td><td>Pooling2</td><td>2 x 1/2 x 1</td><td>32</td><td>32 x32</td><td>valid</td></tr><tr><td>5</td><td>Convolution3</td><td>3 x 1/1 x1</td><td>64</td><td>32 x 64</td><td>same</td></tr><tr><td>6</td><td>Pooling3</td><td>2 x 1/2 x 1</td><td>64</td><td>16 x 64</td><td>valid</td></tr><tr><td>7</td><td>Convolution4</td><td>3 x 1/1 x1</td><td>64</td><td>16 x 64</td><td>same</td></tr><tr><td>8</td><td>Pooling4</td><td>2 x 1/2 x 1</td><td>64</td><td>16 x 64</td><td>valid</td></tr><tr><td>9</td><td>Convolution5</td><td>3x 1/1 x1</td><td>64</td><td>6x 64</td><td>valid</td></tr><tr><td>10</td><td>Pooling5</td><td>2 x 1/2 x 1</td><td>64</td><td>3 x 64</td><td>valid</td></tr><tr><td>11</td><td>Fully-connected</td><td>100</td><td>1</td><td>100x1</td><td></td></tr></table>

# 2) DISTANCE METRIC

Let M indicate the minibatch size and $i ,$ , the ith minibatch. The twins sub-networks are optimised based on the distance metric between their outputs, which is calculated by Equation (4) where $f$ is the WDCNN neural network.

$$
d _ { f } ^ { 2 } ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } ) = \left\| f ( x _ { 1 } ^ { i } ) - f ( x _ { 2 } ^ { i } ) \right\|
$$

# 3) OUTPUT

The output is the ‘‘distance’’ of the feature vector outputs from the WDCNN twins in terms of whether their outputs are considered quite similar versus being quite dissimilar. It is obtained by Equation (5) which represents the probability that two input samples are the same, where sigm is the sigmoid function and $F C$ is a dense fully connected layer.

$$
P ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } ) = s i g m ( F C ( d _ { f } ^ { 2 } ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } ) ) )
$$

# 4) LOSS FUNCTION

Let $\pmb { t } _ { j } = \pmb { y } ( x _ { 1 j } ^ { i } , x _ { 2 j } ^ { i } )$ be a length- $M$ vector which contains the labels for the minibatch. We let $t _ { j } ^ { i } = 1$ whenever $x _ { 1 j } ^ { i }$ and $x _ { 2 j } ^ { i }$ are from the same fault class and $t _ { j } ^ { i } = 0$ otherwise, where $j$ is the jth sample pair from ith minibatch. The loss function is a regularized cross-entropy as:

$$
\begin{array} { r } { L ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } , t ^ { i } ) = t ^ { i } l o g ( P ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } ) ) + ( 1 - t ^ { i } ) l o g ( 1 - P ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } ) ) } \\ { + { \lambda } ^ { T } | W | ^ { 2 } \qquad ( 6 } \end{array}
$$

# 5) OPTIMIZATION

The network is optimized by Adam optimizer, which computes individual adaptive learning rates for each parameter. The parameters are updated by:

$$
\begin{array} { l } { m _ { w } ^ { ( T + 1 ) } = \beta _ { 1 } m _ { w } ^ { ( T ) } + ( 1 - \beta _ { 1 } ) \nabla _ { w } L ^ { ( T ) } } \\ { \displaystyle v _ { w } ^ { ( T + 1 ) } = \beta _ { 2 } v _ { w } ^ { ( T ) } + ( 1 - \beta _ { 2 } ) ( \nabla _ { w } L ^ { ( T ) } ) ^ { 2 } } \\ { \displaystyle \hat { m } _ { w } = \frac { m _ { w } ^ { ( T + 1 ) } } { 1 - ( \beta _ { 1 } ) ^ { T + 1 } } } \\ { \displaystyle \hat { \nu } _ { w } = \frac { \nu _ { w } ^ { ( T + 1 ) } } { 1 - ( \beta _ { 2 } ) ^ { T + 1 } } } \\ { w ^ { ( T + 1 ) } = w ^ { ( T ) } - \eta \frac { \hat { m } _ { w } } { \sqrt { \hat { \nu } _ { w } } + \epsilon } } \end{array}
$$

where $w _ { ( T ) }$ means the parameters at epoch T, $L _ { ( t ) }$ is the loss function, $\beta _ { 1 }$ and $\beta _ { 2 }$ are the forgetting factors for the first

TABLE 2. Description of rolling bearing datasets.   

<table><tr><td colspan="2">Fault Location</td><td>None</td><td></td><td>Ball</td><td></td><td>Inner Race</td><td></td><td></td><td colspan="3">Outer Race</td><td>Load</td></tr><tr><td colspan="2">Fault Diameter (inch) Fault Labels</td><td>0 1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>0.007 0.014 0.021 0.007 0.014 0.021 0.007 0.014 0.021 6</td><td>7</td><td>8</td><td>9</td><td>10</td><td></td></tr><tr><td rowspan="2">Dataset A</td><td>Train Test</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>660 25</td><td>1</td></tr><tr><td>Train</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td></td></tr><tr><td rowspan="2">Dataset B</td><td>Test</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>2</td></tr><tr><td>Train</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td>660</td><td></td></tr><tr><td rowspan="2">Dataset C</td><td>Test</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>25</td><td>3</td></tr><tr><td>Train Test</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1980 75</td><td>1.2.3</td></tr></table>

and second moments of gradients respectively, and $m$ and $\nu$ are moving averages.

# 6) TRAINING

The few-shot learning training for fault diagnosis are shown on the left in Figure 2. The input is a sample pair with the same or different clasess $( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } )$ , where $i$ indexes the ith minibatch. Output is the probability distance $p ( x _ { 1 } ^ { i } , x _ { 2 } ^ { i } )$ as detailed in Equation 5, then the loss is calculated by Equation 6 and the model is optimised by Equation 7.

# 7) $N$ -SHOT $K$ -WAY TESTING

We use multiple one-shot $K$ -way testings to simulate $N$ -shot $K$ -way Testing. As for five-shot N-way testing task, it is the same as $N$ -shot $K$ -way testing task. We repeat one-shot $K$ -way testing five times as the five-shot data support set while each time the data support set $s$ is randomly selected from the training data. After five times of one-shot N-way testing, we get five probability vector $( P _ { 1 } , P _ { 2 } , P _ { 3 } , P _ { 4 } , P _ { 5 } )$ and calculate the maximum sum of probability of the same label by Equation 3.

# III. EXPERIMENTS AND RESULTS

To verify the performance of our few-shot learning algorithm for limited data fault diagnosis, we selected 12k drive end bearing fault data in the Case Western Reserve University (CWRU) Bearing Datasets [44], [45] as the original experiments data. As shown in Table 2, there are four types of the bearing fault location: normal, ball fault, inner race fault, and outer race fault. Each fault type contains three types: 0.007 inches, 0.014 inches, and 0.021 inches respectively, so we have ten types fault labels in total. Each fault label contains three type loads of 1, 2 and 3 hp (motor speeds of 1772, 1750 and 1730 RPM respectively).

In experiments, each sample is extracted from two vibration signals as shown in Figure 2. We use half of the vibration signal to generate training samples and the rest to generate test samples. The train samples are generated by the sliding window of size 2048 points sliding with 80 points shift step. The test samples are generated by the same size sliding window sliding without overlap. Datasets A, B and C are under different work conditions with loads of 1, 2 and 3 hp respectively, and each contains 660 training samples and 25 test samples. Datasets $\mathrm { D }$ is under the three loads of work conditions and contains 1980 training samples and 75 testing samples in total. In the following experiments, comparing with the baseline WDCNN method, we will discuss the effect of the proposed few-shot learning method to address the limited data fault diagnosis challenge. For following experiments, the detail compares baseline WDCNN and few-shot (One-shot and Five-shot) methods are shown in Table 3. It should be noted that the A, B, C, and D datasets are used to generate the data set in different experiments.

TABLE 3. Details of three methods in our benchmark study.   

<table><tr><td>Method</td><td>Brief Introduction</td><td>Training Input</td><td>Training Output</td><td>Testing</td></tr><tr><td>Baseline</td><td>deep convolutional neural networks with wide first-layer kernels,detailed in Table 1</td><td>one sample</td><td>fault label</td><td>same as training</td></tr><tr><td>One-shot</td><td>a siamese neural network with two WDCNNs, detailed in Figure 3</td><td>two same or different sample</td><td>distance metric squashed into [0,1] (sameor different)</td><td>one-shot K-way (different from taining detaied in the right of Figure 2)</td></tr><tr><td>Five-shot</td><td>simulating by repeating one-shot five times</td><td>same as one-shot</td><td>same as one-shot</td><td>five-shot K-way</td></tr></table>

# A. EFFECT OF THE NUMBER OF TRAINING SAMPLES ON PERFORMANCE

In this experiment, we will evaluate the effect of proposed few-shot learning method to address the first two challenges in limited data fault diagnosis: 1) industry systems are not allowed to run into faulty states due to the consequences, especially for critical systems and failures; 2) most electromechanical failures occur slowly and follow a degradation path such that failure degradation of a system might take months or even years [7]. We conducted a series of comparison experiments by setting the test dataset in Dataset D (Table 2) as the test set and randomly selecting 60, 90, 120, 200, 300, 600, 900, 1500, 6000, 19800 samples respectively from the training samples of the whole dataset D. For every training set, the support vector machines (SVM) method uses whole training sets to fit models. We searched the proper parameters for the SVM algorithm. Other methods use $60 \%$ samples as the training set and the rest samples as the validation set. Then we evaluated the effect of the sample number on the performance of each training model. For each training set size, we repeated the sample selection process five times to generate five different training sets to deal with the bias of randomly selected small training sets. For each such random training sample set, we repeated the algorithm training and testing experiment four times to deal with the randomness of the algorithms. Together, for every series of experiments, we repeated twenty times in total.

First we compared the performances of deep learning algorithms and conventional machine learning algoithm, the SVM. As shown in Figure 4, it is clear that the accuracies of deep learning methods are much higher than those of SVM. For training sets with 60 samples, the WDCNN, One-shot, and Five-shot algorithms achieved accuracies of $7 3 . 9 7 \%$ $7 9 . 3 3 \%$ , and $8 2 . 8 0 \%$ respectively, which are all sharply higher than $1 8 . 9 3 \%$ , the accuracy of SVM. For training sets with 90 samples, the WDCNN, One-shot, and Fiveshot algorithms achieved accuracies of $7 7 . 3 9 \%$ , $8 8 . 4 1 \%$ and $9 1 . 3 7 \%$ respectively, which are all sharply higher than

![](images/e1b7a71347c856ecd8055e9862a9fab86bb0094b9fedf257dcfeaebe3e889691.jpg)  
FIGURE 4. Diagnosis results of the proposed few-shot (one-shot and five-shot) learning using different numbers of training samples, compared with WDCNN.

$2 6 . 5 6 \%$ , the accuracy of SVM. We also found that the accuracies of SVM, WDCNN and few-shot learning all increase while their standard deviations decline with increasing number of training samples. Next, we check whether few-shot learning algorithm performs better than standard WDCNN in experiments with small number of training samples (e.g. with 60, 90 and 120 samples). For all three training sample sizes, our few-shot model performs better with an average of $9 \%$ higher in accuracy than the WDCNN model. Especially when the training set size is set to 90, the few-shot model gets $13 \%$ higher in accuracy than the WDCNN model. When the number of training samples is further increased to 200, 300, and 600, results in Figure 4 shows that the performance of few-shot is slightly worse than that of WDCNN. The accuracies of both algorithms are actually very close and are both higher than $94 \%$ . When the number of training samples is even increased to 900 or more, the performances of these two algorithms become almost the same and the accuracies of both algorithms are higher than $98 \%$ . These performance comparisons show that our proposed few-shot learning algorithm enjoys the much better performance when trained with limited datasets without losing too much when there are aboundant training samples. Furthermore, it is also observed that the accuracies of five-shot learning are consistently better than the accuracies of one-shot learning, as shown in the third and fourth row in Figure 4 table.

To better understand the effect of few-shot learning in limited data diagnosis, Figure 5(a),(b) show feature visualization via t-SNE: the last hidden fully-connected layer visualization which trained by the limited data with 90 training samples. Figure 5(c),(d) show confusion matrix results for 90 training samples. From Figure 5(a),(b), it is clear that the features in the one-shot model are much more divisible than in WDCNN model, especially the 2,3,8 categories features. So in Figure 5(c),(d) we can find that the 2,3,8 categories in the oneshot model are easier to diagnose than in WDCNN model.

![](images/bb7ed07619c68730702ac9d3a48ac922d7b31049f61af058c4c5fdf32ec271ec.jpg)  
FIGURE 5. (a),(b) are feature visualization via t-SNE: the last hidden fully-connected layer trained by 90 training samples. (c),(d) are confusion matrix for 90 training samples results.

# B. PERFORMANCE UNDER NOISE ENVIRONMENT

In this experiment, we will evaluate effect of the proposed few-shot learning method to address the third challenge in limited data fault diagnosis: working conditions of mechanical systems are very complicated and change many times from time to time according to production requirement. It is unrealistic to collect and label enough training samples [8]. We discuss the performance under noise environment to simulate the change of working conditions in datasets D. Signalto-noise ratio (SNR) is defined as the ratio of signal power to the noise power, often expressed in decibels detailed as follows:

$$
\mathrm { S N R } _ { \mathrm { d B } } = 1 0 \log _ { 1 0 } ( P _ { s i g n a l } / P _ { n o i s e } )
$$

where $P _ { s i g n a l }$ and $P _ { n o i s e }$ are the power of the signal and the noise, respectively. In this case, the same as [8], the models are trained with the original data provided by CWRU, then tested with added different SNR white Gaussian test samples. The different SNR ranges from $- 4 \mathrm { d B }$ to $1 0 \mathrm { d B }$ . The smaller SNR value is, the stronger power of noise is.

Table 4 shows the results of diagnosing noise signal by the proposed few-shot (one-shot and five-shot) learning models and the compared WDCNN model. The greener the background color, the better the result is. It is clear that the accuracy increases and is greener as the noise gets weak, e.g., the average accuracy is only near $40 \%$ when the SNR is $- 4 \ \mathrm { d B }$ in 19800 training data samples, while the accuracy surges to above $9 9 \%$ when SNR is 6 dB. And the accuracy increase as the data number for training gets more significant when the noise is not very strong.

TABLE 4. Performance under noise environment.   

<table><tr><td rowspan="2">model</td><td rowspan="2">exp</td><td colspan="9">SNR (dB)</td></tr><tr><td>-4</td><td>-2</td><td>0</td><td>2</td><td>4</td><td>6</td><td>8</td><td>10</td><td>None</td></tr><tr><td rowspan="11">Five-shot</td><td>60</td><td>31.83</td><td>47.64</td><td>63.39</td><td>73.91</td><td>78.39</td><td>80.69</td><td>81.74</td><td>82.35</td><td>82.80</td></tr><tr><td>90</td><td>34.70</td><td>50.08</td><td>66.53</td><td>79.93</td><td>86.44</td><td>89.24</td><td>90.26</td><td>90.95</td><td>91.37</td></tr><tr><td>120</td><td>31.87</td><td>49.04</td><td>67.08</td><td>81.42</td><td>88.12</td><td>91.05</td><td>91.69</td><td>92.29</td><td>92.66</td></tr><tr><td>200</td><td>29.91</td><td>45.52</td><td>61.32</td><td>76.55</td><td>85.69</td><td>90.79</td><td>92.70</td><td>93.72</td><td>94.32</td></tr><tr><td>300</td><td>29.30</td><td>44.25</td><td>62.13</td><td>77.88</td><td>86.63</td><td>91.33</td><td>93.63</td><td>94.55</td><td>95.65</td></tr><tr><td>600</td><td>28.75</td><td>45.77</td><td>65.63</td><td>80.39</td><td>88.63</td><td>92.49</td><td>94.34</td><td>95.22</td><td>96.14</td></tr><tr><td>900</td><td>38.95</td><td>54.09</td><td>72.59</td><td>87.59</td><td>94.20</td><td>96.92</td><td>97.87</td><td>98.21</td><td>98.55</td></tr><tr><td>1500</td><td>35.05</td><td>49.61</td><td>66.33</td><td>82.17</td><td>92.65</td><td>96.48</td><td>98.10</td><td>98.81</td><td>99.13</td></tr><tr><td>6000</td><td>37.87</td><td>55.23</td><td>69.82</td><td>83.69</td><td>94.57</td><td>98.46</td><td>99.49</td><td>99.62</td><td>99.66</td></tr><tr><td>19800</td><td>41.25</td><td>57.54</td><td>71.38</td><td>85.95</td><td>95.21</td><td>98.93</td><td>99.57</td><td>99.67</td><td>99.77</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td rowspan="11">One-shot</td><td>60</td><td>31.36</td><td>46.61</td><td>60.70</td><td>70.52</td><td>74.24</td><td>77.33</td><td>78.02</td><td>78.29</td><td>79.33</td></tr><tr><td>90</td><td>33.65</td><td>49.35</td><td>65.26</td><td>77.63</td><td>83.71</td><td>86.18</td><td>87.85</td><td>88.29</td><td>88.41</td></tr><tr><td>120</td><td>30.82</td><td>47.80</td><td>65.65</td><td>79.51</td><td>85.63</td><td>88.52</td><td>89.08</td><td>89.42</td><td>90.15</td></tr><tr><td>200</td><td>29.83</td><td>45.01</td><td>60.84</td><td>76.11</td><td>85.22</td><td>90.21</td><td>92.51</td><td>93.47</td><td>94.00</td></tr><tr><td>300</td><td>29.23</td><td>44.14</td><td>61.84</td><td>77.61</td><td>86.48</td><td>91.05</td><td>93.41</td><td>94.25</td><td>95.45</td></tr><tr><td>600</td><td>28.72</td><td>45.45</td><td>65.30</td><td>80.10</td><td>88.38</td><td>92.40</td><td>94.30</td><td>95.04</td><td>96.00</td></tr><tr><td>900</td><td>38.45</td><td>53.69</td><td>72.48</td><td>87.39</td><td>93.87</td><td>96.22</td><td>97.48</td><td>97.77</td><td>98.07</td></tr><tr><td>1500</td><td>34.73</td><td>48.85</td><td>66.16</td><td>81.80</td><td>92.03</td><td>96.03</td><td>97.80</td><td>98.31</td><td>98.79</td></tr><tr><td>6000</td><td>37.77</td><td>54.99</td><td>69.97</td><td>83.50</td><td>94.47</td><td>98.41</td><td>99.41</td><td>99.62</td><td>99.65</td></tr><tr><td>19800</td><td>41.23</td><td>57.48</td><td>71.34</td><td>85.75</td><td>95.16</td><td>98.88</td><td>99.57</td><td>99.67</td><td>99.79</td></tr><tr><td colspan="16" rowspan="8">60 31.43</td></tr><tr><td rowspan="8">WDCNN</td><td></td><td>56.64</td><td>45.13 58.11 67.12</td><td>66.07 71.86</td><td>70.12 74.74</td><td>72.56 75.84</td><td>72.82</td><td>73.26 73.97</td></tr><tr><td>90 120</td><td>39.78 37.27</td><td>56.02 70.84</td><td>77.21</td><td>80.06</td><td>81.65</td><td>76.75</td><td>77.09 77.39</td></tr><tr><td>200</td><td>42.42</td><td>64.59</td><td>82.87</td><td></td><td>93.20</td><td>82.81 93.84</td><td>83.70 84.19 94.10</td></tr><tr><td></td><td>44.57</td><td>87.39</td><td>89.13 93.31</td><td>92.02 94.98</td><td>96.06</td><td>96.41 96.61</td><td>93.97</td></tr><tr><td>300 600</td><td>35.17</td><td>71.68 59.19</td><td>78.21 89.62</td><td>93.95</td><td>95.67</td><td>96.61 96.89</td><td>96.59</td></tr><tr><td>900</td><td>47.77</td><td>68.85</td><td>87.95 95.09</td><td>97.25</td><td>98.00</td><td>98.29 98.50 98.92</td><td>97.03 98.69</td></tr><tr><td>1500</td><td></td><td>90.49</td><td>97.35</td><td>98.63</td><td>98.79 98.78</td></tr><tr><td></td><td>37.81</td><td>63.99</td><td></td><td></td><td></td></tr><tr><td>6000</td><td>34.51</td><td>64.12</td><td>91.43</td><td>97.87</td><td>99.00</td><td>99.31</td><td>99.30 99.40</td></tr><tr><td></td><td>19800 45.06</td><td>63.63</td><td>83.30</td><td>94.97</td><td>98.91</td><td>99.55</td><td>99.61 99.65</td></tr></table>

![](images/cf5fb45a5f710c2faa93524f686f06aea014d1145406ede75dcdc55624eec791.jpg)  
FIGURE 6. Comparing results of the different number of training data under the noise environment.

As shown in Figure 6, to check the effect of the data number for training under the noise environment, we compare results with different training data number. From results, we easily found that five-shot is better than one-shot. For a small number of training data, when the features between training and test set are similar, the few-shot performance is better than the WDCNN. e.g., as shown in Figure 6(a), when the SNR equals to $- 4 \mathrm { d B }$ as the features between training and test set have a big difference, the few-shot is inferior to the WDCNN. And when the SNR equals to $0 { \mathrm { ~ d B } }$ as the features between training and test set have some difference, few-shot and WDCNN performance are same. However, when SNR equals to $1 0 { \mathrm { ~ d B } }$ as the features between training and test set are similar, the few-shot is much better than the WDCNN, higher over $10 \%$ . Besides, when there has sufficient training data, the few-shot is better than the WDCNN. e.g., as shown in

![](images/7c3aabb2c2d22cff29818e254741b17ce1e7a4cfd53c5ccc66be7e53bc837f0b.jpg)  
FIGURE 7. Comparing results of different noise environments under a series of number of training samples.

Figure 6(b), the WDCNN is better than few-shot as the training data size increases. However, as shown in Figure 6(c), when the training data size increases to a certain amount, the gap between few-shot and WDCNN is decreasing. And as shown in Figure 6(d), when there is sufficient training data, the few-shot is better than the WDCNN.

In Figure 7, we compare the test results of three models under different noise environments. In Figure 7(a),(b) with 8 dB and 4 dB SNR respectively, there is less difference between the training set and the test set. The test results become better as the number of training samples increases. However, in Figure 7(c),(d) with $0 \mathrm { \ d B }$ and $^ { - 4 }$ dB SNR respectively, there is large difference between the training set and the test set. The test performance does not monotonically increase as the number of training samples increases. Because the model trained by a small number of training samples is mainly considered to be under-fitting and the test accuracy increases as the number of training samples increases. Then when the number of training samples increases with the larger difference between training and test sets, the trained model performs well in the training set, but it may easily show overfitting on significantly different test sets which will cause test accuracy decrease.

As mentioned above, as the number of training samples increases, the test performance does not monotonically increase when the test data set has a significant difference from the training data set. Therefore, the appropriate number of training samples could get the best results on significant different test sets.

# C. PERFORMANCE UNDER NEW CATEGORIES

In this experiment, we will evaluate effect of the proposed few-shot learning method to address the fourth challenge in limited data fault diagnosis: especially in real-world applications, fault categories and working conditions are usually unbalanced. It is thus difficult to collect enough samples for every fault type under different working conditions. We mainly pay attention to unbalanced fault categories. When new categories appear, traditional deep learning methods need to retrain to deal with the new categories diagnosis. However, different from the traditional deep learning methods, the few-shot learning model can be directly used in the new category diagnosis by just giving a few new category samples. We train the WDCNN model from all categories and the few-shot model from $30 \%$ randomly new categories to all see categories in datasets D. We repeated each such experiment ten times to deal with the randomness of the algorithms.

![](images/08ddd24d4310a77768a32e943227b0080bd6b11bd9b7a79ae9196b86c015c98c.jpg)

FIGURE 8. Comparing performance under unseen categories.   
TABLE 5. Scenario setting for domain adaptation.   

<table><tr><td>Domain types</td><td>Source domain</td><td>Target domain</td></tr><tr><td>Description</td><td>labeled signals under one single load unlabeled signals under new load</td><td></td></tr><tr><td rowspan="3">Domain details</td><td>Training set A</td><td>Test set B Test set C</td></tr><tr><td>Training set B</td><td>Test set A Test set C</td></tr><tr><td>Training set C</td><td>Test set A Test set B</td></tr><tr><td>Target</td><td colspan="2">Diagnose unlabeled vibration signals in new target domain</td></tr></table>

The results are shown in Figure 8. The accuracy of the fewshot raises with the decrease of number of new categories. The accuracy of five-shot is better than the accuracy of oneshot. For the limited data with 90 training samples, the accuracy of few-shot is higher than the WDCNN model when number of new categories are equal or under $20 \%$ . Besides, for enough training samples, the accuracy of few-shot can get over $90 \%$ performance when number of new categories are equal or under $20 \%$ . Therefore, few-shot learning could enhance performance well under a few new categories. Thus, when new categories appear, the few-shot learning model could be directly used in the new category diagnosis and get better performance.

# D. PERFORMANCE UNDER NEW WORK CONDITIONS

In this experiment, we will evaluate effect of the proposed few-shot learning method to address the fourth challenge in limited data fault diagnosis. We mainly pay attention in unbalanced working condition. When new categories appear, we would like to evaluate how well the few-shot performance. We use domain adaptation to simulate new work conditions. The description of scenario setting for domain adaptation is illustrated in Table 5, which the training or test set A, B, and C same as Dataset A, B, and C in Table 2.

As shown in Figure 9, for the limited data with 90 training samples, the average accuracy of few-shot learning method in the six scenarios performs better than the WDCNN method.

![](images/0d6c6ece9e31e49bb834517bdff6e6f8c6d73340b9920ab2ed1503f68c66910f.jpg)  
FIGURE 9. The six new working condition domain shifts results on the Datasets A, B and C.

![](images/1f6658f5d921fb916790afc55ceac2fc987d49f6cd4a969194c138d12f5d0026.jpg)  
FIGURE 10. Comparing results of the different noise environment under a series of training data number.

However, with enough training samples, the average accuracy of the WDCNN method in the six scenarios is more better than the few-shot learning method. Besides, both these methods perform poorly when training with set C and testing in set A. As shown in Table 6, as set A’s speed is higher than set B, we think that set A is more complicated than set B, same as set B and set C. Therefore, when training with lower speed set C and testing in higher speed set A, there has lots features change. Thus it causes the poor performance. It can also be confirmed in Figure 10 results. As shown in Figure 10(a), when training with the complicated set A and testing in set C, the features change a little. Thus the test performance increases as the number of training samples increase. However, as shown in Figure 10(b), when training with the set C and test in the complicated set A, the features change a lot. Thus the test performance does not monotonically increase as the number of training samples increase.

The few-shot learning method could not be better when training with limited data to enough data and the WDCNN method could. However, the average accuracy of WDCNN method not better than the WDCNN trained with 200 labeled data (Figure 4). We think that it is unreasonable to use the model trained only from one load condition and directly used in a new load, and the effect is not satisfactory. Because the model is trained only for one load situation, it is difficult for the model to learn the knowledge of the changes in the category features caused by load changes. Thus that may cause poor performance under new loads. So we designed the new scenario setting for domain adaptation illustrated in Table 7, by training with the labeled signals under two load and testing in unlabeled signals under new load.

![](images/64d3c32ad4fed1a79377f1f24a3d59e10538126803275bd9831d37fa2480a4e2.jpg)  
FIGURE 11. The new three new working condition domain shifts results on the Datasets A, B and C.

As shown in Figure 11, for the limited data with 90 training samples, the average accuracy of these methods in the new scenario setting is better but not significate than in the old scenario setting. But when there are enough samples which allow to effectively learn the knowledge of the changes in the category features caused by load changes, the average accuracy of both methods perform much better than in the old scenario setting. For the few-shot method, it is higher over than $15 \%$ . For WDCNN method, it is higher over than $7 \%$ . Besides, in the new scenario setting, we find the few-shot performs better than the WDCNN.

# IV. CONCLUSION

This paper presents a few-shot learning approach for rolling bearing fault diagnosis with limited data. Our algorithm addresses one of the major challenges in limited data fault diagnosis: the difficulty of obtaining sufficient numbers of samples in data-driven fault diagnosis. Our few-shot fault diagnosis model is based on the siamese neural network for one-shot learning. It works by exploiting sample pair of the same or different categories, measuring the ‘‘distance’’ of two WDCNN twins feature vector outputs in terms of whether their outputs are considered quite similar versus dissimilar.

Our method was validated on the CWRU Datasets with extensive experiments by comparing its performance with baseline (the popular WDCNN fault diagnosis model). The experimental results showed that few-shot learning is effective for fault diagnosis with both limited data or sufficient data. By comparing testing results under different noise environments, we found that large difference between the training and test sets may cause the test performance to not monotonically increase as the number of training samples increases. When evaluated over test sets with new fault types or new working conditions, few-shot models work better than the baseline trained with all fault types. Furthermore, to facilitate open research in the field of bearing fault diagnosis, all our models in this work and datasets are open sourced and can be downloaded at the URL (https://mekhub.cn/as/fault_diagnosis_with_fewshot_learning/).

# REFERENCES

[1] Z. Gao, C. Cecati, and S. X. Ding, ‘‘A survey of fault diagnosis and fault-tolerant techniques-Part I: Fault diagnosis with model-based and signal-based approaches,’’ IEEE Trans. Ind. Electron., vol. 62, no. 6, pp. 3757–3767, Jun. 2015.   
[2] S. Nandi, H. A. Toliyat, and X. Li, ‘‘Condition monitoring and fault diagnosis of electrical motors—A review,’’ IEEE Trans. Energy Convers., vol. 20, no. 4, pp. 719–729, Dec. 2005.   
[3] J. Chen and R. J. Patton, Robust Model-Based Fault Diagnosis for Dynamic Systems, vol. 3. Boston, MA, USA: Springer, 2012.   
[4] Y. Lei, J. Lin, M. J. Zuo, and Z. He, ‘‘Condition monitoring and fault diagnosis of planetary gearboxes: A review,’’ Measurement, vol. 48, pp. 292–305, Feb. 2014.   
[5] R. Liu, B. Yang, E. Zio, and X. Chen, ‘‘Artificial intelligence for fault diagnosis of rotating machinery: A review,’’ Mech. Syst. Signal Process., vol. 108, pp. 33–47, Aug. 2018.   
[6] R. Zhao, R. Yan, Z. Chen, K. Mao, P. Wang, and R. X. Gao, ‘‘Deep learning and its applications to machine health monitoring,’’ Mech. Syst. Signal Process., vol. 115, pp. 213–237, Jan. 2019.   
[7] N. Gebraeel, A. Elwany, and J. Pan, ‘‘Residual life predictions in the absence of prior degradation knowledge,’’ IEEE Trans. Rel., vol. 58, no. 1, pp. 106–117, Mar. 2009.   
[8] W. Zhang, G. Peng, C. Li, Y. Chen, and Z. Zhang, ‘‘A new deep learning model for fault diagnosis with good anti-noise and domain adaptation ability on raw vibration signals,’’ Sensors, vol. 17, no. 2, p. 425, 2017.   
[9] Q. Hang, J. Yang, and L. Xing, ‘‘Diagnosis of rolling bearing based on classification for high dimensional unbalanced data,’’ IEEE Access, vol. 7, pp. 79159–79172, 2019.   
[10] L. Duan, M. Xie, T. Bai, and J. Wang, ‘‘A new support vector data description method for machinery fault diagnosis with unbalanced datasets,’’ Expert Syst. Appl., vol. 64, pp. 239–246, Dec. 2016.   
[11] Y. LeCun, Y. Bengio, and G. Hinton, ‘‘Deep learning,’’ Nature, vol. 521, no. 7553, p. 436, 2015.   
[12] W. Sun, S. Shaoa, R. Zhaob, R. Yana, X. Zhangc, and X. Chen, ‘‘A sparse auto-encoder-based deep neural network approach for induction motor faults classification,’’ Measurement, vol. 89, pp. 171–178, Jul. 2016.   
[13] Z. Chen and W. Li, ‘‘Multisensor feature fusion for bearing fault diagnosis using sparse autoencoder and deep belief network,’’ IEEE Trans. Instrum. Meas., vol. 66, no. 7, pp. 1693–1702, Jul. 2017.   
[14] H. Shao, H. Jiang, Y. Lin, and X. Li, ‘‘A novel method for intelligent fault diagnosis of rolling bearings using ensemble deep auto-encoders,’’ Mech. Syst. Signal Process., vol. 102, pp. 278–297, Mar. 2018.   
[15] T. Junbo, L. Weining, A. Juneng, and W. Xueqian, ‘‘Fault diagnosis method study in roller bearing based on wavelet transform and stacked autoencoder,’’ in Proc. 27th Chin. Control Decis. Conf. (CCDC), May 2015, pp. 4608–4613.   
[16] C. Li, R.-V. Sanchez, G. Zurita, M. Cerrada, D. Cabrera, and R. E. Vásquez, ‘‘Gearbox fault diagnosis based on deep random forest fusion of acoustic and vibratory signals,’’ Mech. Syst. Signal Process., vols. 76–77, pp. 283–293, Aug. 2016.   
[17] X. Wang, J. Huang, G. Ren, and D. Wang, ‘‘A hydraulic fault diagnosis method based on sliding-window spectrum feature and deep belief network,’’ J. Vibroeng., vol. 19, no. 6, pp. 4272–4284, Sep. 2017.   
[18] Z. Gao, C. Ma, D. Song, and Y. Liu, ‘‘Deep quantum inspired neural network with application to aircraft fuel system fault diagnosis,’’ Neurocomputing, vol. 238, pp. 13–23, May 2017.   
[19] S. Shao, W. Sun, P. Wang, R. X. Gao, and R. Yan, ‘‘Learning features from vibration signals for induction motor fault diagnosis,’’ in Proc. Int. Symp. Flexible Automat. (ISFA), Aug. 2016, pp. 71–76.   
[20] R. Liu, G. Meng, B. Yang, C. Sun, and X. Chen, ‘‘Dislocated time series convolutional neural architecture: An intelligent fault diagnosis approach for electric machine,’’ IEEE Trans. Ind. Informat., vol. 13, no. 3, pp. 1310–1320, Jun. 2017. diagnosis,’’ Sensors, vol. 17, no. 8, p. 1729, 2017.   
[22] W. Zhang, C. Li, G. Peng, Y. Chen, and Z. Zhang, ‘‘A deep convolutional neural network with new training methods for bearing fault diagnosis under noisy environment and different working load,’’ Mech. Syst. Signal Process., vol. 100, pp. 439–453, Feb. 2018.   
[23] C. Yuanhang, P. Gaoliang, X. Chaohao, Z. Wei, L. Chuanhao, and L. Shaohui, ‘‘ACDIN: Bridging the gap between artificial and real bearing damages for bearing fault diagnosis,’’ Neurocomputing, vol. 294, pp. 61–71, Jun. 2018.   
[24] Y. Yao, H. Wang, S. Li, Z. Liu, G. Gui, Y. Dan, and J. Hu, ‘‘End-toend convolutional neural network model for gear fault diagnosis based on sound signals,’’ Appl. Sci., vol. 8, no. 9, p. 1584, 2018.   
[25] M. Yuan, Y. Wu, and L. Lin, ‘‘Fault diagnosis and remaining useful life estimation of aero engine using LSTM neural network,’’ in Proc. IEEE Int. Conf. Aircr. Utility Syst. (AUS), Oct. 2016, pp. 135–140.   
[26] R. Zhao, R. Yan, J. Wang, and K. Mao, ‘‘Learning to monitor machine health with convolutional Bi-directional LSTM networks,’’ Sensors, vol. 17, no. 2, p. 273, 2017.   
[27] R. Zhao, D. Wang, R. Yan, K. Mao, F. Shen, and J. Wang, ‘‘Machine health monitoring using local feature-based gated recurrent unit networks,’’ IEEE Trans. Ind. Electron., vol. 65, no. 2, pp. 1539–1548, Feb. 2018.   
[28] R. Zhang, H. Tao, L. Wu, and Y. Guan, ‘‘Transfer learning with neural networks for bearing fault diagnosis in changing working conditions,’’ IEEE Access, vol. 5, pp. 14347–14357, 2017.   
[29] L. Wen, L. Gao, and X. Li, ‘‘A new deep transfer learning based on sparse auto-encoder for fault diagnosis,’’ IEEE Trans. Syst., Man, Cybern., Syst., vol. 49, no. 1, pp. 136–144, Jan. 2019.   
[30] W. Lu, B. Liang, Y. Cheng, D. Meng, J. Yang, and T. Zhang, ‘‘Deep model based domain adaptation for fault diagnosis,’’ IEEE Trans. Ind. Electron., vol. 64, no. 3, pp. 2296–2305, Mar. 2017.   
[31] A. Zhang, H. Wang, S. Li, Y. Cui, Z. Liu, G. Yang, and J. Hu, ‘‘Transfer learning with deep recurrent neural networks for remaining useful life estimation,’’ Appl. Sci., vol. 8, no. 12, p. 2416, Nov. 2018.   
[32] B. Yang, Y. Lei, F. Jia, and S. Xing, ‘‘An intelligent fault diagnosis approach based on transfer learning from laboratory bearings to locomotive bearings,’’ Mech. Syst. Signal Process., vol. 122, pp. 692–706, May 2019.   
[33] D. Cabrera, F. Sancho, J. Long, R.-V. Sánchez, S. Zhang, M. Cerrada, and C. Li, ‘‘Generative adversarial networks selection approach for extremely imbalanced fault diagnosis of reciprocating machinery,’’ IEEE Access, vol. 7, pp. 70643–70653, 2019.   
[34] L. Fei-Fei, R. Fergus, and P. Perona, ‘‘One-shot learning of object categories,’’ IEEE Trans. Pattern Anal. Mach. Intell., vol. 28, no. 4, pp. 594–611, Apr. 2006.   
[35] L. Wolf, T. Hassner, and Y. Taigman, ‘‘The one-shot similarity kernel,’’ in Proc. 12th Int. Conf. Comput. Vis., Sep./Oct. 2009, pp. 897–902.   
[36] D. Wu, F. Zhu, and L. Shao, ‘‘One shot learning gesture recognition from RGBD images,’’ in Proc. IEEE Comput. Soc. Conf. Comput. Vis. Pattern Recognit. Workshops, Jun. 2012, pp. 7–12.   
[37] G. Koch, R. Zemel, and R. Salakhutdinov, ‘‘Siamese neural networks for one-shot image recognition,’’ in Proc. ICML Deep Learn. Workshop, vol. 2, 2015, pp. 1–30.   
[38] G. Sussman and K. Yip, ‘‘Sparse representations for fast, one-shot learning,’’ in Proc. Nat. Conf. Artif. Intell., Orlando, FL, USA, 1997, pp. 1–29.   
[39] O. Vinyals, C. Blundell, T. Lillicrap, K. Kavukcuoglu, and D. Wierstra, ‘‘Matching networks for one shot learning,’’ in Proc. Adv. Neural Inf. Process. Syst. (NIPS), 2016, pp. 3630–3638.   
[40] H. Altae-Tran, B. Ramsundar, A. S. Pappu, and V. Pande, ‘‘Low data drug discovery with one-shot learning,’’ ACS Central Sci., vol. 3, no. 4, pp. 283–293, 2017.   
[41] J. Snell, K. Swersky, and R. Zemel, ‘‘Prototypical networks for few-shot learning,’’ in Proc. NIPS, 2017, pp. 4077–4087.   
[42] S. Qiao, C. Liu, W. Shen, and A. L. Yuille, ‘‘Few-shot image recognition by predicting parameters from activations,’’ in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Jun. 2018, pp. 7229–7238.   
[43] R. Zhang, T. Che, Z. Ghahramani, Y. Bengio, and Y. Song, ‘‘Metagan: An adversarial approach to few-shot learning,’’ in Advances in Neural Information Processing Systems, S. Bengio, H. Wallach, H. Larochelle, K. Grauman, N. Cesa-Bianchi, and R. Garnett, Eds. New York, NY, USA: Curran Associates, 2018, pp. 2365–2374.   
[44] X. Lou and K. A. Loparo, ‘‘Bearing fault diagnosis based on wavelet transform and fuzzy inference,’’ Mech. Syst. Signal Process., vol. 18, no. 5, pp. 1077–1095, Sep. 2004.   
[45] W. A. Smith and R. B. Randall, ‘‘Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study,’’ Mech. Syst. Signal Process., vol. 64, pp. 100–131, Dec. 2015.

![](images/dd1125da3cd4d4f62b855ff05cc5bb27209f10c45a9ce992598db27f8474e5b7.jpg)

ANSI ZHANG received the B.S. degree in mechanical engineering from Shanghai University, Shanghai, China, in 2014. From 2017 to 2018, he was a visiting Ph.D. Student with the University of South Carolina, Columbia, USA. He is currently pursuing the Ph.D. degree with the Key Laboratory of Advanced Manufacturing Technology, Ministry of Education, Guizhou University, China.

![](images/7a13a60481734f7e2d9382b0991edbe26818be476c7c3e80d2d486dd4b03f43c.jpg)

SHAOBO LI received the Ph.D. degree in computer software and theory from the Chinese Academy of Sciences, China, in 2003.

From 2007 to 2015, he was the Vice Director of the Key Laboratory of Advanced Manufacturing Technology of Ministry of Education, Guizhou University (GZU), China. He is currently a Professor with the School of Mechanical Engineering, GZU. He is also a part-time Doctoral Tutor with the Chinese Academy of Sciences. He has been

![](images/ce2afbef61936e3f8d9af5621a6996a9bf501bd5f3159042f7a951703d51262e.jpg)

WANLI YANG received the B.S. degree in mechanical engineering from Guizhou University, Guiyang, China, in 2016, where he is currently pursuing the M.S. degree with the School of Mechanical Engineering.

the Dean of the School of Mechanical Engineering, GZU, since 2015. He has published more than 200 papers in major journals and international conferences. His current research interests include big data of manufacturing and intelligent manufacturing. His research has been supported by the National Science Foundation of China and the National High-Tech R&D Program (863 Program). He received honors and awards from New Century Excellent Talents in the University of Ministry of Education of China, Excellent Expert and Innovative Talent of Guizhou Province, the Group Leader of Manufacturing Informatization, and the Alliance Vice Chairman of intelligent manufacturing industry in Guizhou Province.

His current research interests include machinery condition monitoring, intelligent fault diagnostics, and prognostics of rotating machinery.

![](images/4add17156316e211a792e8f734940801a030965141390cd458501f67e3745da4.jpg)

RONGZHI DONG received the B.S. degree in engineering mechanics from China Agricultural University, in 2017. She is currently pursuing the M.S. degree with the School of Mechanical Engineering, Guizhou University, China.

Her research interests include machine learning, deep learning, data mining, and material informatics.

![](images/d9bb1c2b0f73024fc588a63f720712e62dd4cd430c7ba3de9e5d557be70e9f77.jpg)

YUXIN CUI received the B.E. degree in bioinformatics and the M.E. degree in computer science and technology from the Harbin Institute of Technology, China, in 2010 and 2013, respectively. He is currently pursuing the Ph.D. degree in computer science with the University of South Carolina, Columbia, USA.

His research interests include machine learning and computer vision.

![](images/57bb146853fbe06828988e25bb9f0c428fea9c24a6b211b2a6113c0c66fc3ab5.jpg)

JIANJUN HU received the B.S. and M.S. degrees in mechanical engineering from the Wuhan University of Technology, China, in 1995 and 1998, respectively, and the Ph.D. degree in computer science from Michigan State University, in 2004, with a focus on machine learning and evolutionary computation.

He was a Postdoctoral Fellow in bioinformatics with Purdue University and the University of Southern California, from 2004 to 2007. He is currently an Associate Professor with the Department of Computer Science and Engineering, University of South Carolina, Columbia, SC, USA. He is also a Visiting Professor with the School of Mechanical Engineering, Guizhou University, Guiyang, China. His research interests include machine learning, deep learning, data mining, evolutionary computation, fault diagnosis, bioinformatics, and material informatics.
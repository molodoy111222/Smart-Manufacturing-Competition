# Industrial fault diagnosis based on few shot learning

Liguo Zhao   
School of Electronic and Information   
Engineer   
Harbin Institute of Technology   
Harbin, China   
techzlg@163.com   
Zhiming Yang   
School of Electronic and Information   
Engineer   
Harbin Institute of Technology   
Harbin, China   
yangzm@hit.edu.cn   
Yang Yu   
School of Electronic and Information   
Engineer   
Harbin Institute of Technology   
Harbin, China   
yuyanghit@hit.edu.cn

Abstract-In fault diagnosis, traditional machine learning methods usually require manual feature selection, which requires higher professional background and multiple attempts.Although deep learning avoids the selection of features,it needs a large amount of data.In industrial systems,it is usually difficult and expensive to obtain fault data,so itis not suitable for the fault diagnosis taskwith few data.In thispaper,we use the idea ofFew Shot Learning for fault diagnosis to avoid the difficulty of manual feature selection,and it is suitable for the fault diagnosis field with few samples.For the fault tasks to be diagnosed, this paper uses additional data to obtain prior knowledge.On the basis of the prototype network,we use one-dimensional convolutional neural network to extract the signal features of the fault signals,and complete the final classification withKNN.In order to alleviate the problem of few samples size,we also introduced the method of data enhancement to improve the fault diagnosis rate to a certain extent The experimental results show that in the case of few samples, proposed few shot learning fault diagnosis method in this paper obtains good diagnosis results.

Keywords-few-shot learning; industrial fault diagnosis; neural network;

# I. INTRODUCTION

It is well known that the industrial system is a very important material production system,which provides the material basis for the national economy.With the continuous development of technology, the complexity and cost of industrial systems are also increasing, which means that industrial systems need higher reliability and security [1]. At the same time, health management and Fault diagnosis of industrial systems to avoid hazards and losses is becoming increasingly important [1-2].

In recent years, intelligent fault diagnosis technology has made a lot of progress and applications. Intelligent fault diagnosis technology is mainly divided into traditional machine learning method and deep learning method. In traditional machine learning,principal component analysis (PCA) [3-4], independent principal component analysis (ICA) [5], K-nearest neighbor (KNN) [6], support vector machine (SVM) [4,7] and other methods have been applied and developed in the field of fault diagnosis.

The methods based on traditional machine learning usually require certain background knowledge so as to manually select features.Moreover, this method is mainly used in situations with small difference in data distribution,and cannot be applied to scenes with increasing data and high requirements on model generalization ability [2]. Therefore, deep learning with more intelligence and generalization ability is becoming more and more popular in industrial fault diagnosis.

Compared with traditional machine learning methods, deep learning has the advantage of automatic feature extraction. But a lot of data is needed to train network parameters. Infact, in industrial systems,there are often some problems such as low probability of fault occurrence and high cost of fault data acquisition, which leads to not enough fault data [2]. As a result, thefault diagnosis technology based on data-driven deep learning is limited.

In order to solve the problem of insufficient data, the concept and method ofFew-Shot Learning (FSL) are proposed [8-9].For few samples’classification tasks,additional data sets are usually required to obtain prior knowledge, thus making few shot learning easier to implement.

Finn et al proposed a task-independent parameter optimization model. Good initialization parameters can be obtained through training,and then parameters can be fine-tuned in few samples [1O]. Koch et al used the siamese network to construct a large number of sample pairs to train the network parameters to solve the problem of few samples [11]. Snell et al proposed a prototype network method to solve the problem of few samples by embedding samples into other spaces and clustering based on distance [12]. Sung et al did not use the inherent measurement method, but trained a similarity measurement network to complete the classification of samples [13].

FSL avoids manual selection and the requirement of large amounts of data. Therefore,in the industrial field,FSL has very important practical significance and application value.

Inspired by the prototype network [12], this paper proposes a FSL industrial fault diagnosis method, and experiments are carried out on Tennessee Eastman process datasets.The main contributions of this paper are as follows:

(1） Aiming at the problem of lack of data in industrial fault diagnosis, the method ofFSL is used to complete fault diagnosis;

(2） Use one-dimensional convolutional neural network to extract the characteristics of industrial process data,and combine it with KNN and data enhancement for classification in the method;

(3） Compared with the typical traditional machine learning method, this paper achieves better results.

The arrangement of the article is as follows: In part I, the FSL fault diagnosis model proposed in this paper is described in detail.In part II, few sample fault diagnosis tasks are validated using TE process datasets and compared with other methods. The conclusion of this paper is given in IV.

# II.METHODOLOGY

# A. Meta-learning

In FSL, the number of categories is usually represented by N, and the number of samples of each category is represented by K, where K is usually several to more thana dozen. This is called N-way K-shot FSL classification task. The training process of FSL mostly adopts the idea of meta-learning [9], similarly, the implementation method of this paper is also the same.

In meta-learning, data is first divided into meta-training set and meta-testing set, and the categories of meta-training set and meta-testing set do not repeat.Meta-testing set is a few samples problem in the true sense,while meta-training set is an additional data set from which prior knowledge can be obtained. In the meta-training set, categories and data were sampled and multiple tasks were divided,and the data in each task was divided into Train and Test. Similarly,Train and Test in each Task did not repeat in the meta-training and meta-testing. Fig. 1 is a description of the division of meta-learning.

![](images/be55dafa7a359ab0acc5edfdef3887d4780a53ca3b965fc92a9d8074d1804b28.jpg)  
Figure 1．Diagram of data division in meta-learning

In meta-learning, each task is treated as a classification task, and each task contains multiple categories, and the data of each category is divided into two parts: training and testing data.The training and testing set in tasks are usually called support set and query set.

In the training stage of meta-learning,a large number of tasks are divided to train the network to obtain the initialization parameters, that is, prior knowledge is obtained.When a new category is encountered in the testing phase,the appropriate network parameters can be obtained by fine-tuning the model with a small number of samples. That is, in the testing stage, the network achieved good classification ability in the case of a small number of samples.

# B. Fault diagnosis model based on prototype network

The background of the prototype network is that an embedded space can be found by default, so that the data of the same kind can be close together in this space,and the data of different categories are far away from each other [12].The model receives input from a task containing multiple categories at a time, in which the support set data of each category is mapped to the embedding space through a nonlinear neural network,and the prototype of the class is obtained in the embedding space.The similarity between the query set and the support set prototype is calculated to obtain the loss function and optimize the network parameters.A few samples'industrial fault diagnosis model based on the prototype network is shown in Fig. 2.

![](images/67b74a69ddac868dffe416db8d7098d6788b7ca2248db3773b79e9e4295dec04.jpg)  
Figure 2.Few samples fault diagnosis model

The model does not directly learn data to labels,but clustering data in embedded space based on metric learning.This contains the principle of unsupervised learning and clustering. It is precisely because the model does not directly learn data from the label that the network will not be subject to the deterministic constraint of the label, which can make the model receive more extensive data with stronger generalization ability.

# C. The specific implementation

# 1）The network structures

Most of the data in industrial systems are 1-D process data. Therefore, this paper adopts 1-D convolutional neural network for feature extraction.With the use of convolutional neural network,more local information can be extracted and more spatial information can be retained. Besides,by selecting different convolutional cores,multiple levels of information can be extracted from data. The network structure in this paper is divided into four layers,among which the first three layers are the convolution layer, which is used to extract the characteristic information of data.The last layer is the fully connected layer, which is used to merge the data under different convolution cores into 1-D characteristic data. The specific network structure of the few samples fault diagnosis model in this paper is shown in Fig. 3.

![](images/17365ad48294a4c60e82a91b6748bf067d685ab4662f00ca33df6a18d68a3a12.jpg)  
Figure 3.Network structure of few samples fault diagnosis model

Considering that the number of data features is within the acceptable range and in order to retain more information, pooling is not adopted in the first two convolutional layers in this paper, and max pooling is used in the third convolutional layer. The relu function is selected as the activation function,and the detailed parameters are shown in Table I.

TABLE I. SPECIFICNETWORKSTRUCTUREPARAMETERS  

<table><tr><td rowspan=1 colspan=1>Layer</td><td rowspan=1 colspan=1>Kernelsize</td><td rowspan=1 colspan=1>Kernelnumber</td><td rowspan=1 colspan=1>Pooling</td><td rowspan=1 colspan=1>OutputSize</td></tr><tr><td rowspan=1 colspan=1>Conv1</td><td rowspan=1 colspan=1>3x1</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>=</td><td rowspan=1 colspan=1>8×52×1</td></tr><tr><td rowspan=1 colspan=1>Conv2</td><td rowspan=1 colspan=1>3x1</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>-</td><td rowspan=1 colspan=1>8×52×1</td></tr><tr><td rowspan=1 colspan=1>Conv3</td><td rowspan=1 colspan=1>3x1</td><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>max-pooling</td><td rowspan=1 colspan=1>8×26×1</td></tr><tr><td rowspan=1 colspan=1>FullyConnected</td><td rowspan=1 colspan=1>208</td><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>-</td><td rowspan=1 colspan=1>128</td></tr></table>

# 2)Data prototyping and measurement modules

Take the training process as an example.In each Task, S is the support set, C is the total number of categories, and $_ \mathrm { N }$ is the number of samples of the support set in each class.In each task, the support set ${ \mathsf { S } } = \{ ( x _ { 1 } , y _ { 1 } ) , \dots , ( x _ { N } , y _ { N } ) \}$ ，and $y \in C$ . The nonlinear mapping of the input data by the neural network is expressed as a function $F$ ,Each sample $x _ { i }$ is mapped to $F ( x _ { i } )$ by neural network. The prototype of each class is obtained by the (1) formula, represented by $\tilde { x } _ { c }$ ,that is

$$
\begin{array} { r } { \tilde { x } _ { c } = \frac { 1 } { N } { \sum _ { i = 1 } ^ { N } } F ( x _ { ( i , c ) } ) \quad c \in \mathbb { C } } \end{array}
$$

In each task's support set, there are C categories of prototypes. The network inputs a query set query set $x _ { q _ { i } }$ , The measurement module calculates the similarity between the query set and each category prototype. The concrete implementation of the similarity measurement is euclidean distance measurement.

$$
d ( x _ { q _ { i } } , x _ { c } ) = \left\| x _ { q _ { i } } - x _ { c } \right\| _ { 2 }
$$

In the training stage, the support set samples in task pass through the neural network to calculate the mean value to replace the support set, and the query set uses euclidean distance to calculate the similarity of each class in the embedded space.

# 3） Loss function

In this paper, LogSoftMax function is used to convert the outputs of the embedded module and the measurement module into probability values.The function is as follows

$$
\begin{array} { r } { L _ { i } = l o g ( \frac { e ^ { z _ { i } } } { \sum _ { j } ^ { C } e ^ { z _ { j } } } ) } \end{array}
$$

$z _ { i }$ and $z _ { j }$ are the negative numbers of the results in (2). The advantage of calculating the probability value of LogSoftMax is that it can make the loss of samples of the same category smaller,and the loss of data of different categories larger, that is, the samples of the same category will be closer, and the samples of different categories will be farther away.

# 4） Test stage

In the test stage, the support set and query set of tests are used to fine-tune the parameters of the network first, so as to make the network achieve better effect on the few samples problem. In the later classification of unseen samples, different from prototype network which uses prototypes, this paper considers all samples and adopts KNN classification strategy, which is proved to have better performance in general.

Specifically,after fine-tuning the parameters. Input all the support set and query set data in test into the model to obtain the representation of these samples in the embedded space.Then the samples to be classified are mapped to the embedded space, and the KNN classifier is directly used to complete the classification. The specific process of the test phase is shown in Fig. 4.

![](images/2658a7bc3a4f23092ae9e2c82920d7dee4ff5911edd4cb29d6c3a05b73cd1b20.jpg)  
Figure 4．Ilustration of the test phase

# D. Data enhancement

According to the fault diagnosis model introduced in this paper, there are only a few known sample data when KNN is classified in the test phase.In order to alleviate the lack of data in this stage to some extent, this paper augment the data of feature space in the test stage. The specific implementation method is SMOTE-TomekLink,which was initially used to solve the problem of unbalanced samples in classification [14]. The algorithm is a combination of over-sampling and under-sampling. First, over-sampling is carried out between the data. and then the under-sampling method is used to remove some samples that do not meet the conditions. The process is divided into two stages:

Smote sampling algorithm

Stepl: For a sample $x _ { i }$ in a few classes $C _ { s }$ ，calculate the euclidean distance from the sample to the other samples in $C _ { s }$ ， and select the $\mathrm { k }$ samples closest to the sample $x _ { i }$ ；

Step2:A sample of $m$ is randomly selected from $k$ samples in Stepl, with constraints on $m < k$ ；

Step3: For the sample $X = \{ x _ { 1 } ^ { \prime } , \ldots , x _ { m } ^ { \prime } \}$ selected in Step2, new sample is generated according to the (4) formula, and the method of generation is as follows:

$$
x _ { n e w } = x _ { i } + \alpha \cdot ( x ^ { \prime } { } _ { k } - x _ { i } ) , x ^ { \prime } { } _ { k } \in X
$$

Tomek Link sampling algorithm

Stepl: Selected sample pairs $( x _ { i } , x _ { j } )$ where $x _ { j }$ belongs to the newly generated sample,calculate the distance between the sample pairs $d ( x _ { i } , x _ { j } )$ ；

Step2:For other samples $x _ { k }$ ，if $d ( x _ { i } , x _ { j } ) < d ( x _ { i } , x _ { k } )$ is always true, then sample $x _ { j }$ does not meet the conditions and should be deleted.

According to the appeal algorithm, SMOTE-TomekLink's main mathematical background is the idea of interpolation. However,in the industrial system,the data itself is mostly continuous process data. Therefore, this paper considers using this method to increase the data, so as to alleviate the problem of lack of data.Experimental results show that this method is effective for few shot learning.

# E. Data noise reduction

Due to the complexity of the actual industrial environment, the collected signals often contain large noise, so that the original characteristic information of the data is affected by the noise. Consider that the approach presented in this article is based on measurement. The noise not only affects feature extraction, but also affects measurement results to some extent.Therefore, this paper preprocesses the data to reduce noise.

In this paper, gaussian filter is used to denoise the data. Gaussian filter is a linear filter,and different weight values can be specified in the filter window. This ensures that the original features and information of the data can be retained while filtering out noise.

# III.EXPERIMENTS

In order to verify the effectiveness of the FSL fault diagnosis proposed in this paper,we conducted experiments on an authoritative Tennessee Eastman (TE） process dataset in the chemical industry [15].

# A. Data description

The TE process is an industrial process simulation platform developed on the basis of real chemical system. The data set is widely used in the research of fault diagnosis of chemical industrial process.Fig.5 is the process flow chart of TE process, which is mainly composed of reactor,condenser, compressor, gas-liquid separator and stripper.

![](images/9d24fe1e9c5e8f9e604eabea4d46d5133609dcaee914a7333536c2202e34c669.jpg)  
Figure 5．TE Process

The data of TE process includes 21 faults,and the variables of each fault are composed of 11 control variables and 41 process variables.During the TE process, the training data of each type of fault was sampled once every 3 minutes,and a total of 480 samples were collected for 24 hours. The fault types and descriptions of TE process are shown in Table II.

TABLE II. TEPROCESSFAULTTYPESANDDESCRIPTIONS   

<table><tr><td rowspan=1 colspan=1>No</td><td rowspan=1 colspan=1>Details</td><td rowspan=1 colspan=1>Type</td></tr><tr><td rowspan=1 colspan=1>1</td><td rowspan=1 colspan=1>A/C feed ratio,B composition constant</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>2</td><td rowspan=1 colspan=1>B composition.A/C ratio constant</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>3</td><td rowspan=1 colspan=1>D feed temperature</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>4</td><td rowspan=1 colspan=1>Reactor cooling water inlet temperature</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>5</td><td rowspan=1 colspan=1>Condenser cooling water inlet temperature</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>6</td><td rowspan=1 colspan=1>A feed loss</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>7</td><td rowspan=1 colspan=1>C header pressure loss</td><td rowspan=1 colspan=1>Step</td></tr><tr><td rowspan=1 colspan=1>8</td><td rowspan=1 colspan=1>A,B, C feed composition</td><td rowspan=1 colspan=1>Random</td></tr><tr><td rowspan=1 colspan=1>9</td><td rowspan=1 colspan=1>D feed temperature</td><td rowspan=1 colspan=1>Random</td></tr><tr><td rowspan=1 colspan=1>10</td><td rowspan=1 colspan=1>C feed temperature</td><td rowspan=1 colspan=1>Random</td></tr><tr><td rowspan=1 colspan=1>11</td><td rowspan=1 colspan=1>Reactor cooling water inlet temperature</td><td rowspan=1 colspan=1>Random</td></tr><tr><td rowspan=1 colspan=1>12</td><td rowspan=1 colspan=1>Condenser cooling water inlet temperature</td><td rowspan=1 colspan=1>Random</td></tr><tr><td rowspan=1 colspan=1>13</td><td rowspan=1 colspan=1>Reaction kinetics</td><td rowspan=1 colspan=1>Slow Drift</td></tr><tr><td rowspan=1 colspan=1>14</td><td rowspan=1 colspan=1>Reactor cooling water valve</td><td rowspan=1 colspan=1>Sticking</td></tr><tr><td rowspan=1 colspan=1>15</td><td rowspan=1 colspan=1>Condenser cooling water valve</td><td rowspan=1 colspan=1>Sticking</td></tr><tr><td rowspan=1 colspan=1>16-20</td><td rowspan=1 colspan=1>Unknown</td><td rowspan=1 colspan=1>Unknown</td></tr><tr><td rowspan=1 colspan=1>21</td><td rowspan=1 colspan=1>Stream 4 valve</td><td rowspan=1 colspan=1>Fixed Position</td></tr></table>

According to the fault diagnosis model introduced above, we divided the meta-training set and meta-testing set from 21 kinds of faults. The meta-training set was used to train the model and FSL fault diagnosis was carried out on the meta-testing set. Among the 21 kinds of faults, the influences of faults 3,9, and 15 on variables are weak and difficult to be detected. Therefore, in this paper,faults 3,9 and 15 are divided into the meta-training set, which is inspired by the human learning process,which can increase the difficulty of training set classification and improve the learning ability of the model.

In this paper,16 kinds of faults are selected from 21 kinds of faults for training,and the remaining 5 kinds are tested.In order to comprehensively consider each type of fault, this paper designed several groups of few sample fault diagnosis experiments, whose detailed grouping is shown in Table III.

TABLE III. THEEXPERIMENTAL GROUP   

<table><tr><td rowspan=1 colspan=1>Group</td><td rowspan=1 colspan=1>Training Faults</td><td rowspan=1 colspan=1>Testing Faults</td></tr><tr><td rowspan=1 colspan=1>A</td><td rowspan=1 colspan=1>3,7-21</td><td rowspan=1 colspan=1>1,2,4,5,6</td></tr><tr><td rowspan=1 colspan=1>B</td><td rowspan=1 colspan=1>1-5,9,12-21</td><td rowspan=1 colspan=1>6,7,8,10,11</td></tr><tr><td rowspan=1 colspan=1>C</td><td rowspan=1 colspan=1>1-11,15,18-21</td><td rowspan=1 colspan=1>12,13,14,16,17</td></tr><tr><td rowspan=1 colspan=1>D</td><td rowspan=1 colspan=1>1-16</td><td rowspan=1 colspan=1>17-21</td></tr><tr><td rowspan=1 colspan=1>E</td><td rowspan=1 colspan=1>1,3-5,7-10,12-15,17-19,21</td><td rowspan=1 colspan=1>2,6,11,16,20</td></tr></table>

As shown in Table III, except for faults 3, 9 and 15, this paper takes into account each kind of fault, and selects 4 groups of faults sequentially and 1 group of faults randomly to avoid randomness of experimental results.

# B. Few samples fault diagnosis results

In order to reflect the effectiveness and advantages of the method proposed in this paper, the experiment in this paper is compared with KNN, SVM and the prototype network. In the final fault diagnosis,5,10 and 15 samples were randomly selected as visible samples for the experiment,and each group of experiments was averaged after 5 times. Comparison of experimental results of A-E group under the four methods is shown in Fig. 6-8. Both KNN and SVM are implemented using sciki learn [16],only the "n_neighbors" in KNN is set to 3,and the others are default parameters.

![](images/b55ea7cfa27049db37ed3ddc6359a90aad588db3b4e7c918937c5a4aeebc20c0.jpg)  
Figure 6.The number of samples is 5

![](images/d63ea26994cae6084620131374af19689b59a3c94ec717522bccc6d8be1ac265.jpg)  
Figure 7.The number of samples is 10

![](images/d53c59a658936d18c4e79b5f428cf95e1c5838cead9ca711d8ca5476c89130f3.jpg)  
Figure 8. The number of samples is15

Average and compare the fault diagnosis results of A-E group under each method, and the results are shown in Table IV.

TABLEIV. COMPARISON OFAVERAGE FAULTDIAGNOSISRESULTS UNDERDIFFERENTSAMPLES   

<table><tr><td rowspan=1 colspan=1>Group</td><td rowspan=1 colspan=1>5-shot</td><td rowspan=1 colspan=1>10-shot</td><td rowspan=1 colspan=1>15-shot</td><td rowspan=1 colspan=1>Mean</td></tr><tr><td rowspan=1 colspan=1>kNN</td><td rowspan=1 colspan=1>62.06</td><td rowspan=1 colspan=1>69.72</td><td rowspan=1 colspan=1>74.1</td><td rowspan=1 colspan=1>68.63</td></tr><tr><td rowspan=1 colspan=1>SVM</td><td rowspan=1 colspan=1>59.13</td><td rowspan=1 colspan=1>62.19</td><td rowspan=1 colspan=1>65.99</td><td rowspan=1 colspan=1>62.44</td></tr><tr><td rowspan=1 colspan=1>UsingPrototype</td><td rowspan=1 colspan=1>71.68</td><td rowspan=1 colspan=1>78.31</td><td rowspan=1 colspan=1>81.78</td><td rowspan=1 colspan=1>77.26</td></tr><tr><td rowspan=1 colspan=1>Ours</td><td rowspan=1 colspan=1>73.9</td><td rowspan=1 colspan=1>81.41</td><td rowspan=1 colspan=1>84.7</td><td rowspan=1 colspan=1>80</td></tr></table>

According to the experimental results, compared with the traditional machine learning methods KNN and SVM, in the case of 5,1O and 15 samples, the average fault diagnosis results of the proposed method are respectively $1 1 . 8 4 \%$ $1 1 . 6 9 \%$ and $1 0 . 6 \%$ higher than their best results,which has a great advantage.This verifies the effectiveness of the FSL diagnosis method in this paper. Compared with the classification method using Prototype, the results of this paper also achieve better results, which verifies the effectiveness of our improvement on the basis of Prototype network.

In the experiment of A-E group, the fault diagnosis results of few samples are different, but the methods in this paper all get the best results.Due to the difficulty of classification in the A-E group,the results are different.

With the increase of sample data, the fault diagnosis results of several methods are better,and correspondingly, our method still achives the best results.

# C. Comparison of data enhancement effects

In Section-II, we introduce the method of data enhancement. In order to verify the effectiveness of introducing the data enhancement method, a comparative experiment was conducted on the few samples fault diagnosis model before and after data enhancement.At the same time, the results of KNN and SVM after data enhancement were compared. For small sample data, 5,10 and 15 cases were used respectively. Wherein, Ours-No means that the data enhancement method in Section-II is not used in this paper. Specific experimental results are shown in Table V.

TABLEV. COMPARISON OFRESULTS BEFORE AND AFTER SAMPLE ENHANCEMENT   

<table><tr><td rowspan=1 colspan=1>Group</td><td rowspan=1 colspan=1>5-shot</td><td rowspan=1 colspan=1>10-shot</td><td rowspan=1 colspan=1>15-shot</td><td rowspan=1 colspan=1>Mean</td></tr><tr><td rowspan=1 colspan=1>kNN-Smote</td><td rowspan=1 colspan=1>66.35</td><td rowspan=1 colspan=1>74.08</td><td rowspan=1 colspan=1>77.53</td><td rowspan=1 colspan=1>72.65</td></tr><tr><td rowspan=1 colspan=1>SVM-Smote</td><td rowspan=1 colspan=1>62.60</td><td rowspan=1 colspan=1>69.63</td><td rowspan=1 colspan=1>72.35</td><td rowspan=1 colspan=1>68.19</td></tr><tr><td rowspan=1 colspan=1>Ours-No</td><td rowspan=1 colspan=1>72.27</td><td rowspan=1 colspan=1>79.73</td><td rowspan=1 colspan=1>83.18</td><td rowspan=1 colspan=1>78.39</td></tr><tr><td rowspan=1 colspan=1>Ours</td><td rowspan=1 colspan=1>73.9</td><td rowspan=1 colspan=1>81.41</td><td rowspan=1 colspan=1>84.7</td><td rowspan=1 colspan=1>80</td></tr></table>

According to the experimental results in the table above, the fault diagnosis accuracy of the proposed method has been improved after the introduction of the data enhancement method under different sample numbers and different groupings.This verifies the validity of the data enhancement method adopted in this paper.At the same time, compared with Table IV,the diagnostic effect of KNN and SVM is also improved after using the introduction of data enhancement, which further illustrates the adaptability and advantages of the data enhancement method proposed by us.

# IV．CONCLUSIONS

In this paper, to solve the problem of lack of fault samples in industrial system,a method of few shot learning based on prototype network is proposed,and the model is extended and adjusted on the basis of prototype network, so that the model is more suitable for industrial fault diagnosis.

Compared with the typical machine learning method and the original prototype network experiment, the advantages of this model in few samples industrial fault diagnosis task are verified. The effectiveness of the data enhancement method used in the model in industrial process is verified by the experimental comparison before and after data enhancement.

To sum up, the FSL fault diagnosis method proposed in this paper has certain advantages for industrial fault diagnosis problems in the absence of data.

# ACKNOWLEDGMENT

I would like to thank the organizers of this reference and the experts who reviewed the paper.

# REFERENCES

[1]Z.Gao,C.Cecati,and S.X.Ding,"A Survey ofFault Diagnosis and Fault-Tolerant Techniques-Part I: Fault Diagnosis With Model-Based and Signal-Based Approaches," IEEE Transactions on Industrial Electronics, vol. 62,no.6,pp.3757-3767,June 2015.   
[2] Y.Lei,B. Yang,X. Jiang,F.Jia,N.Li,et al. "Applications of machine learning to machine fault diagnosis:A review and roadmap,"Mechanical Systems and Signal Processing,vol.138,pp.106587,April 2020.   
[3] Q.Jiang,X. Yan and J.Li, "PCA-ICA integrated with Bayesian method for non-Gaussian fault diagnosis," Industrial and Engineering Chemistry Research,vol.55,no.17,pp.4979-4986,April 2016.   
[4] C.Jing and J.Hou,"SVMand PCA based fault classification approaches for complicated industrial process," Neurocomputing,vol.167,pp. 636- 642,November 2015.   
[5] Y.Zhang,N.Yang,and S.Li, "Fault Isolation of Nonlinear Processes Based on Fault Directions and Features,"IEEE Transactions on Control Systems Technology,vol.22,no.4, pp.1567-1572,July 2014.   
[6] J. Xiong,Q. Zhang, G. Sun, X. Zhu,M. Liu,et al. "An Information Fusion Fault Diagnosis Method Based on Dimensionless Indicators With Static Discounting Factorand KNN,"IEEESensors Joural,vol.16, no.7,pp 2060-2069,April,2016.   
[7] X.Yan and M.Jia,"A novel optimized SVMclassification algorithm with multi-domain feature and itsapplication tofault diagnosisof roling bearing," Neurocomputing,vol 313,pp.47-64,November 2018.   
[8] Li Fei-Fei,R.Fergus,and P.Perona,"One-shot learning of object categories," IEEE Transactions on Pattern Analysis and Machine Intelligence,vol.28,no.4,pp.594-611,April 2006.   
[9] N.Jankowski，W.Duch，and K.Grabczewski，"Meta-learningin computational intelligence," Springer,vol. 358,June 2011.   
[10] C.Finn,P.Abbeel,and S.Levine,"Model-agnostic meta-learning for fast adaptation of deep networks," In International Conference on Machine Learning, pp.1126-1135,2017.   
[11] G.Koch,R. Zemel,and R. Salakhutdinov,"Siamese neural networks for one-shot image recognitionk," ICML deep learning workshop,vol.2, July 2015.   
[12] J. Snel, K.Swersky,and R. Zemel, "Prototypical networks for few-shot learning," Advances in Neural Information Processing Systems, pp.4080- 4090, December,2017.   
[13] F. Sung,Y.Yang,L. Zhang, T. Xiang,P. Torr,el al. "Learning to Compare:Relation Network for Few-Shot Learning," In Proceedings of the IEEE conference on computer vision and pattern recognition, pp. 1199-1208.2018.   
[14] L.Ai-jun and Z. Peng,"Research on Unbalanced Data Processing Algorithm Base Tomek links-Smote,"In Proceedings of the 2020 3rd International Conference on Artificial Intelligenceand Pattern Recognition,pp.13-17,2020.   
[15]J.J. Downs and E.F.Vogel,"A plant-wide industrial process control problem," Computers and chemical engineering,vol.17,pp.245-255, March,1993.   
[16]F. Pedregosa,G. Varoquaux,A. Gramfort, V. Michel, B. Thirion, et al. "Scikit-learn: Machine learning in Python," The Journal of machine Learning research, vol.12,no.10,pp. 2825-2830,November, 2011.
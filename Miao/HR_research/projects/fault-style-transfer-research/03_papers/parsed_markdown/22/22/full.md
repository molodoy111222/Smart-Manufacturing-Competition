# Domain Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Rotary Machinery

Zhuyun Chen , Guolin ${ \mathrm { H e } } ^ { \mathbf { \mathbb { \left( \ D \right) } } }$ , Jipu $\operatorname { L i } ^ { \oplus }$ , Yixiao Liao , Konstantinos Gryllias , Member, IEEE, and Weihua $\operatorname { L i } ^ { \mathbb { P } }$ , Senior Member, IEEE

Abstract— Recently, deep learning-based intelligent fault diagnosis techniques have obtained good classification performance with amount of supervised training data. However, domain shift problem between the training and testing data usually occurs due to variation in operating conditions and interferences of environment noise. Transfer learning provides a promising tool for handling the cross-domain diagnosis problems by leveraging knowledge from the source domain to help learning in the target domain. Most existing studies attempt to learn both domain features in a common feature space to reduce the domain shift, which are not optimal on specific discriminative tasks and can be limited to small shifts. This article proposes a novel domain adversarial transfer network (DATN), exploiting task-specific feature learning networks and domain adversarial training techniques for handling large distribution discrepancy across domains. First, two asymmetric encoder networks integrating deep convolutional neural networks are designed for learning hierarchical representations from the source domain and target domain. Then, the network weights learned in source tasks are transferred to improve training on target tasks. Finally, domain adversarial training with inverted label loss is introduced to minimize the difference between source and target distributions. To validate the effectiveness and superiority of the proposed method in the presence of large domain shifts, two fault data sets from different test rigs are investigated, and different fault severities, compound faults, and data contaminated by noise are considered. The experimental results demonstrate that the proposed method achieves the average accuracy of $9 6 . 4 5 \%$ on the bearing data set and $9 8 . 9 2 \%$ on the gearbox data set, which outperforms other algorithms.

Index Terms— Convolutional neural network (CNN), deep learning (DL), domain adaptation (DA), fault diagnosis, transfer learning (TL).

Manuscript received December 31, 2019; revised April 29, 2020; accepted May 4, 2020. Date of publication May 25, 2020; date of current version October 9, 2020. This work was supported in part by the National Key Research and Development Program of China under Grant 2018YFB1702400 and in part by the National Natural Science Foundation of China under Grant 51875208, Grant 51705156, and Grant 51475170. The Associate Editor coordinating the review process was Eduardo Cabal-Yepez. (Corresponding author: Weihua Li.)

Zhuyun Chen, Guolin He, Jipu Li, Yixiao Liao, and Weihua Li are with the School of Mechanical and Automotive Engineering, South China University of Technology, Guangzhou 510640, China (e-mail: mezychen@gmail.com; hegl@scut.edu.cn; whlee@scut.edu.cn).

Konstantinos Gryllias is with the Department of Mechanical Engineering, KU Leuven, 3000 Leuven, Belgium (e-mail: konstantinos.gryllias $@$ kuleuven.be).

Color versions of one or more of the figures in this article are available online at http://ieeexplore.ieee.org.

# I. INTRODUCTION

WITH the development of modern machines toward highspeed, high precision, and automation, machine health monitoring and fault diagnosis are crucial for guaranteeing the reliability and safe running of industrial equipment [1], [2]. Gears and rolling element bearings, as the key mechanical components of most rotating devices, often suffer from failures due to the harsh working environment and long running time; such failures will lead to the breakdown of machines or to large economic losses. Various signal processing techniques and data-driven methods have been developed for enhancing the security and reliability of industrial equipment [3]–[5]. Recently, with the emergence of massive data from rotary systems, data-driven techniques based on deep learning (DL) have attracted attention in the field of condition monitoring and fault diagnosis, due to their potential advantages in processing mechanical data and in fault recognition [6], [7].

DL, as a branch of artificial intelligences (AIs), has become a hot research topic in the field of computer vision and natural language in the past few years [8]. It is realized by stacking multilayer nonlinear processing units for learning an abstract representation of data in hierarchical architectures. Compared to traditional shallow network architectures such as support vector machines (SVMs), artificial neural networks (ANNs), and hidden Markov models (HMMs) [9]–[12], DL provides an end-to-end solution scheme, where the feature extraction and fault classification can be jointly optimized without requiring extra feature engineering. In addition, with the increase in efficient computing power, advanced DL techniques, and massive maintenance data, DL bridges the connection of mechanical big data and intelligent processing and drives the development of intelligent machine health monitoring [7]. Many successful applications of DL for intelligent fault diagnosis have been reported, in which various algorithms are utilized, such as stacked autoencoders (SAEs) [13]–[15], deep belief networks (DBNs) [16], [17], recurrent neural networks (RNNs) [18], convolutional neural networks (CNNs) [19]–[22], and long short-term memory (LSTM) [23]. For example, Jia et al. [15] presented a deep neural network (DNN) that is based on an SAE for identifying faults in induction motor and planetary gearboxes. Chen and Li [16] leveraged an SAE to fuse multisensory information and utilized a DBN for fault diagnosis of rolling element bearings. Ince et al. [24] proposed a 1-D

CNN for real-time motor condition monitoring. Ma et al. [25] proposed a deep coupling autoencoder (DCAE) that fused vibration and acoustic data to improve the diagnosis performance of plenary gearbox faults.

In these studies, although the deep models exhibit strong feature learning ability, a basic assumption is typically imposed that the training data and the test data are drawn from the same feature distribution. Thus, the generalization performance will significantly decrease as the data discrepancy between the training samples and the testing samples increases [26], [27].

Domain adaptation (DA), as a branch of transfer learning (TL), provides a new learning strategy for establishing knowledge transfer from the labeled source domain to the unlabeled target domain [28]. In DA, the data distribution between the labeled source domain under one condition and the unlabeled target domain under another condition presents a domain shift, and the objective of DA is to reduce the feature distribution discrepancy across domains. In the field of intelligent fault diagnosis, several DA methods have been developed for solving cross-domain diagnosis tasks [29], [30]. Lu et al. [31] developed a DNN for DA in fault diagnosis, where DNN and maximum mean discrepancy (MMD) are incorporated together to learn from the frequency spectrum inputs. Wen et al. [32] presented a deep TL approach with autocorrelation power spectrum for improving motor fault diagnosis. Li et al. [33] designed a two-stage DL framework that combines generative model and MMD to improve the cross-domain fault diagnosis. Furthermore, Guo et al. [34] proposed a deep convolutional TL network for identifying the fault across three different bearing data sets. A more sophisticated strategy is to use the generative adversarial networks (GANs) to minimize the domain discrepancy [35], [36]. Zhang et al. [37] developed a deep transfer model based on Wasserstein distance guided multiadversarial networks for bearing fault diagnosis. Han et al. [38] developed a deep adversarial CNN (DACNN) for improving the generalization performance of gearbox and motor fault diagnosis.

Those DA methods achieve satisfactory diagnosis in different transfer tasks. However, they usually depend on generator networks to find a common feature space to learn both domain invariant features to reduce the domain shift. This can work well in the case of small shift domains but is not optimal on specific discriminative tasks. When the data distributions in cross-domain diagnosis tasks present large domain shift, induced by fault severities and noise interference, existing methods will deteriorate the classification performance. In order to overcome the problems, a novel domain adversarial transfer network (DATN) approach is proposed for improving DA fault diagnosis performance of rotary machinery. The proposed DATN first builds asymmetric mappings with two deep encoder networks to adaptively extract features from raw data of the source and target domains. Furthermore, the corresponding weight transfer and domain adversarial training techniques with inverted label loss are introduced to guide feature learning by minimizing the distribution discrepancy between the source domain and target domain.

Compared to the other DA methods sharing the same deep networks to learn invariant features from the source domain and target domain, the proposed method introduces two independent encoder network architectures. One network operates on the source domain and the other on the target one. This makes it flexible to adapt the large domain shift problems by learning independently features adapted to each domain. In addition, from the prospect of data secure, sensitive source-domain data can be first trained in one encoder network in a black box manner and the learned feature representations, as the encrypted information, can be adopted to adjust target-domain encoder network, which can effectively disjoint raw sensitive data and provide a strong privacy guarantee for the training in knowledge transfer. Finally, the proposed method can easily be extended to other diagnosis problems, such as the source-domain data and target-domain data having different input dimensions, and the multisource/multitarget-domain transfer tasks by adding extra loss terms in the object function to implement adversarial training.

The contributions of this article are summarized as follows.

1) A novel DATN fault diagnosis framework, exploiting task-specific feature learning networks and domain adversarial training techniques, is proposed. The proposed method adopts an asymmetric mapping to model the distributions between the source domain and target domain, which can utilize both the labeled source-domain and unlabeled target-domain samples to adaptively learn DA discriminative representations and reduce the distribution discrepancy across domains.

2) Considering data distributions with large domain shifts, the proposed method first learns discriminative features in the source domain and then separately discriminative representations in the target domain. Accordingly, the weight transfer strategy is developed to enable useful knowledge transfer from the source-domain data and the domain adversarial training with inverted label loss is further adopted to improve the target model classification performance.

3) Experiments are carried out on two fault data sets and the results demonstrate that the proposed method can achieve the average accuracy of $9 6 . 4 5 \%$ on the bearing data set and $9 8 . 9 2 \%$ on the gearbox data set. In addition, under the noisy data $S _ { \mathrm { { N R } } } = 8$ dB), the proposed DATN can still obtain the average accuracy of $9 4 . 2 8 \%$ on the bearing data set and $9 2 . 7 9 \%$ on the gearbox data set, which is superior to other state-of-the-art methods.

The remainder of this article is organized as follows: In Section II, the theoretical background of GANs is presented. In Section III, the proposed DATN diagnosis framework is comprehensively introduced. The descriptions of the experimental evaluation are presented and analyzed in Section IV. Finally, the conclusion of this article is drawn in Section V.

# II. BASIC THEORY OF GANS

GANs, proposed by Goodfellow et al. [35], are trained via a minmax game between two networks. A GAN is composed of two models, namely, a generator $G$ and a discriminator $D$ , as illustrated in Fig. 1. The generator $G$ learns to create the fake samples of data such as images, signals, and audio that look real and tries to fool the discriminator $D$ . The $D$ , whose output is a binary classifier, attempts to determine whether the input data are coming from the real data or not. Both $G$ and $D$ can be multilayer neural networks, which are in competition with each other. At that point, the discriminator $D$ adapts to update the parameters to distinguish fake data and in turn, to improve the generator $G$ . The goal of a GAN is to learn the two networks to minimize the difference between the generated data distribution and the true distribution. This framework is able to generate synthetic images with impressive accuracy even learning from the noise vector input [39].

![](images/784dd0607fd9357585faae5d19c7a77ace3d7e1d1e5de3559e42ce8cf4ac8e60.jpg)  
Fig. 1. Basic architecture of GAN.

For the generator $G$ , $\mathbf { z }$ is the latent variable, which is usually drawn from a fixed distribution $p _ { z } ( \mathbf { z } )$ (e.g., a standard Gaussian distribution) $\mathbf { z }$ . Then, the feature mapping $\hat { \bf x }$ for the input can be represented by a transfer function $\widehat { \mathbf { x } } { } = G ( \mathbf { z } ; \pmb { \theta } _ { G } )$ , where $\pmb { \theta } _ { G }$ denotes the neural network parameters of the $G$ . In addition, $p _ { G }$ is implicitly defined as the probability distribution of the output $G ( \mathbf { z } )$ . For the discriminator $D$ , the feature output, which is a single scalar, can be defined by $D ( \mathbf { x } ; \pmb { \theta } _ { D } )$ , where $\pmb { \theta } _ { D }$ corresponds to the parameters of $D ( \mathbf { x } )$ and represents the probability that $x$ come from the real data rather than from the $p _ { G }$ . In order to learn the probability distribution $p _ { G }$ over $x$ , both the $G$ and the $D$ are trained simultaneously to update parameters via an adversarial process.

The GAN is formulated by following a two-player minimax game with value function $V ( G , D )$ , which can be expressed mathematically as follows:

$$
\begin{array} { r l } & { V ( G , D ) = E _ { \mathbf { x } \sim p _ { \mathrm { d a t a } } ( \mathbf { x } ) } [ \log ( D ( \mathbf { x } ) ) ] } \\ & { \qquad + E _ { \mathbf { z } \sim p _ { \mathbf { z } } ( \mathbf { z } ) } [ \log ( 1 - D ( G ( \mathbf { z } ) ) ) ] } \end{array}
$$

The training process can be summarized in two stages. First, for the minibatch of $m$ noise samples $\{ \mathbf { z } ( 1 ) , ~ . . . , \mathbf { z } ( m ) \}$ and real samples $\{ \mathbf { x } ( 1 ) , . . . , \mathbf { x } ( m ) \}$ , the parameters for the $D$ are adjusted by minimizing $\log ( 1 - D ( G ( \mathbf { z } ) ) )$ via the stochastic

gradient ascent:

$$
\nabla _ { \pmb { \theta } _ { D } } \frac { 1 } { m } \sum _ { i = 1 } ^ { m } \log D ( \mathbf { x } ^ { ( i ) } ) + \log ( 1 - D ( G ( \mathbf { z } ^ { ( i ) } ) ) ) .
$$

Then, the parameters of $G$ can be further updated by minimizing $\log D ( \mathbf { x } )$ :

$$
\nabla _ { \pmb { \theta } _ { G } } \frac { 1 } { m } \sum _ { i = 1 } ^ { m } \log ( 1 - D ( G ( \mathbf { z } ^ { ( i ) } ) ) ) .
$$

After several steps of training, $G$ and $D$ will gradually reach a balance point, at which $p _ { G } = p _ { D }$ , and the $D$ is unable to differentiate between the two distributions. An improved work for GAN, namely, deep convolutional GAN, was introduced by Radford et al. [39], in which CNN and batch normalization (BN) techniques are introduced to improve the feature learning capability and the stability during the training stage so as to synthesize realistic images.

# III. PROPOSED FAULT DIAGNOSIS SCHEME

In this part, the proposed fault diagnosis framework is presented. In the proposed DATN, it is assumed that the source-labeled domain data $\left\{ \mathbf { X } _ { \mathrm { S } } , \mathbf { y } _ { \mathrm { s } } \right\}$ with $K$ health conditions and the unlabeled target data $\left\{ \mathbf { x } _ { \mathrm { t } } \right\}$ are available. Then, the main objective is to learn feature encoder models and a discriminative model, which can correctly recognize the corresponding $K$ fault categories in the target domain. The basic diagnosis procedure is presented in Fig. 2. It consists of three stages: 1) the feature encoder; 2) the weight transfer; and 3) the domain adversarial training, which will be introduced in the following.

# A. Feature Encoder

To learn high-level feature representations for the source domain and the target domain, the feature encoder network is first introduced, which includes a generator $G$ and a classifier $C$ . The generator $G$ is used to encoder input data to obtain high-level discriminative representation and classifier $C$ will conduct the final classification for the source and the target tasks. Due to the excellent feature learning and the classification ability of deep networks, a 1-D CNN is constructed for feature extraction and fault classification. The hidden layers of the CNN, which correspond to $G$ , are used to conduct the nonlinear feature mapping to obtain deep feature representations, and the Softmax, which is the output layer of the CNN, is used as the classifier $C$ to obtain the probability scores of each fault type.

For the source-domain data $\mathbf { X } _ { \mathrm { S } }$ and the target-domain data $\mathbf { X } _ { \mathrm { t } }$ , two CNNs are separately adopted as the feature extractors of $G _ { \mathrm { s } }$ and $G _ { \mathrm { t } }$ to capture the specific domain features. The two CNNs, which share the same network structure, are forced to learn the feature distributions. Then the two encoder networks map the input data $\mathbf { X } _ { \mathrm { S } }$ and $\mathbf { X } _ { \mathrm { t } }$ to the outputs $G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } )$ and $G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } )$ , respectively. The new high-level feature outputs can be represented by

$$
\begin{array} { r } { G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) = G _ { \mathrm { s } } ^ { L } \big ( G _ { \mathrm { s } } ^ { L - 1 } \big ( \dots G _ { \mathrm { s } } ^ { 2 } \big ( G _ { \mathrm { s } } ^ { 1 } \big ( \mathbf { x } _ { \mathrm { s } } , \mathbf { w } _ { \mathrm { s } } ^ { 1 } \big ) \big ) \big ) } \\ { G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) = G _ { \mathrm { t } } ^ { L } \big ( G _ { \mathrm { t } } ^ { L - 1 } \big ( \dots G _ { \mathrm { t } } ^ { 2 } \big ( G _ { \mathrm { t } } ^ { 1 } \big ( \mathbf { x } _ { \mathrm { t } } , \mathbf { w } _ { \mathrm { t } } ^ { 1 } \big ) \big ) \big ) } \end{array}
$$

![](images/14fa50e6452b892c17166eaac02023d860706ed423f6dd22a86841e2e179bcc3.jpg)  
Fig. 2. Proposed fault diagnosis framework.

where $G _ { \mathrm { s } } ^ { i }$ and $G _ { \mathrm { t } } ^ { i }$ are the feature maps of the CNNs; $\mathbf { w } _ { \mathrm { s } } ^ { i }$ and $\mathbf { w } _ { \mathrm { t } } ^ { i }$ are the learned weights in the i th layers of the CNNs in the source domain and target domain, respectively; and $L$ is the number of layers of each CNN. In addition, in order to reduce the data distribution discrepancy between $G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } )$ and $G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } )$ , a discriminator $D$ is used to implement the domain adversarial training. In the discriminator $D$ , a multilayer fully connected network is designed for discriminating the features from the source task or the target task. The parameters of the encoder network and classifier in the proposed DATN are listed in Table I. In the CNN architecture, which consists of $G$ and $C$ , convolutional and pooling layers are stacked together to form a 1-D deep CNN. The input of the CNN is the raw vibration signal with 2048 data points. Then multilayer hidden layers are used to extract more abstract features layer by layer. The size of the first convolutional kernel is typically selected as 16–128 [22]. A size of 64 has been selected with a stride of 16 to obtain the strong antinoise performance. BN is added after the convolutional layer to accelerate the training convergence. The pooling size is usually selected as 2 with a stride of 2. To classify the fault patterns, the Softmax is employed as the output layer, where the output corresponds to the $K$ health conditions.

In the DA stage, a discriminative model $D$ is constructed to implement the two player games. The fully connected outputs of $G _ { \mathrm { s } }$ and $G _ { \mathrm { t } }$ are input into $D$ to obtain the probability score, which estimates the likelihood that the input is drawn from a true data distribution. Two hidden layers, each with 200 nodes, are designed for obtaining nonlinear feature representations, where the output is a binary classifier, which outputs 0 or 1. The maximum number of training epochs is set to 200 with a batch size of 50. The Adam optimizer is used to optimize the parameters of the proposed DATN. All computations have been performed on a computer with Intel Xeon E5-262v3 $( 2 . 4 ~ \mathrm { G H z } )$ , 64-GB RAM, 1 TITAN X graphics card, and the Pytorch DL framework [40].

TABLE I ENCODER NETWORK AND CLASSIFIER STRUCTURE   

<table><tr><td>Layer Type</td><td>Activation Function</td><td>Kernel Number</td><td>Kernel Size × Stride</td><td>Output Size</td></tr><tr><td>Input</td><td></td><td>/</td><td></td><td>(2048,1)</td></tr><tr><td>Conv</td><td>ReLU</td><td>20</td><td>64×16</td><td>(20,125,1)</td></tr><tr><td>BN</td><td>/</td><td>/</td><td>/</td><td>(20,125,1)</td></tr><tr><td>Pool</td><td>/</td><td>20</td><td>2×2</td><td>(20,62,1)</td></tr><tr><td>Conv</td><td>ReLU</td><td>20</td><td>3×1</td><td>(20,62,1)</td></tr><tr><td>BN</td><td>/</td><td>/</td><td>/</td><td>(20,62,1)</td></tr><tr><td>Pool</td><td>/</td><td>20</td><td>2×2</td><td>(20,31, 1)</td></tr><tr><td>Conv</td><td>ReLU</td><td>40</td><td>3×1</td><td>(40,31, 1)</td></tr><tr><td>BN</td><td>/</td><td>/</td><td>/</td><td>(40,31, 1)</td></tr><tr><td>Pool</td><td>/</td><td>40</td><td>2×2</td><td>(40,31,1)</td></tr><tr><td>Conv</td><td>ReLU</td><td>40</td><td>3×1</td><td>(40,15,1)</td></tr><tr><td>BN</td><td>/</td><td>/</td><td>/</td><td>(40,15,1)</td></tr><tr><td>Pool</td><td>/</td><td>40</td><td>2×2</td><td>(40,7,1)</td></tr><tr><td>FC</td><td>ReLU</td><td>500</td><td>/</td><td>(500,1)</td></tr><tr><td>Classifier</td><td>Softmax</td><td>/</td><td>/</td><td>(K,1)</td></tr></table>

# B. Weight Transfer

Weight transfer is commonly used to transform a pretrained deep network into a new network to improve the classification performance. Several studies have found that DNN can learn transferable features, which are changed from general to specific along the networks, which can enable the training of a large target network with small overfitting risk. The transfer strategy has been successfully applied to intelligent fault diagnosis to improve the training speed and classification accuracy by further fine-tuning the pretrained network using a small set of labeled target training samples [41], [42]. In our proposed network, since the target-domain data are unlabeled, the weights of the encoder network that are trained on source task are used to initialize that of the target network as follows:

$$
\begin{array} { c } { { \mathbf { w } _ { \mathrm { s } } ^ { i } = { \mathbf { w } _ { \mathrm { t } } ^ { i } } i = 1 , 2 , . . . , L } } \\ { { G _ { \mathrm { s } } \big ( \mathbf { x } _ { \mathrm { t } } , \mathbf { w } _ { \mathrm { s } } ^ { i } \big ) = G _ { \mathrm { t } } \big ( \mathbf { x } _ { \mathrm { t } } , \mathbf { w } _ { \mathrm { t } } ^ { i } \big ) , i = 1 , 2 , . . . , L . } } \end{array}
$$

This transfer strategy can be regarded as satisfactory initialization of the target network, which typically enables higher feature learning performance and more stable training [42]. After the weight transfer to the target network from the pretrained source network, the parameters of $G _ { \mathrm { t } }$ can be further adjusted to adapt to the target task by optimizing an adversarial objective with respect to a domain discriminator.

# C. Domain Adversarial Training

In this section, encoder networks are used to learn the deep features of the source-domain and target-domain tasks. Then, the optimization of the DATN can be divided into two stages: learning the source mapping $G _ { \mathrm { s } }$ and the classifier $C$ on the source data set and implementing adversarial training on the target mapping $G _ { \mathrm { t } }$ and the discriminator $D$ .

1) Supervised Training for $G _ { s }$ and $C$ : In the first stage, the available labeled source data $\left\{ \mathbf { X } _ { \mathrm { s } } , \ \mathbf { y } _ { \mathrm { s } } \right\}$ can be used to train the source encoder network, which includes the $G _ { \mathrm { s } }$ and the classifier $C$ . This training can be easily implemented using a standard cross-entropy loss function by optimizing the following objective:

$$
\begin{array} { l } { \displaystyle \underset { G _ { \mathrm { s } } , C } { \operatorname* { m i n } } L _ { C } ( \mathbf { x } _ { \mathrm { s } } , \mathbf { y } _ { \mathrm { s } } ; \boldsymbol { \theta } _ { \mathrm { s } } ) = E _ { ( \mathbf { x } _ { \mathrm { s } } , \mathbf { y } _ { \mathrm { s } } ) \sim ( p _ { \mathrm { s } } , Y _ { \mathrm { s } } ) } } \\ { - \displaystyle \sum _ { k = 1 } ^ { K } 1 _ { [ \mathbf { y } _ { \mathrm { s } } = k ] } \log C ( G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) ) } \end{array}
$$

where $\pmb { \theta } _ { \mathrm { s } } = \{ \mathbf { w } _ { \mathrm { s } } , \mathbf { w } _ { c } \}$ is composed of the parameters of the $G _ { \mathrm { s } }$ and the $C$ , and the $C ( G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) )$ corresponds to the Softmax classifier, which predicts a multiclassification score:

$$
C ( G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) ) = \operatorname { S o f t } \operatorname* { m a x } ( G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) * \mathbf { w } _ { c } ) .
$$

Then, the parameters $\pmb { \theta } _ { \mathrm { s } }$ can be optimized by solving the objective functions as follows:

The model implements a minmax two-player game for the generative and discriminative models, in which they are typically optimized by alternating the two gradient update steps. In practice, in order to reduce the gradient vanishing and to improve the learning performance, an object loss with an inverted label GAN loss is adopted [35, 43]. Therefore, rather than training the $G _ { \mathrm { t } }$ to minimize $\log ( 1 - D ( G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) )$ , we can train $G _ { \mathrm { t } }$ to maximize $\log ( D ( G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) ) )$ . Finally, the objective optimization problem is solved in an iterative manner as follows:

$$
\begin{array} { l } { \displaystyle \operatorname* { m i n } _ { D } L _ { D } ( \mathbf { x } _ { \mathrm { s } } , \mathbf { x } _ { \mathrm { t } } , G _ { \mathrm { s } } , G _ { \mathrm { t } } ; \pmb { \theta } _ { D } ) } \\ { \displaystyle \quad = E _ { \mathbf { x } _ { \mathrm { s } } \sim p _ { \mathrm { s } } } [ \log D ( G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } ) ) - E _ { \mathbf { x } _ { \mathrm { t } } \sim p _ { \mathrm { t } } } [ \log ( 1 - D ( G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) ) ) ] } \end{array}
$$

$$
\begin{array} { r l } & { \underset { G _ { \mathrm { s } } , G _ { \mathrm { t } } } { \operatorname* { m i n } } L _ { G } ( \mathbf { x } _ { \mathrm { s } } , \mathbf { x } _ { \mathrm { t } } , D ; \pmb { \theta } _ { \mathrm { t } } ) } \\ & { \quad = E _ { \mathbf { x } _ { \mathrm { t } } \sim p _ { \mathrm { t } } } [ \log D ( 1 - G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) ) ] } \end{array}
$$

where $\pmb { \theta } _ { D }$ denotes the parameters of the multilayer fully connected networks that correspond to the discriminator $D$ and $\pmb \theta _ { \mathrm { t } } = { \mathbf w } _ { \mathrm { t } }$ denotes the parameters of $G _ { \mathrm { t } }$ to be learned. For (12) and (13), ideally, the first formula is the loss of $D$ , similar to what has been proposed in GAN for updating the parameters of $D$ . The second formula is used to generate a high-level embedding of the target data to fool $D$ .

Given the labeled source-domain data and unlabeled target data, the source task features $G _ { \mathrm { s } } ( \mathbf { x } _ { \mathrm { s } } )$ and target task features $G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } )$ can be extracted from the corresponding encoder networks. Then, all the features are fed into $D$ to implement DA training. The whole parameters can be found by optimizing the corresponding objective functions in (12) and (13) that satisfy

$$
\begin{array} { r l } & { ( \pmb { \theta } _ { d } ) = \arg \underset { D } { \operatorname* { m i n } } L _ { D } ( \mathbf { x } _ { \mathrm { s } } , \mathbf { x } _ { \mathrm { t } } , G _ { \mathrm { s } } , G _ { \mathrm { t } } ) } \\ & { ( \pmb { \theta } _ { \mathrm { t } } ) = \arg \underset { G _ { \mathrm { s } } , G _ { \mathrm { t } } } { \operatorname* { m i n } } L _ { G } ( \mathbf { x } _ { \mathrm { s } } , \mathbf { x } _ { \mathrm { t } } , D ) . } \end{array}
$$

$$
( \pmb \theta _ { \mathrm { s } } ) = \arg \operatorname* { m i n } _ { G _ { \mathrm { s } } , C } L _ { C } ( \mathbf x _ { \mathrm { s } } , \mathbf y _ { \mathrm { s } } ) .
$$

After completing the training of the $G _ { \mathrm { s } }$ and the $C$ , the parameters of the deep model can be transferred to the target network, which are used for the prediction on the target-domain data set. If the source and target domains are highly similar, the pretrained network that was trained on source will perform well on the target domain. However, if a domain shift occurs, it will lead to a reduced performance at test stage. Therefore, the parameters of generator $G _ { \mathrm { t } }$ should be further optimized to minimize the distance between the source domain and the target domain using adversarial training, as described in the next stage.

2) Adversarial Training for $G _ { t }$ and $D$ : DA with adversarial training aims at reducing the data discrepancy between the source domain and the target domain. A typical adversarial adaptive solution is to minimize the mapping distance between $G _ { \mathrm { s } }$ and $G _ { \mathrm { t } }$ by using a discriminator $D$ . Then, the optimized object loss according to (1) of GAN [35] can be expressed as follows:

$$
\begin{array} { r l } & { \operatorname* { m i n } \operatorname* { m a x } V ( D , G ) } \\ & { \quad \quad = E _ { \mathbf { x } _ { \mathrm { t } } \sim p _ { \mathrm { t } } } \big [ \log ( D ( G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) ) ) + \log ( 1 - D ( G _ { \mathrm { t } } ( \mathbf { x } _ { \mathrm { t } } ) ) ) \big ] } \end{array}
$$

Equation (14) only updates $\pmb { \theta } _ { D }$ based on the discriminative gradients from the binary classifier. Then the parameters of $D$ are fixed to update $\pmb \theta _ { \mathrm { t } }$ based on the gradients from the adversarial part with (15). These updates can be performed via standard back-propagation (BP) algorithm.

The complete fault diagnosis procedure of the proposed DATN can be summarized as follows.

1) The labeled source-domain data $\left\{ \mathbf { x } _ { \mathrm { s } } , \mathbf { y } _ { \mathrm { s } } \right\}$ and unlabeled target data $\mathbf { X } _ { \mathrm { t } }$ are collected from different mechanical fault diagnosis test rigs and the samples are further divided into training and testing samples.   
2) Given the source data $\left\{ \mathbf { X } _ { \mathrm { s } } , \mathbf { y } _ { \mathrm { s } } \right\}$ , supervised training is implemented to update the generator $G _ { \mathrm { s } }$ and the classifier $C$ by minimizing (10) with respect of the parameters $\pmb { \theta } _ { \textrm { s } }$ . Then the pretrained weights of $G _ { \mathrm { s } }$ are further transferred to initialize the target generator $G _ { \mathrm { t } }$ to enhance the feature learning capability.   
3) Given the source-domain and target-domain unlabeled data, $D$ and $G _ { \mathrm { t } }$ are alternatively updated by optimizing corresponding objective function from (14) and (15).   
4) Training progress of step 3) is repeated and $G _ { \mathrm { t } }$ gradually produces consistent data distributions between the

![](images/05fb62c49ca2eb589b73c44acb8d87d91db74e43c2f53f6dbd9885dfb4c1cbfd.jpg)  
Fig. 3. Bearing test rig and related fault types.

TABLE II DATA DESCRIPTION OF THE BEARING HEALTH CONDITIONS   

<table><tr><td>Class</td><td>Speeds (rpm)</td><td>Health conditions</td><td>Defect sizes (mm)</td></tr><tr><td>1</td><td>800&amp;1100&amp;1400</td><td>Health</td><td>0</td></tr><tr><td>2</td><td>800&amp;1100&amp;1400</td><td>Inner race</td><td>2mm</td></tr><tr><td>3</td><td>800&amp;1100&amp;1400</td><td>Inner race</td><td>0.5mm</td></tr><tr><td>4</td><td>800 &amp;1100&amp;1400</td><td>Outer race</td><td>2mm</td></tr><tr><td>5</td><td>800&amp;1100&amp;1400</td><td>Outer race</td><td>0.5mm</td></tr></table>

source domain and the target domain until it reaches a threshold of number of iterations or a threshold of loss errors.

5) In the test stage, the target-domain testing data can be fed into $G _ { \mathrm { t } }$ for deep feature extraction and the $C$ can be directly used for fault classification.

# IV. EXPERIMENTAL EVALUATION OF THE PROPOSED METHOD

In this section, two mechanical fault diagnosis cases, namely, a rolling element bearing case and a gearbox case, are utilized, from which 12 cross-domain transfer tasks are designed to evaluate the performance of the proposed method.

# A. Experiment on the Rolling Element Bearing Case

1) Data Set Description: The rolling element bearing fault experiments are carried out and the rotary machine experimental set up and the related bearing faults are shown in Fig. 3. In the measurement test, the shaft is driven by a motor through a belt connection. The accelerometer is mounted on the output shaft to collect the vibration signals with a sampling frequency of $1 2 ~ \mathrm { k H z }$ . Three bearing rotating speeds of $8 0 0 \ \mathrm { r p m }$ , $1 1 0 0 \ \mathrm { r p m }$ , and $1 4 0 0 \ \mathrm { r p m }$ are used to simulate different running conditions. There are a total of three types of bearing health condition set: 1) the health condition; 2) the inner race fault condition; and 3) the outer race fault condition. All the bearing faults are generated using an electrodischarge machine with defect diameters of 0.5 and $2 \ \mathrm { m m }$ . Therefore, five bearing conditions under three speeds are used for experimental evaluation. Details on the data set are presented in Table II.

In the experiment, in order to segment the vibration signals, 2048 data points are considered from the raw time-series signals to form one sample. Under each operating speed, 300 samples are obtained from each health condition. In total, there are 1500 samples, which include five health conditions. To implement the DA, two cross-domain transfer tasks, namely, $\mathbf A \to \mathbf B$ and $\mathbf A \to \mathbf C$ , are conducted for comprehensive analysis, which are presented in Table III. From the transfer tasks, it can be found that the target tasks not only cover different operating conditions but also contain different fault severity levels. Therefore, it is a challenge to implement DA across domains and conduct fault classification of different health conditions.

TABLE III DESCRIPTION OF THE TRANSFER TASKS ON THE BEARING DATA SET   

<table><tr><td>Transfer</td><td>Source</td><td>Target</td><td>Labelled</td><td>Unlabeled</td></tr><tr><td>tasks</td><td>domain</td><td>domain</td><td>source samples</td><td> target samples</td></tr><tr><td>A→B</td><td>800 rpm</td><td>1100 rpm</td><td>1500</td><td>1500</td></tr><tr><td>A→C</td><td>800 rpm</td><td>1400 rpm</td><td>1500</td><td>1500</td></tr></table>

It should be noted that for the target-domain data in each transfer task, it is assumed that only unlabeled target-domain data are available and involved in training. Considering the first transfer task, namely, $\mathrm { ~ A  ~ B ~ }$ , as an example, A denotes the source task, in which data are collected under the operating speed of $8 0 0 \mathrm { r p m }$ and B denotes the target task with the speed of $1 1 0 0 ~ \mathrm { r p m }$ . During the transfer stage, the labeled sourcedomain data from A and the unlabeled target training data from B are used for training, while the rest of the unlabeled target samples from B are utilized for testing. In each experiment, half of the labeled and unlabeled samples are randomly chosen for training, while the remainder of the unlabeled target samples is used for testing.

2) Comparison With Other Methods: In order to examine the superiority of the proposed DATN, several state-of-the-art methods are used for comparison on the two cross-domain transfer diagnosis tasks.

1) CNN: CNN without DA is implemented. CNN sharing the same architecture with proposed DATN is trained on only the source-domain data set and tested on the target-domain data.   
2) Transfer Component Analysis (TCA) [44]: TCA is a widely used baseline method in most DA tasks. TCA attempts to find a transformation matrix for mapping domain data onto a latent space that is spanned by the transfer components. The distance between domains can be reduced. Since TCA is a shallow network, which is limited in learning features from raw data, 18 statistical features [14] extracted from raw data are taken as inputs.   
3) DACNN [38]: In DACNN, a CNN with a shared encoder network is designed to extract features for the source and the target domains. The adversarial loss is constructed with a gradient reversal layer to minimize the domain shift and stochastic gradient descent is adopted to maximize the loss of the domain classifier by reversing its gradients. Raw data are directly used as network input. For a fair comparison, the same CNN adopted in DATN is utilized for deep feature learning.

TABLE IV COMPARISONS OF THE DIAGNOSTIC RESULTS ON THE BEARING DATA SET   

<table><tr><td>Transfer tasks</td><td>A→B</td><td>A→C</td><td>Average</td><td>Sensitivity</td><td>Specificity</td></tr><tr><td>CNN</td><td>60.35±2.11</td><td>59.45±2.15</td><td>59.90</td><td>31.90</td><td>89.06</td></tr><tr><td>TCA</td><td>76.65±1.51</td><td>57.09±1.13</td><td>66.87</td><td>36.13</td><td>90.31</td></tr><tr><td>DACNN</td><td>90.11±3.06</td><td>81.59±6.69</td><td>85.85</td><td>60.36</td><td>92.54</td></tr><tr><td>DAN</td><td>89.43±3.09</td><td>88.60±1.70</td><td>89.02</td><td>65.48</td><td>96.91</td></tr><tr><td>DATN</td><td>96.54±1.99</td><td>96.36±2.05</td><td>96.45</td><td>86.08</td><td>99.00</td></tr></table>

4) Deep Adaptation Network (DAN) [26]: A DAN combining CNN and MMD is adopted to learn transferable features. The same CNN architecture adopted in DATN is used for feature extraction and raw data are used as input.

Ten trials are conducted in the fault diagnosis experiments and the mean value and the standard deviation are presented in Table IV. From the results, it can be observed that DA methods achieve an impressive performance, as all improve the classification performance in terms of the total average accuracies of the two transfer tasks compared to the CNN without DA. Especially, TCA even with handcrafted features and a simple learning $k$ -nearest neighbor still achieve slight better accuracies than CNN. This is because that the deep features in CNN eventually transition from general to specific along the network [45]. The features learned in the lower layers are general, which can be directly used for other similar tasks, while the learned representations from the high layers are more specific and different to the tasks. Therefore, the transferability of features and the classification performance of CNN will degrade when encountering the domain shift between the training and test samples, whereas DA is a promising tool for improving the diagnostic tasks with large domain shifts.

Compared to other deep TL algorithms, TCA presents relatively low classification accuracies, as TCA is a shallow TL method, which fails to directly learn the hierarchical and discriminative features from raw input. Therefore, the performance of TCA strongly relies on the quality of the handcrafted features. In addition, it can also be found that in $\mathrm { ~ A ~ }  \mathrm { ~ C ~ }$ , the classification accuracies are poorer than those of CNN without DA. It is possible that the extracted statistical features typically discard useful information and cannot reveal the complete machine health conditions when operating under different speeds, thereby leading to decreased performance. DA methods with deep architectures, such as DACNN, DAN, and the proposed DATN, substantially outperform TCA, which has a shallow architecture. Especially, DATN obtains the best results. This is because that they not only leverage the DNN (CNN) to automatically learn deep feature representations but also embed DA techniques to reduce the data distribution discrepancy across domains. Hence, embedding DA techniques into DNNs is efficient for learning transferable feature representations, reducing the domain distribution discrepancy, and improving the classification performance.

TABLE V COMPREHENSIVE EVALUATION ON THE BEARING DATA SET   

<table><tr><td>Transfer tasks</td><td>B→A,C</td><td>C→A,B</td><td>Average</td><td>Sensitivity</td><td>Specificity</td></tr><tr><td>CNN</td><td>70.98±7.15</td><td>59.70±11.22</td><td>65.34</td><td>36.70</td><td>88.92</td></tr><tr><td>TCA</td><td>73.16±12.19 59.77±13.01</td><td></td><td>66.47</td><td>38.05</td><td>90.52</td></tr><tr><td>DACNN</td><td>92.97±3.46</td><td>90.23±5.95</td><td>91.60</td><td>69.30</td><td>97.52</td></tr><tr><td>DAN</td><td>89.65±3.98</td><td>84.98±3.81</td><td>87.31</td><td>65.05</td><td>96.68</td></tr><tr><td>DATN</td><td>96.94±1.67</td><td>97.65±1.77</td><td>97.30</td><td>88.05</td><td>99.15</td></tr></table>

In addition, for comprehensive evaluation, the source domain and the target domain are randomly switched to get another cross-domain transfer tasks including $\mathrm { ~ B ~ }  \mathrm { ~ A ~ }$ , C and $\mathrm { ~ \bf ~ C ~ } \to \mathrm { ~ \bf ~ A ~ }$ , B. Taking $\mathrm { ~ \bf ~ B ~ } \to \mathrm { ~ \bf ~ A ~ }$ , C, for example, B denotes the source-domain task, A and C denote the different target-domain tasks. During the training procedure, the labeled source-domain data and unlabeled target-domain data are used for training, and the results are the average of two different target-domain tasks. The final comparison results are listed in Table V.

From the results, it can be seen that the average accuracies of CNN and TCA are $6 5 . 3 4 \%$ and $6 6 . 4 7 \%$ , respectively. They are all below $70 \%$ accuracies. DACNN obtains the $9 1 . 6 0 \%$ average accuracy and DAN is $8 7 . 3 1 \%$ , which nearly achieves an improvement of $20 \%$ against CNN and TCA. In the proposed DATN, the average accuracy is $9 7 . 3 0 \%$ , which is much higher than those of DA approaches with deep networks, including DACNN and DAN. This is because that the proposed DATN attempts to minimize the distribution discrepancy between the learned representations from the source domain and the target-specific domain data from two encoder networks. Under the adversarial training framework, the features across different categories and between the source domain and the target domain are rendered more indistinguishable, which leads to higher adaptation accuracy.

In addition, to assess how well the proposed model is able to predict different fault types, sensitivity and specificity are further introduced. Taking a two-class problem with positive and negative for better explanation. True positive (TP) is the amount of correctly identified positive samples. False negative (FN) is the number of misclassified samples as positive. False positive (FP) means the number of misclassified samples as positive. True negative (TN) is the number of corrected classified samples as negative.

Then, sensitivity and specificity can be defined as follows:

$$
\begin{array} { r } { \mathrm { S e n s i t i v i t y } = \mathrm { ( T P / ( T P + F N ) } } \\ { \mathrm { S p e c i f i c i t y } = \mathrm { T N } / \mathrm { ( T N + F P ) } } \end{array}
$$

where sensitivity measures the proportion of actual positives that are correctly identified and specificity measures the proportion of actual negatives that are correctly identified. Based on one against all method, they can be easily extended to multiclass tasks by taking one class as positive and the other as negative in turn. Ideally, good models usually have high sensitivity and high specificity. However, this is not possible always.

![](images/c3a975978d38ac5b20c6c0983d8fc7666c59fa78294e510abfb5cf43afbc960e.jpg)  
Fig. 4. Diagnostic accuracies of various methods on the bearing data set.

In the experiments, the sensitivity and specificity are the average of all the health conditions. The results are presented in Tables IV and V. From the results, it can be found that the specificity of all the methods is obviously higher than the sensitivity, demonstrating that the samples of each health condition in the transfer tasks are not correctly classified as the corresponding classes. Therefore, those models should pay more attention to eliminating the FN. In addition, it can also be found that the average sensitivity and specificity of DA methods are superior to that of CNN. Furthermore, the average sensitivity and specificity of DATN are $8 6 . 0 8 \%$ and $9 9 . 0 0 \%$ respectively, which are the best results among the methods.

3) Effect of Noise on the Performance of the Proposed Method: In real industrial applications, the mechanical equipment is operating under variable conditions and the data collected from machines are easily contaminated by noise of various levels. To investigate the effect of the noise on the classification performance, additional Gaussian white noise with different levels is injected into the target-domain testing data during the testing stage. It is expected that the discrepancy between the source diagnostic task and the target diagnostic task will be larger and the discriminative information in the target domain is more difficult to capture. In the experiment, a zero-mean Gaussian white noise with a signal-to-noise ratio (SNR) of 8 and $4 \mathrm { \ d B }$ is added at each testing sample. The DACNN, DAN, and the proposed DATN are further investigated. The classification results under different noise levels across six transfer tasks are presented in Fig. 4.

It can be observed that diagnostic accuracies of all methods drop with the reduction of the SNR, since useful discriminative information in the original signals is disrupted and covered by the noise. Especially, in the transfer task $\mathbf A \to \mathbf B$ , the diagnosis accuracy of DACNN under 4 dB significantly drops, revealing its sensitive to environment noise. Compared to the other two methods, the accuracies of the proposed method drop less and the standard deviations are also small.

More precisely, at lower SNR $\mathrm { S N R } = 4$ dB), the classification accuracy of DATN remains above $90 \%$ in all the transfer tasks, which is superior to those of DACNN and DAN. The results demonstrate that the network is capable of reducing the effects of small amounts of extra noise and present good generalization and antinoise abilities.

![](images/1278a739f21a316d53ea68f1f24938530793cb9d3a6571ca678f3eb1b0c826f7.jpg)  
Fig. 5. Automobile transmission gearbox test rig.

TABLE VI DATA DESCRIPTION OF THE GEARBOX HEALTH CONDITIONS   

<table><tr><td rowspan="2">Class</td><td rowspan="2">Speeds (rpm)</td><td colspan="2">Defect degree</td></tr><tr><td>The fifth shift gear</td><td>Output bearing</td></tr><tr><td>1</td><td>750&amp;1000&amp;1250</td><td>Normal</td><td>Normal</td></tr><tr><td>2</td><td>750&amp;1000&amp;1250</td><td>Minor chipped tooth</td><td>Normal</td></tr><tr><td>3</td><td>750 &amp;1000&amp;1250</td><td>Missing tooth</td><td>Normal</td></tr><tr><td>4</td><td>750 &amp;1000&amp;1250</td><td>Normal</td><td>0.2mm fault</td></tr><tr><td>5</td><td>750&amp;1000&amp;1250</td><td>Minor chipped tooth</td><td>0.2mm fault</td></tr><tr><td>6</td><td>750&amp;1000&amp;1250</td><td>Missing tooth</td><td>0.2mm fault</td></tr></table>

TABLE VII DESCRIPTION OF THE TRANSFER TASKS ON THE GEARBOX DATA SET   

<table><tr><td>Transfer tasks</td><td>Source domain</td><td>Target domain</td><td>Labelled source samples</td><td>Unlabeled target samples</td></tr><tr><td>D→E</td><td>750 rpm</td><td>1000 rpm</td><td>1800</td><td>1800</td></tr><tr><td>D→F</td><td>750rpm</td><td>1250 rpm</td><td>1800</td><td>1800</td></tr></table>

# B. Experiment on the Gearbox Case

1) Data Set Description: In order to further validate the effectiveness of the proposed method, in this case, a gearbox data set has been collected from a five-shift automobile transmission gearbox, shown in Fig. 5.

The raw vibration signals are acquired from an accelerometer mounted on the gearbox near the output shaft with a sampling frequency of $2 4 ~ \mathrm { k H z }$ . Three different shaft speeds, namely, $7 5 0 ~ \mathrm { r p m }$ , $1 0 0 0 ~ \mathrm { r p m }$ , and $1 2 5 0 ~ \mathrm { r p m }$ are implemented. Gear faults and bearing inner race faults have been introduced using electrodischarge machining. A total of six health conditions have been generated to simulate various fault types: the normal condition, the minor chipped tooth, the missing tooth, the bearing inner race fault with $0 . 2 \mathrm { - m m }$ defect, and two compound faults combining gears and bearings. The detailed information on the gearbox data set is presented in Table VI.

In the experiments, there are 300 samples obtained from each health condition under each operating speed. Each sample includes 2048 data points. In total, 1800 samples have been obtained ( $3 0 0 ^ { * } ~ 6$ health conditions). In addition, two different transfer tasks are investigated for providing DA analysis. The specific descriptions are provided in Table VII.

2) Comparison With Other State-of-the-Art Methods: In this section, the proposed DATN is compared with other state-ofthe-art methods and the results including testing accuracies and standard deviations are presented in Table VIII.

TABLE VIII COMPARISONS OF THE DIAGNOSTIC RESULTS ON THE GEARBOX DATA SET   

<table><tr><td>Transfer tasks D→E</td><td></td><td>D→F</td><td>Average</td><td>Sensitivity</td><td>Specificity</td></tr><tr><td>CNN</td><td>89.28±4.15</td><td>75.57±7.13</td><td>82.42</td><td>62.14</td><td>97.26</td></tr><tr><td>TCA</td><td>88.60±0.93</td><td>91.42±0.54</td><td>90.01</td><td>64.02</td><td>97.82</td></tr><tr><td>DACNN</td><td>93.49±4.84</td><td>95.31±1.47</td><td>94.40</td><td>79.16</td><td>98.90</td></tr><tr><td>DAN</td><td>93.77±1.13</td><td>93.35±2.58</td><td>93.56</td><td>67.53</td><td>98.08</td></tr><tr><td>DATN</td><td>98.67±0.70</td><td>99.17±1.26</td><td>98.92</td><td>93.74</td><td>99.73</td></tr></table>

![](images/8e0c924aece971766012d9e250d412997a9cbaa4f30692b060cedc052d44da9e.jpg)  
Fig. 6. Diagnostic accuracies of various methods on the gearbox data set.

According to the results, it can be found that CNN without DA obtains a total average accuracy of $8 2 . 4 2 \%$ , which is relatively high. For transfer task $\mathrm { ~ D ~ }  \mathrm { ~ E ~ }$ , the classification accuracy exceeds $8 9 . 2 8 \%$ with a standard deviation of $4 . 1 5 \%$ while for the transfer task $\mathrm { ~ D ~ }  \mathrm { ~ F ~ } ,$ the diagnostic accuracy decreases to $7 5 . 5 7 \%$ with a standard deviation of $7 . 1 3 \%$ showing that the deep features learned by the CNN are not sufficiently robust when they are applied directly to the transfer tasks with domain shifts.

DACNN and DAN obtain better classification performance compared to TCA. The average accuracy of the proposed DATN is $9 8 . 9 2 \%$ , achieving a total accuracy improvement of $16 \%$ against the baseline CNN without DA, which is also superior to the other compared methods.

The sensitivity and specificity analyses are further conducted on the gearbox data set. The average results are listed in Table VIII. It can be observed that the sensitivity and the specificity of different methods on the gearbox data set are nearly consistent with those on the bearing data set. DA methods usually obtain higher sensitivity and specificity than CNN. In addition, the results of DA with DNN architectures outperform those of TCA. The proposed method exhibits better performance compared with other algorithms, which further verifies the good generalization performance.

3) Effect of Noise on the Performance of the Proposed Method: In addition, the effects of noise on the classification performance on the gearbox transfer tasks are investigated by adding white Gaussian noise to test samples in the target domain. The results are presented in Fig. 6.

![](images/e3d4c1f08f47f5592eb30ea771d000d92ac7a071680ca69a6d769e04c5f0ef68.jpg)  
Fig. 7. Visualizations of learned representation. (a) Raw data. (b) CNN. (c) TCA. (d) DACNN. (e) DAN. (f) DATN.

According to the results, the diagnostic accuracies of all algorithms decrease with the increase in the noise levels. For DACNN and DAN under the stronger noise environment (SNR $= 4$ dB), a severe deterioration in performance is observed.

In addition, compared with DACNN and DAN, although different noise levels are added, the proposed DATN exhibits significant advantages across the two transfer tasks, especially in the case of a low SNR. The results demonstrate that even if there exists some noise in the testing samples, the proposed DATN presents relatively good antinoise performance.

4) Feature Visualization Analysis: In order to provide an intuitive understanding of the feature representations of networks, a nonlinear dimensionality reduction method called $t$ -distributed stochastic neighbor embedding $t$ -SNE) is employed to visualize feature distributions of the different methods [46]. The high-dimensional data features are transformed into a 2-D space map.

The transfer task $\mathrm { ~ D ~ }  \mathrm { ~ F ~ }$ is considered as an example for comprehensive analysis. The visualization results including the learned features from TCA and the fully connected feature output of CNN, DACNN, DAN, and DATN are presented in Fig. 7(a)–(f). The circles denote the source-domain data points, while the stars represent the target-domain data points. The colors correspond to the different health conditions.

From the results, it can be seen that the deep features learned from CNN present relatively good discriminative in the source task. The same health conditions in the source domain are well clustered and the different categories are also discriminated well, demonstrating the effectiveness of its feature learning ability on raw data inputs. However, in the transfer tasks, the data distributions between the source domain and the target domain present a large distribution discrepancy, showing its limitation in DA transfer ability.

The data distributions of DA methods from the source domain to the target domain are closer than that of CNN without DA; hence, the DA approaches are able to reduce the data discrepancy across different domains. Meanwhile, it can also be observed that there is a strong correspondence with the performance of DA in terms of the classification accuracy for the target model, as listed in Table VIII.

In contrast, in the proposed DATN, the data points between diverse classes are separable for both the source-domain and the target-domain data and the same samples from the source domain and the target domain also fused well compared to the other methods, further demonstrating advantages and its high performance.

# V. CONCLUSION

A novel DATN approach has been developed with the purpose of overcoming the large domain shift problem in fault diagnosis by introducing asymmetric deep encoder networks and domain adversarial training to adaptively learn discriminative representations. In the proposed method, feature encoder, weight transfer, and a domain adversarial strategy are adopted to reduce the domain discrepancy distance between the source domain and the target so as to obtain improved diagnosis performance. The effectiveness and the robust of the proposed method are comprehensively compared with traditional CNN without DA and other DA methods on two mechanical diagnosis cases across different transfer tasks.

The results demonstrate that the proposed method achieves at least $7 \%$ accuracy improvement on the bearing data set and $4 \%$ accuracy improvement on the gearbox data set compared to other methods. Under the noisy data $\mathbf { ( S N R ~ = ~ 8 }$ dB), the proposed DATN makes at least $6 \%$ accuracy improvement on the bearing data set and $7 \%$ accuracy improvement on the gearbox data set, which further validate the superior generalization performance. However, one of the drawbacks is that the computation cost in the training stage is a bit longer than that of CNN, TCA, and DACNN. Therefore, how to improve the training speed of the proposed method is the key point in the next step. In addition, in real-world diagnostic applications, there will be new fault classes occurred in the target domain, while the proposed method can only handle the target tasks with identical label space. Improving the proposed method to detect new fault classes is a meaningful and challenge task, which will be further studied in future work.

# REFERENCES

[1] L. Song, H. Wang, and P. Chen, “Vibration-based intelligent fault diagnosis for roller bearings in low-speed rotating machinery,” IEEE Trans. Instrum. Meas., vol. 67, no. 8, pp. 1887–1899, Aug. 2018.   
[2] G. He, K. Ding, and H. Lin, “Fault feature extraction of rolling element bearings using sparse representation,” J. Sound Vibrat., vol. 366, pp. 514–527, Mar. 2016.   
[3] L. Cui, J. Huang, and F. Zhang, “Quantitative and localization diagnosis of a defective ball bearing based on vertical–horizontal synchronization signal analysis,” IEEE Trans. Ind. Electron., vol. 64, no. 11, pp. 8695–8706, Nov. 2017.   
[4] K. C. Gryllias and I. A. Antoniadis, “A support vector machine approach based on physical model training for rolling element bearing fault detection in industrial environments,” Eng. Appl. Artif. Intell., vol. 25, no. 2, pp. 326–344, Mar. 2012.   
[5] Y. Li, K. Ding, G. He, and X. Jiao, “Non-stationary vibration feature extraction method based on sparse decomposition and order tracking for gearbox fault diagnosis,” Measurement, vol. 124, pp. 453–469, Aug. 2018.   
[6] R. Liu, B. Yang, E. Zio, and X. Chen, “Artificial intelligence for fault diagnosis of rotating machinery: A review,” Mech. Syst. Signal Process., vol. 108, pp. 33–47, Aug. 2018.   
[7] R. Zhao, R. Yan, Z. Chen, K. Mao, P. Wang, and R. X. Gao, “Deep learning and its applications to machine health monitoring,” Mech. Syst. Signal Process., vol. 115, pp. 213–237, Jan. 2019.   
[8] Y. LeCun, Y. Bengio, and G. Hinton, “Deep learning,” Nature, vol. 521, no. 7553, pp. 44–436, May 2015.   
[9] L. Song, H. Wang, and P. Chen, “Step-by-step fuzzy diagnosis method for equipment based on symptom extraction and trivalent logic fuzzy diagnosis theory,” IEEE Trans. Fuzzy Syst., vol. 26, no. 6, pp. 3467–3478, Dec. 2018.   
[10] K. Zhu and T. Liu, “Online tool wear monitoring via hidden semi-Markov model with dependent durations,” IEEE Trans. Ind. Informat., vol. 14, no. 1, pp. 69–78, Jan. 2018.   
[11] W. Li, S. Zhang, and S. Rakheja, “Feature denoising and nearest–farthest distance preserving projection for machine fault diagnosis,” IEEE Trans. Ind. Informat., vol. 12, no. 1, pp. 393–404, Feb. 2016.   
[12] Z. Pan, Z. Meng, Z. Chen, W. Gao, and Y. Shi, “A two-stage method based on extreme learning machine for predicting the remaining useful life of rolling-element bearings,” Mech. Syst. Signal Process., vol. 144, Oct. 2020, Art. no. 106899.   
[13] S. Zhang, Z. Sun, J. Long, C. Li, and Y. Bai, “Dynamic condition monitoring for 3D printers by using error fusion of multiple sparse autoencoders,” Comput. Ind., vol. 105, pp. 164–176, Feb. 2019.   
[14] C. Sun, M. Ma, Z. Zhao, and X. Chen, “Sparse deep stacking network for fault diagnosis of motor,” IEEE Trans. Ind. Informat., vol. 14, no. 7, pp. 3261–3270, Jul. 2018.   
[15] F. Jia, Y. Lei, J. Lin, X. Zhou, and N. Lu, “Deep neural networks: A promising tool for fault characteristic mining and intelligent diagnosis of rotating machinery with massive data,” Mech. Syst. Signal Process., vols. 72–73, pp. 303–315, May 2016.   
[16] Z. Chen and W. Li, “Multisensor feature fusion for bearing fault diagnosis using sparse autoencoder and deep belief network,” IEEE Trans. Instrum. Meas., vol. 66, no. 7, pp. 1693–1702, Jul. 2017.   
[17] H. Shao, H. Jiang, H. Zhang, and T. Liang, “Electric locomotive bearing fault diagnosis using a novel convolutional deep belief network,” IEEE Trans. Ind. Electron., vol. 65, no. 3, pp. 2727–2736, Mar. 2018.   
[18] S. Zhang, Z. Sun, C. Li, D. Cabrera, J. Long, and Y. Bai, “Deep hybrid state network with feature reinforcement for intelligent fault diagnosis of delta 3-D printers,” IEEE Trans. Ind. Informat., vol. 16, no. 2, pp. 779–789, Feb. 2020.   
[19] R. Huang, Y. Liao, S. Zhang, and W. Li, “Deep decoupling convolutional neural network for intelligent compound fault diagnosis,” IEEE Access, vol. 7, pp. 1848–1858, 2019.   
[20] S. Shao, R. Yan, Y. Lu, P. Wang, and R. X. Gao, “DCNNbased multi-signal induction motor fault diagnosis,” IEEE Trans. Instrum. Meas., vol. 69, no. 6, pp. 2658–2669, Jun. 2020, doi: 10.1109/TIM.2019.2925247.   
[21] O. Janssens et al., “Convolutional neural network based fault detection for rotating machinery,” J. Sound Vibrat., vol. 377, pp. 331–345, Sep. 2016.   
[22] W. Zhang, G. Peng, C. Li, Y. Chen, and Z. Zhang, “A new deep learning model for fault diagnosis with good anti-noise and domain adaptation ability on raw vibration signals,” Sensors, vol. 17, no. 2, p. 425, Feb. 2017.   
[23] B. Zhang, S. Zhang, and W. Li, “Bearing performance degradation assessment using long short-term memory recurrent network,” Comput. Ind., vol. 106, pp. 14–29, Apr. 2019.   
[24] T. Ince, S. Kiranyaz, L. Eren, M. Askar, and M. Gabbouj, “Real-time motor fault detection by 1-D convolutional neural networks,” IEEE Trans. Ind. Electron., vol. 63, no. 11, pp. 7067–7075, Nov. 2016.   
[25] M. Ma, C. Sun, and X. Chen, “Deep coupling autoencoder for fault diagnosis with multimodal sensory data,” IEEE Trans. Ind. Informat., vol. 14, no. 3, pp. 1137–1145, Mar. 2018.   
[26] J. Sun, C. Yan, and J. Wen, “Intelligent bearing fault diagnosis method combining compressed data acquisition and deep learning,” IEEE Trans. Instrum. Meas., vol. 67, no. 1, pp. 185–195, Jan. 2018.   
[27] M. Long, Y. Cao, J. Wang, and M. I. Jordan, “Learning transferable features with deep adaptation networks,” 2015, arXiv:1502.02791. [Online]. Available: http://arxiv.org/abs/1502.02791   
[28] S. J. Pan and Q. Yang, “A survey on transfer learning,” IEEE Trans. Knowl. Data Eng., vol. 22, no. 10, pp. 1345–1359, Oct. 2010.   
[29] R. Yan, F. Shen, C. Sun, and X. Chen, “Knowledge transfer for rotary machine fault diagnosis,” IEEE Sensors J., early access, Oct. 23, 2019, doi: 10.1109/JSEN.2019.2949057.   
[30] J. Li, R. Huang, G. He, S. Wang, G. Li, and W. Li, “A deep adversarial transfer learning network for machinery emerging fault detection,” IEEE Sensors J., early access, Feb. 20, 2020, doi: 10.1109/JSEN.2020.2975286.   
[31] W. Lu, B. Liang, Y. Cheng, D. Meng, J. Yang, and T. Zhang, “Deep model based domain adaptation for fault diagnosis,” IEEE Trans. Ind. Electron., vol. 64, no. 3, pp. 2296–2305, Mar. 2017.   
[32] L. Wen, L. Gao, and X. Li, “A new deep transfer learning based on sparse auto-encoder for fault diagnosis,” IEEE Trans. Syst., Man, Cybern., Syst., vol. 49, no. 1, pp. 136–144, Jan. 2019.   
[33] X. Li, W. Zhang, and Q. Ding, “Cross-domain fault diagnosis of rolling element bearings using deep generative neural networks,” IEEE Trans. Ind. Electron., vol. 66, no. 7, pp. 5525–5534, Jul. 2019.   
[34] L. Guo, Y. Lei, S. Xing, T. Yan, and N. Li, “Deep convolutional transfer learning network: A new method for intelligent fault diagnosis of machines with unlabeled data,” IEEE Trans. Ind. Electron., vol. 66, no. 9, pp. 7316–7325, Sep. 2019.   
[35] I. Goodfellow et al., “Generative adversarial nets,” in Proc. Adv. Neural Inf. Process. Syst., 2014, pp. 2672–2680.   
[36] Y. Ganin and V. Lempitsky, “Unsupervised domain adaptation by backpropagation,” 2014, arXiv:1409.7495. [Online]. Available: http://arxiv.org/abs/1409.7495   
[37] M. Zhang, D. Wang, W. Lu, J. Yang, Z. Li, and B. Liang, “A deep transfer model with wasserstein distance guided multi-adversarial networks for bearing fault diagnosis under different working conditions,” IEEE Access, vol. 7, pp. 65303–65318, 2019.   
[38] T. Han, C. Liu, W. Yang, and D. Jiang, “A novel adversarial learning framework in deep convolutional neural network for intelligent diagnosis of mechanical faults,” Knowl.-Based Syst., vol. 165, pp. 474–487, Feb. 2019.   
[39] A. Radford, L. Metz, and S. Chintala, “Unsupervised representation learning with deep convolutional generative adversarial networks,” 2015, arXiv:1511.06434. [Online]. Available: http://arxiv.org/abs/1511.06434   
[40] A. Paszke et al., “Automatic differentiation in PyTorch,” in Proc. NIPS Workshop Autodiff, Long Beach, CA, USA, 2017.   
[41] S. Shao, S. McAleer, R. Yan, and P. Baldi, “Highly accurate machine fault diagnosis using deep transfer learning,” IEEE Trans. Ind. Informat., vol. 15, vol. 4, pp. 2446–2455, Aug. 2018.   
[42] Z. Chen, K. Gryllias, and W. Li, “Intelligent fault diagnosis for rotary machinery using transferable convolutional neural network,” IEEE Trans. Ind. Informat., vol. 16, no. 1, pp. 339–349, Jan. 2020.   
[43] E. Tzeng, J. Hoffman, K. Saenko, and T. Darrell, “Adversarial discriminative domain adaptation,” in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), Jul. 2017, pp. 7167–7176.   
[44] S. J. Pan, I. W. Tsang, J. T. Kwok, and Q. Yang, “Domain adaptation via transfer component analysis,” IEEE Trans. Neural Netw., vol. 22, no. 2, pp. 199–210, Feb. 2011.   
[45] J. Yosinski et al., “How transferable are features in deep neural networks?” in Proc. Adv. Neural Inf. Process. Syst., 2014, pp. 3320–3328.   
[46] L. Maaten and G. Hinton, “Visualizing data using t-SNE,” J. Mach. Learn. Res., vol. 9, no. 11, pp. 2579–2605, Nov. 2008.

![](images/c2360c4e06171584cfcade5a3f58e779ec1aef182bc933af5f81fd42095fc1a3.jpg)

Guolin He received the Ph.D. degree in mechanical engineering from the South China University of Technology, Guangzhou, China, in 2015.

He is currently an Associate Professor with the School of Mechanical and Automotive Engineering, South China University of Technology. His current research interests include rotating machinery dynamics vibration signal processing and digitaltwin-based methods for fault diagnosis condition monitoring of gear transmission systems.

![](images/ccae3dcd8eeb8e41d313713d16b831a57a7ed3a91486171ca841c4950b2a2f42.jpg)

Jipu Li was born in Yongzhou, Hunan, China. He received the B.S. and M.E. degrees in mechanical engineering from the Lanzhou University of Technology, Lanzhou, China, in 2015 and 2018, respectively. He is currently pursuing the Ph.D. degree in mechanical engineering with the South China University of Technology, Guangzhou, China.

His current research interests include deep learning and deep transfer learning methods for mechanical fault diagnosis and prognosis.

![](images/2ceec0e5b7fb4eaf4576f5589fc7e13470a47af9de3fad2bdb0d4ee6e826fc73.jpg)

Yixiao Liao was born in Shanwei, Guangdong, China. He received the B.S. degree in vehicle engineering from the South China University of Technology, Guangzhou, China, in 2015, where he is currently pursuing the Ph.D. degree in mechanical engineering.

His current research interests include deep learning, transfer learning, and adversarial learning for fault diagnosis and prognosis.

![](images/bd6a4a21e50c9a96718c34b5d30c173543d6bd34be75fa215e3b829e1a4f9728.jpg)

Konstantinos Gryllias (Member, IEEE) received the five-year engineering Diploma degree and the Ph.D. degree in mechanical engineering from the National Technical University of Athens, Athens, Greece, in 2004 and 2010, respectively.

Since October 2014, he has been an Assistant Professor of Vibro-Acoustics of Machines and Transportation Systems with the Department of Mechanical Engineering, KU Leuven, Leuven, Belgium. He is also the Manager of the University Core Lab Dynamics in Mechanical and Mechatronic

Systems (DMMS-M), Flanders Make, Lommel, Belgium. His research interests include condition monitoring, signal processing, prognostics, and health management of mechanical and mechatronic systems.

![](images/4633946152128a17d8cd6a90e174b02a4d9883357741513feb9a3dce6ab3ab20.jpg)

Zhuyun Chen received the B.S. degree in mechanical design, manufacturing, and automation from Nanjing Agricultural University, Nanjing, China, in 2013. He is currently pursuing the Ph.D. degree in mechanical engineering with the South China University of Technology, Guangzhou, China.

From 2017 to 2018, he was a joint Ph.D. Scholar with KU Leuven, Leuven, Belgium. His current research interests include dynamic signal processing and deep learning methods for mechanical fault diagnosis and prognosis.

![](images/e1c47c4b417f868fb458bf43926297f63dd00164d5491c8f4a1d5d127f84d1ca.jpg)

Weihua Li (Senior Member, IEEE) received the Ph.D. degree in mechanical engineering from the Huazhong University of Science and Technology, Wuhan, China, in 2003.

He is currently a Professor with the School of Mechanical and Automotive Engineering, South China University of Technology, Guangzhou, China. His current research interests include nonlinear time series analysis, autonomous driving, dynamic signal processing, and machine learning methods for condition monitoring and health diagnosis of complex dynamical systems.
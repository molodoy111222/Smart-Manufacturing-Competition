# Energy-Based Adversarial Transfer Network for Cross-Domain Fault Diagnosis of Electro-Mechanical Systems

Jingli Yang , Member, IEEE, Tianyu Gao , Student Member, IEEE, and Shouda Jiang

Abstract— Recently, fault diagnosis methods based on deep learning for electro-mechanical systems have achieved excellent classification performance when the training and test data satisfied independent and identical distributions. However, distribution inconsistencies frequently occur due to operating condition variations. As a promising tool for cross-domain fault diagnosis, transfer learning can exploit source domain knowledge to facilitate target domain learning. To implement cross-domain fault diagnosis for electro-mechanical systems, an energy-based adversarial transfer network (EBATN) is proposed in this article to reduce the distribution discrepancies among different domain features by incorporating an energy-based discrimination strategy into the adversarial transfer learning mechanism, which contains a state recognition module, a discrepancy metric module, and a domain discrimination module. A feature extractor is designed in the state recognition module to provide effective spatio-temporal feature representations for different domains, and an unsupervised loss is constructed according to the entropy minimization principle to improve the recognition capability of the classifier for data samples in the target domain. In the discrepancy metric module, feature distribution alignment is achieved by minimizing the distribution differences between the source domain features and the target domain ones. Furthermore, an energy discriminator is developed to effectively drive adversarial learning by introducing a flexible energy function instead of an explicit probability calculation for distinguishing the feature distributions of different domains. Two bearing datasets and one circuit dataset derived from different test platforms with various loads, speeds, stresses, and fault degrees are investigated to verify the merits of the proposed model under variable operating conditions. The experimental results indicate that the proposal is superior to other state-of-the-art methods.

Index Terms— Adversarial transfer learning, cross-domain, electro-mechanical systems, energy discriminator, entropy minimization principle, fault diagnosis.

# I. INTRODUCTION

W ITH the comprehensive advancement of industrialintelligence, the reliability and security requirements of electro-mechanical systems containing various instrumentation devices have improved accordingly due to their increasing

Manuscript received 10 July 2022; revised 11 October 2022; accepted 13 October 2022. Date of publication 25 October 2022; date of current version 7 November 2022. This work was supported by the National Natural Science Foundation of China under Grant 62171157. The Associate Editor coordinating the review process was Dr. Zhenghua Chen. (Corresponding author: Jingli Yang.)

The authors are with the School of Electronics and Information Engineering, Harbin Institute of Technology, Harbin 150001, China (e-mail: jinglidg $@$ hit.edu.cn; 18b901013@stu.hit.edu.cn; jsd@hit.edu.cn).

scale. However, minor instrumentation device faults that are not promptly repaired may trigger the collapse of the entire electro-mechanical systems, resulting in a loss of productivity. Therefore, the accurate identification of the health states for electro-mechanical systems holds important practical significance [2], [3], [4].

Due to their automated execution processes and low dependence on expertise, the data-driven methods are gradually becoming the mainstream approaches for addressing the fault diagnosis for electro-mechanical systems [5], [6]. In the datadriven methods, a fault classification model is constructed by learning the essential features of historical data, and this model is subsequently applied to identify unknown system health states of systems [7], [8]. With the rapid enhancement of computational capabilities, deep learning techniques, which have received particular attention as the emerging data-driven methods, have demonstrated their excellent performance in plenty of pattern recognition scenarios [9]. Fault diagnosis for electro-mechanical systems can also benefit from deep learning techniques because of their outstanding data mining and feature learning performance.

Recently, the fault diagnosis methods based on deep learning have achieved excellent classification effects under stationary operating conditions of electro-mechanical systems. However, due to the complex operating environments of electro-mechanical systems, their operating conditions, such as their bearing speeds, operating loads, and torques, change with the switching of tasks [10], [11], [12]. Consequently, it is difficult to ensure that the training data obey an independent and identical distribution to that of the test data, which results in a significant decrease in the fault diagnosis accuracy. Several studies [13], [14] addressed fault diagnosis across various operating conditions by developing models with excellent generalization capabilities, achieving decent results in some cases. Since they did not address the issue of inconsistent data distributions, these methods yielded little success for many cases involving electro-mechanical systems.

By combining the advantages of deep learning in feature expression and transfer learning in knowledge inheritance, deep transfer learning (DTL) has emerged as a promising tool for addressing cross-domain fault diagnosis for electro-mechanical systems [15], which yields improved accuracy by reducing the distribution discrepancies between the source domain data and the target domain data [16], [17].

To perform fault diagnosis for machines under various operating conditions, Guo et al. [18] constructed a 1-D convolutional neural network (CNN) to extract data features and introduced the maximum mean difference (MMD) to adjust the distributions of the source domain features and the target domain ones. Xia and Xu [19] proposed a transfer-based extreme learning machine approach to identify faults in different converter systems, where MMD was also adopted to supervise the training process for enhancing the domain adaptation capability of the model. Qin et al. [20] constructed a shared classifier by combining a classifier and a domain discriminator and designed an unbalanced training strategy to further improve the fault identification accuracy. To solve the fault classification problem under variable operating conditions and small samples, Chen et al. [21] developed a diagnosis model based on a deep residual network (ResNet) and a deep Gaussian process (GP), where ResNet was used to mine the effective features from the raw data and a kernel transfer GP was performed to identify the fault classes of motors. Deng et al. [22] provided a fault diagnosis method based on a stacked autoencoder with transfer learning to cope with mode switches and environmental variations. Maurya et al. [23] extracted low-level features from the source domain machine data and input them into a deep neural network (DNN) model. Then, a knowledge transfer strategy was implemented to initialize the DNN model in the target domain and to fine-tune its parameters according to the observed low-level features. Chen et al. [24] designed a domain adversarial transfer network (DATN) to address the cross-domain diagnosis issue. Before performing adversarial training with a domain discriminator, they constructed two encoding networks to separately execute feature learning on the source and target domain data. Other techniques, such as momentum contrast learning [25], hierarchical symbolic dynamic entropy [26], and ResNet-50 [27], have also been introduced to DTL to implement cross-domain fault diagnosis. However, these methods suffer from poor accuracy and habitually ignore the utilization and exploitation of target domain data. Moreover, it is difficult to achieve stable and efficient adversarial training for adversarial learning-based DTL in the above methods.

To solve the problem of low accuracy in cross-domain fault diagnosis in electro-mechanical systems, an energybased adversarial transfer network (EBATN) is proposed in this article. The major contributions are summarized as follows.

1) A model is developed to identify the health states of electro-mechanical systems under variable operating conditions by incorporating an energy-based discrimination strategy into the adversarial transfer learning mechanism.   
2) A state recognition module is provided to perform feature extraction and classification. A spatio-temporal feature extractor is developed to obtain effective feature representations for the source and target domains. Conditional entropy is introduced to construct unsupervised loss according to the entropy minimization principle, thus improving the recognition capability of the classifier for data samples in the target domain.   
3) A discrepancy metric module is built to assist in aligning the distributions of the source domain features and target domain features.   
4) A domain discrimination module is designed to drive the adversarial learning process. The training efficiency and stability of the discriminator are enhanced by introducing a flexible energy function instead of performing an explicit probability calculation, while its discrimination capability is also improved. The efficient adversarial learning between the domain discriminant module and the state recognition module contributes to the capture of domain-invariant features.

The remained of this article begins with a description of the methodology in Section II. Section III demonstrates the performance of EBATN in several cross-domain fault diagnosis cases. Section IV elaborates the conclusion.

# II. METHODOLOGY

# A. Problem Formulation

The domain adaptation problem faced by fault diagnosis for electro-mechanical systems is investigated in this article. $\textbf { x } \in \textbf { } R ^ { n \times d }$ and $\mathbf { y }$ denote the data samples acquired from electro-mechanical systems and their corresponding category labels, where $n$ and $d$ are the sample number and sample dimension, respectively. Suppose that $D ^ { s } \ : = \ : \{ \mathbf { x } _ { i } ^ { s } , \mathbf { y } _ { i } ^ { s } \} _ { i = 1 } ^ { n _ { s } }$ and $D ^ { t } = \{ \mathbf { x } _ { i } ^ { t } \} _ { i = 1 } ^ { n _ { t } }$ represent the source and target domain datasets, where $n _ { s }$ and $n _ { t }$ denote the number of data samples in the source and target domains, respectively. The data samples in the source domain and the target domain satisfy distributions $P ( \mathbf { x } ^ { s } )$ and $P ( \mathbf { x } ^ { t } )$ , respectively. In the domain adaptation problem, $P ( \mathbf { x } ^ { s } ) \neq P ( \mathbf { x } ^ { t } )$ , and the target domain contains only data samples without the corresponding label information.

The domain adaptation problem is illustrated in Fig. 1. Recently, most studies have been devoted to fault diagnosis under consistent data distributions and have achieved excellent results. However, it is more appropriate to conducting practical engineering applications by relaxing the independent and identical distribution requirement for the samples in the source and target domains. The traditional supervised learning models rarely achieve effective domain adaptation by relying on their generalization capabilities. In contrast, the proposed model can improve the accuracy of cross-domain fault diagnosis by adjusting the source and target domain features to the same probability distributions with the adversarial transfer learning mechanism.

# B. Model Overview

To address the challenges posed by the domain adaptation problem for fault diagnosis of electro-mechanical systems, an EBATN is developed to reduce the distribution discrepancies among different domain features, thereby implementing accurate fault diagnosis for the target domain by exploiting the source domain knowledge. Fig. 2 shows the overall framework of EBATN.

The cross-domain fault diagnosis process for electromechanical systems consists of an offline training stage and an online diagnosis stage. In the first stage, labeled source domain samples and unlabeled target domain samples are used to train the EBATN for obtaining domain-invariant features and performing accurate state recognition. During the online diagnosis stage, the target domain samples are directly imported into the trained EBATN to identify their operating states.

![](images/64b7688adc5383ea50d36cfa2db675a97b815239858af031f7d65cf123ae1c6a.jpg)  
Fig. 1. Illustration of the domain adaptation problem.

![](images/abec9161e003826c0be330ccd43b49dd65aa7473934431f866e85a3d014a5645.jpg)  
Fig. 2. Overall framework of EBATN.

The overall EBATN is composed of a state recognition module, a discrepancy metric module, and a domain discrimination module. In the state recognition module, a feature extractor fusing a deep CNN and gated recurrent unit (GRU) is designed to obtain spatio-temporal feature representations from the source and target domains. To enhance the classification effect achieved for data samples in the target domain, conditional entropy is introduced to construct an unsupervised loss in the target domain according to the entropy minimization principle in addition to the popular supervised loss in the source domain. MMD between the source domain features and the target domain features is calculated as the distribution discrepancy loss, which facilitates the alignment of the feature distributions across domains. In the domain discrimination module, an energy discriminator is developed to identify the domain to which each input feature belongs using a flexible energy function instead of an explicit probability calculation.

1) Status Recognition Module: The state recognition module is designed to identify the operating states of systems, which is achieved by a feature extractor and a classifier. To explore the comprehensive information contained in data samples, a feature extractor fusing CNN and GRU is designed to obtain their spatio-temporal feature representations. The feature extractor, using the batch normalization (BN) operation and the rectified linear unit (ReLU) activation function, contains three convolutional layers, three pooling layers, and one GRU layer.

Local connectivity and parameter sharing strategies are used in the convolutional layers to reduce the number of network parameters and increase the computational efficiency of the proposed approach. The former indicates that every neuron acquires only the local receptive field of the input using convolutional kernels, and the latter denotes that the weights of all the convolutional kernels are of equal value. According to the 1-D data samples collected from the given electromechanical systems, the convolution layers in the feature extractor are operated by 1-D convolution. Concretely, 1-D kernels are applied to perform the dot product operation on the sample segments to obtain their spatial features, which are calculated as follows:

$$
y _ { j } = \sum _ { i \in M _ { j } } s _ { i j } * w _ { i j } + b _ { j }
$$

where $y _ { j }$ denotes the $j$ th output feature, $s _ { i j }$ represents the $j$ th sample segment, $w _ { i j }$ is the weight of the convolutional kernel, $M _ { j }$ denotes the local receptive field, and $b _ { j }$ represents the bias.

The pooling layers are used to perform a downsampling strategy that reduces the dimensionality of the features while preserving their essential information. Moreover, they maintain the translation invariance and scale invariance of the extracted features. A max pooling layer with a kernel size of 2 is applied following each convolution layer.

Due to their sensitivity to temporal features, the recurrent neural network (RNN) has been gradually applied to speech recognition, language modeling, image description, etc., but they have also exhibited a series of defects. To address the long-term dependencies and gradient issues that occur in RNN when handling long sequences, long short-term memory (LSTM) introduces memory cells to build hidden layers for obtaining long-term features in accordance with short-term information [28]. GRU further simplifies the gate structure in memory cells while ensuring the long-term feature memory, thus improving the training efficiency and reducing the computational cost of the network.

Fig. 3 presents the architecture of GRU, where $\sigma$ denotes the sigmoid function and $\odot$ represents the Hadamard product operation. The overall objective of GRU is to obtain the output $\boldsymbol { y } _ { t }$ and the hidden state $\mathbf { } _ { \pmb { h } _ { t } }$ of the current node by combining the input $\mathbf { \boldsymbol { x } } _ { t }$ of the current node with the hidden state $\mathbf { { \boldsymbol { h } } } _ { t - 1 }$ of the previous node. First, the reset gate state $r _ { t }$ and update gate state $z _ { t }$ are obtained with $\mathbf { \boldsymbol { x } } _ { t }$ and $\mathbf { { \boldsymbol { h } } } _ { t - 1 }$ . In the memory selection phase, $\mathbf { } h _ { t - 1 }$ is reset using $r _ { t }$ and spliced with $\mathbf { \boldsymbol { x } } _ { t }$ to obtain the candidate state $\tilde { \pmb { h } } _ { t }$ . During the memory update phase, the forgetting operation and the retention operation are implemented simultaneously using $z _ { t }$ . The equation of the above process is simplified as follows:

![](images/f5de81685b2e6c431be3003a971d03efe4f9cd80f89d852ceeced01842d189ea.jpg)  
Fig. 3. Architecture of GRU.

$$
\begin{array} { r l } & { { \boldsymbol { r } } _ { t } = \sigma ( { \boldsymbol { W } } _ { r } { \boldsymbol { x } } _ { t } + { \boldsymbol { U } } _ { r } { \boldsymbol { h } } _ { t - 1 } ) } \\ & { { \boldsymbol { z } } _ { t } = \sigma ( { \boldsymbol { W } } _ { z } { \boldsymbol { x } } _ { t } + { \boldsymbol { U } } _ { z } { \boldsymbol { h } } _ { t - 1 } ) } \\ & { { \boldsymbol { \tilde { h } } } _ { t } = \operatorname { t a n h } ( { \boldsymbol { W } } _ { h } { \boldsymbol { x } } _ { t } + { \boldsymbol { r } } _ { t } \odot ( { \boldsymbol { U } } _ { h } { \boldsymbol { h } } _ { t - 1 } ) ) } \\ & { { \boldsymbol { h } } _ { t } = ( 1 - { \boldsymbol { z } } _ { t } ) \odot { \boldsymbol { h } } _ { t - 1 } + { \boldsymbol { z } } _ { t } \odot { \boldsymbol { \tilde { h } } } _ { t } } \\ & { { \boldsymbol { y } } _ { t } = \sigma ( { \boldsymbol { W } } _ { o } { \boldsymbol { h } } _ { t } ) . } \end{array}
$$

GRU can forget the redundant past information and preserve the important present information through the memory selection and memory update operations. Consequently, the GRU layer is inserted at the end of the feature extractor to efficiently extract the temporal features of the data samples, using two hidden layers of size 40. The outputs of the feature extractor are flattened as the spatio-temporal feature representations of the data samples.

Three fully connected (FC) layers and one softmax layer are deployed in the classifier, where $N _ { \mathrm { c } }$ indicates the number of classes for the system operating states. To enhance the data sample recognition capability of the network for data samples, the conditional entropy is introduced to construct the unsupervised loss in the target domain according to the entropy minimization principle in addition to the popular supervised loss in the source domain, which will be described in detail in Section II-C.

2) Discrepancy Metric Module: The discrepancy metric module measures the distribution differences between the source domain features and the target domain features using MMD that represents the distance between two data distributions in the reproducing kernel Hilbert space (RKHS). The MMDtions $F ^ { s } = \{ f _ { i } ^ { s } \} _ { i = 1 } ^ { n _ { s } }$ een the source domain featuand the target domain ones $F ^ { t } = \{ f _ { i } ^ { t } \} _ { i = 1 } ^ { n _ { t } }$ captured by the feature extractor are calculated as follows:

$$
\mathrm { M M D } \big ( P ^ { s } , P ^ { t } \big ) = \left. \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi ( f _ { i } ^ { s } ) - \frac { 1 } { n _ { t } } \sum _ { i = 1 } ^ { n _ { t } } \phi \big ( f _ { i } ^ { t } \big ) \right. _ { H }
$$

$$
\begin{array} { c } { { \displaystyle = \frac { 1 } { n _ { s } ^ { 2 } } \sum _ { i = 1 } ^ { n _ { s } } \sum _ { j = 1 } ^ { n _ { s } } K \left( f _ { i } ^ { s } , f _ { j } ^ { s } \right) + \frac { 1 } { n _ { t } ^ { 2 } } \sum _ { i = 1 } ^ { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } K \left( f _ { i } ^ { t } , f _ { j } ^ { t } \right) } } \\ { { \displaystyle - \frac { 2 } { n _ { s } n _ { t } } \sum _ { i = 1 } ^ { n _ { s } } \sum _ { j = 1 } ^ { n _ { t } } K \left( f _ { i } ^ { s } , f _ { j } ^ { t } \right) } } \end{array}
$$

where $\left\| \cdot \right\| _ { H }$ denotes an RKHS, $\phi ( \cdot )$ represents the mapping function to that RKHS, and the kernel function $K ( \cdot )$ is the dot product of $\phi ( \cdot )$ . In this module, the kernel function is a Gaussian kernel with a width of 10.

Feature distribution alignment among different domains can be achieved by minimizing their feature distribution differences, thereby obtaining domain-invariant features.

3) Domain Discrimination Module: The domain discrimination module is developed to identify the domain to which the observed features belong. Inspired by the generative adversarial network (GAN), an energy discriminator is constructed to conduct adversarial learning with the feature extractor and classifier to obtain domain-invariant features.

The common domain discriminator is a probability-based model, which essentially calculates the conditional probability $P ( \mathbf { y } _ { d } \mid \mathbf { x } )$ that the input features $\mathbf { X }$ belong to the domain class ${ \bf y } _ { d }$ . The probability calculation is implemented on the basis of the statistics of the input features, which suggests that every input feature requires a definite positive or negative domain label. The discriminator computes the divergence between different feature distributions by probability, which in turn assists the feature extractor in generating the target domain features that more closely match the source domain features. However, such probability-based domain discriminators suffer from slow convergence speeds, unstable convergence processes, and mode collapse, i.e., limiting the diversity of the obtained features.

The energy discriminator proposed in this section is an energy-based model that uses a flexible energy function instead of an explicit probability calculation to distinguish features. The energy discriminator is an autoencoder structure where the deviations between the input features and the reconstruction features are calculated as its energy outputs. To identify the domain to which the input features belong, the source domain features are assigned low energy and the target domain features are assigned high energy. Because of the attractive nature of energy, the source domain features with low energy guide the target domain features with high energy toward low energy during the adversarial training process, thereby confusing the discriminator. By incorporating flexible energy discrimination into adversarial learning, the extracted features exhibit some diversity while maintaining domain invariance.

Furthermore, the training process of the probability-based domain discriminator, which is a binary classifier, depends on both the positive and negative samples. In contrast, the energy discriminator determines the domain to which the input features belong according to the reconstruction loss, where the training process only requires minimizing this loss. Therefore, the energy discriminator can perform pretraining using data samples in the source domain. The robust energy discriminator can be obtained in advance, which substantially improves the quality and stability of the adversarial learning procedure [29].

The energy discriminator uses the mean squared error (MSE) as its energy function, whose output is expressed as follows:

$$
D ( x ) = \| \mathrm { D e c } ( \operatorname { E n c } ( x ) ) - x \|
$$

where $x$ is the input feature representation of the energy discriminator, $\operatorname { E n c } ( { \mathord { \cdot } } )$ denotes the encoding operation with the FC layers, and $\mathrm { D e c } ( \cdot )$ represents the decoding operation with the FC layers.

The powerful energy discriminator is applied to guide the training process of the feature extractor and classifier, thereby driving the whole EBATN to accomplish cross-domain fault diagnosis.

# C. Model Optimization

The optimization objectives of EBATN, including source supervision, target nonsupervision, distribution discrepancy, and domain discrimination, are designed for its various modules.

As mentioned above, the state recognition module identifies the operating states of electro-mechanical systems via feature extraction and fault classification. Consequently, the primary optimization objective of EBATN is to minimize the classification error induced for data samples with category labels in the source domain. The cross-entropy is introduced to define the supervised loss $L _ { \mathrm { s } }$ in the source domain as follows:

$$
L _ { \mathrm { s } } = - \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \sum _ { k = 1 } ^ { N _ { \mathrm { c } } } 1 \{ y _ { i } = k \} \log \frac { e ^ { c _ { i , k } ^ { s } } } { \sum _ { j = 1 } ^ { N _ { \mathrm { c } } } e ^ { c _ { i , j } ^ { s } } }
$$

where $y _ { i }$ denotes the category label, and $\boldsymbol { c } _ { i , k } ^ { s }$ represents the $k$ th element of the softmax output corresponding to the ith source domain sample.

Generally, the training process of a classifier significantly relies on the data samples with category labels in the source domain. To enhance the identification capability of the classifier for data samples in the target domain, the sample information in the target domain is introduced to facilitate the learning process of the classifier according to the entropy minimization principle [30] in this section. The entropy minimization principle encourages low-density partitioning among classes, i.e., the decision boundary of the classifier is required to pass through the region with sparser data samples whenever possible. Conditional entropy is applied to define the unsupervised loss $L _ { \mathrm { u } }$ in the target domain as follows:

$$
L _ { \mathrm { u } } = - \frac { 1 } { n _ { t } } \sum _ { i = 1 } ^ { n _ { t } } \sum _ { k = 1 } ^ { N _ { \mathrm { c } } } c _ { i , k } ^ { t } \log c _ { i , k } ^ { t }
$$

where $c _ { i , k } ^ { t }$ denotes the $k$ th element of the softmax output corresponding to the $i$ th target domain sample. By minimizing the unsupervised loss in the target domain, the correlation between the prediction outputs of the classifier and the data samples without category labels is improved to provide more accurate classification results for those data samples in the target domain.

To obtain domain-invariant features, the next optimization objective is to minimize the distribution differences between the source domain features and the target domain ones. According to (3), the discrepancy loss $L _ { \mathrm { m } }$ is expressed as follows:

$$
\begin{array} { r } { L _ { \mathrm { m } } = \mathbf { M } \mathbf { M } \mathbf { D } \big ( P ^ { s } , P ^ { t } \big ) . } \end{array}
$$

The principle of the energy discriminator is to assign low-energy values to the source domain features and high-energy values to the target domain features. Therefore, the domain discrimination loss $L _ { \mathrm { d } }$ is formulated as follows:

$$
L _ { \mathrm { d } } = \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } D \big ( f _ { i } ^ { s } \big ) + \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { t } } \big [ m - D \big ( f _ { j } ^ { s } \big ) \big ] ^ { + }
$$

where $m$ is the energy boundary, and $[ \cdot ] ^ { + } = \operatorname* { m a x } ( 0 , \cdot )$ .

Suppose that $\theta _ { E } , \theta _ { C }$ , and $\theta _ { D }$ are the parameters of the feature extractor, classifier, and energy discriminator, respectively. To optimize the feature extractor, the supervised loss, unsupervised loss, and discrepancy loss are minimized, while the domain discrimination loss is maximized. The update processes of the classifier and the energy discriminator require the classification loss and the domain discrimination loss to be minimized, respectively. Therefore, the optimization problem of EBATN is formulated as follows:

$$
\begin{array} { r l } & { \hat { \theta } _ { E } = \arg \Big \{ \underset { \theta _ { E } } { \operatorname* { m i n } } \ \big [ L _ { s } \big ( \theta _ { E } , \hat { \theta } _ { C } \big ) + L _ { \mathrm { u } } \big ( \theta _ { E } , \hat { \theta } _ { C } \big ) \big ] , } \\ & { \qquad \underset { \theta _ { E } } { \operatorname* { m i n } } \ L _ { \mathrm { m } } ( \theta _ { E } ) , \underset { \theta _ { E } } { \operatorname* { m a x } } \ L _ { \mathrm { d } } \big ( \theta _ { E } , \hat { \theta } _ { D } \big ) \Big \} } \\ & { \hat { \theta } _ { C } = \arg \Big \{ \underset { \theta _ { C } } { \operatorname* { m i n } } \ \big [ L _ { s } \big ( \theta _ { C } , \hat { \theta } _ { E } \big ) + L _ { \mathrm { u } } \big ( \theta _ { C } , \hat { \theta } _ { E } \big ) \big ] \Big \} } \\ & { \hat { \theta } _ { D } = \arg \Big \{ \underset { \theta _ { D } } { \operatorname* { m i n } } \ L _ { \mathrm { d } } \big ( \theta _ { D } , \hat { \theta } _ { E } \big ) \Big \} . } \end{array}
$$

The parameters of EBATN are updated during adversarial learning as follows:

$$
\begin{array} { r l } & { \theta _ { E }  \theta _ { E } - \delta \bigg ( \frac { \hat { \sigma } L _ { \mathrm { s } } } { \hat { \sigma } \theta _ { E } } + \frac { \hat { \sigma } L _ { \mathrm { u } } } { \hat { \sigma } \theta _ { E } } + \lambda _ { \mathrm { m } } \frac { \hat { \sigma } L _ { \mathrm { m } } } { \hat { \sigma } \theta _ { E } } - \lambda _ { \mathrm { d } } \frac { \hat { \sigma } L _ { \mathrm { d } } } { \hat { \sigma } \theta _ { E } } \bigg ) } \\ & { \theta _ { C }  \theta _ { C } - \delta \bigg ( \frac { \hat { \sigma } L _ { \mathrm { s } } } { \hat { \sigma } \theta _ { C } } + \frac { \hat { \sigma } L _ { \mathrm { u } } } { \hat { \sigma } \theta _ { C } } \bigg ) } \\ & { \theta _ { D }  \theta _ { D } - \delta \bigg ( \frac { \hat { \sigma } L _ { \mathrm { d } } } { \hat { \sigma } \theta _ { D } } \bigg ) } \end{array}
$$

where $\delta$ denotes the learning rate, and $\lambda _ { \mathrm { { m } } }$ and $\lambda _ { \mathrm { d } }$ are the penalty coefficients for the discrepancy loss and domain discrimination loss, respectively.

However, since the domain discrimination loss is maximized in the feature extractor optimization process and minimized in the energy discriminator optimization procedure, the stochastic gradient descent (SGD) algorithm cannot be directly applied to optimize the EBATN parameters in (9). Therefore, the gradient reversal layer (GRL) is incorporated into EBATN in Fig. 2. GRL is considered a constant transform during forward propagation, and it enables the gradient direction to be automatically inverted during backward propagation. The optimization objectives of EBATN are expressed as follows:

$$
\operatorname* { m i n } _ { \theta _ { E } , \theta _ { C } , \theta _ { D } } \ \{ L _ { \mathrm { s } } + L _ { \mathrm { u } } + \lambda _ { \mathrm { m } } L _ { \mathrm { m } } - \lambda _ { \mathrm { d } } L _ { \mathrm { d } } \} .
$$

So far, all the model parameters can be updated using the SGD algorithm. During the test phase of fault diagnosis, the unlabeled data samples in the target domain are imported into EBATN. First, the domain-invariant features of the target domain samples are obtained with the feature extractor. Subsequently, the classifier recognizes the fault classes of those samples according to the corresponding domain-invariant features.

TABLE IINFORMATION CONCERNING OPERATING CONDITIONS IN CASE 1  

<table><tr><td>Dataset Operating</td><td>Condition</td><td>Description</td></tr><tr><td rowspan="3">CWRU</td><td>CA</td><td>1797r/min</td></tr><tr><td>CB</td><td>1772r/min</td></tr><tr><td>CC</td><td>1750r/min</td></tr><tr><td rowspan="5">PU</td><td>CD</td><td>1730r/min</td></tr><tr><td>PA</td><td>1500r/min,1000N,0.7Nm</td></tr><tr><td>PB</td><td>900r/min,1000N,0.7Nm</td></tr><tr><td>PC</td><td>1500r/min,1000N,0.1Nm</td></tr><tr><td>PD</td><td>1500r/min,400N,0.7Nm</td></tr></table>

# III. EXPERIMENTS AND RESULTS

# A. Case 1: Mechanical Systems

1) Data Description: The popular Case Western Reserve University (CWRU) dataset is provided by the CWRU Bearing Data Center [31] and has been widely applied to evaluate the performance of fault diagnosis methods. In this study, a deep groove ball bearing is adopted as the research object, acquiring the vibration signals from the driving end of the motor as the raw data. According to the fault positions of the outer race, inner race, and rolling ball and damage levels of 0.007, 0.014, and 0.021 in, the operating states of the deep groove ball bearing are divided into one healthy state and nine fault states. The CWRU dataset contains data samples for four different operating conditions in terms of speed.

The Paderborn University (PU) dataset is acquired by the PU Bearing Data Center with a test platform consisting of drive motors, torque measurement shafts, rolling bearing test modules, flywheels, and load motors. The bearings in the PU dataset are classified into 13 fault classes according to their damage modes, fault positions, damage levels, and damage combinations. The four operating conditions of the PU dataset are set depending on the speed of the drive system, the radial force applied to each bearing, and the load torque.

Typically, preprocessing of the raw vibration signals using the fast Fourier transform (FFT) contributes to achieving a better diagnosis performance. The data divisions in the CWRU dataset and PU dataset are referred to the review literature [32], where every operating condition in the CWRU dataset includes 910 training samples and 390 test samples, and every operating condition in the PU dataset comprises 2275 training samples and 975 test ones. As shown in Table I, four operating conditions are considered for the CWRU dataset and PU dataset, respectively. According to the number of operating conditions, the 12 cross-domain fault diagnosis tasks presented in Table II are set for both the datasets.

TABLE II INFORMATION ON CROSS-DOMAIN FAULT DIAGNOSIS TASKS IN CASE 1   

<table><tr><td>Task Name</td><td>Description</td><td>Task Name</td><td>Description</td></tr><tr><td>CT1</td><td>CA→CB</td><td>PT1</td><td>PA→PB</td></tr><tr><td>CT2</td><td>CA →CC</td><td>PT2</td><td>PA→PC</td></tr><tr><td>CT3</td><td>CA → CD</td><td>PT3</td><td>PA→PD</td></tr><tr><td>CT4</td><td>CB →CA</td><td>PT4</td><td>PB →PA</td></tr><tr><td>CT5</td><td>CB → CC</td><td>PT5</td><td>PB →PC</td></tr><tr><td>CT6</td><td>CB →CD</td><td>PT6</td><td>PB →PD</td></tr><tr><td>CT7</td><td>CC →CA</td><td>PT7</td><td>PC →PA</td></tr><tr><td>CT8</td><td>CC →CB</td><td>PT8</td><td>PC →PB</td></tr><tr><td>CT9</td><td>CC →CD</td><td>PT9</td><td>PC →PD</td></tr><tr><td>CT10</td><td>CD →CA</td><td>PT10</td><td>PD →PA</td></tr><tr><td>CT11</td><td>CD →CB</td><td>PT11</td><td>PD →PB</td></tr><tr><td>CT12</td><td>CD →CC</td><td>PT12</td><td>PD →PC</td></tr></table>

TABLE III HYPERPARAMETER OPTIMIZATION RESULTS IN CASE 1   

<table><tr><td>Hyperparameter</td><td>Search Range</td><td>CWRU</td><td>PU</td></tr><tr><td>Large convolutional kernel size</td><td>{32,64,128,256}</td><td>64</td><td>64</td></tr><tr><td>Large convolutional kernel number</td><td>{10,30,50,70,90}</td><td>70</td><td>50</td></tr><tr><td>Small convolutional kernel size</td><td>{3,5,8,16}</td><td>5</td><td>5</td></tr><tr><td>Small convolutional kernel number</td><td>{10,30,50,70,90}</td><td>50</td><td>10</td></tr><tr><td>m</td><td>[1,20]</td><td>10.245</td><td>12.029</td></tr><tr><td>入m</td><td>[0.001,10]</td><td>0.254</td><td>0.371</td></tr><tr><td>入d</td><td>[0.001,10]</td><td>1.311</td><td>1.297</td></tr></table>

2) Experimental Parameter Settings: To guarantee adequate training, the number of epochs for EBATN is set to 1000. Optuna is a hyperparametric optimization framework for deep learning networks that was proposed by Akiba et al. [34] in 2019. They employed used the tree-structured Parzen estimator (TPE) as the parameter sampling algorithm and terminated useless trials in advance via an efficient pruning algorithm. Optuna has the advantages of allowing dynamic construction of search space, high efficiency, and lightweight execution. Consequently, Optuna is introduced as a hyperparameter optimization method in this article, where the EBATN hyperparameters to be optimized include the convolutional kernel size, the convolutional kernel number, the energy boundary $m$ , and the penalty coefficients $\lambda _ { \mathrm { { m } } }$ and $\lambda _ { \mathrm { d } }$ . The training set is further divided into training data and validation data for Optuna hyperparameter optimization. To extract the short-term features of the input samples and improve the robustness of the network, the first convolutional layer is designed as a large convolutional kernel with a wider receptive field. For the later convolutional layers, small convolutional kernels are selected to enhance the spatial feature extraction capability of the network. According to the above principles, the search ranges and optimization results obtained for hyperparameters in Case 1 are presented in Table III.

3) Results and Analysis: To effectively demonstrate the advantages of EBATN, several state-of-the-art methods are selected for comparison.

1) Deep Convolutional Neural Network With Wide Layer (WDCNN) [14]: WDCNN strengthened its short-time filtering property by introducing large convolutional kernels in the first layer, so as to improve its generalization capability. WDCNN without incorporating the transfer learning technique addressed the cross-domain fault diagnosis problem with its own generalization capability, where the source domain samples were used for training WDCNN to directly diagnose the target domain samples.

2) Deep Adaptation Network (DAN) [33]: DAN introduced MMD into its loss function to reduce the distribution differences between the source and target domain features.

3) Deep Convolutional Transfer Learning Network (DCTLN) [18]: DCTLN introduced an adversarial learning mechanism on the basis of the transfer learning technique to encourage domain confusion and integrated it with MMD to obtain domain-invariant features.

4) DATN [24]: DATN constructed two encoder networks to perform feature learning separately on the source domain data and target domain data and introduced a weight transfer technique using the parameters of the source domain network to assist with the training of the target domain network. It also used the adversarial learning mechanism to improve the invariance of the obtained feature representations.

5) Parameter Sharing Adversarial Domain Adaptation Network (PSADAN) [20]: PSADAN, which contained a shared classifier combining a classifier and a domain discriminator, introduced the CORAL loss and an unbalanced training strategy to further enhance domain confusion.

WDCNN is a popular fault diagnosis model with a strong generalization capability. DAN uses the transfer learning technique to accomplish the cross-domain fault diagnosis task. Similar to the proposed EBATN, DCTLN, DATN, and PSADAN introduce the adversarial transfer learning mechanism to obtain domain-invariant features by alternately optimizing their feature extractors and discriminators. Consequently, the above five methods are chosen for comparison to comprehensively demonstrate the superiority of EBATN.

The parameter settings of the comparison methods in our article are described as follows. The first layer of WDCNN and DATN uses convolutional kernels of size 64, and the subsequent layers adopt convolutional kernels of size 3. The number of units in the two hidden layers of DAN is set to 200 and 60, respectively. The size of each convolutional kernel in DCTLN and PSADAN is 5 and 4, respectively. We refer to the literature corresponding to each comparison method for other detailed parameter settings.

A comparison between a training process that uses the cross-domain fault diagnosis model with a probability-based discriminator and one that uses an energy discriminator is shown in Fig. 4. The fault diagnosis model with the energy discriminator converges after approximately 75 epochs, while the model with the probability-based discriminator converges after approximately 350 epochs. Furthermore, the training process of the model with the energy discriminator is more stable.

![](images/4854f8e65a51c1d667c5d59842dcfaeee707fba6f95b3f27354af739c4b7ce53.jpg)  
Fig. 4. Loss curves produced by the fault diagnosis models with the probability-based discriminator and the energy discriminator on the PU dataset. (a) Model with the probability-based discriminator. (b) Model with the energy discriminator.

![](images/692a2688834fdf1ad85329c1a06aa35bf8642923161834b339aff8e3285656a4.jpg)  
Fig. 5. Comparison results on the CWRU dataset.

![](images/ab22160b12e2bedf9688eeb82738a7b38cc8f547e59e4d4815164931d86d7876.jpg)  
Fig. 6. Comparison results on the PU dataset.

The comparison results obtained in the cross-domain fault diagnosis tasks conducted on the CWRU dataset and the PU dataset are presented in Figs. 5 and 6, respectively. Moreover, the average comparison results obtained in cross-domain fault diagnosis tasks on mechanical systems are exhibited in Table IV. EBATN outperforms the other methods on both the datasets. Most methods achieve relatively high accuracies due to the low noise interference contained in the vibration signals of the CWRU dataset. The proposed model exhibits significant advantages in the cross-domain fault diagnosis tasks on the PU dataset. EBATN achieves an average accuracy of $100 \%$ on the CWRU dataset and $9 5 . 9 3 \%$ on the PU dataset. Fig. 7 exhibits the confusion matrices yielded by EBATN for different cross-domain diagnosis tasks on mechanical systems, providing the conformity between the predicted labels and the true labels for different classes. EBATN achieves accurate diagnosis results for all the classes except for class 2 in PT10.

Concretely, our analysis of the comparison results is as follows. First, transfer learning techniques are significant for the cross-domain fault diagnosis tasks. The classification accuracy achieved by WDCNN that implements cross-domain diagnosis using its generalization capability is inferior to that of other methods based on transfer learning techniques. Second, adversarial learning that encourages domain confusion facilitates the acquisition of domain-invariant features. The fault diagnosis methods DCTLN, DATN, PSADAN, and EBATN that introduce adversarial learning mechanisms are significantly superior to DAN in terms of cross-domain fault diagnosis. Finally, compared with the three state-of-the-art DTL methods, the EBATN model proposed in this article exhibits significant advantages in the cross-domain fault diagnosis tasks on mechanical systems. The specific reasons are summarized as follows. First, a feature extractor fusing CNN and GRU is designed to adaptively learn the spatio-temporal feature representations, thereby deeply mining the comprehensive structural information contained in the raw data samples. Then, conditional entropy is introduced to construct an unsupervised loss according to the entropy minimization principle, which further enhances the recognition capability of the classifier for the target domain data samples. Furthermore, an energy discriminator is developed to drive the adversarial learning procedure of the whole model. This energy discriminator not only avoids the defects of the probability-based domain discriminators, including their slow convergence speed, unstable convergence processes, and mode collapse problems but also promotes the acquisition of domain-invariant features.

TABLE IV COMPARISON RESULTS ON MECHANICAL SYSTEMS   

<table><tr><td rowspan="2">Method</td><td colspan="2">CWRU</td><td colspan="2">PU</td></tr><tr><td>Accuracy</td><td>Training Time</td><td>Accuracy</td><td>Training Time</td></tr><tr><td>WDCNN[14]</td><td>93.46%</td><td>22.94s</td><td>74.43%</td><td>77.13s</td></tr><tr><td>DAN [33]</td><td>98.13%</td><td>82.96s</td><td>79.13%</td><td>146.57s</td></tr><tr><td>DCTLN[18]</td><td>95.94%</td><td>74.62s</td><td>80.63%</td><td>167.05s</td></tr><tr><td>DATN [24]</td><td>98.16%</td><td>40.14s</td><td>81.27%</td><td>106.86s</td></tr><tr><td>PSADAN [20]</td><td>99.83%</td><td>51.41s</td><td>83.42%</td><td>142.24s</td></tr><tr><td>EBATN</td><td>100%</td><td>31.39s</td><td>95.93%</td><td>100.33s</td></tr></table>

![](images/5d844c15ee5812d7a5dc6c33b7dd9bd37927258ccb3c732045ca3858be6f284a.jpg)  
Fig. 7. Confusion matrices produced by EBATN in Case 1.

To visualize the validity of the domain-invariant features extracted by various methods, the $t$ -distributed stochastic neighbor embedding (t-SNE) technique is used to map numerous features into 3-D space. The visualization results obtained for the cross-domain task PT10 on the PU dataset are shown in Fig. 8 as an example. The features obtained by the above methods are more clustered compared with the raw data samples, which demonstrates that adversarial transfer learning is effective for cross-domain fault diagnosis tasks. In comparison to features extracted by the comparison methods with various degrees of overlap, the domain-invariant features learned by EBATN can clearly separate all the fault classes. Therefore, it is only natural that the EBATN model proposed in this article performs best in the cross-domain fault diagnosis tasks.

![](images/0019c0ce406d0e815942b5eba9775c2bd45de69e70fc331da10548ab2199222e.jpg)  
Fig. 8. Visualizations of the cross-domain fault diagnosis task PT10. (a) Raw data. (b) WDCNN features. (c) DAN features. (d) DCTLN features. (e) DATN features. (f) PSANAN features. (g) EBATN features.

# B. Case 2: Electronic Systems

1) Data Description: With the continuous development of the ship propulsion technology, the water jet propulsion devices have emerged as popular propulsion equipment. An amplifier board circuit system (ABCS) is a central signal conditioning unit of a water jet propulsion device. Because of their exposure to high temperature and humidity, ABCS is prone to soft faults with component degradation. Therefore, ABCS, whose schematic is shown in Fig. 9, is selected as the actual experimental object for the cross-domain fault diagnosis task conducted on an electrical system. The tolerances of the resistors and capacitors, the allowable ranges in the component processing steps, are $5 \%$ and $10 \%$ , respectively. $\mathrm { C _ { 1 } }$ , $\mathrm { C } _ { 2 }$ , $\mathrm { R } _ { 4 }$ , ${ \mathrm { R } } _ { 5 }$ , and $\mathrm { R } _ { 1 6 }$ are sensitive components. The circuit system contains one healthy state and ten fault states from $\mathrm { C } _ { 1 } \uparrow$ to $\mathrm { R } _ { 1 6 } \downarrow$ , where $\uparrow$ and $\downarrow$ indicate exceeding or falling below the nominal value of the component, respectively.

![](images/80526697a69f18b492747578b0eb239a0fa0b6b363dffadaada13fa9f0db6a4d.jpg)  
Fig. 9. Schematic of the ABCS.

TABLE VINFORMATION ABOUT THE OPERATING CONDITIONS IN CASE 2  

<table><tr><td>Operating condition</td><td>Description</td></tr><tr><td>AA</td><td>Fault Degree 20%</td></tr><tr><td>AB</td><td>Fault Degree 30%</td></tr><tr><td>ABCS AC</td><td>Fault Degree 40%</td></tr><tr><td>AD</td><td>Fault Degree 50%</td></tr><tr><td>AE</td><td>Fault Degree 20%-50%</td></tr></table>

![](images/9c485ce13b826337d728cff5a8f44c6a2c4e701000bf6f97855eb02df881df21.jpg)  
Fig. 10. Actual experimental platform.

The excitation of the circuit system is a $1 0 \mathrm { - } \mu \mathrm { s }$ pulse signal of 5-V amplitude with abundant frequency components. The output is chosen as the signal acquisition node, and the sampling frequency is set to $5 \ \mathrm { M H z }$ . The actual experimental platform is presented in Fig. 10. The fault degree indicates the magnitude of the component deviation from the nominal value, which ranges from $20 \%$ to $50 \%$ . Since different environmental stresses result in various fault degrees, the operating conditions of the electronic system are considered as shown in Table V. The operating conditions AA-AD include 1540 training samples and 660 test samples, while the operating condition AE contains 2200 test data. The cross-domain fault diagnosis tasks AT1, AT2, AT3, and AT4 of the electronic system represent that the data samples of AA, AB, AC, and AD are used to diagnose the data samples of AE, respectively.

2) Experimental Parameter Settings: In Case 2, Optuna is also applied to optimize the hyperparameters of CCSAE. The search range and the optimization results of hyperparameters are displayed in Table VI.

3) Results and Analysis: The same comparison methods as those used in Section III-A are selected in this section. The comparison results the of cross-domain fault diagnosis tasks performed on ABCS are shown in Fig. 11. Furthermore, the average comparison results of the cross-domain fault diagnosis tasks on electronic systems are presented in Table VII. The performance of EBATN is also superior to that of other methods, which further supports the notion that the proposed model is equally advantageous in the cross-domain fault diagnosis scenarios involving electrical systems. Fig. 12 demonstrates the confusion matrices produced by EBATN under the different cross-domain diagnosis tasks on ABCS. It is observed that EBATN can accurately identify most fault classes.

TABLE VI HYPERPARAMETER OPTIMIZATION RESULTS IN CASE 2   

<table><tr><td>Hyperparameter</td><td>Search range</td><td>ABCS</td></tr><tr><td>Large convolutional kernel size</td><td>{32,64,128,256}</td><td>256</td></tr><tr><td>Large convolutional kernel number</td><td>{10,30,50,70,90}</td><td>70</td></tr><tr><td>Small convolutional kernel size</td><td>{3,5,8,16}</td><td>3</td></tr><tr><td>Small convolutional kernel number</td><td>{10,30,50,70,90}</td><td>50</td></tr><tr><td>m</td><td>[1,20]</td><td>9.753</td></tr><tr><td>入m</td><td>[0.001,10]</td><td>0.209</td></tr><tr><td>入d</td><td>[0.001,10]</td><td>1.157</td></tr></table>

![](images/76f2885b100fc87db51a112d31979d6ffb12d1a019ab80bbf1f7b879e9a412d1.jpg)  
Fig. 11. Comparison results on ABCS.

![](images/77078acbc14aabffcaa34b83b5b8b890f6686718e9f12f2252aca65b158dd028.jpg)  
Fig. 12. Confusion matrices produced by EBATN in Case 2.

TABLE VII COMPARISON RESULTS ON ELECTRONIC SYSTEM   

<table><tr><td rowspan="2">Method</td><td colspan="2">ABCS</td></tr><tr><td>Accuracy</td><td>Training Time</td></tr><tr><td>WDCNN[14]</td><td>73.64%</td><td>62.24s</td></tr><tr><td>DAN [33]</td><td>88.46%</td><td>108.04s</td></tr><tr><td>DCTLN[18]</td><td>86.16%</td><td>127.62s</td></tr><tr><td>DATN [24]</td><td>76.75%</td><td>83.57s</td></tr><tr><td>PSADAN [20]</td><td>82.55%</td><td>86.84s</td></tr><tr><td>EBATN</td><td>99.15%</td><td>75.59s</td></tr></table>

Specifically, the same conclusions as those in Section III-A can be obtained by observing the comparison results. The transfer learning technique and the adversarial learning technique facilitate the efficient accomplishment of the cross-domain fault diagnosis tasks. Moreover, the results in Fig. 11 further demonstrate that the proposed method is highly advantageous in terms of diagnosing the cross-domain faults of electronic systems.

# C. Ablation Experiments

To further verify the innovation of EBATN, the ablation experiments are also conducted on the cross-domain fault diagnosis tasks involving electro-mechanical systems. The results of the ablation experiments conducted for the cross-domain fault diagnosis tasks PT10 and AT4 are shown in Fig. 13. The $x$ -axis represents network models conducted for different ablation conditions, where A denotes a complete EBATN, B indicates a network that replaces the spatio-temporal feature extractor with an FC feature extractor, C is a network that removes the unsupervised loss in the target domain from the optimization objective, D denotes a network without the discrepancy metric module, and E is a network that uses a probability-based discriminator to drive the adversarial learning process. The $y$ -axis indicates the cross-domain fault identification accuracy. By comparing the accuracy of A and B, it is evident that the spatio-temporal feature extractor constructed in this article can capture the essential information of electro-mechanical systems. When the unsupervised loss is excluded, the accuracy drops by $9 . 7 4 \%$ and $2 . 5 2 \%$ for PT10 and AT4, respectively. The results of A and C also demonstrate the significance of the discrepancy metric module for obtaining domain-invariant features. Furthermore, in comparison to that of EBATN with the energy discriminator, the accuracy obtained by the network with the probability-based discriminator decreases to $8 2 . 4 6 \%$ in PT10 and $9 2 . 3 7 \%$ in AT4, which indicates that the energy discriminator provides an essential contribution to EBATN in addressing cross-domain fault diagnosis. The results of ablation experiments demonstrate the effectiveness of the proposed innovation for the cross-domain fault diagnosis tasks involving electro-mechanical systems.

# IV. CONCLUSION

To address the challenge of cross-domain fault diagnosis caused by the variable operating conditions of electro-mechanical systems, an EBATN is proposed to reduce the distribution differences between different domain features, which contains a state recognition module, a discrepancy metric module, and a domain discrimination module. The feature extractor of the state recognition module fuses a CNN and a GRU to provide effective spatio-temporal feature representations. Conditional entropy is introduced to construct an unsupervised loss according to the entropy minimization principle, thereby improving the recognition capability of the classifier for data samples in the target domain. To achieve feature distribution alignment, MMD is introduced to measure the distribution differences between the source domain features and the target domain features in the discrepancy metric module. Moreover, an energy discriminator using a flexible energy function instead of an explicit probability calculation is developed to effectively drive the adversarial learning of the whole model. Two bearing datasets and one circuit dataset from different test platforms are investigated to verify the merits of proposed model under variable operating conditions of electro-mechanical systems. The experimental results indicate that the model outperforms other state-of-the-art methods with an average accuracy of $100 \%$ on the CWRU bearing dataset, $9 5 . 9 3 \%$ on the PU bearing dataset, and $9 9 . 1 5 \%$ on ABCS. Therefore, this cross-domain fault diagnosis model provides a promising solution for improving the reliability and security of electro-mechanical systems.

![](images/746d34b8c69ec7447e38b52c042379723297e45fafdd31f433fada660454e845.jpg)  
Fig. 13. Results of ablation experiments. (a) PT10. (b) AT4.

# ACKNOWLEDGMENT

The authors would like to thank the editors and the reviewers for their helpful comments.

# REFERENCES

[1] X. Li, W. Zhang, Q. Ding, and X. Li, “Diagnosing rotating machines with weakly supervised data using deep transfer learning,” IEEE Trans. Ind. Informat., vol. 16, no. 3, pp. 1688–1697, Jul. 2020.   
[2] J. Li, R. Huang, G. He, Y. Liao, Z. Wang, and W. Li, “A two-stage transfer adversarial network for intelligent fault diagnosis of rotating machinery with multiple new faults,” IEEE/ASME Trans. Mechatronics, vol. 26, no. 3, pp. 1591–1601, Jun. 2021.   
[3] S. Yang, X. Kong, Q. Wang, Z. Li, H. Cheng, and L. Yu, “A multi-source ensemble domain adaptation method for rotary machine fault diagnosis,” Measurement, vol. 186, Dec. 2021, Art. no. 110213.   
[4] W. Li, Z. Chen, and G. He, “A novel weighted adversarial transfer network for partial domain fault diagnosis of machinery,” IEEE Trans. Ind. Informat., vol. 17, no. 3, pp. 1753–1762, Mar. 2021.   
[5] W. Zhang, X. Li, H. Ma, Z. Luo, and X. Li, “Open-set domain adaptation in machinery fault diagnostics using instance-level weighted adversarial learning,” IEEE Trans. Ind. Informat., vol. 17, no. 1, pp. 7445–7455, Nov. 2021. Dec. 2021. [7] T. Gao, J. Yang, and S. Jiang, “A novel incipient fault diagnosis method for analog circuits based on GMKL-SVM and wavelet fusion features,” IEEE Trans. Instrum. Meas., vol. 70, 2021, Art. no. 3502315. [8] L. Feng and C. Zhao, “Fault description based attribute transfer for zerosample industrial fault diagnosis,” IEEE Trans. Ind. Informat., vol. 17, no. 3, pp. 1852–1862, Mar. 2021. [9] H. Shao, M. Xia, G. Han, Y. Zhang, and J. Wan, “Intelligent fault diagnosis of rotor-bearing system under varying working conditions with modified transfer convolutional neural network and thermal images,” IEEE Trans. Ind. Informat., vol. 17, no. 5, pp. 3488–3496, May 2021.   
[10] Y. Shi, A. Deng, X. Ding, S. Zhang, S. Xu, and J. Li, “Multisource domain factorization network for cross-domain fault diagnosis of rotating machinery: An unsupervised multisource domain adaptation method,” Mech. Syst. Signal Process., vol. 164, Feb. 2022, Art. no. 108219.   
[11] D. Shi, Y. Ye, M. Gillwald, and M. Hecht, “Robustness enhancement of machine fault diagnostic models for railway applications through data augmentation,” Mech. Syst. Signal Process., vol. 164, Feb. 2022, Art. no. 108217.   
[12] D. She, M. Jia, and M. G. Pecht, “Weighted entropy minimization based deep conditional adversarial diagnosis approach under variable working conditions,” IEEE/ASME Trans. Mechatronics, vol. 26, no. 5, pp. 2440–2450, Oct. 2021.   
[13] T. Gao, J. Yang, and S. Jiang, “A novel fault diagnosis method for analog circuits with noise immunity and generalization ability,” Neural Comput. Appl., vol. 33, no. 16, pp. 10537–10550, Aug. 2021.   
[14] W. Zhang, G. Peng, C. Li, Y. Chen, and Z. Zhang, “A new deep learning model for fault diagnosis with good anti-noise and domain adaptation ability on raw vibration signals,” Sensors, vol. 17, no. 2, p. 425, Jan. 2017.   
[15] W. Li, R. Huang, J. Li, and Y. Liao, “A perspective survey on deep transfer learning for fault diagnosis in industrial scenarios: Theories, applications and challenges,” Mech. Syst. Signal Process., vol. 167, Mar. 2022, Art. no. 108487.   
[16] M. Sun, H. Wang, P. Liu, S. Huang, P. Wang, and J. Meng, “Stack autoencoder transfer learning algorithm for bearing fault diagnosis based on class separation and domain fusion,” IEEE Trans. Ind. Electron., vol. 69, no. 3, pp. 3047–3058, Mar. 2022.   
[17] H. Chen et al., “Majorities help minorities: Hierarchical structure guided transfer learning for few-shot fault recognition,” Pattern Recognit., vol. 123, Mar. 2022, Art. no. 108383.   
[18] L. Guo, Y. Lei, S. Xing, T. Yan, and N. Li, “Deep convolutional transfer learning network: A new method for intelligent fault diagnosis of machines with unlabeled data,” IEEE Trans. Ind. Electron., vol. 66, no. 9, pp. 7316–7325, Sep. 2019.   
[19] Y. Xia and Y. Xu, “A transferrable data-driven method for IGBT opencircuit fault diagnosis in three-phase inverters,” IEEE Trans. Power Electron., vol. 36, no. 12, pp. 13478–13488, Dec. 2021.   
[20] Y. Qin, Q. Yao, Y. Wang, and Y. Mao, “Parameter sharing adversarial domain adaptation networks for fault transfer diagnosis of planetary gearboxes,” Mech. Syst. Signal Process., vol. 160, Nov. 2021, Art. no. 107936.   
[21] J. Chen, W. Hu, D. Cao, M. Zhang, Q. Huang, and Z. Chen, “Gaussian process kernel transfer enabled method for electric machines intelligent faults detection with limited samples,” IEEE Trans. Energy Convers., vol. 36, no. 4, pp. 3481–3490, Dec. 2021.   
[22] Z. Deng, Z. Wang, Z. Tang, K. Huang, and H. Zhu, “A deep transfer learning method based on stacked autoencoder for crossdomain fault diagnosis,” Appl. Math. Comput., vol. 408, Nov. 2021, Art. no. 126318.   
[23] S. Maurya, V. Singh, N. K. Verma, and C. K. Mechefske, “Conditionbased monitoring in variable machine running conditions using low-level knowledge transfer with DNN,” IEEE Trans. Autom. Sci. Eng., vol. 18, no. 4, pp. 1983–1997, Oct. 2021.   
[24] Z. Chen, G. He, J. Li, Y. Liao, K. Gryllias, and W. Li, “Domain adversarial transfer network for cross-domain fault diagnosis of rotary machinery,” IEEE Trans. Instrum. Meas., vol. 69, no. 11, pp. 8702–8712, Nov. 2020.   
[25] Y. Ding, J. Zhuang, P. Ding, and M. Jia, “Self-supervised pretraining via contrast learning for intelligent incipient fault detection of bearings,” Rel. Eng. Syst. Saf., vol. 218, Feb. 2022, Art. no. 108126.   
[26] C. Yang, M. Jia, Z. Li, and M. Gabbouj, “Enhanced hierarchical symbolic dynamic entropy and maximum mean and covariance discrepancy-based transfer joint matching with welsh loss for intelligent cross-domain bearing health monitoring,” Mech. Syst. Signal Process., vol. 165, Feb. 2022, Art. no. 108343.   
[27] L. Wen, X. Li, and L. Gao, “A transfer convolutional neural network for fault diagnosis based on ResNet-50,” Neural Comput. Appl., vol. 32, no. 10, pp. 6111–6124, May 2020.   
[28] O. Ojo, H. Lang, Y. Kim, X. Hu, B. Mu, and X. Lin, “A neural network based method for thermal fault detection in lithium-ion batteries,” IEEE Trans. Ind. Electron., vol. 68, no. 5, pp. 4068–4078, May 2021.   
[29] J. Zhao, M. Mathieu, and Y. LeCun, “Energy-based generative adversarial networks,” in Proc. 5th Int. Conf. Learn. Represent., Apr. 2017.   
[30] Z. Cao, M. Long, J. Wang, and M. I. Jordan, “Partial transfer learning with selective adversarial networks,” in Proc. CVPR, Jun. 2018, pp. 2724–2732.   
[31] X. Li and W. Zhang, “Deep learning-based partial domain adaptation method on intelligent machinery fault diagnostics,” IEEE Trans. Ind. Electron., vol. 68, no. 5, pp. 4351–4361, May 2021.   
[32] Z. Zhao et al., “Deep learning algorithms for rotating machinery intelligent diagnosis: An open source benchmark study,” ISA Trans., vol. 107, pp. 224–255, Dec. 2020.   
[33] J. Sun, C. Yan, and J. Wen, “Intelligent bearing fault diagnosis method combining compressed data acquisition and deep learning,” IEEE Trans. Instrum. Meas., vol. 67, no. 1, pp. 185–195, Jan. 2018.   
[34] T. Akiba, S. Sano, T. Yanase, T. Ohta, and M. Koyama, “Optuna: A next-generation hyperparameter optimization framework,” in Proc. 25th ACM SIGKDD Int. Conf. Knowl. Discovery Data Mining, Aug. 2019, pp. 2623–2631.

Jingli Yang (Member, IEEE) was born in 1984. He received the Ph.D. degree from the Harbin Institute of Technology, Harbin, China, in 2013.

![](images/3e007eab94dc65ecb9ee7562507fb7e039eb1cedddf9fc490338490c73a6252f.jpg)

He is currently an Assistant Professor with the School of Electronic and Information Engineering, Harbin Institute of Technology. His research interests include network measurement, network communication, and fault diagnosis.

![](images/e2ba94cb58cbb99b59a5255f8b9275d3d8ff7a6898a207fb194e6faf43ccbd91.jpg)

Tianyu Gao (Student Member, IEEE) was born in 1994. He received the M.Sc. degree from the Harbin Institute of Technology, Harbin, China, in 2018, where he is currently pursuing the Ph.D. degree.

His research interests include fault diagnosis of analog circuits, incipient fault diagnosis, and prognostics of rotating machinery.

![](images/115c1f5465f12f645d57293f461ea9601dcc88b0daefff0bbe74c312598e0280.jpg)

Shouda Jiang received the Ph.D. degree in instrument science and technology from the Harbin Institute of Technology, Harbin, China, in 2003.

He is currently a Professor with the School of Electronic and Information Engineering, Harbin Institute of Technology. His research interests include automatic test and control technology, fault diagnosis technology, and digital signal processing.
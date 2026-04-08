# Research on Bearing Cross-domain Fault Diagnosis Based on Invariant Subspace Learning with Tensor Alignment

# Zexi Luo

Jiawei Gu   
Aviation Key Laboratory of   
Science and Technology on   
Fault Diagnosis and Health   
Management   
AVIC Shanghai Aero   
Measurement-Controlling   
Research Institute   
Shanghai, China   
Aviation Key Laboratory of   
Science and Technology on   
Fault Diagnosis and Health   
Management   
AVIC Shanghai Aero   
Measurement-Controlling   
Research Institute   
Shanghai, China   
Jinglin Wang   
Aviation Key Laboratory of   
Science and Technology on   
Fault Diagnosis and Health   
Management   
AVIC Shanghai Aero   
Measurement-Controlling   
Research Institute   
Shanghai, China   
Yong Shen   
Aviation Key Laboratory of   
Science and Technology on   
Fault Diagnosis and Health   
Management   
AVIC Shanghai Aero   
Measurement-Controlling   
Research Institute   
Shanghai, China

Abstract—Rolling bearings are very important in the research of fault diagnosis of rotating machinery. With the continuous development of big data technology, fault diagnosis has ushered in a data-driven era. This paper starts with high-dimensional rolling bearing fault data and proposes a tensor invariant subspace learning technique (TAISL). By converting the vibration signal formula into a third-order tensor in order to directly adapt the source domain and target domain in the case of tensor representation, the TAISL method is introduced into the tensor representation method to narrow the distance between the source domain and the target domain and then the 2DCNN method is used to identify bearing faults. Through experiments under various conditions, the proposed method was fully verified. The results show that the proposed method can effectively shorten the distance between different distributions reduce noise interference, and effectively classify fault samples even when the data distribution is inconsistent and the data dimension is high.

Keywords—fault diagnosis, rolling element bearings, tensor representation, intelligent fault diagnosis

# I. INTRODUCTION

In the past decades, research on intelligent fault diagnosis has been greatly developed. These studies have gone through four stages:(1)intelligent fault diagnosis based on classical machine learning; (2)intelligent fault diagnosis based on deep learning; (3)intelligent fault diagnosis based on classical transfer learning; (4)intelligent fault diagnosis based on deep transfer learning.

In the first stage, a novel intelligent fault diagnosis method for roller bearings based on the affinity propagation clustering algorithm and the adaptive feature selection technique has been developed in [1]. The multidimensional de-noising techniques of rotating machinery based on the tensor factorization have been developed to extract single and multiple fault features by Hu et al. in [2] and [3]. A new data preprocessing method is proposed in [4] to obtain the training data. A novel noise utilization method based on ensemble noise-reconstructed empirical mode decomposition was proposed to ameliorate the mode mixing and denoise the intrinsic mode functions in [5]. [6] proposed an enhanced complementary empirical mode decomposition with adaptive noise method to determine the optimal amplitude of added white noise.

In the second stage, a hierarchical network was utilized to collect deep belief networks by layer for the hierarchical identification of the mechanical system [7]. A deep learning based approach pre-processes sensor signals using short time Fourier transform was developed in [8] to detect bearing fault. A deep normalized convolutional neural network framework was presented to detect imbalanced fault of machinery in [9].

In the third stage, a singular value decomposition based transfer learning was adopted to identify bearing faults in [10]. An improved joint distribution adaptation transfer learning has been proposed in [11] to comprehensively align both the marginal and conditional distributions of datasets.

In the last stage, Based on the newly developed deep transfer learning method, a deep convolutional transfer learning network has been proposed in [12]. Moreover, a convolutional adaptation network transfer learning has been proposed by Yang et al. [13].

Intelligent fault diagnosis technology already has a relatively mature theory but this theory relies on an important precondition: the distribution of training data and test data are the same. The effect of the case in reference [1,2] is very significant. At the same time ˈ fault diagnosis technology based on deep learning does not require prior knowledge, which makes relevant research increasingly concentrated [3,4]. A novel model based on deep learning was built for bearing fault diagnosis in [5]. A multiscale coarse-grained layer was implanted in CNN method in [6]. A multivariate encoder information based convolutional neural network (MEI-CNN) was proposed in [7]. A new domain adaptation method was proposed in [8] for bearing fault diagnosis.

Through the above literature review, we can find that the above studies are based on an assumption: the data distribution of the training set and the test set are consistent this assumption is too ideal, and it is impossible to appear in real practical applications. When the equipment load is different the parts are different, the working conditions are different, etc., the corresponding data distribution is also different. The above method is not enough when the data distribution is inconsistent [9]. Based on this research pain point, some researchers have tried to use domain adaptive (DA) methods to solve the inconsistent data distribution. DA techniques have been developed [10]. The research process of DA technology has been visually shown in Fig. 1.

The knowledge transfer process of the DA algorithm is formed by learning two subspaces of different domains, and has been successfully applied in [11,12]. However, through the above literature, we can also see that the existing fault diagnosis methods based on transfer learning all start from vector data. which is somewhat ineffective for the current fault diagnosis research under high-dimensional data [13].

In light of the shortcomings of the existing models, we developed a novel framework for intelligent fault diagnosis of rotating machine based on extending non-parametric transfer learning. Figure 1 depicts a brief comparison of the proposed method with the existing transfer learning methods. TAISL was developed based on the transfer learning method and nonparametric learning, and is still a transfer learning method in essence, which can effectively solve the data shortage and time-consuming problems of deep learning. TAISL also improves the domain adaptive algorithm without the need for model selection and hyper parameter adjustment, which well solves the cumbersome process of deep transfer learning, classical machine learning and transfer learning algorithms. It can be found that the proposed method has the advantages of those existing learning algorithms and effectively reduces the drawbacks and raises classification accuracy. The differences between the existing methods and TAISL are explained in detail as follows:

(1) TAISL includes intra-domain learning and transfer classifier modules. By exploiting intra-domain structures, the transfer features are extracted by intradomain alignment and transfer classifier is trained by intra-domain programming in TAISL method. In the intra-domain learning, non-parametric learning can freely train the objective function of the features in the domain. Unlike parameter learning, it is indispensable to set up a specific objective function to train, since different datasets require different models to achieve better training results. This advantage of intra-domain learning greatly improves the efficiency of fault diagnosis and makes it more adaptable on different datasets.

(2) The essence of TAISL is still a transfer learning algorithm, so it can greatly alleviate the dilemma of insufficient data in real situations. At the same time, this method can effectively avoid the common problems of negative transfer by using intra-domain alignment and transfer classifiers.

To alleviate these problems, a novel domain adaptation method named TAISL is proposed for applicable to tensors. The main part of TAISL is a neoteric improved non-parametric intra-domain programming classifier. At the same time, the intra-domain alignment method is adopted to enable improved intra-domain programming, which learn judgmental crossdomain information from domains. The procedure of TAISL is shown in Figure 1 . At the level of domain distribution, the common settings of domain distribution was adopted by us.

![](images/8d629cda552577c67c1af3602fe9934ea0bf633af508878fa8f0976a81a2c06d.jpg)  
Fig. 1. Illustrations for domain adaptation and shift.

The rest of this paper is structured as follows. The explored domain adaptation method and joint optimization of this approach are showed in Section II. The experiments are conducted to validate the developed method in Section III. The conclusions are drawn in Section IV.

# II. THE EXPLORED APPROACH

# A. TAISL

Provided that $s$ and $\tau$ share an underlying tensor subspace $\mathcal { P } = \left\{ P ^ { ( k ) } \right\} _ { k = 1 , . . . , K } P ^ { ( k ) } \in \mathbb { R } ^ { n _ { k } \times d _ { k } }$ , on the basis of Tucker decomposition, seeking $\mathcal { P }$ is equivalent to solve the following optimization problem as [10]

$$
\begin{array} { r l } & { \operatorname* { m i n } _ { \mathcal { P } , \mathcal { C } _ { s } , \mathcal { C } _ { t } } \left\| \mathcal { X } _ { s } - \big [ [ \mathcal { C } _ { s } ; \mathcal { P } ] \big ] \right\| _ { F } ^ { 2 } + \left\| \mathcal { X } _ { t } - \big [ [ \mathcal { C } _ { t } ; \mathcal { P } ] \big ] \right\| _ { F } ^ { 2 } } \\ & { \qquad \mathrm { s . t . ~ } \forall k , \mathbf { P } ^ { ( k ) T } \mathbf { P } ^ { ( k ) } = \mathbf { I } } \end{array}
$$

where $\mathcal { C } _ { s }$ and $\mathcal { C } _ { t }$ represent the tensor subspace representation of $\mathcal { X } _ { s }$ and $\mathcal { X } _ { t }$ , separately. I is an identity matrix with appropriate size. Here $\mathcal { P }$ is the invariant tensor subspace.

# III. EXPERIMENTAL VALIDATION

# A. Dataset

The power transmission system of the test rig is a two-stage parallel bearing gearbox supported by rolling bearings, consisting of a two-stage planetary gearbox and a programmable magnetic powder brake. The two-stage parallel shaft gearbox is the target gearbox. The whole system is driven by a 3HP motor. The experimental gear is mounted on the input shaft of the target gearbox and the motor. The VQ signal acquisition system (including the host computer, data acquisition card and data acquisition instrument) is mounted on the target gearbox. Piezoelectric vibration acceleration sensor collects vibration data in the gearbox.

![](images/cdc19359cee06520b3082524b40263930e4cc32eb0062fc39b8f584597c03ce2.jpg)  
Fig. 2 Gearing test rig of WTDS

There are four types of faults in the experimental gear, namely Missing Teeth(MT), Chipped Teeth(BT), Root Crack(CK) and Surface Abrasion(SA). Set the speed of input shaft to $1 7 8 8 ~ \mathrm { r / m i n }$ . Aside from this, the rotation frequency of the four faults are $9 . 8 7 \mathrm { H z }$ , $1 9 . 8 4 \mathrm { H z }$ , $2 9 . 8 \mathrm { H z }$ , $3 9 . 8 \mathrm { H z }$ , separately. These four rotation frequency correspond to the four working conditions of C0, C1, C2 and C3 respectively. Thus, four gear conditions are conducted to illustrate the effectiveness of the presented TAISL.

![](images/d4b4da66987f282510be4737cc54b24fa3367d58bdddce172b806ded9a21d76c.jpg)  
Fig. 3 The t-SNE visualization of features in Dataset

# B. Experimental results analysis

The specific parameters of the comparison method in Case 2 follow the settings in Case 1. The results of classification accuracy of gearing under four rotation frequency using five methods are drawn in Table 5., which is clearly to find that the traditional machine learning method has the worst effect on cross-domain intelligent fault diagnosis, and the deep transfer learning method maintains the advantage. Figure 11 shows a more intuitive comparison of the TAISL method with other methods. It can be seen that TAISL has the best performance in comparison with other methods. Its average classification accuracy is higher than DAN.

The results of classification accuracy of bearing with three fault sizes under four motor loads using five methods are shown in Figures 3, 4, 5. It can be clearly found that the traditional machine learning method has the lowest accuracy. As can be seen in Tables 3 and 4, the accuracy using KNN only $7 9 . 4 4 \%$ , while its operating cost is relatively low, which shows that traditional machine learning methods are not practically effective for fault diagnosis under variable conditions. The classification accuracy of the TCA algorithm is significantly higher than that of the KNN algorithm. The difference between the two values is close to $10 \%$ . Simultaneously, because its internal structure is relatively simple, the running time is not much different from the KNN algorithm. The classification accuracy of CNN network is also greatly improved compared to KNN, which is almost the same as TCA. However, the running time is five times that of KNN and TCA due to the complex structure of the deep learning network. Compared with the previous three methods, the DAN algorithm has the higher classification accuracy and the longest running time of the program. Finally, we can find that the classification accuracy of our proposed TAISL method is the highest among all methods, and its operation cost is also the lowest due to the very concise model.

![](images/7f7e9a0e99ca5c39c252d6cc899294d6082ef3480e5dac565bb47af303bba221.jpg)  
Fig. 4 The results of classification accuracy of bearing with a defect size of 0.007 inches.

![](images/46373466b7984af2ffce2babcec740c503e71e3ce55ccf5871835357f611b605.jpg)

![](images/e08cffc34220b894a92072975f5eb9499a590cf7e1a96c3b69f3d47683dc957d.jpg)  
Fig. 5 The results of classification accuracy of bearing with a defect size of 0.014 inches.   
Fig. 6 The results of classification accuracy of bearing with a defect size of 0.021 inches.

As mentioned above, KNN stands for traditional machine learning method, TCA stands for domain adaptive method, CNN stands for deep learning method, and DAN stands for deep transfer method. All the above results show that the proposed TAISL method has better classification accuracy and lower computational cost than the deep transfer learning method, which is impossible to achieve by other methods.

In order to more intuitively observe the influence of various methods on the data in the source and target domains in Dataset, the t-SNE method would be adopted, which can reduce the dimensions of high-dimensional features to two dimensions and visualize them. Figure 2 indicates the impact of various methods on features in different domains. Traditional machine learning methods have the worst effect because they do not have domain-adaptive capabilities, so they are trained directly from the raw features. The deep learning methods also learn directly from the raw features, but its network structure has a feature extraction layer, which can reduce the distance between the source domain and the target domain to some extent. The domain adaptive methods can effectively reduce the distance between the source domain and the target domain. The deep transfer methods further reduce the distance. The proposed TAISL method in this paper has the best performance among several methods.

# IV. CONCLUSION

A novel intelligent framework for fault diagnosis of rotating machines under variable working conditions has been proposed based on TAISL, which is constituted by domain alignment and domain programming. The internal structure of TAISL method is simple and it can be used without parameter selection in practical applications. We have demonstrated the effectiveness of our proposed method through two cases where no labeled data are available in the target domain. Compared with traditional machine learning methods, deep learning methods, domain adaption methods and deep transfer methods, TAISL achieves the highest classification accuracy. TAISL has the best portability. Thus, the proposed method can be adopted to various working conditions. The computational cost of TAISL is even lower than that of traditional machine learning methods. The contributions of TAISL are summarized as follows:

(1) TAISL makes intelligent fault diagnosis easier to operate, thanks to its no need to adjust parameters and select models, which makes fault diagnosis more practical.   
(2) TAISL has a lower calculation cost, which makes intelligent fault diagnosis more widely applicable.   
(3) TAISL belongs to transfer learning, which enables fault diagnosis to perform better with a small amount of data .

# REFERENCES

[1] Y. Wang, Z. Wei, J. 260 Yang, “Feature trend extraction and adaptive density peaks search for intelligent fault diagnosis of machines,” IEEE Transactions on Industrial Informatics, vol. 15, no. 1, 2019, pp. 105–115.   
[2] Z. Wei, Y. Wang, S. He, J. Bao, “A novel intelligent method for bearing fault diagnosis based on anity propagation clustering and adaptive feature selection,” Knowledge Based Systems, vol. 116, 2017, pp. 1–12.   
[3] X. Li, W. Zhang, Q. Ding, “Cross-domain fault diagnosis of rolling element bearings using deep generative neural networks,” IEEE Transactions on Industrial Electronics, vol. 66, no. 7, 2019, pp. 5525– 5534.   
[4] D. T. Hoang, H. J. Kang, “A survey on deep learning based bearing fault diagnosis, ” Neurocomputing, vol. 335, 2019, pp. 327–335.   
[5] W. Zhang, C. Li, G. Peng, Y. Chen, Z. Zhang, “A deep convolutional neural network with new training methods for bearing fault diagnosis under noisy environment and different working load,” Mechanical Systems and Signal Processing, vol. 100, 2018, pp. 439–453.   
[6] G.Jiang,H.He,J.Yan,P.Xie,“Multiscale convolutional neural networks for fault diagnosisofwind turbine gearbox,”IEEE Transactions on Industrial Electronics,vol.66,no.4,2019,pp.3196- 3207.   
[7] J.Jiao,M.Zhao,J.Lin,J.Zhao,“A multivariate encoder information based convolutional neural network for intelligent fault diagnosis of planetary gearboxes,”KnowledgeBased Systems,vol.160,2018,pp. 237-250.   
[8] X.Li,W.Zhang,Q.Ding,J.-Q.Sun,“Multi-layer domain adaptation method for rolling bearing fault diagnosis”,Signal Processing,vol.157, 2019,pp.180-197.   
[9]L.Guo,Y.Lei,S.Xing,T.Yan,N.Li,“Deep convolutional transfer learning network:A new method for intelligent fault diagnosis of machineswith unlabeled data,”IEEE Transactions on Industrial Electronics,vol.66,no.9,2019,pp.7316-7325.   
[10] Z.C.Hao Lu,Lei Zhang,“When unsupervised domain adaptation meets tensorrepresentations,”2017 IEEE International Conferenceon ComputerVision(ICCV),2017,pp.599-608.   
[11]R.Aljundi,R.Emonet,D.Muselet,M.Sebban,“Landmarks-based kernelized subspace alignment for unsupervised domain adaptation,” 2015IEEE Conference on Computer Vision and Pattern Recognition (CVPR),2015,pp.56-63.   
[12]B.Fernando,A.Habrard,M.Sebban,T.Tuytelaars,“Unsupervised visual domain adaptation using subspace alignment,”2o13 IEEE International Conference on ComputerVision,2013,pp.2960-2967.   
[13]C.Hu,Y.Wang,“Multidimensional denoising ofrotatingmachine based ontensor factorization,”Mechanical Systems and Signal Processing,vol. 122,2019,pp.273–289.
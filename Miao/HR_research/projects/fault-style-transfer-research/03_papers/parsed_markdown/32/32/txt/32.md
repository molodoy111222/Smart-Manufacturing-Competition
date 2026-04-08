# Subspace-based domain adaptation for few-shot fault diagnosis

Ge Yu   
College of engineering   
Peking University   
Beijing, China   
2001111711@stu.pku.edu.cn Xi Zhang   
College of engineering Peking University Beijing, China   
xi.zhang@pku.edu.cn

Abstract—Recently, information and sensor technology develop rapidly, large industry has become a data-rich environment, which makes a thriving development and application in data driven fault diagnosis. However, these methods depend on the assumption that there are enough labeled samples to support the model establishment. Acquisition of enough data is extremely difficult in the real-world. The sparsity of samples limits the precision and intelligent level of fault diagnosis, which has spurred recent advances in few-shot learning. In this paper, we propose a new method, called subspace-based domain adaptation method (SUDA), to overcome the challenge of the few-shot fault diagnosis under unsupervised conditions. Our method is a mixture of general unsupervised learning and domain adaptation, which will align both global domain distribution and the finegrained information from various categories. The experiment results indicate that our method outperforms a series of baseline methods on the industrial fault diagnosis tasks of simulation and magnetic flux leakage (MFL) data across various limited data conditions.

Index Terms—subspace, domain adaptation, few-shot, fault diagnosis

# I. INTRODUCTION

Fault diagnosis is of great significance to the safe operation, equipment maintenance, reliability evaluation, economic guarantee and social benefits of modern industrial process [1]. Modern industrial process has the characteristics of large scale, high complexity and long running time. Once the faults in the production process are not detected and handled in time, the system may be down and cannot operate normally, resulting in accidents, economic losses, ecological damage and even casualties. In a high-speed rail fault accident, 40 people died, 172 people were injured and the economic loss was 193.7165 million yuan. The reason is that the defective ground train control equipment was struck by lightning, which caused the hit train to perceive the wrong red light signal and stop at a station [3]. Fault diagnosis has been applied to industrial production, transportation and other fields [2].

With intelligent fault diagnosis model booming, the sparsity of fault samples greatly limits the performance of intelligent fault diagnosis model. The reasons of sparsity are mainly divided into the following aspects. The real system in fault state is harmful to the machine. Compared with the normal data, the fault data is limited and difficult to obtain; data acquisition and calibration need a lot of cost investment; industrial conditions are complex and changeable, such as equipment differences, noise interference, which can not guarantee the isomorphism of the collected data; when the sudden catastrophic failure happens, only a little samples can be acquired before the system shutdown down. These phenomenons spur to the few-shot learning (FSL) aiming at distinguishing the failure attribute accurately under very limited data conditions [4]. Reducing the dependence of intelligent model on a large amount of samples is an urgent problem for industrial data fault diagnosis.

At present, an acceptable method to overcome the FSL problem is to find suitable auxiliary data and learn knowledge from them to complete the task of target data diagnosis. The existing methods are mainly divided into three aspects, data augmentation, deep module setting, and data alignment. The technology based on data augmentation is very popular. Its idea is to train the model by expanding the minimum available samples and generating more various samples, so as to ample the prior knowledge [5]. Usually,there are some means to enhance sample diversity, such as making noise, amplitude shifting, signal translation, time stretching and other means are used to increase the amount of data [6]. And Generative Adversarial Network (GAN) is introduced to produce alternative artificial data that are like the real data [7] [8]. Then, data enhancement only increases the richness and quantity of samples, without considering the similarity.

With the vigorous development of deep learning, especially CNNs great success in computer vision[9], many FSL studies began to turn their attention from non deep model to deep model. G. Koch et al. [10] took the lead in incorporating deep learning into the solution of FSL problem and proposed a Siamese CNN to learn category independent similarity measures on paired samples, which created a new time for FSL. Then, the subsequent FSL method makes full use of the advantages of deep network in feature representation and end-to-end model optimization from different angles, such as Matching Nets [11], Prototypical Nets [12], Relation Net [20], etc. However, the combination of deep network and industrial data is not as harmonious as CV field, so we still need to find a breakthrough in data for FSL.

![](images/b371f90d81ebfd16eb21eaf7f8aa78ccc8e8bd0dc30c0e675a0c08aa3b73e25f.jpg)  
Fig. 1. Compared different data alignment in domain apadation. All alignment can not be rigorous alignment.

Domain adaptation is to adapt knowledge from the source domain, where training data is abundant to the target domain, where training data is scarce. Usually, domain adaptation reduces the differences between distributions by metric learning. TCA [14] is proposed to reduced the different distribution in kernel Hilbert space reconstruction by minimizing migration MMD, which can learn kernel functions with the ability of data generalization outside samples. Joint distribution analysis (JDA) [22] method is proposed, which not only considers the migration distribution adaptation, but also considers the conditional distribution adaptation using pseudo tags, so as to improve the problem that TCA does not use domain labels. And some domain adaptation methods are proposed for better data alignment, such as SCA [23], GFK [17], DAN [18].

However the previous domain adaption methods mainly study global local alignment or conditional alignment, without considering the relationship between two subspaces in two domains (one subspace contains samples in the same class). As a result, not only all data in the source domain and the target domain will be confused, but also the discrimination structure will be confused.

In order to exploit subspace information from few-shot data, we proposed a subspace adaptation method(SUDA), which will align both global domain distributions and the fine-grained information from various categories, intuitively shown in Fig.1. First, SUDA uses Gaussian mixture model (GMM) to excavate the distribution of latent subspaces from incomplete data with Bayesian Information Criterion. Then, pseudo label generation method is proposed with target unsupervised learning, by the probability that the model predicts. Specially, a deep adaptation uses a new loss function-SMMD with frozen − f inetune − adaptation layers structure to obtain evalution results under fine-grained adaptation.

# II. METHODOLOGY

We define the few-shot diagnosis problem. Let $\mathcal { D } : \mathcal { D } =$ $\{ \mathcal { X } , P \}$ denotes a domain, where $\mathcal { X }$ is the sample space and $P$ is data distribution. $\ b { X } \in \mathbb { R } ^ { n \times d }$ , $d$ is the number of dimension and $n$ is the number of sample. $P ( X )$ and $P ( \mathcal { P } | X )$ denote the global distribution and the conditional distribution, respectively, where $\mathcal { V }$ is category space. Let $\mathcal { T } : \mathcal { T } = \{ \mathcal { V } , f ( x ) \}$ denotes a given task. Subscript $s / t$ denotes the source/target domain. Assuming $\mathcal { X } _ { s } = \mathcal { X } _ { t }$ , our goal is to improve the generalization performance of learning model $f _ { t } ( x )$ in the case of $\mathcal { D } _ { s } \neq \mathcal { D } _ { t }$ and $\mathcal { T } _ { s } \neq \mathcal { T } _ { t }$ . Learn mapping $\phi$ , so that it can explicitly align data and reduce distribution differences between domains. The framework of proposed method (SUDA) is shown in Fig.2.

# A. Subspace representation

In the previous work, in order to reduce the distribution of source domain and target domain and for the model can distinguish the samples from the source domain or target domain, global domain alignment $P _ { s } ( \phi ( X _ { s } ) ) \approx P _ { t } ( \phi ( X _ { t } ) )$ and conditional distribution alignment $P _ { s } ( \mathcal { V } _ { s } | \phi ( X _ { s } ) ) \approx P _ { t } ( \mathcal { V } _ { t } | \phi ( X _ { t } ) )$ are carried out. When some irrelevant data too close to be classified accurately, the alignment may lead to loss of credibility. We can align the distributions of global and local data synthetically.

We know that one category may include more fine-grained information, which means global and conditional alignment may not be enough. Therefore, a deeper exploration of data is needed. Gaussian mixture model (GMM) is introduced to excavate the distribution of latent subspaces due to its great ability of distributive approximation [19]. A labeled source domain $ { \mathcal { D } _ { s } } ~ = ~ \{ ( x _ { i } , y _ { i } ) \} _ { i = 1 } ^ { n _ { s } }$ and unlabeled target domain $\mathcal { D } _ { t } = \{ ( x _ { j } ) \} _ { j = 1 } ^ { n _ { t } }$ are given. $y _ { s } , y _ { t } \in \{ 1 , . . . , C \}$ and $C$ is the number of categories. We denote the $\mathcal { O }$ as the latent subspace contained fine-grained information, and $O _ { C }$ is the number of subspace of $c$ -th category. Subspace-based representation can be divided into the following steps.

• STEP1:Modeling of incomplete data.

Compared to $\{ ( x _ { i } , o _ { j } ) \} _ { i , j = 1 } ^ { o _ { c } }$ called complete data, $\{ x _ { i } \} _ { i = 1 } ^ { n }$ is called incomplete data. A subspace dependent random variable $O$ is introduced, which obeys an unknown distribution $\mathcal { Q }$ , i.e. probability $\alpha _ { o , i } = \mathcal { Q } ( O = k ) .$ , $k \in \{ 1 , . . . , o _ { c } \}$ . Global domain alignment is $\begin{array} { r } { p ( x ) \ = \ \sum p ( x | \mathcal { V } ) p ( \mathcal { V } ) } \end{array}$ . Now we can align $p ( x | o )$ , where $p ( x ) = \sum _ { \mathcal { V } } ( \sum _ { o } ^ { \mathcal { V } } p ( x | \mathcal { V } , o ) ) p ( \mathcal { V } , o )$ in source domain with label and $p ( x ) \overset { ^ { \backprime } } { = } \sum _ { o } p ( x | o ) p ( o )$ in target domain without label. Obviously, this considering subspace alignment is more fine-grained compared with global domain align while it avoids the influence of overfitting compared with each sample alignment. Specifically, The weighted sum of Gaussian distributions as the probability density function:

$$
p _ { \Theta } ( x ) = \sum _ { k } \alpha _ { k } \cdot \mathcal { N } ( x ; \mu _ { k } , \Sigma _ { k } )
$$

where $\Theta$ is the model parameter, $\Theta = \{ \alpha _ { k } , \mu _ { k } , \Sigma _ { k } \}$ . $\mu _ { k }$ denotes the $k$ -th prototype and $\Sigma _ { k }$ is the accordingly covariance matrix. To get the data structure $o$ , we use Expectation Maximum (EM) [20] to estimate model parameters of Gaussian Mixture Models (GMM) via data $X \{ x _ { k } \}$ .

![](images/2d29f659ad13d21f6fb33db562b233f09460260298f0d4a07dec0aa07aeac17e.jpg)  
Fig. 2. Training and evaluating procedure of the proposed SUDA. For network settings, the first two layers of the network are basically general features, called frozen layer, which are pre-trained through a large number of data from source domain, then f inetune layer operates according to target domain. Adaptation layer improves the network adapt ability to reduce the domain difference between the source domain and the target domain. On the basis of the original prediction loss of the network, the SMMD loss is added to calculate on the adaptation layer to reduce the domain difference.

• STEP2:Pseudo label generation

In the traditional pseudo label method [21], a threshold is usually given. When the probability that the model predicts that the sample belongs to a certain class exceeds the threshold, the corresponding pseudo label is pasted on the sample and used for training. Or, the class with the maximum probability predicted by the model is directly selected as the pseudo label, which is only roughly aligned. The source domain of SUDA uses the real label, and the output probability of the target domain using the network softmax activation layer is regard as the pseudo label. The pseudo label $w _ { i } ^ { o , c }$ measures the similarity with the subspace and the transmission cost between the source domain and the target domain.

$$
w _ { i } ^ { o , c } = \frac { p _ { i c } ( a c t i v a t i o n ) } { \sum _ { ( x _ { i } , y _ { j } ) \in \mathcal { D } _ { o , c } } p _ { i c } ( a c t i v a t i o n ) }
$$

# • STEP3:Selection of subspace

We segment the source domain for multiple subspaces using a Gaussian mixture model. Each subspace corresponds to a category. Here we adopt classical feature selection criterion: Bayesian Information Criterion (BIC) [22] to decide the numebr of components. We can obtain the $\nu$ by minimizing BIC.

# B. SMMD-loss fuction

Degree of similarity between domains depends upon the similarity metric function (SMMD) (4), which is an important component in deep network.

$$
\operatorname* { m i n } _ { \Psi } \frac { 1 } { n } \sum _ { i = 1 } ^ { n } J ( \Psi ( x _ { i } ) , y _ { i } ) + \rho \sum _ { C } \sum _ { \mathcal { O } } \mathcal { H } _ { \mathcal { T } _ { i } } ( \mathcal { D } _ { s } ^ { c , o } , \mathcal { D } _ { t } ^ { o } )
$$

The optimization objective of domain adaptation learner consists of two parts: loss function $J ( \cdot )$ and distribution distance $\mathcal { H } _ { T _ { i } }$ , which denotes layers for adaptation relied upon the similarity measure between target domain and source domain to find the most general information to refer. The above expectation is taken over target sample from task $\mathcal { T } _ { i }$ .

$$
\mathcal { H } _ { \mathcal { T } _ { i } } ( f _ { \Psi } ) = - \mathbb { E } _ { \{ x ^ { \mathrm { s } } _ { i } , x ^ { t } { } _ { j } \} \sim P _ { \mathcal { T } _ { i } } ( x ^ { t } { } _ { j } ) } \sum _ { n = 1 } ^ { N } \hat { y } _ { i , n } \log ( \hat { y } _ { i , n } )
$$

$$
B I C = - 2 \ln ( L ) + \nu l n ( m )
$$

where $L$ is the maximized value of the likelihood function for the estimated model and $m$ represents the number of sample. The number of subspace is decided by the target domain for specific application.

Learning can be divided into two steps: learning network parameters $\Psi$ and kernel weight of adaptation layer-SMMD.

By mapping two domains into the reproducing kernel Hilbert space(RKHS), SMMD empirically evaluates the distance between the means of instances from a source domain and a target domain:

$$
\begin{array} { l } { { d ^ { 2 } = \left\| \displaystyle \frac { 1 } { n _ { s } } \sum _ { i = 1 } ^ { n _ { s } } \phi ( x _ { i } ^ { s } W ) - \frac { 1 } { n _ { t } } \sum _ { j = 1 } ^ { n _ { s } } \phi ( x _ { j } ^ { t } W ) \right\| _ { \mathcal { H } } ^ { 2 } } } \\ { { = \displaystyle \frac { 1 } { ( n _ { s } ) ^ { 2 } } \sum _ { i = 1 , i ^ { \prime } = 1 } ^ { n _ { s } } K ( x _ { i } ^ { s } W , x _ { i ^ { \prime } } ^ { s } W ) } } \\ { { + \frac { 1 } { ( n _ { s } ) ^ { 2 } } \sum _ { j = 1 , j ^ { \prime } = 1 } ^ { n _ { t } } K ( x _ { i } ^ { s } W , x _ { i ^ { \prime } } ^ { s } W ) } } \\ { { - \frac { n _ { s } , n _ { t } } { n _ { t } n _ { s } } \displaystyle \sum _ { i = 1 } ^ { n _ { s } } K ( x _ { i } ^ { s } W , x _ { j } ^ { s } W ) } } \end{array}
$$

where $\kappa$ is kernel function, and RBF is used in this work. $W$ is the mapping matrix under $\phi$ . The architecture of SMMD shown in Fig.3.

![](images/2113851feed1a907b406a36da5fe1c47cb8c0564367de7db3bc7c56975cc9b34.jpg)  
Fig. 3. Architecture of SMMD. MMD will formally reduce the discrepancy between the relevant subspace distribution of the activation in last two layers by minimization. SMMD module needs four inputs: the network parameter $\dot { w _ { s , t } ^ { i } }$ and subspace $\scriptscriptstyle \mathcal { O } c$ , the source domain label $y _ { s }$ and target domain label yt(pesduo).

# C. Adaptation process

SUDA can align the relevant subspace from the form of feature and network via constructing subspace in the global data. We try to reduce the discrepancy between the relevant subspace distributions of the activations in last two layers by train the SMMD loss.

Since training deep network requires a large amount of labeled data that are prohibitive for many domain adaptation applications, we start with the models pretrained on the magnetic dipole simulation data set [23] and fine-tune it as [24]. The training of SUDA mainly follows standard minibatch stochastic gradient.

# III. EXPERIMENTS

# A. Experiment setup

1) Few-shot setup for fault diagnosis: In order to verify the effectiveness of the algorithm, three groups of experiments are constructed in this paper. By adaptation the data from sufficient source domain to few-shot target domain. We consider two kinds of scenario, simulation data and real industrial dataset. It is a multiple classification and unsupervised problem with 12 categories.

2) Compared methods and evaluation criteria: Comparative experiment is conducted to verify the effectiveness of SUDA in fault diagnosis with MFL signals. Four intelligent classification methods are used to make a comparative study with the proposed method. (1)DNN, a same 6-layer structure to original network is built to detect MFL faults, whose the first two layers are fixed for same pre-training; (2)SVM method, in which we adopt Gaussian kernel for multiclassfier.; (3)Random forest (RF) method, in which we adopt 120 trees and train parameters via grid search. (4)TCA, the data is preprocess by TCA, then it is put into the method (1); (5)DAN, 8-layer network and setting as [25].

To evaluate the effectiveness of multi-fault detection models, two common evaluation indexes: Acc, F1-score [10] are adopted. Accuracy refers to the proportion of correctly classified samples in the total number of samples. It is the simplest and most intuitive evaluation index in the classification problem. The bigger the better. F1-score is a comprehensive index, balancing precision and recall. The bigger the model performance better.

3) Implementation details: Different datasets collected from metallic pipeline with different kinds of specifications or operating conditions, different from pipeline thickness, pipeline diameter, and geometric factor. The physical parameters of these tested pipelines are listed in Table I. For a target sample set, $65 \%$ of the samples are used for training, and $30 \%$ of the samples are used for testing. Before experiments, preprocessing has been conducted: the outlier data are removed. Some missing data are imputed, and the data of each variable are normalized respectively.

TABLE IPHYSICAL PARAMETERS OF TESTED PIPELINE  

<table><tr><td>Size (inch)</td><td>Outside diameter (mm)</td><td>Wall thickness (mm)</td><td>Length per unit (kg/m)</td><td>Minimum test pressure (Mpa) L210</td></tr><tr><td rowspan="5">8</td><td>219.1</td><td>5.6</td><td>29.48</td><td>6.4</td></tr><tr><td>219.1</td><td>8.7</td><td>*</td><td>*</td></tr><tr><td>219.1</td><td>9.5</td><td>*</td><td>*</td></tr><tr><td>219.1</td><td>12.7</td><td>*</td><td>14.6</td></tr><tr><td>219.1</td><td>14.3</td><td>64.64</td><td>*</td></tr><tr><td rowspan="2">10</td><td>273.1</td><td>min5.6</td><td>36.94</td><td>5.2</td></tr><tr><td>273.1</td><td>max14.3</td><td>81.55</td><td>11.7</td></tr><tr><td rowspan="2">12</td><td>323.9</td><td>min5.6</td><td>43.96</td><td>4.4</td></tr><tr><td>323.9</td><td>max14.3</td><td>97.46</td><td>9.9</td></tr><tr><td rowspan="2">14</td><td>355.6</td><td>min5.6</td><td>*</td><td>4.0</td></tr><tr><td>355.6</td><td>max14.3</td><td>12.7</td><td>9.0</td></tr><tr><td rowspan="2">16</td><td>406.4</td><td>min5.6</td><td>*</td><td>3.5</td></tr><tr><td>406.4</td><td>max14.3</td><td>14.3</td><td>8.9</td></tr></table>

# B. Case study1:simulation dataset

1) Data preparation and diagnosis scenarios: In this phase, the dataset generated by the magnetic dipole model [23], and various datasets obey different distributions by adjusting parameters in Table I. The simulation signals of defect is shown in Fig.4. Defects of 12 categories are simulated. Fig.5 shows the real categories.

2) Result and analysis: The experiment result shown in Table II. The average results of the two data sets were taken for 100 times, and the sample number of the target domain was 130. It can be found that SUDA has a higher averaged accuracy than those of the other five compared methods in simulation datasets. The result demonstrates that our method has the best performance increased by averaged $1 . 2 \%$ . When test data and train data are from different scenarios (datasets), SUDA can make fine-grained alignment to face the generalization tasks.

![](images/7dd966c3c63ee54d83453f1c969a0729d7aa74d00bab83e2e6d5681f1423ebe2.jpg)  
Fig. 4. The signals of magnetic dipole model. From left to right are axial signals, radial signals, and circumferential signals respectively.

![](images/8fd0d9dcd35966fb2b7bee74c3621432df96e6c6c54fbbcf12e30ff47b33a937.jpg)  
Fig. 5. Defect categories in industrial pipeline with MFL signals   
Fig. 6. Distribution estimation of the learned cross-domain features on the scenario dataset $\mathrm { ~ B ~ } $ dataset C by the network without domain adaption and the proposed method.

TABLE IIRESULT OF DEFECT DETECTION UNDER UNSUPERVISED FEW-SHOTSAMPLES IN SIMULATION DATA  

<table><tr><td rowspan="2">Few-shot samples</td><td colspan="2">dataset1,Acc</td><td colspan="2">dataset1,F1</td><td colspan="2">dataset2,Acc</td><td colspan="2">dataset12,F1</td></tr><tr><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td></tr><tr><td>DNN</td><td>64.19</td><td>2.18</td><td>63.18</td><td>2.12</td><td>64.19</td><td>2.18</td><td>63.18</td><td>2.12</td></tr><tr><td>SVM</td><td>64.28</td><td>2.92</td><td>62.19</td><td>2.19</td><td>64.28</td><td>2.92</td><td>62.19</td><td>2.19</td></tr><tr><td>RF</td><td>67.19</td><td>3.18</td><td>65.19</td><td>2.87</td><td>67.19</td><td>3.18</td><td>65.19</td><td>2.87</td></tr><tr><td>TCA</td><td>68.29</td><td>2.18</td><td>66.18</td><td>1.82</td><td>68.29</td><td>2.01</td><td>66.18</td><td>1.51</td></tr><tr><td>DAN</td><td>69.13</td><td>1.11</td><td>68.21</td><td>1.11</td><td>70.10</td><td>1.65</td><td>67.40</td><td>1.82</td></tr><tr><td>SUDA</td><td>72.97</td><td>1.09</td><td>70.19</td><td>1.58</td><td>72.97</td><td>1.09</td><td>70.19</td><td>1.58</td></tr></table>

Ave. denotes average and Sd. denotes standard deviation.

# C. Case study2:Industrial MFL dataset

1) Data preparation and diagnosis scenarios: In this phase, industrial MFL signals are used to constructed experiments. Three dataset are used and the parameter listed in Table III. The average results of the two data sets were taken for 100 times.

TABLE III MFL DATASET SETTING   

<table><tr><td>Data source</td><td>No.dataset</td><td>Evaluatingindex</td><td>No.categories</td><td>No.samples</td></tr><tr><td>AExperimental platform</td><td>26</td><td>Length width depth</td><td>12</td><td>600*100*100</td></tr><tr><td>B Pipeline in service in location 1</td><td>25</td><td>*</td><td>12</td><td>1536*100*100</td></tr><tr><td>C *in location 2</td><td>24</td><td>*</td><td>12</td><td>854*100*100</td></tr></table>

2) Result and analysis: In order to visually explain the adaptation effects of SUDA, we employ the t-distributed stochastic neighbor embedding (t-SNE) to reduce the dimension of the learned shared features in the front feature matrix of softmax layer. The results of the experiment are shown in Fig.6. As a contrast, we put the same sample into the network after MMD kernel adaptation, and visualize the same layer. It can be found that SMMD has better adaptive effect, which will align both global domain distributions and the fine-grained information from various categories. And there is no double peak situation for embedding information.

![](images/500eb39da5c7fa0e427e946e4ae11f7977d163aedcd155ba94531cd2eb1b6c60.jpg)

TABLE IV RESULT OF DEFECT DETECTION UNDER UNSUPERVISED FEW-SHOT SAMPLES IN MFL SIGNALS   

<table><tr><td rowspan="2">Few-shot samples</td><td colspan="2">dataset1,Acc</td><td colspan="2">dataset1,F1</td><td colspan="2">dataset2,Acc</td><td colspan="2">dataset12,F1</td></tr><tr><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td><td>Ave.</td><td>Sd.</td></tr><tr><td>DNN</td><td>60.32</td><td>3.03</td><td>60.08</td><td>3.94</td><td>60.54</td><td>3.55</td><td>59.86</td><td>3.56</td></tr><tr><td>SVM</td><td>61.20</td><td>3.88</td><td>61.99</td><td>3.54</td><td>62.78</td><td>3.92</td><td>59.16</td><td>3.44</td></tr><tr><td>RF</td><td>62.38</td><td>3.91</td><td>63.41</td><td>3.05</td><td>63.77</td><td>3.54</td><td>60.29</td><td>2.88</td></tr><tr><td>TCA</td><td>65.11</td><td>3.01</td><td>65.32</td><td>2.99</td><td>65.73</td><td>1.98</td><td>65.72</td><td>1.50</td></tr><tr><td>DAN</td><td>65.19</td><td>2.07</td><td>66.98</td><td>3.01</td><td>66.07</td><td>1.09</td><td>67.05</td><td>1.83</td></tr><tr><td>SUDA</td><td>70.91</td><td>2.88</td><td>70.85</td><td>2.53</td><td>67.83</td><td>1.59</td><td>70.32</td><td>0.99</td></tr></table>

Ave. denotes average and Sd. denotes standard deviation.

Moreover, in this experiment, it takes on average 62.8s to prediction for our method, which is short than DNN. Our method learn form subspace-based alignment avoiding overfit to each sample. Therefore, from experiment results, it can be concluded that the proposed method is effective in the condition of few-shot problem.

# IV. CONCLUSION

In this paper, a subspace-based domain adaptation is proposed to address the problem of few-shot fault diagnosis. In the method, Gaussian mixture model (GMM) is used to excavate the distribution of latent subspace, and loss function-SMMD with frozen−f inetune−adaptation layers structure obtains evalution results under fine-grained adaptation. Our method can not only align global domain distributions but also the fine-grained information from various categories. The experiment results show that the proposed method is effective in the condition of few-shot problem. In future work, we will consider multiple domains adaptation by meta learning, hoping to improve model generalization and adaptation accuracy.

# REFERENCES

[1] Yu G, Liu J, Zhang H, et al. An Iterative Stacking Method for Pipeline Defect Inversion With Complex MFL Signals[J]. IEEE Transactions on Instrumentation and Measurement, 2020, 69(6):3780-3788.   
[2] Gertler J J. Fault Detection and Diagnosis in Engineering Systems[J]. Control Engineering Practice, 2002, 10(9):1037-1038.   
[3] Liu J, Ren Y. A General Transfer Framework based on Industrial Process Fault Diagnosis under Small Samples[J]. IEEE Transactions on Industrial Informatics, 2020, PP(99).   
[4] Li X, Zhang W, Ding Q, et al. Intelligent rotating machinery fault diagnosis based on deep learning using data augmentation[J]. Journal of Intelligent Manufacturing, 2018.   
[5] Yu K, TR Lin, Ma H, et al. A multi-stage semi-supervised learning approach for intelligent fault diagnosis of rolling bearing using data augmentation and metric learning[J]. Mechanical Systems and Signal Processing, 2021, 146:107043.   
[6] Zhuo Y, Ge Z. Auxiliary information guided industrial data augmentation for any-shot fault learning and diagnosis[J]. IEEE Transactions on Industrial Informatics, 2021, PP(99):1-1.   
[7] Shao S, Wang P, Yan R. Generative adversarial networks for data augmentation in machine fault diagnosis[J]. Computers in Industry, 2019, 106:85-93.   
[8] Gao X, Deng F, Yue X. Data Augmentation in Fault Diagnosis Based on the Wasserstein Generative Adversarial Network with Gradient Penalty[J]. Neurocomputing, 2019.   
[9] Deep Residual Learning for Image Recognition[C]// IEEE Conference on Computer Vision & Pattern Recognition. IEEE Computer Society, 2016.   
[10] G Koch, R Zemel, R Salakhutdinov. Siamese Neural Networks for Oneshot Image Recognition. Vinyals, Oriol & Blundell, Charles & Lillicrap, Timothy & Kavukcuoglu, Koray & Wierstra, Daan. (2016).   
[11] Matching Networks for One Shot Learning. Snell, Jake & Swersky, Kevin & Zemel, Richard. (2017).   
[12] Prototypical Networks for Few-shot Learning. Sung, Flood & Yang, Yongxin & Zhang, Li & Xiang, Tao & Torr, Philip & Hospedales, Timothy. (2018).   
[13] Learning to Compare: Relation Network for Few-Shot Learning. 1199- 1208. 10.1109/CVPR. 2018. 00131.   
[14] Pan, Sinno & Tsang, Ivor & Kwok, James & Yang, Qiang. Domain Adaptation via Transfer Component Analysis. IEEE transactions on neural networks / a publication of the IEEE Neural Networks Council. 22. 199-210. 10.1109/TNN.2010.2091281.   
[15] Long, Mingsheng & Wang, Jianmin & Ding, Guiguang & Sun, Jiaguang & Yu, Philip. Transfer Feature Learning with Joint Distribution Adaptation. Proceedings of the IEEE International Conference on Computer Vision. 2200-2207. 10.1109/ICCV.2013.274.   
[16] M. Ghifary, D. Balduzzi, W. B. Kleijn and M. Zhang. Scatter Component Analysis: A Unified Framework for Domain Adaptation and Domain Generalization [J]. IEEE Transactions on Pattern Analysis and Machine Intelligence, 2017, 39(7):1414-1430.   
[17] Cai, D., He, X., Han, J., and Huang, T. S. Graph regularized nonnegative matrix factorization for data representation[J]. IEEE Transactions on Pattern Analysis and Machine Intelligence, 2014, 33(8):1548-1560.   
[18] M. Long, Y. Cao, J. Wang, and M. Jordan, Learning transferable features with deep adaptation networks, in Proc. ICML, 2015, pp. 97C105.   
[19] Yu, Dong & Deng, li. (2015). Gaussian Mixture Models. 10.1007/978- 1-4471-5779-32.   
[20] Daouia, Abdelaati & Florens, jean-pierre & Simar, Lopold. (2020). Robustified expected maximum production frontiers. Econometric Theory.37. 1-42.10.1017/S0266466620000171.   
[21] Lu, Jiang & Gong, Pinghua & Ye, Jieping & Zhang, Changshui. (2020). Learning from Very Few Samples: A Survey.   
[22] Nguefack-Tsague, Georges & Bulla, Ingo. A Focused Bayesian Information Criterion. Advances in Statistics. 2014. 10.1155/2014/504325.   
[23] S. Lu, J. Feng, H. Zhang, J. Liu and Z. Wu, ”An Estimation Method of Defect Size From MFL Image Using Visual Transformation Convolutional Neural Network,” in IEEE Transactions on Industrial Informatics, vol. 15, no. 1, pp. 213-224, Jan. 2019, doi:10.1109/TII.2018.2828811.   
[24] Jamal, Muhammad & Qi, Guo-Jun. (2019). Task Agnostic Meta-Learning for Few-Shot Learning. 11711-11719. 10.1109/CVPR.2019.01199.   
[25] Ghifary M, Kleijn W B, Zhang M. Domain adaptive neural networks for object recognition[C]//Pacific Rim International Conference on Artificial Intelligence. Springer, Cham, 2014: 898-904
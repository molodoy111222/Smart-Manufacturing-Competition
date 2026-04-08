# Fault Diagnosis of Controllable Pitch Propeller as Few-Shot Classification with Mechanism Simulation Data Augmentation

1st Yu Feng   
Department of Automation   
Shanghai Jiao Tong University   
Shanghai, China   
fengyu 1997@sjtu.edu.cn

$2 ^ { \mathrm { n d } }$ Wei Chen Shanghai Marine Equipment Research Institute Shanghai, China 38550797@qq.com

$3 ^ { \mathrm { n d } }$ Huanglong Fu Shanghai Marine Equipment Research Institute Shanghai, China fuhuanglong1127@sina.com

4nd Hua Wang Shanghai Marine Equipment Research Institute Shanghai, China 15901826592@139.com

$5 ^ { \mathrm { n d } }$ Chaojian Gao   
Shanghai Jiao Tong University   
Shanghai, China   
444737715@qq.com   
$6 ^ { \mathrm { r d } }$ Xinyu Sun   
Department of Automation   
Shanghai Jiao Tong University   
Shanghai, China   
sunxinyu@sjtu.edu.cn   
$7 ^ { \mathrm { n d } }$ Jingcheng Wang\*   
Department of Automation   
Shanghai Jiao Tong University   
Shanghai, China   
jcwang@sjtu.edu.cn

Abstract—The Controllable pitch propeller(CPP) can control the thrust direction and power through the adjustment of blade pitch using a hydraulic system, significantly improving the maneuverability of the vessel. Given the harsh working environment of the on-ship CPP hydraulic system, it is prone to failure and affects pitch control performance. To address the challenges of limited real-world fault condition data, we utilize a few-shot learning approach and enhance the model’s sensitivity to target data distribution by introducing a simulation data augmentation phase during training. A mechanical model of the CPP hydraulic system is developed, and monitoring data under fault conditions of key components is simulated. After training with open-source time-series classification tasks, the augmentation phase is used to obtain prior knowledge of the equipment, and the model is eventually adapted to the recorded data task. The recorded data is derived from an experimental setup comprising the primary components of the CPP, and it is collected from multiple sensors under both normal and fault conditions. The target fault diagnosis task is treated as a timeseries classification problem, and a network architecture based on ResNet with Triplet loss is employed.

Index Terms—fault diagnosis, time series classification, fewshot learning, mechanical model

# I. INTRODUCTION

# A. Fault Diagnosis

Machine learning or neural network-based industrial equipment fault diagnosis has garnered more attention in recent years, and various data augmentation techniques have been used to address the issue of lack of data. The CPP is driven by a hydraulic system, and malfunctions in components such as pumps, valves, and pipelines can affect the efficiency of the system. Wind turbine blades possess a variable-pitch mechanism similar to that of the CPP, Kevin Leahy and others [6] [7] utilized data collection from a group of wind turbines located in southern Ireland, which included monitoring data containing sensors such as temperature, tilt, and rotational speed under different operational conditions. They trained a support vector machine (SVM) to recognize the operational states of wind turbine arrays, detect faulty components based on fault detection, and use data from the hour prior to the fault as training data to achieve fault prediction. Automated data labeling was implemented through the establishment of warning system rules, and fault warnings were realized through a sliding window approach. Nikolai Helwig [2] recorded the ZeMA dataset using a testing platform. This dataset comprises hydraulic system pressure, flow, and temperature data collected under various fault conditions of valves, pumps, accumulators, and cooling systems. Huang K [3] utilizing the ZeMA dataset, designed a convolution-based classification model with multiple channel inputs to accommodate the varying recording frequencies of different sensors. By aggregating the outputs of fully connected layers, this approach achieves higher classification accuracy.

Supervised learning algorithms mentioned above can achieve high classification accuracy, but they typically require a substantial amount of labeled data to create training, validation, and test sets, and undergo multiple training iterations. However, in tasks such as facial recognition and fault detection, where labeled data is limited, few-shot learning methods are employed to rapidly adapt to the target few-shot task after extensive training on labeled data tasks from other fields. Chelsea Finn [1] introduced the earliest gradient descent based meta-learning learning method, MAML. Alex Nichol [9] made improvements to it by training multiple steps for each task during the adaptation phase. We consider using the Reptile method to train the network during the first and second phase.

# B. Controllable Pitch Propeller Structure

The CPP is a core component of the ship propulsion system. By adjusting the blade pitch, it can change the direction and power of propulsion without altering the main shaft’s rotation direction and speed. This significantly enhances the maneuverability of the vessel and the efficiency of propulsion system. Therefore, it finds widespread applications in civilian ship sectors. A typical CPP system consists of a gear pump, known as the Power Take Off (PTO) pump, connected to the ship’s main shaft. The PTO provides hydraulic power to the CPP system, drawing hydraulic fluid from the main hydraulic reservoir. After pressurization, the hydraulic fluid is routed to the valve assembly through the main hydraulic circuit. The directional valve controls the flow of hydraulic fluid, which is then sent to the inner and outer cylinders of the propeller hub through the shaft-mounted dual hydraulic lines, allowing for the adjustment of the blade pitch.

# C. Experimental Platform

In this paper, a recorded fault database for the CPP hydraulic system is created by simulating key component faults using an experimental platform. The experimental platform substitutes an electric pump for the ship’s PTO pump to provide hydraulic power. The flow rate of the PTO pump’s outlet can be controlled by the platform’s operating system. After pressurization, hydraulic fluid is delivered to the valve assembly through the main hydraulic circuit. In front of the directional valve, there is a relief valve that controls the upper pressure limit of the main hydraulic circuit. If the pressure in the main hydraulic circuit exceeds this limit, hydraulic fluid can flow back through the relief valve. The pressure setting of the relief valve can be adjusted on-site at the platform, with the typical setting being 9 MPa.

The valve assembly controls the flow of hydraulic fluid to port A or port B and consists mainly of two directional valves: electromagnetic valve and proportional valve . The electromagnetic valve can only be switched on or off, while the proportional valve can control the aperture. The complete pitch adjustment process can be divided into two stages: the fast adjustment stage when the current pitch and the target pitch have a significant difference. In this stage, both directional valves are open, and high-flow hydraulic fluid is used to quickly bring the blade close to the target pitch. When the pitch difference is small, the fine adjustment stage is entered. At this point, the electromagnetic valve is closed, and the proportional valve is used to control the aperture, fine-tuning the blade to reach and stabilize at the target pitch.

# II. DIAGNOSIS METHOD

Few-shot learning methods generally consist of two phases: the meta-learning phase with a large dataset and the fast adaptation phase for the target task. The meta-learning phase employs a substantial amount of labeled data, such as the UCR database, to enable the model to acquire prior knowledge of time-series data. However, it may suffer from weak relevance to the target task data. In contrast, the fast adaptation phase uses the target dataset, which is highly relevant but has limited data. Introducing fault nodes and adding noise to the mechanistic model can generate a significant amount of labeled data strongly correlated with the target task. Incorporating mechanistic simulation data training between these two phases can significantly enhance the model’s adaptation speed and classification accuracy. Fig. 1 shows the overall process of the proposed method.

![](images/1e9d4b198032b1f8050e065ebe05cfdcb586c4d960af3b682f3cf13bd7d09191.jpg)  
Fig. 1. Proposed Method.

For the meta-learning phase, time-series data classification datasets include UCR Archive. Considering the characteristics of hydraulic systems, the ZeMA [10] dataset, which contains hydraulic system fault data, and the Rolf Isermann [4] centrifugal pump fault datasets have been incorporated into the training process.

The primary malfunctions of the controllable pitch propeller hydraulic system manifest as the inability to build pressure, slow pitch adjustment, and pitch fluctuations. Simulated fault components include pump malfunctions, valve issues, oil cylinder leakage, and sticking directional valves. By introducing noise in the load section, different fault time-series data samples are generated.

# A. Contributions

• A mechanistic model of the controllable pitch propeller hydraulic system was established, and data under multiple key components fault were simulated.   
• Data under various components fault conditions were recorded on the CPP experimental platform, which can be used to validate the effectiveness of the proposed fewshot training method.   
• A few-shot learning mechanistic model data augmentation phase was introduced to acquire a significant amount of labeled data while ensuring relevance between metalearning phase and target dataset.

# III. DATA SETS AND NETWORK

# A. Mechanical Model and Simulation

The modeling process for the CPP consists of two main parts: the propeller component and the simulated load component. The propeller component simulates various key elements including the propeller hub cylinder, crankshaft plate, oil distributor, shaft-mounted dual hydraulic lines, gear pump, valve assembly, and electro-hydraulic control system. Key component models for the pump, valves, distributor, propeller hub cylinder, and transmission module are established using parameters in Matlab, and the pitch adjustment process is simulated.

For components with readily available data, the flow characteristic parameters of the pump, the opening flow characteristics and time delay parameters of the proportional valve and directional valve are determined. For the main control valve, for which sample data is missing, a combination of CFD and theoretical calculations is used to obtain flow characteristics. The core-to-sleeve displacement of the main control valve is derived based on the displacement of the servo cylinder and propeller hub cylinder pistons. Subsequently, the opening area of the valve core is calculated for each channel (P-A, P-B, A-T, B-T) based on the geometric structure of the main control valve, and the corresponding flow-pressure differential relationships for each channel are determined.

The load component is calculated based on friction torque, centrifugal force torque, and hydrodynamic force torque to ultimately obtain the required pressure for pitch adjustment.

![](images/9f743a17ee678dc206f52ffe1461bc03799baf5c84648e4ea8616be2a98543ce.jpg)  
Fig. 2. Simulated Control Process.

The dataset includes normal operating conditions and four simulated fault conditions: one with reduced flow rate, two with reduced pressure, and one with the electromagnetic valve closed.

Condition 2: Reduced flow rate to simulate a fault in which the flow rate of the ship’s PTO pump decreases. The electric pump’s outlet flow rate is set to be typical of normal conditions, resulting in 56 records.

# B. Platform Dataset

Condition 1: Normal operating condition with a maximum main hydraulic circuit pressure of $9 \ \mathrm { M P a }$ . Both the electromagnetic valve and the proportional valve operate simultaneously in a two-stage pitch adjustment process, comprising 51 records.

Condition 3: Reduced pressure, simulating a fault where the pressure in front of the ship’s valve is insufficient. The maximum main hydraulic circuit pressure is $7 . 4 \ \mathrm { M P a }$ , controlled by the relief valve, and there are 52 records.

Condition 4: Reduced pressure with a maximum main hydraulic circuit pressure of $4 . 0 \ \mathrm { M P a }$ , comprising 48 records.

Condition 5: Electromagnetic valve closure to simulate a fault in which the ship’s electromagnetic valve becomes stuck. In this condition, the electromagnetic changeover valve on the platform is closed, and the entire pitch adjustment process is managed solely by the proportional changeover valve. This condition includes 51 records.

Each experimental record includes two pitch adjustment processes, starting from full reverse pitch to full ahead pitch, and after the pitch stabilizes, it is adjusted back to full reverse pitch. The total duration of this process is approximately 2 minutes. The experimental stand has more measurement points compared to the ship’s system, including pitch command and feedback, flow and pressure at port A, B and main pipe, as well as temperatures at various locations.

Fig. 3 , using a dataset from a particular normal condition as an example, displays the pitch command and feedback signals, as well as the pressure signal, for a complete pitch adjustment process.

![](images/06da4dc7167bd023a540eaf0bbd5dd8dde62655bc8967fd2dc06a4a0e50f46f8.jpg)  
Fig. 3. Pitch and Pressure of Recorded Data.

# C. Network and Loss

Recurrent networks are commonly used for regression and prediction in time-series data processing. LSTM’s last time step hidden nodes store the state information of the timeseries data and can also be employed for time-series data classification. Inspired by image processing classification, deep neural networks based on one-dimensional convolution have also been used for time-series data classification. Reference [5] points out that convolution-based ResNet and its improved networks achieve better classification results on UCR datasets. In this study, a comparison of the classification performance between recurrent and convolution-based networks was conducted using the stand data, and it was found that the ResNet network produced better classification results and exhibited a more stable training process. Therefore, it is adopted as the network backbone.

The commonly used cross-entropy loss in classification tasks presents the following challenges in few-shot learning tasks: 1. Tasks with different label categories require the setting of different classification layers, resulting in varying network structures across different tasks. 2. In the target task, retraining the classification layer parameters may lead to the parameters dominating over the number of target task samples. Hence, many metric-based networks treat the neural network as a feature extractor, and the distance between the z-vectors of the last layer’s outputs for different classes is used as the basis for classification. Jyoti Narwariya [8] introduces a network architecture and training process based on triplet loss. It selects triplets in the training set to update network parameters and classifies test samples in the target task by assigning them to the nearest training samples based on the closest neighbor of the output vectors. This paper employs a ResNet classifier trained using triplet loss.

# IV. EXPERIMENTS

N-shot $:$ Randomly selecting n samples from each category for the training set and the result as test set.

1-shot training results in an overall misclassification situation with a classification accuracy of $73 \%$ .

2-shot : The misclassification situation improves, and the classification accuracy increases to approximately $78 \%$ .

5-shot $:$ The classification accuracy approaches $100 \%$ .

Misclassified samples are mostly observed between the normal state and the state with a pressure of $7 . 4 ~ \mathrm { M P a }$ .

Fig. 7 and 8 illustrate the accuracy and loss during 2- shot training process using meta-learning methods. The loss function on the left is depicted in linear coordinates, while the right side shows it in logarithmic coordinates. By employing the two-sample training approach of meta-learning, it is possible to achieve a test set accuracy of over $80 \%$ , indicating a significant improvement compared to conventional training methods.

# V. LIMITATIONS AND PROSPECTS

Due to the requirements for training across different tasks, most existing few-shot time-series data classification frameworks use single-channel input, which limits the model’s ability to simultaneously extract information from different measurement points. The next research direction is to explore how to enable multi-channel input models to be trained across different tasks.

![](images/c1b7ded3eb3c335272dcd6e100eeb96c37624a10507e3c29fca36af61ab8d2c8.jpg)  
Fig. 4. 1-Shot Confusion Matrix.

![](images/521f20436a5f2d69687dcec6ed11bddfcf573241acaadca7349e11b24030bb95.jpg)  
Fig. 5. 2-Shot Confusion Matrix.

# ACKNOWLEDGMENT

This work was supported by the National Natural Science Foundation of China under Grant 62273234.

# REFERENCES

[1] Chelsea Finn, Pieter Abbeel, and Sergey Levine. Model-agnostic meta-learning for fast adaptation of deep networks. In International conference on machine learning, pages 1126–1135. PMLR, 2017.   
[2] Nikolai Helwig, Eliseo Pignanelli, and Andreas Schutze. Condition mon- ¨ itoring of a complex hydraulic system using multivariate statistics. In 2015 IEEE International Instrumentation and Measurement Technology Conference (I2MTC) Proceedings, pages 210–215. IEEE, 2015.   
[3] Keke Huang, Shujie Wu, Fanbiao Li, Chunhua Yang, and Weihua Gui. Fault diagnosis of hydraulic systems based on deep learning model with multirate data samples. IEEE Transactions on neural networks and learning systems, 33(11):6789–6801, 2021.   
[4] Rolf Isermann. Fault diagnosis of pumps, pages 143–179. Springer Berlin Heidelberg, Berlin, Heidelberg, 2011.   
[5] Hassan Ismail Fawaz, Germain Forestier, Jonathan Weber, Lhassane Idoumghar, and Pierre-Alain Muller. Deep learning for time series classification: a review. Data mining and knowledge discovery, 33(4):917– 963, 2019.   
[6] Kevin Leahy, Colm Gallagher, Peter O’Donovan, Ken Bruton, and Dominic TJ O’Sullivan. A robust prescriptive framework and performance metric for diagnosing and predicting wind turbine faults based on scada and alarms data with case study. Energies, 11(7):1738, 2018.   
[7] Kevin Leahy, R Lily Hu, Ioannis C Konstantakopoulos, Costas J Spanos, and Alice M Agogino. Diagnosing wind turbine faults using machine learning techniques applied to operational data. In 2016 ieee international conference on prognostics and health management (icphm), pages 1–8. IEEE, 2016.   
[8] Jyoti Narwariya, Pankaj Malhotra, Lovekesh Vig, Gautam Shroff, and TV Vishnu. Meta-learning for few-shot time series classification. In Proceedings of the 7th ACM IKDD CoDS and 25th COMAD, pages 28–36. 2020.   
[9] Alex Nichol, Joshua Achiam, and John Schulman. On first-order metalearning algorithms. arXiv preprint arXiv:1803.02999, 2018.   
[10] Tizian Schneider, Steffen Klein, and Manuel Bastuck. Condition monitoring of hydraulic systems Data Set at ZeMA, July 2018.

![](images/3f2e356c690678e976d03f3212b9752e1e7e7a047ec6b9566f51b5bc22c6b5ea.jpg)  
Fig. 6. 5-Shot Confusion Matrix.

![](images/46e3a3b1093cc65ed7c03a1dfd8ab2ca7818c9545daaa09d46b51f21fa32e814.jpg)  
Fig. 7. Training Accuracy with Few Shot method .

![](images/9c78218e22b449a13e76cedc33090c7815166ab3deb4c3e3aafc2e99da157987.jpg)  
Fig. 8. Training Loss with Few Shot method
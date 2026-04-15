# A Survey on Sim-to-Real Transfer Methods for Robotic Manipulation

Andrei Pitkevich Moscow Institute of Physics and Technology (MIPT) Moscow, Russia https://orcid.org/0009-0007-5875-7486 pitkevich.av@phystech.edu

Ilya Makarov Artificial Intelligence Research Institute (AIRI) Moscow, Russia AI Center, NUST MISiS Moscow, Russia https://orcid.org/0000-0002-3308-8825 iamakarov@misis.ru

Abstract—The effective deployment of robotic systems in realworld environments requires the development of reliable control policies, which can be challenging due to safety, cost, and time constraints associated with direct real-world training. Sim-toreal transfer provides a solution by allowing robots to learn policies in simulated environments that can be seamlessly applied to real-world scenarios. This comprehensive review examines key methodologies for sim-to-real transfer in robotic manipulation, including domain randomization, domain adaptation, metalearning, knowledge distillation, policy performance correlation, ”green-screening” backgrounds, alternative 3d representations, and video generation. These approaches are critical for bridging the gap between simulated and actual environments, thereby facilitating the safe and efficient deployment of robotic systems. The review categorizes recent significant studies, explores major application areas and identifies primary challenges and future research directions. Our objective is to provide a thorough overview of current progress and to highlight promising avenues for future research in sim-to-real transfer, ultimately enhancing the robustness, efficiency, and adaptability of robotic systems in diverse real-world applications.

Index Terms—Sim-to-Real Transfer, Robotic Manipulation, Domain Randomization, Deep Reinforcement Learning, Real-World Deployment

# I. INTRODUCTION

Deploying robotic systems in real-world environments necessitates robust control policies. Direct training in real settings poses challenges due to safety, cost, and time constraints. Sim-to-real transfer addresses these issues by enabling robots to learn in simulated environments before applying their policies in the real world. This review covers key sim-toreal transfer methods, including domain randomization, domain adaptation, imitation learning, meta-learning, knowledge distillation, policy performance correlation, ”green-screening” backgrounds, alternative 3d representations, and video generation.

Domain randomization (DR) exposes robots to varied scenarios within simulations, improving their ability to generalize to real-world conditions. This technique reduces the ”reality gap” between simulated and actual environments by ensuring the robot’s training includes diverse conditions.

Domain adaptation minimizes differences between simulated and real environments, enhancing the robustness of trained policies. Techniques like adversarial training and finetuning align the feature spaces of source and target domains, ensuring adaptability in real-world tasks.

Imitation learning uses expert demonstrations to train robots, allowing them to mimic human actions and quickly acquire complex skills. This method leverages human expertise to enhance robotic performance in learning tasks.

Meta-learning, or ”learning to learn”, enables robots to adapt quickly to new tasks by leveraging prior experiences. By training on various tasks, robots develop a meta-policy for rapid adaptation to new, unseen tasks, making them versatile in dynamic environments.

Knowledge distillation transfers knowledge from complex models to smaller, efficient ones, allowing lightweight models to retain performance capabilities. This technique is beneficial for real-time applications on resource-constrained devices.

Recent research [1] shows that there is a significant correlation between how policies perform in simulation and in realworld scenarios, emphasizing the importance of simulators for evaluating robotic policies.

NeRF [2] and 3D-GS [3] are alternative methods for 3D scene reconstruction and real-time rendering, with recent research [4] enabling dynamic 3D robot representations at $3 0 \mathrm { H z }$ using three cameras while synchronizing with reality.

Video generation approach [5] uses internal representations to create realistic simulations, enhancing visual fidelity and robot perception by mapping input data to a latent space.

![](images/14adf37affffb4c129cc215c3882d55542d325a57a32e0efdb54ca64034d41be.jpg)  
Fig. 1. Sim-to-real concept in robotic manipulation. It involves applying policies trained in simulation environments to real-world contexts.

Limitations include long training time, occasional object disappearance, and limited physical accuracy.

This review also highlights major applications such as dexterous manipulation and robotic navigation, and identifies primary challenges in sim-to-real transfer, including the reality gap and the need for high-fidelity simulations. By advancing these methodologies, we aim to improve the robustness, efficiency, and adaptability of robotic systems for diverse realworld applications (see Table I).

In summary, sim-to-real transfer is crucial for developing effective control policies for real-world robotics. Through detailed examination of methodologies, applications, and challenges, this review contributes to the ongoing advancement of sim-to-real transfer techniques, ensuring successful deployment of robots across various industries (see Figure 2).

# II. BACKGROUND

# A. Deep Reinforcement Learning

RL algorithms learn from the rewards received based on actions taken in various scenarios, necessitating extensive experience. In real-world environments, gathering such experience can be difficult due to safety risks and time requirements. Deep RL algorithms, which use neural networks to approximate functions and policies, have demonstrated substantial success in simulated environments [6, 7]. However, these algorithms often encounter difficulties when applied directly to realworld tasks, primarily due to discrepancies between simulated and real environments. For instance, models might overfit to simulated dynamics, leading to poor performance when facing real-world variations.

# B. Sim-to-Real Transfer

Sim-to-real transfer involves applying policies trained in simulation environments to real-world contexts. This process aims to bridge the gap between simulated and real environments by addressing differences in sensing and actuation. Effective sim-to-real transfer methods are essential for maximizing the benefits of simulation-based training, such as cost efficiency and safety, while ensuring that the policies perform well in real-world applications. Key challenges include dealing with the reality gap, which encompasses differences in physics, sensor noise, and environmental dynamics between simulation and reality.

# C. Knowledge Distillation

Knowledge distillation involves training a smaller, more efficient model (student) to replicate the performance of a larger, more complex model (teacher). This method is valuable in DRL, where models often have high-dimensional inputs. The student model learns to predict outputs using only the data available in the real world, benefiting from the teacher model’s rich knowledge without needing direct access to privileged information. This approach is particularly advantageous when deploying models on resource-constrained devices where computational efficiency is crucial.

# D. Zero-shot Transfer

Zero-shot transfer refers to applying policies trained in simulation directly to real-world settings without additional training. This approach relies on the accuracy and realism of the simulation environment and the robustness of the trained policies. However, achieving successful zero-shot transfer can be challenging due to inherent differences between simulated and real environments.

![](images/795f39d017a5c7825583a29c7d805a2882d41bdcf7763c8688571a95cb7270b8.jpg)  
Fig. 2. Sim-to-real transfer techniques in robotic manipulation area.

III. METHODOLOGIES FOR SIM-TO-REAL TRANSFER

# A. System Identification

System identification involves creating precise mathematical models of physical systems to improve the realism of simulations. This method requires careful calibration and measurement of system parameters. Challenges in system identification include variations in physical parameters due to environmental factors and wear over time, which can affect model accuracy. Techniques like residual physics learning and online adaptation help mitigate these issues by continuously updating model parameters based on real-world feedback [1].

# B. Domain Randomization Methods

DR involves varying simulation parameters to create a diverse set of training scenarios. This helps models generalize to real-world variations. DR is often used to train policies for robotic manipulation, demonstrating its effectiveness in improving the robustness of trained models [8]. By exposing the model to a wide range of simulated variations, DR helps bridge the reality gap, making the model more resilient to unforeseen real-world scenarios [9, 10, 11, 12].

# C. Transfer Learning and Domain Adaptation

Transfer learning seeks to improve the performance of models in target domains by leveraging knowledge from related source domains. Domain adaptation, a subset of transfer learning, focuses on scenarios where there is ample labeled data in the source domain but limited or no labeled data in the target domain. This technique is particularly useful in simto-real transfer, where the goal is to adapt policies learned in simulation to perform well in real-world settings with minimal additional training. Techniques like adversarial training and fine-tuning are commonly used to align the feature spaces of source and target domains, thereby enhancing the robustness of the transfer.

Domain adaptation aligns the feature spaces of source and target domains to facilitate knowledge transfer. Techniques such as adversarial training, where a discriminator is trained to distinguish between source and target domain data, and reconstruction-based methods, where a model is trained to reconstruct input data from both domains, are commonly used in domain adaptation. These methods aim to reduce the distribution shift between simulated and real data, thereby improving the model’s performance in real-world tasks [13, 14, 15, 16, 17, 18].

# D. Robust RL and Imitation Learning

Robust RL considers input disturbances and modeling errors to maximize reward. It aims to develop policies that are resilient to variations and uncertainties in the environment. Imitation learning, on the other hand, involves training models using expert demonstrations. This method provides robust rewards and can be particularly effective in sim-to-real transfer by leveraging human expertise to guide the learning process. Robust RL often incorporates techniques like noise injection and adversarial training to enhance policy robustness, while imitation learning employs techniques such as behavioral cloning and inverse RL.

Introducing perturbations in simulation environments can make agents more robust to real-world variations. This approach involves adding random forces or noisy rewards to better simulate real-world conditions. Learning with disturbances helps ensure that the policies trained in simulation can handle unexpected changes and uncertainties in the real world. Techniques such as robust adversarial RL and disturbance injection are commonly used to enhance the robustness of the learned policies [19].

# E. Simulation Environments

Selecting the appropriate simulation environment is crucial for effective sim-to-real transfer. Common simulators like Gazebo, PyBullet, and MuJoCo each have unique strengths and integration capabilities. For instance, Gazebo is wellsuited for complex scenarios and offers integration with the Robot Operating System (ROS), while PyBullet and MuJoCo provide faster training and are widely used in research. Custom simulations are often developed for specific tasks to meet particular requirements and constraints. The choice of simulator significantly impacts the success of sim-to-real transfer, as it determines the fidelity and realism of the training environment.

# F. Meta Reinforcement Learning

MetaRL trains models to adapt quickly to new tasks by learning from various tasks. This approach typically incorporates memory mechanisms, such as long short-term memory networks, to retain and utilize past experiences. MetaRL aims to create models that can generalize across different tasks, making them highly adaptable to new and unforeseen scenarios. The objective is to develop a meta-policy that can quickly adapt to a new task with minimal additional training, leveraging the experience gained from related tasks [8].

# G. Policy Performance Correlation

Simulators are essential tools not only for training robotic policies but also for evaluating their effectiveness. Recent research [1] shows that there is a significant correlation between how policies perform in simulation and in real-world scenarios. To bridge the control and visual gaps between simulated and real environments without needing full-fidelity digital twins, several techniques have been proposed: offline system identification, ”green-screening” simulation observations using realworld backgrounds, and object texture baking from realworld images. In ”green-screening” approach they overlay an image of the real-world environment onto the background of the simulated scene. Limitations include the use of static cameras only.

# H. Video Generation

Some approaches use video generation to create realistic simulations by constructing internal representations. This involves mapping input data to a latent space, where high-level semantic information is extracted, allowing robots to perceive the essential aspects of the environment. IRASim approach [5] improves prediction and understanding of the simulated world, enabling realistic rendering. However, it also has limitations, including long training times (2369 hours on an A100 GPU), occasional disappearance of objects, operation primarily in 2D, and limited physical accuracy. Despite these challenges, the realistic rendering capability of IRASim enhances the visual fidelity of simulations.

# I. Alternative 3D Scene Representations

Neural Radiance Fields (NeRF) [2] have become a prominent method for 3D scene reconstruction [20, 21, 22] and representation, utilizing input images as projective constraints to generate high-quality photorealistic views from a collection of RGB images. 3D Gaussian Splatting (3D-GS) [3] enhances the rendering process to real-time speeds by representing scenes with 3D Gaussian functions. These methodologies have been adapted to account for temporal dynamics. Recent research [4] has demonstrated the capability to create 3D representations of robots, incorporating realistic rendering and dynamic objects, operating in real-time at $3 0 \mathrm { H z }$ with just three cameras.

# IV. APPLICATION SCENARIOS

# A. Dexterous Robotic Manipulation

Robotic manipulation tasks, such as peg-in-hole and deformable object manipulation, benefit significantly from simto-real transfer techniques [10]. For example, [16] used DR to train manipulation policies, addressing the challenges of simulating the deformability of objects. These tasks require precise control and adaptability, which can be enhanced through robust sim-to-real transfer methods. The ability to manipulate a wide range of objects with varying properties is critical for applications in industrial automation, healthcare, and domestic assistance.

TABLE I ANALYSIS OF RELEVANT PUBLICATIONS ON SIM-TO-REAL TRANSFER FOR ROBOTIC MANIPULATION.   

<table><tr><td rowspan=1 colspan=1>Paper</td><td rowspan=1 colspan=1>Task</td><td rowspan=1 colspan=1>Input</td><td rowspan=1 colspan=1>Output</td><td rowspan=1 colspan=1>Motivation</td><td rowspan=1 colspan=1>Limits</td><td rowspan=1 colspan=1>Idea</td></tr><tr><td rowspan=1 colspan=1>JadAbou-Chakraet al. [4]</td><td rowspan=1 colspan=1>Deformables,pushover, pickup,rope, multipleobjects，complexobject</td><td rowspan=1 colspan=1>3 RGBDcameras</td><td rowspan=1 colspan=1>Controlactions</td><td rowspan=1 colspan=1>Gaussiansplatting providesfastand high-quality rendering,but does not workwith dynamicobjects.</td><td rowspan=1 colspan=1>Fails,when an object ismoved very quickly by therobot.Planning is correctfor several seconds only(4 sec.).</td><td rowspan=1 colspan=1>Generate&quot;visual forces”that correct theparti-cle positions while re-specting known physicalconstraints.Add continu-ous visually-derived cor-rections.</td></tr><tr><td rowspan=1 colspan=1>FangqiZhuetal.[5]</td><td rowspan=1 colspan=1>Pushing</td><td rowspan=1 colspan=1>Train:videodatasets.Infer-ence:initialframeand 2Dtrajec-tory.</td><td rowspan=1 colspan=1>Extremelyrealisticvideosof  arobotarm thatexecutesagivenactiontrajec-tory.</td><td rowspan=1 colspan=1>To use the powerof  generativemodels     forrobotic    armcontrol.</td><td rowspan=1 colspan=1>Long training time (2369hours on an A100 GPU),occasional disappearanceof objects,operation pri-marily in 2D,and limitedphysical accuracy.</td><td rowspan=1 colspan=1>Train generative model onhuge amount of manipu-lation videos,mapping in- put data to a latent space,where high-level semanticinformation is extracted.</td></tr><tr><td rowspan=1 colspan=1>XuanlinLi et al.[1]</td><td rowspan=1 colspan=1>Pick and place</td><td rowspan=1 colspan=1>Visual</td><td rowspan=1 colspan=1>Controlactions</td><td rowspan=1 colspan=1>Itisdifficulttoclose thesim-to-real gapcompletely.Achievingcorrelationof      policyeffectivenessis a simpler task.</td><td rowspan=1 colspan=1>Using static cameras only.</td><td rowspan=1 colspan=1>Closecorrelationgapusing:offlinesystemidentification,   &quot;green-screening”      usingrealworld backgrounds,and object texture baking.</td></tr><tr><td rowspan=1 colspan=1>Garciaet al. [9]</td><td rowspan=1 colspan=1>Stacking, box-retrieving,assembling,pushing,pushing-to-pick,sweepingand ropeshaping</td><td rowspan=1 colspan=1>RGBimages(3frameshistory),gripperpos/rot</td><td rowspan=1 colspan=1>Grippervelocity,open/closecom-mand</td><td rowspan=1 colspan=1>Real-robotsim2realvalidationrequires      asignificantamount     ofexpensiveiterations.</td><td rowspan=1 colspan=1>Fails,when during push-ing the cube rotates by90 degrees, a state neverobserved in training. Fo-cused only on reducingthe visual sim-to-real gap.</td><td rowspan=1 colspan=1>Pretrain sim2real on ob- ject localization task be-fore manipulation.</td></tr><tr><td rowspan=1 colspan=1>YuqingDu et al.[10]</td><td rowspan=1 colspan=1>Rope   Peg-in-Hole and CabinetSlide</td><td rowspan=1 colspan=1>RawRGB</td><td rowspan=1 colspan=1>Controlactions</td><td rowspan=1 colspan=1>Domainrandomizationrequires  extraknowledge  tofind how muchto  randomizeparams.</td><td rowspan=1 colspan=1>It is difficult to learn thetrue simulation parameterswhen the initial random-ization is too far from thetrue values</td><td rowspan=1 colspan=1>Itishardtopredictdoordamping,handlefrictionfromwatchingdooropening，butwecan answer if damping insimisstronger/weaker.SearchParamModel(SPM)    automaticallytunes params.</td></tr><tr><td rowspan=1 colspan=1>Scheikletal.[16]</td><td rowspan=1 colspan=1>Deformableobjectmanipulation(cancer surgery)</td><td rowspan=1 colspan=1>EncodedRGB</td><td rowspan=1 colspan=1>Jointsveloci-ties</td><td rowspan=1 colspan=1>Visual  sim-to-realgapwasnotbridgedinsurgery.</td><td rowspan=1 colspan=1>Camera calibration hashuge effect.</td><td rowspan=1 colspan=1>Encode sim image (to belike real) using DCL (typeof GANs). Train policy onencoded images from sim.</td></tr><tr><td rowspan=1 colspan=1>Zhang etal.[17]</td><td rowspan=1 colspan=1>Reaching a tar- get in a changingenvironment, mo-tion planning</td><td rowspan=1 colspan=1>RGBD</td><td rowspan=1 colspan=1>3dbound-ing box</td><td rowspan=1 colspan=1>Agnostic    tothe   geometryandappearancerepresentationof obstacles andtarget.</td><td rowspan=1 colspan=1>Bbox shape is “square&quot;,soit cannot handle complexshapes.Can&#x27;t be used withlidar.</td><td rowspan=1 colspan=1>Vision-basedactor-criticframework estimates the3D bounding boxesofobstacles and targets fromthe RGB-D input.</td></tr><tr><td rowspan=1 colspan=1>Huy Haal.[23]</td><td rowspan=1 colspan=1>Transporttaskwith five novelobjects</td><td rowspan=1 colspan=1>Tasktext</td><td rowspan=1 colspan=1>Commandsto robot</td><td rowspan=1 colspan=1>ApplyingLLMto manipulation</td><td rowspan=1 colspan=1>Dataset generation usesprivileged info</td><td rowspan=1 colspan=1>Generate code for task.Generate code for successdetector (retry if fail).2phases: generate data, dis-till data to policy (multi-task,visio-linguo-motor).</td></tr><tr><td rowspan=1 colspan=1>LiqianMaetal. [24]</td><td rowspan=1 colspan=1>Manipulatean     unseenarticulated objectinrealworldwith no humandemonstrations</td><td rowspan=1 colspan=1>2pointclouds</td><td rowspan=1 colspan=1>Trajectory</td><td rowspan=1 colspan=1>Solvinglong-horizonmanipulationtasks</td><td rowspan=1 colspan=1>Low precision</td><td rowspan=1 colspan=1>Create 3d mesh with jointsfrom 2 point clouds. Givethis mesh to arm.Armlearns to move joints.</td></tr><tr><td rowspan=1 colspan=1>Juanetal. [25]</td><td rowspan=1 colspan=1>sim2sim:Pendulum,Walker2d,HalfCheetah;sim2real: Reach.</td><td rowspan=1 colspan=1>RGBcameraongripper</td><td rowspan=1 colspan=1>Gripperpositionandrotation</td><td rowspan=1 colspan=1>Sim2realdynamictransfer     ispoorly explored</td><td rowspan=1 colspan=1>Assumes state space is thesame in sim and real</td><td rowspan=1 colspan=1>Train openai gym in sim1,test in sim2 with differ-ent gravity， friction. Usedynamics model,rewardmodel, progressive NN forpolicy,2 replay buffers.</td></tr></table>

# B. Robotic Navigation

Sim-to-real transfer for robotic navigation encompasses tasks like mapless navigation, obstacle avoidance, and autonomous exploration. Techniques such as curriculum learning, where the complexity of tasks is gradually increased, and incremental environment complexity have shown promise in transferring navigation policies from simulation to reality. These methods help robots navigate unfamiliar and dynamic environments effectively. Applications in this domain include autonomous vehicles, drones, and service robots operating in dynamic and unpredictable environments [26].

# C. Other Applications

Sim-to-real transfer has a wide range of applications beyond manipulation and navigation. For instance, it can be used in tactile sensing, where robots need to interpret and respond to physical touch [27]. Multi-agent systems also benefit from sim-to-real transfer, enabling coordinated actions and communications in tasks such as search and rescue or industrial automation. Other emerging applications include agricultural robotics, where robots perform tasks like crop monitoring and harvesting, and environmental monitoring, where robots collect data in challenging and hazardous environments.

# V. TRANSFERRING PRIVILEGED INFORMATION USING WORLD MODELS, DISTILLATION, AND RNNS

# A. World Models

World models create internal representations of the environment, predicting future states from sequences of actions. They leverage privileged information from simulations, such as exact physical properties, to train robust policies. When applied to real-world tasks, these models generalize well, even in the absence of detailed information. World models can incorporate elements like latent space representations and predictive modeling to enhance their ability to simulate and anticipate future states, thus improving the robustness of the learned policies [28, 24, 25].

# B. Knowledge Distillation

Knowledge distillation transfers knowledge from a larger, complex model (teacher) to a smaller, efficient model (student) that relies on observable data. This process retains crucial information without needing privileged information during real-world deployment, making it ideal for sim-to-real transfer. The distilled model benefits from the teacher model’s comprehensive understanding of the task, while being lightweight and efficient enough for real-time deployment on resourceconstrained platforms [23].

# C. Recurrent Neural Networks (RNNs)

RNNs process sequences of data, maintaining a hidden state that captures information from previous inputs [29]. They are used to predict privileged information from observable data, enabling real-time adaptation to real-world dynamics. This capability makes RNNs particularly useful in sim-to-real transfer for tasks requiring continuous adjustment based on temporal patterns. RNNs can model temporal dependencies and long-term correlations in the data, which are crucial for tasks involving sequential decision-making and real-time control [8, 30].

# D. Integrative Approach

Combining world models, knowledge distillation, and RNNs offers a robust strategy for sim-to-real transfer. The world model uses simulation data to train comprehensive policies, knowledge distillation simplifies the model for real-world use, and RNNs dynamically infer hidden parameters during deployment. This integrative approach ensures robust policies that can adapt to real-world variations effectively. By leveraging the strengths of each technique, the integrative approach enhances the robustness, efficiency, and adaptability of the learned policies, making them suitable for a wide range of real-world applications.

# VI. EVALUATION METRICS AND BENCHMARKING

Evaluating the performance and robustness of models and techniques in sim-to-real transfer for robotic manipulation is essential. This chapter outlines the key evaluation metrics and benchmarking strategies used to assess the effectiveness of sim-to-real transfer methodologies.

# A. Evaluation Metrics

Simulated vs. Real-World Performance:

• Transfer Success Rate: measures the proportion of tasks completed in the real world relative to the simulation [31]. • Task Completion Time and Error Rate: quantifies efficiency and accuracy of robotic performance, vital in assembly systems for benchmarking [32].

Robustness and Generalization:

• Robustness to Variations: Evaluates the model’s ability to handle real-world variations and disturbances that were not encountered during training [33]. • Generalization Capability: evaluates model performance on unseen tasks and environments beyond training [34].

Efficiency and Scalability:

• Computational Efficiency: measures the computational resources, such as processing time and memory usage, required for training and deploying the model [17]. • Scalability: evaluates the model’s ability to adapt to more complex tasks or larger environments without significant performance loss.

# B. Benchmarking Strategies

Standardized Benchmarks:

• Common Datasets and Tasks: using standardized datasets and tasks, such as those from OpenAI Gym, to ensure comparability of results. • Benchmarking Platforms: platforms like the DARPA Robotics Challenge offer standardized tasks and metrics for evaluating sim-to-real transfer techniques.

Real-World Testing Protocols:

• Controlled Experiments: conducting experiments where specific variables are systematically varied to understand their impact on sim-to-real transfer techniques [35]. • Field Tests: deploying robots in real-world settings to evaluate their performance under natural conditions and operational constraints.

Cross-Domain Validation:

• Domain Adaptation Benchmarks: using benchmarks designed for domain adaptation to evaluate how well models transfer knowledge from sim to real-world settings [36]. • Multi-Task Benchmarks: assessing models across various tasks to understand their generalization capabilities and robustness.

# C. Case Studies and Comparative Analysis

Comparative Studies:

• Comparison of Techniques: comparing different simto-real transfer techniques, such as DR versus domain adaptation, to highlight their strengths and weaknesses. • Performance Trends: analyzing performance trends over time to find areas of improvement and future research needs.

Case Studies:

• Application-Specific Evaluations: detailed evaluations of specific applications, such as robotic grasping, navigation, and manipulation, to provide insights into practical challenges and solutions in sim-to-real transfer. • Industry Applications: case studies from various industries demonstrating the real-world impact and benefits of sim-to-real transfer techniques.

Incorporating detailed evaluation metrics and benchmarking strategies into sim-to-real transfer research is essential for assessing the effectiveness and robustness of developed models. The ongoing development of comprehensive evaluation methods will play a critical role in advancing the field and unlocking the full potential of sim-to-real transfer techniques in various robotic applications.

# VII. MAIN CHALLENGES AND FUTURE DIRECTIONS

Despite significant progress, sim-to-real transfer remains a complex and challenging field. Designing efficient simulations and randomization distributions is intricate, and many domain adaptation algorithms assume homogeneous feature spaces between source and target domains, which may not always be the case. Future research should focus on integrating different methods to leverage their combined strengths, exploring incremental complexity learning, and developing reward shaping techniques for complex tasks. Additionally, enhancing the realism of simulation environments and improving the robustness of transferred policies will be crucial for advancing this field. Other promising directions include exploring lifelong learning approaches, where models continuously learn and adapt to new tasks and environments, and developing more efficient algorithms for real-time adaptation and online learning.

# VIII. CONCLUSION

Sim-to-real transfer is essential for deploying deep RL policies in real-world robotics. While domain randomization is widely used, other approaches such as policy distillation, metalearning, and the use of world models and RNNs also show significant promise. Recent approaches include policy performance correlation, ”green-screening” backgrounds, alternative 3d representations, and video generation. Future research should aim to address the existing challenges and further refine these methods to improve the effectiveness and efficiency of sim-to-real transfer techniques. By continuing to advance these strategies, we can unlock the full potential of robotic systems in diverse and dynamic real-world environments. The ongoing development of robust, efficient, and adaptable simto-real transfer techniques will play a critical role in the widespread adoption and success of robotic systems across various industries and applications.

# REFERENCES

[1] Xuanlin Li et al. Evaluating Real-World Robot Manipulation Policies in Simulation. 2024. arXiv: 2405.05941.   
[2] Ben Mildenhall et al. NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis. 2020. arXiv: 2003.08934.   
[3] Bernhard Kerbl et al. 3D Gaussian Splatting for Real-Time Radiance Field Rendering. 2023. arXiv: 2308 . 04079.   
[4] Jad Abou-Chakra et al. Physically Embodied Gaussian Splatting: A Realtime Correctable World Model for Robotics. 2024. arXiv: 2406.10788.   
[5] Fangqi Zhu et al. IRASim: Learning Interactive Real-Robot Action Simulators. 2024. arXiv: 2406.14540.   
[6] Anton Zakharenkov and Ilya Makarov. “Deep Reinforcement Learning with DQN vs. PPO in VizDoom”. In: CINTI. 2021, pp. 000131–000136.   
[7] Ildar Kamaldinov and Ilya Makarov. “Deep Reinforcement Learning in Match-3 Game”. In: CoG. 2019, pp. 1–4.   
[8] Xue Bin Peng et al. “Sim-to-Real Transfer of Robotic Control with Dynamics Randomization”. In: 2018 IEEE International Conference on Robotics and Automation (ICRA). 2018, pp. 3803–3810. DOI: 10 . 1109 / ICRA . 2018.8460528.   
[9] Ricardo Garcia et al. “Robust Visual Sim-to-Real Transfer for Robotic Manipulation”. In: 2023 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS). 2023, pp. 992–999. DOI: 10.1109/IROS55552. 2023.10342471.   
[10] Yuqing Du et al. Auto-Tuned Sim-to-Real Transfer. 2021. arXiv: 2104.07662 [cs.RO].   
[11] Gabriele Tiboni et al. Domain Randomization via Entropy Maximization. 2024. arXiv: 2311 . 01885 [cs.LG].   
[12] Johann Huber et al. Domain Randomization for Sim2real Transfer of Automatically Generated Grasping Datasets. 2023. arXiv: 2310.04517.   
[13] Stephen James et al. “Sim-To-Real via Sim-To-Sim: Data-Efficient Robotic Grasping via Randomized-To-Canonical Adaptation Networks”. In: 2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). 2019, pp. 12619–12629. DOI: 10.1109/ CVPR.2019.01291.   
[14] David Liu, Yuzhong Chen, and Zihao Wu. “Digital Twin (DT)-CycleGAN: Enabling Zero-Shot Sim-to-Real Transfer of Visual Grasping Models”. In: IEEE Robotics and Automation Letters 8.5 (2023), pp. 2421– 2428. DOI: 10.1109/LRA.2023.3254460.   
[15] Xiongyu Xie et al. “Continual Invariant Image Mapping from Randomized Simulations for Sim2real Transfer in Robotic Manipulation”. In: 2023. URL: https://api. semanticscholar.org/CorpusID:259300488.   
[16] Paul Maria Scheikl et al. “Sim-to-Real Transfer for Visual Reinforcement Learning of Deformable Object Manipulation for Robot-Assisted Surgery”. In: IEEE Robotics and Automation Letters 8.2 (2023), pp. 560– 567. DOI: 10.1109/LRA.2022.3227873.   
[17] Tan Zhang et al. “Sim2real Learning of Obstacle Avoidance for Robotic Manipulators in Uncertain Environments”. In: IEEE Robotics and Automation Letters 7.1 (2022), pp. 65–72. DOI: 10.1109/LRA.2021.3116700.   
[18] Kai Chen et al. Sim-to-Real 6D Object Pose Estimation via Iterative Self-training for Robotic Bin Picking. 2022. arXiv: 2204.07049 [cs.RO].   
[19] OpenAI et al. Solving Rubik’s Cube with a Robot Hand. 2019. arXiv: 1910.07113 [cs.LG].   
[20] Ilya Makarov and Daniil Chernyshev. “Real-Time 3D Model Reconstruction and Mapping for Fashion”. In: TSP. 2020, pp. 133–138.   
[21] Ilya Makarov and Gleb Borisenko. “Depth Inpainting via Vision Transformer”. In: ISMAR-Adjunct. 2021, pp. 286–291.   
[22] Aleksei Karpov and Ilya Makarov. “Exploring Efficiency of Vision Transformers for Self-Supervised Monocular Depth Estimation”. In: ISMAR. 2022, pp. 711–719.   
[23] Huy Ha, Pete Florence, and Shuran Song. Scaling Up and Distilling Down: Language-Guided Robot Skill Acquisition. 2023. arXiv: 2307.14535 [cs.RO].   
[24] Liqian Ma et al. Sim2Real2: Actively Building Explicit Physics Model for Precise Articulated Object Manipulation. 2023. arXiv: 2302.10693 [cs.RO].   
[25] Rongshun Juan et al. “Sim-to-Real Policy and Reward Transfer with Adaptive Forward Dynamics Model”. In: 2023 IEEE International Conference on Robotics and Automation (ICRA). 2023, pp. 7212–7218. DOI: 10 . 1109/ICRA48891.2023.10161298.   
[26] John So et al. Sim-to-Real via Sim-to-Seg: End-to-end Off-road Autonomous Driving Without Real Data. 2022. arXiv: 2210.14721 [cs.LG].   
[27] Daniel Fernandes Gomes, Paolo Paoletti, and Shan Luo. Beyond Flat GelSight Sensors: Simulation of Optical Tactile Sensors of Complex Morphologies for Sim2Real Learning. 2023. arXiv: 2305.12605 [cs.RO].   
[28] Jun Yamada et al. TWIST: Teacher-Student World Model Distillation for Efficient Sim-to-Real Transfer. 2023. arXiv: 2311.03622 [cs.RO].   
[29] Ilya Makarov et al. “Self-supervised recurrent depth estimation with attention mechanisms”. In: PeerJ Computer Science 8 (2022).   
[30] Radian Gondokaryono et al. “Learning Nonprehensile Dynamic Manipulation: Sim2real Vision-Based Policy With a Surgical Robot”. In: IEEE Robotics and Automation Letters 8.10 (2023), pp. 6763–6770. DOI: 10.1109/ LRA.2023.3312038.   
[31] Ruihong Xiao et al. “One-shot sim-to-real transfer policy for robotic assembly via reinforcement learning with visual demonstration”. In: Robotica 42.4 (2024), pp. 1074–1093. DOI: 10.1017/S0263574724000092.   
[32] Kenneth Kimble et al. “Benchmarking Protocols for Evaluating Small Parts Robotic Assembly Systems”. In: IEEE Robotics and Automation Letters 5.2 (2020), pp. 883–889. DOI: 10.1109/LRA.2020.2965869.   
[33] Wenshuai Zhao, Jorge Pena Queralta, and Tomi West- ˜ erlund. “Sim-to-Real Transfer in Deep Reinforcement Learning for Robotics: a Survey”. In: 2020 IEEE Symposium Series on Computational Intelligence (SSCI). 2020, pp. 737–744. DOI: 10 . 1109 / SSCI47803 . 2020 . 9308468.   
[34] Xiangyu Yue et al. Domain Randomization and Pyramid Consistency: Simulation-to-Real Generalization without Accessing Target Domain Data. 2022. arXiv: 1909 . 00889 [cs.CV].   
[35] Yuejiang Liu et al. Sim-to-Real Causal Transfer: A Metric Learning Approach to Causally-Aware Interaction Representations. 2023. arXiv: 2312.04540 [cs.LG].   
[36] Runyu Ding et al. DODA: Data-oriented Sim-to-Real Domain Adaptation for 3D Semantic Segmentation. 2022. arXiv: 2204.01599 [cs.CV].   
[37] Andrei A. Rusu et al. Sim-to-Real Robot Learning from Pixels with Progressive Nets. 2018. arXiv: 1610.04286.   
[38] Nghia Vuong and Quang-Cuong Pham. Contact Reduction with Bounded Stiffness for Robust Sim-to-Real Transfer of Robot Assembly. 2023. arXiv: 2306.06675.   
[39] Minchan Kim et al. Pre- and post-contact policy decomposition for non-prehensile manipulation with zero-shot sim-to-real transfer. 2023. arXiv: 2309.02754.   
[40] Peter Schaldenbrand, James McCann, and Jean Oh. “FRIDA: A Collaborative Robot Painter with a Differentiable, Real2Sim2Real Planning Environment”. In: 2023 IEEE International Conference on Robotics and Automation (ICRA). 2023, pp. 11712–11718. DOI: 10. 1109/ICRA48891.2023.10160702.   
[41] Elie Aljalbout et al. “On the Role of the Action Space in Robot Manipulation Learning and Sim-to-Real Transfer”. In: IEEE Robotics and Automation Letters (2024). DOI: 10.1109/lra.2024.3398428.
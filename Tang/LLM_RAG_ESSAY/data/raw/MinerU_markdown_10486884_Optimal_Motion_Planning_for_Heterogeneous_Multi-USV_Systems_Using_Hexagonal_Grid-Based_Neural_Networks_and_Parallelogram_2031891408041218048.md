# Optimal Motion Planning for Heterogeneous Multi-USV Systems Using Hexagonal Grid-Based Neural Networks and Parallelogram Law Under Ocean Currents

Danjie $\mathrm { Z h u } ^ { \textregistered }$ and Ya-Jun Pan , Senior Member, IEEE 

Abstract—This article addresses the challenge of enhancing collaboration efficiency within a heterogeneous system of multiple unmanned surface vehicles (USVs) while accounting for the impact of ocean currents. In this context, this article introduces an intelligent algorithm called the hexagonal gridbased neural network with parallelogram law (HGNNPL). The algorithm comprises three key components: 1) a bio-inspired neural network (BINN) designed to predict an optimal collisionfree path for a multi-USV system, which operates based on hexagonal partitioning grids, ensuring smooth navigation without collisions; 2) an adjustment component plays a crucial role in correcting deviations caused by ocean currents and calculating the associated energy consumption; and 3) an optimal task assignment component responsible for assigning task objectives to the USVs, where distance determined by the BINN and the energy consumption are involved as motion planning costs. This article presents simulation results that compare the performance of the proposed algorithm with an existing algorithm based on square grids, which does not account for the elimination of ocean current effects. These results illustrate the practical effectiveness of the proposed method. 

Index Terms—Heterogeneous system, hexagonal grids, motion planning, neural network (NN), ocean current effect, task assignment, unmanned surface vehicle (USV). 

# I. INTRODUCTION

HE PROBLEMS of motion planning and task assignment for multiple unmanned surface vehicles (USVs) in marine systems have been increasingly studied in recent years [1], [2]. Due to the complexity of the marine environment, the efficiency and optimization of USV operations in a multi-USV system when assigning and navigating to multiple task objectives have to be considered, which is usually realized by achieving the shortest possible total distance or the lowest possible energy consumption for the USVs [3], [4]. Moreover, 

Manuscript received 9 November 2023; accepted 21 February 2024. Date of publication 1 April 2024; date of current version 18 December 2024. This work was supported by the Natural Sciences and Engineering Research Council (NSERC) of Canada. This article was recommended by Associate Editor J. Wang. (Corresponding author: Ya-Jun Pan.) 

The authors are with the Advanced Control and Mechatronics Laboratory, Department of Mechanical Engineering, Dalhousie University, Halifax, NS B3H 4R2, Canada (e-mail: danjie@dal.ca; yajun.pan@dal.ca). 

Color versions of one or more figures in this article are available at https://doi.org/10.1109/TSMC.2024.3375282. 

Digital Object Identifier 10.1109/TSMC.2024.3375282 

environmental factors, such as ocean currents, have to be involved in the planning to give a more applicable solution. 

Among the methods that usually be applied in the motion planning of a multivehicle system, the Dijkstra algorithm is one of the most basic path planning methods that determines the optimized path by searching all feasible solutions through the grid-based nodes [5]. Improved path planning methods, such as $\mathbf { A } ^ { * }$ , have been proposed, where the heuristic cost is involved to shrink the search space for efficiency improvement [6]. Fast discrete path planning in a gridded ocean environment for AUVs has been realized with a neural network (NN) and integrated MPC; optimal motion planning and task assignment are realized in a multi-UUV system through an NN-based algorithm in the ocean area, however, the low visibility and unpredictability in the marine environment amplify the impact of disturbances, such as currents and unexpected obstacles, making them substantial and impossible to disregard [7], [8], [9]. As a result, traditional grid-based motion planning methods, which rely on high accuracy and consistent maps, are not suitable for USVs. 

Therefore, considering the improvement of conventional grid-based path planning methods, hexagonal grids have been gaining popularity in recent years due to their numerous advantages over traditional square grids in various applications, such as board games, video games, and even urban planning [10], [11]. Hexagonal grids demonstrate higher spatial efficiency by covering more ground with fewer hexagonal tiles compared to square grids. The advanced partitioning method also offers better connectivity between adjacent cells than the square grids as the former has six neighbors while the latter has only four [12]. Moreover, the hexagonal grids have no diagonal bias while the square grids always perform differently when performing the diagonal movement, which provides more flexibility for the hexagonal grids in design and adaption to different practical requirements [13], [14]. For example, the hexagonal grids can realize a map edge that approaches the circular sensing range of the USV sensors in marine environments [15]. 

Motivated by the complex environmental factors in marine systems, such as the ocean current effect, while achieving efficient and optimal motion planning and task assignment for a multi-USV system, the bio-inspired NN (BINN) is introduced as a feasible methodology. In contrast to conventional 

intelligent methods like $\mathbf { A } ^ { * }$ , genetic algorithms (GAs), reinforcement learning (RL), NNs, or self-organizing maps (SOMs), BINN offers real-time insights into the impact of marine environmental factors, such as currents and obstacles, without the need for high-quality data inputs [16], [17], [18], [19]. The continuous updating of neuron states in the BINN enables immediate responses and diminishes complexity by constraining the exploration zone in a defined scope [20], [21]. The BINN method proves highly suitable for real-time applications in multi-USV systems, which realizes efficient task assignment by deducing the optimal motion planning solution for each vehicle toward its respective task objective. Compared to traditional grid-based methods that rely on high accuracy and consistent maps, BINN eliminates the current effect and allows for high-efficiency collaboration among multiple USVs. Overall, the acceptable computation complexity of BINNbased methods makes it an effective solution for multi-USV systems in marine environments [8], [20]. 

This article introduces an intelligent algorithm, hexagonal grid-based BINN and parallelogram law (HGNNPL), for optimal task assignment and motion planning in a heterogeneous multi-USV system, considering different velocities and the impact of currents. The hexagonal grid-based BINN is employed to establish a map model, optimizing paths for the shortest distance, and lowest energy consumption, while avoiding obstacles. The algorithm integrates current-effect mitigation within the BINN to compute energy consumption, ensuring optimal motion planning results. The use of hexagonal grids enhances search efficiency, reduces bias, and increases flexibility. The optimal task assignment is derived based on energy consumption and path distances from the current-effect-eliminated algorithm. Simulation results in Section III demonstrate the effectiveness of the proposed approach, with comparisons to algorithms without current effect elimination. 

# II. ALGORITHM DESIGN

In this section, the marine environment for the USV task assignment and path planning is modeled in the form of hexagonal grids, with the NN established accordingly. The proposed algorithm consists of three components: 1) a hexagonal grid-based optimal path planning without collisions; 2) a current effect elimination component; and 3) a task assignment component deducted on the planning cost given by 1) and 2). 

# A. Map Modeling Based on Hexagonal Partitioning Grids

For a multi-USV system, a two-dimensional (2-D) gridbased map is applied to model the sea surface area. The grid is made up of hexagons, each hexagon can be either fully occupied or not occupied by obstacles, as given in Fig. 1. This hexagonal partitioning grid-based map allows for easy addressing of the positions of both USVs and task objectives (targets) using an “even-r horizontal” coordinate system. The advantage of the hexagonal grid lies in its ability to tessellate the plane more efficiently, allowing for a more optimal allocation of neurons in the network. With a greater coverage area per neuron, the hexagonal grid can provide more 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/e7b271eb1f7497529452cf01314bae286930994dcda1ca03382cc297f038c6cf.jpg)



Fig. 1. Hexagonal grid-based map for a heterogeneous multi-USV system. Vehicle grids in different blues: heterogeneous USVs; dash line with arrows: currents.


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/fce8449b5d43515dd18b26a554e77e6057a224f66a22f6bf0e0d8407fc5405d6.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/dd7d656aeb95e62589b370f77e1cd1b0854fe50986812cd41fd123adcb5c0641.jpg)



(b)



Fig. 2. Hexagonal partitioning cell structure and comparison to square cells. (a) Hexagonal partitioning. (b) Square partitioning. p: perimeter of a cell.


accurate representations of the environment and better capture the underlying spatial relationships. 

The grid-based map serves as the foundation for constructing a BINN system, with each grid representing a neuron in the network (Fig. 2). Specifically, the ith grid corresponds to the ith neuron in the network. The information carried by each neuron is transmitted to its six adjacent neurons within a receptive range, depicted by a circle of radius $\sqrt { 3 } \times$ side length in Fig. 2(a). Upon activation of a neuron, one of the six adjacent neurons will be activated and awaiting to receive the transmitted information. The selection of the next activated neuron and the subsequent position grid is determined by an intelligent algorithm proposed in the study in Section II-B. 

When comparing the square partitioning grid-based BINN to the hexagonal partitioning grid-based BINN, it can be observed that the hexagonal grid offers a larger coverage area for each neuron when the perimeters of both grids are the same. This coverage difference is illustrated in Fig. 2, where Fig. 2(a) represents the hexagonal cell structure, and Fig. 2(b) represents the square cell structure. The larger coverage area of each neuron in the hexagonal grid-based BINN results in a reduced searching space compared to the square gridbased BINN. This reduction in searching space significantly improves the efficiency of the hexagonal grid-based BINN algorithm. 

# B. Hexagonal Grid-Based Neural Networks and Parallelogram Law Design

The proposed HGNNPL algorithm can be applied based on the grid-based NN model. The schematic of the HGNNPL 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/5a79a25d564d50ff5953230b3f65c1063b164a340943fcd67e2b161f6f164be2.jpg)



Fig. 3. Schematic of the proposed HGNNPL algorithm designed for a multi-USV system.


algorithm is shown in Fig. 3, which can be mainly divided into three components: 1) a BINN-based algorithm component that deducts the optimal motion of shortest possible path distances and lowest possible energy consumption without collisions; 2) a correction component that counteracts the deviation caused by ocean currents while simultaneously determining the energy consumption; and 3) a task assignment component that based on the navigation cost given by 1) and 2). 

1) Path Planning on Bio-Inspired Neural Network : The BINN path planning algorithm is formulated on the model in the previous section, employing a discrete-time Hopfieldtype NN algorithm [22]. The objective of the algorithm is to determine the most optimal path, ensuring the shortest distance and avoiding obstacles. The initial positions, as well as the target positions, are initially known and marked on the map. The map accommodates unknown obstacle positions and shapes, which become apparent as the vehicle detects them during the planning process. The current effect is also considered during the planning by switching to the neuron that consumes less energy when deriving the same residual length as others. Hence, the dynamic model of the BINN can be defined as 

$$
N _ {i} (t + 1) = N _ {j} (t) + g \left(e ^ {(- | | i - T | |)} + J _ {i}\right) \tag {1}
$$

where $N _ { i } ( t + 1 )$ is the neural activity of the ith neuron at the time $t + 1 ; N _ { j } ( t )$ is the neural activity of the jth neuron at the time t. The number i ranges from 1 to 6, referring to the six adjacent neurons of the activated jth neuron on the hexagonal map [see Fig. 2(a)]. Moreover, $\vert \vert i - T \vert \vert$ is the distance between the ith neuron and the task objective T, where $| | i - T | | =$ $| x _ { i } - x _ { T } | + | y _ { i } - y _ { T } |$ . 

The transfer function $g ( x )$ is 

$$
g (x) = \left\{ \begin{array}{l l} - 1, & x <   0 \\ k _ {g} x, & x \geq 0 \end{array} \right. \tag {2}
$$

where $k _ { g }$ is a constant chosen between 0 and 1. 

The external input to the ith neuron $J _ { i }$ is determined according to the condition of the obstacle occupancy and the completeness of the searched status for the current neuron 

$$
J _ {i} = \left\{ \begin{array}{l l} - 1, & \text {i f o b s t a c l e s} \\ 0, & \text {i f s e a r c h e d} \\ + 1, & \text {i f u n s e a r c h e d .} \end{array} \right. \tag {3}
$$

When a vehicle is deciding where to go next on a 2-D map, it can consider the six nearby neurons that are adjacent to its current position, and the neuron with the highest activity among the six will be chosen (1). 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/9cd441656c19cce1cf6253124661296e0dd51d6c7143a1bf73f5e5f3a8be800e.jpg)



Fig. 4. Hexagonal partitioning cell structure and comparison to square cells when considering collisions.


Despite the advantage of a larger searching area and higher efficiency of the hexagonal grid-based BINN shown in Fig. 2, another reason for choosing the 6-neuron-based BINN is due to its good performance in avoiding possible collisions. As shown in Fig. 4, in the commonly used 8-grid-based path planning method, encountering an obstacle at one of the eight adjacent grids creates two neighboring grids that become “dangerous areas” that cannot be passed by the vehicle to avoid edge collisions. With an increase in obstacles, these dangerous areas also increase, which greatly reduces the flexibility of the vehicle (Fig. 4). However, in the six-neuron-based BINN, there is no need to worry about edge collisions regardless of the increase in obstacle areas. The even distance between each of the six neurons in hexagonal coordinates simplifies the consideration of distance cost. The 8-grid-based system, on the other hand, requires the consideration of differences when choosing diagonal directions. Additionally, the even distribution of transition angles in hexagonal grids ensures that the vehicle’s heading direction changes smoothly, therefore, the vehicle experiences less abrupt changes in direction and trajectory, leading to smoother path curves. By avoiding sudden and drastic changes in heading direction, the hexagonal grid-based algorithm provides more seamless and efficient navigation through the environment, which also contributes to reduced energy consumption and overall better performance in a multi-USV systems. 

2) Current Effect Elimination on Parallelogram Law: On the BINN map, at each step, the off-track actual velocity, denoted as $\vec { \nu } _ { \mathrm { a c t } }$ (in red), is formed by the directional and 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/c2bed52eadd91e98be4a6969f667233eda490dc795a0e2875f58a9786a2a8855.jpg)



Fig. 5. Elimination of the ocean current effect by introducing a third party adjustment velocity vector $\vec { \nu } _ { \mathrm { a d j } }$ in 2-D modeling.


magnitude differences between the velocity vector of the currents $\vec { \nu } _ { \mathrm { c u r } }$ (in blue) and the desired velocity vector $\vec { \nu } _ { d }$ (in black). This deviation from the intended sailing route induced by $\vec { \nu } _ { \mathrm { a c t } }$ can lead to unexpected collisions or deviations in the path planning task, as shown in Fig. 5. 

The adjustment velocity vector, $\vec { \nu } _ { \mathrm { a d j } }$ (in green), is applied to counteract the off-track effect of $\vec { \nu } _ { \mathrm { c u r } }$ using parallelogram law (Fig. 5). The magnitude of $\vec { \nu } _ { d }$ can be given at the initial state, with its direction addressed using the BINN method (1). Denote the coordinates of $\vec { \nu } _ { d }$ as $( x _ { d } , y _ { d } )$ , and the coordinates of $\vec { \nu } _ { \mathrm { c u r } }$ as $( x _ { \mathrm { c u r } } , ~ y _ { \mathrm { c u r } } )$ , the position of $\vec { \nu } _ { \mathrm { a d j } }$ can be obtained to realize the current effect elimination as 

$$
\vec {v} _ {\text {a d j}}: \left(x _ {d} - x _ {\text {c u r}}, y _ {d} - y _ {\text {c u r}}\right) \tag {4}
$$

where $\vec { \nu } _ { \mathrm { c u r } }$ is collected based on the environment. 

Once the adjustment vector is confirmed, the energy consumption can be involved such that the path planning algorithm of conventional in (1) is updated into a motion planning strategy as 

$$
N _ {i} (t + 1) = N _ {j} (t) + g \left(e ^ {(- | | i - T | | + E (\bar {\nu} _ {\mathrm {a d j}}))} + J _ {i}\right) \tag {5}
$$

where $E ( \vec { \nu } _ { \mathrm { a d j } } )$ represents the energy consumption brought by the adjustment velocity vector $\vec { \nu } _ { \mathrm { a d j } }$ that balances the effect of currents at each position. 

The energy consumption function can only be effective when minimum residual paths, $| | i - T | | _ { \mathrm { m i n } }$ , are repeatedly performed at multiple possible neurons, which is defined as a switching function. The energy consumed is addressed by the module of the adjustment velocity vector $| | \vec { \nu } _ { \mathrm { a d j } } | |$ , which considers both its length and direction. Under the condition of a heterogeneous system, the speed of different USVs is involved, where the USV speed at each neuron $s _ { i }$ , which is always a constant value, is added as a coefficient to the energy consumption function as 

$$
E \left(\vec {v} _ {\mathrm {a d j}}\right) = \left\{ \begin{array}{l l} k _ {e} | | \vec {v} _ {\mathrm {a d j}} | |, & \text {i f} | | i - T | | _ {\min } \text {r e p e a t d l y e x i s t s} \\ \frac {k _ {e}}{s (i) \times | | \vec {v} _ {\mathrm {a d j}} | |}, & \text {i f n e x t n e u r o n a d d r e s s e d} \end{array} \right. \tag {6}
$$

where $k _ { e } ~ \in ~ [ 0 , 1 ]$ when picking the next neuron. Energy consumption is not considered if $k _ { e } = 0$ . At the time when the next neuron is confirmed, the speed function at ith neuron $s ( i ) ,$ ) counts the energy cost by the USV kinematics, where in this study the energy consumption arises with the USV velocity increment. 

When the value of $f ( e ^ { ( - | | i - T | | ) } { + } J _ { i } )$ that contains the residual length and obstacle information of the six neighboring neurons appears to have multiple minimums, $E ( \vec { \nu } _ { \mathrm { a d j } } ) ~ = ~ k _ { e } | | \vec { \nu } _ { \mathrm { a d j } } | |$ will take effect to help compare and choose the neuron that consumes the lowest energy as well as the highest activity; once the neuron of the lowest $\vec { \nu } _ { \mathrm { a d j } }$ energy is addressed, $E ( \vec { \nu } _ { \mathrm { a d j } } ) = ( k _ { e } / [ s ( i ) \times | | \vec { \nu } _ { \mathrm { a d j } } | | ] )$ that computes the energy cost in reverse proportional manner will be added to the neuron activity. 

3) Task Assignment on Hungarian Algorithm: The task assignment in a multivehicle system can be accomplished using the Hungarian method, also known as the Kuhn–Munkres algorithm [23], [24]. This algorithm has a polynomial time complexity of $O ( n ^ { 3 } )$ , which is suitable for USV task assignment. Furthermore, the Hungarian algorithm guarantees optimal assignment results with the lowest total cost. 

The activity value accumulated by the BINN algorithm at each target encodes information about path lengths, obstacles, and energy consumption resulting from the adjustment velocity vector. By using (6), the energy consumption can be calculated using (7) and the definition of $\vec { \nu } _ { \mathrm { a d j } }$ as described in the previous section. This information can then be used to formulate the cost function for motion planning along each route from the USV to the target as 

$$
\begin{array}{l} c \left(V _ {p}, T _ {q}\right) = N _ {T _ {q}} = \sum_ {V _ {p}} ^ {T _ {q}} N _ {j} (t) \\ = \sum_ {V _ {p}} ^ {T _ {q}} f \left(e ^ {(- | | i - T | | + E (\vec {v} _ {\mathrm {a d j}}))} + J _ {i}\right) \\ 1 \leq p \leq n, 1 \leq q \leq m \tag {7} \\ \end{array}
$$

where $c ( V _ { p } , T _ { q } )$ represents the cost of the pth vehicle, $V _ { p }$ , to the qth target, $T _ { q }$ ; and $E ( \vec { \nu } _ { \mathrm { a d j } } )$ computes the energy consumption at each position accumulated along the planning route from $V _ { p }$ to $T _ { q }$ (6). 

The cost of each route can be written into a cost matrix C as 

$$
\mathbf {C} = \left[ \begin{array}{c c c c} c _ {1 1} & c _ {1 2} & \dots & c _ {1 n} \\ c _ {2 1} & c _ {2 2} & \dots & c _ {2 n} \\ \cdot & \cdot & & \cdot \\ \cdot & & \cdot & \cdot \\ \cdot & & & \cdot \\ c _ {m 1} & c _ {m 2} & \dots & c _ {m n} \end{array} \right] \tag {8}
$$

where C represents a cost matrix that contains all cost values from each vehicle to each target; $m$ is the target quantity; and $n$ is the vehicle quantity. 

Therefore, the task assignment problem is to address the optimal combination of the total cost when each target is assigned to a USV in an unrepeatable manner, which can be formulated as 

$$
\min  \sum_ {p = 1} ^ {m} \sum_ {q = 1} ^ {n} c _ {p q} x _ {p q} \quad \text {s . t .} \sum_ {p = 1} ^ {m} x _ {p q} = m \tag {9}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/ba2211617ff3f3ed0c9dbccab8ba55792da7c245a3e8ab8f88134f148ab26a59.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/868bae6d2a5a0e612d845b7a186785b5f523a35ae30cd379786aa8069d500d9b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/c43024b666a875dc80feb30bca9d411958d07233a4e65886a0a4ade3e52b9b73.jpg)



（c）



Fig. 6. Planning results given by the HGNNPL, SGNNPL, and conventional algorithms with static currents of different directions (yellow stars: collisions; blue dash lines with arrows: current flows and their directions). The direction of currents (counterclockwise). (a) $3 0 ^ { \circ }$ . (b) $1 5 0 ^ { \circ }$ . (c) $2 7 0 ^ { \circ }$ .


where $c _ { p q } , x _ { p q }$ is defined as 

$$
x _ {p q} = \left\{ \begin{array}{l} 1, \text {i f} p _ {\mathrm {t h}} V \text {i s a s s i g n e d t o} q _ {\mathrm {t h}} T \\ 0, \text {o t h e r c a s e s} \end{array} \right. \tag {10}
$$

where $T$ represents the target, V represents the vehicle, and $m$ is the number of targets. The total cost is the combination of the cost for all possible assignments between the vehicle groups and the targets. By minimizing the total cost, the optimal assignment among the vehicle groups can be determined, resulting in the shortest possible total distance, the lowest possible collisions, and the least amount of energy consumption while taking into account the effects of ocean currents. 

For the Hungarian task assignment algorithm for finding the lowest cost combination applied in this study, the output should be an optimal combination of the element $c _ { p q }$ with minimum total cost. 

Hence, the applied Hungarian algorithm is generated in the steps displaying as follows: 

# Initialization:

1) First, the cost matrix C is reformulated as a square matrix of $n \times n$ , where $n$ is the number of vehicles, which is assumed to be greater than or equal to the number of targets m. 

2) The minimum value of each row and column in the matrix is found, and the corresponding minimum value is subtracted from every element in the row or column to ensure that each row and column contains at least one zero. 

# Iteration:

3) The minimum number of lines required to cover all the zeros in the matrix is identified. 

4) If the number of lines required to cover the zeros is equal to $n$ , the iteration is stopped, and the algorithm proceeds to the next step. Otherwise, the algorithm returns to Step 3). 

# Pick Solution:

5) An uncovered zero is selected, denoted by $c _ { p q }$ , and the row $p$ and column $q$ containing this zero are marked. 

6) The row $p$ and column $q$ containing the selected element $c _ { p q }$ are removed from the current matrix to form a new matrix, known as the residual matrix. 

7) If the number of selected elements is equal to m, the algorithm terminates and outputs the corresponding cost 

element combination. Otherwise, the algorithm returns to step 5) and repeats the process on the residual matrix. 

Overall, the Hungarian method algorithm aims to find the optimal assignment between the vehicles and targets, where the total cost is minimized, taking into account the shortest possible distance, the lowest possible collisions, and energy consumption under the effect of currents. 

# III. SIMULATION RESULTS AND ANALYSIS

In this section, the simulation results of the HGNNPL algorithm are presented. Planning results deducted by the algorithm of square grid-based NN and parallelogram law (SGNNPL), which is presented in [9], and the square gridbased algorithm without current effect consideration, denoted as the conventional method, are also given. The grid unit for the HGNNPL and SGNNPL algorithms is of the same perimeter to perform fair comparison results, as depicted in Fig. 2. Static or dynamic ocean currents of varying directions and velocities are applied. 

# A. Static Currents

In this section, the planning results for a multi-USV system under the effect of static currents are presented. As a baseline comparison, the conventional algorithm does not account for the effect of currents is considered. Moreover, the SGNNPL algorithm established on an 8-neuron-based BINN is compared to verify the efficiency of the HGNNPL. The experiments were conducted under different conditions of current direction and velocity, on a map with dimensions of 50 by 50 units. For constructing a heterogeneous system, the desired velocities $\nu _ { \mathrm { d } }$ of vehicles I and III are set to 1, and the vehicle II is set as 1.5 while the vehicle IV is set at 2, denoted by different color shades (Fig. 6). All units are presented in an arbitrary form. 

1) Currents of Different Directions: In Fig. 6, we present the planning results of a multi-USV system under different current directions of $3 0 ^ { \circ }$ , $1 5 0 ^ { \circ }$ , and $2 7 0 ^ { \circ }$ counterclockwise, with a constant current velocity of 0.1. The conventional algorithm without considering current effects (in grey) produces deviations in the vehicle trajectories, resulting in longer distances and higher energy consumption compared to the 


TABLE I PLANNING RESULTS UNDER THE EFFECT OF STATIC CURRENTS WITH DIFFERENT DIRECTIONS (C: COLLISION)


<table><tr><td>Direction</td><td colspan="3">30°</td><td colspan="3">150°</td><td colspan="3">270°</td></tr><tr><td>Algorithm Path</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td></tr><tr><td>I-A</td><td>17.32</td><td>17.49</td><td>18.22</td><td>17.32</td><td>17.49</td><td>18.11</td><td>17.32</td><td>17.49</td><td>18.11</td></tr><tr><td>II-B</td><td>13.86</td><td>14.49</td><td>14.56</td><td>13.86</td><td>14.49</td><td>16.76</td><td>13.86</td><td>14.49</td><td>15.21</td></tr><tr><td>IV-C</td><td>29.44</td><td>30.47</td><td>C</td><td>29.44</td><td>30.47</td><td>31.02</td><td>29.44</td><td>30.47</td><td>30.41</td></tr><tr><td>Total</td><td>60.62</td><td>62.45</td><td>C</td><td>60.62</td><td>62.45</td><td>65.89</td><td>60.62</td><td>62.45</td><td>63.73</td></tr></table>


TABLE II PLANNING RESULTS UNDER THE EFFECT OF STATIC CURRENTS WITH DIFFERENT VELOCITIES (C: COLLISION)


<table><tr><td>Velocity</td><td colspan="3">0.1</td><td colspan="3">0.4</td><td colspan="3">0.7</td></tr><tr><td>Algorithm Path</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td></tr><tr><td>I-A (II-A for case 0.7)</td><td>17.32</td><td>17.49</td><td>18.22</td><td>17.32</td><td>17.49</td><td>C</td><td>13.86</td><td>13.24</td><td>C</td></tr><tr><td>II-B (III-B for case 0.7)</td><td>13.86</td><td>14.49</td><td>14.56</td><td>13.86</td><td>14.49</td><td>16.04</td><td>19.05</td><td>20.23</td><td>C</td></tr><tr><td>IV-C</td><td>29.44</td><td>30.47</td><td>31.02</td><td>29.44</td><td>30.47</td><td>14.41</td><td>29.44</td><td>30.47</td><td>36.26</td></tr><tr><td>Total</td><td>60.62</td><td>62.45</td><td>65.89</td><td>60.62</td><td>62.45</td><td>C</td><td>62.35</td><td>63.94</td><td>C</td></tr></table>

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/b9f0520e6cf3596212408f876565d237e6f2e9b7257ce93e44efb54df4fcc642.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/8dc0397c8f5abe2e1cdcc46422a5712e80f668de315da8968804a824e20947ca.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/e235e8be9aef482810ad24ca32073406a56dab5a5b2c399be7cf1567de1c37ce.jpg)



Fig. 7. Planning results given by the HGNNPL, SGNNPL, and conventional algorithms with static currents of different velocities. The velocity of currents (arbitrary unit). (a) 0.1. (b) 0.4. (c) 0.7.


optimal paths given by the HGNNPL algorithm (in orange). Furthermore, the deviations in the conventional algorithm are influenced by the current direction, with larger deviations observed when the current direction is further away from the desired heading direction of the vehicle toward the target, e.g., the path IV-C in Fig. 6(b). This is due to the fact that the current offers less assistance to the vehicle in reaching the target under such conditions. The conventional algorithm also leads to unexpected collisions with obstacles (indicated by yellow stars), which cannot be avoided due to the deviation (Table I). 

In contrast, the HGNNPL algorithm successfully navigates all vehicles along the supposed optimal paths with the shortest total distance consisting at 60.62, avoiding collisions with obstacles in all simulations, and consumes less energy with shorter distances compared to the SGNNPL algorithm (in black line) that is based on the BINN of eight neurons even when both of them successfully eliminate the effect of currents (Table I). The HGNNPL algorithm retunes the vehicle heading direction during the navigation to balance off the current effect while minimizing the distance traveled, moreover, the vehicle controlled by the HGNNPL performs smoother path curves due to its evenly distributed transition angle between every two neurons that in a hexagonal shape, thus resulting 

in less distances and energy consumption and more practical path solutions for the multi-USV system (Fig. 6). The results support the effectiveness of the proposed HGNNPL algorithm in achieving optimal task assignment and motion planning for multi-USV systems under different current directions, with potential practical applications in USV navigations. 

2) Currents of Different Velocities: In Fig. 7, we demonstrate the planning results of a multi-USV system under different current velocities of 0.1, 0.4, and 0.7, with the current direction set at $1 5 0 ^ { \circ }$ counterclockwise. 

As shown in the results of the conventional algorithm, the deviation in the vehicle trajectories increases with increasing current velocity. Furthermore, the conventional algorithm results in longer distances and higher energy consumption due to the growing flow rate, leading to unexpected collisions in some cases [Fig. 7(b) and (c)]. In the most extreme case, some vehicles fail to approach their targets due to the strong resistance caused by the high flow rate. However, the HGNNPL algorithm successfully eliminates the effects of currents, regardless of changes in direction or velocity. The multi-USV system controlled by the HGNNPL algorithm is able to retune its assignment considering the change of the flow rate, where vehicles are assigned to different targets due to their higher velocities and consumption of less energy 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/6905ada6c258d88841c71e064dacad87899fb3927f2198a72a7d524eb1b37257.jpg)



Fig. 8. Planning results given by the HGNNPL, SGNNPL, and conventional algorithms with dynamic currents.



TABLE III PLANNING RESULTS UNDER THE EFFECT OF DYNAMIC CURRENTS (UNIT: M, C: COLLISION, F: FAIL TO REACH THE TARGET WITHOUT COLLISIONS)


<table><tr><td>Algorithm Path</td><td>HGNNPL</td><td>SGNNPL</td><td>Conventional</td></tr><tr><td>I-A</td><td>17.32</td><td>17.49</td><td>22.39</td></tr><tr><td>II-B</td><td>13.86</td><td>14.49</td><td>C</td></tr><tr><td>IV-C</td><td>29.44</td><td>30.47</td><td>F</td></tr><tr><td>Total</td><td>60.62</td><td>62.45</td><td>C &amp; F</td></tr></table>

with the help of the growing currents [Fig. 7(c)]. Moreover, the shorter distance in total given by HGNNPL compared to SGNNPL and conventional algorithms also verifies the efficiency of the proposed method (Table II). 

Overall, these results demonstrate the effectiveness of the HGNNPL algorithm in achieving optimal task assignment and motion planning for heterogeneous multi-USV systems, regardless of changes in current direction or velocity, with potential applications in USV navigation under different flow rate conditions. 

# B. Dynamic Currents

The planning results are presented in Fig. 8 within a framework of dynamic ocean currents. In this scenario, constantly varying speeds and directions are implemented. The dynamic currents are represented as wave functions pointing from the bottom to the top as 

$$
x = 5 \sin (0. 1 y) + b \tag {11}
$$

where $b$ is a changing constant for currents to cover the entire map area. Direction of currents $\theta _ { \vec { \nu } _ { \mathrm { c u r } } }$ is addressed by the tangent line of the wave function at each position. 

Velocity of dynamic currents is defined as increasing along the $y .$ -axis 

$$
v _ {\bar {v} _ {\mathrm {c u r}}} = (y + 1) \times 0. 0 5. \tag {12}
$$

The results of the conventional algorithm exhibit significant vibrations influenced by the current flowing tendency, eventually leading to loss of control before reaching the target. This is evident when the current direction or velocity diverts the vehicle far from its intended heading direction, as observed in path IV-C in Fig. 8. In conventional scenarios with manageable current direction and flow rates (path I-A and II-B in Fig. 8), collisions, longer distances, and higher energy consumption occur compared to the HGNNPL cases. The HGNNPL algorithm consistently produces optimal planning results for the multi-USV system, yielding shorter distances than the 8-neuron-based SGNNPL method, even in the presence of dynamically changing currents with nonlinear directions and increasing flow rates (refer to Table III). This underscores the effectiveness of the HGNNPL method in mitigating the dynamic current effect under complex variations in current direction or velocity. 

In practical conditions, the dynamics of the currents might change when time varies, the HGNNPL can regulate itself by updating the vehicle, target positions, and current effect in an acceptable time range through the control center by receiving the information collected by the vehicles, and then send the regulated results to the vehicles accordingly, as is shown in Fig. 3. 

# IV. CONCLUSION

This article tackles the challenge of optimal task assignment and motion planning for a multi-USV system operating in underwater environments with ocean currents. The introduced HGNNPL algorithm effectively mitigates the impact of ocean currents, yielding optimal task assignment, and motion planning outcomes. The algorithm incorporates an adjustment component to counteract current-induced deviations and calculates the energy consumption, reflecting the cost of motion planning for each vehicle. Task assignment is then determined using the Hungarian algorithm based on motion planning costs. Simulation results showcase the algorithm’s effectiveness in eliminating current effects, preventing collisions, and facilitating efficient collaboration among heterogeneous vehicles, regardless of ocean current conditions and variations in USV velocities. In the future, more efficient collaboration among the USVs like dynamic collision avoidance, chasing, and hunting tasks will be involved. 

# REFERENCES



[1] J. Kim, “Target following and close monitoring using an unmanned surface vehicle,” IEEE Trans. Syst. Man Cybern., Syst., vol. 50, no. 11, pp. 4233–4242, Nov. 2020. 





[2] Z. Liu, Y. Zhang, C. Yuan, and J. Luo, “Adaptive path following control of unmanned surface vehicles considering environmental disturbances and system constraints,” IEEE Trans. Syst. Man Cybern., Syst., vol. 51, no. 1, pp. 339–353, Jan. 2021. 





[3] S. Petillo and H. Schmidt, “Exploiting adaptive and collaborative AUV autonomy for detection and characterization of internal waves,” IEEE J. Ocean. Eng., vol. 39, no. 1, pp. 150–164, Jan. 2014. [Online]. Available: http://dx.doi.org/10.1109/JOE.2013.2243251 





[4] Y. Wu, K. H. Low, and C. Lv, “Cooperative path planning for heterogeneous unmanned vehicles in a search-and-track mission aiming at an underwater target,” IEEE Trans. Veh. Technol., vol. 69, no. 6, pp. 6782–6787, Jun. 2020. 





[5] E. Dijkstra, “Communication with an automatic computer,” Ph.D. dissertation, Dept. Math. Phys., Univ. Amsterdam, Amsterdam, The Netherlands, 1959. 





[6] E. H. Peter, J. N. Nils, and R. Bertram, “A formal basis for the heuristic determination of minimum cost paths,” IEEE Trans. Syst. Sci. Cybern., vol. SSC-4, no. 2, pp. 100–107, Jul. 1968. [Online]. Available: http://dx.doi.org/10.1177/1729881419853181 





[7] A. Hasankhani, Y. Tang, Y. Huang, and J. Van Zwieten, “Real-time vertical path planning using model predictive control for an autonomous marine current turbine,” in Proc. IEEE Conf. Control Technol. Appl. (CCTA), Trieste, Italy, 2022, pp. 1166–1171. 





[8] P. Yao, K. Wu, and Y. Lou, “Path planning for multiple unmanned surface vehicles using Glasius bio-inspired neural network with Hungarian algorithm,” IEEE Syst. J., vol. 17, no. 3, pp. 3906–3917, Sep. 2023. 





[9] D. Zhu and S. X. Yang, “Current effect-eliminated optimal target assignment and motion planning for a multi-UUV system,” IEEE Trans. Intell. Transp. Syst., early access, Jan. 17, 2024, doi: 10.1109/TITS.2024.3351442. 





[10] J. Luo, W. Zhang, J. Su, and F. Xiang, “Hexagonal convolutional neural networks for hexagonal grids,” IEEE Access, vol. 7, pp. 142738–142749, 2019. 





[11] P. Duszak and B. Siemiatkowska, “The application of hexagonal grids in mobile robot navigation,” in Proc. Int. Conf. Mechatron., Cham, Switzerland, 2020, pp. 198–205. 





[12] L. Paull, S. Saeedi, M. Seto, and H. Li, “Sensor-driven online coverage planning for autonomous underwater vehicles,” IEEE/ASME Trans. Mechatron., vol. 18, no. 6, pp. 1827–1838, Dec. 2013. 





[13] Y. Wang, X. Yu, and X. Liang, “Design and implementation of global path planning system for unmanned surface vehicle among multiple task points,” Int. J. Veh. Autonomous Syst., vol. 14, no. 1, pp. 82–105, 2018. 





[14] F. Tang, X. You, X. Zhang, and K. Li, “Hexagon-based generalized Voronoi diagrams generation for path planning of intelligent agents,” Math. Problems Eng., vol. 2020, p. 13, Apr. 2020. [Online]. Available: https://doi.org/10.1155/2020/5750739 





[15] T. Li, M. Xia, J. Chen, S. Gao, and C. de Silva, “A hexagonal grid-based sampling planner for aquatic environmental monitoring using unmanned surface vehicles,” in Proc. IEEE Int. Conf. Syst., Man, Cybern. (SMC), Banff, AB, Canada, 2017, pp. 3683–3688. 





[16] H. Guo, Z. Mao, W. Ding, and P. Liu, “Optimal search path planning for unmanned surface vehicle based on an improved genetic algorithm,” Comput. Electr. Eng., vol. 79, pp. 197–206, Oct. 2019. 





[17] Y. Zhao, Y. Ma, and S. Hu, “USV formation and path-following control via deep reinforcement learning with random braking,” IEEE Trans. Neural Netw. Learn. Syst., vol. 32, no. 12, pp. 5468–5478, Dec. 2021. 





[18] J. Zhang, Y. Cui, G. Li, and J. Ren, “Dynamic path planning algorithm for unmanned surface vehicle under island–reef environment,” IEEE Trans. Aerosp. Electron. Syst., vol. 59, no. 5, pp. 7252–7268, Oct. 2023. 





[19] G. Xia, X. Sun, and X. Xia, “Multiple task assignment and path planning of a multiple unmanned surface vehicles system based on improved self-Organizing mapping and improved genetic algorithm,” J. Mar. Sci. Eng., vol. 9, no. 6, pp. 556–571, 2021. 





[20] J. Ni, L. Wu, P. Shi, and S. X. Yang, “A dynamic bioinspired neural network based real-time path planning method for autonomous underwater vehicles,” Comput. Intell. Neurosci., vol. 2017, p. 16, Feb. 2017. [Online]. Available: https://doi.org/10.1155/2017/9269742 





[21] D. Zhu, X. Cao, B. Sun, and C. Luo, “Biologically inspired selforganizing map applied to task assignment and path planning of an AUV system,” IEEE Trans. Cogn. Develop. Syst., vol. 10, no. 2, pp. 304–313, Jun. 2018. 





[22] D. Zhu and S. X. Yang, “Bio-inspired neural network-based optimal path planning for UUVs under the effect of ocean currents,” IEEE Trans. Veh. Technol., vol. 7, no. 2, pp. 231–239, Jun. 2022. [Online]. Available: http://dx.doi.org/10.1109/TIV.2021.3082151 





[23] H. Kuhn, “The Hungarian method for the assignment problem,” Nav. Res. Logist. Quart., vol. 2, nos. 1–2, pp. 83–97, 2018. 





[24] J. Munkres, “Algorithms for the assignment and transportation problems,” J. Soc. Ind. Appl. Math., vol. 5, no. 1, pp. 32–38, 1957. 



![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/c67c5c0283941fd5f6e9616b01d7727fa65b4b411023b58f189386823e318f17.jpg)


Danjie Zhu received the B.Sc. degree in material engineering from Donghua University, Shanghai, China, in 2017, the M.Sc. degree in material science from the University of California at Davis, Davis, CA, USA, in 2019, and the Ph.D. degree in engineering systems and computing from the University of Guelph, Guelph, ON, Canada, in 2022. 

She is currently working as a Postdoctoral Fellow with the Department of Mechanical Engineering, Dalhousie University, Halifax, NS, Canada. Her research interest relates to the intelligent control of marine vehicles. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-03-12/558fa370-b465-40b8-9655-7ba054994c3c/a38cad52666577d20fbf6f9f9608503c141c43c3c3b9cf867c75f8549878b4b1.jpg)


Ya-Jun Pan (Senior Member, IEEE) received the B.E. degree in mechanical engineering from Yanshan University, Qinhuangdao, China, in 1996, the M.E. degree in mechanical engineering from Zhejiang University, Hangzhou, China, in 1999, and the Ph.D. degree in electrical and computer engineering from the National University of Singapore, Singapore, in 2003. 

She is a Professor with the Department of Mechanical Engineering, Dalhousie University, Halifax, NS, Canada. She was a Postdoctoral Fellow with CNRS, Laboratoire d’Automatique de Grenoble, Paris, France, and the Department of Electrical and Computer Engineering, University of Alberta, Edmonton, AB, Canada. Her research interests are robust nonlinear control, cyber–physical systems, intelligent transportation systems, haptics, and collaborative multiple robotic systems. 

Prof. Pan has served as a Senior Editor and a Technical Editor for IEEE/ASME TRANSACTIONS ON MECHATRONICS, an Associate Editor for IEEE TRANSACTIONS ON CYBERNETICS, IEEE TRANSACTIONS ON INDUSTRIAL INFORMATICS, IEEE Industrial Electronics Magazine, and IEEE TRANSACTIONS ON INDUSTRIAL ELECTRONICS. She is a Fellow of Canadian Academy of Engineering, Engineering Institute of Canada, ASME, and CSME, and a registered Professional Engineer in Nova Scotia, Canada. 
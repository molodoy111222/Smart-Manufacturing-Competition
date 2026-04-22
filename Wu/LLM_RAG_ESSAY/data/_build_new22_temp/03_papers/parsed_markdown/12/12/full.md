# 2DOF-PID Adaptive Gain-Scheduling Control for Nonlinear Process with Dominant Delay

Mauricio Soria   
Departamento de Energ´ıa Electrica ´   
Escuela Politecnica Nacional´   
Quito, Ecuador   
mauricio.soria@epn.edu.ec   
Diego Ben´ıtez   
Colegio de Ciencias e Ingenierias   
Universidad San Francisco de Quito   
USFQ   
Quito, Ecuador   
dbenitez@usfq.edu.ec   
Oscar Camacho   
Colegio de Ciencias e Ingenierias   
Universidad San Francisco de Quito   
USFQ   
Quito, Ecuador   
ocamacho@usfq.edu.ec

Abstract—This paper presents an adaptive PID with two degrees-of-freedom (2DOF-PID) controller with gain scheduling for a non-linear mixing process with a dominant delay. The adaptive controller is compared to a classical PID and other improved PID schemes. A tracking task with external disturbances is carried out for a mixing tank with variable parameters and dominant dead time as a benchmark of a single-input and single-output (SISO) system through Simulink. The results indicate that the adaptive controller shows better conditions in the control challenge against other PID schemes. The efficacy of the controllers was studied by analyzing their tracking and regulatory responses.

Keywords—Adaptive control, gain scheduling, mixing process, 2DOF-PID, improved PID

# I. INTRODUCTION

Industrial process complexity is associated with non-linear behavior along with uncertainties in model parameters, not considered dynamics, and poorly characterized plant parameters, in addition to the presence of elevated delay, which can all decrease the effectiveness of traditional control strategies [1], [2].

The traditional PID controller can be adjusted by trial and error or using the characteristic parameters of the model near a specific operating point [3]. In situations involving highly nonlinear dynamic processes, it is possible that the PID controller may not achieve a stable response with adequate tracking or disturbance rejection [4]. However, as stated by [5], the efficiency of PID control is commonly related to the characteristics of dynamic systems, with most controllers based on models, and many industrial processes can be adequately represented by simplified dynamic models of first or second order [2], [3].

Conventional PID controllers, while widely used and effective for many applications, can suffer in specific scenarios [6]. Their limitations include: 1) established configurations that may not adjust to evolving procedures, 2) encounter difficulties with non-linear systems, and 3) possibility of control signal instability when setpoints are modified and actuator deterioration caused by oscillations. These limitations often necessitate modifications for optimal performance in process control applications. Therefore, the development of improved methodologies to design PID control systems, adaptive PID control rules, and self-tuning procedures remains a significant area of research.

Enhanced PID controller designs are proposed in [7]– [17]. More accurate responses to set-point changes and, even more substantial, a better behavior of PID during disturbance rejection are obtained for different analyzed control systems. [18] presents a PID with two degrees of freedom (2DOF-PID). Control systems with low undershoot and smooth signals are obtained. In [19] the authors illustrate the simplicity and practicality of identifying and controlling a nonlinear system CSTR (Continuous Stirred Tank Reactor). It proves that PID controllers are still alive and appropriate under non-linear difficulties. A dual-design PID controller architecture is a design concept that aims to improve the performance of a PID controller by using two processors instead of one. [20] proposed a dual-design PID controller based on two PID controllers with one-time and real-time step delays and compared the results obtained from the operation of the control system. A dual-design PID controller is a viable option for an efficient, stable, and electrical energy saving for the control system. The fractional-order controllers outperformed their integerorder counterparts. [12] simplified the adjustment process of the $P I ^ { \lambda } D ^ { \mu }$ controller by reducing the five parameters that must be tuned to only three: the gain of the controller, $K c$ , the integration time constant, $T i$ , and the order of the biquadratic module, $\mu$ .

In the same way, adaptive PID control techniques are discussed in [21]–[23]. The authors developed adaptive procedures related to parameter adaptation, adaptive control based on model reference, and self-adaptive controllers to design a robust control system with excellent dynamic character and high precision of regulation. The results show that the step response gives lower overshoot and less settling time, and the performance is insensitive to the system’s parameter variations. Even adaptive PID schemes have been implemented in microcontrollers like dsPIC, and the adaptive control structure is particularly appropriate to be adopted in industrial settings since it requires a regular computational effort, is easily tuned, and is compatible with a classical PID controller.

The adaptive self-tuning control is developed by [24], [25]. The system changes its controller parameters through regular closed-loop operation. The system can achieve tighter control performance through a self-tuning procedure. It has many advantages in applications, most notably the simplicity and independence of the plant model. On the other hand, scheduled adaptive control is carried out in [26]–[28]. The gain-scheduled controller design ensures closed-loop stability and guaranteed cost for all scheduled parameter changes. The results show that the gain-scheduled controller may give a superior performance of the closed-loop system for all changes of scheduled parameters than a classical one that includes a robust controller. Closed-loop tests performed to evaluate the control (both for set-point changes and load disturbances) have shown that execution of an adaptive control strategy improves the control performance of the process.

In adaptive schemes, the fuzzy approach is also widespread. Using a fuzzy adaptor-optimizer [29] explains how continuous process identification and the adaptation of the controller parameters, in cases of significant instability, make the settling time and the dynamic coefficient of control 2-3 times smaller versus a non-adaptive system. Other fuzzy schemes are presented in [30]–[32], where the authors employ an advanced wavelet network, a fuzzy PID controller, and a self-tuning fuzzy PID controller due to its simple algorithm, suitable control effect, and high reliability. A fuzzy PID controller is widely used in process control, especially in non-linear systems. These approaches have a fast response with low overshoot compared to PID controllers. In [33], [34], a gainscheduled fuzzy PID controller is developed to control more complex systems. The disturbance rejection capability is satisfactory. Despite working on fuzzy adaptive controllers, [35] proposed, in future work, to improve the controller error by adopting advanced metaheuristic optimization algorithms and robust algorithms to tune the gain-scheduling PID controller.

Similarly, the applications of adaptive PID controllers have been extended in different conditions. For example, [36] designed a controller based on adaptive PID that can automatically change parameters when faced with changing environments. Adaptive PID made the interface between processes simpler. It simplifies the software and hardware of the system. The adaptive rules obtained for the controller parameters presented in [37], which are derived from an appropriate Lyapunov function, make a desirable approach to tuning the parameters to enhance the performance of the load frequency control (LFC) and smooth the frequency fluctuation, another example. Likewise, continuous stirred tank reactors (CSTRs) are essential to produce chemicals for industries. [38] shows a fuzzy gain scheduling controller applied to CSTR. The parameters of the FOPID controllers were tuned using a genetic algorithm to minimize the IAEU performance criterion. The responses and performance indices tested throughout the operating region revealed that the proposed controller guaranteed precise operation with a slighter overshoot and exhibited robustness by rejecting disturbances with a smaller

![](images/f318e3ccb56e910ff18d0122491e3532237d5932a1f908cf6b37d47eac242df0.jpg)  
Fig. 1. Mixing tank process.

![](images/bc19394b3cb9145a530c3b41b4614b8e07da1fecec82cde2ee61e306b4b0dd85.jpg)  
Fig. 2. Process parameters [4].

perturbing peak.

While new control techniques, often highly complex techniques, are being developed, improving and combining control strategies may be convenient to maintain the simplicity of the control law, providing facilities for control system operators. This research focuses on control strategies that improve the performance of the well-known PID. It has the advantage of adaptive systems that it quickly compensates for disturbances that can appear in the system control function [21].

Typically, chemical processes have significant dynamics, but despite this, the industry is still conventionally using PID-based regulatory control systems [29]. The design of adaptive controllers is simplified using a first-order plus deadtime (FOPDT) model of the process, which corresponds to a chemical process with variable parameters and dominant dead-time. The ISE, ISCO, ts, and $\% \mathrm { M p }$ indices quantify the performance of the controllers.

The rest of the paper is as follows. Section 2 describes a mixing tank process with dynamic characteristics and the FOPDT model. The design of the adaptive controller is described in Section 3. The discussions and results of the controllers are presented in Section 4. Finally, Section 5 presents the conclusions.

# II. MIXING TANK PROCESS

The mixing tank process is shown in Fig. 1. The model equations and operating conditions are in [39]. In addition, a manual valve is added to the tank outlet to convert the variable liquid level $h _ { 3 } ( t )$ , making the process more non-linear. The manual valve equation is defined by (1).

$$
W _ { 3 } ( t ) = 1 1 . 8 6 8 C _ { V L 3 } \sqrt { h _ { 3 } ( t ) }
$$

Where $W _ { 3 } ( t )$ is the output flow, and $C _ { V L 3 }$ , with a value of $1 8 g p m / { f t ^ { 1 / 2 } }$ , is the coefficient of the manual valve. $W _ { 3 } ( t )$ and $h _ { 3 } ( t )$ stable values are $4 4 1 . 1 7 ~ \mathrm { 1 b / m i n }$ and 4.26 ft, respectively. The time delay is defined by (2).

$$
t _ { 0 } ( t ) = \frac { L A \rho } { W _ { 3 } ( t ) }
$$

Where $L$ is the length of the pipe, $A$ is the cross section of the pipe, and $\rho$ corresponds to the density of the content in the mixing tank.

The control objective is to bring and maintain the mixing temperature $T _ { 3 } ( t )$ to the desired value, despite the disturbances of the hot flow $W _ { 1 } ( t )$ , varying the cold flow $W _ { 2 } ( t )$ by manipulating the position of the control valve $u ( t )$ . The process is approximated to an FOPDT model using the reaction curve method [1]. This model is described in (3).

$$
G _ { p } ( s ) = { \frac { - 0 . 8 9 8 9 4 7 7 5 e ^ { - 3 . 9 8 6 1 s } } { 0 . 7 4 4 s + 1 } }
$$

On the other hand, Fig. 2 illustrates the mixing tank parameters according to the input signal $( u ( t ) )$ of the process. Gain and time delay graphs present a smooth non-linear growth trend, while time constant exhibits no specific behavior versus input signal change. This non-monotonous time constant behavior, along with the hysteresis phenomenon observed in process gain and time delay, reduces the performance of linear controllers such as PID. In some cases, the control loop can even be unstable. However, improving PID control techniques tends to solve unstable and performance problems.

# III. CONTROLLER DESIGN

Firstly, an ideal PID control scheme is tuned. Several operating points are used to identify a FOPDT model that covers the dynamic process range. PID controllers are tuned by Dahlin’s method using the equations shown in TABLE I [1].

![](images/f33fd86e3a80c70917b0c89c4cea06300159fd8abd16cfba0a4e2c974eb7b460.jpg)  
Fig. 3. Adaptive gain-scheduled control scheme.

![](images/be8b55c6f41e56d4cce85639ebe6171518ff824819c6ed26a8a5f7641a32f023.jpg)  
Fig. 4. Gain scheduling parameters of the adaptive control scheme.

The tuned parameters of the PID controller are given by (4).

$$
G _ { c } ( s ) = - 0 . 1 0 3 8 1 5 ( 1 + { \frac { 1 } { 0 . 7 4 4 s } } + 1 . 9 9 3 0 5 s )
$$

The control scheme is improved by adding two degrees of freedom (2DOF). The degrees of freedom of a controller are directly related to the number of closed-loop transfer functions that can be individually tuned [40]. Therefore, $\beta$ and $\gamma$ are introduced in the reference controller while maintaining the ideal control model for the output signal control, as shown in TABLE II.

TABLE I DAHLIN’S TUNING EQUATIONS   

<table><tr><td rowspan=1 colspan=1>Parameter</td><td rowspan=1 colspan=1>Equation</td></tr><tr><td rowspan=1 colspan=1>Kc</td><td rowspan=1 colspan=1>(）</td></tr><tr><td rowspan=1 colspan=1>Ti</td><td rowspan=1 colspan=1>T</td></tr><tr><td rowspan=1 colspan=1>Td</td><td rowspan=1 colspan=1>加</td></tr></table>

TABLE II PID CONTROLLER WITH 2DOF   

<table><tr><td>2DOF</td></tr><tr><td>β=1;γ =0</td></tr><tr><td>Cr(s)= Kp(β+)</td></tr><tr><td>Cy(s)=Kp(1+ 1 +TDS) TiS</td></tr></table>

![](images/d015f77b0f19b48a4e3c9392da21df7f87f358be1ff249434d11c218adc1c72c.jpg)  
Fig. 5. Tracking test.

The tuned parameters of the 2DOF-PID controller are given by (5) and (6).

$$
C _ { r } ( s ) = - 0 . 1 0 3 8 1 5 ( 1 + { \frac { 1 } { 0 . 7 4 4 s } } )
$$

$$
C _ { y } ( s ) = - 0 . 1 0 3 8 1 5 ( 1 + { \frac { 1 } { 0 . 7 4 4 s } } + 1 . 9 9 3 0 5 s )
$$

![](images/018a4b859447ea3a6b60876cb3a72a65de5da780a2ecd4510df5d08993135ea7.jpg)  
Fig. 6. Regulatory test.

Finally, an adaptive gain-scheduled control scheme is developed. An adaptive scheduled control scheme is one in which, due to a priori knowledge and easy quantification of what is responsible for the changes in the process characteristics, the suitable and acceptable fluctuations required in the controller parameters are programmed (or scheduled) ahead of time [41].

As the input and output variables of the process change significantly, this information is sent to the controller, and its parameters are adjusted according to the pre-programmed adjustment schedule [41].

Fig. 3 describes the block diagram of the adaptive gainscheduled control scheme. The gain scheduling parameters of the adaptive control scheme applied with a 2DOF-PID controller are shown in Fig. 4.

# IV. RESULTS

The performance of the controllers is obtained when the process is exposed to tracking and regulatory tests in the presence of external disturbances of the hot flow $W _ { 1 } ( t )$ . From the operating point of $T _ { 3 } ( t ) = 1 5 0 ~ ^ { \circ } \mathrm { F } ,$ the temperature is reduced to $1 3 0 ~ ^ { \circ } \mathrm { F }$ in $\mathrm { t } = 5 \ \mathrm { m i n }$ , then to $1 2 0 ~ ^ { \circ } \mathrm { F }$ in $\mathrm { \Delta t = 1 0 0 }$ min, and finally, it is decreased to $1 1 0 ~ ^ { \circ } \mathrm { F }$ in $\mathrm { t } = 2 0 0 \ \mathrm { m i n }$ . At time $\mathrm { t } = 3 0 0 ~ \mathrm { m i n }$ , the set point returns to $1 5 0 ~ ^ { \circ } \mathrm { F }$ as the reference temperature. The output temperature $T _ { 4 } ( t )$ response to the development of this tracking test is presented in Fig. 5a. PI-GG represents a PI tuned with the Good Gain method [42].

Furthermore, Fig. 5b shows a comparison between the error and control signals of the controllers, where the action of the 2DOF in the face of the kicking effect is evident. The better performance of adaptive control is highlighted.

![](images/5e22e80b608783ad723434b3ce88b5185b886a507c2b6dc973d4ef3132e3341f.jpg)  
Fig. 7. Radar chart: Indexes comparison.

Instead, Fig. 5c presents the evolution of the adaptive parameters throughout the tracking test of the adaptive gainscheduled controller.

Even better, in the regulatory test, the controllers are tested against a sturdy disturbance that takes into account the dominant delay of the non-linear mixing process. Under this disturbance, some controllers lose stability. Fig. 6a shows the development of the disturbance, in which the quantity of the hot flow $W _ { 1 } ( t )$ is progressively reduced.

At time $\mathrm { ~ t ~ } = \ 3 0 0 \ \mathrm { \ m i n }$ , the hot flow decreases to 125 $1 \mathrm { b } / \mathrm { m i n }$ , and considering the pre-excitation of the system, some controllers lose stability, as evidenced in Fig. 6b. Despite this, the adaptive controller not only maintains a stable operation but also controls the temperature level very efficiently.

Similarly, the error and control signals of the different controllers are presented (Fig. 6c), and the adaptive behavior of the gain-scheduled controller parameters is shown (Fig. 6d).

Consequently, Fig. 7 illustrates a radar graph representing controller performance against the four indices, where the adaptive control scheme presents a better global performance than the other PID improvements.

# V. CONCLUSIONS

In this work, an SISO system was modeled around a set of operating points because of the system non-linearities resulting from the inherent hysteresis of components, the uncertainties of the model, and the disturbances. An adaptive gain-scheduled PID controller was compared to the classical PID and other enhanced PID configurations. The efficacy of the controllers was studied by analyzing their servo and regulatory responses. The adaptive PID controller demonstrates that improved PID schemes can handle the dynamic behavior of chemical processes, in general, of industrial processes.

M. Soria extends his profound gratitude to the Ph.D. Program in Electrical Engineering at Escuela Politecnica Nacional (EPN) in Quito, Ecuador, for their invaluable support in the development of this technical work.

# REFERENCES

[1] C. A. Smith and A. B. Corripio, Principles and practices of automatic process control. John wiley & sons, 2005.   
[2] B. G. Liptak, Instrument engineers’ handbook, volume two: Process control and optimization. CRC press, 2018.   
[3] A. O’dwyer, Handbook of PI and PID controller tuning rules. World Scientific, 2009.   
[4] E. Anchitipan and O. Camacho, “Processes with variable parameters and dominant time delay: a fuzzy adaptive control approaches comparison,” in Recent Advances in Electrical Engineering, Electronics and Energy: Proceedings of the CIT 2020 Volume 1, pp. 181–195, Springer, 2021. [5] V. D. Yurkevich, Advances in PID control. BoD–Books on Demand, 2011.   
[6] T. Samad, “A survey on industry impact and challenges thereof [technical activities],” IEEE Control Systems Magazine, vol. 37, no. 1, pp. 17– 18, 2017. [7] V. Zlosnikas and A. Baskys, “Pid controller with enhanced disturbance ˇ rejection,” Elektronika ir elektrotechnika, no. 5, pp. 65–68, 2008.   
[8] M. Ahmed, N. M. Tahir, A. Y. Zimit, M. Idi, K. A. Abubakar, and S. A. Jalo, “Improved pid controller for dc motor control,” in IOP Conference Series: Materials Science and Engineering, vol. 1052, p. 012058, IOP Publishing, 2021.   
[9] E. G. Kumar, B. Mithunchakravarthi, and N. Dhivya, “Enhancement of pid controller performance for a quadruple tank process with minimum and non-minimum phase behaviors,” Procedia Technology, vol. 14, pp. 480–489, 2014.   
[10] O. Beker, C. Hollot, Y. Chait, and H. Han, “Fundamental properties of reset control systems,” Automatica, vol. 40, no. 6, pp. 905–915, 2004.   
[11] E. Iglesias, Y. Garc´ıa, M. Sanjuan, O. Camacho, and C. Smith, “Fuzzy surface-based sliding mode control,” ISA transactions, vol. 46, no. 1, pp. 73–83, 2007.   
[12] R. El-Khazali, “Fractional-order $\mathrm { p i } \lambda \mathrm { d } \mu$ controller design,” Computers & Mathematics with Applications, vol. 66, no. 5, pp. 639–646, 2013.   
[13] ´A. Feldbaum, “Dual control theory problems,” ˆ IFAC Proceedings Volumes, vol. 1, no. 2, pp. 541–550, 1963.   
[14] I. Kaya, “Pi-pd controllers for controlling stable processes with inverse response and dead time,” Electrical Engineering, vol. 98, pp. 55–65, 2016.   
[15] L. R. Salinas, D. Santiago, E. Slawinski, V. A. Mut, D. Chavez, ˜ P. Leica, and O. Camacho, $\mathrm { \Omega ^ { 6 } P + }$ d plus sliding mode control for bilateral teleoperation of a mobile robot,” International Journal of Control, Automation and Systems, vol. 16, no. 4, pp. 1927–1937, 2018.   
[16] I. Podlubny, “Fractional-order systems and fractional-order controllers,” Institute of Experimental Physics, Slovak Academy of Sciences, Kosice, vol. 12, no. 3, pp. 1–18, 1994.   
[17] K. Quin˜onez, O. Camacho, and D. Ch ´ avez, “Application of nonlinear ´ pid controllers to bioreactor processes,” in 2019 IEEE 4th Colombian conference on automatic control (CCAC), pp. 1–6, IEEE, 2019.   
[18] V. M. Alfaro and R. Vilanova, “Robust tuning of 2dof five-parameter pid controllers for inverse response controlled processes,” Journal of Process Control, vol. 23, no. 4, pp. 453–462, 2013.   
[19] R. Gao, A. O’dywer, and E. Coyle, “A nonlinear pid controller for cstr using local model networks,” in Proceedings of the 4th World Congress on Intelligent Control and Automation (Cat. No. 02EX527), vol. 4, pp. 3278–3282, IEEE, 2002.   
[20] P. Chotikunnan and R. Chotikunnan, “Dual design pid controller for robotic manipulator application,” Journal of Robotics and Control (JRC), vol. 4, no. 1, pp. 23–34, 2023.   
[21] J. Cha´ınho, P. Pereira, S. Rafael, and A. Pires, “A simple pid controller with adaptive parameter in a dspic; case of study,” in Proceedings of the 9th Spanish-Portuguese Congress on Electrical Engineering, 2005.   
[22] Y.-q. Peng, J. Luo, J.-f. Zhuang, and C.-q. Wu, “Model reference fuzzy adaptive pid control and its applications in typical industrial processes,” in 2008 IEEE International Conference on Automation and Logistics, pp. 896–901, IEEE, 2008.   
[23] K. Babulu and D. K. Kumar, “Fuzzy self-adaptive pid controller design for electric heating furnace,” International Journal of Engineering Inventions, vol. 1, no. 5, pp. 10–21, 2012.   
[24] H.-P. Huang, M.-L. Roan, and J.-C. Jeng, “On-line adaptive tuning for pid controllers,” IEE Proceedings-Control Theory and Applications, vol. 149, no. 1, pp. 60–67, 2002.   
[25] F. Lin, R. D. Brandt, and G. Saikalis, “Self-tuning of pid controllers by adaptive interaction,” in Proceedings of the 2000 American Control Conference. ACC (IEEE Cat. No. 00CH36334), vol. 5, pp. 3676–3681, IEEE, 2000.   
[26] V. Vesely and A. Ilka, “Gain-scheduled pid controller design,” \` Journal of process control, vol. 23, no. 8, pp. 1141–1148, 2013.   
[27] A. Ilka, “Gain-scheduled controller design,” Institute of Robotics and Cybernetics, Bratislava, 2015.   
[28] L. d. S. L. Fernandes, F. C. Moraes Filho, J. B. d. A. Paulo, and J. A. d. Oliveira, “Gain scheduling adaptive control applied to a particular mixer-settler equipment,” Control Engineering Practice, vol. 21, no. 8, pp. 1121–1127, 2013.   
[29] F. Manenti, F. Rossi, A. G. Goryunov, V. F. Dyadik, K. A. Kozin, I. S. Nadezhdin, and S. S. Mikhalevich, “Fuzzy adaptive control system of a non-stationary plant with closed-loop passive identifier,” Resource-Efficient Technologies, vol. 1, no. 1, pp. 10–18, 2015.   
[30] E. I. M. El, W. Emar, and M. J. Aqel, “The adaptive fuzzy designed pid controller using wavelet network,” Computer Science and Information Systems, vol. 6, no. 2, pp. 141–163, 2009.   
[31] M. Esfandyari, M. A. Fanaei, and H. Zohreie, “Adaptive fuzzy tuning of pid controllers,” Neural Computing and Applications, vol. 23, pp. 19–28, 2013.   
[32] K. Mustafa, A. Albagoul, and M. Saad, “Design of fuzzy adaptive pid controller for nonlinear multivariable process,” WSEAS Transactions on Systems, vol. 18, pp. 262–269, 2019.   
[33] L. Yao and C.-C. Lin, “Design of gain scheduled fuzzy pid controller.,” in International Conference on Computational Intelligence, pp. 432–436, 2004.   
[34] K. Bingi, R. Ibrahim, M. N. Karsiti, and S. M. Hassan, “Fuzzy gain scheduled set-point weighted pid controller for unstable cstr systems,” in 2017 IEEE International Conference on Signal and Image Processing Applications (ICSIPA), pp. 289–293, IEEE, 2017.   
[35] A. Venkataraman, “Design and implementation of adaptive pid and adaptive fuzzy controllers for a level process station,” Advances in Technology Innovation, vol. 6, no. 2, p. 90, 2021.   
[36] P. Zhao, J. Chen, Y. Song, X. Tao, T. Xu, and T. Mei, “Design of a control system for an autonomous vehicle based on adaptive-pid,” International Journal of Advanced Robotic Systems, vol. 9, no. 2, p. 44, 2012.   
[37] P. Razmi, T. Rahimi, K. Sabahi, M. Gheisarnejad, and M.-H. Khooban, “Adaptive fuzzy gain scheduling pid controller for frequency regulation in modern power system,” IET Renewable Power Generation, 2022.   
[38] M. G. Wase, R. F. Gebrekirstos, G.-G. Jin, and G.-B. So, “Fuzzy gain scheduling of the fractional-order pid controller for a continuous stirredtank reactor process,” Processes, vol. 11, no. 12, p. 3275, 2023.   
[39] O. Camacho and C. A. Smith, “Sliding mode control: an approach to regulate nonlinear chemical processes,” ISA transactions, vol. 39, no. 2, pp. 205–218, 2000.   
[40] I. M. Horowitz and M. Sidi, “Synthesis of feedback systems with large plant ignorance for prescribed time-domain tolerances,” International Journal of Control, vol. 16, no. 2, pp. 287–309, 1972.   
[41] K. J. Astr ˚ om and B. Wittenmark, ¨ Adaptive control. Courier Corporation, 2008.   
[42] F. Haugen, “The good gain method for pi (d) controller tuning,” Tech Teach, pp. 1–7, 2010.
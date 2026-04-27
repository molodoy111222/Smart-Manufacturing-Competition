# Robust Model-Free Control of a Floating Offshore Wind Turbine under High Wind & Wave Conditions

Michel Owayjan1, 2, Azeddine Houari1, Roger Achkar2, Mourad Ait-Ahmed1, Mahfoud Tahliati3, Seydali Ferahtia1 1Institut de Recherche en Energie Electric de Nantes Atlantique (IREENA), Nantes University, Saint-Nazaire, France 2Faculty of Engineering and Computer Science, American University of Science & Technology, Beirut, Lebanon 3ICAM, Nantes, France   
michel.owayjan@univ-nantes.fr, azeddine.houari@univ-nantes.fr, rachkar@aust.edu.lb, mourad.ait-ahmed@univ-nantes.fr, mahfoud.tahlaiti@icam.fr, seydali.ferahtia@univ-nantes.fr

Abstract—Offshore wind energy can provide a substantial amount of the world’s current electricity demand. Yet, harvesting this energy poses additional technical and economic challenges to the design and control of Floating Offshore Wind Turbines (FOWT). Different control strategies have been used to mitigate these challenges to increase the efficiency of the FOWTs and stabilize their power output. This paper presents a modelfree adaptive control using Generalized Proportional Integral Control (GPIC) based on integral reconstruction in the form of robust Classical Compensation Networks (CCN) to control the collective pitch angle of a FOWT operating above rated wind speed (Region 3). The control is validated on a nonlinear model of a 5 MW FOWT with a semi-submersible platform and compared to the basic Gain Scheduling PI (GSPI) controller with Anti-Windup. Results show a more robust performance of the proposed controller under various wind and wave conditions.

Keywords—Floating Offshore Wind Turbine (FOWT); Pitch Control; Model-Free Control (MFC); Generalized PI Control (GPIC); Gain Scheduling PI (GSPI); Classical Compensation Networks (CCN)

# I. INTRODUCTION

Following the COVID-19 pandemic, rapid economic recovery in most markets worldwide, along with wars and changing weather conditions, caused a sharp increase in energy costs. Record high prices for fossil fuels (oil and natural gas) instigated high inflation, rise in poverty levels, interruption in energy supplies, and, in many countries, severe recessions [1]. In the same context, greenhouse gas emissions continue to increase, aggravating global warming and dramatic changes in the weather worldwide [2]. Consequently, the demand for renewable energy, such as solar and wind, has been increasing to answer the need to reduce emissions, secure energy supplies, and meet energy needs [3].

Wind energy is one of the most promising renewable sources, as it can be produced onshore and offshore. According to [1], the best offshore wind sites could supply more than the total electricity consumed worldwide today. Yet, harvesting offshore wind energy is challenging since most of the energy lies in water deeper than $6 0 \mathrm { m }$ [4]. Fixed-bottom offshore wind turbines are used in shallow and transitional waters $\mathrm { 0 - 6 0 ~ m } )$ . They are similar to their onshore counterparts. However, in deep waters (more than $6 0 ~ \mathrm { m }$ deep), floating platforms support the wind turbine, adding complexity to the system [5]. Significant improvement in the cost-effectiveness, i.e., efficiency and reliability, of FOWTs is the key to unleashing the potential of clean and abundant offshore wind energy [1].

The FOWT (Fig. 1) is a highly complex system with multiple sub-systems that are dynamically coupled (Blades aerodynamics, rotor, drivetrain, electric generator, power electronics, structure – Nacelle and Tower, floating platform, and mooring), exhibiting nonlinear behavior, uncertainty in the modeling, and subject to several stochastic disturbances (wind, waves, currents, electrical load, ice, etc.) that significantly affect its operation. Different control systems are used with most sub-systems to ensure the FOWT generates the most efficient electric power, reducing their cost [4]. Different types of platforms are used in FOWT. The most common four are Barge, Tension Leg Platform (TLP), Spar, and Semisubmersible [5].

The FOWT converts wind energy into electrical energy depending on the wind speed. Fig. 2 shows the ideal power curve versus the wind speed. There are four regions of operation for the FOWT, depending on the wind speed. No power is generated in regions 1 and 4.

![](images/ebcab6d0011611d0a6b942cc93bc3ed337b2d5582b556ff46dc984698c7415bb.jpg)  
Fig. 1. Floating Offshore Wind Turbine (FOWT) system overview.

In region 2 $( \mathrm { V } _ { \mathrm { c u t - i n } } \ \leq$ wind speed $< \mathrm { ~ V _ { r a t e d } } )$ , the control objectives are to generate the maximum power, usually using Maximum Power Point Tracking (MPPT) techniques. The power in this region is always below the rated FOWT power since there is not enough wind. The pitch angles of the blades are set to zero to capture the maximum aerodynamic energy. When the wind speed is above $\mathrm { V _ { r a t e d } }$ but below $\mathrm { V _ { c u t - o u t } }$ , we are in region 3. In this region, the control objectives are to maintain the nominal turbine power through blade pitch control. Because the wind energy is high, the pitch angles of the turbine blades are changed so that the power captured remains constant. Transitional regions (Region $1 \%$ and Region $2 \%$ ) exist in some turbines to assure smooth transitions between the regions [6], [7].

Because of the nature of the FOWT complex system, which is highly nonlinear and subject to various disturbances, the goal in region 3 is to maintain the speed of the generator at the rated speed by adjusting the blades' pitch angles. Traditional Proportional Integral (PI) control does not work in this case because the aerodynamic power captured by the blades varies nonlinearly with the pitch angle and wind speed.

To address this, Wright and Fingersh [8] designed a Gain Scheduling PI (GSPI) controller based on the idea that the power generated is sensitive to changes in the pitch angle. Therefore, they used a single degree-of-freedom (DOF) model of the turbine to design a PI controller whose gains are adjusted depending on the pitch angle. This GSPI controller now serves as the baseline for blade pitch control in above-rated wind speed, though its performance is not the best.

Several control methods have been investigated to mitigate the problems with the GSPI. Gambier et al. [9] used a nonlinear PID approach with active tower damping. They obtained promising results but did not include gain scheduling, and the tests need to be real turbulent wind scenarios. Wang et al. [10] used fractional-order PID control with rate-limited antiwindup. Their results are satisfactory compared to the standard PID control. The authors treated the individual pitch control of a large wind turbine using a fractional order nonlinear PI approach with an anti-windup strategy [11]. Compared to the standard PI, the results were satisfactory but showed an increase in pitch activity. Other works include Fuzzy Logic Control, which exhibits an improvement over the basic PID control [12], [13], [14]. These controllers have one common disadvantage, which is having an accurate model of the wind turbine.

![](images/0019a2be3fc3d90b39611615afdbfa967087a5fccf57655dd50339fe3ac2002b.jpg)  
Fig. 2. Power curve versus wind speed.

Neural Networks of different types (Multi-Layer Perceptron (MLP) networks, Radial Basis Function (RBF) networks, Deep Extreme Learning Machine (DELM) networks, and many others) were used to control the pitch angles of wind turbines above-rated wind speed. Most showed improvements over the classical PID control and the GSPI control [15], [16], [17], [18], [19], [20]. These control methods are computationally expensive and, most of the time, impractical.

Robust control strategies are also used to control wind turbines in Region 3. Anjun et al. [21] used Active Disturbance Rejection Control (ADRC), which uses an Extended State Observer (ESO) to reject the disturbances and nonlinearities in the system. Results showed a faster response, smaller overshoot, and better robustness than the baseline PI controller. Jin et al. [22] used a linear ADRC to reduce the fatigue load of the turbine by $9 \%$ . However, ADRC requires the use of ESOs to achieve its control objectives.

In this paper, we tackle the collective pitch angle control of a FOWT in region 3, using model-free adaptive control using Generalized Proportional Integral Control (GPIC) based on integral reconstruction in the form of robust Classical Compensation Networks (CCN).

This paper is organized as follows: Section II presents the 5-MW FOWT mathematical model, the definitions of the turbine and the platform, and the OpenFAST (National Renewable Energy Laboratory (NREL), Denver, CO, USA) software used in simulating the system. Section III details the proposed model-free adaptive control using GPIC based on integral reconstruction in the form of robust CCNs. Section IV presents the results and compares the proposed control scheme with the baseline GSPI with Anti-windup. Section V presents the conclusions and future works.

# II. NREL 5-MW FOWT MODEL

The NREL 5-MW FOWT is a representative utility-scale multimegawatt turbine with a conventional three-bladed upwind variable-speed variable blade-pitch-to-feathercontrolled turbine [23]. The floating platform chosen for this work is the OC4 (Offshore Code Comparison Collaboration Continuation) semi-submersible floating platform [24]. Table I presents the detailed parameters of the wind turbine, its drivetrain, and the platform. Fig. 3 depicts the FOWT with its semi-submersible platform.

# A. Mathematical Model

The mechanical power extracted by the wind turbine is proportional to the cube of the wind speed, and it can be expressed as:

$$
P _ { m e c h } = \textstyle { \frac { 1 } { 2 } } C _ { p } ( \lambda , \beta ) A \rho v ^ { 3 } \left[ W \right]
$$

Where $C _ { p } ( \lambda , \beta )$ is the power coefficient, $\lambda$ is the tip speed ratio $\begin{array} { r } { ( \lambda = \frac { \Omega R } { v } ) } \end{array}$ , $\beta$ is the pitch angle [rad], $A$ is the area swept by the blades $[ \mathbf { m } ^ { 2 } ]$ , $\rho$ is the air density $\left[ \mathrm { k g . m ^ { 2 } } \right]$ , $\nu$ is the wind velocity $[ \mathrm { m } / \mathrm { s } ]$ , $\Omega$ is the rotor speed $[ \mathrm { r a d } / \mathrm { s } ]$ , and $R$ is the rotor-plane radius [m].

<table><tr><td rowspan=2 colspan=1>System</td><td rowspan=1 colspan=2>Properties</td></tr><tr><td rowspan=1 colspan=1>Description</td><td rowspan=1 colspan=1>Value</td></tr><tr><td rowspan=10 colspan=1>JAiiin aa-n</td><td rowspan=1 colspan=1>Rating</td><td rowspan=1 colspan=1>5MW</td></tr><tr><td rowspan=1 colspan=1>Rotor OrientationConfiguration</td><td rowspan=1 colspan=1>Upwind3Blades</td></tr><tr><td rowspan=1 colspan=1>Rotor,HubDiameter</td><td rowspan=1 colspan=1>126 m,3m</td></tr><tr><td rowspan=1 colspan=1>Hub Height</td><td rowspan=1 colspan=1>90m</td></tr><tr><td rowspan=1 colspan=1>Cut-In,Rated, Cut-Out Wind Speed</td><td rowspan=1 colspan=1>3 m/s,11.4m/s,25 m/s</td></tr><tr><td rowspan=1 colspan=1>RatedTip Speed</td><td rowspan=1 colspan=1>80m/s</td></tr><tr><td rowspan=1 colspan=1>Overhang,Shaft Tilt,Precone</td><td rowspan=1 colspan=1>5 m,5°,2.5°</td></tr><tr><td rowspan=1 colspan=1>RotorMass</td><td rowspan=1 colspan=1>110,000kg</td></tr><tr><td rowspan=1 colspan=1>NacelleMass</td><td rowspan=1 colspan=1>240,000kg</td></tr><tr><td rowspan=1 colspan=1>TowerMass</td><td rowspan=1 colspan=1>347,460kg</td></tr><tr><td rowspan=7 colspan=1>Dirilrt</td><td rowspan=1 colspan=1>RatedRotor Speed</td><td rowspan=1 colspan=1>12.1 rpm</td></tr><tr><td rowspan=1 colspan=1>Rated Generator Speed</td><td rowspan=1 colspan=1>1173.7 rpm</td></tr><tr><td rowspan=1 colspan=1>Gearbox Ratio</td><td rowspan=1 colspan=1>97:1</td></tr><tr><td rowspan=1 colspan=1>Electrical Generator Efficiency</td><td rowspan=1 colspan=1>94.4%</td></tr><tr><td rowspan=1 colspan=1>Generator Inertia about High-Speed Shaft</td><td rowspan=1 colspan=1>534.116kg.m²</td></tr><tr><td rowspan=1 colspan=1>Equivalent Drive-Shaft Torsional-SpringConstant</td><td rowspan=1 colspan=1>867,637,000N.m/rad</td></tr><tr><td rowspan=1 colspan=1>Equivalent   Drive-Shaft   Torsional-Damping Constant</td><td rowspan=1 colspan=1>6,215,000N.m/(rad/s)</td></tr><tr><td rowspan=11 colspan=1>irldnanrir</td><td rowspan=1 colspan=1>Depth of platform base below SWLa</td><td rowspan=1 colspan=1>20m</td></tr><tr><td rowspan=1 colspan=1>Elevation of the main column above SWL</td><td rowspan=1 colspan=1>10m</td></tr><tr><td rowspan=1 colspan=1>Elevation ofoffsetcolumnsabove SWL</td><td rowspan=1 colspan=1>12 m</td></tr><tr><td rowspan=1 colspan=1>Spacing between offset columns</td><td rowspan=1 colspan=1>50m</td></tr><tr><td rowspan=1 colspan=1>Length of upper columns</td><td rowspan=1 colspan=1>26m</td></tr><tr><td rowspan=1 colspan=1>Length of base columns</td><td rowspan=1 colspan=1>6m</td></tr><tr><td rowspan=1 colspan=1>Depth to top of base columns below SWL</td><td rowspan=1 colspan=1>14 m</td></tr><tr><td rowspan=1 colspan=1>Diameter of main column</td><td rowspan=1 colspan=1>6.5m</td></tr><tr><td rowspan=1 colspan=1>Diameter of offset (upper) columns</td><td rowspan=1 colspan=1>12 m</td></tr><tr><td rowspan=1 colspan=1>Diameter of base columns</td><td rowspan=1 colspan=1>24m</td></tr><tr><td rowspan=1 colspan=1>Diameter of pontoons and cross braces</td><td rowspan=1 colspan=1>1.6 m</td></tr></table>

a. Sea Water Level

![](images/02c903461135c58e5a264b3d7e75976172fb8454624a114a9c82e08fa47e2767.jpg)  
Fig. 3. NREL 5-MW FOWT with the OC4 Semi-submersible Platform [24].

The power coefficient, $C _ { p } ( \lambda , \beta )$ , is a nonlinear function of the tip speed ratio and the pitch angle. According to [22], it can be approximated as:

$$
\begin{array} { r } { C _ { p } ( \lambda , \beta ) = 0 . 5 1 7 6 \left( 1 1 6 \frac { 1 } { \lambda _ { 1 } } - 0 . 4 \beta - 5 \right) e ^ { - \frac { 2 1 } { \lambda _ { 1 } } } + 0 . 0 0 6 8 \lambda } \end{array}
$$

$$
\begin{array} { r } { \frac { 1 } { \lambda _ { 1 } } = \frac { 1 } { \lambda + 0 . 0 8 \beta } - \frac { 0 . 0 3 5 } { \beta ^ { 3 } + 1 } } \end{array}
$$

In Region 3, the electric power of the turbine must be maintained at its nominal value. Thus, the blades’ pitch angle is changed to maintain the rotor speed at its nominal value. Using a single degree of freedom (DOF), the angular rotation of the shaft can be expressed using the equation of motion:

$$
\begin{array} { r } { T _ { A e r o } - N _ { G e a r } T _ { G e n } = \left( J _ { R o t o r } + N _ { G e a r } ^ { 2 } J _ { G e n } \right) \frac { d } { d t } \left( \Omega _ { 0 } + \Delta \Omega \right) } \end{array}
$$

Where $T _ { A e r o }$ is the low-speed shaft aerodynamic torque [N.m], $T _ { G e n }$ is the high-speed shaft generator torque [N.m], $N _ { G e a r }$ is the high-speed to low-speed gearbox ratio, $J _ { R o t o r } { } _ { }$ is the rotor inertia $[ \mathrm { k g } . \mathrm { m } ^ { \bar { 2 } } ]$ , $J _ { G e n }$ is the generator inertia relative to the high-speed shaft $\left[ \mathrm { k g . m ^ { 2 } } \right]$ , $\Omega _ { 0 }$ is the rated low-speed shaft rotational speed $[ \mathrm { r a d } / \mathrm { s } ]$ , $\Delta \Omega$ is the small perturbation of low-speed shaft rotational speed about the rated speed [rad/s]. Equation (4) can be simplified to:

$$
T _ { A e r o } - N _ { G e a r } T _ { G e n } = J _ { D r i v e t r a i n } \Delta \dot { \Omega }
$$

Where $J _ { D r i v e t r a i n }$ is the drivetrain inertia cast to the low-speed shaft $\left[ \mathrm { k g . m ^ { 2 } } \right]$ , and $\Delta \dot { \Omega }$ is the low-speed shaft rotational acceleration $[ \mathrm { r a d } / \mathrm { s } ^ { 2 } ]$ .

Because the generator-torque controller maintains constant generator power in Region 3, the generator torque in Region 3 is inversely proportional to the generator speed:

$$
\begin{array} { r } { T _ { G e n } ( N _ { G e a r } . \Omega ) = \frac { P _ { 0 } } { N _ { G e a r } . \Omega } } \end{array}
$$

Where $P _ { 0 }$ is the rated mechanical power [W], similarly, assuming negligible variation of aerodynamic torque with rotor speed, the aerodynamic torque in Region 3 is expressed as:

$$
\begin{array} { r } { T _ { A e r o } ( \beta ) = \frac { P ( \beta , \Omega _ { 0 } ) } { \Omega _ { 0 } } } \end{array}
$$

# B. OpenFAST and Simulink for the Simulation

Since the FOWT is a highly complex and nonlinear system, including not only the aerodynamic, drivetrain, and electric generator systems (Fig. 1), the model used in this study is a grey box. NREL OpenFAST, a multi-physics, high-fidelity tool for simulating the coupled dynamics of FOWT, is used to model 5-MW FOWT. The model is an S-Function compiled for Simulink® (MathWorks, Inc., Natick, MA, USA) and MATLAB® (MathWorks, Inc., Natick, MA, USA).

Before the synthesis of the controller, the control objectives must be reiterated. In region 3, i.e., above-rated wind speed, the objective is for the turbine to maintain rated power even though the wind speed is higher than the rated wind speed. Therefore, wind energy is greater than what is needed by the wind turbine, and this will cause the generator speed to increase to a dangerous level, compromising the structural safety of the turbine. Thus, collective blade pitch control controls the amount of aerodynamic energy the turbine absorbs, thus regulating the rotor/generator speed to the nominal value. Therefore, the control objectives in Region 3 are to regulate the rotor's speed to a nominal value in order to maintain the power output at rated power.

Model-free control (MFC) is a type of robust control that replaces the original system with an "ultra model" with the same response with the help of the control law. In this regard, it does not require ESO as in ADRC. Fliess and Join developed the GPIC based on integral reconstruction of the form of CCNs [25]. This type of controller provided good results for output feedback stabilization and output reference trajectory tracking tasks. Therefore, it can be used to control significantly perturbed nonlinear systems affected by unknown endogenous nonlinearities in the presence of exogenous disturbances and un-modeled dynamics [26].

Simplifying the FOWT collective pitch control system as a pure integral second-order system that is unperturbed:

$$
\ddot { y } = u
$$

Where $y$ is the system output or controlled variable (the rotor speed), and $u$ is the input or control law (the collective blade pitch angle). It is desired to asymptotically track the smooth output reference signal $y ^ { * } ( t )$ (in our case, it is the constant nominal rotor speed of $1 2 . 1 ~ \mathrm { { \ r p m } ) }$ . The nominal control input (pitch angle), $\mathbf { \bar { \boldsymbol { u } } } ^ { * } ( t )$ , is given by $u ^ { * } ( t ) = \ddot { y } ( t )$ . The output tracking error dynamics is given by:

$$
\begin{array} { r } { \ddot { e _ { y } } = e _ { u } , e _ { y } = y - y ^ { * } ( t ) , e _ { u } = u - u ^ { * } ( t ) } \end{array}
$$

The GPIC of this second-order system via integral reconstructor is shown in Fig. 4.

GPIC uses integral reconstructions of $\dot { e _ { y } }$ , which is off by an unknown constant initial condition as $\dot { e _ { y } } = \dot { e _ { y } } + \dot { e _ { y } } ( 0 )$ , where:

$$
\begin{array} { r } { \widehat { e _ { y } } = \int _ { 0 } ^ { t } e _ { u } ( \sigma ) d \sigma } \end{array}
$$

![](images/5e6e08db683328a7aa3499a41b9fdeee2ad144e88700e127c4686535962867b8.jpg)  
Fig. 4. GPIC of a second-order system via integral reconstructor.

A linear feedback controller is suggested as follows: considering an output integral compensation term to asymptotically eliminate the constant error in estimating the tracking error derivate.

$$
\begin{array} { r } { e _ { u } = - k _ { 2 } \widehat { \ e _ { y } } - k _ { 1 } e _ { y } - k _ { 0 } \int _ { 0 } ^ { t } e _ { y } ( \sigma ) d \sigma } \end{array}
$$

Where $k _ { 0 } , k _ { 1 } ,$ , and $k _ { 2 }$ are constants designed to guarantee the tracking error's asymptotic stability. Thus, the closed-loop system tracking error dynamics is given by:

$$
\begin{array} { r } { \dot { e _ { y } } = - k _ { 2 } \dot { e _ { y } } - k _ { 1 } e _ { y } - k _ { 0 } \int _ { 0 } ^ { t } e _ { y } ( \sigma ) d \sigma + k _ { 2 } \dot { e _ { y } } ( 0 ) } \end{array}
$$

Taking $\begin{array} { r } { z = \int _ { 0 } ^ { t } e _ { y } ( \sigma ) d \sigma + ( k _ { 2 } / k _ { 1 } ) \dot { e _ { y } } ( 0 ) } \end{array}$ , the system's dynamics become:

$$
\begin{array} { c } { { \dot { e _ { y } ^ { . } } = - k _ { 2 } \dot { e _ { y } } - k _ { 1 } e _ { y } - k _ { 0 } z } } \\ { { \dot { z } = e _ { y } } } \end{array}
$$

The Laplace transform of (12), along with some simplifications and rearrangements, gives the following:

$$
\begin{array} { r } { u = u ^ { * } - \left[ \frac { k _ { 1 } s + k _ { 0 } } { s + k _ { 2 } } \right] ( y - y ^ { * } ) } \end{array}
$$

Which is equivalent to a lead compensation network (Fig. 5).

The characteristic polynomial of (12), or the denominator of the closed-loop system in Fig. 5, is written as:

$$
p ( s ) = s ^ { 3 } + k _ { 2 } s ^ { 2 } + k _ { 1 } s + k _ { 0 }
$$

For stability, $k _ { 0 } > 0 , k _ { 2 } > 0$ , and $k _ { 2 } > k _ { 0 } / k _ { 1 }$ . Using the pole placement technique, the desired system response is obtained by comparing it to $p ( s ) = ( s + { \bar { p _ { 1 } } } ) ( s ^ { 2 } + 2 \bar { \xi } \omega _ { n } s + \omega _ { n } ^ { 2 } )$ . We get $k _ { 0 } = p _ { 1 } \xi \omega _ { n } ^ { 2 }$ ; $k _ { 1 } = 2 \xi \omega _ { n } p _ { 1 } + \omega _ { n } ^ { 2 }$ ; and $k _ { 2 } = 2 \xi \omega _ { n } + p _ { 1 }$ .

The proposed GPIC system's block diagram is presented in Fig. 6. Wind and waves are considered disturbances affecting the nonlinear FOWT system. The proposed controller used a Lagrangian lookup table to calculate the nominal pitch angle value depending on the wind speed measured by the turbine. Several simulations were conducted to create this lookup table by eliminating waves and fixing the wind speed at constant values from $1 2 ~ \mathrm { m / s }$ to $2 5 ~ \mathrm { m / s }$ . Then, a constant pitch angle is applied and varied for the nominal generator speed. Table II summarizes the recorded values.

![](images/8432ac4588a5eefb223d1714e2c38e79c15af67f588561f6c6f14645358e0611.jpg)  
Fig. 5. Lead compensator realization of GPIC for second-order system.

# IV. TESTING AND RESULTS

The proposed GPIC controller was tested on the nonlinear FOWT OpenFAST model in Simulink®, MATLAB® with a realistic scenario of turbulent wind and waves. It is compared with the baseline GSPI controller with added Anti-windup.

First, the turbulent wind profile is generated using TurbSim version 1.50 (NREL, Denver, CO, USA), a stochastic, fullfield, turbulent-wind simulator. The wind data is generated over 200 s with a means of $1 7 . 0 3 7 \mathrm { ~ m } / \mathrm { s }$ , $0 . 2 4 6 1 \mathrm { \ m } / \mathrm { s }$ , and - $0 . 1 3 9 4 ~ \mathrm { m } / \mathrm { s }$ in the $x , y _ { i }$ , and $z$ directions, respectively $x$ is the upwind direction of the turbine). At the same time, the wave profile is chosen using the Beaufort scale corresponding to a wave height of $5 \textrm { m }$ with a JONSWAP/Pierson-Moskowitz spectrum. Fig. 7 shows the turbulent wind profile and the corresponding wave profile.

![](images/f82e5afb6dfa417915f39df951486d09461e23559c5a216dd4d049ed7ce7a4d1.jpg)  
Fig. 6. The overall control system block diagram.

TABLE II. NOMINAL PITCH ANGLE LOOKUP TABLE  

<table><tr><td rowspan=1 colspan=1>Wind Speed (m/s)</td><td rowspan=1 colspan=1>NominalPitch Angle(degrees)</td></tr><tr><td rowspan=1 colspan=1>12</td><td rowspan=1 colspan=1>2.10</td></tr><tr><td rowspan=1 colspan=1>13</td><td rowspan=1 colspan=1>5.50</td></tr><tr><td rowspan=1 colspan=1>14</td><td rowspan=1 colspan=1>7.78</td></tr><tr><td rowspan=1 colspan=1>15</td><td rowspan=1 colspan=1>9.70</td></tr><tr><td rowspan=1 colspan=1>16</td><td rowspan=1 colspan=1>11.40</td></tr><tr><td rowspan=1 colspan=1>17</td><td rowspan=1 colspan=1>12.96</td></tr><tr><td rowspan=1 colspan=1>18</td><td rowspan=1 colspan=1>14.35</td></tr><tr><td rowspan=1 colspan=1>19</td><td rowspan=1 colspan=1>15.70</td></tr><tr><td rowspan=1 colspan=1>20</td><td rowspan=1 colspan=1>16.95</td></tr><tr><td rowspan=1 colspan=1>21</td><td rowspan=1 colspan=1>18.18</td></tr><tr><td rowspan=1 colspan=1>22</td><td rowspan=1 colspan=1>19.36</td></tr><tr><td rowspan=1 colspan=1>23</td><td rowspan=1 colspan=1>20.60</td></tr><tr><td rowspan=1 colspan=1>24</td><td rowspan=1 colspan=1>21.74</td></tr><tr><td rowspan=1 colspan=1>25</td><td rowspan=1 colspan=1>22.90</td></tr></table>

![](images/8149e82ff83a8cb1d8cf796bbb707157ad8f804009594932a950396e3f12f8e0.jpg)  
Fig. 7. Turbulent wind and wave profiles.

The baseline controller, i.e., the GSPI, was modified to include an anti-windup scheme to mitigate pitch angle saturation and prevent overshoot and oscillations. The parameters used with the GSPI are $K _ { P } = 0 . 0 0 6 2 7 5 6 0 4$ , $K _ { I } =$ 0.0008965149, and the gain correction factor $K _ { K } = 0 . 1 0 9 9 9 6$ [23]. The anti-windup scheme used is the back calculation with a gain of 80 (the inverse of the sampling time).

The GPIC with integral reconstruction using CCN is implemented as proposed in Fig. 6 using both the configuration of Fig. 4 and the lead compensation network in Fig. 5. The parameters of the GPIC are calculated using the pole placement technique to meet the desired dynamic response while satisfying the asymptotic stability criteria. The parameters are: $k _ { 0 } = 0 . 5$ , $k _ { 1 } = 0 . 1$ , and $k _ { 2 } = 8 0$ .

The proposed GPIC was able to maintain the generator speed close to the rated speed better than the GSPI baseline controller, as seen in Fig. 8. At the same time, the generator torque varies less; therefore the electric power generated by the GPIC is more stable than that generated by the GSPI (Fig. 9). However, the pitch angle activity of the GPIC controller is much higher than the GSPI, but still within the saturation and rate limits of the pitch angle specifications (Fig. 9). Table III summarizes the comparison between both controllers. In fact, the GPIC had a Root-Mean Square Error (RMSE) of 3.6685 compared to 13.5748 to GSPI with anti-windup regarding the generator speed.

TABLE III. CAMPARISON RESUTLS OF GPIC AND GSPI   

<table><tr><td rowspan=2 colspan=1>Results</td><td rowspan=1 colspan=2>Control Scheme</td></tr><tr><td rowspan=1 colspan=1>GSPI with Anti-Windup</td><td rowspan=1 colspan=1>GPIC for 2nd_Order System</td></tr><tr><td rowspan=1 colspan=1>Mean Generator SpeedRated Gen. Speed (122.9 rad/s)</td><td rowspan=1 colspan=1>127.5215</td><td rowspan=1 colspan=1>122.3788</td></tr><tr><td rowspan=1 colspan=1>Gen.SpeedDeviation</td><td rowspan=1 colspan=1>12.7678</td><td rowspan=1 colspan=1>3.63</td></tr><tr><td rowspan=1 colspan=1>Minimum Gen. Speed</td><td rowspan=1 colspan=1>108.6375</td><td rowspan=1 colspan=1>110.6064</td></tr><tr><td rowspan=1 colspan=1>Maximum Gen. Speed</td><td rowspan=1 colspan=1>170.6754</td><td rowspan=1 colspan=1>131.8332</td></tr><tr><td rowspan=1 colspan=1>Gen. Speed RMSE</td><td rowspan=1 colspan=1>13.5748</td><td rowspan=1 colspan=1>3.6685</td></tr><tr><td rowspan=1 colspan=1>Mean Gen. Torque (kN.m)Rated Gen. Torque (43.1kN.m)</td><td rowspan=1 colspan=1>41.606</td><td rowspan=1 colspan=1>42.996</td></tr><tr><td rowspan=1 colspan=1>Gen.Torque Deviation (kN.m)</td><td rowspan=1 colspan=1>4.6807</td><td rowspan=1 colspan=1>3.3256</td></tr></table>

![](images/5cd38a2e3646b4ba4f256edb01912d8146964e0ffaa38528835e999f2bde17ec.jpg)  
Fig. 8. Comparison of the generator speed for the GSPI with anti-windup and the proposed GPIC.

![](images/36bd0c5d1427c73e6f6825f2aeed7365a73ce37b9dee083d70906f429283ae93.jpg)  
Fig. 9. Pitch angle, Generator Torque, and electric power.

# V. CONCLUSIONS AND FUTURE WORK

In this paper, a model-free adaptive control using GPIC based on integral reconstruction in the form of robust CCN to control the collective pitch angle of a FOWT operating above rated wind speed (Region 3) was presented. The proposed control system was synthesized and simulated on the 5-MW NREL FOWT with OC4 Semi-submersible platform using a high-fidelity nonlinear OpenFAST model in MATLAB® Simulink®. It is then compared with an improved version of the baseline controller, the GSPI, with anti-windup under turbulent wind and waves. Results showed that the proposed controller outperforms the baseline controller in regulating the generator speed, the stability of generated electric power, and the generator torque fluctuations at the cost of more activity in the pitch angle.

Further work can be done regarding the replacement of the lookup table with an RBF (Radial Basis Function) Neural Network, as well as the investigation of higher-order controllers GPIC (third or fourth-order system), or the use of a reinterpretation of the GPIC using Flat Filters. Also, optimization work can be done on the controller parameters. In addition, the platform pitch angle should be controlled to reduce the fatigue load of the FOWT.

# REFERENCES

[1] International Energy Agency (IEA), "Renewables 2022: Analysis and forecast to 2027," IEA Publications, France, 2023.   
[2] DNV, "Energy Transition Outlook 2023: A global and regional forecast to 2050," DNV, Norway, 2023.   
[3] International Energy Agency (IEA), "Global Energy Review 2021," IEA Publications, France, 2021.   
[4] Advanced Research Project Agency-Energy (ARPA-E), "Aerodynamic turbines lighter and afloat with nautical technologies and integrated servo-control (ATLANTIS)," US Department of Energy, Washington, DC, 2019.   
[5] R. Speht, "Ready-to-float: A permanent cost reduction for offshore wind," Wind Power Engineering & Development, 27 9 2021. [Online]. Available: https://www.windpowerengineering.com/ready-to-float-apermanent-cost-reduction-for-offshore-wind/. [Accessed 13 12 2023].   
[6] C. Roh, "Deep-Learning-Based Pitch Controller for Floating Offshore Wind Turbine Systems with Compensation for Delay of Hydraulic Actuators," Energies, vol. 15, no. 3136, pp. 1-18, 2022.   
[7] A. Gambier, "Pitch Control of Three Bladed Large Wind Energy Converters—A Review," Energies, vol. 14, no. 8083, pp. 1-24, 2021.   
[8] A. D. Wright and L. J. Fingersh, "Advanced Control Design for Wind Turbines," National Renewable Energy Laboratory, Colorado, 2008.   
[9] A. Gambier and Y. Y. Nazaruddin, "Collective Pitch Control with Active Tower Damping of a Wind Turbine by Using a Nonlinear PID Approach," IFAC PapersOnLine, vol. 51, no. 4, pp. 238-243, 2018.   
[10] X. Wang, A. Gambier and B. M. Vinagre, "Fractional Order PID Control with Rate-limited Anti-windup for the Pitch System of Wind Turbines," in 2020 IEEE Conference on Control Technology and Applications (CCTA), Montréal, Canada, 2020.   
[11] X. Wang and A. Gambier, "Individual Pitch Control of a Large Wind Turbine Using a Fractional Order Nonlinear PI Approach with Antiwindup Strategy," in 2021 IEEE Conference on Control Technology and Applications (CCTA), San Diego, CA, USA, 2021.   
[12] J. E. Sierra-Garcia and M. Santos, "Deep learning and fuzzy logic to implement a hybrid wind turbine pitch control," Neural Computing and Applications, vol. 34, no. July 2022, p. 10503–10517, 2022.   
[13] X. Zhang, W. Wang, Y. Liu and J. Cheng, "Fuzzy Control of Variable Speed Wind Turbine," in 2006 6th World Congress on Intelligent Control and Automation, Dalian, China, 2006.   
[14] X. Gong and W. Li, "Wind turbine fuzzy logic individual pitch control based on chaotic optimization," IOP Conf. Series: Earth and Environmental Science, vol. 146, no. 012063, pp. 1-6, 2018.   
[15] W. Jie, C. Jingchun, Y. Lin, W. Wenliang and D. Jian, "Pitch control of wind turbine based on deep neural network," IOP Conf. Series: Earth and Environmental Science, vol. 619, no. 012034, pp. 1-8, 2020.   
[16] H. Jafarnejadsani, J. Pieper and J. Ehlers, "Adaptive Control of a Variable-Speed Variable-Pitch Wind Turbine Using Radial-Basis Function Neural Network," IEEE TRANSACTIONS ON CONTROL SYSTEMS TECHNOLOGY, vol. 21, no. 6, pp. 2264-2272, 2013.   
[17] E. K. El Mjabber, A. El Hajjaji and A. Khamlichi, "Analysis of a RBF Neural Network Based Controller for Pitch Angle of Variable-Speed Wind Turbines," Procedia Engineering, vol. 181, no. 2017, pp. 552-559, 2017.   
[18] A. Asgharnia, A. Jamali, R. Shahnazi and A. Maheri, "Load mitigation of a class of 5-MW wind turbine with RBF neural network based fractional-order PID controller," ISA Transactions, vol. 96, no. 2020, pp. 272-286, 2019.   
[19] J. Du and B. Wang, "Pitch Control of Wind Turbines Based on BP Neural Network PI," Journal of Physics: Conference Series, vol. 1678, no. 012060, pp. 1-9, 2020.   
[20] A. . S. Yilmaz and . Z. Özer, "Pitch angle control in wind turbines above the rated wind speed by multi-layer perceptron and radial basis function neural networks," Expert Systems with Applications, vol. 36, no. 2009, pp. 9767-9775, 2009.   
[21] X. Anjun, L. Xu, H. Shuju, L. Nianhong and X. Honghua, "A New Pitch Control Method for Large Scale Wind Turbine Based on ADRC," in 2013 International Conference on Materials for Renewable Energy and Environment, Chengdu, China, 2013.   
[22] X. Jin, W. Tan, Y. Zou and Z. Wang, "Active Disturbance Rejection Control for Wind Turbine Fatigue Load," Energies, vol. 15, no. 6178, pp. 1-15, 2022.   
[23] J. Jonkman, S. Butterfield, W. Musial and G. Scott, "Definition of a 5- MW Reference Wind Turbine for Offshore System Development," NREL, Golden, CO, USA, 2009.   
[24] A. Robertson, J. Jonkman, M. Masciola and H. Song, "Definition of the Semi-submersible Floating System for Phase II of OC4," NREL, Golden, CO, USA, 2014.   
[25] M. Fliess and C. Join, "Model-free control," International Journal of Control, vol. 86, no. 12, pp. 2228-2252, 2013.   
[26] H. Sira-Ramirez, A. Luviano-Juarez, M. Ramirez-Neria and R. Garrido-Moctezuma, "Flat Filtering: A Classical Approach to Robust Control of Nonlinear Systems," in 2016 American Control Conference (ACC), Boston, MA, USA, 2016.
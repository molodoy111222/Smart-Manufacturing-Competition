# Multi-USV Formation Control Simulation

## Project Overview
This project simulates a multi-Unmanned Surface Vehicle (USV) formation control system based on the theoretical modeling described in the experiment specification (Section 2: Hypotheses and Mathematical Modeling). 

It implements a distributed control framework incorporating Fixed-time Extended State Observer (ESO) and Integral Terminal Sliding Mode Control (ITSMC) to validate hypotheses regarding convergence, communication robustness, and disturbance rejection.

## ⚠️ Important Note on Implementation
**This is a representative simulation based on theoretical hypotheses.**
The provided experiment specification JSON contains mathematical modeling and hypotheses (Section 2) but lacks specific numerical parameters (e.g., mass matrix, damping coefficients, specific gain values) typically found in a simulation section (e.g., Section 4). 

Therefore, this code uses **conservative approximations** for physical parameters based on standard USV control literature to ensure runnable verification. It is **not** a strict numerical reproduction of a specific paper's results, but rather a validation of the described control logic and hypotheses.

## Requirements
- Python 3.8+
- numpy
- pandas
- matplotlib
- pyyaml

Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration
Two configurations are provided:

1. **Quick Configuration (`config_quick.yaml`)**
   - **Purpose:** Rapid verification of code functionality.
   - **Scale:** 2 USVs, 10 seconds simulation, 1 repetition.
   - **Time:** Completes in < 1 minute.
   - **Outputs:** Basic CSV, Time-series plots.

2. **Full Configuration (`config_full.yaml`)**
   - **Purpose:** Generating results sufficient for analysis.
   - **Scale:** 5 USVs, 50 seconds simulation, 5 repetitions.
   - **Time:** Completes in ~5-10 minutes (depending on hardware).
   - **Outputs:** Detailed CSV, Sensitivity plots, Distribution plots (Boxplots).

## Usage

### Run Quick Verification
```bash
python main.py
```
*(Defaults to config_quick.yaml)*

### Run Full Simulation
```bash
python main.py --config config_full.yaml
```

## Output Files
All results are saved in the `outputs/` directory.

### Data Files
- `simulation_results.csv`: Raw time-series data (Time, USV_ID, Position_Error, Control_Input, Disturbance_Estimate).
- `summary_results.csv`: Aggregated metrics per run (Final_Error, Convergence_Time, Avg_Control_Effort).

### Visualization Files
The `visualization.py` module automatically generates plots based on available data:

1. **`metric_over_time.png`**: 
   - Shows Formation Error vs. Time Horizon.
   - Validates **Hypothesis 1** (Fixed-time convergence).
   - Generated if time-series data exists.

2. **`control_input_analysis.png`**: 
   - Shows Control Input magnitude vs. Time.
   - Validates **Hypothesis 3** (Actuator saturation handling).
   - Generated if control data exists.

3. **`parameter_sensitivity.png`**: 
   - Shows Final Error vs. Control Gain (if multiple gains tested).
   - Generated if parameter sweep data exists.

4. **`metric_distribution.png`**: 
   - Boxplot of Final Errors across multiple repetitions.
   - Validates **Hypothesis 2** (Robustness under stochastic conditions).
   - Generated only if `repetitions > 1` (Full Config).

5. **`topology_switching.png`**: 
   - Visualization of communication graph changes over time.
   - Validates **Hypothesis 4** (Topology switching).

## Assumptions Implemented
1. **Dynamics:** Simplified 2nd-order kinematic model for position $(x, y)$ to focus on formation logic.
2. **Disturbance:** Sinusoidal + Gaussian noise to mimic wind/wave/current.
3. **Topology:** Pre-defined switching sequence satisfying Average Dwell Time (ADT).
4. **Saturation:** Hard clipping on control inputs.

## Troubleshooting
- If plots look empty, check `outputs/simulation_results.csv` to ensure data was recorded.
- If simulation is too slow, reduce `T` (horizon) or `repetitions` in the YAML config.
# Multi-USV Cooperative Formation Control Simulation

## Project Overview
This project simulates a Multi-Unmanned Surface Vehicle (USV) system for formation control under complex marine environments.
It implements an **Integrated Fixed-time Distributed Formation Controller** with disturbance observation and anti-saturation mechanisms.

**Note:** This is an **approximate implementation** for simulation verification purposes, not a strict mathematical reproduction of specific paper proofs.

## Project Structure
- `main.py`: Main entry point for running simulations.
- `usv_sim.py`: Core simulation logic (USV dynamics, controllers, environment).
- `visualization.py`: Plotting utilities for generating results.
- `config_quick.yaml`: Configuration for quick verification (small scale).
- `config_full.yaml`: Configuration for full experiments (larger scale).
- `outputs/`: Directory where results (CSV, PNG) are saved.

## Requirements
- Python 3.8+
- numpy
- pandas
- matplotlib
- pyyaml

## Installation
```bash
pip install -r requirements.txt
```

## Usage

### 1. Quick Verification (Default)
Runs a small-scale simulation (3 USVs, 50 steps, 1 run) to verify code functionality.
```bash
python main.py
```
*Expected time: < 1 minute*
*Outputs: Basic CSV, Error Curve, Control Input Curve*

### 2. Full Experiment
Runs a larger-scale simulation (5 USVs, 200 steps, 5 repetitions) for statistical analysis.
```bash
python main.py --config config_full.yaml
```
*Expected time: 2-5 minutes*
*Outputs: Detailed CSV, Distribution Plots, Heatmaps (if applicable)*

## Output Files
### CSV Results
- `results_summary.csv`: Aggregated metrics (Convergence Time, Steady-state Error) per algorithm.
- `results_detail.csv`: Step-by-step data for plotting.

### Plots
1. `tracking_error_over_time.png`: Formation tracking error convergence comparison.
2. `control_inputs.png`: Control input signals and saturation status.
3. `final_performance_comparison.png`: Bar chart of steady-state accuracy.
4. `convergence_time_distribution.png`: Boxplot of convergence time (only if repetitions > 1).

## Algorithms Implemented
1. **Full Controller**: Fixed-time + Disturbance Observer + Anti-saturation.
2. **No DOB**: Fixed-time + Anti-saturation (No Disturbance Observer).
3. **No Anti-Sat**: Fixed-time + Disturbance Observer (No Anti-saturation).

## Assumptions
- Lumped disturbance and its derivative are bounded.
- Communication delay is bounded.
- Topology switching satisfies average dwell time conditions.

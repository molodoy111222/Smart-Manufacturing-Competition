# Dynamic Hybrid Flexible Job Shop Scheduling Problem (DHFSSP) Simulation

## Project Overview
This project simulates a Dynamic Hybrid Flexible Job Shop environment with non-stationary job arrivals. It compares scheduling strategies based on weighted multi-objective optimization (Tardiness vs. Energy).

**Note:** This is an approximate implementation for research simulation purposes, not a strict industrial-grade solver.

## File Structure
- `main.py`: Entry point for running simulations.
- `simulator.py`: Core discrete-event simulation logic.
- `visualization.py`: Plotting utilities for results.
- `config_quick.yaml`: Fast configuration for verification.
- `config_full.yaml`: Full-scale configuration for paper results.
- `requirements.txt`: Python dependencies.

## Configuration
### Quick Config (`config_quick.yaml`)
- **Purpose:** Verify code runs correctly within minutes.
- **Scale:** 10 Jobs, 2 Machines, 1 Run.
- **Output:** Basic CSV and 2 placeholder plots.

### Full Config (`config_full.yaml`)
- **Purpose:** Generate data for research paper.
- **Scale:** 50 Jobs, 5 Machines, 5 Runs, Multiple Lambda weights.
- **Output:** Detailed CSV, Distribution plots, Sensitivity analysis.

## Usage

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Quick Simulation
```bash
python main.py
```
*Default uses `config_quick.yaml`.*

### 3. Run Full Simulation
```bash
python main.py --config config_full.yaml
```

## Output Files
Results are saved in the `outputs/` directory.
- `results.csv`: Aggregated metrics per run and algorithm.
- `figures/`: Generated plots.
  - `metric_over_time.png`: Cumulative metrics vs Time.
  - `parameter_sensitivity.png`: Effect of weight lambda on objective.
  - `metric_distribution.png`: Boxplot of results across runs (if repetitions > 1).

## Assumptions
1. Job arrivals follow a non-stationary Poisson process.
2. Each job has one operation (simplified DHFSSP for simulation speed).
3. Machine speed levels affect processing time and energy consumption linearly.

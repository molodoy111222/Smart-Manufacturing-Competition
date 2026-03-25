# USV Formation Control Simulation

## Overview
This project simulates Multi-USV (Unmanned Surface Vehicle) cooperative control based on the provided experiment specification (Section 2 Hypotheses and Mathematical Modeling). It implements Fixed-time Control and Integral Terminal Sliding Mode Control to verify formation error convergence and stability under disturbances.

## Disclaimer
**This is an approximate implementation, not a strict paper reproduction.**
Specific simulation parameters (e.g., exact N value, disturbance magnitude) were not provided in the source text. Conservative values were chosen based on the notes in the experiment spec JSON to ensure runnable code.

## Installation
```bash
pip install -r requirements.txt
```

## Usage

### Quick Configuration (Verification)
Runs a small-scale simulation (few USVs, short horizon) to verify code functionality within minutes.
```bash
python main.py
```
*Default config is `config_quick.yaml`.*

### Full Configuration (Paper Results)
Runs a larger-scale simulation closer to research standards.
```bash
python main.py --config config_full.yaml
```

## Output Files
Results are saved in the `outputs/` directory:
1. `results.csv`: Numerical results (Average Cumulative Formation Error) for each run and parameter.
2. `error_comparison.png`: Comparison of algorithms (Fixed-Time vs Sliding Mode) over time.
3. `lambda_effect.png`: Effect of control gain parameter (lambda) on performance.

## Configuration Differences
| Parameter | Quick Config | Full Config |
| :--- | :--- | :--- |
| Time Horizon (T) | 100 steps | 1000 steps |
| USV Count (N) | 2 | 5 |
| Monte Carlo Runs | 5 | 20 |
| Lambda Values | [0.5, 1.0] | [0.5, 1.0, 2.0, 5.0] |

## Metrics
- **Average Cumulative Formation Error**: Analogous to regret in bandit problems, measures control performance.
- **Execution Time**: Printed at the end of each configuration run.

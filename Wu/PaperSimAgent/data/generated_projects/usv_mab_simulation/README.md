# USV Marine Environment Simulation (MAB Abstraction)

## Overview
This project simulates decision-making processes in a 2D Marine Environment (500m x 500m) with obstacles, abstracted as a Multi-Armed Bandit (MAB) problem to analyze cumulative regret.

## Disclaimer
**This is an approximate implementation, not a strict paper reproduction.**
- The original experiment specification mentions algorithms like NSGVF, SAC, etc.
- To satisfy the specific visualization requirements (Regret Comparison, UCB1/BL_MOSS), this project abstracts the decision logic into standard Bandit algorithms.
- The environment parameters (Obstacles, Area) are preserved in the configuration.

## Requirements
- Python 3.8+
- See `requirements.txt`

## Configuration
Two configurations are provided:
1. **config_quick.yaml**: For rapid verification (small scale, few runs).
2. **config_full.yaml**: For full experimental results (larger scale, more runs).

## Usage

### Run Quick Configuration (Default)
```bash
python main.py
```

### Run Full Configuration
```bash
python main.py --config config_full.yaml
```

## Outputs
Results are saved in the `outputs/` directory:
- `results.csv`: Numerical results (Average Cumulative Regret, Execution Time).
- `regret_comparison.png`: Regret vs. Time Horizon (UCB1 vs. BL_MOSS).
- `lambda_analysis.png`: Regret vs. Lambda Parameters.

## Plot Styles
- **UCB1**: Blue solid line (width 2).
- **BL_MOSS**: Orange solid line (width 2).
- **X-axis**: Time Horizon (t).
- **Y-axis**: Average Cumulative Regret.

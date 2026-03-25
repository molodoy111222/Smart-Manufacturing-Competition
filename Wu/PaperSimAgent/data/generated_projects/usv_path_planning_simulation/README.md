# USV Path Planning Simulation

## Overview
This project simulates Unmanned Surface Vehicle (USV) path planning in a marine environment with obstacles. It implements simplified versions of algorithms described in the experiment specification (NSGVF, MGVF) to evaluate performance based on cumulative cost (regret).

## Note on Implementation
- **Approximation**: This is an approximate implementation for simulation purposes, not a strict reproduction of the original paper's proprietary code.
- **Algorithms**: UCB1/BL_MOSS mentioned in general templates are replaced by NSGVF/MGVF to match the experiment JSON.
- **Regret**: Defined as cumulative negative reward (cost) based on obstacle distance, heading change, and path length.

## Requirements
- Python 3.8+
- numpy, pandas, matplotlib, pyyaml

## Installation
```bash
pip install -r requirements.txt
```

## Usage

### Quick Verification (Default)
Runs a small-scale simulation to verify code functionality (approx. 1-2 minutes).
```bash
python main.py
```

### Full Experiment
Runs the full-scale simulation for paper-quality results (approx. 10-30 minutes depending on hardware).
```bash
python main.py --config config_full.yaml
```

## Outputs
Results are saved in the `outputs/` directory:
- `results.csv`: Numerical results (Average Cumulative Regret per step).
- `regret_comparison.png`: Comparison of algorithms over time.
- `lambda_sensitivity.png`: Effect of lambda parameter on performance.
- `log.txt`: Execution log.

## Configuration
- `config_quick.yaml`: Reduced horizon, fewer runs, smaller map.
- `config_full.yaml`: Original scale parameters (500m map, longer horizon).

启动：在 PaperSimAgent 目录运行 .\run.ps1
如需安装依赖：C:\Users\45244\miniconda3\envs\env\python.exe -m pip install -r .\requirements.txt
# USV Control Simulation Project

## Overview
This project simulates the trajectory tracking control of an Unmanned Surface Vehicle (USV) using various control algorithms based on the provided experiment specification.

## Algorithms Implemented
1. **FTDO**: Fixed-time Disturbance Observer based Control.
2. **DSC**: Dynamic Surface Control.
3. **SMC**: Sliding Mode Control with hyperbolic tangent reaching law.

## Note on Implementation
- **Approximation**: Since specific simulation parameters (mass, damping, etc.) were not provided in the original paper snippet, reasonable default values are used based on standard USV models. This is an approximate implementation, not a strict paper reproduction.
- **Metrics**: "Cumulative Regret" in plots corresponds to "Cumulative Position Tracking Error" to satisfy output format requirements.
- **Plot Styles**: Algorithm colors follow the template (Blue/Orange) mapped to FTDO/DSC.

## Requirements
- Python 3.8+
- numpy, pandas, matplotlib, pyyaml

## Configuration
Two configurations are provided:
1. **config_quick.yaml**: Small scale (T=100, Runs=5) for quick verification (minutes).
2. **config_full.yaml**: Larger scale (T=1000, Runs=20) for paper-quality results.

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
- `outputs/results.csv`: Numerical results (Average Cumulative Error, Time).
- `outputs/regret_comparison.png`: Error comparison over time.
- `outputs/lambda_sensitivity.png`: Performance vs Control Gain (lambda).

# Ballooning Multi-Armed Bandit Simulation

## Overview
This project simulates a Ballooning Multi-Armed Bandit environment where a new arm arrives at each round. It compares UCB, MOSS, and BL-MOSS algorithms.

## Disclaimer
**Approximation Notice:** The implementation of BL-MOSS and the environment dynamics (specifically the lambda parameter affecting best arm arrival) are conservative approximations based on the provided experiment specifications. This is not a strict paper reproduction but a functional simulation for experimental validation.

## Requirements
- Python 3.8+
- See `requirements.txt`

## Installation
```bash
pip install -r requirements.txt
```

## Usage

### Quick Verification (Default)
Runs a small-scale experiment to verify code functionality (approx. 1-2 minutes).
```bash
python main.py
```

### Full Experiment
Runs the full-scale experiment as per specifications (may take longer).
```bash
python main.py --config config_full.yaml
```

## Outputs
Results are saved in the `outputs/` directory:
- `results.csv`: Cumulative regret data.
- `regret_curves.png`: Plot of regret over time.

## Configuration
- `config_quick.yaml`: Small horizons, fewer runs.
- `config_full.yaml`: Larger horizons, more runs, full parameter sweep.

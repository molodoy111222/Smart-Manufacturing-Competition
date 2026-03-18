# Ballooning Multi-Armed Bandit (BL-MAB) Simulation

## Overview
This project simulates the Ballooning Multi-Armed Bandit problem where the set of arms grows over time. It compares standard UCB1 against a BL-MOSS variant.

## Disclaimer
**Approximation Notice:** The exact algorithm details for BL-MOSS (Section 6 of the reference paper) were not fully provided in the experiment specification. This implementation uses a conservative approximation of MOSS adapted for growing arm sets, with a tunable `lambda` parameter scaling the exploration bonus. This is **not** a strict reproduction of the proprietary algorithm but serves to validate the theoretical bounds and comparison framework.

## Installation
```bash
pip install -r requirements.txt
```

## Usage

### Quick Configuration (Validation)
Runs a small-scale experiment to verify code functionality (approx. 1-2 minutes).
```bash
python main.py
```

### Full Configuration (Paper Results)
Runs a larger-scale experiment suitable for generating paper-quality results (approx. 10-30 minutes depending on hardware).
```bash
python main.py --config config_full.yaml
```

## Outputs
Results are saved in the `outputs/` directory:
- `results.csv`: Numerical results (Regret, Time, Params).
- `regret_comparison.png`: Cumulative regret comparison between UCB1 and BL_MOSS.
- `lambda_sensitivity.png`: Impact of lambda parameter on performance.

## Configuration
- `config_quick.yaml`: Reduced horizon (T=1000), fewer runs (10).
- `config_full.yaml`: Larger horizon (T=10000), more runs (50).

# Ballooning Multi-Armed Bandit Simulation

This project simulates Ballooning Multi-Armed Bandit (MAB) environments where a new arm arrives at each round and remains available.

## Environment
- **Type**: Ballooning MAB
- **Reward**: Bernoulli
- **Regret**: Measured against the best currently available arm.

## Algorithms
- UCB
- MOSS
- BL-MOSS (Conservative implementation)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run simulation:
   ```bash
   python main.py
   ```

## Outputs
- `outputs/results.csv`: Raw regret data.
- `outputs/regret_curves.png`: Visualization of regret curves.

## Configuration
Edit `config.yaml` to change horizons, lambdas, or repetition counts.

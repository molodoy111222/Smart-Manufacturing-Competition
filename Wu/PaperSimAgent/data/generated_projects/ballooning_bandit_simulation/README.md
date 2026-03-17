# Ballooning Multi-Armed Bandit Simulation

## Overview
This project simulates a Ballooning Multi-Armed Bandit environment where a new arm arrives at each round. It compares the performance of UCB, MOSS, and BL-MOSS algorithms.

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
```bash
python main.py
```

## Outputs
- `results.csv`: Contains regret metrics for each run.
- `regret_plot.png`: Visualizes the cumulative regret curves.
- `config.yaml`: Simulation configuration.

## Configuration
Edit `config.yaml` to change horizons, lambda values, algorithms, or repetition counts.

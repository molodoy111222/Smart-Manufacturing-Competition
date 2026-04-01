import argparse
import yaml
import os
import pandas as pd
import time
from usv_sim import run_simulation
from visualization import generate_all_plots

def load_config(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def main():
    parser = argparse.ArgumentParser(description='Multi-USV Formation Simulation')
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Path to config file')
    args = parser.parse_args()
    
    print(f"Loading configuration: {args.config}")
    if not os.path.exists(args.config):
        print(f"Error: Config file {args.config} not found.")
        return
        
    config = load_config(args.config)
    output_dir = config['experiment']['output_dir']
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    start_time = time.time()
    
    # Run Simulation
    df_detail, df_summary = run_simulation(config)
    
    # Save Results
    detail_path = os.path.join(output_dir, 'results_detail.csv')
    summary_path = os.path.join(output_dir, 'results_summary.csv')
    
    pd.DataFrame(df_detail).to_csv(detail_path, index=False)
    pd.DataFrame(df_summary).to_csv(summary_path, index=False)
    
    print(f"Results saved to {output_dir}")
    
    # Generate Plots
    print("Generating plots...")
    generate_all_plots(pd.DataFrame(df_detail), pd.DataFrame(df_summary), output_dir)
    
    end_time = time.time()
    print(f"Total Execution Time: {end_time - start_time:.2f} seconds")
    print("Simulation Complete.")

if __name__ == '__main__':
    main()

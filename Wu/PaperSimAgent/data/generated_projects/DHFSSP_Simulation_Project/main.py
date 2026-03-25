import argparse
import yaml
import os
import time
import pandas as pd
from simulator import DHFSSP_Environment
from visualization import generate_all_plots

def load_config(config_path):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def run_simulation(config):
    sim_cfg = config['simulation']
    param_cfg = config['parameters']
    algos = config['algorithms']
    out_cfg = config['output']
    
    results = []
    
    print(f"--- Starting Simulation ---")
    print(f"Config: {os.path.basename(config_path)}")
    print(f"Jobs: {sim_cfg['num_jobs']}, Machines: {sim_cfg['num_machines']}, Runs: {sim_cfg['repetitions']}")
    
    os.makedirs(out_cfg['save_dir'], exist_ok=True)
    
    for run_id in range(sim_cfg['repetitions']):
        print(f"\n[Run {run_id + 1}/{sim_cfg['repetitions']}]")
        
        for lambda_w in param_cfg['lambda_weights']:
            for algo_name in algos:
                start_time = time.time()
                
                # Init Env
                env = DHFSSP_Environment(
                    num_jobs=sim_cfg['num_jobs'],
                    num_machines=sim_cfg['num_machines'],
                    horizon=sim_cfg['horizon'],
                    arrival_rate_base=param_cfg['arrival_rate_base'],
                    seed=sim_cfg['seed'] + run_id
                )
                
                # Run Algo
                if algo_name == "Greedy_SPT":
                    metrics = env.schedule_greedy()
                elif algo_name == "Meta_Heuristic_Lite":
                    metrics = env.schedule_meta_lite(lambda_weight=lambda_w)
                else:
                    metrics = env.schedule_greedy() # Fallback
                    
                exec_time = time.time() - start_time
                
                # Calculate weighted objective
                weighted_obj = lambda_w * metrics['total_tardiness'] + (1 - lambda_w) * metrics['total_energy']
                
                results.append({
                    "run_id": run_id,
                    "algorithm": algo_name,
                    "lambda_weight": lambda_w,
                    "total_tardiness": metrics['total_tardiness'],
                    "total_energy": metrics['total_energy'],
                    "makespan": metrics['makespan'],
                    "weighted_objective": weighted_obj,
                    "exec_time_sec": exec_time,
                    "num_jobs": sim_cfg['num_jobs']
                })
                
                if out_cfg.get('verbose', False):
                    print(f"  Algo: {algo_name}, Lambda: {lambda_w}, Obj: {weighted_obj:.2f}, Time: {exec_time:.3f}s")
                    
    df = pd.DataFrame(results)
    csv_path = os.path.join(out_cfg['save_dir'], "results.csv")
    df.to_csv(csv_path, index=False)
    print(f"\nResults saved to {csv_path}")
    
    # Generate Plots
    generate_all_plots(df, out_cfg['save_dir'])
    
    return df

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="DHFSSP Simulation")
    parser.add_argument("--config", type=str, default="config_quick.yaml", help="Path to config yaml")
    args = parser.parse_args()
    
    config_path = args.config
    if not os.path.exists(config_path):
        # Fallback to quick if specified not found
        if os.path.exists("config_quick.yaml"):
            config_path = "config_quick.yaml"
            print(f"Warning: {args.config} not found. Using config_quick.yaml")
        else:
            raise FileNotFoundError("No config file found.")
            
    config = load_config(config_path)
    run_simulation(config)

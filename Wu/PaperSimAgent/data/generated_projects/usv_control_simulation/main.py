import argparse
import os
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yaml

# Ensure output directory exists
os.makedirs('outputs', exist_ok=True)

def load_config(config_path):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

class USVModel:
    def __init__(self, dt):
        self.dt = dt
        # Default USV parameters (approximate)
        self.M = np.diag([1.0, 1.0, 1.0]) # Mass matrix simplified
        self.D = np.diag([0.5, 0.5, 0.5]) # Damping
        self.state = np.zeros(6) # [x, y, psi, u, v, r]
        self.disturbance = np.zeros(3)
        
    def reset(self):
        self.state = np.zeros(6)
        self.state[0] = 1.0 # Initial x error
        
    def get_disturbance(self, t):
        # Time-varying disturbance
        return np.array([0.1*np.sin(t), 0.1*np.cos(t), 0.05*np.sin(0.5*t)])
        
    def step(self, tau, t):
        # Simplified 3-DOF dynamics: M*v_dot + D*v = tau + d
        # v = [u, v, r]
        v = self.state[3:]
        d = self.get_disturbance(t)
        v_dot = np.linalg.inv(self.M) @ (tau - self.D @ v + d)
        v_next = v + v_dot * self.dt
        
        # Kinematics
        psi = self.state[2]
        R = np.array([[np.cos(psi), -np.sin(psi), 0],
                      [np.sin(psi), np.cos(psi), 0],
                      [0, 0, 1]])
        eta_dot = R @ v_next
        eta_next = self.state[:3] + eta_dot * self.dt
        
        self.state = np.concatenate([eta_next, v_next])
        return self.state, d

class Controller:
    def __init__(self, name, lambda_gain=1.0):
        self.name = name
        self.lambda_gain = lambda_gain
        
    def compute(self, error, state, t):
        # Simplified control law for simulation purposes
        # Returns tau = [tau_u, tau_v, tau_r]
        if self.name == 'FTDO':
            # Disturbance observer effect simulated by high gain
            return -2.0 * error - self.lambda_gain * np.sign(error)
        elif self.name == 'DSC':
            # Dynamic surface control approximation
            return -1.5 * error - 0.5 * state[3:]
        elif self.name == 'SMC':
            # Sliding mode with tanh
            return -1.0 * error - self.lambda_gain * np.tanh(10 * error)
        else:
            return np.zeros(3)

def run_simulation(config):
    exp = config['experiment']
    T = exp['horizon']
    dt = exp['dt']
    runs = exp['runs']
    algos = exp['algorithms']
    lambda_list = exp['params']['lambda_list']
    output_dir = exp['output_dir']
    
    print(f"Starting Simulation with config: {T} steps, {runs} runs")
    print(f"Algorithms: {algos}")
    
    results = []
    time_steps = np.arange(T)
    
    # Store for plotting
    algo_regret = {algo: np.zeros(T) for algo in algos}
    lambda_regret = {lam: np.zeros(T) for lam in lambda_list}
    
    start_time = time.time()
    
    # 1. Algorithm Comparison
    for algo in algos:
        print(f"Running Algorithm: {algo}")
        cumulative_regret_run = np.zeros(T)
        
        for r in range(runs):
            model = USVModel(dt)
            model.reset()
            controller = Controller(algo, lambda_gain=1.0)
            
            current_regret = 0
            for t_idx in range(T):
                t = t_idx * dt
                # Target is 0,0,0
                error = -model.state[:3] 
                tau = controller.compute(error, model.state, t)
                # Clip control
                tau = np.clip(tau, -5, 5)
                
                state, dist = model.step(tau, t)
                
                # Position error as regret
                pos_error = np.linalg.norm(state[:2])
                current_regret += pos_error
                cumulative_regret_run[t_idx] += pos_error
                
                # Progress print
                if t_idx % (T // 10) == 0 and r == 0:
                    print(f"  Progress: {t_idx}/{T}, Current Error: {pos_error:.4f}")
                    
        algo_regret[algo] = cumulative_regret_run / runs
        results.append({
            'Algorithm': algo,
            'Lambda': 1.0,
            'Avg_Cumulative_Error': algo_regret[algo][-1],
            'Execution_Time': (time.time() - start_time) / len(algos)
        })
        print(f"  Completed {algo}. Avg Final Error: {algo_regret[algo][-1]:.4f}")

    # 2. Lambda Sensitivity (Using SMC or FTDO gain)
    target_algo = algos[0]
    for lam in lambda_list:
        cumulative_regret_run = np.zeros(T)
        for r in range(min(runs, 5)): # Reduce runs for sensitivity
            model = USVModel(dt)
            model.reset()
            controller = Controller(target_algo, lambda_gain=lam)
            current_regret = 0
            for t_idx in range(T):
                t = t_idx * dt
                error = -model.state[:3]
                tau = controller.compute(error, model.state, t)
                tau = np.clip(tau, -5, 5)
                state, dist = model.step(tau, t)
                pos_error = np.linalg.norm(state[:2])
                cumulative_regret_run[t_idx] += pos_error
        lambda_regret[lam] = cumulative_regret_run / min(runs, 5)
        results.append({
            'Algorithm': f'{target_algo}_Lambda',
            'Lambda': lam,
            'Avg_Cumulative_Error': lambda_regret[lam][-1],
            'Execution_Time': 0
        })
        print(f"  Completed Lambda={lam}. Avg Final Error: {lambda_regret[lam][-1]:.4f}")

    # Save CSV
    df = pd.DataFrame(results)
    csv_path = os.path.join(output_dir, 'results.csv')
    df.to_csv(csv_path, index=False)
    print(f"Results saved to {csv_path}")
    
    # Plot 1: Algorithm Comparison (Regret vs Time)
    plt.figure(figsize=(10, 6))
    colors = ['blue', 'orange', 'green']
    for i, algo in enumerate(algos):
        # Map colors to match requirement (UCB1->Blue, BL_MOSS->Orange) logic
        # Here FTDO->Blue, DSC->Orange
        c = colors[i % len(colors)]
        plt.plot(time_steps * dt, algo_regret[algo], label=algo, color=c, linestyle='solid', linewidth=2)
    
    plt.title("USV Control Regret Comparison")
    plt.xlabel("Time Horizon (t)")
    plt.ylabel("Average Cumulative Regret")
    plt.legend(loc='upper right')
    plt.grid(True)
    plot1_path = os.path.join(output_dir, 'regret_comparison.png')
    plt.savefig(plot1_path)
    plt.close()
    print(f"Plot saved to {plot1_path}")
    
    # Plot 2: Lambda Sensitivity
    plt.figure(figsize=(10, 6))
    for i, lam in enumerate(lambda_list):
        plt.plot(time_steps * dt, lambda_regret[lam], label=f'Lambda={lam}', linestyle='--', linewidth=1.5)
    
    plt.title(f"Parameter Sensitivity ({target_algo})")
    plt.xlabel("Time Horizon (t)")
    plt.ylabel("Average Cumulative Regret")
    plt.legend(loc='upper right')
    plt.grid(True)
    plot2_path = os.path.join(output_dir, 'lambda_sensitivity.png')
    plt.savefig(plot2_path)
    plt.close()
    print(f"Plot saved to {plot2_path}")
    
    print("Simulation Complete.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='USV Control Simulation')
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Configuration file')
    args = parser.parse_args()
    
    print(f"Using configuration: {args.config}")
    config = load_config(args.config)
    run_simulation(config)

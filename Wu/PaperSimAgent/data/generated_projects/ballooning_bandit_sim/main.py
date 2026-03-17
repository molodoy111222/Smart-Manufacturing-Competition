import argparse
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import yaml

class BallooningEnvironment:
    def __init__(self, horizon, lambda_param, seed):
        self.horizon = horizon
        self.lambda_param = lambda_param
        self.rng = np.random.default_rng(seed)
        self.arm_means = []
        self.best_arm_idx = self._generate_best_arm_arrival()
        self._generate_arms()
        
    def _generate_best_arm_arrival(self):
        # Conservative approximation: Best arm arrives based on exponential dist scaled by lambda
        # Higher lambda -> earlier arrival (easier)
        scale = self.horizon / (self.lambda_param * 2)
        arrival = int(self.rng.exponential(scale=scale))
        return max(1, min(self.horizon, arrival))
    
    def _generate_arms(self):
        # Generate means for all potential arms up to horizon
        # Best arm has high mean, others have lower mean
        self.arm_means = np.zeros(self.horizon)
        for t in range(self.horizon):
            if t + 1 == self.best_arm_idx:
                self.arm_means[t] = 0.9  # Best arm
            else:
                self.arm_means[t] = 0.3 + self.rng.uniform(0, 0.2)  # Suboptimal arms
                
    def get_reward(self, arm_idx):
        # Arm index is 0-based, corresponding to arrival time - 1
        mean = self.arm_means[arm_idx]
        return 1 if self.rng.random() < mean else 0
    
    def get_best_available_mean(self, t):
        # t is current round (1-based), available arms are 0 to t-1
        return np.max(self.arm_means[:t])

class Agent:
    def __init__(self, n_arms_max, horizon, algo_type):
        self.n_arms_max = n_arms_max
        self.horizon = horizon
        self.algo_type = algo_type
        self.counts = np.zeros(n_arms_max)
        self.values = np.zeros(n_arms_max)
        self.t = 0
        
    def select_arm(self, available_arms):
        self.t += 1
        # Initialize unseen arms
        for arm in available_arms:
            if self.counts[arm] == 0:
                return arm
        
        ucb_values = []
        for arm in available_arms:
            if self.counts[arm] > 0:
                mean = self.values[arm] / self.counts[arm]
                bonus = self._calculate_bonus(arm)
                ucb_values.append(mean + bonus)
            else:
                ucb_values.append(np.inf)
        
        return available_arms[np.argmax(ucb_values)]
    
    def _calculate_bonus(self, arm):
        n = self.counts[arm]
        if n == 0: return np.inf
        
        if self.algo_type == 'UCB':
            return np.sqrt(2 * np.log(self.t) / n)
        elif self.algo_type == 'MOSS':
            # Using current t as horizon estimate
            return np.sqrt(max(0, np.log(self.t / n)) / n)
        elif self.algo_type == 'BL-MOSS':
            # Approximation for Ballooning: log(t) / n
            return np.sqrt(np.log(self.t) / n)
        return 0
    
    def update(self, arm, reward):
        self.counts[arm] += 1
        self.values[arm] += reward

def run_simulation(horizon, lambda_param, run_id, seed):
    env = BallooningEnvironment(horizon, lambda_param, seed)
    algorithms = ['UCB', 'MOSS', 'BL-MOSS']
    agents = {name: Agent(horizon, horizon, name) for name in algorithms}
    
    regrets = {name: [] for name in algorithms}
    
    for t in range(1, horizon + 1):
        available_arms = list(range(t))  # Arms 0 to t-1
        best_mean = env.get_best_available_mean(t)
        
        for name, agent in agents.items():
            arm = agent.select_arm(available_arms)
            reward = env.get_reward(arm)
            agent.update(arm, reward)
            instant_regret = best_mean - env.arm_means[arm]
            regrets[name].append(instant_regret)
            
    # Cumulative regret
    cum_regrets = {name: np.cumsum(r) for name, r in regrets.items()}
    return cum_regrets

def main():
    parser = argparse.ArgumentParser(description='Ballooning Bandit Simulation')
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Config file path')
    args = parser.parse_args()
    
    print(f"Loading config: {args.config}")
    with open(args.config, 'r') as f:
        config = yaml.safe_load(f)
    
    horizons = config['horizons']
    lambdas = config['lambdas']
    runs = config['runs']
    seed = config.get('seed', 42)
    output_dir = config.get('output_dir', 'outputs')
    
    os.makedirs(output_dir, exist_ok=True)
    
    all_results = []
    algorithms = ['UCB', 'MOSS', 'BL-MOSS']
    
    total_tasks = len(horizons) * len(lambdas) * runs
    task_count = 0
    
    for T in horizons:
        for lam in lambdas:
            for r in range(runs):
                task_count += 1
                current_seed = seed + task_count
                print(f"Progress: {task_count}/{total_tasks} | T={T}, Lambda={lam}, Run={r+1}")
                
                cum_regrets = run_simulation(T, lam, r, current_seed)
                
                for algo in algorithms:
                    for t_step, reg in enumerate(cum_regrets[algo]):
                        all_results.append({
                            'horizon': T,
                            'lambda': lam,
                            'run': r + 1,
                            'algorithm': algo,
                            'time_step': t_step + 1,
                            'cumulative_regret': reg
                        })
    
    # Save CSV
    df = pd.DataFrame(all_results)
    csv_path = os.path.join(output_dir, 'results.csv')
    df.to_csv(csv_path, index=False)
    print(f"Results saved to {csv_path}")
    
    # Plot
    plt.figure(figsize=(10, 6))
    # Group by horizon and lambda for plotting average regret
    # Simplified: Plot average regret for first horizon/lambda combo to ensure quick output
    if not df.empty:
        # Filter for first config to avoid overcrowding in quick run
        sample_T = horizons[0]
        sample_lam = lambdas[0]
        subset = df[(df['horizon'] == sample_T) & (df['lambda'] == sample_lam)]
        
        for algo in algorithms:
            algo_data = subset[subset['algorithm'] == algo]
            mean_regret = algo_data.groupby('time_step')['cumulative_regret'].mean()
            plt.plot(mean_regret.index, mean_regret.values, label=algo)
        
        plt.xlabel('Time Step')
        plt.ylabel('Cumulative Regret')
        plt.title(f'Regret Curves (T={sample_T}, Lambda={sample_lam})')
        plt.legend()
        plt.grid(True)
        
        png_path = os.path.join(output_dir, 'regret_curves.png')
        plt.savefig(png_path)
        print(f"Plot saved to {png_path}")
    
    print("Simulation completed.")

if __name__ == '__main__':
    main()

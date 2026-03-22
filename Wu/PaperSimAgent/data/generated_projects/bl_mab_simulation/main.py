import argparse
import os
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yaml

# Ensure reproducibility
np.random.seed(42)

class Environment:
    def __init__(self, horizon, arrival_prob):
        self.horizon = horizon
        self.arrival_prob = arrival_prob
        self.arm_means = []  # True means of arrived arms
        self.current_arms = []  # Indices of available arms
        self.t = 0
        
    def step(self):
        self.t += 1
        # Arm Arrival Process (Ballooning)
        # At most one new arm arrives at each time instant
        if np.random.rand() < self.arrival_prob or len(self.arm_means) == 0:
            # Ensure at least one arm exists at start
            if len(self.arm_means) == 0:
                new_mean = np.random.uniform(0.2, 0.8)
                self.arm_means.append(new_mean)
                self.current_arms.append(len(self.arm_means) - 1)
            elif np.random.rand() < self.arrival_prob:
                new_mean = np.random.uniform(0.2, 0.8)
                self.arm_means.append(new_mean)
                self.current_arms.append(len(self.arm_means) - 1)
        
        # Get rewards for all current arms
        rewards = []
        for idx in self.current_arms:
            mean = self.arm_means[idx]
            # Bernoulli-like reward supported on [0, 1]
            reward = 1.0 if np.random.rand() < mean else 0.0
            rewards.append(reward)
            
        # Optimal reward is the max mean among currently available arms
        optimal_mean = max([self.arm_means[idx] for idx in self.current_arms])
        
        return self.current_arms, rewards, optimal_mean

class UCB1:
    def __init__(self, num_actions):
        self.counts = np.zeros(num_actions)
        self.values = np.zeros(num_actions)
        self.total_count = 0
        
    def select_action(self, available_actions):
        # Initialize unvisited actions
        for action in available_actions:
            if self.counts[action] == 0:
                return action
        
        # UCB Calculation
        ucb_values = []
        for action in available_actions:
            avg = self.values[action] / self.counts[action]
            bonus = np.sqrt((2 * np.log(self.total_count)) / self.counts[action])
            ucb_values.append(avg + bonus)
        
        return available_actions[np.argmax(ucb_values)]
    
    def update(self, action, reward):
        self.counts[action] += 1
        self.values[action] += reward
        self.total_count += 1

class BL_MOSS:
    def __init__(self, num_actions, lambda_param=1.0):
        self.counts = np.zeros(num_actions)
        self.values = np.zeros(num_actions)
        self.total_count = 0
        self.lambda_param = lambda_param
        self.total_arms_seen = 0
        
    def select_action(self, available_actions, total_arms_seen):
        self.total_arms_seen = total_arms_seen
        
        # Initialize unvisited actions
        for action in available_actions:
            if self.counts[action] == 0:
                return action
        
        # MOSS-like Calculation adapted for Ballooning
        # Exploration term depends on total arms seen historically
        ucb_values = []
        for action in available_actions:
            avg = self.values[action] / self.counts[action]
            # Approximation: Use total_arms_seen to scale exploration
            bonus = self.lambda_param * np.sqrt((np.log(self.total_count + 1) + np.log(total_arms_seen + 1)) / self.counts[action])
            ucb_values.append(avg + bonus)
            
        return available_actions[np.argmax(ucb_values)]
    
    def update(self, action, reward):
        self.counts[action] += 1
        self.values[action] += reward
        self.total_count += 1

def run_simulation(config):
    horizon = config['horizon']
    num_runs = config['num_runs']
    lambdas = config['lambdas']
    arrival_prob = config['arrival_prob']
    output_dir = config['output_dir']
    verbose = config.get('verbose', True)
    
    os.makedirs(output_dir, exist_ok=True)
    
    results_data = []
    
    print(f"Starting Simulation with Horizon={horizon}, Runs={num_runs}")
    print(f"Configuration: {os.path.basename(args.config)}")
    
    for lambda_val in lambdas:
        print(f"\n--- Running Lambda={lambda_val} ---")
        for run in range(num_runs):
            if verbose and run % 5 == 0:
                print(f"Progress: Run {run+1}/{num_runs}")
                
            env = Environment(horizon, arrival_prob)
            # Initialize algorithms with a safe upper bound for arms
            max_arms = int(horizon * 1.5) 
            ucb = UCB1(max_arms)
            bl_moss = BL_MOSS(max_arms, lambda_param=lambda_val)
            
            cumulative_regret_ucb = 0
            cumulative_regret_moss = 0
            
            regret_history_ucb = []
            regret_history_moss = []
            
            start_time = time.time()
            
            for t in range(horizon):
                available_actions, rewards, optimal_mean = env.step()
                
                # UCB1 Step
                action_ucb = ucb.select_action(available_actions)
                reward_ucb = rewards[available_actions.index(action_ucb)]
                ucb.update(action_ucb, reward_ucb)
                cumulative_regret_ucb += (optimal_mean - reward_ucb)
                
                # BL_MOSS Step
                action_moss = bl_moss.select_action(available_actions, len(env.arm_means))
                reward_moss = rewards[available_actions.index(action_moss)]
                bl_moss.update(action_moss, reward_moss)
                cumulative_regret_moss += (optimal_mean - reward_moss)
                
                # Record history for plotting (every 10 steps to save memory)
                if t % 10 == 0:
                    regret_history_ucb.append(cumulative_regret_ucb)
                    regret_history_moss.append(cumulative_regret_moss)
                    
                # Progress Print
                if verbose and t % (horizon // 10) == 0:
                    print(f"  Time Step: {t}/{horizon}, Avg Regret UCB: {cumulative_regret_ucb/(t+1):.4f}, MOSS: {cumulative_regret_moss/(t+1):.4f}")
            
            exec_time = time.time() - start_time
            
            # Store Results
            results_data.append({
                'lambda': lambda_val,
                'run': run,
                'horizon': horizon,
                'algorithm': 'UCB1',
                'final_regret': cumulative_regret_ucb,
                'exec_time': exec_time
            })
            results_data.append({
                'lambda': lambda_val,
                'run': run,
                'horizon': horizon,
                'algorithm': 'BL_MOSS',
                'final_regret': cumulative_regret_moss,
                'exec_time': exec_time
            })
            
            # Store histories for plotting (only for first run of each lambda to save space)
            if run == 0:
                plot_data = {
                    'lambda': lambda_val,
                    'ucb': regret_history_ucb,
                    'moss': regret_history_moss,
                    'steps': list(range(0, horizon, 10))
                }
                # We will aggregate this later for plotting
                if 'plot_histories' not in locals():
                    plot_histories = []
                plot_histories.append(plot_data)

    # Save CSV
    df = pd.DataFrame(results_data)
    csv_path = os.path.join(output_dir, 'results.csv')
    df.to_csv(csv_path, index=False)
    print(f"\nResults saved to {csv_path}")
    
    # Generate Plots
    generate_plots(plot_histories, output_dir, horizon)
    
    # Summary
    print("\n--- Summary ---")
    print(df.groupby(['algorithm', 'lambda'])['final_regret'].mean())

def generate_plots(histories, output_dir, horizon):
    plt.style.use('seaborn-v0_8-whitegrid')
    
    # 1. Regret Comparison (UCB1 vs BL_MOSS)
    # Aggregate average regret over lambdas for the comparison plot
    # Use the first lambda history for standard comparison or average them
    # For simplicity, we plot the average of the histories provided
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Collect all steps to ensure alignment
    all_steps = histories[0]['steps']
    avg_ucb = np.zeros(len(all_steps))
    avg_moss = np.zeros(len(all_steps))
    
    for h in histories:
        avg_ucb += np.array(h['ucb'])
        avg_moss += np.array(h['moss'])
        
    avg_ucb /= len(histories)
    avg_moss /= len(histories)
    
    # Plot UCB1 (Blue)
    ax.plot(all_steps, avg_ucb, color='blue', linestyle='solid', linewidth=2, label='UCB1')
    # Plot BL_MOSS (Orange)
    ax.plot(all_steps, avg_moss, color='orange', linestyle='solid', linewidth=2, label='BL_MOSS')
    
    ax.set_title('Ballooning MAB Regret Comparison', fontsize=14)
    ax.set_xlabel('Time Horizon (t)', fontsize=12)
    ax.set_ylabel('Average Cumulative Regret', fontsize=12)
    ax.legend(loc='upper right')
    
    plot_path1 = os.path.join(output_dir, 'regret_comparison.png')
    plt.savefig(plot_path1)
    plt.close()
    print(f"Plot saved to {plot_path1}")
    
    # 2. Lambda Sensitivity
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = plt.cm.viridis(np.linspace(0, 1, len(histories)))
    
    for i, h in enumerate(histories):
        label = f"Lambda={h['lambda']}"
        # Plot MOSS regret for different lambdas
        ax.plot(h['steps'], h['moss'], color=colors[i], linestyle='solid', linewidth=2, label=label)
        
    ax.set_title('BL_MOSS Lambda Parameter Sensitivity', fontsize=14)
    ax.set_xlabel('Time Horizon (t)', fontsize=12)
    ax.set_ylabel('Average Cumulative Regret', fontsize=12)
    ax.legend(loc='upper right')
    
    plot_path2 = os.path.join(output_dir, 'lambda_sensitivity.png')
    plt.savefig(plot_path2)
    plt.close()
    print(f"Plot saved to {plot_path2}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='BL-MAB Simulation')
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Path to config file')
    args = parser.parse_args()
    
    print(f"Loading configuration: {args.config}")
    
    if not os.path.exists(args.config):
        print(f"Error: Config file {args.config} not found.")
        exit(1)
        
    with open(args.config, 'r') as f:
        config = yaml.safe_load(f)
        
    run_simulation(config)

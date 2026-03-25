import os
import sys
import argparse
import yaml
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Ensure outputs directory exists
os.makedirs('outputs', exist_ok=True)

def load_config(config_path):
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def log_message(message, log_file):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}"
    print(log_entry)
    with open(log_file, 'a') as f:
        f.write(log_entry + "\n")

class MarineEnvironment:
    def __init__(self, config):
        self.map_size = config['experiment']['map_size']
        self.obstacle_count = config['experiment']['obstacle_count']
        self.horizon = config['experiment']['horizon']
        self.speed = config['experiment']['parameters']['speed']
        self.rng = np.random.default_rng(config['experiment']['seed'])
        
        # Generate obstacles (circles)
        self.obstacles = []
        for _ in range(self.obstacle_count):
            x = self.rng.uniform(50, self.map_size - 50)
            y = self.rng.uniform(50, self.map_size - 50)
            r = self.rng.uniform(5, 15)
            self.obstacles.append({'x': x, 'y': y, 'r': r})
        
        # Start and Target
        self.start = np.array([10.0, 10.0])
        self.target = np.array([self.map_size - 10.0, self.map_size - 10.0])
        
    def reset(self):
        self.usv_pos = self.start.copy()
        self.heading = 0.0
        self.step_count = 0
        return self._get_state()
    
    def _get_state(self):
        # Simple state: relative position to target, lidar-like obstacle distances
        rel_pos = self.target - self.usv_pos
        dist_to_target = np.linalg.norm(rel_pos)
        
        # Simulate 21 groups of lidar sampling (as per spec)
        lidar_readings = []
        for angle in np.linspace(-50, 50, 21):
            rad = np.deg2rad(angle + self.heading)
            ray_dir = np.array([np.cos(rad), np.sin(rad)])
            min_dist = self.map_size
            for obs in self.obstacles:
                obs_vec = np.array([obs['x'], obs['y']]) - self.usv_pos
                proj = np.dot(obs_vec, ray_dir)
                if proj > 0:
                    perp = obs_vec - proj * ray_dir
                    dist_perp = np.linalg.norm(perp)
                    if dist_perp < obs['r']:
                        dist_along = proj - np.sqrt(obs['r']**2 - dist_perp**2)
                        if dist_along < min_dist:
                            min_dist = dist_along
            lidar_readings.append(min_dist)
            
        return {
            'pos': self.usv_pos.copy(),
            'heading': self.heading,
            'dist_to_target': dist_to_target,
            'lidar': np.array(lidar_readings)
        }
    
    def step(self, action, lambda_param):
        # action: desired heading change or vector
        # Simplified dynamics: 1-order model
        new_heading = action
        self.heading = new_heading % (2 * np.pi)
        
        move_vec = np.array([np.cos(self.heading), np.sin(self.heading)]) * self.speed
        self.usv_pos += move_vec
        self.step_count += 1
        
        # Calculate Reward/Cost
        state = self._get_state()
        
        # 1. Obstacle distance reward (penalize closeness)
        obs_penalty = 0.0
        for obs in self.obstacles:
            dist = np.linalg.norm(self.usv_pos - np.array([obs['x'], obs['y']]))
            if dist < obs['r'] + 5: # Safety margin
                obs_penalty += (obs['r'] + 5 - dist)
        
        # 2. Heading angle change reward (penalize sharp turns)
        # Simplified: penalize deviation from target heading
        target_heading = np.arctan2(self.target[1] - self.usv_pos[1], self.target[0] - self.usv_pos[0])
        heading_err = np.abs(np.arctan2(np.sin(self.heading - target_heading), np.cos(self.heading - target_heading)))
        
        # 3. Path length to target (encourage progress)
        progress_penalty = state['dist_to_target']
        
        # Weighted sum
        # lambda_param balances obstacle avoidance vs target seeking
        cost = lambda_param * obs_penalty + (1 - lambda_param) * (progress_penalty * 0.1 + heading_err)
        
        done = state['dist_to_target'] < 10.0 or self.step_count >= self.horizon
        return state, -cost, done # Return negative cost as reward for standard RL convention, but we track cost as regret

class Algorithm:
    def __init__(self, name, env):
        self.name = name
        self.env = env
        
    def act(self, state, lambda_param):
        raise NotImplementedError

class NSGVF(Algorithm):
    def __init__(self, env):
        super().__init__("NSGVF", env)
        
    def act(self, state, lambda_param):
        # Null-Space Guidance: Prioritize obstacle avoidance in null space of target motion
        target_vec = self.env.target - state['pos']
        target_heading = np.arctan2(target_vec[1], target_vec[0])
        
        # Simple potential field approximation
        obstacle_force = np.zeros(2)
        for obs in self.env.obstacles:
            dist = np.linalg.norm(state['pos'] - np.array([obs['x'], obs['y']]))
            if dist < 30: # Influence range
                direction = state['pos'] - np.array([obs['x'], obs['y']])
                obstacle_force += direction / (dist**2 + 1)
        
        # Combine
        if lambda_param > 0.5:
            # Strong avoidance
            final_vec = target_vec * 0.5 + obstacle_force * 2.0
        else:
            # Strong target
            final_vec = target_vec + obstacle_force
            
        return np.arctan2(final_vec[1], final_vec[0])

class MGVF(Algorithm):
    def __init__(self, env):
        super().__init__("MGVF", env)
        
    def act(self, state, lambda_param):
        # Modified Guidance: Smoother blending
        target_vec = self.env.target - state['pos']
        target_heading = np.arctan2(target_vec[1], target_vec[0])
        
        obstacle_force = np.zeros(2)
        for obs in self.env.obstacles:
            dist = np.linalg.norm(state['pos'] - np.array([obs['x'], obs['y']]))
            if dist < 30:
                direction = state['pos'] - np.array([obs['x'], obs['y']])
                obstacle_force += direction / (dist + 1)
        
        # Modified blending
        final_vec = target_vec * (1.0 + lambda_param) + obstacle_force * (2.0 - lambda_param)
        return np.arctan2(final_vec[1], final_vec[0])

def run_experiment(config, log_file):
    env_config = config['experiment']
    horizon = env_config['horizon']
    repetitions = env_config['repetitions']
    lambda_values = env_config['parameters']['lambda_values']
    alg_names = env_config['algorithms']
    
    log_message(f"Starting Experiment: {env_config['name']}", log_file)
    log_message(f"Horizon: {horizon}, Repetitions: {repetitions}", log_file)
    
    results_data = []
    
    # Store for plotting
    # Structure: {alg_name: {lambda: [avg_regret_per_step]}}
    plot_data = {alg: {lam: np.zeros(horizon) for lam in lambda_values} for alg in alg_names}
    
    for run_idx in range(repetitions):
        log_message(f"Running Repetition {run_idx + 1}/{repetitions}", log_file)
        env = MarineEnvironment(config)
        
        for alg_name in alg_names:
            if alg_name == "NSGVF":
                alg = NSGVF(env)
            elif alg_name == "MGVF":
                alg = MGVF(env)
            else:
                continue # Skip others for this simulation scope
                
            for lam_idx, lam in enumerate(lambda_values):
                state = env.reset()
                cumulative_regret = 0.0
                
                for t in range(horizon):
                    action = alg.act(state, lam)
                    next_state, reward, done = env.step(action, lam)
                    cost = -reward # Convert back to cost
                    cumulative_regret += cost
                    
                    # Accumulate for average
                    plot_data[alg_name][lam][t] += cumulative_regret
                    
                    state = next_state
                    if done:
                        # Fill remaining steps with last value for plotting consistency
                        if t < horizon - 1:
                            plot_data[alg_name][lam][t+1:] += cumulative_regret
                        break
                
                # Log progress periodically
                if run_idx % 5 == 0 and t == horizon - 1:
                    log_message(f"  Alg: {alg_name}, Lambda: {lam}, Final Cost: {cumulative_regret:.2f}", log_file)
    
    # Average over repetitions
    for alg in alg_names:
        for lam in lambda_values:
            plot_data[alg][lam] /= repetitions
            for t in range(horizon):
                results_data.append({
                    "repetition": "average",
                    "algorithm": alg,
                    "lambda": lam,
                    "time_step": t,
                    "cumulative_regret": plot_data[alg][lam][t]
                })
    
    # Save CSV
    df = pd.DataFrame(results_data)
    csv_path = os.path.join(config['output']['directory'], "results.csv")
    df.to_csv(csv_path, index=False)
    log_message(f"Results saved to {csv_path}", log_file)
    
    # Plot 1: Regret Comparison (Fixed Lambda, e.g., 0.5)
    target_lambda = lambda_values[len(lambda_values)//2]
    plt.figure(figsize=(10, 6))
    
    # Color mapping as per requirement (UCB1->Blue, BL_MOSS->Orange adapted to NSGVF/MGVF)
    colors = {"NSGVF": "blue", "MGVF": "orange"}
    
    for alg in alg_names:
        if alg in colors:
            y_vals = plot_data[alg][target_lambda]
            plt.plot(np.arange(horizon), y_vals, color=colors[alg], linestyle='solid', linewidth=2, label=alg)
    
    plt.title("USV Path Planning Regret Comparison")
    plt.xlabel("Time Horizon (t)")
    plt.ylabel("Average Cumulative Regret")
    plt.legend(loc="upper right")
    plt.grid(True, alpha=0.3)
    plot1_path = os.path.join(config['output']['directory'], "regret_comparison.png")
    plt.savefig(plot1_path)
    plt.close()
    log_message(f"Plot saved to {plot1_path}", log_file)
    
    # Plot 2: Lambda Sensitivity (For NSGVF)
    plt.figure(figsize=(10, 6))
    for lam in lambda_values:
        y_vals = plot_data["NSGVF"][lam]
        plt.plot(np.arange(horizon), y_vals, label=f"Lambda={lam}")
    
    plt.title("NSGVF Lambda Parameter Sensitivity")
    plt.xlabel("Time Horizon (t)")
    plt.ylabel("Average Cumulative Regret")
    plt.legend(loc="upper right")
    plt.grid(True, alpha=0.3)
    plot2_path = os.path.join(config['output']['directory'], "lambda_sensitivity.png")
    plt.savefig(plot2_path)
    plt.close()
    log_message(f"Plot saved to {plot2_path}", log_file)

def main():
    parser = argparse.ArgumentParser(description="USV Path Planning Simulation")
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Path to config file')
    args = parser.parse_args()
    
    print(f"Using configuration: {args.config}")
    log_file = os.path.join('outputs', 'log.txt')
    log_message(f"Initialized with config: {args.config}", log_file)
    
    try:
        config = load_config(args.config)
        run_experiment(config, log_file)
        log_message("Experiment completed successfully.", log_file)
    except Exception as e:
        log_message(f"Error occurred: {str(e)}", log_file)
        raise e

if __name__ == "__main__":
    main()

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yaml
import os
from tqdm import tqdm

# Load Configuration
with open('config.yaml', 'r') as f:
    config = yaml.safe_load(f)

HORIZONS = config['horizons']
LAMBDAS = config['lambdas']
ALGORITHMS = config['algorithms']
REPETITIONS = config.get('repetitions', 50)
OUTPUT_DIR = config.get('output_dir', './outputs')

os.makedirs(OUTPUT_DIR, exist_ok=True)

class BallooningEnv:
    def __init__(self, horizon, lam):
        self.horizon = horizon
        self.lam = lam
        self.arm_means = []
        self.t = 0
        
    def reset(self):
        self.t = 0
        self.arm_means = []
        # Pre-generate means for all potential arms up to horizon
        # Using Beta(1, lambda) to generate means in [0,1] dependent on lambda
        self.all_means = np.random.beta(1, self.lam, self.horizon)
        return self
    
    def step(self, action):
        # action is index of arm chosen (0-based)
        # At round t (1-based), arm t-1 becomes available
        # Available arms are 0 to t-1
        if self.t >= self.horizon:
            return 0, 0
            
        # Reveal new arm mean if not already revealed (actually all pre-generated)
        # But logically available set grows
        current_available_count = self.t + 1
        
        # Get reward
        mean = self.all_means[action]
        reward = np.random.binomial(1, mean)
        
        # Calculate optimal mean among currently available arms (0 to t)
        optimal_mean = np.max(self.all_means[:current_available_count])
        instant_regret = optimal_mean - mean
        
        self.t += 1
        return reward, instant_regret

class Agent:
    def __init__(self, n_arms, horizon):
        self.n_arms = n_arms # Dynamic
        self.horizon = horizon
        self.counts = np.zeros(horizon)
        self.values = np.zeros(horizon)
        
    def select_arm(self, available_arms):
        raise NotImplementedError
        
    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        self.values[arm] += (reward - self.values[arm]) / n

class UCB(Agent):
    def select_arm(self, available_arms):
        t = sum(self.counts)
        if t < len(available_arms):
            # Explore unseen arms first
            for arm in available_arms:
                if self.counts[arm] == 0:
                    return arm
        
        ucb_values = np.zeros(len(available_arms))
        for i, arm in enumerate(available_arms):
            bonus = np.sqrt(2 * np.log(t + 1) / self.counts[arm])
            ucb_values[i] = self.values[arm] + bonus
        
        return available_arms[np.argmax(ucb_values)]

class MOSS(Agent):
    def __init__(self, n_arms, horizon):
        super().__init__(n_arms, horizon)
        self.T = horizon
        
    def select_arm(self, available_arms):
        t = sum(self.counts)
        if t < len(available_arms):
            for arm in available_arms:
                if self.counts[arm] == 0:
                    return arm
        
        moss_values = np.zeros(len(available_arms))
        # Conservative MOSS implementation for ballooning
        # Using max(T, t) and current available K
        K = len(available_arms)
        for i, arm in enumerate(available_arms):
            term = np.log(max(self.T / K, 1)) / self.counts[arm]
            bonus = np.sqrt(max(term, 0))
            moss_values[i] = self.values[arm] + bonus
            
        return available_arms[np.argmax(moss_values)]

class BLMOSS(Agent):
    def __init__(self, n_arms, horizon):
        super().__init__(n_arms, horizon)
        self.T = horizon
        
    def select_arm(self, available_arms):
        t = sum(self.counts)
        if t < len(available_arms):
            for arm in available_arms:
                if self.counts[arm] == 0:
                    return arm
        
        # Ballooning MOSS Conservative Implementation
        # Adapt exploration bonus to current time step t and available arms K
        K = len(available_arms)
        moss_values = np.zeros(len(available_arms))
        
        for i, arm in enumerate(available_arms):
            # Use current time t instead of fixed T for ballooning adaptation
            term = np.log(max(t / K, 1)) / self.counts[arm]
            bonus = np.sqrt(max(term, 0))
            moss_values[i] = self.values[arm] + bonus
            
        return available_arms[np.argmax(moss_values)]

def get_agent(name, horizon):
    if name == "UCB":
        return UCB(horizon, horizon)
    elif name == "MOSS":
        return MOSS(horizon, horizon)
    elif name == "BL-MOSS":
        return BLMOSS(horizon, horizon)
    else:
        return UCB(horizon, horizon)

def run_simulation():
    results = []
    
    for T in HORIZONS:
        for lam in LAMBDAS:
            for algo_name in ALGORITHMS:
                regrets = np.zeros(T)
                
                for rep in range(REPETITIONS):
                    env = BallooningEnv(T, lam).reset()
                    agent = get_agent(algo_name, T)
                    
                    for t in range(T):
                        # Available arms are 0 to t
                        available = list(range(t + 1))
                        action = agent.select_arm(available)
                        reward, regret = env.step(action)
                        agent.update(action, reward)
                        regrets[t] += regret
                        
                avg_regret = regrets / REPETITIONS
                
                for t in range(T):
                    results.append({
                        "horizon": T,
                        "lambda": lam,
                        "algorithm": algo_name,
                        "time": t + 1,
                        "cumulative_regret": np.sum(avg_regret[:t+1])
                    })
                    
                print(f"Completed T={T}, lambda={lam}, Algo={algo_name}")
                
    df = pd.DataFrame(results)
    df.to_csv(os.path.join(OUTPUT_DIR, "results.csv"), index=False)
    return df

def plot_results(df):
    plt.figure(figsize=(10, 6))
    
    # Plot for each horizon and lambda combination
    # Group by horizon and lambda for clarity, or overlay
    # Let's plot separate subplots for Horizons
    
    fig, axes = plt.subplots(1, len(HORIZONS), figsize=(18, 5))
    if len(HORIZONS) == 1:
        axes = [axes]
        
    for i, T in enumerate(HORIZONS):
        ax = axes[i]
        subset = df[df['horizon'] == T]
        
        for lam in LAMBDAS:
            lam_subset = subset[subset['lambda'] == lam]
            for algo in ALGORITHMS:
                algo_subset = lam_subset[lam_subset['algorithm'] == algo]
                ax.plot(algo_subset['time'], algo_subset['cumulative_regret'], 
                        label=f"{algo} (λ={lam})")
        
        ax.set_title(f"Horizon T={T}")
        ax.set_xlabel("Time")
        ax.set_ylabel("Cumulative Regret")
        ax.legend(fontsize=8)
        ax.grid(True)
        
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "regret_curves.png"))
    plt.close()
    print(f"Plot saved to {OUTPUT_DIR}/regret_curves.png")

if __name__ == "__main__":
    print("Starting Ballooning MAB Simulation...")
    df = run_simulation()
    plot_results(df)
    print("Simulation Complete.")

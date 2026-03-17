import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yaml
import os

class BallooningEnv:
    def __init__(self, horizon, lambda_param):
        self.horizon = horizon
        self.lambda_param = lambda_param
        self.means = []
        self.t = 0
    
    def add_arm(self):
        mean = np.random.beta(1, self.lambda_param)
        self.means.append(mean)
        self.t += 1
        return len(self.means) - 1
    
    def pull(self, arm_id):
        return np.random.binomial(1, self.means[arm_id])
    
    def get_best_current_mean(self):
        if not self.means:
            return 0.0
        return max(self.means)

class UCB:
    def __init__(self):
        self.counts = []
        self.values = []
    
    def select_arm(self, n_arms):
        while len(self.counts) < n_arms:
            self.counts.append(0)
            self.values.append(0.0)
        
        for i in range(n_arms):
            if self.counts[i] == 0:
                return i
        
        ucb_values = []
        total_count = sum(self.counts)
        for i in range(n_arms):
            bonus = np.sqrt(2 * np.log(total_count) / self.counts[i])
            ucb_values.append(self.values[i] + bonus)
        return np.argmax(ucb_values)
    
    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        value = self.values[arm]
        self.values[arm] = ((n - 1) * value + reward) / n

class MOSS:
    def __init__(self, horizon, n_arms_init):
        self.horizon = horizon
        self.counts = []
        self.values = []
        self.n_arms_init = n_arms_init
    
    def select_arm(self, n_arms):
        while len(self.counts) < n_arms:
            self.counts.append(0)
            self.values.append(0.0)
        
        for i in range(n_arms):
            if self.counts[i] == 0:
                return i
        
        total_count = sum(self.counts)
        ucb_values = []
        k = max(1, n_arms)
        term = np.log(max(1, self.horizon / k))
        bonus_val = max(0, term + np.log(max(1, term)))
        
        for i in range(n_arms):
            bonus = np.sqrt(bonus_val / (2 * self.counts[i]))
            ucb_values.append(self.values[i] + bonus)
        return np.argmax(ucb_values)
    
    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        value = self.values[arm]
        self.values[arm] = ((n - 1) * value + reward) / n

class BLMOSS:
    def __init__(self, horizon):
        self.horizon = horizon
        self.counts = []
        self.values = []
    
    def select_arm(self, n_arms):
        while len(self.counts) < n_arms:
            self.counts.append(0)
            self.values.append(0.0)
        
        for i in range(n_arms):
            if self.counts[i] == 0:
                return i
        
        total_count = sum(self.counts)
        ucb_values = []
        k = max(1, n_arms)
        t = max(1, total_count)
        term = np.log(max(1, self.horizon / k))
        bonus_val = max(0, term + np.log(max(1, term)))
        
        for i in range(n_arms):
            bonus = np.sqrt(bonus_val / (2 * self.counts[i]))
            ucb_values.append(self.values[i] + bonus)
        return np.argmax(ucb_values)
    
    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        value = self.values[arm]
        self.values[arm] = ((n - 1) * value + reward) / n

def run_simulation(horizon, lambda_val, algo_name, rep_id):
    np.random.seed(rep_id)
    env = BallooningEnv(horizon, lambda_val)
    
    if algo_name == "UCB":
        agent = UCB()
    elif algo_name == "MOSS":
        agent = MOSS(horizon, 1)
    elif algo_name == "BL-MOSS":
        agent = BLMOSS(horizon)
    else:
        agent = UCB()
    
    cumulative_regret = 0
    regrets = []
    
    for t in range(1, horizon + 1):
        new_arm_id = env.add_arm()
        n_arms = len(env.means)
        
        chosen_arm = agent.select_arm(n_arms)
        reward = env.pull(chosen_arm)
        agent.update(chosen_arm, reward)
        
        best_mean = env.get_best_current_mean()
        instant_regret = best_mean - env.means[chosen_arm]
        cumulative_regret += instant_regret
        regrets.append(cumulative_regret)
    
    return regrets

def main():
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    exp_cfg = config["experiment"]
    horizons = exp_cfg["horizon_list"]
    lambdas = exp_cfg["lambda_values"]
    algorithms = exp_cfg["algorithms"]
    repetitions = exp_cfg.get("repetitions", 10)
    output_dir = exp_cfg.get("output_dir", "./outputs")
    
    os.makedirs(output_dir, exist_ok=True)
    
    all_results = []
    
    for h in horizons:
        for lam in lambdas:
            for algo in algorithms:
                print(f"Running H={h}, Lambda={lam}, Algo={algo}")
                for r in range(repetitions):
                    regrets = run_simulation(h, lam, algo, r)
                    for t, reg in enumerate(regrets):
                        all_results.append({
                            "horizon": h,
                            "lambda": lam,
                            "algorithm": algo,
                            "repetition": r,
                            "time_step": t + 1,
                            "cumulative_regret": reg
                        })
    
    df = pd.DataFrame(all_results)
    df.to_csv(os.path.join(output_dir, "results.csv"), index=False)
    
    plt.figure(figsize=(10, 6))
    for algo in algorithms:
        subset = df[(df["algorithm"] == algo) & (df["horizon"] == horizons[0]) & (df["lambda"] == lambdas[0])]
        mean_regret = subset.groupby("time_step")["cumulative_regret"].mean()
        plt.plot(mean_regret.index, mean_regret.values, label=algo)
    
    plt.xlabel("Time Step")
    plt.ylabel("Cumulative Regret")
    plt.title(f"Regret Curves (H={horizons[0]}, Lambda={lambdas[0]})")
    plt.legend()
    plt.grid(True)
    plt.savefig(os.path.join(output_dir, "regret_plot.png"))
    plt.close()
    
    print(f"Simulation complete. Results saved to {output_dir}")

if __name__ == "__main__":
    main()

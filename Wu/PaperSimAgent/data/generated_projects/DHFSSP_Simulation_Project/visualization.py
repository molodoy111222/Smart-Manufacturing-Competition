import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import os

def plot_metric_over_time(df, save_path):
    """Plot cumulative metrics over simulation runs (if step data exists) or bar chart."""
    plt.figure(figsize=(10, 6))
    # Since we aggregate per run, we plot bar comparison for now
    # If 'step' data existed, we would plot lines.
    # Here we simulate 'over time' by plotting makespan vs jobs
    
    algorithms = df['algorithm'].unique()
    metrics = ['total_tardiness', 'total_energy']
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    for i, metric in enumerate(metrics):
        ax = axes[i]
        for algo in algorithms:
            subset = df[df['algorithm'] == algo]
            ax.bar(algo, subset[metric].mean(), yerr=subset[metric].std(), capsize=5, label=algo, alpha=0.7)
        ax.set_ylabel(metric.replace('_', ' ').title())
        ax.set_title(f"Average {metric.replace('_', ' ').title()} by Algorithm")
        ax.grid(axis='y', alpha=0.3)
        
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Saved: {save_path}")

def plot_parameter_sensitivity(df, save_path):
    """Plot effect of lambda weight on objective."""
    if 'lambda_weight' not in df.columns:
        return
        
    plt.figure(figsize=(10, 6))
    algorithms = df['algorithm'].unique()
    
    for algo in algorithms:
        subset = df[df['algorithm'] == algo]
        # Group by lambda
        grouped = subset.groupby('lambda_weight')['weighted_objective'].mean()
        plt.plot(grouped.index, grouped.values, marker='o', label=algo, linewidth=2)
        
    plt.xlabel("Lambda Weight (Time vs Energy)")
    plt.ylabel("Weighted Objective Value")
    plt.title("Parameter Sensitivity: Lambda Weight")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.savefig(save_path)
    plt.close()
    print(f"Saved: {save_path}")

def plot_metric_distribution(df, save_path):
    """Boxplot of results across repetitions."""
    if df['run_id'].nunique() < 2:
        print("Skipping distribution plot: Not enough repetitions.")
        return
        
    plt.figure(figsize=(10, 6))
    df.boxplot(column='weighted_objective', by='algorithm', grid=False)
    plt.title("Distribution of Weighted Objective Across Runs")
    plt.suptitle("")
    plt.xlabel("Algorithm")
    plt.ylabel("Weighted Objective")
    plt.grid(axis='y', alpha=0.3)
    plt.savefig(save_path)
    plt.close()
    print(f"Saved: {save_path}")

def generate_all_plots(df, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    fig_dir = os.path.join(output_dir, "figures")
    os.makedirs(fig_dir, exist_ok=True)
    
    # Calculate weighted objective if not present
    if 'weighted_objective' not in df.columns:
        # Default lambda 0.5 for visualization if missing
        df['weighted_objective'] = 0.5 * df['total_tardiness'] + 0.5 * df['total_energy']
        
    plot_metric_over_time(df, os.path.join(fig_dir, "metric_over_time.png"))
    plot_parameter_sensitivity(df, os.path.join(fig_dir, "parameter_sensitivity.png"))
    plot_metric_distribution(df, os.path.join(fig_dir, "metric_distribution.png"))

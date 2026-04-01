import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

def setup_plot_style():
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.linewidth'] = 1.2

def plot_metric_over_time(df, output_path):
    """Plot tracking error over time for different algorithms"""
    setup_plot_style()
    plt.figure(figsize=(10, 6))
    
    algorithms = df['algorithm'].unique()
    colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))
    
    for i, algo in enumerate(algorithms):
        subset = df[df['algorithm'] == algo]
        # Mean over repetitions
        mean_sub = subset.groupby('time_step')['tracking_error'].mean()
        std_sub = subset.groupby('time_step')['tracking_error'].std()
        
        plt.plot(mean_sub.index * 0.1, mean_sub.values, label=algo, color=colors[i], linewidth=2)
        # plt.fill_between(mean_sub.index * 0.1, mean_sub.values - std_sub, mean_sub.values + std_sub, alpha=0.2, color=colors[i])
        
    plt.xlabel('Time (s)')
    plt.ylabel('Formation Tracking Error')
    plt.title('Formation Tracking Error Convergence')
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")

def plot_final_metric_bar(df_summary, output_path):
    """Bar chart of steady state error"""
    setup_plot_style()
    plt.figure(figsize=(10, 6))
    
    # Group by algorithm
    grouped = df_summary.groupby('algorithm')['steady_state_error'].mean()
    stds = df_summary.groupby('algorithm')['steady_state_error'].std()
    
    algorithms = grouped.index
    values = grouped.values
    
    bars = plt.bar(algorithms, values, yerr=stds, capsize=5, color=['#2ecc71', '#e74c3c', '#3498db'], alpha=0.8)
    
    plt.xlabel('Algorithm')
    plt.ylabel('Steady-State Error (m)')
    plt.title('Final Performance Comparison')
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")

def plot_metric_distribution(df_summary, output_path):
    """Boxplot for convergence time distribution (if repetitions > 1)"""
    if df_summary['repetition'].max() <= 1:
        print("Skipping distribution plot (only 1 repetition)")
        return
        
    setup_plot_style()
    plt.figure(figsize=(10, 6))
    
    data = [df_summary[df_summary['algorithm'] == algo]['convergence_time'].values for algo in df_summary['algorithm'].unique()]
    labels = df_summary['algorithm'].unique()
    
    plt.boxplot(data, labels=labels, patch_artist=True)
    plt.xlabel('Algorithm')
    plt.ylabel('Convergence Time (s)')
    plt.title('Convergence Time Distribution')
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")

def plot_control_inputs(df, output_path):
    """Plot control effort over time"""
    setup_plot_style()
    plt.figure(figsize=(10, 6))
    
    algorithms = df['algorithm'].unique()
    colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))
    
    for i, algo in enumerate(algorithms):
        subset = df[df['algorithm'] == algo]
        mean_sub = subset.groupby('time_step')['control_effort'].mean()
        plt.plot(mean_sub.index * 0.1, mean_sub.values, label=algo, color=colors[i], linewidth=2, linestyle='--')
        
    plt.xlabel('Time (s)')
    plt.ylabel('Average Control Effort')
    plt.title('Control Input Quality')
    plt.legend(loc='upper right')
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Saved: {output_path}")

def generate_all_plots(df_detail, df_summary, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    plot_metric_over_time(df_detail, os.path.join(output_dir, 'tracking_error_over_time.png'))
    plot_final_metric_bar(df_summary, os.path.join(output_dir, 'final_performance_comparison.png'))
    plot_metric_distribution(df_summary, os.path.join(output_dir, 'convergence_time_distribution.png'))
    plot_control_inputs(df_detail, os.path.join(output_dir, 'control_inputs.png'))

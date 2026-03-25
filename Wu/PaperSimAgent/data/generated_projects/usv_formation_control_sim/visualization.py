import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def plot_metric_over_time(df, save_path, title="Formation Error Over Time"):
    """
    Plot time-series metrics (e.g., Formation Error) for each USV.
    """
    if df.empty or 'Time' not in df.columns:
        print(f"[Vis] Skipping {title}: No time data available.")
        return

    plt.figure(figsize=(10, 6))
    usv_ids = df['USV_ID'].unique()
    
    for uid in sorted(usv_ids):
        sub = df[df['USV_ID'] == uid]
        plt.plot(sub['Time'], sub['Position_Error'], label=f'USV-{int(uid)}', linewidth=2)
    
    plt.xlabel('Time Horizon (t) [s]')
    plt.ylabel('Formation Error ||e_i||')
    plt.title(title)
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"[Vis] Saved: {save_path}")

def plot_control_input(df, save_path, tau_max, title="Control Input Analysis"):
    """
    Plot control inputs and indicate saturation limits.
    """
    if df.empty or 'Control_Input' not in df.columns:
        print(f"[Vis] Skipping {title}: No control data available.")
        return

    plt.figure(figsize=(10, 6))
    usv_ids = df['USV_ID'].unique()
    
    for uid in sorted(usv_ids):
        sub = df[df['USV_ID'] == uid]
        plt.plot(sub['Time'], sub['Control_Input'], label=f'USV-{int(uid)} Tau', linewidth=2)
    
    # Saturation lines
    plt.axhline(y=tau_max, color='r', linestyle='--', label='Saturation Limit (+)')
    plt.axhline(y=-tau_max, color='r', linestyle='--', label='Saturation Limit (-)')
    
    plt.xlabel('Time Horizon (t) [s]')
    plt.ylabel('Control Input \u03C4')
    plt.title(title)
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"[Vis] Saved: {save_path}")

def plot_metric_distribution(summary_df, save_path, title="Final Error Distribution (Monte Carlo)"):
    """
    Plot boxplot of final metrics across repetitions.
    Requires multiple repetitions in data.
    """
    if summary_df.empty or 'Run_ID' not in summary_df.columns:
        print(f"[Vis] Skipping {title}: No repetition data available.")
        return
    
    runs = summary_df['Run_ID'].unique()
    if len(runs) < 2:
        print(f"[Vis] Skipping {title}: Need >1 repetition for distribution.")
        return

    plt.figure(figsize=(8, 6))
    data_to_plot = [summary_df[summary_df['Run_ID'] == r]['Final_Error'].values for r in sorted(runs)]
    
    bp = plt.boxplot(data_to_plot, labels=[f'Run {int(r)}' for r in sorted(runs)], patch_artist=True)
    
    # Color boxes
    colors = plt.cm.Set3(np.linspace(0, 1, len(runs)))
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    
    plt.ylabel('Final Formation Error')
    plt.xlabel('Experiment Run')
    plt.title(title)
    plt.grid(True, alpha=0.3, axis='y')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"[Vis] Saved: {save_path}")

def plot_parameter_sensitivity(summary_df, save_path, title="Parameter Sensitivity"):
    """
    Plot relationship between a parameter (e.g., Gain) and Performance.
    Only works if config varies parameters across runs (not implemented in basic loop, placeholder).
    """
    # For this basic implementation, we skip unless specific sensitivity data is logged
    # We will instead plot Convergence Time vs USV Count if available
    if summary_df.empty:
        return
    
    # Fallback: Plot Avg Control Effort vs USV ID
    plt.figure(figsize=(8, 6))
    if 'USV_ID' in summary_df.columns and 'Avg_Control_Effort' in summary_df.columns:
        # Group by USV_ID
        grouped = summary_df.groupby('USV_ID')['Avg_Control_Effort'].mean()
        plt.bar(grouped.index, grouped.values, color='skyblue', edgecolor='black')
        plt.xlabel('USV ID')
        plt.ylabel('Avg Control Effort')
        plt.title("Control Effort per Agent")
        plt.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        plt.savefig(save_path)
        plt.close()
        print(f"[Vis] Saved: {save_path}")
    else:
        print(f"[Vis] Skipping {title}: Insufficient data columns.")

def generate_all_plots(config, df, summary_df, output_dir):
    ensure_dir(output_dir)
    
    tau_max = config['control']['tau_max']
    
    # 1. Time Series Error
    plot_metric_over_time(df, os.path.join(output_dir, "metric_over_time.png"))
    
    # 2. Control Input
    plot_control_input(df, os.path.join(output_dir, "control_input_analysis.png"), tau_max)
    
    # 3. Distribution (if repetitions > 1)
    plot_metric_distribution(summary_df, os.path.join(output_dir, "metric_distribution.png"))
    
    # 4. Sensitivity/Bar Chart
    plot_parameter_sensitivity(summary_df, os.path.join(output_dir, "control_effort_bar.png"))
    
    print("[Vis] All available plots generated.")

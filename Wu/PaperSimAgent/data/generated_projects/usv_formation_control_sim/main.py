import argparse
import yaml
import numpy as np
import pandas as pd
import os
import time
from visualization import generate_all_plots

class USVSystem:
    def __init__(self, config):
        self.N = config['system']['usv_count']
        self.dt = config['simulation']['dt']
        self.tau_max = config['control']['tau_max']
        self.k1 = config['control']['k1']
        self.k2 = config['control']['k2']
        self.alpha = config['control']['alpha']
        self.beta = config['control']['beta']
        
        # State: [x, y, vx, vy] for each USV (Simplified 2nd order)
        self.pos = np.zeros((self.N, 2))
        self.vel = np.zeros((self.N, 2))
        
        # Desired Formation (Circle or Line)
        self.target_rel = self._generate_formation(config['system']['formation_type'])
        
        # Disturbance state
        self.disturbance = np.zeros((self.N, 2))
        self.estimated_disturbance = np.zeros((self.N, 2))
        
        # Communication Topology (Adjacency Matrix)
        self.adj = np.eye(self.N) # Start with self-loop only
        
    def _generate_formation(self, f_type):
        """Generate desired relative positions."""
        targets = np.zeros((self.N, 2))
        if f_type == "circle":
            angles = np.linspace(0, 2*np.pi, self.N, endpoint=False)
            radius = 5.0
            targets[:, 0] = radius * np.cos(angles)
            targets[:, 1] = radius * np.sin(angles)
        else: # line
            targets[:, 0] = np.linspace(-5, 5, self.N)
            targets[:, 1] = 0.0
        # Center around 0
        targets -= targets.mean(axis=0)
        return targets

    def reset(self, noise_scale):
        """Reset system state with initial noise."""
        self.pos = self.target_rel + np.random.normal(0, noise_scale, (self.N, 2))
        self.vel = np.zeros((self.N, 2))
        self.estimated_disturbance = np.zeros((self.N, 2))
        
    def get_disturbance(self, t):
        """Simulate wind/wave/current disturbance."""
        # Time-varying sinusoidal + noise
        d = 0.5 * np.sin(0.5 * t) + 0.1 * np.random.randn(self.N, 2)
        return d

    def update_topology(self, t, switch_interval):
        """Switch communication topology based on time."""
        # Simple switching: Ring -> All-to-All -> Ring
        phase = int(t // switch_interval) % 2
        if phase == 0:
            # Ring topology
            adj = np.zeros((self.N, self.N))
            for i in range(self.N):
                adj[i, i] = 1
                adj[i, (i+1)%self.N] = 1
                adj[i, (i-1)%self.N] = 1
            self.adj = adj
        else:
            # All-to-all (connected)
            self.adj = np.ones((self.N, self.N))

    def compute_control(self, t):
        """Distributed Fixed-time Sliding Mode Control."""
        controls = np.zeros((self.N, 2))
        
        # Update Disturbance Estimate (Simplified ESO logic)
        # In real ESO, this involves observer dynamics. Here we approximate.
        self.estimated_disturbance = 0.9 * self.estimated_disturbance + 0.1 * self.get_disturbance(t)
        
        for i in range(self.N):
            # Neighborhood error
            neighbors = np.where(self.adj[i, :] > 0)[0]
            pos_error = np.zeros(2)
            vel_error = np.zeros(2)
            
            for j in neighbors:
                # Relative position error based on desired formation
                des_rel = self.target_rel[i] - self.target_rel[j]
                act_rel = self.pos[i] - self.pos[j]
                pos_error += (act_rel - des_rel)
                vel_error += (self.vel[i] - self.vel[j])
            
            if len(neighbors) > 0:
                pos_error /= len(neighbors)
                vel_error /= len(neighbors)
            
            # Sliding Surface s = vel_error + k1 * sig(pos_error)^alpha + k2 * sig(pos_error)^beta
            # Simplified control law: u = -k1 * sig(e)^alpha - k2 * sig(e)^beta - hat_d
            def sig(x, p):
                return np.sign(x) * np.abs(x)**p
            
            u = -self.k1 * sig(pos_error, self.alpha) - self.k2 * sig(pos_error, self.beta) - self.estimated_disturbance[i] - 0.5 * self.vel[i]
            
            # Saturation
            u = np.clip(u, -self.tau_max, self.tau_max)
            controls[i, :] = u
            
        return controls

    def step(self, controls, t):
        """Update dynamics."""
        self.disturbance = self.get_disturbance(t)
        # Simplified dynamics: acc = u + d
        acc = controls + self.disturbance
        self.vel += acc * self.dt
        self.pos += self.vel * self.dt

    def get_metrics(self):
        """Calculate formation error."""
        errors = []
        for i in range(self.N):
            # Error relative to centroid + desired offset
            # Simplified: Error relative to target position assuming centroid is stable
            err = np.linalg.norm(self.pos[i] - self.target_rel[i])
            errors.append(err)
        return np.mean(errors)

def run_simulation(config, run_id):
    print(f"\n--- Starting Run {run_id} ---")
    sys = USVSystem(config)
    
    T = config['simulation']['horizon']
    dt = config['simulation']['dt']
    steps = int(T / dt)
    noise = config['system']['initial_noise']
    switch_interval = config['communication']['topology_switch_interval']
    
    sys.reset(noise)
    
    records = []
    start_time = time.time()
    
    for k in range(steps):
        t = k * dt
        
        # Progress Print (every 10% or 1s)
        if config['output']['verbose'] and k % int(1.0/dt) == 0:
            print(f"[Run {run_id}] Time: {t:.1f}s / {T:.1f}s")
        
        # Update Topology
        sys.update_topology(t, switch_interval)
        
        # Control
        u = sys.compute_control(t)
        
        # Dynamics
        sys.step(u, t)
        
        # Metrics
        err = sys.get_metrics()
        u_mag = np.mean(np.linalg.norm(u, axis=1))
        d_est_err = np.mean(np.linalg.norm(sys.disturbance - sys.estimated_disturbance, axis=1))
        
        # Record Data (Store for each USV for detailed plots)
        for i in range(sys.N):
            records.append({
                'Run_ID': run_id,
                'Time': t,
                'USV_ID': i,
                'Position_Error': np.linalg.norm(sys.pos[i] - sys.target_rel[i]),
                'Control_Input': np.linalg.norm(u[i]),
                'Disturbance_Est_Error': np.linalg.norm(sys.disturbance[i] - sys.estimated_disturbance[i])
            })
            
    exec_time = time.time() - start_time
    print(f"[Run {run_id}] Completed in {exec_time:.2f}s")
    
    # Summary Metrics
    df = pd.DataFrame(records)
    final_error = df.groupby('USV_ID')['Position_Error'].last().mean()
    avg_control = df.groupby('USV_ID')['Control_Input'].mean().mean()
    
    summary = {
        'Run_ID': run_id,
        'Final_Error': final_error,
        'Avg_Control_Effort': avg_control,
        'Exec_Time': exec_time,
        'USV_ID': -1 # Aggregate
    }
    
    return df, summary

def main():
    parser = argparse.ArgumentParser(description="USV Formation Control Simulation")
    parser.add_argument('--config', type=str, default='config_quick.yaml', help='Path to config YAML')
    args = parser.parse_args()
    
    print(f"[Main] Loading configuration: {args.config}")
    
    if not os.path.exists(args.config):
        print(f"[Error] Config file {args.config} not found.")
        return
        
    with open(args.config, 'r') as f:
        config = yaml.safe_load(f)
        
    output_dir = config['output']['save_dir']
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    all_data = []
    all_summaries = []
    
    reps = config['simulation']['repetitions']
    
    for r in range(reps):
        df, summ = run_simulation(config, r)
        all_data.append(df)
        all_summaries.append(summ)
        
    # Combine Data
    full_df = pd.concat(all_data, ignore_index=True)
    summary_df = pd.DataFrame(all_summaries)
    
    # Save CSVs
    csv_path = os.path.join(output_dir, "simulation_results.csv")
    full_df.to_csv(csv_path, index=False)
    print(f"[Main] Saved raw data to {csv_path}")
    
    sum_path = os.path.join(output_dir, "summary_results.csv")
    summary_df.to_csv(sum_path, index=False)
    print(f"[Main] Saved summary data to {sum_path}")
    
    # Generate Plots
    print("[Main] Generating visualizations...")
    generate_all_plots(config, full_df, summary_df, output_dir)
    
    print("\n[Main] Simulation Project Completed Successfully.")
    print(f"[Main] Check '{output_dir}' for results.")

if __name__ == "__main__":
    main()

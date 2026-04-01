import numpy as np

class USVDynamics:
    """Simple 3-DOF USV Kinematic Model with Disturbance"""
    def __init__(self, id, saturation_limit=2.0):
        self.id = id
        self.state = np.zeros(3)  # x, y, psi
        self.sat_limit = saturation_limit
        self.disturbance = np.zeros(3)
        
    def reset(self, x0=0, y0=0, psi0=0):
        self.state = np.array([x0, y0, psi0])
        
    def apply_disturbance(self, t, amp=0.5, noise_std=0.05):
        # Bounded composite waveform
        self.disturbance = np.array([
            amp * np.sin(0.5 * t) + np.random.normal(0, noise_std),
            amp * np.cos(0.3 * t) + np.random.normal(0, noise_std),
            0.2 * np.sin(0.2 * t) + np.random.normal(0, noise_std)
        ])
        
    def step(self, u, r, dt):
        # Control inputs with saturation
        u_sat = np.clip(u, -self.sat_limit, self.sat_limit)
        r_sat = np.clip(r, -self.sat_limit, self.sat_limit)
        
        # Kinematics + Disturbance
        dx = (u_sat * np.cos(self.state[2]) + self.disturbance[0]) * dt
        dy = (u_sat * np.sin(self.state[2]) + self.disturbance[1]) * dt
        dpsi = (r_sat + self.disturbance[2]) * dt
        
        self.state[0] += dx
        self.state[1] += dy
        self.state[2] += dpsi
        
        return u_sat, r_sat

class FixedTimeController:
    """Approximate Fixed-time Distributed Formation Controller"""
    def __init__(self, usv_count, use_dob=True, use_anti_sat=True, k1=1.0, k2=0.5, alpha=0.6):
        self.N = usv_count
        self.use_dob = use_dob
        self.use_anti_sat = use_anti_sat
        self.k1 = k1
        self.k2 = k2
        self.alpha = alpha
        
        # Disturbance Observer State
        self.d_hat = np.zeros((usv_count, 3))
        self.z = np.zeros((usv_count, 3))
        
        # Anti-saturation Auxiliary State
        self.xi = np.zeros((usv_count, 2)) # auxiliary for u, r
        
    def get_adjacency(self, t, switch_interval=10):
        # Simple switching topology
        if (int(t) // switch_interval) % 2 == 0:
            # Ring
            adj = np.zeros((self.N, self.N))
            for i in range(self.N):
                adj[i, (i+1)%self.N] = 1
        else:
            # Star (0 is leader)
            adj = np.zeros((self.N, self.N))
            for i in range(1, self.N):
                adj[i, 0] = 1
                adj[0, i] = 1
        return adj

    def compute_control(self, usvs, targets, t, dt):
        controls = []
        adj = self.get_adjacency(t)
        
        for i in range(self.N):
            usv = usvs[i]
            target = targets[i]
            
            # Position Error
            err_pos = usv.state[:2] - target
            err_psi = usv.state[2] - 0 # Assume heading 0 for formation
            
            # Consensus term (neighbors)
            consensus_pos = np.zeros(2)
            for j in range(self.N):
                if adj[i, j] > 0:
                    consensus_pos += (usv.state[:2] - usvs[j].state[:2])
                    
            # Fixed-time term (sign * |x|^alpha)
            def fixed_time_term(x):
                return np.sign(x) * np.abs(x)**self.alpha
            
            # Disturbance Observation (Simple Linear Observer approx)
            d_est = np.zeros(3)
            if self.use_dob:
                # Update observer logic (simplified)
                self.z[i] += (-self.k2 * self.z[i] - self.k2 * (self.k2 * usv.state + np.array([0,0,0]))) * dt
                d_est = self.z[i] + self.k2 * usv.state
                # Clamp estimate
                d_est = np.clip(d_est, -2, 2)
            
            # Anti-saturation auxiliary dynamics
            aux_comp = np.zeros(2)
            if self.use_anti_sat:
                self.xi[i] += (-self.k1 * self.xi[i]) * dt
                aux_comp = self.xi[i]
            
            # Control Law
            u_cmd = -self.k1 * fixed_time_term(err_pos[0]) - self.k1 * fixed_time_term(consensus_pos[0]) - d_est[0] + aux_comp[0]
            r_cmd = -self.k1 * fixed_time_term(err_psi) - d_est[2] + aux_comp[1]
            
            controls.append((u_cmd, r_cmd))
            
        return controls

def run_simulation(config):
    """Main simulation loop"""
    np.random.seed(config['simulation']['seed'])
    
    N = config['simulation']['usv_count']
    T = config['simulation']['horizon']
    dt = config['simulation']['dt']
    reps = config['simulation']['repetitions']
    
    results_detail = []
    results_summary = []
    
    algos = config['algorithms']
    env_cfg = config['environment']
    
    print(f"Starting Simulation: {config['experiment']['name']}")
    print(f"USVs: {N}, Horizon: {T}, Repetitions: {reps}")
    
    for r in range(reps):
        print(f"--- Repetition {r+1}/{reps} ---")
        for algo in algos:
            algo_name = algo['name']
            print(f"  Running {algo_name}...")
            
            controller = FixedTimeController(
                N, 
                use_dob=algo['use_dob'], 
                use_anti_sat=algo['use_anti_sat']
            )
            
            usvs = [USVDynamics(i, env_cfg['saturation_limit']) for i in range(N)]
            # Initial positions (Line formation)
            targets = np.array([[i*2.0, 0.0] for i in range(N)])
            for i, usv in enumerate(usvs):
                usv.reset(targets[i][0] + np.random.normal(0, 0.5), targets[i][1] + np.random.normal(0, 0.5), 0)
                
            step_data = []
            convergence_time = T * dt
            steady_error = 0.0
            
            for t_step in range(T):
                t = t_step * dt
                
                # Update disturbances
                for usv in usvs:
                    usv.apply_disturbance(t, env_cfg['disturbance_amp'], env_cfg['noise_std'])
                
                # Compute Controls
                controls = controller.compute_control(usvs, targets, t, dt)
                
                # Step Dynamics
                total_err = 0.0
                total_control = 0.0
                for i, usv in enumerate(usvs):
                    u, r = controls[i]
                    u_sat, r_sat = usv.step(u, r, dt)
                    
                    err = np.linalg.norm(usv.state[:2] - targets[i])
                    total_err += err
                    total_control += np.abs(u_sat) + np.abs(r_sat)
                    
                avg_err = total_err / N
                step_data.append({
                    'repetition': r + 1,
                    'algorithm': algo_name,
                    'time_step': t_step,
                    'time': t,
                    'tracking_error': avg_err,
                    'control_effort': total_control / N
                })
                
                # Check convergence (threshold 0.5)
                if avg_err < 0.5 and convergence_time == T * dt:
                    convergence_time = t
                    
            # Final metrics
            steady_error = step_data[-1]['tracking_error']
            results_detail.extend(step_data)
            results_summary.append({
                'repetition': r + 1,
                'algorithm': algo_name,
                'convergence_time': convergence_time,
                'steady_state_error': steady_error,
                'avg_control_effort': np.mean([d['control_effort'] for d in step_data])
            })
            print(f"    Done. Steady Error: {steady_error:.4f}, Conv Time: {convergence_time:.2f}")
            
    return results_detail, results_summary

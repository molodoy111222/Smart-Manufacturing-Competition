import numpy as np
import random

class Job:
    def __init__(self, job_id, arrival_time, due_date, eligible_machines):
        self.job_id = job_id
        self.arrival_time = arrival_time
        self.due_date = due_date
        self.eligible_machines = eligible_machines  # List of (machine_id, speed_level, proc_time, energy_rate)
        self.start_time = None
        self.end_time = None
        self.assigned_machine = None
        self.tardiness = 0
        self.energy = 0

class Machine:
    def __init__(self, m_id, speed_levels):
        self.m_id = m_id
        self.speed_levels = speed_levels  # List of (speed, energy_rate)
        self.available_time = 0
        self.total_energy = 0

class DHFSSP_Environment:
    def __init__(self, num_jobs, num_machines, horizon, arrival_rate_base, seed=42):
        np.random.seed(seed)
        random.seed(seed)
        self.num_jobs = num_jobs
        self.num_machines = num_machines
        self.horizon = horizon
        self.arrival_rate_base = arrival_rate_base
        
        self.jobs = []
        self.machines = []
        self.current_time = 0
        self.job_counter = 0
        
        # Initialize Machines
        for m in range(num_machines):
            # 2 speed levels per machine for simplicity
            levels = [(1.0, 1.0), (1.5, 1.8)]  # (speed_factor, energy_factor)
            self.machines.append(Machine(m, levels))
            
        # Generate Jobs (Non-stationary arrival)
        self._generate_jobs()
        
    def _generate_jobs(self):
        t = 0
        while self.job_counter < self.num_jobs and t < self.horizon:
            # Non-stationary rate: increases over time
            rate = self.arrival_rate_base * (1 + 0.5 * (t / self.horizon))
            interval = np.random.exponential(1.0 / max(rate, 0.1))
            t += interval
            
            if t > self.horizon:
                break
                
            due_date = t + np.random.uniform(20, 50)
            # Random eligibility: each job can go to 1-3 machines
            num_eligible = np.random.randint(1, min(3, self.num_machines) + 1)
            eligible_ids = np.random.choice(self.num_machines, num_eligible, replace=False)
            
            eligible_ops = []
            for m_id in eligible_ids:
                # Randomly pick a speed level
                lvl_idx = np.random.randint(0, len(self.machines[m_id].speed_levels))
                spd, eng = self.machines[m_id].speed_levels[lvl_idx]
                proc_time = np.random.uniform(5, 15) / spd
                eng_rate = eng * np.random.uniform(5, 10)
                eligible_ops.append((m_id, lvl_idx, proc_time, eng_rate))
                
            job = Job(self.job_counter, t, due_date, eligible_ops)
            self.jobs.append(job)
            self.job_counter += 1
            
    def reset(self):
        self.current_time = 0
        for m in self.machines:
            m.available_time = 0
            m.total_energy = 0
        for j in self.jobs:
            j.start_time = None
            j.end_time = None
            j.assigned_machine = None
            j.tardiness = 0
            j.energy = 0
            
    def schedule_greedy(self):
        """Greedy SPT + Min Energy Heuristic"""
        self.reset()
        pending_jobs = list(self.jobs)
        completed_jobs = []
        
        while pending_jobs:
            # Find earliest available machine
            best_machine = None
            best_finish = float('inf')
            best_job = None
            best_op = None
            
            # Simple dispatching: check head of queue vs machine availability
            # Sort pending by arrival
            pending_jobs.sort(key=lambda x: x.arrival_time)
            
            # Pick earliest arrived job that is ready
            current_ready_jobs = [j for j in pending_jobs if j.arrival_time <= self.current_time]
            if not current_ready_jobs:
                # Advance time to next arrival
                next_arrival = min(j.arrival_time for j in pending_jobs)
                self.current_time = next_arrival
                continue
                
            # For each ready job, find best machine
            candidate = None
            for job in current_ready_jobs:
                for op in job.eligible_machines:
                    m_id, lvl, proc, eng_rate = op
                    m = self.machines[m_id]
                    finish = max(m.available_time, job.arrival_time) + proc
                    if finish < best_finish:
                        best_finish = finish
                        best_machine = m
                        best_job = job
                        best_op = op
                        
            if best_job:
                m_id, lvl, proc, eng_rate = best_op
                start = max(self.machines[m_id].available_time, best_job.arrival_time)
                end = start + proc
                
                best_job.start_time = start
                best_job.end_time = end
                best_job.assigned_machine = m_id
                best_job.tardiness = max(0, end - best_job.due_date)
                best_job.energy = proc * eng_rate
                
                self.machines[m_id].available_time = end
                self.machines[m_id].total_energy += best_job.energy
                
                pending_jobs.remove(best_job)
                completed_jobs.append(best_job)
                self.current_time = end
            else:
                break
                
        return self._calculate_metrics()
        
    def schedule_meta_lite(self, lambda_weight=0.5):
        """Simplified Meta-Heuristic: Weighted Score + Random Perturbation"""
        self.reset()
        pending_jobs = list(self.jobs)
        completed_jobs = []
        
        while pending_jobs:
            current_ready_jobs = [j for j in pending_jobs if j.arrival_time <= self.current_time]
            if not current_ready_jobs:
                next_arrival = min(j.arrival_time for j in pending_jobs)
                self.current_time = next_arrival
                continue
                
            best_score = float('inf')
            best_selection = None
            
            for job in current_ready_jobs:
                for op in job.eligible_machines:
                    m_id, lvl, proc, eng_rate = op
                    m = self.machines[m_id]
                    start = max(m.available_time, job.arrival_time)
                    end = start + proc
                    tard = max(0, end - job.due_date)
                    energy = proc * eng_rate
                    
                    # Weighted Objective
                    score = lambda_weight * (tard / 10.0) + (1 - lambda_weight) * (energy / 100.0)
                    # Add random noise for exploration
                    score += np.random.uniform(0, 0.5)
                    
                    if score < best_score:
                        best_score = score
                        best_selection = (job, op)
                        
            if best_selection:
                job, op = best_selection
                m_id, lvl, proc, eng_rate = op
                start = max(self.machines[m_id].available_time, job.arrival_time)
                end = start + proc
                
                job.start_time = start
                job.end_time = end
                job.assigned_machine = m_id
                job.tardiness = max(0, end - job.due_date)
                job.energy = proc * eng_rate
                
                self.machines[m_id].available_time = end
                self.machines[m_id].total_energy += job.energy
                
                pending_jobs.remove(job)
                completed_jobs.append(job)
                self.current_time = end
            else:
                break
                
        return self._calculate_metrics()
        
    def _calculate_metrics(self):
        total_tardiness = sum(j.tardiness for j in self.jobs if j.end_time is not None)
        total_energy = sum(j.energy for j in self.jobs if j.end_time is not None)
        makespan = max([j.end_time for j in self.jobs if j.end_time is not None], default=0)
        return {
            "total_tardiness": total_tardiness,
            "total_energy": total_energy,
            "makespan": makespan,
            "completed_jobs": len([j for j in self.jobs if j.end_time is not None])
        }

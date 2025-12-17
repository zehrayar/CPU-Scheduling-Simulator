from simulator import simulate_fcfs, simulate_sjf, simulate_priority, simulate_rr, calculate_average_metrics
from process_data import load_processes
import sys

def get_metrics(name, func, filename, **kwargs):
    processes = load_processes(filename)
    func(processes, **kwargs) # This modifies processes
    avg_turnaround, avg_waiting = calculate_average_metrics(processes)
    return avg_turnaround, avg_waiting

with open('final_metrics.txt', 'w') as f:
    files = 'processes.txt'
    
    at, aw = get_metrics("FCFS", simulate_fcfs, files)
    f.write(f"FCFS: T={at}, W={aw}\n")
    
    at, aw = get_metrics("SJF", simulate_sjf, files)
    f.write(f"SJF: T={at}, W={aw}\n")
    
    at, aw = get_metrics("Priority", simulate_priority, files)
    f.write(f"Priority: T={at}, W={aw}\n")
    
    at, aw = get_metrics("RR", simulate_rr, files, time_quantum=3)
    f.write(f"RR: T={at}, W={aw}\n")

    # Starvation check
    sp = load_processes('starvation.txt')
    simulate_priority(sp)
    # Check if P_Low (pid='P_Low') ran last or very late.
    # Sort by finish time
    sp.sort(key=lambda x: x.finish_time)
    f.write("Starvation Order: " + ", ".join([p.id for p in sp]) + "\n")

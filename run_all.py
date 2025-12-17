from simulator import simulate_fcfs, simulate_sjf, simulate_priority, simulate_rr
from process_data import load_processes
import copy

def run_simulation(name, func, filename, **kwargs):
    print(f"\n--- {name} ---")
    processes = load_processes(filename)
    # Simulator modifies processes in place, so new load is fresh
    print(func(processes, **kwargs))

print("Running simulations for processes.txt...")
files = 'processes.txt'
run_simulation("FCFS", simulate_fcfs, files)
run_simulation("SJF (Non-Preemptive)", simulate_sjf, files)
run_simulation("Priority (Non-Preemptive)", simulate_priority, files)
run_simulation("Round Robin (Time Quantum=3)", simulate_rr, files, time_quantum=3)

print("\n\nRunning starvation test...")
# We will create starvation.txt before running this
run_simulation("Priority Starvation Test", simulate_priority, 'starvation.txt')

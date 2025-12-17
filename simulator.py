from collections import deque
from process_data import load_processes

def calculate_average_metrics(processes):
    total_turnaround = sum(p.turnaround_time for p in processes)
    total_waiting = sum(p.waiting_time for p in processes)
    n = len(processes)
    avg_turnaround = total_turnaround / n if n > 0 else 0
    avg_waiting = total_waiting / n if n > 0 else 0
    return avg_turnaround, avg_waiting

def calculate_cpu_utilization(processes, total_simulation_time):
    total_burst = sum(p.burst_time for p in processes)
    utilization = (total_burst / total_simulation_time * 100) if total_simulation_time > 0 else 0
    return utilization

def format_results(processes, gantt_chart, total_time):
    output = []
    output.append("Gantt Chart:")
    
    # Improved Gantt Chart Formatting
    border_line = "+"
    pid_line = "|"
    time_line = "0"
    
    for pid, end_time in gantt_chart:
        len_time = len(str(end_time))
        len_pid = len(str(pid))
        
        # Determine strict segment width (min 6 chars or content length)
        # Ensure enough space for the time stamp to align at the right end
        width = max(len_pid + 2, len_time + 2, 6)
        
        # Create PID block: centered text
        pad_l = (width - len_pid) // 2
        pad_r = width - len_pid - pad_l
        segment_str = " " * pad_l + str(pid) + " " * pad_r + "|"
        
        # Build lines
        border_line += ("-" * width) + "+"
        pid_line += segment_str
        
        # Time alignment: right-aligned under the closing pipe
        # Current time_line length ends at the previous pipe
        # We need to add spaces then the number such that total added length equals `width` + 1 (for the pipe pos)
        # Wait, the number sits strictly under the '+' sign.
        # previous: ...0
        # new:      .......X
        # The gap between numbers is `width`.
        # Time string `end_time` has length `len_time`.
        # Padding needed = width - len_time.
        
        pad_t = width - len_time
        time_line += (" " * pad_t) + str(end_time)
        
    output.append(border_line)
    output.append(pid_line)
    output.append(border_line)
    output.append(time_line)
    output.append("\n" + "-" * 50)
    
    # Sort processes by ID for table consistency
    processes.sort(key=lambda x: int(x.id[1:]) if x.id[1:].isdigit() else x.id) 
    
    header = f"{'PID':<6} {'Arrival':<8} {'Burst':<6} {'Priority':<9} {'Finish':<7} {'Turnaround':<11} {'Waiting':<8}"
    output.append(header)
    output.append("-" * len(header))
    
    for p in processes:
        line = f"{p.id:<6} {p.arrival_time:<8} {p.burst_time:<6} {p.priority:<9} {p.finish_time:<7} {p.turnaround_time:<11} {p.waiting_time:<8}"
        output.append(line)
    
    avg_turnaround, avg_waiting = calculate_average_metrics(processes)
    utilization = calculate_cpu_utilization(processes, total_time)
    
    output.append("-" * 30)
    output.append(f"Average Turnaround Time: {avg_turnaround:.2f}")
    output.append(f"Average Waiting Time: {avg_waiting:.2f}")
    output.append(f"CPU Utilization: {utilization:.2f}%")
    
    return "\n".join(output)

def simulate_fcfs(processes):
    processes.sort(key=lambda x: x.arrival_time)
    current_time = 0
    gantt_chart = []
    
    for p in processes:
        if current_time < p.arrival_time:
            # Idle time: optionally handle, but user didn't request explicit idle blocks.
            # Just jump time.
            current_time = p.arrival_time
        
        current_time += p.burst_time
        p.finish_time = current_time
        p.turnaround_time = p.finish_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        gantt_chart.append((p.id, current_time))
        
    return format_results(processes, gantt_chart, current_time)

def simulate_sjf(processes):
    # Non-preemptive SJF
    start_time = 0
    current_time = 0
    completed = 0
    n = len(processes)
    
    ready_queue = []
    gantt_chart = []
    is_completed = [False] * n
    
    while completed < n:
        candidates = []
        for i in range(n):
            if processes[i].arrival_time <= current_time and not is_completed[i]:
                candidates.append(processes[i])
        
        if not candidates:
            next_arrival = min([p.arrival_time for i, p in enumerate(processes) if not is_completed[i]])
            current_time = next_arrival
            continue
            
        candidates.sort(key=lambda x: x.arrival_time) 
        selected = min(candidates, key=lambda x: x.burst_time)
        
        current_time += selected.burst_time
        selected.finish_time = current_time
        selected.turnaround_time = selected.finish_time - selected.arrival_time
        selected.waiting_time = selected.turnaround_time - selected.burst_time
        
        gantt_chart.append((selected.id, current_time))
        is_completed[processes.index(selected)] = True
        completed += 1
        
    return format_results(processes, gantt_chart, current_time)

def simulate_priority(processes):
    # Non-preemptive Priority (Lower number = Higher Priority)
    current_time = 0
    completed = 0
    n = len(processes)
    gantt_chart = []
    is_completed = [False] * n
    
    while completed < n:
        candidates = []
        for i in range(n):
            if processes[i].arrival_time <= current_time and not is_completed[i]:
                candidates.append(processes[i])
        
        if not candidates:
            next_arrival = min([p.arrival_time for i, p in enumerate(processes) if not is_completed[i]])
            current_time = next_arrival
            continue
            
        candidates.sort(key=lambda x: x.arrival_time)
        selected = min(candidates, key=lambda x: x.priority)
        
        current_time += selected.burst_time
        selected.finish_time = current_time
        selected.turnaround_time = selected.finish_time - selected.arrival_time
        selected.waiting_time = selected.turnaround_time - selected.burst_time
        
        gantt_chart.append((selected.id, current_time))
        is_completed[processes.index(selected)] = True
        completed += 1
        
    return format_results(processes, gantt_chart, current_time)

def simulate_rr(processes, time_quantum):
    processes.sort(key=lambda x: x.arrival_time)
    
    for p in processes:
        p.remaining_time = p.burst_time
        
    current_time = 0
    queue = deque()
    
    gantt_chart = []
    
    next_process_idx = 0
    n = len(processes)
    
    # Fill initial
    while next_process_idx < n and processes[next_process_idx].arrival_time <= current_time:
        queue.append(processes[next_process_idx])
        next_process_idx += 1
        
    completed_count = 0
    
    while completed_count < n:
        if not queue:
            if next_process_idx < n:
                current_time = processes[next_process_idx].arrival_time
                while next_process_idx < n and processes[next_process_idx].arrival_time <= current_time:
                    queue.append(processes[next_process_idx])
                    next_process_idx += 1
            continue
            
        p = queue.popleft()
        
        exec_time = min(time_quantum, p.remaining_time)
        current_time += exec_time
        p.remaining_time -= exec_time
        
        gantt_chart.append((p.id, current_time))
        
        while next_process_idx < n and processes[next_process_idx].arrival_time <= current_time:
            queue.append(processes[next_process_idx])
            next_process_idx += 1
            
        if p.remaining_time > 0:
            queue.append(p)
        else:
            p.finish_time = current_time
            p.turnaround_time = p.finish_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            completed_count += 1
            
    return format_results(processes, gantt_chart, current_time)

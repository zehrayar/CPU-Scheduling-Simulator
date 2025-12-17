class Process:
    def __init__(self, pid, arrival_time, burst_time, priority):
        self.id = pid
        self.arrival_time = int(arrival_time)
        self.burst_time = int(burst_time)
        self.priority = int(priority)
        self.finish_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0

    def __repr__(self):
        return f"Process(id={self.id}, arrival={self.arrival_time}, burst={self.burst_time}, priority={self.priority})"

def load_processes(filename):
    processes = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = [p.strip() for p in line.split(',')]
                if len(parts) >= 4:
                    pid = parts[0]
                    arrival_time = parts[1]
                    burst_time = parts[2]
                    priority = parts[3]
                    processes.append(Process(pid, arrival_time, burst_time, priority))
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []
    return processes

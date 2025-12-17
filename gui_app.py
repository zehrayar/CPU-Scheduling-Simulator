import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
import random
from process_data import load_processes
import simulator

class SchedulerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Simulator")
        self.root.geometry("850x650")
        
        # New Theme Color
        self.bg_color = '#EC3B83'
        self.root.configure(bg=self.bg_color)
        
        # Fonts
        self.ui_font = ("Segoe Print", 10, "bold")
        self.header_font = ("Segoe Print", 12, "bold")
        self.console_font = ("Consolas", 10) # Must remain monospace for Gantt Chart
        
        # File Selection
        self.top_frame = tk.Frame(root, bg=self.bg_color)
        self.top_frame.pack(pady=15)
        
        self.btn_file = tk.Button(self.top_frame, text="📁 Select File", command=self.select_file, 
                                  font=self.ui_font, bg='white', fg=self.bg_color)
        self.btn_file.grid(row=0, column=0, padx=10)
        
        self.lbl_file = tk.Label(self.top_frame, text="No file selected", bg=self.bg_color, fg='white', font=self.ui_font)
        self.lbl_file.grid(row=0, column=1, padx=10)
        
        self.lbl_quantum = tk.Label(self.top_frame, text="Time Quantum (RR):", bg=self.bg_color, fg='white', font=self.ui_font)
        self.lbl_quantum.grid(row=0, column=2, padx=10)
        
        self.entry_quantum = tk.Entry(self.top_frame, width=5, font=self.ui_font)
        self.entry_quantum.insert(0, "2")
        self.entry_quantum.grid(row=0, column=3, padx=10)
        
        # Algorithms
        self.mid_frame = tk.Frame(root, bg=self.bg_color)
        self.mid_frame.pack(pady=15)
        
        self.btn_fcfs = tk.Button(self.mid_frame, text="FCFS", command=lambda: self.run_simulation("FCFS"), font=self.ui_font, bg='white', fg=self.bg_color)
        self.btn_fcfs.grid(row=0, column=0, padx=10)
        
        self.btn_sjf = tk.Button(self.mid_frame, text="SJF", command=lambda: self.run_simulation("SJF"), font=self.ui_font, bg='white', fg=self.bg_color)
        self.btn_sjf.grid(row=0, column=1, padx=10)
        
        self.btn_rr = tk.Button(self.mid_frame, text="Round Robin", command=lambda: self.run_simulation("RR"), font=self.ui_font, bg='white', fg=self.bg_color)
        self.btn_rr.grid(row=0, column=2, padx=10)
        
        self.btn_priority = tk.Button(self.mid_frame, text="Priority", command=lambda: self.run_simulation("Priority"), font=self.ui_font, bg='white', fg=self.bg_color)
        self.btn_priority.grid(row=0, column=3, padx=10)
        
        # Results
        # User requested "Segoe Print" here as well. Note: Gantt and tables may not align perfectly without monospace.
        self.txt_results = scrolledtext.ScrolledText(root, width=80, height=20, font=("Segoe Print", 10))
        self.txt_results.pack(pady=10)
        
        # Rabbit Fixed at Top-Right
        self.rabbit_label = tk.Label(root, text="🐰", bg=self.bg_color, font=("Segoe UI Emoji", 30))
        self.rabbit_label.place(relx=1.0, rely=0.0, x=-20, y=10, anchor="ne")
        
        self.file_path = None

    def select_file(self):
        filename = filedialog.askopenfilename(initialdir=".", title="Select Process File",
                                            filetypes=(("Text Files", "*.txt"), ("All Files", "*.*")))
        if filename:
            self.file_path = filename
            self.lbl_file.config(text=filename.split('/')[-1])

    def run_simulation(self, algorithm):
        if not self.file_path:
            messagebox.showwarning("Warning", "Please select a process file first.")
            return

        processes = load_processes(self.file_path)
        if not processes:
            messagebox.showerror("Error", "Could not load processes.")
            return

        result = ""
        try:
            if algorithm == "FCFS":
                result = simulator.simulate_fcfs(processes)
            elif algorithm == "SJF":
                result = simulator.simulate_sjf(processes)
            elif algorithm == "Priority":
                result = simulator.simulate_priority(processes)
            elif algorithm == "RR":
                try:
                    q = int(self.entry_quantum.get())
                    result = simulator.simulate_rr(processes, q)
                except ValueError:
                    messagebox.showerror("Error", "Invalid Time Quantum")
                    return
            
            self.txt_results.delete(1.0, tk.END)
            self.txt_results.insert(tk.END, f"=== {algorithm} Results ===\n\n")
            self.txt_results.insert(tk.END, result)
            
        except Exception as e:
            messagebox.showerror("Simulation Error", str(e))



if __name__ == "__main__":
    root = tk.Tk()
    app = SchedulerApp(root)
    root.mainloop()

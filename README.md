# CPU Scheduling & Banker's Algorithm

Simple Python console programs for:
- **CPU Scheduling** (`cpu_scheduling.py`): First Come First Serve (non-preemptive) and Round Robin (preemptive).
- **Banker's Algorithm** (`bankers_algorithm.py`): computes the Need matrix and checks if the system is in a safe state with a safe sequence.

## Requirements

- Python 3 (standard library only, no external packages required).

## Files

- `cpu_scheduling.py` — CPU scheduling simulator (FCFS and Round Robin)
- `bankers_algorithm.py` — Banker's Algorithm safety checker
- `samples/cpu_scheduling_input.txt` — sample console input for `cpu_scheduling.py`
- `samples/cpu_scheduling_output.txt` — sample execution output for `cpu_scheduling.py`
- `samples/bankers_output.txt` — sample execution output for `bankers_algorithm.py`

## How to Run

### 1. CPU Scheduling

```bash
python cpu_scheduling.py
```

Enter the number of processes, each process's arrival time and burst time, and the time quantum for Round Robin when prompted.

You can also pipe the sample input file (PowerShell):

```powershell
Get-Content samples\cpu_scheduling_input.txt | python cpu_scheduling.py
```

### 2. Banker's Algorithm

```bash
python bankers_algorithm.py
```

Enter:
1. Number of processes and number of resource types
2. Allocation matrix (one space-separated row per process)
3. Maximum matrix (one space-separated row per process)
4. Available resources vector (space-separated)

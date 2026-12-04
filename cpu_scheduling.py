"""
CPU Scheduling Simulator (FCFS and Round Robin)

Simulates:
1. First Come First Serve (FCFS) - Non-Preemptive
2. Round Robin (RR) - Preemptive

Computes and displays:
- Gantt Chart (process execution order)
- Completion, Turnaround, and Waiting times per process
- Average Waiting Time and Average Turnaround Time
"""


def get_int(prompt, min_value=0):
    """Prompt the user until they enter a valid integer >= min_value."""
    while True:
        try:
            num = int(input(prompt).strip())
            if num < min_value:
                print(f"Please enter an integer >= {min_value}.")
                continue
            return num
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def add_to_gantt(gantt, label, start, end):
    """Append a time slice to the Gantt list, merging consecutive slices of the same label."""
    if start == end:
        return
    if gantt and gantt[-1][0] == label and gantt[-1][2] == start:
        gantt[-1] = (label, gantt[-1][1], end)
    else:
        gantt.append((label, start, end))


def print_gantt(gantt):
    """Print a simple text Gantt chart from a list of (label, start, end) tuples."""
    if not gantt:
        print("(No processes scheduled)")
        return

    top_row = ""
    time_row = ""
    for label, start, end in gantt:
        # Ensure each block fits both the process label and its starting timestamp.
        width = max(len(label) + 2, len(str(start)) + 1)
        top_row += "|" + label.center(width)
        time_row += str(start).ljust(width + 1)

    top_row += "|"
    time_row += str(gantt[-1][2])
    print(top_row)
    print(time_row)


def run_fcfs(processes):
    """
    Simulate non-preemptive First Come First Serve (FCFS).
    Processes execute in order of arrival time without interruption.
    """
    # Sort by arrival time; Python's sort is stable so ties keep original input order.
    ordered = sorted(processes, key=lambda p: p["arrival"])
    current_time = 0
    gantt = []
    results = {}

    for p in ordered:
        # If the CPU is free before this process arrives, record an IDLE gap.
        if current_time < p["arrival"]:
            add_to_gantt(gantt, "IDLE", current_time, p["arrival"])
            current_time = p["arrival"]

        start = current_time
        finish = start + p["burst"]
        current_time = finish
        add_to_gantt(gantt, p["pid"], start, finish)

        turnaround = finish - p["arrival"]
        waiting = turnaround - p["burst"]
        results[p["pid"]] = {
            "arrival": p["arrival"],
            "burst": p["burst"],
            "completion": finish,
            "turnaround": turnaround,
            "waiting": waiting,
        }

    return gantt, results


def run_round_robin(processes, quantum):
    """
    Simulate preemptive Round Robin (RR) with the given time quantum.
    Each ready process runs for up to `quantum` units before returning to the queue.
    """
    ordered = sorted(processes, key=lambda p: p["arrival"])
    remaining = {p["pid"]: p["burst"] for p in ordered}
    completion = {}
    ready_queue = []
    gantt = []

    current_time = 0
    next_arrival_idx = 0
    total = len(ordered)

    # Add processes that are already present at time 0.
    while next_arrival_idx < total and ordered[next_arrival_idx]["arrival"] <= current_time:
        ready_queue.append(ordered[next_arrival_idx])
        next_arrival_idx += 1

    while ready_queue or next_arrival_idx < total:
        # If no process is ready yet, advance time to the next arriving process.
        if not ready_queue:
            next_time = ordered[next_arrival_idx]["arrival"]
            add_to_gantt(gantt, "IDLE", current_time, next_time)
            current_time = next_time
            while next_arrival_idx < total and ordered[next_arrival_idx]["arrival"] <= current_time:
                ready_queue.append(ordered[next_arrival_idx])
                next_arrival_idx += 1
            continue

        current_proc = ready_queue.pop(0)
        pid = current_proc["pid"]

        # Execute for either the full quantum or whatever burst time remains.
        slice_time = min(quantum, remaining[pid])
        start = current_time
        current_time += slice_time
        remaining[pid] -= slice_time
        add_to_gantt(gantt, pid, start, current_time)

        # Enqueue processes that arrived during this time slice before re-queuing the current one.
        while next_arrival_idx < total and ordered[next_arrival_idx]["arrival"] <= current_time:
            ready_queue.append(ordered[next_arrival_idx])
            next_arrival_idx += 1

        if remaining[pid] > 0:
            ready_queue.append(current_proc)
        else:
            completion[pid] = current_time

    results = {}
    for p in processes:
        pid = p["pid"]
        finish = completion[pid]
        turnaround = finish - p["arrival"]
        waiting = turnaround - p["burst"]
        results[pid] = {
            "arrival": p["arrival"],
            "burst": p["burst"],
            "completion": finish,
            "turnaround": turnaround,
            "waiting": waiting,
        }

    return gantt, results


def display_output(title, processes, gantt, results):
    """Print the Gantt chart, process table, and average waiting/turnaround times."""
    print(f"\n--- {title} ---")
    print("Gantt Chart:")
    print_gantt(gantt)

    print("\nProcess | Arrival | Burst | Completion | Turnaround | Waiting")
    print("-" * 61)
    total_wt = 0
    total_tat = 0

    for p in processes:
        pid = p["pid"]
        r = results[pid]
        total_wt += r["waiting"]
        total_tat += r["turnaround"]
        print(
            f"{pid:<7} | {r['arrival']:<7} | {r['burst']:<5} | "
            f"{r['completion']:<10} | {r['turnaround']:<10} | {r['waiting']:<7}"
        )

    n = len(processes)
    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")


def main():
    print("CPU Scheduling Simulator")
    n = get_int("Enter number of processes: ", min_value=1)

    processes = []
    for i in range(1, n + 1):
        arrival = get_int(f"Enter arrival time for P{i}: ", min_value=0)
        burst = get_int(f"Enter burst time for P{i}: ", min_value=1)
        processes.append({"pid": f"P{i}", "arrival": arrival, "burst": burst})

    quantum = get_int("Enter time quantum (for Round Robin): ", min_value=1)

    fcfs_gantt, fcfs_results = run_fcfs(processes)
    display_output("First Come First Serve (Non-Preemptive)", processes, fcfs_gantt, fcfs_results)

    rr_gantt, rr_results = run_round_robin(processes, quantum)
    display_output(f"Round Robin (Preemptive, Quantum = {quantum})", processes, rr_gantt, rr_results)


if __name__ == "__main__":
    main()

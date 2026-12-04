"""
Banker's Algorithm (Safety Check)

Checks whether a system is in a safe state by simulating resource allocation
and finding a safe execution sequence if one exists.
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


def get_row(prompt, expected_len):
    """Read a space-separated row of `expected_len` non-negative integers."""
    while True:
        parts = input(prompt).strip().split()
        if len(parts) != expected_len:
            print(f"Please enter exactly {expected_len} integers separated by spaces.")
            continue
        try:
            values = [int(x) for x in parts]
        except ValueError:
            print("All entries must be integers.")
            continue
        if any(v < 0 for v in values):
            print("Values cannot be negative.")
            continue
        return values


def calculate_need(allocation, maximum, num_processes, num_resources):
    """Compute Need[i][j] = Maximum[i][j] - Allocation[i][j]."""
    need = []
    for i in range(num_processes):
        row = []
        for j in range(num_resources):
            row.append(maximum[i][j] - allocation[i][j])
        need.append(row)
    return need


def check_safety(available, allocation, need, num_processes, num_resources):
    """
    Run the Banker's safety algorithm.
    Returns (True, safe_sequence) if all processes can finish, else (False, []).
    """
    work = available[:]
    finished = [False] * num_processes
    safe_sequence = []

    # Repeat passes over processes until all finish or a full pass makes no progress.
    while len(safe_sequence) < num_processes:
        progressed = False
        for i in range(num_processes):
            if finished[i]:
                continue

            # Process i can finish if every needed resource is <= currently available work.
            can_allocate = True
            for j in range(num_resources):
                if need[i][j] > work[j]:
                    can_allocate = False
                    break

            if can_allocate:
                # Pretend process i completes and returns its allocated resources to work.
                for j in range(num_resources):
                    work[j] += allocation[i][j]
                finished[i] = True
                safe_sequence.append(f"P{i}")
                progressed = True

        if not progressed:
            return False, []

    return True, safe_sequence


def main():
    print("Banker's Algorithm - Safety Check")
    num_processes = get_int("Enter number of processes: ", min_value=1)
    num_resources = get_int("Enter number of resources: ", min_value=1)

    print("\nEnter Allocation Matrix (space-separated per process):")
    allocation = []
    for i in range(num_processes):
        allocation.append(get_row(f"P{i}: ", num_resources))

    print("\nEnter Maximum Matrix (space-separated per process):")
    maximum = []
    for i in range(num_processes):
        maximum.append(get_row(f"P{i}: ", num_resources))

    print()
    available = get_row("Enter Available Resources (space-separated): ", num_resources)

    # Validate that no process holds more resources than its declared maximum.
    for i in range(num_processes):
        for j in range(num_resources):
            if allocation[i][j] > maximum[i][j]:
                print(f"\nError: Allocation exceeds Maximum at P{i}, resource {j}.")
                return

    need = calculate_need(allocation, maximum, num_processes, num_resources)

    print("\nNeed Matrix:")
    for i in range(num_processes):
        print(f"P{i}: {need[i]}")

    is_safe, safe_sequence = check_safety(
        available, allocation, need, num_processes, num_resources
    )

    print()
    if is_safe:
        print("System is in a Safe State.")
        print("Safe Sequence: " + " -> ".join(safe_sequence))
    else:
        print("System is in an Unsafe State.")
        print("Safe Sequence: None (deadlock possible)")


if __name__ == "__main__":
    main()

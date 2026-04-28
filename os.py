def fcfs(processes, burst_time):
    print("\nFCFS Scheduling")
    print("Gantt Chart:")
    for p in processes:
        print(f"| P{p} ", end="")
    print("|")

    time = 0
    for bt in burst_time:
        print(time, end="   ")
        time += bt
    print(time)


def sjf(processes, burst_time):
    print("\nSJF Scheduling")
    sorted_processes = sorted(zip(burst_time, processes))

    print("Gantt Chart:")
    for bt, p in sorted_processes:
        print(f"| P{p} ", end="")
    print("|")

    time = 0
    for bt, p in sorted_processes:
        print(time, end="   ")
        time += bt
    print(time)


def rr(processes, burst_time, quantum):
    print("\nRound Robin Scheduling")
    rem_bt = burst_time[:]
    gantt = []

    while True:
        done = True
        for i in range(len(processes)):
            if rem_bt[i] > 0:
                done = False
                if rem_bt[i] > quantum:
                    gantt.append(processes[i])
                    rem_bt[i] -= quantum
                else:
                    gantt.append(processes[i])
                    rem_bt[i] = 0
        if done:
            break

    print("Gantt Chart:")
    for p in gantt:
        print(f"| P{p} ", end="")
    print("|")


# Main Program
n = int(input("Enter number of processes: "))

processes = []
burst_time = []

for i in range(n):
    processes.append(i + 1)
    bt = int(input(f"Enter burst time for P{i+1}: "))
    burst_time.append(bt)

quantum = int(input("Enter time quantum for Round Robin: "))

fcfs(processes, burst_time)
sjf(processes, burst_time)
rr(processes, burst_time, quantum)
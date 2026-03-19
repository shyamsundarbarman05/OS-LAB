# Implement deadlock detectioin algorrithm

def detect_deadlock(n, m, available, allocation, request):
    finish = [False] * n

    # Step 1: Mark processes with zero allocation as finished
    for i in range(n):
        if all(allocation[i][j] == 0 for j in range(m)):
            finish[i] = True

    work = available.copy()

    while True:
        found = False

        for i in range(n):
            if not finish[i]:
                # Check if request <= work
                if all(request[i][j] <= work[j] for j in range(m)):
                    # Release resources
                    for j in range(m):
                        work[j] += allocation[i][j]

                    finish[i] = True
                    found = True

        if not found:
            break

    # Processes not finished are deadlocked
    deadlocked = [f"P{i}" for i in range(n) if not finish[i]]

    if deadlocked:
        return True, deadlocked
    else:
        return False, []


# -------- USER INPUT --------
n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

print("\nEnter Available Resources:")
available = list(map(int, input().split()))

print("\nEnter Allocation Matrix:")
allocation = []
for i in range(n):
    row = list(map(int, input(f"P{i}: ").split()))
    allocation.append(row)

print("\nEnter Request Matrix:")
request = []
for i in range(n):
    row = list(map(int, input(f"P{i}: ").split()))
    request.append(row)

# -------- RESULT --------
deadlock, processes = detect_deadlock(n, m, available, allocation, request)

if deadlock:
    print("\nDeadlock detected!")
    print("Deadlocked processes:", ", ".join(processes))
else:
    print("\nNo deadlock detected")
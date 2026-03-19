def is_safe(n, m, available, max_need, allocation):
    need = [[max_need[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_sequence = []
    work = available.copy()

    while len(safe_sequence) < n:
        allocated = False

        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += allocation[i][j]
                    safe_sequence.append(i)
                    finish[i] = True
                    allocated = True

        if not allocated:
            return False, []

    return True, safe_sequence


# -------- USER INPUT --------
n = int(input("Enter number of processes: "))
m = int(input("Enter number of resource types: "))

print("\nEnter Available Resources:")
available = list(map(int, input().split()))

print("\nEnter Max Matrix:")
max_need = []
for i in range(n):
    row = list(map(int, input(f"P{i}: ").split()))
    max_need.append(row)

print("\nEnter Allocation Matrix:")
allocation = []
for i in range(n):
    row = list(map(int, input(f"P{i}: ").split()))
    allocation.append(row)

# -------- RESULT --------
safe, sequence = is_safe(n, m, available, max_need, allocation)

if safe:
    print("\nSystem is in SAFE state")
    print("Safe sequence:", " -> ".join(f"P{i}" for i in sequence))
else:
    print("\nSystem is NOT in safe state (Deadlock possible)")
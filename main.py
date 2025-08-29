from collections import defaultdict, deque

def team_ordering(n, results):
    graph = defaultdict(list)
    indegree = [0] * n

    for i in range(n):
        for j in range(n):
            if i != j:
                if results[i][j] == 1 or results[i][j] == 0.5:
                    graph[i].append(j)
                    indegree[j] += 1

    queue = deque([i for i in range(n) if indegree[i] == 0])
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    if len(order) != n:
        return "No valid ordering found."
    return order


# -------------------------------
# 🟢 Case 1: Valid Match Results
# -------------------------------
results_valid = [
    [0, 1, 1],
    [0, 0, 1],
    [0, 0, 0]
]

print("✅ Case 1: Valid Match Results")
print("Match Matrix:")
for row in results_valid:
    print(row)
ordering = team_ordering(3, results_valid)
print("Result:", ordering)
print("\n" + "-"*40 + "\n")

# -------------------------------
# 🔴 Case 2: Invalid Match Results
# -------------------------------
results_invalid = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 0]
]

print("❌ Case 2: Invalid Match Results (Cycle exists)")
print("Match Matrix:")
for row in results_invalid:
    print(row)
ordering = team_ordering(3, results_invalid)
print("Result:", ordering)

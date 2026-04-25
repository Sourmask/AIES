# number of cities
n = int(input("Enter number of cities: "))

# distance matrix input (simple)
dist = []
print("Enter distance matrix:")
for i in range(n):
    row = []
    values = input().split()
    for j in range(n):
        row.append(int(values[j]))
    dist.append(row)

# initial path
path = []
for i in range(n):
    path.append(i)

# cost function
def cost(p):
    c = 0
    for i in range(len(p) - 1):
        c += dist[p[i]][p[i+1]]
    c += dist[p[-1]][p[0]]  # return to start
    return c

# hill climbing
improved = True
while improved:
    improved = False
    for i in range(1, n-1):
        for j in range(i+1, n):
            new_path = path[:]

            # swap
            temp = new_path[i]
            new_path[i] = new_path[j]
            new_path[j] = temp

            if cost(new_path) < cost(path):
                path = new_path
                improved = True

# output
print("Best path:", path + [path[0]])
print("Cost:", cost(path))

# Input
print("Enter initial state (use 0 for blank):")
initial = []
for i in range(3):
    row = input().split()
    for j in row:
        initial.append(int(j))

print("Enter goal state:")
goal = []
for i in range(3):
    row = input().split()
    for j in row:
        goal.append(int(j))

# -------- Hamming Distance --------
def hamming(state, goal):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count

# -------- Manhattan Distance --------
def manhattan(state, goal):
    dist = 0
    for i in range(9):
        if state[i] != 0:
            value = state[i]
            goal_index = goal.index(value)

            x1, y1 = i // 3, i % 3
            x2, y2 = goal_index // 3, goal_index % 3

            dist += abs(x1 - x2) + abs(y1 - y2)
    return dist

# Output
print("Hamming Distance:", hamming(initial, goal))
print("Manhattan Distance:", manhattan(initial, goal))
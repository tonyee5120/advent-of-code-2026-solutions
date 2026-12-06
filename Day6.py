# Day 6 baby, halfway through
# Made a dictionary to store each of the nodes and its list of connected neighbors
graph = {}
# Read the input.txt file and build the undirected graph
file = open("input.txt", "r")
for line in file:
    cleaned = line.strip()
    if cleaned == "":
        continue
    # Split numbers by comma/dashes and turn them into numbers
    parts = cleaned.replace("-", ",").split(",")
    nums = []
    for text in parts:
        text = text.strip()
        if text != "":
            nums.append(int(text))
    # First number is born from all remaining numbers on the line
    if len(nums) >= 2:
        u = nums[0]
        if u not in graph:
            graph[u] = []

        for v in nums[1:]:
            if v not in graph[u]:
                graph[u].append(v)
            if v not in graph:
                graph[v] = []
            if u not in graph[v]:
                graph[v].append(u)
file.close()
# Made a grid for n x n, plus dictionary to hold cell values (x,y)
n=int(len(graph) ** 0.5)
grid={}
#Fill it with neighbor and overlap rules
for x in range(n):
    for y in range(n):
        key = str(x) + "," + str(y)

        if x == 0 and y == 0:
            #Top left corner, 2 neighbors only
            corner = None
            for node in graph:
                if len(graph[node]) == 2:
                    if corner == None or node < corner:
                        corner = node
            grid[key] = corner
        elif x == 1 and y == 0:
            # First step right along top edge: smallest neighbor of (0,0)
            start_node = grid["0,0"]
            grid[key] = min(graph[start_node])
        elif x==0 and y==1:
             # First step down along left: largest neighbor of (0,0)
            start_node = grid["0,0"]
            grid[key] = max(graph[start_node])
        elif y == 0:
            prev_node = grid[str(x - 1) + ",0"]
            neighbor_total = sum(graph[prev_node])
            left_2 = grid[str(x - 2) + ",0"]
            up_right = grid[str(x - 1) + ",1"]
            grid[key] = neighbor_total - left_2 - up_right

        elif x == 0:
            prev_node = grid["0," + str(y - 1)]
            neighbor_total = sum(graph[prev_node])
            up_2 = grid["0," + str(y - 2)]
            down_left = grid["1," + str(y - 1)]
            grid[key] = neighbor_total - up_2 - down_left

        else:
            left_node = grid[str(x - 1) + "," + str(y)]
            up_node = grid[str(x) + "," + str(y - 1)]
            diag_node = grid[str(x - 1) + "," + str(y - 1)]

            shared_total = 0
            for nb in graph[left_node]:
                if nb in graph[up_node]:
                    shared_total = shared_total + nb

            grid[key] = shared_total - diag_node

# Print the value at the center of the grid
mid_x = n // 2
mid_y = n // 2
print(grid[str(mid_x) + "," + str(mid_y)])
#Search the grid for (x,y) coords of 1,3, 2026
x1 = 0
y1 = 0
x3 = 0
y3 = 0
xt = 0
yt = 0
for x in range(n):
    for y in range(n):
        val = grid[str(x) + "," + str(y)]
        if val == 1:
            x1 = x
            y1 = y
        elif val == 3:
            x3 = x
            y3 = y
        elif val == 2026:
            xt = x
            yt = y
# Find offsets from 1 using the position of 3
dx = (xt - x1) * (x3 - x1)
dy = (yt - y1) * (y3 - y1)

#Swap dx and dy if the x-step from 1-3 isn't 9
if abs(x3 - x1) != 9:
    temp = dx
    dx = dy
    dy = temp
#Final answers
ans1 = 47 + (dx // 9)
ans2 = 30 + (dy // 5)
print(ans1, ans2)

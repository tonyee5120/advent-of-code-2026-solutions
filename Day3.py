# Day 3 Part 1
with open("input.txt") as file:
  grid = [line.strip() for line in file if line.strip()]
rows = len(grid)
cols = len(grid[0]) 
squares = 0
for r in range(rows):
  for c in range(cols):
    for x in range(1, rows - r):
      if c+x >=cols: 
        break
      if (grid[r][c] == "#" and grid[r][c+x] == "#" and grid[r+x][c] == "#" and grid[r+x][c+x] == "#"):
        squares+=1
print(squares)

# Cheesed it by making a loop for rows, cols, and size barriers. Then just checked to see if the four number symbols.

# Part 2 (what even is this bruv)
with open("input.txt") as file:
  grid = [line.strip() for line in file if line.strip()]
rows = len(grid)
cols = len(grid[0])
trees = [(r,c) for r in range(rows) for c in range(cols) if grid[r][c]=="#"]
tree_set = set(trees)
squares = 0
for r1, c1 in trees:
  for r2, c2 in trees:
    if (r1, c1) == (r2, c2):
      continue
    dr = r2-r1
    dc = c2-c1
    if(r1-dc, c1+dr) in tree_set and (r2-dc, c2+dr) in tree_set:
      squares+=1
    print(squares // 4)
    # prints output weird but we ball

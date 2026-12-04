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
tree_set = set(trees
  

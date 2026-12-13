# Almost there!
import heapq
from collections import deque
from itertools import permutations

# I love writing for and if statements on the same line, this is new to me yo
def solve(g):
    R, C = len(g), len(g[0])
    bots = [(r, c) for r in range(R) for c in range(C) if g[r][c] == "@"]
    sHS = [(r, c) for r in range(R) for c in range(C) if g[r][c] == "S"]
    s_set=set(sHS)
  

# Day 6 baby, halfway through
from collections import defaultdict
from functools import cache

G = defaultdict(set)
for line in open('input.txt'):
    u, *vs = eval(line.replace('-', ','))
    for v in vs: G[u].add(v); G[v].add(u)

@cache
def what(x, y):
    match x, y:
        case 0, 0: return min(u for u in G if len(G[u]) == 2)
        case 1, 0: return min(G[what(0, 0)])
        case 0, 1: return max(G[what(0, 0)])
        case _, 0: return sum(G[what(x-1, 0)]) - what(x-2, 0) - what(x-1, 1)
        case 0, _: return sum(G[what(0, y-1)]) - what(0, y-2) - what(1, y-1)
        case _, _: return sum(G[what(x-1, y)] & G[what(x, y-1)]) - what(x-1, y-1)

n = int(len(G)**0.5)
print(what(n // 2, n // 2))

where = {what(x,y): (x,y) for x in range(n) for y in range(n)}

(x1,y1), (x3,y3), (xt,yt) = where[1], where[3], where[2026]
x, y = (xt-x1)*(x3-x1), (yt-y1)*(y3-y1)
if abs(x3-x1) != 9: x, y = y, x

print(47 + x // 9, 30 + y // 5)



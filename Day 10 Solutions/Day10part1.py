# Almost there!
from itertools import permutations

def solve(g):
    R, C = len(g), len(g[0])
    # collects starting positions of all robots ("@") and shelters ("S")
    bots = [(r, c) for r in range(R) for c in range(C) if g[r][c] == "@"]
    shs = [(r, c) for r in range(R) for c in range(C) if g[r][c] == "S"]
    dists = []
    for sr, sc in shs:
        d, q = {(sr, sc): 0}, [(sr, sc)]
        for r, c in q:
            for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0 <= nr < R and 0 <= nc < C and g[nr][nc] != "#" and (nr, nc) not in d:
                    d[(nr, nc)] = d[(r, c)] + 1; q.append((nr, nc))
        dists.append(d)
    h = lambda s: min(sum(dists[j].get(p, 10**9) for p, j in zip(s, perm)) for perm in permutations(range(len(shs)), len(s)))
    pq, seen = [(h(bots), 0, tuple(sorted(bots)))], {}
    while pq:
        pq.sort(); _, cost, st = pq.pop(0)
        if all(g[r][c] == "S" for r, c in st):
            return cost
        if st in seen and seen[st] <= cost:
            continue
        seen[st] = cost
        
        
  

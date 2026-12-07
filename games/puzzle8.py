"""8-Puzzle solved by A* with two heuristics (Experiment 12)."""
import heapq, itertools
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
manhattan = lambda s: sum(abs(i//3-(v-1)//3) + abs(i%3-(v-1)%3) for i, v in enumerate(s) if v)
misplaced = lambda s: sum(1 for i, v in enumerate(s) if v and v != GOAL[i])

def _nbrs(s):
    z = s.index(0); r, c = divmod(z, 3)
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            l = list(s); j = nr*3+nc; l[z], l[j] = l[j], l[z]; yield tuple(l)

def _astar(s, h):
    tie = itertools.count(); pq = [(h(s), next(tie), 0, s, [s])]; seen = {}; gen, exp = 1, 0
    while pq:
        _, _, g, u, p = heapq.heappop(pq)
        if u == GOAL: return p, gen, exp
        if u in seen and seen[u] <= g: continue
        seen[u] = g; exp += 1
        for v in _nbrs(u): gen += 1; heapq.heappush(pq, (g+1+h(v), next(tie), g+1, v, p+[v]))

def solve_all(state):
    s = tuple(state)
    inv = sum(1 for i in range(9) for j in range(i+1, 9) if s[i] and s[j] and s[i] > s[j])
    if sorted(s) != list(range(9)) or inv % 2: return {"error": "This arrangement is not solvable."}
    out = {}
    for name, h in (("manhattan", manhattan), ("misplaced", misplaced)):
        p, gen, exp = _astar(s, h)
        out[name] = {"path": [list(x) for x in p], "moves": len(p)-1, "generated": gen, "expanded": exp}
    return out

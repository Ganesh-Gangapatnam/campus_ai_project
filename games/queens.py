"""N-Queens by backtracking (Experiment 8). Also records the first search as a live trace."""
def solve(n):
    sols, cols, trace, found = [], [], [], [False]
    ok = lambda r, c: all(c != cc and abs(c-cc) != r-rr for rr, cc in enumerate(cols))
    def go(r):
        if r == n: sols.append(cols[:]); found[0] = True; return
        for c in range(n):
            if ok(r, c):
                if not found[0]: trace.append([r, c, 1])
                cols.append(c); go(r+1); cols.pop()
                if not found[0]: trace.append([r, c, 0])
    go(0)
    return {"count": len(sols), "solutions": sols, "trace": trace}

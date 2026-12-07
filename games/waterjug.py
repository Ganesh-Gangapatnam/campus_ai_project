"""Water-Jug problem solved with BFS (Experiment 6)."""
from collections import deque

def solve(ca, cb, t):
    s = (0, 0); q = deque([s]); prev = {s: None}
    while q:
        a, b = q.popleft()
        if a == t or b == t:
            steps, cur = [], (a, b)
            while cur:
                p = prev[cur]; steps.append({"a": cur[0], "b": cur[1], "action": p[1] if p else "Start"}); cur = p[0] if p else None
            return steps[::-1]
        x, y = min(a, cb-b), min(b, ca-a)
        for n, l in (((ca, b), "Fill A"), ((a, cb), "Fill B"), ((0, b), "Empty A"), ((a, 0), "Empty B"),
                     ((a-x, b+x), "Pour A → B"), ((a+y, b-y), "Pour B → A")):
            if n not in prev: prev[n] = ((a, b), l); q.append(n)
    return None

"""Tic-Tac-Toe AI: Minimax vs Alpha-Beta pruning (Experiments 7 and 12). Human = X, AI = O."""
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for x, y, z in LINES:
        if b[x] and b[x] == b[y] == b[z]: return b[x], [x, y, z]

def _mm(b, t, c):
    c[0] += 1; w = winner(b)
    if w: return 1 if w[0] == "X" else -1
    if all(b): return 0
    vals = []
    for i in range(9):
        if not b[i]:
            b[i] = t; vals.append(_mm(b, "O" if t == "X" else "X", c)); b[i] = ""
    return max(vals) if t == "X" else min(vals)

def _ab(b, t, a, be, c):
    c[0] += 1; w = winner(b)
    if w: return 1 if w[0] == "X" else -1
    if all(b): return 0
    best = -2 if t == "X" else 2
    for i in range(9):
        if not b[i]:
            b[i] = t; v = _ab(b, "O" if t == "X" else "X", a, be, c); b[i] = ""
            if t == "X": best = max(best, v); a = max(a, best)
            else: best = min(best, v); be = min(be, best)
            if be <= a: c[1] += 1; break   # cutoff
    return best

def _out(b, stats):
    w = winner(b)
    return {"board": b, "stats": stats, "over": bool(w) or all(b), "winner": w[0] if w else None, "line": w[1] if w else []}

def play(board):
    b = list(board)
    if winner(b) or all(b): return _out(b, None)
    c1, c2, best, bv = [0], [0, 0], None, 2
    for i in range(9):
        if not b[i]:
            b[i] = "O"; _mm(b, "X", c1); v = _ab(b, "X", -2, 2, c2); b[i] = ""
            if v < bv: bv, best = v, i
    b[best] = "O"
    return _out(b, {"minimax": c1[0], "alphabeta": c2[0], "cutoffs": c2[1],
                    "saved": round(100 * (1 - c2[0] / max(c1[0], 1)), 1)})

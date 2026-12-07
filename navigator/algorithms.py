"""Campus Navigator: BFS, DFS, Best-First (greedy heuristic) and A* on the campus graph."""
import heapq, itertools, math

def build_graph(data):
    nodes = {n["id"]: n for n in data["nodes"]}
    s = data["scale_m_per_px"]; graph = {i: [] for i in nodes}
    for a, b in data["edges"]:
        w = round(math.dist((nodes[a]["x"], nodes[a]["y"]), (nodes[b]["x"], nodes[b]["y"])) * s, 1)
        graph[a].append((b, w)); graph[b].append((a, w))
    return nodes, graph

def search(nodes, graph, start, goal, algo, scale=0.5):
    """Returns the visit order, final path, path cost (metres) and nodes expanded."""
    gx, gy = nodes[goal]["x"], nodes[goal]["y"]
    h = lambda n: math.dist((nodes[n]["x"], nodes[n]["y"]), (gx, gy)) * scale  # straight-line heuristic
    tie = itertools.count(); pq = [(0, 0, start, [start], 0.0)]; closed = set(); order = []
    while pq:
        _, _, u, path, g = heapq.heappop(pq)
        if u in closed: continue
        closed.add(u); order.append(u)
        if u == goal:
            return {"visited": order, "path": path, "cost": round(g, 1), "expanded": len(order)}
        for v, w in graph[u]:
            if v in closed: continue
            c = next(tie)
            pr = {"bfs": c, "dfs": -c, "greedy": h(v), "astar": g + w + h(v)}[algo]
            heapq.heappush(pq, (pr, c, v, path + [v], g + w))
    return {"visited": order, "path": [], "cost": None, "expanded": len(order)}

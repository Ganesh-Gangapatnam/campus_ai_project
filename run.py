"""Run:  python run.py   then open http://127.0.0.1:5000"""
import json, os
from flask import Flask, jsonify, request, render_template
from navigator.algorithms import build_graph, search

app = Flask(__name__)
with open(os.path.join(os.path.dirname(__file__), "data", "campus.json"), encoding="utf-8") as f:
    DATA = json.load(f)
NODES, GRAPH = build_graph(DATA)
ALGOS = ["bfs", "dfs", "greedy", "astar"]

@app.route("/")
def home(): return render_template("index.html")

@app.route("/api/graph")
def graph(): return jsonify(DATA)

def _args():
    a, s, g = request.args.get("algo", "astar"), request.args.get("start"), request.args.get("goal")
    return (a, s, g) if a in ALGOS and s in NODES and g in NODES else (None, None, None)

@app.route("/api/search")
def api_search():
    a, s, g = _args()
    if not a: return jsonify(error="bad parameters"), 400
    return jsonify(search(NODES, GRAPH, s, g, a, DATA["scale_m_per_px"]))

@app.route("/api/compare")
def api_compare():
    _, s, g = _args(); s, g = request.args.get("start"), request.args.get("goal")
    if s not in NODES or g not in NODES: return jsonify(error="bad parameters"), 400
    return jsonify({a: {k: v for k, v in search(NODES, GRAPH, s, g, a, DATA["scale_m_per_px"]).items() if k != "visited"} for a in ALGOS})

if __name__ == "__main__":
    app.run(debug=True)

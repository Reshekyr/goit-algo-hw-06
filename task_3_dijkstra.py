# task_3_dijkstra.py
from __future__ import annotations

import heapq
from typing import Dict, Tuple, List, Optional

import networkx as nx
from task_1_graph_analysis import build_transport_graph


def dijkstra(G: nx.Graph, start: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    dist: Dict[str, float] = {node: float("inf") for node in G.nodes()}
    prev: Dict[str, Optional[str]] = {node: None for node in G.nodes()}
    dist[start] = 0.0

    pq: List[Tuple[float, str]] = [(0.0, start)]

    while pq:
        cur_dist, u = heapq.heappop(pq)
        if cur_dist != dist[u]:
            continue

        for v in G.neighbors(u):
            w = G[u][v].get("weight", 1)
            nd = cur_dist + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    return dist, prev


def reconstruct_path(prev: Dict[str, Optional[str]], start: str, goal: str) -> Optional[List[str]]:
    if start == goal:
        return [start]
    if prev[goal] is None:
        return None
    path = []
    cur: Optional[str] = goal
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    if path and path[0] == start:
        return path
    return None


def main() -> None:
    G = build_transport_graph()

    print("=== Dijkstra: shortest paths between ALL nodes ===")
    nodes = sorted(G.nodes())

    for s in nodes:
        dist, prev = dijkstra(G, s)
        for t in nodes:
            if s == t:
                continue
            path = reconstruct_path(prev, s, t)
            print(f"{s} -> {t}: distance={dist[t]:.0f}, path={path}")
        print("-" * 60)


if __name__ == "__main__":
    main()

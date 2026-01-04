# task_2_dfs_bfs.py
from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional, Set

import networkx as nx
from task_1_graph_analysis import build_transport_graph


def bfs_path(G: nx.Graph, start: str, goal: str) -> Optional[List[str]]:
    """Finds a path using BFS (shortest by number of edges)."""
    q = deque([start])
    parent: Dict[str, Optional[str]] = {start: None}
    visited: Set[str] = {start}

    while q:
        node = q.popleft()
        if node == goal:
            break

        for neigh in G.neighbors(node):
            if neigh not in visited:
                visited.add(neigh)
                parent[neigh] = node
                q.append(neigh)

    if goal not in parent:
        return None

    # reconstruct path
    path = []
    cur: Optional[str] = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))


def dfs_path(G: nx.Graph, start: str, goal: str) -> Optional[List[str]]:
    """Finds a path using DFS (depends heavily on neighbor order)."""
    stack = [start]
    parent: Dict[str, Optional[str]] = {start: None}
    visited: Set[str] = set()

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            break

        # to make DFS deterministic, sort neighbors
        neighbors = sorted(G.neighbors(node), reverse=True)
        for neigh in neighbors:
            if neigh not in visited and neigh not in parent:
                parent[neigh] = node
            if neigh not in visited:
                stack.append(neigh)

    if goal not in visited:
        return None

    path = []
    cur: Optional[str] = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))


def main() -> None:
    G = build_transport_graph()

    start = "Airport"
    goal = "Park"

    bfs = bfs_path(G, start, goal)
    dfs = dfs_path(G, start, goal)

    print(f"Start: {start}, Goal: {goal}")
    print("BFS path:", bfs)
    print("DFS path:", dfs)

    print("\nExplanation:")
    print("- BFS знаходить шлях з мінімальною кількістю ребер (рівнями), тому часто дає 'коротший' шлях за кроками.")
    print("- DFS йде 'вглиб' по одному напрямку до кінця, тому шлях залежить від порядку сусідів і може бути довшим.")


if __name__ == "__main__":
    main()

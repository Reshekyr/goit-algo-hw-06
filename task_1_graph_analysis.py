# task_1_graph_analysis.py
from __future__ import annotations

import networkx as nx


def build_transport_graph() -> nx.Graph:
    G = nx.Graph()

    # Nodes = stations/stops
    stops = [
        "Center", "Park", "University", "Mall", "Airport",
        "Museum", "Stadium", "Hospital", "OldTown", "River"
    ]
    G.add_nodes_from(stops)

    # Edges = connections, weight = travel time (minutes)
    edges = [
        ("Center", "Park", 4),
        ("Center", "University", 6),
        ("Center", "OldTown", 5),
        ("Park", "Museum", 3),
        ("Museum", "River", 4),
        ("River", "Stadium", 5),
        ("Stadium", "Mall", 6),
        ("Mall", "Airport", 12),
        ("University", "Hospital", 7),
        ("Hospital", "Mall", 5),
        ("OldTown", "Museum", 4),
        ("OldTown", "River", 6),
        ("University", "Museum", 5),
    ]
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    return G


def analyze_graph(G: nx.Graph) -> None:
    print("=== Graph analysis ===")
    print(f"Nodes (V): {G.number_of_nodes()}")
    print(f"Edges (E): {G.number_of_edges()}")

    degrees = dict(G.degree())
    print("\nDegree of each node:")
    for node, deg in sorted(degrees.items(), key=lambda x: (-x[1], x[0])):
        print(f"  {node}: {deg}")

    print("\nAverage degree:", sum(degrees.values()) / G.number_of_nodes())

    # Basic connectivity info
    print("Connected:", nx.is_connected(G))


def save_graph_png(G: nx.Graph, out_file: str = "graph.png") -> None:
    """
    Saves visualization to PNG.
    Uses matplotlib, but does not require opening a GUI window.
    """
    import matplotlib
    matplotlib.use("Agg")  # headless backend
    import matplotlib.pyplot as plt

    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(10, 7))
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=1200,
        font_size=10
    )

    # draw weights
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)

    plt.tight_layout()
    plt.savefig(out_file, dpi=200)
    plt.close()
    print(f"[DONE] Graph saved to {out_file}")


def main() -> None:
    G = build_transport_graph()
    analyze_graph(G)
    save_graph_png(G)


if __name__ == "__main__":
    main()

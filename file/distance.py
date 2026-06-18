# CALCULATE DISTANCE OF EACH EDGES

import networkx as nx
import matplotlib.pyplot as plt

# CREATE GRAPH
G = nx.Graph()

edges = [
    ("Forest", "Snow", 1785.920),
    ("Forest", "Desert", 248.244),
    ("Forest", "Jungle", 2278.549),
    ("Forest", "Cavern", 986.621),
    ("Forest", "Ocean", 3648.345),
    ("Forest", "Hallow", 637.869),
    ("Forest", "Mushroom", 3774.344),

    ("Snow", "Desert", 1889.052),
    ("Snow", "Jungle", 4052.837),
    ("Snow", "Cavern", 1969.995),
    ("Snow", "Ocean", 1870.210),
    ("Snow", "Hallow", 2393.565),
    ("Snow", "Mushroom", 5482.389),

    ("Desert", "Jungle", 2166.273),
    ("Desert", "Cavern", 770.166),
    ("Desert", "Ocean", 3759.235),
    ("Desert", "Hallow", 508.303),
    ("Desert", "Mushroom", 3614.471),

    ("Jungle", "Cavern", 2416.644),
    ("Jungle", "Ocean", 5921.746),
    ("Jungle", "Hallow", 1659.477),
    ("Jungle", "Mushroom", 1613.466),

    ("Cavern", "Ocean", 3766.684),
    ("Cavern", "Hallow", 1016.504),
    ("Cavern", "Mushroom", 3628.796),

    ("Ocean", "Hallow", 4263.068),
    ("Ocean", "Mushroom", 7343.574),

    ("Hallow", "Mushroom", 3136.474)
]

for u, v, w in edges:
    G.add_edge(u, v, weight=w)

# =========================
# DRAW GRAPH
# =========================

plt.figure(figsize=(12, 8))

pos = nx.spring_layout(
    G,
    seed=42,
    k=2
)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=3000,
    font_size=10
)

edge_labels = nx.get_edge_attributes(G, 'weight')

edge_labels = {
    edge: f"{weight:.0f}"
    for edge, weight in edge_labels.items()
}

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    font_size=8
)

plt.title("Weighted Graph of the Terraria Pylon Network")

plt.tight_layout()

plt.savefig(
    "terraria_weighted_graph.png",
    dpi=300
)

plt.show()
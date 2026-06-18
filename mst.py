#CREATING MST
import networkx as nx
import matplotlib.pyplot as plt
import math
from itertools import combinations

# BIOME COORDINATES
coords = {
    "Forest": (0, 0),
    "Snow": (1774, 206),
    "Desert": (-115, 220),
    "Jungle": (-2277, 84),
    "Cavern": (-35, 986),
    "Ocean": (3644, 178),
    "Hallow": (-619, 154),
    "Mushroom": (-3663, 910),
}

# CREATE GRAPH
G = nx.Graph()

for biome, position in coords.items():
    G.add_node(biome)

for a, b in combinations(coords.keys(), 2):

    x1, y1 = coords[a]
    x2, y2 = coords[b]

    distance = math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )

    G.add_edge(
        a,
        b,
        weight=distance
    )

# MINIMUM SPANNING TREE
mst = nx.minimum_spanning_tree(
    G,
    algorithm="kruskal"
)

# PRINT RESULTS
print("\nMINIMUM SPANNING TREE\n")

total_weight = 0

for u, v, data in mst.edges(data=True):

    weight = data["weight"]

    total_weight += weight

    print(
        f"{u:12s} -- {v:12s} : {weight:.2f}"
    )

print(
    f"\nTotal MST Weight = {total_weight:.2f}"
)

# DRAW MST
plt.figure(figsize=(12, 8))

nx.draw(
    mst,
    pos=coords,
    with_labels=True,
    node_size=2500,
    font_size=10
)

edge_labels = nx.get_edge_attributes(
    mst,
    "weight"
)

edge_labels = {
    edge: f"{weight:.0f}"
    for edge, weight in edge_labels.items()
}

nx.draw_networkx_edge_labels(
    mst,
    pos=coords,
    edge_labels=edge_labels
)

plt.title(
    "Minimum Spanning Tree of Terraria Pylon Network"
)

plt.tight_layout()

plt.savefig(
    "terraria_mst.png",
    dpi=300
)

plt.show()
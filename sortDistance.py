# SORT EDGES FROM SMALLEST TO LARGEST DISTANCE
import networkx as nx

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

edges.sort(key=lambda x: x[2])

G = nx.Graph()

print(f"{'Step':<5} {'Edge':<25} {'Weight':<12} {'Decision'}")
print("-" * 60)

step = 1

G = nx.Graph()

nodes = [
    "Forest",
    "Snow",
    "Desert",
    "Jungle",
    "Cavern",
    "Ocean",
    "Hallow",
    "Mushroom"
]

G.add_nodes_from(nodes)

for u, v, w in edges:

    if nx.has_path(G, u, v):
        decision = "Rejected (Cycle)"
    else:
        G.add_edge(u, v, weight=w)
        decision = "Selected"

    print(
        f"{step:<5} "
        f"{u}-{v:<18} "
        f"{w:<12.3f} "
        f"{decision}"
    )

    step += 1
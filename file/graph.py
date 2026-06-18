#CREATING GRAPH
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
    "Mushroom": (-3663, 910)
}

# DISTANCE CALCULATION
print(f"{'Edge':<30} {'Distance':>10}")
print("-" * 42)

for biome1, biome2 in combinations(coords.keys(), 2):

    x1, y1 = coords[biome1]
    x2, y2 = coords[biome2]

    distance = math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )

    print(
        f"{biome1}-{biome2:<20} {distance:.3f}"
    )
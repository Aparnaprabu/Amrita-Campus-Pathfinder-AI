from PIL import Image
import matplotlib.pyplot as plt
import heapq, math, itertools

# -----------------------------
# Step 1 – Load building coordinates
# -----------------------------
node_positions = {}
with open("building_coords.txt") as f:
    for line in f:
        if ":" in line:
            name, coord = line.split(":")
            x, y = eval(coord.strip())
            node_positions[name.strip()] = (x, y)

print("✅ Loaded nodes:", list(node_positions.keys()))

# -----------------------------
# Step 2 – Build connections automatically
# -----------------------------
# This value controls how close two buildings must be to connect.
# For your campus map size (947 x 1600), 300px is ideal.
CONNECTION_THRESHOLD = 300  

graph = {name: [] for name in node_positions.keys()}

for a, b in itertools.combinations(node_positions.keys(), 2):
    (x1, y1), (x2, y2) = node_positions[a], node_positions[b]
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist < CONNECTION_THRESHOLD:
        graph[a].append(b)
        graph[b].append(a)

print(f"✅ Built {sum(len(v) for v in graph.values())//2} connections automatically (threshold = {CONNECTION_THRESHOLD}px).")

# -----------------------------
# Step 3 – A* Algorithm
# -----------------------------
def distance(a, b):
    (x1, y1), (x2, y2) = node_positions[a], node_positions[b]
    return math.hypot(x2 - x1, y2 - y1)

def astar(start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                g = cost + distance(node, neighbor)
                h = distance(neighbor, goal)
                heapq.heappush(pq, (g + h, neighbor, path + [neighbor]))
    return None, float("inf")

# -----------------------------
# Step 4 – Run the test
# -----------------------------
start = input("Enter starting building name (e.g., AB1): ").strip()
goal = input("Enter destination building name (e.g., Library): ").strip()

if start not in node_positions or goal not in node_positions:
    print("❌ Invalid building name. Check your spelling.")
    exit()

path, cost = astar(start, goal)

# -----------------------------
# Step 5 – Display the result
# -----------------------------
if path:
    print(f"\n🛣️ Shortest path from {start} → {goal}: {' → '.join(path)}")
    print(f"Total distance: {round(cost, 2)} pixels")

    # Load and draw map
    img = Image.open("campus_map_base.png")
    plt.imshow(img)

    # Draw all connections (gray)
    for node, neighbors in graph.items():
        for n in neighbors:
            x1, y1 = node_positions[node]
            x2, y2 = node_positions[n]
            plt.plot([x1, x2], [y1, y2], 'gray', alpha=0.3, linewidth=0.8)

    # Draw chosen path (red)
    for b1, b2 in zip(path[:-1], path[1:]):
        x1, y1 = node_positions[b1]
        x2, y2 = node_positions[b2]
        plt.plot([x1, x2], [y1, y2], 'r-', linewidth=2)

    # Label all buildings
    for name, (x, y) in node_positions.items():
        plt.text(x, y, name, fontsize=8, color="yellow", weight="bold")

    plt.title(f"Path: {start} → {goal}")
    plt.show()

else:
    print("⚠️ No path found between those buildings.")

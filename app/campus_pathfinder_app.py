import streamlit as st
from PIL import Image
import matplotlib.pyplot as plt
import heapq, math, itertools, io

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

# -----------------------------
# Step 2 – Auto-build graph
# -----------------------------
CONNECTION_THRESHOLD = 300  # good for your 947x1600 map
graph = {name: [] for name in node_positions.keys()}

for a, b in itertools.combinations(node_positions.keys(), 2):
    (x1, y1), (x2, y2) = node_positions[a], node_positions[b]
    dist = math.hypot(x2 - x1, y2 - y1)
    if dist < CONNECTION_THRESHOLD:
        graph[a].append(b)
        graph[b].append(a)

# -----------------------------
# Step 3 – A* algorithm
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
# Streamlit Web Interface
# -----------------------------
st.set_page_config(page_title="Amrita Campus Pathfinder", layout="wide")
st.title("🧭 Amrita Campus Pathfinder")
st.markdown("Select your **start** and **destination** buildings to find the best walking route within the campus.")

col1, col2 = st.columns(2)
with col1:
    start = st.selectbox("🏁 Start building:", list(node_positions.keys()))
with col2:
    goal = st.selectbox("🎯 Destination building:", list(node_positions.keys()))

if st.button("Find Path"):
    path, cost = astar(start, goal)
    if path:
        st.success(f"✅ Shortest path: {' → '.join(path)}  \n📏 Distance: {round(cost, 2)} pixels")

        # visualize map
        img = Image.open("campus_map_base.png")
        plt.figure(figsize=(8, 12))
        plt.imshow(img)

        # draw gray edges
        for node, neighbors in graph.items():
            for n in neighbors:
                x1, y1 = node_positions[node]
                x2, y2 = node_positions[n]
                plt.plot([x1, x2], [y1, y2], 'gray', alpha=0.3, linewidth=0.8)

        # draw red path
        for b1, b2 in zip(path[:-1], path[1:]):
            x1, y1 = node_positions[b1]
            x2, y2 = node_positions[b2]
            plt.plot([x1, x2], [y1, y2], 'r-', linewidth=2)

        # label all nodes
        for name, (x, y) in node_positions.items():
            plt.text(x, y, name, fontsize=8, color="yellow", weight="bold")

        plt.title(f"Path: {start} → {goal}")
        buf = io.BytesIO()
        plt.savefig(buf, format="png", bbox_inches="tight")
        st.image(buf, use_column_width=True)

    else:
        st.error("⚠️ No path found between the selected buildings.")

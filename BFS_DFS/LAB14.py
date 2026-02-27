import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

# =====================================
# STEP 1: CREATE THE GRAPH
# =====================================
graph = nx.Graph()

# Add nodes
graph.add_nodes_from([1, 2, 3, 4, 5])

# Add edges
graph.add_edges_from([
    (1, 2), (1, 5),
    (2, 3), (2, 5),
    (3, 4), (3, 5),
    (4, 5)
])

# Fixed node positions for better visualization
positions = {
    1: (0, 2),
    2: (-1, 1),
    3: (-1, 0),
    4: (1, 0),
    5: (1, 1)
}

# =====================================
# STEP 2: BREADTH-FIRST SEARCH (BFS)
# =====================================
def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    traversal_order = []
    traversal_edges = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        for neighbor in sorted(graph.neighbors(current)):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                traversal_edges.append((current, neighbor))

    return traversal_order, traversal_edges


# =====================================
# STEP 3: DEPTH-FIRST SEARCH (DFS)
# =====================================
def dfs(graph, start):
    visited = set()
    stack = [start]
    traversal_order = []
    traversal_edges = []

    while stack:
        current = stack.pop()

        if current not in visited:
            visited.add(current)
            traversal_order.append(current)

            # Reverse sorting ensures left-first traversal
            for neighbor in sorted(graph.neighbors(current), reverse=True):
                if neighbor not in visited:
                    stack.append(neighbor)
                    traversal_edges.append((current, neighbor))

    return traversal_order, traversal_edges


# =====================================
# STEP 4: DRAW THE ORIGINAL GRAPH
# =====================================
plt.figure(figsize=(6, 6))
nx.draw_networkx_nodes(graph, positions, node_color="cyan", node_size=1200)
nx.draw_networkx_edges(graph, positions, edge_color="lightgray")
nx.draw_networkx_labels(graph, positions, font_size=14, font_weight="bold")
plt.title("Original Graph (Before BFS & DFS)")
plt.axis("off")
plt.show()


# =====================================
# STEP 5: RUN TRAVERSALS
# =====================================
bfs_result, _ = bfs(graph, 1)
dfs_result, _ = dfs(graph, 1)

print("BFS Traversal Order:", bfs_result)
print("DFS Traversal Order:", dfs_result)

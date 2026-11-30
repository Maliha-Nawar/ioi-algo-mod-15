from collections import deque

class Graph:

    def __init__(self, num_vertices):
        self.num_vertices = num_vertices
        self.adj_list = [[i] for i in range(num_vertices)]

    def add_edge(self, u, v):
        self.adj_list[u].append(v)
        # Note: If you want an undirected graph, you would also add:
        # self.adj_list[v].append(u)

    def print_graph(self):
        for i in range(self.num_vertices):
            print(i, "->", self.adj_list[i])

    def bfs(self, start_vertex):
        """Breadth-First Search traversal."""
        visited = [False] * self.num_vertices
        queue = deque([start_vertex])
        visited[start_vertex] = True
        traversal_order = []

        while queue:
            current = queue.popleft()
            traversal_order.append(current)

            # Skip index 0 because it stores the vertex itself
            for neighbor in self.adj_list[current][1:]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)

        return traversal_order

    def dfs(self, start_vertex):
        """Depth-First Search traversal."""
        visited = [False] * self.num_vertices
        traversal_order = []

        def _dfs_recursive(v):
            visited[v] = True
            traversal_order.append(v)
            
            # Skip index 0 because it stores the vertex itself
            for neighbor in self.adj_list[v][1:]:
                if not visited[neighbor]:
                    _dfs_recursive(neighbor)

        _dfs_recursive(start_vertex)
        return traversal_order

# Create a graph with 5 vertices
g = Graph(5)

# Add edges (Directed graph based on your original structure)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(2, 3)
g.add_edge(3, 4)

# Print the graph
print("Graph Adjacency List:")
g.print_graph()

# Perform Traversals starting from vertex 0
print("\nBFS Traversal starting from vertex 0:", g.bfs(0))
print("DFS Traversal starting from vertex 0:", g.dfs(0))
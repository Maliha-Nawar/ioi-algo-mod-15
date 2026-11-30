import heapq

class Graph:
    def __init__(self):
        self.nodes = set()
        self.edges = {}

    def add_node(self, node):
        self.nodes.add(node)

    def add_edge(self, node1, node2, weight=1):
        if node1 not in self.nodes:
            self.nodes.add(node1)
        if node2 not in self.nodes:
            self.nodes.add(node2)

        if node1 not in self.edges:
            self.edges[node1] = set()
        self.edges[node1].add((node2, weight))

        if node2 not in self.edges:
            self.edges[node2] = set()
        self.edges[node2].add((node1, weight))

    def get_nodes(self):
        return self.nodes

    def get_edges(self):
        return self.edges

    def __repr__(self):
        return str(self.nodes) + " -> " + str(self.edges)


def dijkstra(graph, start_node):
    # Dictionary to hold the shortest distance from start_node to every other node
    distances = {node: float('inf') for node in graph.get_nodes()}
    distances[start_node] = 0
    
    # Priority queue stores tuples of (current_distance, node)
    pq = [(0, start_node)]
    
    # Track visited nodes to avoid processing the same node multiple times
    visited = set()

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node in visited:
            continue
        visited.add(current_node)

        # Explore neighbors
        if current_node in graph.get_edges():
            for neighbor, weight in graph.get_edges()[current_node]:
                distance = current_distance + weight

                # Found a shorter path to neighbor
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(pq, (distance, neighbor))

    return distances


# Driver program
if __name__ == "__main__":
    g = Graph()

    # Build a weighted graph
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("B", "C", 1)
    g.add_edge("B", "D", 5)
    g.add_edge("C", "D", 8)
    g.add_edge("C", "E", 10)
    g.add_edge("D", "E", 2)

    start = "A"
    shortest_paths = dijkstra(g, start)

    print(f"Shortest distances from node '{start}':")
    for node, dist in shortest_paths.items():
        print(f"  To {node}: {dist}")
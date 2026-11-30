from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

    def dfs_recursive(self, start, visited=None):
        if visited is None:
            visited = set()
        
        visited.add(start)
        print(start, end=' ')

        for neighbor in self.graph[start]:
            if neighbor not in visited:
                self.dfs_recursive(neighbor, visited)

    def dfs_iterative(self, start):
        visited = set()
        stack = [start]

        while stack:
            node = stack.pop()
            
            if node not in visited:
                visited.add(node)
                print(node, end=' ')

                # Push neighbors to stack in reverse order 
                # so they are visited from left to right
                for neighbor in reversed(self.graph[node]):
                    if neighbor not in visited:
                        stack.append(neighbor)

# Test the DFS algorithm
if __name__ == '__main__':
    g = Graph()

    # Add edges to the graph (same structure as your BFS example)
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)

    print("DFS traversal (Recursive) starting from vertex 2:")
    g.dfs_recursive(2)
    
    print("\n\nDFS traversal (Iterative) starting from vertex 2:")
    g.dfs_iterative(2)
    print()
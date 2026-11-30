class DisjointSet:
    def __init__(self, n):
        # Parent array: initially, every node is its own parent (root)
        self.parent = list(range(n))
        # Rank array to keep the tree flat during union
        self.rank = [0] * n
        # Count of total connected components
        self.num_components = n

    def find(self, i):
        """Finds the root of the set that element i belongs to (with Path Compression)."""
        if self.parent[i] != i:
            # Path compression: point node directly to the root
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        """Unites the sets containing i and j (using Union by Rank)."""
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            # Attach smaller rank tree under root of high rank tree
            if self.rank[root_i] < self.rank[root_j]:
                self.parent[root_i] = root_j
            elif self.rank[root_i] > self.rank[root_j]:
                self.parent[root_j] = root_i
            else:
                self.parent[root_j] = root_i
                self.rank[root_i] += 1
            
            # Decrement component count upon successful merge
            self.num_components -= 1
            return True # Successfully merged
        return False # Already in the same component (cycle detected if undirected)


# Driver code
if __name__ == '__main__':
    V = 5
    dsu = DisjointSet(V)

    # Adding the same edges as your DFS example:
    # 0-1, 0-2, 0-3, 3-4
    edges = [(0, 1), (0, 2), (0, 3), (3, 4)]

    for u, v in edges:
        dsu.union(u, v)

    print(f"Total number of trees/connected components: {dsu.num_components}")

    # Check if node 1 and node 4 are connected
    if dsu.find(1) == dsu.find(4):
        print("Vertex 1 and Vertex 4 are connected.")
    else:
        print("Vertex 1 and Vertex 4 are NOT connected.")
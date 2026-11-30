class Graph:
    def __init__(self, V):
        self.V = V
        self.adj = [[] for _ in range(V)]

    def addEdge(self, v, w):
        self.adj[v].append(w)

    def _is_cyclic_util(self, v, visited, rec_stack):
        # Mark the current node as visited and add to recursion stack
        visited[v] = True
        rec_stack[v] = True

        # Recur for all adjacent vertices
        for neighbor in self.adj[v]:
            # If the neighbor hasn't been visited, recurse on it
            if not visited[neighbor]:
                if self._is_cyclic_util(neighbor, visited, rec_stack):
                    return True
            # If the neighbor is already in the recursion stack, we found a cycle
            elif rec_stack[neighbor]:
                return True

        # Remove the vertex from recursion stack before returning
        rec_stack[v] = False
        return False

    def is_cyclic(self):
        visited = [False] * self.V
        rec_stack = [False] * self.V

        # Check all vertices (handles disconnected graphs)
        for node in range(self.V):
            if not visited[node]:
                if self._is_cyclic_util(node, visited, rec_stack):
                    return True
        return False


# Driver program to test cycle detection
if __name__ == "__main__":
    # Graph with a cycle: 0 -> 1 -> 2 -> 0, and 2 -> 3
    g1 = Graph(4)
    g1.addEdge(0, 1)
    g1.addEdge(1, 2)
    g1.addEdge(2, 0)
    g1.addEdge(2, 3)

    if g1.is_cyclic():
        print("Graph 1 contains a cycle! (Deadlock/Circular dependency detected)")
    else:
        print("Graph 1 is acyclic.")

    # Graph without a cycle (DAG)
    g2 = Graph(4)
    g2.addEdge(0, 1)
    g2.addEdge(1, 2)
    g2.addEdge(2, 3)

    if g2.is_cyclic():
        print("Graph 2 contains a cycle!")
    else:
        print("Graph 2 is acyclic. (Safe for task scheduling)")
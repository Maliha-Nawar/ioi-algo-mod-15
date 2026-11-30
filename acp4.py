def topological_sort(graph):
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)
        # Explore all neighbors
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)
        # Once all descendants are visited, add node to the stack
        stack.append(node)

    # Visit all nodes in the graph (handling disconnected components if any)
    for vertex in graph:
        if vertex not in visited:
            dfs(vertex)

    # The topological order is the reverse of the completion stack
    return stack[::-1]


# Example usage: Course prerequisites (DAG)
# CS101 must be taken before CS102, which must be taken before CS201.
course_graph = {
    'CS101': ['CS102'],
    'CS102': ['CS201'],
    'CS201': [],
    'MATH1': ['CS201'], # MATH1 is also a prerequisite for CS201
    'PHYS1': []
}

print("Valid Execution/Study Order (Topological Sort):")
print(topological_sort(course_graph))
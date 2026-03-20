from collections import defaultdict, deque


def is_connected(graph, nodes, root):
    """ Check if the subtree induced by 'nodes' is connected. """
    if not nodes:
        return False

    # Step 1: Create a subgraph with only the nodes in the CDS
    subgraph = defaultdict(list)
    for node in nodes:
        for neighbor in graph[node]:
            if neighbor in nodes:
                subgraph[node].append(neighbor)
    # print(subgraph)
    # Step 2: Check connectivity using BFS from the first node in 'nodes'
    visited = set()
    queue = deque([root])

    while queue:
        # print("当前队列",queue)
        node = queue.popleft()
        visited.add(node)
        for neighbor in subgraph[node]:
            if neighbor not in visited:
                queue.append(neighbor)

    # Return True if all nodes in 'nodes' are visited, indicating connectivity
    # print(len(visited))
    # print(len(nodes))
    return len(visited) == len(nodes)


def is_dominating_set(graph, cds):
    """ Check if the given set 'cds' is a dominating set for the graph. """
    dominated = set(cds)  # Start with control nodes
    for node in graph:
        # print("node",node)
        if node not in dominated:
            # Check if this node is adjacent to any node in cds
            if any(neighbor in cds for neighbor in graph[node]):
                dominated.add(node)

    # print(dominated)
    # print(graph)
    return len(dominated) >= len(graph)


def is_cds(tree_edges, cds, root):
    """ Check if the given set 'cds' is a connected dominating set (CDS) of the tree. """
    # Step 1: Build the directed tree graph
    graph = defaultdict(list)
    for u, v in tree_edges:
        graph[u].append(v)

    # Step 2: Check if cds is a dominating set
    if not is_dominating_set(graph, cds):
        print("不满足控制")
        return False
    # print("满足控制")
    # Step 3: Check if cds is connected
    return is_connected(graph, cds, root)

# Example usage:
# tree_edges = [(3, 2), (3, 4), (3, 6), (3, 7), (3, 8), (3, 9), (3, 10), (3, 12), (2, 5), (2, 11), (7, 1)]
# cds_nodes = [2, 3, 7]  # Example set of nodes to check
#
# result = is_cds(tree_edges, cds_nodes,3)
# print("The given nodes form a CDS:", result)

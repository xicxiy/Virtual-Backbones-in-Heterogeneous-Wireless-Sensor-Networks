# Let's define the input graph and implement the algorithm to determine the black and blue nodes,
# as well as the spanning tree from node s=5.

# Define the graph as an adjacency list representation
# graph = {1: [7, 10], 2: [3, 12, 7], 3: [5, 10, 6, 2, 4], 4: [10, 3], 5: [8, 10, 6, 9], 6: [9, 8, 12, 4], 7: [11, 2], 8: [1, 4], 9: [2, 8, 5], 10: [6, 4, 11], 11: [6, 9, 2], 12: [4, 5, 7]}
def find_max_degree_node(graph):
    degree_dict = {node: len(neighbors) for node, neighbors in graph.items()}  # Count out-degree for each node
    max_degree_node = max(degree_dict, key=degree_dict.get)  # Find the node with the maximum degree
    return max_degree_node, degree_dict[max_degree_node]
def find_span_tree3(graph):
    # Initialize variables
    i = 1


    s = find_max_degree_node(graph)  # Root node
    S = {s[0]}
    BLACK = set()
    BLUE = set()
    WHITE = set(graph.keys())  # All nodes start as white
    PARENT = {}  # To track the parent relationships for the spanning tree
    GREY = set()  # Mark grey nodes that have been dominated
    YELLOW = set()
    spanning_tree = []

    # Algorithm implementation
    while WHITE - BLACK:  # While there are white nodes left
        # Select a white node u from S that has the maximum number of white nodes in its out-neighbors
        # 这里改了选择选项
        u = max([x for x in S if x in WHITE], key=lambda x: len([v for v in graph[x] if v in WHITE and v not in S]))

        # Color u black and remove it from S
        # 这里改了选择选项
        if len([v for v in graph[u] if v in WHITE - YELLOW]) > 0:
            BLACK.add(u)
            # print("选择的黑节点", u)
        S.remove(u)
        WHITE.discard(u)
        BLUE.discard(u)
        GREY.discard(u)

        if u != s[0]:
            # Color the parent of u blue if it is grey
            parent_u = PARENT.get(u)
            if parent_u in GREY:
                BLUE.add(parent_u)
                GREY.discard(parent_u)

        # Color all nodes in N+(u) grey
        for v in graph[u]:
            # 这里改了选择选项
            if v in WHITE - YELLOW:
                GREY.add(v)
                WHITE.discard(v)
                PARENT[v] = u
                spanning_tree.append((u, v))
                # print("2添加父母", spanning_tree)

        for v in graph[u]:
            if v not in S:
                # For all white nodes in N+(v), add them to S if not already in S
                for w in graph[v]:
                    if w in WHITE and w not in S:
                        S.add(w)
                        YELLOW.add(w)
                        PARENT[w] = v
                        spanning_tree.append((v, w))  # Add to spanning tree
                        # print("1添加父母",spanning_tree)
                    # Mark v as the parent of its out-neighbors

        # print("地",i)
        i = i + 1
        # print(BLACK)
        # print(GREY)
        # print(WHITE)
        # print(BLUE)
        # print(S)
        # Output the result
        # print(BLACK)
        # print(BLUE)
        # print(spanning_tree)
    return BLACK, BLUE, spanning_tree

# print(find_span_tree(graph))


# Let's define the input graph and implement the algorithm to determine the black and blue nodes,
# as well as the spanning tree from node s=5.

# Define the graph as an adjacency list representation
# graph = {
#     5: [6, 9, 8, 1, 3, 4],
#     6: [5, 2, 10, 7],
#     1: [8, 4, 2],
#     2: [1, 5, 6,13,14],
#     3: [2, 5, 7],
#     4: [5, 9],
#     7: [6, 2, 10],
#     8: [9, 1, 5, 10,11],
#     9: [10, 5, 4],
#     10: [7, 6],
#     11:[8,12],
#     12:[],
#     13:[12],
#     14:[]
#
# }
# graph = {1: [7, 10], 2: [3, 4, 5, 9, 11], 3: [2, 4, 6, 7, 8, 9, 10, 12], 4: [3, 6, 9], 5: [2, 11], 6: [3, 4, 8],
#          7: [1, 3, 6, 8, 10], 8: [3, 4, 6, 7, 12], 9: [3, 4, 12], 10: [1, 7], 11: [2, 5], 12: [3, 4, 6, 9]}


def find_max_degree_node(graph):
    degree_dict = {node: 0 for node in graph}  # 初始化每个节点的度数为0

    # 计算入度和出度
    for node, neighbors in graph.items():
        degree_dict[node] += len(neighbors)  # 出度
        for neighbor in neighbors:
            degree_dict[neighbor] = degree_dict.get(neighbor, 0) + 1  # 入度
    max_degree_node = max(degree_dict, key=degree_dict.get)  # 找到度数最大的节点
    return max_degree_node, degree_dict[max_degree_node]


def find_span_tree_3BFS(graph):
    # Initialize variables
    i = 1

    s = find_max_degree_node(graph)  # Root node
    S = {s[0]}
    S1 = {1: {s[0]}}
    BLACK = set()
    BLUE = set()
    WHITE = set(graph.keys())  # All nodes start as white
    PARENT = {}  # To track the parent relationships for the spanning tree
    GREY = set()  # Mark grey nodes that have been dominated
    Visited = set()
    YELLOW = set()
    spanning_tree = []

    # Algorithm implementation
    while WHITE - BLACK:  # While there are white nodes left
        # Select a white node u from S that has the maximum number of white nodes in its out-neighbors
        # 这里改了选择选项
        current_layer = min(S1.keys())
        # 选择当前层中白色邻居最多的节点 u
        u_candidates = [x for x in S1[current_layer] if x in WHITE]  # 仅选择白色节点
        if u_candidates:  # 如果有白色节点可选
            u = max(u_candidates, key=lambda x: len([v for v in graph[x] if v in WHITE]))  # 选择白色邻居最多的节点
        # else:
        #     break  # 如果没有可选的白色节点，退出循环

        # Visited.add(u)
        # Color u black and remove it from S
        # 这里改了选择选项
        if len([v for v in graph[u] if v in WHITE - S]) > 0:
            BLACK.add(u)
        else : YELLOW.add(u)

            # print("选择的黑节点", u)
        S1[current_layer].remove(u)
        WHITE.discard(u)
        BLUE.discard(u)
        GREY.discard(u)

        if u != s[0]:
            # Color the parent of u blue if it is grey
            parent_u = PARENT.get(u)

            BLUE.add(parent_u)
            GREY.discard(parent_u)

        # Color all nodes in N+(u) grey

        for v in graph[u]:
            # 这里改了选择选项
            if v in WHITE - S:
                GREY.add(v)
                # Visited.add(v)
                WHITE.discard(v)
                PARENT[v] = u
                spanning_tree.append((u, v))
                # print("2添加父母", spanning_tree)
        k = current_layer
        for v in graph[u]:
            if v not in S:
                # For all white nodes in N+(v), add them to S if not already in S
                for w in graph[v]:
                    if w in WHITE and w not in S:
                        if k + 1 not in S1:
                            S1[k + 1] = set()
                        S1[k + 1].add(w)
                        S.add(w)
                        # Visited.add(w)
                        PARENT[w] = v
                        spanning_tree.append((v, w))  # Add to spanning tree
                        # print("1添加父母",spanning_tree)
                    # Mark v as the parent of its out-neighbors
        if not S1[current_layer]:
            del S1[current_layer]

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
    return BLACK, BLUE, spanning_tree,YELLOW


# BLACK, BLUE, spanning_tree,YELLOW = find_span_tree_3BFS(graph)
# print(find_span_tree_3BFS(graph))

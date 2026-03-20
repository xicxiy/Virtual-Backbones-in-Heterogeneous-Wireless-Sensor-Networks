# Let's define the input graph and implement the algorithm to determine the black and blue nodes,
# as well as the spanning tree from node s=5.

# Define the graph as an adjacency list representation
# graph = {1: [7, 10], 2: [3, 12, 7], 3: [5, 10, 6, 2, 4], 4: [10, 3], 5: [8, 10, 6, 9], 6: [9, 8, 12, 4], 7: [11, 2], 8: [1, 4], 9: [2, 8, 5], 10: [6, 4, 11], 11: [6, 9, 2], 12: [4, 5, 7]}

def find_max_degree_node(graph):
    degree_dict = {node: 0 for node in graph}  # 初始化每个节点的度数为0

    # 计算入度和出度
    for node, neighbors in graph.items():
        degree_dict[node] += len(neighbors)  # 出度
        for neighbor in neighbors:
            degree_dict[neighbor] = degree_dict.get(neighbor, 0) + 1  # 入度

    max_degree_node = max(degree_dict, key=degree_dict.get)  # 找到度数最大的节点
    return max_degree_node, degree_dict[max_degree_node]


def find_span_tree1(graph):
    # Initialize variables
    i = 1
    s = find_max_degree_node(graph)  # Root node
    S = {s[0]}
    BLACK = set()
    BLUE = set()
    WHITE = set(graph.keys())  # All nodes start as white
    PARENT = {}  # To track the parent relationships for the spanning tree
    GREY = set()  # Mark grey nodes that have been dominated
    spanning_tree = []

    # Algorithm implementation
    while WHITE - BLACK:  # While there are white nodes left
        white_nodes = [x for x in S if x in WHITE]
        if not white_nodes:
            print("没有符合条件的节点存在于 WHITE 中,graph=", graph)
        # Select a white node u from S that has the maximum number of white nodes in its out-neighbors
        u = max([x for x in S if x in WHITE], key=lambda x: len([v for v in graph[x] if v in WHITE]))
        # print("选择的黑节点",u)
        # Color u black and remove it from S
        BLACK.add(u)
        S.remove(u)
        WHITE.discard(u)
        BLUE.discard(u)
        GREY.discard(u)

        if u != s:
            # Color the parent of u blue if it is grey
            parent_u = PARENT.get(u)
            if parent_u in GREY:
                BLUE.add(parent_u)
                GREY.discard(parent_u)

        # Color all nodes in N+(u) grey
        for v in graph[u]:
            if v in WHITE:
                GREY.add(v)
                WHITE.discard(v)
                PARENT[v] = u
                spanning_tree.append((u, v))
                # print("2添加父母", spanning_tree)

        for v in graph[u]:

            # For all white nodes in N+(v), add them to S if not already in S
            for w in graph[v]:
                if w in WHITE and w not in S:
                    S.add(w)
                    PARENT[w] = v
                    spanning_tree.append((v, w))  # Add to spanning tree
                    # print("1添加父母",spanning_tree)
                # Mark v as the parent of its out-neighbors

        # print("地",i)
        # i=i+1
        # print("黑",BLACK)
        # print("灰",GREY)
        # print("白",WHITE)
        # print("蓝",BLUE)
        # print("S",S)
    # Output the result
    # print("输出",BLACK)
    # print(BLUE)
    # print(spanning_tree)
    return BLACK, BLUE, spanning_tree
# graph={1: [2,8,10], 2: [8], 3: [6, 7], 4: [5, 10], 5: [10, 9], 6: [3, 9,7], 7: [3, 6], 8: [1, 4, 10], 9: [5, 6,10], 10: [8, 4, 9]}

# graph={1: [8], 2: [1], 3: [6, 7], 4: [5, 8, 10], 5: [4, 9], 6: [3, 9,7], 7: [3, 6], 8: [1, 2, 10], 9: [5, 6,10], 10: [1, 4, 5, 8, 9]}
# black,blue,span=find_span_tree1(graph)
# print(black)
# print(blue)
# print(span)

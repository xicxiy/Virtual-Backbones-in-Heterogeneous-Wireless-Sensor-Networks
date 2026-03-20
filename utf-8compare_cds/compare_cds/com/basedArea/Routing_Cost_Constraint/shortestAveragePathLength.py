import itertools
import networkx as nx

# 定义图
# graph = {
#     1: [2, 6],
#     2: [1],
#     3: [4, 5, 6, 8, 10],
#     4: [3, 5],
#     5: [4, 7],
#     6: [1, 3, 5, 7, 8],
#     7: [5, 6],
#     8: [9],
#     9: [8, 10],
#     10: [3]
# }

def shortest_Average_Path_Length(graph, D):
    # 将图转换为 NetworkX 图对象
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # 获取图中所有的节点对
    node_pairs = list(itertools.combinations(graph.keys(), 2))

    # 累加最短路径长度
    total_path_length = 0
    valid_paths_count = 0

    # 对每个节点对计算最短路径
    for u, v in node_pairs:
        if nx.has_path(G, u, v):
            path_length = nx.shortest_path_length(G, u, v)
            total_path_length += path_length
            valid_paths_count += 1
    total_path_length / valid_paths_count if valid_paths_count > 0 else float('inf')# 计算平均值


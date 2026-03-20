import itertools
import networkx as nx

# 定义图
graph = {
    1: [2, 9],
    2: [1,7],
    3: [4, 7],
    4: [3, 5],
    5: [4, 6,13],
    6: [5, 7],
    7: [2,3,6,8,11,12],
    8: [9,7],
    9: [1,8, 10],
    10: [9,11],
    11:[10,7],
    12:[7,13],
    13:[12,5]
}

# 允许的中间节点集合 D
D = {2,3,4,7,11,12,10}


def average_Path_Length(graph, D):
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

    # 对每个节点对计算最短路径（中间节点限制在 D 中）
    for u, v in node_pairs:
        # 找路径时，仅允许使用 D 中的节点
        subgraph = G.subgraph(D | {u, v})
        if nx.has_path(subgraph, u, v):
            path_length = nx.shortest_path_length(subgraph, u, v)
            total_path_length += path_length
            valid_paths_count += 1

    # 计算平均值
    return total_path_length / valid_paths_count if valid_paths_count > 0 else float('inf')
# print(average_Path_Length(graph, D))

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


def max_shorest_Path_Length(graph, D):
    # 将图转换为 NetworkX 图对象
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # 获取图中所有的节点对
    node_pairs = list(itertools.combinations(graph.keys(), 2))

    # 记录最短路径长度
    shortest_path_lengths = []

    # 对每个节点对计算最短路径（中间节点限制在 D 中）
    for u, v in node_pairs:
        # 找路径时，仅允许使用 D 中的节点
        subgraph = G.subgraph(D | {u, v})
        if nx.has_path(subgraph, u, v):
            path_length = nx.shortest_path_length(subgraph, u, v)
            shortest_path_lengths.append(path_length)
    return max(shortest_path_lengths) if shortest_path_lengths else float('inf')
# 找到最短的路径长度

# print("最长最短路径长度:", max_shorest_Path_Length(graph, D))
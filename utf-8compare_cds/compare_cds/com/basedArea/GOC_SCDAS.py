from collections import defaultdict, deque
from math import ceil

import networkx as nx

from compare_cds.com.basedArea.basedArea_constructGraph import convert_to_dict_format
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS






# Step 1: 选择度最大的节点作为根节点
def find_root_node(graph):
    in_degree = defaultdict(int)
    out_degree = defaultdict(int)

    # 计算入度和出度
    for node, neighbors in graph.items():
        out_degree[node] += len(neighbors)
        for neighbor in neighbors:
            in_degree[neighbor] += 1

    # 计算总度并选择度最大的节点
    max_degree = -1
    root = None
    for node in graph.keys():
        total_degree = in_degree[node] + out_degree[node]
        if total_degree > max_degree:
            max_degree = total_degree
            root = node
    return root


# Step 2: 层次划分
def bfs_layers(graph, root):
    layers = defaultdict(list)
    visited = set()
    queue = deque([(root, 0)])  # (节点, 层级)

    while queue:
        node, layer = queue.popleft()
        if node not in visited:
            visited.add(node)
            layers[layer].append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append((neighbor, layer + 1))
    return layers


# Step 3: 生成偶数层的极大独立集
# def maximal_independent_set(graph, nodes):
#     independent_set = set()
#     for node in nodes:
#         if all(neighbor not in independent_set for neighbor in graph[node]):
#             independent_set.add(node)
#     return independent_set
def maximal_independent_set(graph, nodes):
    # 根据节点的度进行降序排序
    sorted_nodes = sorted(nodes, key=lambda x: len(graph[x]), reverse=True)

    independent_set = set()
    for node in sorted_nodes:
        # 如果节点与独立集中所有节点都不相连，则可以加入独立集
        if all(neighbor not in independent_set for neighbor in graph[node]):
            independent_set.add(node)
    return independent_set


# 主函数
def GOC_SCDAS(graph):
    root = find_root_node(graph)
    # print(f"根节点: {root}")
    layers = bfs_layers(graph, root)
    # print(f"层次划分: {dict(layers)}")

    # 偶数层独立集
    all_black_nodes = set()
    node_colors = {node: "white" for node in graph}  # 初始化所有节点为白色

    for layer, nodes in layers.items():
        if layer % 2 == 0:  # 偶数层
            subgraph_nodes = nodes
            subgraph = {node: [n for n in graph[node] if n in subgraph_nodes] for node in subgraph_nodes}
            black_nodes = maximal_independent_set(subgraph, subgraph_nodes)
            all_black_nodes.update(black_nodes)
            for node in black_nodes:
                node_colors[node] = "black"

    # print(f"初始黑色节点: {all_black_nodes}")

    # Step 1: 将黑色节点的出边指向的节点染为灰色
    for node in all_black_nodes:
        for neighbor in graph[node]:
            if node_colors[neighbor] == "white":
                node_colors[neighbor] = "gray"

    # Step 2: 处理未染色节点
    while "white" in node_colors.values():
        # 找到未染色的度最大节点
        white_nodes = [node for node, color in node_colors.items() if color == "white"]
        max_degree_node = max(white_nodes, key=lambda x: len(graph[x]))
        node_colors[max_degree_node] = "black"
        all_black_nodes.add(max_degree_node)

        # 将其出边指向的未染色节点染为灰色
        for neighbor in graph[max_degree_node]:
            if node_colors[neighbor] == "white":
                node_colors[neighbor] = "gray"

    # print(f"所有节点染色完成: {node_colors}")

    # Step 3: 处理 BFS 树的层次规则
    k = max(layers.keys())  # 最远距离
    p = ceil(k / 2)  # 向上取整
    # print(f"BFS树最远距离 k={k}, p={p}")

    for q in range(1, p + 1):
        layer_2q = layers.get(2 * q, [])
        # print("当前层数",2*q)
        for x in layer_2q:
            if node_colors[x] != "black":  # 限制 x 必须是黑色节点
                continue
            # 找到 x 在 2q-1 层的度最大父节点
            # print("当前黑色节点",x)
            parent_layer = layers.get(2 * q - 1, [])
            parents = [parent for parent in parent_layer if x in graph[parent]]
            # print(x,"的所有父节点",parents)
            if parents:
                max_parent = max(parents, key=lambda node: len(graph[node]))
                if node_colors[max_parent] != "black":
                    node_colors[max_parent] = "black"
                    all_black_nodes.add(max_parent)

            # 找到 max_parent 在 2q-2 层的度最大父节点
            grandparent_layer = layers.get(2 * q - 2, [])
            grandparents = [gp for gp in grandparent_layer if max_parent in graph[gp]]
            if grandparents:
                max_grandparent = max(grandparents, key=lambda node: len(graph[node]))
                if node_colors[max_grandparent] != "black":
                    node_colors[max_grandparent] = "black"
                    all_black_nodes.add(max_grandparent)
        layer_2q_1 = layers.get(2 * q - 1, [])
        for x in layer_2q_1:
            if node_colors[x] != "black":  # 限制 x 必须是黑色节点
                continue
            # 找到 x 在 2q-2 层的度最大父节点
            parent_layer = layers.get(2 * q - 2, [])
            parents = [parent for parent in parent_layer if x in graph[parent]]
            if parents:
                max_parent = max(parents, key=lambda node: len(graph[node]))
                if node_colors[max_parent] != "black":
                    node_colors[max_parent] = "black"
                    all_black_nodes.add(max_parent)

    # print(f"最终黑色节点集合: {all_black_nodes}")
    # print(f"最终节点染色: {node_colors}")
    return all_black_nodes

# 调用处理函数
# process_graph_with_coloring(G)
# GOC_SCDAS(G)

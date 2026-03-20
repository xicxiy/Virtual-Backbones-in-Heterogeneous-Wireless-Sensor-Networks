from collections import defaultdict, deque


# 计算强连通分量的辅助函数

def is_strongly_connected(subgraph, D):
    """
    Check if the subgraph induced by D is strongly connected.
    """

    def bfs(start, graph, visited):
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    # 从任意节点出发，遍历 subgraph 看能否访问到所有其他节点
    start_node = next(iter(D))
    visited_from_start = set([start_node])
    bfs(start_node, subgraph, visited_from_start)

    # 如果不是所有节点都被访问，说明不连通
    if len(visited_from_start) != len(D):
        return False

    # 构造反向图，检查从所有其他节点能否访问到 start_node
    reversed_subgraph = defaultdict(list)
    for u in subgraph:
        for v in subgraph[u]:
            reversed_subgraph[v].append(u)

    visited_from_reverse = set([start_node])
    bfs(start_node, reversed_subgraph, visited_from_reverse)

    return len(visited_from_reverse) == len(D)


# 检查 D 是否为连通控制集
def is_connected_dominating_set(graph, D):
    # 构造子图 G[D]
    subgraph_D = {node: [neighbor for neighbor in graph[node] if neighbor in D] for node in D}
    # print(subgraph_D)
    # 检查子图 G[D] 的强连通性
    if not is_strongly_connected(subgraph_D,D):
        print("不连通")
        return False

    # 构造反向图，用于入边检查
    reversed_graph = defaultdict(list)
    for node in graph:
        for neighbor in graph[node]:
            reversed_graph[neighbor].append(node)

    # 检查 G\D 中的每个节点
    for node in graph:
        if node not in D:
            # 检查出边是否有指向 D 中的节点
            has_outgoing_to_D = any(neighbor in D for neighbor in graph[node])

            # 检查入边是否有来自 D 中的节点
            has_incoming_from_D = any(neighbor in D for neighbor in reversed_graph[node])

            if not (has_outgoing_to_D and has_incoming_from_D):
                return False

    return True


# 示例图和控制集 D
# graph = {1: [4], 2: [7, 13, 23, 44], 3: [6, 10, 15, 17, 29, 41, 45], 4: [1, 29], 5: [13, 19, 27, 40, 42, 48], 6: [3, 10, 15, 17, 28, 29, 35, 41, 45], 7: [2, 18, 20, 34, 46], 8: [42], 9: [25, 34, 35, 49], 10: [3, 6, 15, 17, 28, 29, 35, 41, 45], 11: [21, 30], 12: [25, 28, 49], 13: [2, 5, 19, 23, 27, 40, 44, 48], 14: [21, 30, 46], 15: [3, 6, 10, 17, 28, 41], 16: [26, 39], 17: [3, 6, 10, 15, 29, 41], 18: [7, 20, 33, 46], 19: [5, 13, 27, 40, 42, 44, 48], 20: [7, 18, 22, 38, 50], 21: [11, 14, 30, 32, 33], 22: [20, 26, 38, 50], 23: [2, 13, 24, 36, 44], 24: [23, 36, 44], 25: [9, 12, 49], 26: [16, 22, 38, 39, 50], 27: [5, 13, 19, 40, 42, 48, 49], 28: [6, 10, 12, 15, 41, 45], 29: [3, 4, 6, 10, 17, 41, 45], 30: [11, 14, 21, 32, 33, 46], 31: [32, 33, 43, 47], 32: [21, 30, 31, 33, 43, 46], 33: [18, 21, 30, 31, 32, 43, 46], 34: [7, 9, 35], 35: [6, 9, 10, 34, 45], 36: [23, 24, 44], 37: [47], 38: [20, 22, 26, 50], 39: [16, 26], 40: [5, 13, 19, 27, 42, 44, 48], 41: [3, 6, 10, 15, 17, 28, 29, 45], 42: [5, 8, 19, 27, 40, 48], 43: [31, 32, 33, 47], 44: [2, 13, 19, 23, 24, 36, 40], 45: [3, 6, 10, 28, 29, 35, 41], 46: [7, 14, 18, 30, 32, 33], 47: [31, 37, 43], 48: [5, 13, 19, 27, 40, 42, 49], 49: [9, 12, 25, 27, 48], 50: [20, 22, 26, 38]}
#
# D = {1, 2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 24, 26, 28, 29, 31, 34, 35, 37, 42, 46, 47, 49}

# graph = {
#     1: [10], 2: [6, 7, 10], 3: [8], 4: [2, 6, 10], 5: [7, 8, 9,3],
#     6: [2, 4, 10], 7: [2, 5, 9, 10], 8: [3, 5], 9: [1, 5, 7, 10],
#     10: [1, 2, 4, 6, 7, 9]
# }
# D = {10, 5, 3, 8, 7}
# 判断 D 是否为连通控制集
# print("D 是否为连通控制集:", is_connected_dominating_set(graph, D))

# 整数规划： 29 {1, 2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 24, 26, 28, 29, 31, 34, 35, 37, 42, 46, 47, 49}
# 贪心 34 {1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 33, 34, 35, 37, 42, 46, 47, 49}
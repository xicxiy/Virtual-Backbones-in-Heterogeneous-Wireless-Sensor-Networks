from collections import defaultdict, deque

from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS


# def bfs_paths(graph, start, end, max_length):
#     """找到从start到end的路径，路径长度小于等于max_length"""
#     queue = deque([(start, [start])])
#     paths = []
#     while queue:
#         node, path = queue.popleft()
#
#         if len(path) - 1 > max_length:
#             continue
#
#         if node == end and 2 <= len(path) - 1 <= max_length:
#
#             paths.append(path[1:-1])  # 不包括start和end，仅记录中间节点
#             continue
#
#         for neighbor in graph[node]:
#             if neighbor not in path:  # 避免环路
#                 queue.append((neighbor, path + [neighbor]))
#
#     return paths
#
#
# def generate_demand_table(graph, control_set, max_length=3):
#     """生成控制集中所有节点对的路径需求表"""
#     demand_table = defaultdict(list)
#     control_nodes = list(control_set)
#
#     for i in range(len(control_nodes)):
#         for j in range(len(control_nodes)):
#             if i != j and control_nodes[j] not in graph[control_nodes[i]]:
#                 d1, d2 = control_nodes[i], control_nodes[j]
#                 paths = bfs_paths(graph, d1, d2, max_length)
#                 if paths:
#                     demand_table[(d1, d2)].extend(paths)
#
#     return demand_table



from collections import defaultdict, deque

def bfs_limited_paths(graph, start, max_length):
    """找到从 start 出发，长度为 2 或 3 的所有路径，仅保留中间节点"""
    queue = deque([(start, [start])])
    paths = defaultdict(list)

    while queue:
        node, path = queue.popleft()

        # 只处理长度为 2 或 3 的路径
        if 2 <= len(path) - 1 <= max_length:
            trimmed_path = path[1:-1]  # 仅存储中间节点
            paths[path[-1]].append(trimmed_path)

        if len(path) - 1 >= max_length:  # 超出长度限制，剪枝
            continue

        for neighbor in graph[node]:
            if neighbor not in path:  # 避免环路
                queue.append((neighbor, path + [neighbor]))

    return paths

def generate_demand_table(graph, control_set, max_length=3):
    """生成控制集中距离为 2 或 3 的节点对路径需求表，仅存储路径中间节点"""
    demand_table = defaultdict(list)
    control_nodes = list(control_set)

    for node in control_nodes:
        # 获取从 node 出发的长度为 2 或 3 的路径
        limited_paths = bfs_limited_paths(graph, node, max_length)

        # 遍历这些路径，生成需求表
        for end_node, paths in limited_paths.items():
            if end_node in control_set and end_node != node and end_node not in graph[node]:
                demand_table[(node, end_node)].extend(paths)

    return demand_table

# def select_path_with_highest_priority(demand_table):
#     """选择 P(S)/|S| 最大的路径"""
#     max_priority = 0
#     best_path = None
#
#     for (d1, d2), paths in demand_table.items():
#         for path in paths:
#             path_length = len(path)
#             if path_length == 0:  # 忽略没有中间节点的路径
#                 continue
#
#             path_count = sum(
#                 1 for pair in demand_table
#                 if path in demand_table[pair] or path[::-1] in demand_table[pair]
#             )
#
#             priority = path_count / path_length
#
#             if priority > max_priority:
#                 max_priority = priority
#                 best_path = path
#
#     return best_path

def build_path_index(demand_table):
    """构建路径索引表，记录每条路径在哪些节点对中出现"""
    path_index = defaultdict(set)  # 路径 -> 节点对集合
    for (d1, d2), paths in demand_table.items():
        for path in paths:
            sorted_path = tuple(sorted(path))  # 确保路径方向一致
            path_index[sorted_path].add((d1, d2))
    return path_index

def select_path_with_highest_priority(demand_table):
    """选择 P(S)/|S| 最大的路径（优化版）"""
    # 构建路径索引表
    path_index = build_path_index(demand_table)

    max_priority = 0
    best_path = None

    for (d1, d2), paths in demand_table.items():
        for path in paths:
            path_length = len(path)
            if path_length == 0:  # 忽略没有中间节点的路径
                continue

            sorted_path = tuple(sorted(path))  # 确保路径方向一致
            path_count = len(path_index[sorted_path])  # 查询需求频率

            priority = path_count / path_length

            if priority > max_priority:
                max_priority = priority
                best_path = path

    return best_path


def minimize_extension_set(graph, control_set, max_length=3):
    """通过选择最大优先级路径生成最小扩展集合"""
    demand_table = generate_demand_table(graph, control_set, max_length)
    # print("构造完成")

    extension_set = set()

    while demand_table:
        # 选择优先级最高的路径
        # print("路径需求表：")
        # for (d1, d2), paths in demand_table.items():
        #     print(f"节点对 {(d1, d2)} 的路径需求: {paths}")
        best_path = select_path_with_highest_priority(demand_table)
        # print("当前最佳路径", best_path)
        # 将路径中的节点添加到扩展集合
        extension_set.update(best_path)

        # 收集需要删除的节点对
        to_remove = [pair for pair in demand_table if best_path in demand_table[pair]]
        to_remove2 = [pair for pair in demand_table if best_path[::-1] in demand_table[pair]]
        # 从需求表中移除已满足的节点对
        for pair in to_remove:
            del demand_table[pair]
        for pair in to_remove2:
            if pair in demand_table:
                del demand_table[pair]

        # 更新剩余路径，将路径中的已扩展节点移除
        updated_demand_table = defaultdict(list)
        for (d1, d2), paths in demand_table.items():
            new_paths = []
            for path in paths:
                new_path = [node for node in path if node not in extension_set]
                if new_path:
                    new_paths.append(new_path)
            if new_paths:
                updated_demand_table[(d1, d2)] = new_paths

        demand_table = updated_demand_table
    # print(extension_set)
    return extension_set



graph = {
    1: [8],
    2: [1],
    3: [6, 7],
    4: [8, 10, 5],
    5: [4, 9],
    6: [3, 7, 9],
    7: [3, 6],
    8: [2, 1, 10],
    9: [6, 10, 5],
    10: [1, 5, 9,8,4]
}
re_graph = {1: [8, 2, 10], 8: [1, 4, 10], 2: [8], 3: [6, 7], 6: [3, 7, 9], 7: [3, 6], 4: [10, 5], 10: [8, 4, 9], 5: [4, 10, 9], 9: [6, 10, 5]}

# graph={1: [2, 9], 2: [1, 6, 7], 3: [5, 8], 4: [5, 6, 9, 10], 5: [3, 4, 10], 6: [2, 4, 7, 9], 7: [2, 6], 8: [3], 9: [1, 2, 4, 6, 7], 10: [5]}
control_set={1, 4, 6, 8, 9, 10}
# 测试代码
# graph = {
#     1: [10], 2: [6, 7, 10], 3: [8], 4: [2, 6, 10], 5: [7, 8, 9,3],
#     6: [2, 4, 10], 7: [2, 5, 9, 10], 8: [3, 5], 9: [1, 5, 7, 10],
#     10: [1, 2, 4, 6, 7, 9]
# }
# control_set = {10, 5, 3}
# graph = {1: [4, 5, 8, 19, 20, 21, 25, 36, 38, 41, 49, 51, 53, 57, 59], 2: [3, 8, 11, 13, 14, 16, 18, 19, 22, 26, 30, 35, 41, 50, 56, 58], 3: [2, 8, 13, 14, 16, 18, 19, 22, 31, 35, 50, 56], 4: [1, 20, 21, 24, 25, 27, 34, 36, 37, 38, 43, 47, 51, 53, 57, 59], 5: [1, 8, 14, 19, 36, 38, 41, 42, 44, 49, 51, 53, 57, 59], 6: [27, 43, 54, 60], 7: [9, 17, 28, 31, 33, 36, 42, 44, 49, 55, 57, 59], 8: [1, 2, 5, 10, 14, 19, 35, 38, 41, 53, 58], 9: [7, 17, 28, 31, 33, 42, 44, 49, 55, 59], 10: [8, 11, 12, 15, 20, 23, 25, 32, 38, 39, 41, 47, 51, 52, 53, 58], 11: [2, 8, 10, 12, 15, 16, 26, 30, 35, 58], 12: [10, 15, 23, 29, 32, 39, 40, 52], 13: [2, 3, 16, 18, 22, 26, 30, 35, 50, 56], 14: [2, 3, 5, 8, 13, 16, 18, 19, 31, 35, 41, 42, 44, 56], 15: [10, 11, 12, 20, 23, 29, 32, 39, 40, 47, 52, 53, 58], 16: [2, 3, 13, 14, 18, 22, 26, 30, 35, 50, 56, 58], 17: [7, 9, 28, 31, 33, 42, 44, 49, 55, 59], 18: [2, 3, 13, 14, 16, 19, 22, 26, 30, 35, 50, 56], 19: [3, 5, 8, 14, 18, 31, 35, 41, 42, 44, 56], 20: [10, 15, 23, 25, 38, 46, 47, 51, 52, 53], 21: [1, 4, 24, 25, 34, 36, 37, 38, 45, 49, 51, 57, 59], 22: [2, 3, 13, 16, 18, 35, 50, 56], 23: [10, 12, 15, 20, 29, 32, 39, 40, 47, 52], 24: [4, 21, 36, 37, 45, 57, 59], 25: [1, 4, 20, 27, 34, 38, 43, 46, 47, 51, 53], 26: [2, 11, 13, 16, 18, 30, 35, 50, 56, 58], 27: [6, 25, 34, 43, 46, 47, 48, 54, 60], 28: [7, 9, 17, 31, 33, 36, 42, 44, 45, 49, 55, 57, 59], 29: [12, 15, 23, 32, 39, 40, 52], 30: [2, 8, 11, 13, 16, 18, 26, 35, 50, 56, 58], 31: [7, 9, 14, 17, 19, 28, 33, 42, 44, 49], 32: [10, 12, 15, 23, 29, 39, 40, 52], 33: [7, 9, 17, 28, 31, 42, 44, 49, 55], 34: [4, 20, 21, 25, 27, 37, 43, 46, 47, 48, 51, 53, 54, 60], 35: [2, 3, 8, 11, 13, 14, 16, 18, 19, 22, 26, 30, 41, 50, 56, 58], 36: [1, 4, 7, 21, 24, 28, 37, 45, 49, 55, 57, 59], 37: [4, 21, 24, 34, 36, 45, 54, 57, 60], 38: [1, 4, 5, 8, 10, 19, 20, 25, 41, 51, 53, 57], 39: [10, 12, 15, 23, 29, 32, 40, 52], 40: [12, 15, 23, 29, 32, 39, 52], 41: [1, 2, 5, 8, 10, 14, 19, 20, 25, 35, 38, 51, 53, 58], 42: [5, 7, 9, 14, 17, 19, 28, 31, 33, 44, 49, 55], 43: [6, 25, 27, 34, 46, 47, 48], 44: [5, 7, 9, 14, 17, 19, 28, 31, 33, 36, 42, 49, 55, 57, 59], 45: [21, 24, 36, 37, 55, 57, 59], 46: [20, 25, 27, 34, 43, 47, 48, 51], 47: [10, 20, 23, 25, 27, 34, 43, 46, 48, 51, 52, 53], 48: [25, 27, 34, 43, 46, 47], 49: [1, 5, 7, 9, 17, 19, 21, 28, 31, 33, 36, 42, 44, 55, 57, 59], 50: [2, 3, 13, 16, 18, 22, 26, 30, 35, 56], 51: [1, 4, 10, 20, 25, 34, 38, 41, 46, 47, 53], 52: [10, 12, 15, 20, 23, 29, 32, 39, 40, 47], 53: [1, 4, 5, 8, 10, 15, 20, 25, 34, 38, 41, 47, 51], 54: [6, 27, 34, 37, 60], 55: [7, 9, 17, 28, 33, 36, 42, 44, 45, 49, 57, 59], 56: [2, 3, 8, 13, 14, 16, 18, 19, 22, 26, 30, 35, 50], 57: [1, 4, 5, 7, 21, 24, 28, 34, 36, 37, 38, 41, 44, 45, 49, 51, 55, 59], 58: [2, 8, 10, 11, 15, 16, 26, 30, 35, 41], 59: [1, 4, 5, 7, 9, 17, 21, 24, 28, 36, 37, 42, 44, 45, 49, 55, 57], 60: [6, 37, 54]}
#
#
# control_set = {1, 2, 4, 5, 6, 8, 9, 10, 12, 14, 15, 17, 19, 20, 23, 24, 25, 27, 29, 31, 33, 34, 35, 37, 38, 40, 42, 43, 44, 45, 46, 47, 48, 49, 51, 52, 53, 54, 57, 58, 60}

# minimal_control_set = minimize_extension_set(graph, control_set)
# print("最小扩展集合:", minimal_control_set)
# graph, reverse_graphs = generate_connected_directed_graph(200, 100, 25, 30)
# print(graph)
# # 生成过去已有算法的 SCDAS
# BLACK1, BLUE1, spanning_tree1, YELLOW1 = find_span_tree_3BFS(graph)
# re_BLACK1, re_BLUE1, re_spanning_tree1, re_YELLOW1 = find_span_tree_3BFS(reverse_graphs)
#
# BLACK1.update(re_BLACK1)
# YELLOW1.update(re_YELLOW1)
# YELLOW1.update(BLACK1)
# control_set = YELLOW1
# print(control_set)
# graph={1: [3, 9, 11, 12, 13, 37, 38, 42, 51, 54, 64], 2: [5, 6, 7, 8, 17, 18, 20, 27, 28, 30, 52, 57, 60, 63, 66], 3: [1, 9, 11, 13, 37, 38, 64], 4: [12, 14, 19, 23, 33, 40, 43, 47, 54, 59, 70], 5: [2, 7, 8, 17, 18, 23, 24, 26, 28, 30, 31, 49, 52, 53, 57, 60, 66, 69], 6: [2, 7, 8, 10, 15, 16, 17, 18, 20, 25, 29, 45, 46, 48, 52, 57, 60, 61, 65, 66], 7: [2, 5, 6, 8, 17, 20, 23, 24, 26, 28, 31, 46, 49, 53, 57, 60, 65, 66, 69], 8: [2, 5, 6, 7, 17, 18, 20, 27, 28, 30, 52, 53, 57, 60, 63, 66], 9: [1, 3, 11, 12, 13, 37, 38, 51, 54, 64], 10: [6, 15, 16, 17, 18, 20, 21, 22, 25, 29, 32, 34, 45, 46, 48, 52, 56, 60, 61, 62], 11: [1, 3, 9, 13, 37, 38, 51, 54, 64], 12: [1, 4, 9, 13, 37, 43, 51, 54, 64, 65], 13: [1, 3, 9, 11, 12, 37, 38, 43, 51, 54, 64], 14: [4, 19, 23, 24, 31, 36, 40, 47, 49, 53, 55, 58, 59, 67, 68, 69, 70], 15: [6, 10, 16, 18, 20, 21, 22, 25, 29, 32, 34, 35, 45, 46, 48, 50, 52, 56, 61, 62], 16: [6, 10, 15, 18, 20, 21, 22, 25, 29, 32, 34, 35, 42, 45, 46, 48, 50, 56, 61, 65], 17: [2, 5, 6, 7, 8, 10, 18, 20, 27, 29, 46, 52, 57, 60, 63, 66], 18: [2, 6, 8, 10, 15, 17, 20, 25, 27, 29, 46, 52, 57, 60, 62, 63], 19: [4, 12, 14, 23, 24, 31, 33, 40, 43, 47, 59, 67, 70], 20: [2, 6, 7, 8, 10, 15, 16, 17, 18, 25, 29, 45, 46, 48, 52, 57, 60, 61, 65, 66], 21: [10, 15, 16, 22, 25, 29, 32, 34, 35, 39, 44, 48, 50, 56, 61, 62], 22: [10, 15, 16, 21, 29, 32, 35, 42, 45, 46, 48, 50, 51, 56, 61], 23: [7, 14, 19, 24, 31, 40, 47, 49, 53, 65, 66, 67, 68, 69, 70], 24: [5, 6, 7, 8, 14, 19, 23, 31, 40, 46, 47, 49, 53, 60, 65, 66, 67, 69], 25: [6, 10, 15, 16, 17, 18, 20, 21, 29, 32, 34, 35, 46, 48, 50, 52, 56, 61, 62], 26: [5, 7, 28, 49, 53, 68, 69], 27: [2, 8, 17, 18, 30, 41, 52, 57, 60, 63], 28: [2, 5, 7, 8, 26, 30, 49, 53], 29: [6, 10, 15, 16, 17, 18, 20, 21, 22, 25, 32, 34, 35, 45, 46, 48, 56, 61, 62], 30: [2, 5, 8, 27, 28, 41, 57, 63], 31: [4, 5, 7, 8, 14, 19, 23, 24, 26, 40, 46, 47, 49, 53, 60, 65, 66, 67, 68, 69, 70], 32: [6, 10, 15, 16, 21, 22, 29, 34, 35, 42, 45, 46, 48, 50, 51, 56, 61], 33: [4, 19, 40, 43, 59, 70], 34: [6, 10, 15, 16, 18, 20, 21, 22, 25, 29, 32, 35, 39, 48, 50, 56, 61, 62], 35: [15, 16, 21, 22, 29, 32, 34, 39, 42, 44, 45, 48, 50, 56, 61], 36: [14, 47, 49, 55, 58, 67, 68, 69], 37: [1, 3, 9, 11, 12, 13, 38, 51, 54, 64], 38: [1, 3, 9, 11, 13, 37, 51, 54, 64], 39: [21, 35, 44, 50, 56], 40: [4, 12, 14, 19, 23, 24, 31, 33, 43, 47, 59, 67, 70], 41: [27, 30, 63], 42: [1, 16, 22, 32, 35, 44, 45, 48, 51, 56, 64], 43: [4, 12, 13, 19, 33, 40, 54, 59, 70], 44: [21, 35, 39, 50, 56], 45: [6, 10, 12, 16, 20, 22, 29, 32, 35, 42, 46, 48, 51, 61, 65], 46: [6, 7, 8, 10, 15, 16, 17, 18, 20, 22, 24, 25, 29, 31, 32, 45, 48, 52, 60, 61, 65, 66], 47: [4, 7, 14, 19, 23, 24, 31, 36, 40, 43, 49, 53, 55, 59, 65, 66, 67, 68, 69, 70], 48: [6, 10, 15, 16, 20, 21, 22, 25, 29, 32, 34, 35, 42, 44, 45, 46, 50, 56, 61], 49: [5, 7, 14, 23, 24, 26, 28, 31, 36, 47, 53, 66, 67, 68, 69], 50: [10, 15, 16, 21, 22, 25, 29, 32, 34, 35, 39, 44, 48, 56, 61, 62], 51: [1, 9, 11, 12, 13, 22, 32, 37, 42, 45, 54, 64], 52: [2, 5, 6, 7, 8, 10, 15, 17, 18, 20, 25, 27, 29, 46, 57, 60, 62, 63, 66], 53: [2, 5, 7, 8, 14, 23, 24, 26, 28, 31, 47, 49, 66, 67, 68, 69], 54: [1, 9, 11, 12, 13, 37, 38, 43, 51, 64], 55: [14, 36, 47, 58, 67, 68, 69, 70], 56: [10, 15, 16, 21, 22, 25, 29, 32, 34, 35, 39, 42, 44, 48, 50, 61], 57: [2, 5, 6, 7, 8, 17, 18, 20, 27, 28, 30, 41, 46, 52, 53, 60, 63, 66], 58: [14, 36, 55, 67, 68], 59: [4, 14, 19, 33, 40, 43, 47, 70], 60: [2, 5, 6, 7, 8, 10, 17, 18, 20, 29, 46, 52, 57, 63, 66], 61: [6, 10, 15, 16, 18, 20, 21, 22, 25, 29, 32, 34, 35, 45, 46, 48, 50, 56, 62], 62: [10, 15, 16, 18, 20, 21, 25, 29, 34, 48, 50, 52, 56, 61], 63: [2, 5, 8, 17, 18, 27, 30, 41, 52, 57, 60], 64: [1, 3, 9, 11, 12, 13, 37, 38, 42, 51, 54], 65: [6, 7, 12, 16, 19, 20, 23, 24, 29, 31, 43, 45, 46, 47, 51, 54, 66], 66: [2, 5, 6, 7, 8, 17, 20, 23, 24, 31, 46, 49, 53, 57, 60, 65, 69], 67: [14, 19, 23, 24, 31, 36, 40, 47, 49, 53, 55, 58, 68, 69, 70], 68: [14, 23, 26, 36, 47, 49, 53, 55, 58, 67, 69], 69: [5, 7, 14, 23, 24, 26, 31, 36, 47, 49, 53, 66, 67, 68], 70: [4, 14, 19, 23, 24, 31, 33, 40, 43, 47, 55, 59, 67, 69]}
# control_set={2, 3, 4, 5, 8, 11, 12, 14, 19, 21, 23, 26, 27, 28, 30, 33, 34, 35, 38, 40, 42, 43, 44, 46, 47, 49, 50, 51, 53, 54, 56, 57, 62, 63, 67, 68, 69, 70}
# minimal_control_set = minimize_extension_set(graph, control_set)
# print("最小扩展集合:", minimal_control_set)
from pulp import LpProblem, LpMinimize, LpVariable, lpSum, LpBinary, LpStatus
from collections import defaultdict, deque


def bfs_paths(graph, start, end, max_length):
    """找到从start到end的路径，路径长度小于等于max_length"""
    queue = deque([(start, [start])])
    paths = []

    while queue:
        node, path = queue.popleft()

        if len(path) - 1 > max_length:
            continue

        if node == end and 2 <= len(path) - 1 <= max_length:
            paths.append(path[1:-1])  # 不包括start和end，仅记录中间节点
            continue

        for neighbor in graph[node]:
            if neighbor not in path:  # 避免环路
                queue.append((neighbor, path + [neighbor]))

    return paths


def generate_demand_table(graph, control_set, max_length=3):
    """生成控制集中所有节点对的路径需求表"""
    demand_table = defaultdict(list)
    control_nodes = list(control_set)
    unmet_demand = []

    for i in range(len(control_nodes)):
        for j in range(len(control_nodes)):
            if i != j and control_nodes[j] not in graph[control_nodes[i]]:
                d1, d2 = control_nodes[i], control_nodes[j]
                paths = bfs_paths(graph, d1, d2, max_length)
                if paths:
                    demand_table[(d1, d2)].extend(paths)
                else:
                    unmet_demand.append((d1, d2))  # 记录无法满足的节点对

    return demand_table, unmet_demand


def solve_optimization(graph, control_set,extend_set):
    """整数规划求解最小扩展集合"""
    # 生成需求表
    demand_table, unmet_demand = generate_demand_table(graph, control_set)

    # print("路径需求表：")
    # for (d1, d2), paths in demand_table.items():
    #     print(f"节点对 {(d1, d2)} 的路径需求: {paths}")
    control_set.update(extend_set)
    for (d1, d2), paths in demand_table.items():
        for path in paths:
            if all(node in control_set for node in path):
                break
        else:
            # 如果内层循环没有通过 break 跳出，说明没有符合条件的路径
            print(f"节点对 {(d1, d2)} 没有此类路径")


# 使用 graph, control_set 和 extend_set 调用函数
graph ={1: [2, 8, 14, 32, 34, 43, 45, 53, 58], 2: [1, 8, 10, 13, 28, 32, 34, 43, 45, 53, 58], 3: [4, 6, 17, 37, 40, 57, 59], 4: [3, 6, 17, 37, 59], 5: [15, 16, 20, 24, 42, 44, 49], 6: [3, 4, 17, 37, 48], 7: [14, 18, 19, 30, 38, 53], 8: [1, 2, 9, 34, 35, 43, 45, 47, 58], 9: [8, 31, 35, 47, 52], 10: [2, 13, 25, 28, 32, 41, 42, 45, 51, 53], 11: [18, 20, 38, 44], 12: [22, 33, 39, 50, 56], 13: [2, 10, 20, 28, 32, 42, 53], 14: [1, 7, 18, 19, 26, 30, 43, 53, 58], 15: [5, 16, 20, 24, 44, 49], 16: [5, 15, 20, 24, 44, 49], 17: [3, 4, 6, 37, 48], 18: [7, 11, 14, 19, 30, 38, 53], 19: [7, 14, 18, 30, 38, 53], 20: [5, 11, 13, 15, 16, 42, 44, 53], 21: [23, 26, 36, 55, 60], 22: [12, 39, 56], 23: [21, 26, 55, 60], 24: [5, 15, 16, 44, 49], 25: [10, 28, 41, 51], 26: [14, 21, 23, 30, 43, 55, 58, 60], 27: [29], 28: [2, 10, 13, 25, 32, 41, 42, 45, 51], 29: [27, 46, 54], 30: [7, 14, 18, 19, 26, 38, 43, 53, 58], 31: [9, 33, 35, 47, 50, 52], 32: [1, 2, 10, 13, 28, 42, 43, 45, 53], 33: [12, 31, 50], 34: [1, 2, 8, 45, 54], 35: [8, 9, 31, 47, 52], 36: [21, 55], 37: [3, 4, 6, 17, 48], 38: [7, 11, 18, 19, 30], 39: [12, 22, 56], 40: [3, 57, 59], 41: [10, 25, 28, 48, 51], 42: [5, 10, 13, 20, 28, 32, 53], 43: [1, 2, 8, 14, 26, 30, 32, 45, 53, 58], 44: [5, 11, 15, 16, 20, 24, 49], 45: [1, 2, 8, 10, 28, 32, 34, 43, 58], 46: [29, 54, 57], 47: [8, 9, 31, 35, 52], 48: [6, 17, 37, 41], 49: [5, 15, 16, 24, 44], 50: [12, 31, 33, 56], 51: [10, 25, 28, 41], 52: [9, 31, 35, 47], 53: [1, 2, 7, 10, 13, 14, 18, 19, 20, 30, 32, 42, 43, 58], 54: [29, 34, 46], 55: [21, 23, 26, 36, 60], 56: [12, 22, 39, 50], 57: [3, 40, 46, 59], 58: [1, 2, 8, 14, 26, 30, 43, 45, 53], 59: [3, 4, 40, 57], 60: [21, 23, 26, 55]}


control_set = {5, 6, 8, 11, 12, 15, 16, 17, 25, 26, 28, 29, 31, 34, 36, 37, 38, 40, 41, 44, 45, 46, 51, 52, 53, 56, 57, 59}
extend_set = {2, 3, 8, 10, 11, 20, 21, 30, 31, 34, 38, 41, 42, 46, 47, 48, 50, 54, 57, 58}

solve_optimization(graph, control_set,extend_set)

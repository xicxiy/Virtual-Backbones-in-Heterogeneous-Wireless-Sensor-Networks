from collections import deque

# 定义图作为邻接表
graph = {
    5: [6, 9, 8, 1, 3, 4],
    6: [5, 2, 10, 7],
    1: [8, 4, 2],
    2: [1, 5, 6,13,14],
    3: [2, 5, 7],
    4: [5, 9],
    7: [6, 2, 10],
    8: [9, 1, 5, 10,11],
    9: [10, 5, 4],
    10: [7, 6],
    11:[8,12],
    12:[],
    13:[12],
    14:[]

}


def find_max_degree_node(graph):
    degree_dict = {node: 0 for node in graph}  # 初始化每个节点的度数为0

    # 计算入度和出度
    for node, neighbors in graph.items():
        degree_dict[node] += len(neighbors)  # 出度
        for neighbor in neighbors:
            degree_dict[neighbor] = degree_dict.get(neighbor, 0) + 1  # 入度

    max_degree_node = max(degree_dict, key=degree_dict.get)  # 找到度数最大的节点
    return max_degree_node


def bfs_spanning_tree_with_black_and_blue(graph):
    # 初始化变量
    root = find_max_degree_node(graph)  # 选择度数最大的节点作为根节点
    queue = deque([(root, 1)])  # 队列，保存节点和其层数，初始节点为第一层
    visited = {root}  # 记录已访问的节点
    parent = {}  # 记录生成树中的父节点关系
    spanning_tree = []  # 生成树
    BLACK = set()  # 记录奇数层且非叶子节点
    BLUE = set()  # 记录 BLACK 节点的父节点

    # 将根节点加入 BLACK，因为它在第一层，且一定不是叶子节点
    BLACK.add(root)

    # 广度优先搜索（BFS）
    while queue:
        u, layer = queue.popleft()  # 取出队列中的第一个节点和它的层数

        # 遍历当前节点的所有邻居
        for v in graph[u]:
            if v not in visited:
                visited.add(v)  # 标记为已访问
                queue.append((v, layer + 1))  # 将未访问的邻居加入队列，层数 +1
                parent[v] = u  # 记录父子关系
                spanning_tree.append((u, v))  # 将边加入生成树

                # 检查是否是奇数层，且不是叶子节点（有未访问的邻居）
                if (layer + 1) % 2 == 1:
                    BLUE.add(u)  # 将父节点 u 加入 BLUE
                    # 判断 v 是否有未访问的邻居，如果有，则 v 不是叶子节点
                    if any(neighbor not in visited for neighbor in graph[v]):
                        BLACK.add(v)


    return BLACK, BLUE, spanning_tree

# 测试代码
# BLACK, BLUE ,spanning_tree= bfs_spanning_tree_with_black_and_blue(graph)
#
# print("生成树:", spanning_tree)
# print("BLACK 集合 (奇数层且非叶子节点):", BLACK)
# print("BLUE 集合 (BLACK 节点的父节点):", BLUE)

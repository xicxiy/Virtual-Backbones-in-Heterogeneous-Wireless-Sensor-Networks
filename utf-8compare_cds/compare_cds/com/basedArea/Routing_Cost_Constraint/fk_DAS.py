from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy import minimize_extension_set
import networkx as nx


def fk_DAS(graph, D):
    # 创建有向图对象
    G = nx.DiGraph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # Step 1: 计算 d(G)
    all_nodes = list(G.nodes())
    max_ratio = 0

    for u in all_nodes:
        for v in all_nodes:
            if u != v:
                try:
                    dist_uv = nx.shortest_path_length(G, source=u, target=v)
                    dist_vu = nx.shortest_path_length(G, source=v, target=u)
                    ratio = dist_uv / dist_vu if dist_vu != 0 else float('inf')
                    max_ratio = max(max_ratio, ratio)
                except nx.NetworkXNoPath:
                    pass  # 如果不存在路径，跳过

    d_G = max_ratio
    # print(d_G)

    # Step 2: 找到满足条件的路径并确定连接器集合
    connectors = set()

    for u in D:
        for v in D:
            if u != v:
                try:
                    path = nx.shortest_path(G, source=u, target=v)
                    path_length = len(path) - 1  # 路径长度是节点数减 1
                    if path_length <= 3 + 2 * d_G:
                        # 将中间节点加入到 connectors 中（去掉首尾）
                        connectors.update(path[1:-1])
                except nx.NetworkXNoPath:
                    pass

    connectors.update(D)
    return connectors

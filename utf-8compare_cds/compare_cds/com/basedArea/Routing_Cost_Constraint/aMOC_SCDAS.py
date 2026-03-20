from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy import minimize_extension_set
import networkx as nx


def MOC_SCDAS(graph, D):
    # 创建有向图对象
    G = nx.DiGraph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)


    # Step 2: 找到满足条件的路径并确定连接器集合
    connectors = set()

    for u in D:
        for v in D:
            if u != v:
                try:
                    path = nx.shortest_path(G, source=u, target=v)
                    path_length = len(path) - 1  # 路径长度是节点数减 1
                    if path_length <= 4:
                        # 将中间节点加入到 connectors 中（去掉首尾）
                        connectors.update(path[1:-1])
                except nx.NetworkXNoPath:
                    pass

    connectors.update(D)
    return connectors

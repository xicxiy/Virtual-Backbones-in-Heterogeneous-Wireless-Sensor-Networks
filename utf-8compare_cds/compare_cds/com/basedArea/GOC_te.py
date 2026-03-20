from compare_cds.com.basedArea.GOC_SCDAS import GOC_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy_SCDAS import generate_GSCDAS
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS
from compare_cds.com.basedArea.检测UDG中CDS import is_connected_dominating_set
for _ in range(100):
    graph, reverse_graphs = generate_connected_directed_graph(10, 100, 15, 15 * 1.25)
    print(graph)
    print(reverse_graphs)
    BLACK1, BLUE, _, YELLOW1 = find_span_tree_3BFS(graph)
    re_BLACK1, re_BLUE, _, re_YELLOW1 = find_span_tree_3BFS(reverse_graphs)
    BLACK1.update(re_BLACK1)
    BLUE.update(re_BLUE)
    BLACK1.update(BLUE)
    control_set=BLACK1
    print("DAS节点数：",control_set)
    greedy_control_set = generate_GSCDAS(graph, control_set)
    print(greedy_control_set-control_set)

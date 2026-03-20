from compare_cds.com.basedArea.UDG.MIS import maximal_independent_set
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.basedArea.Routing_Cost_Constraint.myIP import solve_optimization
from compare_cds.com.basedArea.检测UDG中CDS import is_connected_dominating_set
from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy import minimize_extension_set

for _ in range(100):
    graph, reverse_graphs = generate_connected_directed_graph(70, 100, 20, 20)

    print("当前图", graph)

    max_independent_set = maximal_independent_set(graph)


    # 若黄色节点取交集后，他们也不属于后续选择的拓展连接点，则可以将其从控制集中去除
    op_control_set = solve_optimization(graph, max_independent_set)

    greedy_control_set = minimize_extension_set(graph, max_independent_set)

    op_control_set.update(max_independent_set)

    greedy_control_set.update(max_independent_set)

    # print("独立集",max_independent_set)
    print("整数规划：", len(op_control_set))

    print("贪心", len(greedy_control_set))
    print("整数规划是否正确", is_connected_dominating_set(graph, op_control_set))
    print("贪心是否正确", is_connected_dominating_set(graph, greedy_control_set))
    print("--------------------------------------------------------------")


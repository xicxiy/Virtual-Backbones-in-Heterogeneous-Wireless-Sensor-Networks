from compare_cds.com.basedArea.Routing_Cost_Constraint.aMOC_SCDAS import MOC_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.fk_DAS import fk_DAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.initial_SCDAS import initial_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy import minimize_extension_set
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.basedArea.t import find_span_tree1
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS


def generate_GSCDAS(graph, control_set):
    greedy_connector = minimize_extension_set(graph, control_set)
    greedy_connector.update(control_set)
    return greedy_connector


graph, reverse_graphs = generate_connected_directed_graph(1000, 316, 20, 20 * 1.75)
existing_SCDAS = initial_SCDAS(graph, reverse_graphs)
# BLACK1, BLUE, _, YELLOW1 = find_span_tree_3BFS(graph)
# re_BLACK1, re_BLUE, _, re_YELLOW1 = find_span_tree_3BFS(reverse_graphs)
# BLUE.update(re_BLUE)
# BLACK1.update(re_BLACK1)
# YELLOW1.update(re_YELLOW1)
# YELLOW1.update(BLACK1)
# BLUE.update(BLACK1)
# control_set = BLUE

BLACK2, BLUE2, _ = find_span_tree1(graph)
re_BLACK2, re_BLUE2, _ = find_span_tree1(reverse_graphs)
BLACK2.update(re_BLACK2)
control_set2 = BLACK2

# BLACK1, _, _ = find_span_tree1(graph)
# re_BLACK1, _, _ = find_span_tree1(reverse_graphs)
    # BLACK1.update(re_BLACK1)
    # control_set=BLACK1
# print(len(control_set))

# op_control_set = MOC_SCDAS(graph, control_set2)
# greedy_control_set = generate_GSCDAS(graph, control_set)
fk_control_set = fk_DAS(graph, control_set2)

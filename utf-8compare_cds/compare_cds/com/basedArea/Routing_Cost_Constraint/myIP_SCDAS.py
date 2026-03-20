from compare_cds.com.basedArea.Routing_Cost_Constraint.myIP import solve_optimization


def generate_IPSCDAS(graph, control_set):
    op_connector = solve_optimization(graph, control_set)
    op_connector.update(control_set)
    return op_connector
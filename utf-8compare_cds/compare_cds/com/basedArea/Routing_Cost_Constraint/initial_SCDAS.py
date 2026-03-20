from compare_cds.com.basedArea.t import find_span_tree1


def initial_SCDAS(graph, reverse_graphs):
    BLACK3, BLUE3, spanning_tree3 = find_span_tree1(graph)
    re_BLACK3, re_BLUE3, re_spanning_tree3 = find_span_tree1(reverse_graphs)
    BLACK3.update(re_BLACK3)
    BLUE3.update(re_BLUE3)
    CDS3 = BLACK3.union(BLUE3)
    return CDS3

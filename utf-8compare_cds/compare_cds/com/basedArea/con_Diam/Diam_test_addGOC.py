from compare_cds.com.BFS import bfs_spanning_tree_with_black_and_blue
from compare_cds.com.basedArea.GOC_SCDAS import GOC_SCDAS

from compare_cds.com.basedArea.Routing_Cost_Constraint.MPRL import max_shorest_Path_Length
from compare_cds.com.basedArea.UDG.isCDS import is_cds
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.cul_treeHeight import build_tree_and_calculate_height

from compare_cds.com.basedArea.t import find_span_tree1
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS


# 用于保存所有min_radius的结果
results = {}
k = 1.75
for min_radius in range(15, 31, 5):
    print(f"当前min_radius: {min_radius}")
    total_BDBFS_MPRL = []
    total_BDBFS_size = []

    total_BFS_MPRL = []
    total_BFS_size = []

    total_ex_MPRL = []
    total_ex_size = []
    for nodes in range(10, 101, 10):
        i=100
        height1 = []
        height2 = []
        height3 = []
        sum1 = []
        sum2 = []
        sum3 = []
        for _ in range(i):
            connected_graphs, reverse_graphs = generate_connected_directed_graph(nodes, 100, min_radius, min_radius*k)

            # print("当前图", connected_graphs)

            BLACK1, BLUE1, spanning_tree1, YELLOW1 = find_span_tree_3BFS(connected_graphs)
            # print("黑色节点", BLACK1)
            # print("黄色节点", YELLOW1)
            re_BLACK1, re_BLUE1, re_spanning_tree1, re_YELLOW1 = find_span_tree_3BFS(reverse_graphs)
            # print("反转黑色节点", re_BLACK1)
            # print("反转黄色节点", re_YELLOW1)

            BLACK1.update(re_BLACK1)
            YELLOW1.update(re_YELLOW1)
            # YELLOW1.update(BLACK1)
            # print("控制集", YELLOW1)
            BLUE1.update(re_BLUE1)
            CDS1 = BLACK1.union(BLUE1)

            # BLACK2, BLUE2, spanning_tree2 = bfs_spanning_tree_with_black_and_blue(connected_graphs)
            # re_BLACK2, re_BLUE2, re_spanning_tree2 = bfs_spanning_tree_with_black_and_blue(reverse_graphs)
            # BLACK2.update(re_BLACK2)
            # BLUE2.update(re_BLUE2)
            # CDS2 = BLACK2.union(BLUE2)
            BLACK2= GOC_SCDAS(connected_graphs)
            re_BLACK2 = GOC_SCDAS(reverse_graphs)
            BLACK2.update(re_BLACK2)
            CDS2=BLACK2

            BLACK3, BLUE3, spanning_tree3 = find_span_tree1(connected_graphs)
            re_BLACK3, re_BLUE3, re_spanning_tree3 = find_span_tree1(reverse_graphs)
            BLACK3.update(re_BLACK3)
            BLUE3.update(re_BLUE3)
            CDS3 = BLACK3.union(BLUE3)

            # print("生成树：",spanning_tree1)
            # print("黑色",BLACK1)
            # print("蓝色",BLUE1)
            # print(is_cds(spanning_tree1, list(CDS1), spanning_tree1[0][0]))

            # tree_height1 = build_tree_and_calculate_height(spanning_tree1) + build_tree_and_calculate_height(re_spanning_tree1)
            tree_height1 = max_shorest_Path_Length(connected_graphs, CDS1)
            # tree_height2 = build_tree_and_calculate_height(spanning_tree2) + build_tree_and_calculate_height(re_spanning_tree2)
            tree_height2 = max_shorest_Path_Length(connected_graphs, CDS2)
            # tree_height3 = build_tree_and_calculate_height(spanning_tree3) + build_tree_and_calculate_height(re_spanning_tree3)
            tree_height3 = max_shorest_Path_Length(connected_graphs, CDS3)
            # print(spanning_tree1)
            # print(re_spanning_tree1)
            # print(spanning_tree3)
            # print(re_spanning_tree3)
            # black1.append(len(BLACK1))
            # blue1.append(len(BLUE1))
            height1.append(tree_height1)
            sum1.append(len(CDS1))
            # black2.append(len(BLACK2))
            # blue2.append(len(BLUE2))
            height2.append(tree_height2)
            sum2.append(len(CDS2))
            # black3.append(len(BLACK3))
            # blue3.append(len(BLUE3))
            height3.append(tree_height3)
            sum3.append(len(CDS3))
        total_BDBFS_MPRL.append(sum(height1)/i)
        total_BDBFS_size.append(sum(sum1)/i)

        total_BFS_MPRL.append(sum(height2)/i)
        total_BFS_size.append(sum(sum2)/i)

        total_ex_MPRL.append(sum(height3)/i)
        total_ex_size.append(sum(sum3)/i)

    print("BDBFS大小", total_BDBFS_size)
    print("BFS大小", total_BFS_size)
    print("已有算法大小", total_ex_size)

    print("BDBFS的MPRL", total_BDBFS_MPRL)
    print("BFS的MPRL", total_BFS_MPRL)
    print("已有算法MPRL", total_ex_MPRL)
    results[min_radius] = {

        "total_BDBFS_MPRL": total_BDBFS_MPRL,
        "total_BDBFS_size": total_BDBFS_size,

        "total_BFS_MPRL": total_BFS_MPRL,
        "total_BFS_size": total_BFS_size,

        "total_ex_MPRL": total_ex_MPRL,
        "total_ex_size": total_ex_size
    }
# for i in range(len(black1)):
#     sum1.append(black1[i] + blue1[i])
# for i in range(len(black2)):
#     sum2.append(black2[i] + blue2[i])
# for i in range(len(black1)):
#     sum3.append(black3[i] + blue3[i])
# print('bl1', black1)
# print('bl2', black2)
# print('bl3', black3)
for min_radius, data in results.items():
    print(f"min_radius = {min_radius}:")
    print("BD_BFS=", data["total_BDBFS_size"])
    print("BFS=", data["total_BFS_size"])
    print("EX_SCDAS=", data["total_ex_size"])
    print("下面是MPRL")
    print("BD_BFS=", data["total_BDBFS_MPRL"])
    print("BFS=", data["total_BFS_MPRL"])
    print("EX_SCDAS=", data["total_ex_MPRL"])

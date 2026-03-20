from compare_cds.com.BFS import bfs_spanning_tree_with_black_and_blue
from compare_cds.com.basedArea.Routing_Cost_Constraint.MPRL import max_shorest_Path_Length
from compare_cds.com.basedArea.UDG.isCDS import is_cds
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.cul_treeHeight import build_tree_and_calculate_height

from compare_cds.com.basedArea.t import find_span_tree1
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS

black1 = []
blue1 = []
height1 = []
black2 = []
blue2 = []
height2 = []
black3 = []
blue3 = []
height3 = []
sum1 = []
sum2 = []
sum3 = []
for _ in range(10):
    connected_graphs, reverse_graphs = generate_connected_directed_graph(60, 100, 15, 30)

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

    BLACK2, BLUE2, spanning_tree2 = bfs_spanning_tree_with_black_and_blue(connected_graphs)
    re_BLACK2, re_BLUE2, re_spanning_tree2 = bfs_spanning_tree_with_black_and_blue(reverse_graphs)
    BLACK2.update(re_BLACK2)
    BLUE2.update(re_BLUE2)
    CDS2 = BLACK2.union(BLUE2)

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

# for i in range(len(black1)):
#     sum1.append(black1[i] + blue1[i])
# for i in range(len(black2)):
#     sum2.append(black2[i] + blue2[i])
# for i in range(len(black1)):
#     sum3.append(black3[i] + blue3[i])
# print('bl1', black1)
# print('bl2', black2)
# print('bl3', black3)
print('s1', sum1)
print('s2', sum2)
print('s3', sum3)
print('h1', height1)
print('h2', height2)
print('h3', height3)

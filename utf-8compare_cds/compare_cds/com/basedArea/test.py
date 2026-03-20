from compare_cds.com.basedArea.GOC_SCDAS import GOC_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.APRL import average_Path_Length
from compare_cds.com.basedArea.Routing_Cost_Constraint.MPRL import max_shorest_Path_Length
from compare_cds.com.basedArea.Routing_Cost_Constraint.aMOC_SCDAS import MOC_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.fk_DAS import fk_DAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.fk_DAS_k4 import fk_DAS_k4
from compare_cds.com.basedArea.Routing_Cost_Constraint.initial_SCDAS import initial_SCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy_SCDAS import generate_GSCDAS
from compare_cds.com.basedArea.Routing_Cost_Constraint.myIP_SCDAS import generate_IPSCDAS
from compare_cds.com.basedArea.basedArea_constructGraph import generate_connected_directed_graph
from compare_cds.com.basedArea.t import find_span_tree1
from compare_cds.com.basedArea.t3_BFS import find_span_tree_3BFS
from compare_cds.com.basedArea.Routing_Cost_Constraint.myIP import solve_optimization
from compare_cds.com.basedArea.检测UDG中CDS import is_connected_dominating_set
from compare_cds.com.basedArea.Routing_Cost_Constraint.myGreedy import minimize_extension_set

from concurrent.futures import ProcessPoolExecutor, as_completed
import time

# 优化的运行程序，增加并行化
def process_graph_generation(nodes, min_radius, k):
    graph, reverse_graphs = generate_connected_directed_graph(nodes, 100, min_radius, min_radius * k)
    existing_SCDAS = initial_SCDAS(graph, reverse_graphs)
    BLACK1, BLUE, _, YELLOW1 = find_span_tree_3BFS(graph)
    re_BLACK1, re_BLUE, _, re_YELLOW1 = find_span_tree_3BFS(reverse_graphs)
    BLUE.update(re_BLUE)
    BLACK1.update(re_BLACK1)
    YELLOW1.update(re_YELLOW1)
    YELLOW1.update(BLACK1)
    BLUE.update(BLACK1)
    control_set = BLUE

    BLACK2, BLUE2, _ = find_span_tree1(graph)
    re_BLACK2, re_BLUE2, _ = find_span_tree1(reverse_graphs)
    BLACK2.update(re_BLACK2)
    control_set2 = BLACK2

    # BLACK1, _, _ = find_span_tree1(graph)
    # re_BLACK1, _, _ = find_span_tree1(reverse_graphs)
    # BLACK1.update(re_BLACK1)
    # control_set=BLACK1
    print(len(control_set))

    op_control_set = MOC_SCDAS(graph, control_set2)


    BLACK2 = GOC_SCDAS(graph)
    re_BLACK2 = GOC_SCDAS(reverse_graphs)
    BLACK2.update(re_BLACK2)
    greedy_control_set = BLACK2

    fk_control_set = fk_DAS(graph, control_set2)

    return {
        "op_APRL": average_Path_Length(graph, op_control_set),
        "g_APRL": average_Path_Length(graph, greedy_control_set),
        "ex_APRL": average_Path_Length(graph, existing_SCDAS),
        "fk_APRL": average_Path_Length(graph, fk_control_set),
        "op_MPRL": max_shorest_Path_Length(graph, op_control_set),
        "g_MPRL": max_shorest_Path_Length(graph, greedy_control_set),
        "ex_MPRL": max_shorest_Path_Length(graph, existing_SCDAS),
        "fk_MPRL": max_shorest_Path_Length(graph, fk_control_set),
        "op_size": len(op_control_set),
        "g_size": len(greedy_control_set),
        "ex_size": len(existing_SCDAS),
        "fk_size": len(fk_control_set)
    }

if __name__ == '__main__':
    k = 1.75
    results = {}

    for min_radius in range(20, 21, 5):
        print(f"当前min_radius: {min_radius}")

        total_op_APRL, total_op_MPRL, total_op_size = [], [], []
        total_g_APRL, total_g_MPRL, total_g_size = [], [], []
        total_ex_APRL, total_ex_MPRL, total_ex_size = [], [], []
        total_fk_APRL, total_fk_MPRL, total_fk_size = [], [], []

        for nodes in range(10, 101, 10):
            print(f"当前节点数: {nodes}")
            op_APRL, op_MPRL, op_size = [], [], []
            g_APRL, g_MPRL, g_size = [], [], []
            ex_APRL, ex_MPRL, ex_size = [], [], []
            fk_APRL, fk_MPRL, fk_size = [], [], []

            i = 20  # 每个节点数运行 i 次
            # 使用多进程代替多线程
            with ProcessPoolExecutor() as executor:
                futures = [executor.submit(process_graph_generation, nodes, min_radius, k) for _ in range(i)]
                for future in as_completed(futures):
                    res = future.result()
                    op_APRL.append(res["op_APRL"])
                    g_APRL.append(res["g_APRL"])
                    ex_APRL.append(res["ex_APRL"])
                    fk_APRL.append(res["fk_APRL"])
                    op_MPRL.append(res["op_MPRL"])
                    g_MPRL.append(res["g_MPRL"])
                    ex_MPRL.append(res["ex_MPRL"])
                    fk_MPRL.append(res["fk_MPRL"])

                    op_size.append(res["op_size"])
                    g_size.append(res["g_size"])
                    ex_size.append(res["ex_size"])
                    fk_size.append(res["fk_size"])


            total_op_APRL.append(sum(op_APRL) / i)
            total_op_MPRL.append(sum(op_MPRL) / i)
            total_op_size.append(sum(op_size) / i)

            total_g_APRL.append(sum(g_APRL) / i)
            total_g_MPRL.append(sum(g_MPRL) / i)
            total_g_size.append(sum(g_size) / i)

            total_ex_APRL.append(sum(ex_APRL) / i)
            total_ex_MPRL.append(sum(ex_MPRL) / i)
            total_ex_size.append(sum(ex_size) / i)

            total_fk_APRL.append(sum(fk_APRL) / i)
            total_fk_MPRL.append(sum(fk_MPRL) / i)
            total_fk_size.append(sum(fk_size) / i)



        print("整数优化大小", total_op_size)
        print("直径优化大小", total_g_size)
        print("已有算法大小", total_ex_size)
        print("路径算法大小", total_fk_size)

        print("整数优化APRL", total_op_APRL)
        print("贪心优化APRL", total_g_APRL)
        print("已有算法APRL", total_ex_APRL)
        print("路径算法APRL", total_fk_APRL)

        print("整数优化MPRL", total_op_MPRL)
        print("贪心优化MPRL", total_g_MPRL)
        print("已有算法MPRL", total_ex_MPRL)
        print("路径算法MPRL", total_fk_MPRL)


        results[min_radius] = {
            "total_op_APRL": total_op_APRL,
            "total_op_MPRL": total_op_MPRL,
            "total_op_size": total_op_size,
            "total_g_APRL": total_g_APRL,
            "total_g_MPRL": total_g_MPRL,
            "total_g_size": total_g_size,
            "total_ex_APRL": total_ex_APRL,
            "total_ex_MPRL": total_ex_MPRL,
            "total_ex_size": total_ex_size,
            "total_fk_APRL": total_fk_APRL,
            "total_fk_MPRL": total_fk_MPRL,
            "total_fk_size": total_fk_size
        }
    # 输出或进一步分析不同 min_radius 下的结果
    for min_radius, data in results.items():
        print(f"min_radius = {min_radius}:")
        print("aMOC-SCDAS=", data["total_op_size"])
        print("GCR-SCDAS=", data["total_g_size"])
        # print("已有算法大小", data["total_ex_size"])
        print("FK-SCDAS=", data["total_fk_size"])
        print("aMOC-SCDASAPRL=", data["total_op_APRL"])
        print("GCR-SCDASAPRL=", data["total_g_APRL"])
        # print("已有算法APRL", data["total_ex_APRL"])
        print("FK-SCDASAPRL=", data["total_fk_APRL"])
        # print("整数优化MPRL", data["total_op_MPRL"])
        # print("贪心优化MPRL", data["total_g_MPRL"])
        # print("已有算法MPRL", data["total_ex_MPRL"])
        # print("路径算法MPRL", data["total_fk_MPRL"])
# min_radius = 15:
# 整数优化大小[7.2, 16.1, 24.3, 34.1, 40.2, 50.1, 58.9, 68.6, 76.7, 85.6]
# 贪心优化大小[7.2, 16.1, 24.3, 34.1, 40.7, 50.6, 59.0, 69.0, 77.2, 86.1]
# 已有算法大小[6.8, 12.9, 20.9, 26.5, 27.5, 30.8, 34.3, 34.7, 36.3, 38.8]
# 整数优化APRL[
#     2.1555555555555554, 3.0463157894736836, 3.7473563218390806, 3.5426923076923074, 3.7521632653061223, 3.341751412429378, 3.2212836438923396, 3.257056962025316, 3.176878901373283, 3.1124848484848484]
# 贪心优化APRL[
#     2.1511111111111108, 3.0463157894736836, 3.7473563218390806, 3.537820512820513, 3.7515918367346943, 3.3416949152542372, 3.2212836438923396, 3.257025316455696, 3.176729088639201, 3.1114141414141416]
# 已有算法APRL[
#     2.1511111111111108, 3.0563157894736848, 3.8340229885057466, 3.5911538461538455, 3.8494693877551014, 3.611525423728814, 3.496645962732919, 3.6174999999999997, 3.4633707865168537, 3.3960404040404044]
# 整数优化MPRL[4.4, 7.2, 8.7, 8.0, 8.4, 7.8, 7.4, 7.5, 7.3, 7.2]
# 贪心优化MPRL[4.4, 7.2, 8.7, 8.0, 8.4, 7.8, 7.4, 7.5, 7.3, 7.2]
# 已有算法MPRL[4.4, 7.2, 9.0, 8.2, 8.7, 8.6, 8.2, 8.7, 8.2, 8.1]
# min_radius = 20:
# 整数优化大小[7.5, 16.2, 23.8, 30.8, 40.3, 47.7, 55.7, 64.1, 73.8, 80.5]
# 贪心优化大小[7.5, 16.2, 23.8, 30.8, 40.5, 48.2, 56.5, 64.7, 74.8, 80.8]
# 已有算法大小[6.8, 14.4, 17.0, 18.9, 19.1, 21.1, 23.4, 22.5, 24.9, 24.7]
# 整数优化APRL[
#     2.044444444444444, 2.448421052631579, 2.6114942528735634, 2.5489743589743585, 2.4426122448979593, 2.4328813559322033, 2.4170186335403727, 2.3843037974683545, 2.3767041198501873, 2.325959595959596]
# 贪心优化APRL[
#     2.044444444444444, 2.4568421052631573, 2.6117241379310348, 2.5465384615384616, 2.4435102040816328, 2.432429378531073, 2.4175569358178053, 2.385094936708861, 2.3765043695380776, 2.3259999999999996]
# 已有算法APRL[
#     2.075555555555556, 2.5084210526315784, 2.691034482758621, 2.6662820512820513, 2.635510204081633, 2.626101694915254, 2.628778467908903, 2.5704746835443038, 2.5701872659176033, 2.563272727272727]
# 整数优化MPRL[4.0, 5.4, 5.9, 6.0, 5.5, 5.2, 5.1, 5.2, 5.1, 5.0]
# 贪心优化MPRL[4.0, 5.4, 5.9, 6.0, 5.5, 5.2, 5.1, 5.2, 5.1, 5.0]
# 已有算法MPRL[4.2, 5.6, 6.0, 6.4, 6.0, 5.9, 5.9, 6.0, 5.8, 6.3]
# min_radius = 25:
# 整数优化大小[6.8, 13.7, 21.7, 29.1, 37.8, 46.2, 55.5, 61.1, 69.6, 67.8]
# 贪心优化大小[6.8, 13.8, 22.0, 29.5, 38.3, 46.7, 56.1, 62.3, 70.4, 68.9]
# 已有算法大小[7.0, 10.5, 12.5, 13.4, 15.0, 16.3, 16.6, 17.8, 16.6, 17.3]
# 整数优化APRL[
#     1.7444444444444447, 2.12, 2.0572413793103452, 2.0139743589743584, 1.9703673469387752, 1.978870056497175, 1.969855072463768, 1.9314556962025313, 1.9061922596754055, 1.9195151515151516]
# 贪心优化APRL[
#     1.7444444444444447, 2.1189473684210527, 2.0537931034482764, 2.0098717948717946, 1.9696326530612243, 1.9780790960451977, 1.9698964803312626, 1.9308227848101267, 1.9053932584269664, 1.9184848484848487]
# 已有算法APRL[
#     1.7444444444444447, 2.1515789473684213, 2.163218390804598, 2.1274358974358973, 2.1122448979591835, 2.1168926553672316, 2.0991304347826083, 2.0699367088607596, 2.062571785268415, 2.048525252525253]
# 整数优化MPRL[3.6, 4.7, 4.5, 4.1, 4.1, 4.0, 4.0, 4.2, 4.1, 4.0]
# 贪心优化MPRL[3.6, 4.7, 4.5, 4.1, 4.1, 4.0, 4.0, 4.2, 4.1, 4.0]
# 已有算法MPRL[3.6, 5.0, 4.7, 4.6, 4.9, 4.9, 4.6, 4.9, 4.6, 4.9]
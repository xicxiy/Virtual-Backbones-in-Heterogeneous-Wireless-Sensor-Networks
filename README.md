# 实验代码运行说明
本文提出两种强连通吸收控制集（Strongly Connected Dominating and Absorbing Set, SCDAS）构建算法，实验代码对应文件夹及对比验证的参考文献如下：

## 算法与代码目录对应
| 算法类型 | 代码文件夹 |
|----------|------------|
| 直径有界的强连通吸收控制集构建算法 | `con_Diam` |
| 具有路由代价约束的强连通吸收控制集构建算法 | `Routing_Cost_Constraint` |

## 对比验证的参考文献算法
[23] R. Tiwari and M. T. Thai, "On enhancing fault tolerance of virtual backbone in a wireless sensor network with unidirectional links," in Sensors: Theory, Algorithms, and Applications. New York, NY, USA: Springer, 2012, vol. 61, pp. 3–18.  
[24] Z. Zhang, J.-L. Lee, W. Wu, and D.-Z. Du, "Approximation for minimum strongly connected dominating and absorbing set with routing-cost constraint in disk digraphs," Optim. Lett., vol. 10, pp. 1393–1401, Jan. 2016.  
[25] J. Liang, M. Yi, Y. Li, and X. Liang, "The construction of a virtual backbone with a bounded diameter in a wireless network," Wirel. Commun. Mob. Comput., vol. 2020, no. 1, p. 5602325, Jul. 2020.  
[37] L. Song, C. Liu, H. Huang, H. Du, and X. Jia, "Minimum connected dominating set under routing cost constraint in wireless sensor networks with different transmission ranges," IEEE/ACM Trans. Netw., vol. 27, no. 2, pp. 546–559, Apr. 2019.

## 1. 实验拓扑图生成
实验所需拓扑图通过 `basedArea_constructGraph.py` 文件中的 `generate_connected_directed_graph(num_nodes, l, min_radius, max_radius)` 方法生成，参数定义如下：

| 参数名 | 含义 |
|--------|------|
| `num_nodes` | 拓扑图中的节点数量 |
| `l` | 拓扑图对应的区域长度 |
| `min_radius` | 节点通信的最小范围 |
| `max_radius` | 节点通信的最大范围 |

## 2. 直径有界的强连通吸收控制集构建算法实验
### 2.1 核心文件与算法调用逻辑
该算法实验结果由 `Diam_test_addGOC.py` 文件输出，各算法调用逻辑：
- 本文算法：两次调用 `t3_BFS.py` 中的 `find_span_tree_3BFS` 方法生成 SCDAS，两次调用间需对图的拓扑结构进行反转；
- 文献[25]算法：调用 `GOC_SCDAS.py` 中的 `GOC_SCDAS` 方法生成 SCDAS；
- 文献[23]算法：两次调用 `t.py` 中的 `find_span_tree1` 方法生成 SCDAS，两次调用间需对图的拓扑结构进行反转。

### 2.2 实验参数说明
| 参数标识 | 含义 |
|----------|------|
| `(15,31,5)` | 节点最小通信半径依次设置为 5、20、25、30 开展对比实验 |
| `(1,101,10)` | 节点数量从 10 至 100 逐步调整，步长为 10 |
| `I=100` | 每个算法在 100 个不同拓扑图上独立运行，保证实验结果可靠性 |

## 3. 具有路由代价约束的强连通吸收控制集构建算法实验
### 3.1 核心文件与算法调用逻辑
该算法实验结果由 `Pairnodes_Te3k1.75_Pro.py` 文件输出，各算法调用逻辑：
- 本文算法：调用 `myGreedy_SCDAS.py` 中的 `generate_GSCDAS` 方法实现 SCDAS 构建；
- 文献[37]算法：调用 `aMOC_SCDAS.py` 中的 `MOC_SCDAS` 方法实现；
- 文献[24]算法：调用 `fk_DAS.py` 中的 `fk_DAS` 方法实现。

### 3.2 实验参数说明
| 参数标识 | 含义 |
|----------|------|
| `(15,31,5)` | 节点最小通信半径依次设置为 5、20、25、30 开展对比实验 |
| `(1,101,10)` | 节点数量从 10 至 100 逐步调整，步长为 10 |
| `I=100` | 每个算法在 100 个不同拓扑图上独立运行 |
| `k=1.75` | 节点最大通信范围与最小通信范围的比值为 1.75 |

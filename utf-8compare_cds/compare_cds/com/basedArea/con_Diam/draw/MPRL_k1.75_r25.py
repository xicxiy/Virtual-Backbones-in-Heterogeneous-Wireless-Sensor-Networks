import matplotlib.pyplot as plt
import numpy as np


# min_radius = 25
# BD_BFS= [3.88, 4.76, 4.72, 4.56, 4.54, 4.4, 4.46, 4.38, 4.3, 4.38]
# BFS= [3.86, 4.6, 4.44, 4.44, 4.44, 4.26, 4.26, 4.26, 4.14, 4.22]
# EX_SCDAS= [3.86, 4.82, 4.8, 4.84, 4.84, 4.86, 4.8, 4.64, 4.68, 4.76]
BD_BFS= [4.04, 4.68, 4.66, 4.6, 4.5, 4.38, 4.34, 4.34, 4.24, 4.36]
BFS= [3.98, 4.56, 4.66, 4.54, 4.52, 4.36, 4.46, 4.32, 4.34, 4.36]
EX_SCDAS= [4.06, 4.66, 4.84, 4.68, 4.9, 4.86, 4.78, 4.74, 4.74, 4.72]
BD_BFS= [3.78, 4.78, 4.7, 4.44, 4.37, 4.42, 4.38, 4.4, 4.33, 4.33]
BFS= [3.73, 4.71, 4.56, 4.4, 4.39, 4.45, 4.32, 4.47, 4.39, 4.38]
EX_SCDAS= [3.75, 4.84, 4.77, 4.67, 4.63, 4.73, 4.81, 4.8, 4.91, 4.79]
# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman
# plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 13  # 设置全局字体大小




# 横坐标范围和步长
x = range(10, 101, 10)

# 创建子图
fig, ax = plt.subplots(figsize=(8, 6))
ax.grid(True, linestyle='--', alpha=0.6)
# 绘图
ax.plot(x, BD_BFS, color="red",marker='^', label='BDBFS-SCDAS',linestyle='--', mfc='none', clip_on=False)
ax.plot(x, BFS, marker='d', linestyle='--', mfc='none',label='GOC-SCDAS', clip_on=False)
ax.plot(x, EX_SCDAS, color=(0.173, 0.627, 0.173),marker='*',linestyle='--', mfc='none', label='EX-SCDAS', clip_on=False)
plt.xticks(np.arange(10,101,step=10))
plt.xlim(10,100)
plt.ylim(3.6,5)
# 添加图例标签
ax.legend()
plt.legend(loc='lower right')

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Maximum routing Path Length of SCDAS')

# 显示图形
plt.show()

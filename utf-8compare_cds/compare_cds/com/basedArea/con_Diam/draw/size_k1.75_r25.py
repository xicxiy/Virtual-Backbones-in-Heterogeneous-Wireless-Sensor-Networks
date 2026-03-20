import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman
# plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据
# min_radius = 25
# BD_BFS= [4.28, 8.68, 10.98, 12.74, 14.38, 15.8, 16.52, 17.1, 17.6, 18.34]
# BFS= [5.06, 12.02, 18.38, 25.02, 31.64, 38.8, 45.4, 52.94, 60.74, 67.34]
# EX_SCDAS= [5.98, 10.4, 12.5, 14.04, 15.32, 15.72, 16.26, 16.96, 17.04, 17.44]
BD_BFS= [4.98, 8.64, 11.24, 12.82, 14.62, 15.76, 17.06, 17.44, 18.02, 19.36]
BFS= [6.9, 11.58, 14.84, 17.02, 18.38, 19.58, 20.68, 21.12, 21.76, 22.76]
EX_SCDAS= [6.58, 10.68, 13.1, 14.56, 15.58, 16.0, 16.46, 16.06, 17.3, 17.74]
BD_BFS= [4.64, 8.71, 10.86, 13.01, 14.23, 15.15, 16.63, 17.64, 18.32, 19.47]
BFS= [6.38, 11.39, 14.53, 17.61, 18.56, 19.53, 20.74, 21.22, 22.47, 22.87]
EX_SCDAS= [6.33, 10.44, 12.85, 14.86, 15.32, 15.38, 16.61, 16.79, 17.14, 17.87]



# 横坐标范围和步长
x = range(10, 101, 10)

# 创建子图
fig, ax = plt.subplots(figsize=(8, 6))
ax.grid(True, linestyle='--', alpha=0.6)
# 绘图
ax.plot(x, BD_BFS,color="red", marker='^', label='BDBFS-SCDAS',linestyle='--', mfc='none', clip_on=False)
ax.plot(x, BFS, marker='d', linestyle='--', mfc='none',label='GOC-SCDAS', clip_on=False)
ax.plot(x, EX_SCDAS, color=(0.173, 0.627, 0.173),marker='*',linestyle='--', mfc='none', label='EX-SCDAS', clip_on=False)
plt.xticks(np.arange(10,101,step=10))
plt.xlim(10,100)
plt.ylim(5,25,)
# 添加图例标签
ax.legend()
plt.legend(loc='lower right')

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average SCDAS Size')

# 显示图形
plt.show()

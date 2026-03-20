import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman
# plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据
min_radius = 15
# BD_BFS= [5.34, 11.44, 18.16, 21.82, 26.8, 29.64, 31.98, 34.84, 36.56, 37.98]
# BFS= [5.76, 13.22, 21.86, 28.58, 36.28, 44.34, 52.52, 59.36, 67.26, 73.34]
# EX_SCDAS= [7.04, 14.24, 20.94, 25.7, 29.38, 31.28, 33.86, 35.84, 35.8, 37.0]
BD_BFS= [5.36, 11.98, 17.54, 22.14, 25.66, 29.28, 31.96, 33.66, 36.2, 38.08]
BFS= [6.82, 14.88, 21.86, 27.74, 32.9, 36.62, 40.2, 42.64, 44.74, 47.44]
EX_SCDAS= [6.82, 14.06, 20.88, 25.24, 28.78, 31.66, 33.84, 35.66, 36.7, 38.02]





# 横坐标范围和步长
x = range(10, 101, 10)

# 创建子图
fig, ax = plt.subplots(figsize=(8, 6))
ax.grid(True, linestyle='--', alpha=0.6)
# 绘图
ax.plot(x, BD_BFS,color="red", marker='^', label='BDBFS-SCDAS', linestyle='--', mfc='none',clip_on=False)
ax.plot(x, BFS, marker='d', linestyle='--', mfc='none',label='GOC-SCDAS', clip_on=False)
ax.plot(x, EX_SCDAS, color=(0.173, 0.627, 0.173),marker='*',linestyle='--', mfc='none', label='EX-SCDAS', clip_on=False)
plt.xticks(np.arange(10,101,step=10))
plt.xlim(10,100)
plt.ylim(5,50)
# 添加图例标签
ax.legend()
plt.legend(loc='lower right')

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average SCDAS Size')

# 显示图形
plt.show()

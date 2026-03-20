import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman
# plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据


# min_radius = 20
# BD_BFS= [5.4, 10.36, 14.62, 17.02, 19.84, 21.3, 23.04, 24.12, 26.4, 27.22]
# BFS= [5.8, 13.14, 20.94, 26.64, 33.92, 40.08, 45.9, 52.74, 60.74, 66.66]
# EX_SCDAS= [7.06, 13.18, 17.2, 18.82, 20.98, 21.42, 22.28, 23.56, 24.46, 24.14]
BD_BFS= [5.12, 10.42, 14.16, 17.36, 19.56, 20.92, 23.02, 24.42, 25.12, 26.98]
BFS= [6.9, 13.9, 18.22, 22.18, 24.96, 26.64, 29.52, 30.48, 31.22, 31.82]
EX_SCDAS= [6.7, 13.26, 16.3, 19.24, 21.12, 21.82, 23.18, 23.5, 24.16, 24.66]
BD_BFS= [5.07, 10.66, 14.76, 17.36, 19.52, 21.47, 23.17, 24.46, 25.72, 27.21]
BFS= [6.8, 13.92, 18.97, 22.6, 24.35, 26.7, 28.01, 29.71, 31.26, 32.28]
EX_SCDAS= [6.65, 13.09, 17.05, 19.3, 20.38, 21.97, 22.62, 22.99, 23.94, 24.58]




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
plt.ylim(5,35)
# 添加图例标签
ax.legend()
plt.legend(loc='lower right')

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average SCDAS Size')

# 显示图形
plt.show()

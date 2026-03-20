import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman

plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据

# min_radius = 25
# IPCR_SCDAS = [6.8, 13.7, 21.7, 29.1, 37.8, 46.2, 55.5, 61.1, 69.6, 67.8]
# GCR_SCDAS = [6.8, 13.8, 22.0, 29.5, 38.3, 46.7, 56.1, 62.3, 70.4, 68.9]
# EX_SCDAS = [7.0, 10.5, 12.5, 13.4, 15.0, 16.3, 16.6, 17.8, 16.6, 17.3]
aMOC_SCDAS= [6.85, 12.73, 18.05, 23.52, 25.74, 28.08, 31.72, 33.26, 35.27, 37.56]
GCR_SCDAS= [5.02, 9.61, 12.79, 15.34, 16.27, 17.63, 19.29, 20.26, 21.09, 21.89]
FK_SCDAS= [6.85, 12.83, 18.14, 23.64, 25.78, 28.18, 31.78, 33.3, 35.29, 37.59]

# 横坐标范围和步长
x = range(10, 101, 10)

# 创建子图
fig, ax = plt.subplots(figsize=(8, 6))
ax.grid(True, linestyle='--', alpha=0.6)

# ========================
# 绘图配置
# ========================
line_config1 = {
    'linewidth': 2,  # 加粗线条
    'markersize': 6,  # 放大标记
    'markeredgewidth': 1  # 标记边框
}
line_config2 = {
    'linewidth': 3,  # 加粗线条
    'markersize': 6,  # 放大标记
    'markeredgewidth': 1  # 标记边框
}

# 绘制折线
ax.plot(x, GCR_SCDAS, marker='s', linestyle=(0, (5, 5)), mfc='none', color='#ff7f0e', label='GCR-SCDAS (base line)', clip_on=False, **line_config1)
ax.plot(x, aMOC_SCDAS, marker='o', linestyle='-', mfc='none', color='#1f77b4', label='αMOC-ρCDS-D', clip_on=False, **line_config1)
ax.plot(x, FK_SCDAS, marker='d', linestyle=(0, (3, 5, 1, 5)), mfc='none', color='#9467bd', label='FK-SCDAS', clip_on=False, **line_config2)

# ========================
# 动态纵轴范围
# ========================
data_min = min(min(aMOC_SCDAS), min(GCR_SCDAS), min(FK_SCDAS)) - 0.002
data_max = max(max(aMOC_SCDAS), max(GCR_SCDAS), max(FK_SCDAS)) + 0.002
ax.set_ylim(data_min, data_max)  # 自适应数据范围

# ========================
# 差异标注（以GCR为基准）
# ========================
diff_config = {
    'textcoords': 'offset points',
    'ha': 'center',
    'fontsize': 10,
    'arrowprops': dict(arrowstyle='-', color='gray', alpha=0.4)
}

for i, (a, g, f) in enumerate(zip(aMOC_SCDAS, GCR_SCDAS, FK_SCDAS)):
    # 计算aMOC和FK与GCR的差异
    diff_a = a - g
    diff_f = f - g

    # 确定标注偏移方向
    if abs(diff_a) > abs(diff_f):  # aMOC差异较大
        ax.annotate(f"Δ{diff_a:.3f}", (x[i], a),
                    xytext=(0, 20), color='#1f77b4', **diff_config)  # 向上偏移
        ax.annotate(f"Δ{diff_f:.3f}", (x[i], f),
                    xytext=(0, -20), color='#9467bd', **diff_config)  # 向下偏移
    else:  # FK差异较大
        ax.annotate(f"Δ{diff_a:.3f}", (x[i], a),
                    xytext=(0, -20), color='#1f77b4', **diff_config)  # 向下偏移
        ax.annotate(f"Δ{diff_f:.3f}", (x[i], f),
                    xytext=(0, 20), color='#9467bd', **diff_config)  # 向上偏移

# ========================
# 坐标轴和图例设置
# ========================
plt.xticks(np.arange(10, 101, step=10))
plt.xlim(10, 100)
ax.legend(loc='upper left')  # 图例位置调整到左上角

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average SCDAS Size')

# 显示图形
# plt.tight_layout()
plt.show()
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.size'] = 13
plt.rcParams['font.family'] = 'DejaVu Sans'  # 使用无衬线字体

# 数据准备
aMOC = [2.2073, 3.0798, 3.6345, 3.6644, 3.5729, 3.4422, 3.3685, 3.3208, 3.2266, 3.1571]
GCR = [2.2113, 3.0756, 3.6362, 3.6727, 3.5861, 3.4563, 3.3814, 3.3324, 3.2389, 3.1726]
FK = [2.2073, 3.0798, 3.6341, 3.6618, 3.5710, 3.4402, 3.3654, 3.3162, 3.2221, 3.1530]

x = range(10, 101, 10)

# 创建画布
fig, ax = plt.subplots(figsize=(10, 6))

# ========================
# 改进1：增强视觉对比度
# ========================
line_config = {
    'linewidth': 3,  # 加粗线条
    'markersize': 12,  # 放大标记
    'markeredgewidth': 2  # 标记边框
}

ax.plot(x, aMOC, marker='o', linestyle='-',  # 实线
        color='#D32F2F', label='αMOC-ρCDS-D', **line_config)
ax.plot(x, GCR, marker='s', linestyle=(0, (5, 5)),  # 长虚线
        color='#00796B', label='GCR-SCDAS', **line_config)
ax.plot(x, FK, marker='^', linestyle=(0, (3, 5, 1, 5)),  # 特殊点划线
        color='#1976D2', label='FK-SCDAS', **line_config)

# ========================
# 改进2：智能动态纵轴
# ========================
data_min = min(min(aMOC), min(GCR), min(FK)) - 0.002
data_max = max(max(aMOC), max(GCR), max(FK)) + 0.002
ax.set_ylim(data_min, data_max)  # 自适应数据范围

# ========================
# 改进3：差异值直接标注
# ========================
diff_config = {
    'textcoords': 'offset points',
    'ha': 'center',
    'fontsize': 10,
    'arrowprops': dict(arrowstyle='-', color='gray', alpha=0.4)
}

for i, (a, g, f) in enumerate(zip(aMOC, GCR, FK)):
    # 标注GCR差异（当差异绝对值>0.001时显示）
    if abs(g - a) > 0.001:
        ax.annotate(f"Δ+{g - a:.4f}", (x[i], g),
                    xytext=(12, 15), color='#00796B', **diff_config)

    # 标注FK差异（当差异绝对值>0.001时显示）
    if abs(f - a) > 0.001:
        ax.annotate(f"Δ{f - a:.4f}", (x[i], f),
                    xytext=(-12, -15), color='#1976D2', **diff_config)

# ========================
# 改进4：增强坐标轴精度
# ========================
ax.yaxis.set_major_formatter('{x:.3f}')  # 显示三位小数
plt.xticks(x)

# ========================
# 改进5：专业级样式优化
# ========================
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='y', linestyle=':', alpha=0.6)
ax.set_axisbelow(True)

# 图例设置
ax.legend(frameon=False, loc='upper center',
          bbox_to_anchor=(0.5, 1.15), ncol=3)

# 标签设置
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average routing Path Length of SCDAS')

plt.tight_layout()
plt.show()
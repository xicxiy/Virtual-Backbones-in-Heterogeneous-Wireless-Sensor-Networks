import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman

plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据

# min_radius = 25
# IPCR_SCDAS = [1.7444444444444447, 2.12, 2.0572413793103452, 2.0139743589743584, 1.9703673469387752, 1.978870056497175, 1.969855072463768, 1.9314556962025313, 1.9061922596754055, 1.9195151515151516]
# GCR_SCDAS = [1.7444444444444447, 2.1189473684210527, 2.0537931034482764, 2.0098717948717946, 1.9696326530612243, 1.9780790960451977, 1.9698964803312626, 1.9308227848101267, 1.9053932584269664, 1.9184848484848487]
# EX_SCDAS = [1.7444444444444447, 2.1515789473684213, 2.163218390804598, 2.1274358974358973, 2.1122448979591835, 2.1168926553672316, 2.0991304347826083, 2.0699367088607596, 2.062571785268415, 2.048525252525253]

aMOC_SCDAS= [1.8439999999999999, 2.1464210526315792, 2.092781609195402, 2.026141025641025, 2.00865306122449, 1.9891977401129943, 1.9555196687370602, 1.9494177215189878, 1.9431860174781521, 1.9276868686868693]
GCR_SCDAS= [1.8486666666666667, 2.155368421052632, 2.108712643678161, 2.046333333333333, 2.038310204081634, 2.013372881355932, 1.978335403726709, 1.9756613924050632, 1.969655430711611, 1.9563454545454544]
FK_SCDAS= [1.8439999999999999, 2.143157894736842, 2.0921839080459765, 2.0255512820512815, 2.00865306122449, 1.988824858757062, 1.9553126293995857, 1.9493575949367092, 1.9431086142322094, 1.927636363636364]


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
        ax.annotate(f"Δ{diff_a:.4f}", (x[i], a),
                    xytext=(0, 20), color='#1f77b4', **diff_config)  # 向上偏移
        ax.annotate(f"Δ{diff_f:.4f}", (x[i], f),
                    xytext=(0, -20), color='#9467bd', **diff_config)  # 向下偏移
    else:  # FK差异较大
        ax.annotate(f"Δ{diff_a:.4f}", (x[i], a),
                    xytext=(0, -20), color='#1f77b4', **diff_config)  # 向下偏移
        ax.annotate(f"Δ{diff_f:.4f}", (x[i], f),
                    xytext=(0, 20), color='#9467bd', **diff_config)  # 向上偏移
# ========================
# 坐标轴和图例设置
# ========================
plt.xticks(np.arange(10, 101, step=10))
plt.xlim(10, 100)
ax.legend(loc='lower right')

# 设置标题
fig.suptitle('Number of Nodes', y=0.05)
ax.set_title('')
ax.set_ylabel('Average Routing Path Length of SCDAS')

# 显示图形
plt.show()

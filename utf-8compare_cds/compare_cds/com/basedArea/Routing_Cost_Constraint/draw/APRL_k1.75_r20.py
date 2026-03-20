import matplotlib.pyplot as plt
import numpy as np

# n=1000 r=100-240 步长20
# 设置全局字体为Times New Roman

plt.rcParams['font.size'] = 13  # 设置全局字体大小

# 数据

# min_radius = 20
# IPCR_SCDAS = [2.044444444444444, 2.448421052631579, 2.6114942528735634, 2.5489743589743585, 2.4426122448979593, 2.4328813559322033, 2.4170186335403727, 2.3843037974683545, 2.3767041198501873, 2.325959595959596]
# GCR_SCDAS = [2.044444444444444, 2.4568421052631573, 2.6117241379310348, 2.5465384615384616, 2.4435102040816328, 2.432429378531073, 2.4175569358178053, 2.385094936708861, 2.3765043695380776, 2.3259999999999996]
# EX_SCDAS = [2.075555555555556, 2.5084210526315784, 2.691034482758621, 2.6662820512820513, 2.635510204081633, 2.626101694915254, 2.628778467908903, 2.5704746835443038, 2.5701872659176033, 2.563272727272727]

aMOC_SCDAS= [2.107111111111111, 2.6417894736842094, 2.679724137931034, 2.5761666666666656, 2.498636734693878, 2.44293220338983, 2.4254616977225663, 2.4008322784810128, 2.3654082397003755, 2.3575232323232327]
GCR_SCDAS= [2.1073333333333335, 2.652473684210526, 2.6814712643678154, 2.5913333333333344, 2.5143510204081636, 2.4658870056497175, 2.446194616977226, 2.417512658227848, 2.3852334581772787, 2.380476767676767]
FK_SCDAS= [2.107111111111111, 2.6412631578947354, 2.6776781609195393, 2.5757179487179473, 2.4970693877551025, 2.4406949152542365, 2.4234451345755685, 2.399753164556962, 2.363168539325843, 2.356355555555555]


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

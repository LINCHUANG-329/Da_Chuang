import matplotlib.pyplot as plt
import pandas as pd
import os

# 设置matplotlib支持中文
plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 先定义colors字典（确保代码可独立运行，你可根据实际需求调整颜色）
colors = {
    'primary': '#2E86AB',      # 热岛强度线条颜色
    'tertiary': '#A23B72',     # 建成区绿化覆盖率（同期）颜色
    'quaternary': '#F18F01'    # 建成区绿化覆盖率（滞后1年）颜色
}

def plot_all_analysis(df):
    # ========== 图1：建成区绿化覆盖率同期/滞后1年/移动平均 vs 热岛强度 ==========
    print("开始绘制图表...")
    fig, ax = plt.subplots(figsize=(12, 8))
    df_valid = df.dropna(subset=['建成区绿化覆盖率_滞后1年'])  # 替换字段名
    
    # 热岛强度折线（保持不变）
    ax.plot(df['年份'], df['热岛强度大小'], 'o-', color=colors['primary'], 
            linewidth=3, markersize=10, label='热岛强度', 
            markerfacecolor='white', markeredgewidth=2)
    
    # 双Y轴：建成区绿化覆盖率相关
    ax_twin = ax.twinx()
    # 同期建成区绿化覆盖率
    ax_twin.plot(df['年份'], df['建成区绿化覆盖率'], 's-', color=colors['tertiary'], 
                 linewidth=2.5, markersize=8, label='建成区绿化覆盖率（同期）',
                 markerfacecolor='white', markeredgewidth=2)
    # 滞后1年建成区绿化覆盖率
    ax_twin.plot(df_valid['年份'], df_valid['建成区绿化覆盖率_滞后1年'], '^-', color=colors['quaternary'], 
                 linewidth=2.5, markersize=8, label='建成区绿化覆盖率（滞后1年）',
                 markerfacecolor='white', markeredgewidth=2)
    
    # 标题和坐标轴标注替换
    ax.set_title('建成区绿化覆盖率（同期/滞后1年/滑动平均）与热岛强度关系', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('年份', fontsize=12, fontweight='medium')
    ax.set_ylabel('热岛强度', fontsize=12, fontweight='medium', color=colors['primary'])
    # Y轴单位替换为%
    ax_twin.set_ylabel('建成区绿化覆盖率（%）', fontsize=12, fontweight='medium', color=colors['tertiary'])
    
    ax.tick_params(axis='y', labelcolor=colors['primary'])
    ax_twin.tick_params(axis='y', labelcolor=colors['tertiary'])
    
    # 图例（保持逻辑不变）
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax_twin.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, fontsize=11, loc='upper left', 
              framealpha=0.9, edgecolor='white', shadow=True)
    
    # 网格和保存（保持不变）
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
    ax.set_axisbelow(True)
    plt.tight_layout()
    
    # 使用当前目录保存图片
    current_dir = os.getcwd()
    save_path = os.path.join(current_dir, '建成区绿化覆盖率滞后效应分析.png')
    print(f"保存路径: {save_path}")
    plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    print("图片保存成功！")
    plt.close()  # 关闭图形，释放资源

# 测试用例（可根据你的实际DataFrame调整）
if __name__ == '__main__':
    print("程序开始运行...")
    # 构造示例数据（匹配字段名）
    data = {
        '年份': [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
        '热岛强度大小': [0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333, 
                       0.412903226, 0.037634409, 0.221505376, 0.584408602],
        '建成区绿化覆盖率': [36.9, 37.72, 38.54, 38.71, 40.31, 40.68, 41.96, 42.6, 42.7],
        '建成区绿化覆盖率_滞后1年': [None, 36.9, 37.72, 38.54, 38.71, 40.31, 40.68, 41.96, 42.6]  # 滞后1年示例
    }
    df = pd.DataFrame(data)
    print(f"数据构造完成，共 {len(df)} 行")
    plot_all_analysis(df)
    print("程序运行结束！")
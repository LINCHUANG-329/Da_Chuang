import matplotlib.pyplot as plt
import pandas as pd
import os
import sys

print("=== shui.py 开始执行 ===")
print(f"Python版本: {sys.version}")

# 设置matplotlib支持中文
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
print("已设置中文支持")

# 定义颜色
colors = {
    'primary': '#2E86AB',      # 热岛强度线条颜色
    'tertiary': '#A23B72',     # 地表水资源（同期）颜色
    'quaternary': '#F18F01'    # 地表水资源（滞后1年）颜色
}

def plot_all_analysis(df):
    print("开始绘制图表...")
    
    # 创建图表
    fig, ax = plt.subplots(figsize=(12, 8))
    df_valid = df.dropna(subset=['地表水资源_滞后1年'])
    print(f"处理后的数据行数: {len(df_valid)}")
    
    # 绘制热岛强度折线
    print("绘制热岛强度折线...")
    ax.plot(df['年份'], df['热岛强度大小'], 'o-', color=colors['primary'], 
            linewidth=3, markersize=10, label='热岛强度', 
            markerfacecolor='white', markeredgewidth=2)
    
    # 双Y轴：地表水资源相关
    print("创建双Y轴...")
    ax_twin = ax.twinx()
    
    # 绘制同期地表水资源
    print("绘制同期地表水资源...")
    ax_twin.plot(df['年份'], df['地表水资源'], 's-', color=colors['tertiary'], 
                 linewidth=2.5, markersize=8, label='地表水资源（同期）',
                 markerfacecolor='white', markeredgewidth=2)
    
    # 绘制滞后1年地表水资源
    print("绘制滞后1年地表水资源...")
    ax_twin.plot(df_valid['年份'], df_valid['地表水资源_滞后1年'], '^-', color=colors['quaternary'], 
                 linewidth=2.5, markersize=8, label='地表水资源（滞后1年）',
                 markerfacecolor='white', markeredgewidth=2)
    
    # 设置标题和坐标轴
    print("设置标题和坐标轴...")
    ax.set_title('地表水资源（同期/滞后1年/滑动平均）与热岛强度关系', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('年份', fontsize=12, fontweight='medium')
    ax.set_ylabel('热岛强度', fontsize=12, fontweight='medium', color=colors['primary'])
    ax_twin.set_ylabel('地表水资源（亿m3）', fontsize=12, fontweight='medium', color=colors['tertiary'], labelpad=10)
    
    # 设置图例
    print("设置图例...")
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax_twin.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, fontsize=11, loc='upper left', 
              framealpha=0.9, edgecolor='white', shadow=True)
    
    # 设置网格
    print("设置网格...")
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    
    # 保存图片
    print("保存图片...")
    save_path = '地表水资源滞后效应分析.png'
    plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"图片已保存至: {save_path}")
    
    plt.close()
    print("图表绘制完成")

# 测试用例
if __name__ == '__main__':
    print("创建测试数据...")
    data = {
        '年份': [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
        '热岛强度大小': [0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333, 
                       0.412903226, 0.037634409, 0.221505376, 0.584408602],
        '地表水资源': [9.51, 6.85, 5.52, 14.46, 13.15, 19.69, 33.37, 14.02, 34.33],
        '地表水资源_滞后1年': [None, 9.51, 6.85, 5.52, 14.46, 13.15, 19.69, 33.37, 14.02]
    }
    
    df = pd.DataFrame(data)
    print(f"数据创建完成，共 {len(df)} 行")
    print("数据内容:")
    print(df)
    
    print("调用绘图函数...")
    plot_all_analysis(df)
    print("=== shui.py 执行结束 ===")
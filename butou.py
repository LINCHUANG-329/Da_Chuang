import matplotlib.pyplot as plt
import pandas as pd
import os
import sys

print("=== butou.py 开始执行 ===")
print(f"Python版本: {sys.version}")

# 设置matplotlib支持中文
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
print("已设置中文支持")

# 定义颜色
colors = {
    'primary': '#2E86AB',      # 热岛强度线条颜色
    'secondary': '#A23B72',    # 不透水面率颜色
}

# 创建数据
def create_data():
    print("创建数据...")
    # 年份数据
    years = list(range(2016, 2025))
    
    # 用户提供的不透水面率数据（%）
    impervious_rates = [15.37, 17.87, 15.21, 15.18, 15.18, 17.94, 18.05, 18.00, 17.96]
    
    # 使用用户提供的热岛强度真实数据
    heat_island_intensity = [0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333, 0.412903226, 0.037634409, 0.221505376, 0.584408602]
    
    # 创建DataFrame
    df = pd.DataFrame({
        '年份': years,
        '热岛强度': heat_island_intensity,
        '不透水面率': impervious_rates
    })
    
    print(f"数据创建完成，共 {len(df)} 行")
    print("数据内容:")
    print(df)
    return df

def plot_heat_island_impervious(df):
    print("开始绘制图表...")
    
    # 创建图表
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # 绘制热岛强度折线
    print("绘制热岛强度折线...")
    ax.plot(df['年份'], df['热岛强度'], 'o-', color=colors['primary'], 
            linewidth=3, markersize=10, label='热岛强度', 
            markerfacecolor='white', markeredgewidth=2)
    
    # 设置主Y轴（热岛强度）
    ax.set_ylabel('热岛强度（°C）', fontsize=12, fontweight='medium', color=colors['primary'])
    
    # 双Y轴：不透水面率
    print("创建双Y轴...")
    ax_twin = ax.twinx()
    
    # 绘制不透水面率折线
    print("绘制不透水面率折线...")
    ax_twin.plot(df['年份'], df['不透水面率'], 's-', color=colors['secondary'], 
                 linewidth=3, markersize=10, label='不透水面率(%)',
                 markerfacecolor='white', markeredgewidth=2)
    
    # 设置双Y轴（不透水面率）
    ax_twin.set_ylabel('不透水面率(%)', fontsize=12, fontweight='medium', color=colors['secondary'], labelpad=10)
    
    # 设置标题和坐标轴
    print("设置标题和坐标轴...")
    ax.set_title('2016-2024年沈阳市热岛强度与不透水面率关系', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('年份', fontsize=12, fontweight='medium')
    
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
    save_path = '沈阳市热岛强度与不透水面率关系.png'
    plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"图片已保存至: {save_path}")
    
    plt.close()
    print("图表绘制完成")

# 主函数
if __name__ == "__main__":
    # 创建数据
    df = create_data()
    
    # 绘制图表
    plot_heat_island_impervious(df)
    
    print("=== butou.py 执行结束 ===")

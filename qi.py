import matplotlib.pyplot as plt
import pandas as pd
import os

# 设置matplotlib支持中文
plt.rcParams['font.sans-serif'] = ['SimHei']  # 使用黑体
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 定义颜色
colors = {
    'primary': '#2E86AB',      # 热岛强度线条颜色
    'tertiary': '#A23B72',     # 空气质量指数（同期）颜色
    'quaternary': '#F18F01'    # 空气质量指数（滞后1年）颜色
}

def plot_all_analysis(df):
    print("开始绘制图表...")
    
    # 创建图表
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # 准备滞后数据
    df_lag = df.copy()
    df_lag['空气质量指数_滞后1年'] = df_lag['空气质量指数'].shift(1)
    df_valid_lag = df_lag.dropna(subset=['空气质量指数_滞后1年'])
    
    print("数据准备完成，有效滞后数据行数:", len(df_valid_lag))
    print("滞后数据:", df_valid_lag[['年份', '空气质量指数_滞后1年']].round(4).to_dict('list'))
    
    # 绘制热岛强度（主Y轴）
    ax.plot(df['年份'], df['热岛强度大小'], 'o-', color=colors['primary'], 
            linewidth=3, markersize=10, label='热岛强度', 
            markerfacecolor='white', markeredgewidth=2)
    ax.set_xlabel('年份', fontsize=12, fontweight='medium')
    ax.set_ylabel('热岛强度', fontsize=12, fontweight='medium', color=colors['primary'])
    ax.tick_params(axis='y', labelcolor=colors['primary'])
    
    # 创建双Y轴
    ax_twin = ax.twinx()
    
    # 绘制同期空气质量指数（次Y轴）
    ax_twin.plot(df['年份'], df['空气质量指数'], 's-', color=colors['tertiary'], 
                 linewidth=2.5, markersize=8, label='空气质量指数（同期）',
                 markerfacecolor='white', markeredgewidth=2)
    
    # 绘制滞后1年空气质量指数（次Y轴）
    ax_twin.plot(df_valid_lag['年份'], df_valid_lag['空气质量指数_滞后1年'], '^-', color=colors['quaternary'], 
                 linewidth=2.5, markersize=8, label='空气质量指数（滞后1年）',
                 markerfacecolor='white', markeredgewidth=2)
    
    ax_twin.set_ylabel('空气质量指数（无量纲）', fontsize=12, fontweight='medium', color=colors['tertiary'])
    ax_twin.tick_params(axis='y', labelcolor=colors['tertiary'])
    
    # 设置标题
    ax.set_title('空气质量指数（同期/滞后1年）与热岛强度关系', 
                 fontsize=16, fontweight='bold', pad=20)
    
    # 添加图例
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax_twin.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, fontsize=11, loc='upper right', 
              framealpha=0.9, edgecolor='white', shadow=True)
    
    # 添加网格
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
    ax.set_axisbelow(True)
    
    # 调整布局
    plt.tight_layout()
    
    # 保存图表
    current_dir = os.getcwd()
    save_path = os.path.join(current_dir, '空气质量指数滞后效应分析.png')
    print(f"保存路径: {save_path}")
    plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
    print("图片保存成功！")
    
    # 关闭图表
    plt.close()
    print("图表绘制完成！")

# 主程序
if __name__ == '__main__':
    print("程序开始运行...")
    
    # 构造数据
    data = {
        '年份': [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
        '热岛强度大小': [0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333, 
                       0.412903226, 0.037634409, 0.221505376, 0.584408602],
        '空气质量指数': [1.0, 0.696078431372549, 0.5073529411764706, 0.4117647058823529, 
                       0.3553921568627451, 0.21323529411764708, 0.0, 0.09803921568627451, 0.11274509803921567]
    }
    
    df = pd.DataFrame(data)
    print("数据构造完成:")
    print(df.round(4))
    
    # 计算滞后数据
    df['空气质量指数_滞后1年'] = df['空气质量指数'].shift(1)
    print("\n添加滞后数据:")
    print(df.round(4))
    
    # 绘制图表
    plot_all_analysis(df)
    
    print("程序运行结束！")
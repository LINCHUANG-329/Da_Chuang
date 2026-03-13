import pandas as pd

# ===================== 核心：空气质量指数计算模块（可独立运行） =====================
def calculate_air_quality_index():
    # 1. 定义原始数据（仅保留空气质量相关字段）
    data = {
        '年份': [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
        'PM2.5年均浓度': [66, 51, 41, 43, 42, 38, 32, 33, 34],
        'NO2年均浓度': [42, 40, 39, 36, 35, 33, 30, 32, 32]
    }
    df = pd.DataFrame(data)
    
    # 2. 定义归一化函数（消除量纲影响，核心函数）
    def normalize(series):
        """
        将数据归一化到0-1区间
        参数：series - pandas Series，待归一化的数值列
        返回：归一化后的Series
        """
        return (series - series.min()) / (series.max() - series.min())
    
    # 3. 计算PM2.5和NO2的归一化值
    df['PM2.5归一化'] = normalize(df['PM2.5年均浓度'])
    df['NO2归一化'] = normalize(df['NO2年均浓度'])
    
    # 4. 计算空气质量指数（等权重综合：PM2.5和NO2各占50%）
    df['空气质量指数'] = (df['PM2.5归一化'] + df['NO2归一化']) / 2
    
    # 5. 输出计算结果（清晰展示每一步）
    print("=== 空气质量指数计算结果 ===")
    print("原始数据 + 归一化值 + 综合指数：")
    print(df.round(4))  # 保留4位小数，便于查看
    
    # 6. 补充关键统计信息
    print("\n=== 关键统计信息 ===")
    print(f"PM2.5年均浓度范围：{df['PM2.5年均浓度'].min()} ~ {df['PM2.5年均浓度'].max()} μg/m³")
    print(f"NO2年均浓度范围：{df['NO2年均浓度'].min()} ~ {df['NO2年均浓度'].max()} μg/m³")
    print(f"空气质量指数范围：{df['空气质量指数'].min():.4f} ~ {df['空气质量指数'].max():.4f}")
    print(f"空气质量指数均值：{df['空气质量指数'].mean():.4f}")
    
    return df

# ===================== 执行计算 =====================
if __name__ == "__main__":
    # 调用函数计算并获取结果
    air_quality_df = calculate_air_quality_index()
    
    # 可选：保存结果到CSV文件（方便后续使用）
    air_quality_df.to_csv('空气质量指数计算结果.csv', index=False, encoding='utf-8-sig')
    print("\n✅ 计算结果已保存到：空气质量指数计算结果.csv")
from pyecharts import options as opts
from pyecharts.charts import Radar
from pyecharts.globals import ThemeType
import sys
import os

# 添加调试信息
print(f"Python版本: {sys.version}")
print(f"当前工作目录: {os.getcwd()}")
print("开始执行脚本...")

# ===================== 核心数据配置 =====================
# 1. 原始同期相关性数据（对应5个因子）
corr_data = [0.35, 0.183, 0.15, 0.3, 0.45]
print(f"原始相关性数据: {corr_data}")

# 2. 滞后1年相关性数据
lag_corr_data = [0.429, 0.738, 0.333, 0.214, 0.476]
print(f"滞后1年相关性数据: {lag_corr_data}")

# 3. 雷达图刻度设计：直接使用原始相关性数据（范围[0,1]）
print("使用原始相关性数据（范围[0,1]）...")

# 3. 雷达图指示器（因子名称+最大值+最小值，范围[0,1]，更适合当前数据）
indicator = [
    opts.RadarIndicatorItem(name="空气质量指数", max_=1, min_=0),
    opts.RadarIndicatorItem(name="地表水资源", max_=1, min_=0),
    opts.RadarIndicatorItem(name="绿化覆盖率", max_=1, min_=0),
    opts.RadarIndicatorItem(name="月均风速", max_=1, min_=0),
    opts.RadarIndicatorItem(name="月均日照时长", max_=1, min_=0),
]
print(f"雷达图指示器已创建（范围[0,1]）")

# ===================== 雷达图绘制 =====================
def create_corr_radar_chart():
    print("开始创建雷达图...")
    # 初始化雷达图
    radar = Radar(init_opts=opts.InitOpts(theme=ThemeType.LIGHT, width="800px", height="600px"))
    
    # 设置指示器
    radar.add_schema(
        schema=indicator,
        shape="polygon",
        splitarea_opt=opts.SplitAreaOpts(
            is_show=True, areastyle_opts=opts.AreaStyleOpts(opacity=0.1, color="#f0f0f0")
        ),
        axisline_opt=opts.AxisLineOpts(
            linestyle_opts=opts.LineStyleOpts(color="#999", width=2, opacity=0.7)  # 降低轴线颜色和透明度，使其更淡
        ),
        splitline_opt=opts.SplitLineOpts(
            linestyle_opts=opts.LineStyleOpts(color="#ddd", opacity=0.6)  # 降低分割线颜色和透明度，使其更淡
        )
    )
    
    # 添加同期相关性数据
    radar.add(
        series_name="同期相关性",
        data=[corr_data],
        color="#5599FF",  # 设置系列颜色
        linestyle_opts=opts.LineStyleOpts(width=2),
        areastyle_opts=opts.AreaStyleOpts(opacity=0.2),
        symbol="circle",
        label_opts=opts.LabelOpts(
            is_show=True,
            formatter=lambda params: f"{corr_data[params.data_index]:.3f}"
        ),
    )
    
    # 添加滞后1年相关性数据
    radar.add(
        series_name="滞后1年相关性",
        data=[lag_corr_data],
        color="#FF6B6B",  # 设置系列颜色
        linestyle_opts=opts.LineStyleOpts(width=2, type_="dashed"),
        areastyle_opts=opts.AreaStyleOpts(opacity=0.2),
        symbol="diamond",
        label_opts=opts.LabelOpts(
            is_show=True,
            formatter=lambda params: f"{lag_corr_data[params.data_index]:.3f}"
        ),
    )
    
    # 添加最外围边框（五角星）
    outer_border_data = [1.0] * len(indicator)  # 最外围的数据点
    radar.add(
        series_name="",  # 空名称，不显示在图例中
        data=[outer_border_data],
        color="#999",  # 淡色边框
        linestyle_opts=opts.LineStyleOpts(width=2, opacity=0.7),  # 淡色边框，降低不透明度
        areastyle_opts=opts.AreaStyleOpts(opacity=0),  # 不显示填充
        symbol="",  # 不显示数据点
        label_opts=opts.LabelOpts(is_show=False)  # 不显示标签
    )
    
    # 全局配置
    radar.set_global_opts(
        title_opts=opts.TitleOpts(
            title="各因子与热岛强度相关性雷达图",
            title_textstyle_opts=opts.TextStyleOpts(font_size=16, font_weight="bold"),
            pos_left="center",
            pos_top="10px"
        ),
        tooltip_opts=opts.TooltipOpts(
            trigger="item",
            formatter=lambda params: f"{params.name}<br/>{params.seriesName}：{corr_data[params.data_index]:.3f}" if params.seriesName == "同期相关性" else f"{params.name}<br/>{params.seriesName}：{lag_corr_data[params.data_index]:.3f}"
        ),
        legend_opts=opts.LegendOpts(
            is_show=True,
            pos_left="center",
            pos_bottom="10px",
            textstyle_opts=opts.TextStyleOpts(color="#333"),  # 设置图例文本颜色
        )
    )
    
    # 保存为HTML文件
    output_file = "热岛强度相关性雷达图.html"
    radar.render(output_file)
    print(f"雷达图已保存为：{os.path.abspath(output_file)}")
    return radar

# ===================== 执行绘制 =====================
if __name__ == "__main__":
    create_corr_radar_chart()
    print("脚本执行结束！")

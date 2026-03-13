from pyecharts import options as opts
from pyecharts.charts import Bar

# 定义数据
years = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
heat_island_intensity = [
    0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333,
    0.412903226, 0.037634409, 0.221505376, 0.584408602
]

# 直接创建HTML文件，完全手动定义ECharts配置
html_content = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>热岛强度变化趋势</title>
    <script src="https://cdn.jsdelivr.net/npm/echarts@5.4.3/dist/echarts.min.js"></script>
</head>
<body>
    <div id="chart" style="width: 800px; height: 500px;"></div>
    <script>
        var chart = echarts.init(document.getElementById('chart'));
        var option = {
            title: {
                text: '热岛强度变化趋势',
                left: 'center',
                textStyle: {
                    fontSize: 16,
                    fontWeight: 'bold'
                }
            },
            tooltip: {
                trigger: 'axis',
                axisPointer: {
                    type: 'cross',
                    crossStyle: {
                        color: '#999'
                    }
                },
                formatter: function(params) {
                    var result = params[0].name + '<br/>';
                    params.forEach(function(item) {
                        result += item.marker + item.seriesName + ': ' + item.value.toFixed(2) + '°C<br/>';
                    });
                    return result;
                }
            },
            color: ['rgba(50, 229, 255, 1)', 'rgba(250, 207, 18, 1)'],
            grid: {
                top: '15%',
                left: '10%',
                right: '10%',
                bottom: '15%',
                containLabel: true
            },
            xAxis: [
                {
                    type: 'category',
                    data: [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024],
                    name: '年份',
                    nameLocation: 'middle',
                    nameGap: 30,
                    axisLine: {
                        show: true,
                        lineStyle: {
                            color: '#7B68EE'
                        }
                    },
                    splitLine: {
                        show: false
                    },
                    axisPointer: {
                        type: 'shadow'
                    }
                }
            ],
            yAxis: [
                {
                    type: 'value',
                    name: '{legend|} {value|热岛强度（柱状图）}',
                    nameLocation: 'middle',
                    nameGap: 50,
                    axisLabel: {
                        color: '#FF6347'
                    },
                    axisLine: {
                        show: true,
                        lineStyle: {
                            color: '#FFDEAD'
                        }
                    },
                    splitLine: {
                        show: false
                    },
                    nameTextStyle: {
                        rich: {
                            legend: {
                                width: 12,
                                height: 4,
                                backgroundColor: 'rgba(50, 229, 255, 1)'
                            },
                            value: {
                                color: '#FF6347'
                            }
                        }
                    }
                },
                {
                    type: 'value',
                    name: '{legend|} {value|热岛强度（折线图）}',
                    nameLocation: 'middle',
                    nameGap: 50,
                    axisLabel: {
                        color: '#00BFFF'
                    },
                    axisLine: {
                        show: true,
                        lineStyle: {
                            color: '#66CDAA'
                        }
                    },
                    splitLine: {
                        lineStyle: {
                            color: '#E6E6FA',
                            width: 1,
                            type: 'solid'
                        }
                    },
                    nameTextStyle: {
                        rich: {
                            legend: {
                                width: 12,
                                height: 4,
                                backgroundColor: 'rgba(250, 207, 18, 1)'
                            },
                            value: {
                                color: '#CD853F'
                            }
                        }
                    }
                }
            ],
            series: [
                {
                    name: '热岛强度（柱状图）',
                    type: 'bar',
                    data: [0.239784946, 0.363978495, 0.713978495, 0.653225806, 0.483333333, 0.412903226, 0.037634409, 0.221505376, 0.584408602],
                    barWidth: 20,
                    itemStyle: {
                        borderRadius: 8,
                        color: new echarts.graphic.LinearGradient(1, 0, 0, 0, [
                            { offset: 0, color: 'rgba(50, 229, 255, 1)' },
                            { offset: 1, color: 'rgba(50, 229, 255, 0.8)' }
                        ])
                    }
                },
                {
                    name: '热岛强度（折线图）',
                    type: 'line',
                    yAxisIndex: 1,
                    data: [
                        {value: 0.239784946, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.363978495, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.713978495, itemStyle: {color: 'rgba(250, 207, 18, 1)'}, symbol: 'pin', symbolSize: 20, label: {show: true, formatter: '0.71°C', position: 'top', color: '#ff0000', fontWeight: 'bold'}},
                        {value: 0.653225806, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.483333333, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.412903226, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.037634409, itemStyle: {color: 'rgba(250, 207, 18, 1)'}, symbol: 'pin', symbolSize: 20, label: {show: true, formatter: '0.04°C', position: 'bottom', color: '#ff0000', fontWeight: 'bold'}},
                        {value: 0.221505376, itemStyle: {color: 'rgba(250, 207, 18, 1)'}},
                        {value: 0.584408602, itemStyle: {color: 'rgba(250, 207, 18, 1)'}}
                    ],
                    symbol: 'circle',
                    symbolSize: 8,
                    lineStyle: {
                        width: 3,
                        color: new echarts.graphic.LinearGradient(0, 1, 0, 0, [
                            {
                                offset: 0,
                                color: 'rgba(183, 75, 238)'
                            },
                            {
                                offset: 1,
                                color: 'rgba(250, 207, 18)'
                            }
                        ])
                    },
                    areaStyle: {
                        color: new echarts.graphic.LinearGradient(0, 1, 0, 0, [
                            {
                                offset: 0,
                                color: 'rgba(183, 75, 238, 0.2)'
                            },
                            {
                                offset: 1,
                                color: 'rgba(250, 207, 18, 0.5)'
                            }
                        ])
                    },
                    z: 10
                }
            ]
        };
        chart.setOption(option);
    </script>
</body>
</html>
"""

# 写入HTML文件
with open("heat_island_intensity_chart.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("图表已生成，文件名为：heat_island_intensity_chart.html")
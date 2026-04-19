# -*- coding: utf-8 -*-
"""
报告生成模块 - 负责生成HTML可视化报告
"""

from datetime import datetime
import os


class ReportGenerator:
    """报告生成器类"""

    def __init__(self, analyzer):
        """
        初始化报告生成器

        Args:
            analyzer: CommentAnalyzer实例，用于生成标签
        """
        self.analyzer = analyzer

    def generate_report(self, product_id, comments, analysis_result, output_dir="."):
        """
        生成HTML可视化报告

        Args:
            product_id: 商品ID
            comments: 评论列表
            analysis_result: 分析结果字典
            output_dir: 输出目录

        Returns:
            报告文件路径
        """
        print("\n📊 正在生成可视化报告...")

        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"京东评论分析报告_{product_id}_{timestamp}.html"
        filepath = os.path.join(output_dir, filename)

        # 生成HTML内容
        html = self._generate_html(product_id, comments, analysis_result)

        # 写入文件
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"✅ 报告生成完成：{filepath}")
        return filepath

    def _escape_js_string(self, s):
        """
        转义JavaScript字符串中的特殊字符

        Args:
            s: 原始字符串

        Returns:
            转义后的字符串
        """
        return s.replace('\\', '\\\\').replace('"', '\\"').replace("'", "\\'").replace('\n', '\\n')

    def _generate_tags(self, comment):
        """
        生成评论的标签HTML

        Args:
            comment: 评论字典

        Returns:
            标签HTML字符串
        """
        tags = []
        keywords = self.analyzer.analyze_keywords(comment)

        for keyword in keywords:
            tags.append(f'<span class="tag">{keyword}</span>')

        return ''.join(tags)

    def _generate_html(self, product_id, comments, analysis_result):
        """
        生成完整的HTML报告内容

        Args:
            product_id: 商品ID
            comments: 评论列表
            analysis_result: 分析结果字典

        Returns:
            HTML字符串
        """
        # 准备图表数据
        keyword_data = analysis_result['keywords'].most_common(10)
        keyword_names = [self._escape_js_string(k) for k, v in keyword_data]
        keyword_values = [v for k, v in keyword_data]

        # 准备痛点数据
        pain_data = analysis_result['pain_points']
        total_pain = sum(count for _, count in pain_data) if pain_data else 1

        # 生成HTML
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>京东商品评论分析报告</title>
    <script src="https://cdn.jsdelivr.net/npm/echarts@5.5.0/dist/echarts.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: "Microsoft YaHei", "PingFang SC", "Microsoft JhengHei", sans-serif;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            padding: 20px;
            line-height: 1.6;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5rem;
            margin-bottom: 10px;
            font-weight: 600;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}

        .stat-card {{
            background: white;
            padding: 25px 20px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.08);
            transition: transform 0.3s;
            cursor: default;
        }}

        .stat-card:hover {{
            transform: translateY(-5px);
        }}

        .stat-card h3 {{
            color: #666;
            margin-bottom: 10px;
            font-size: 0.95rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 500;
        }}

        .stat-card .number {{
            font-size: 2.2rem;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        .stat-card .sub-text {{
            margin-top: 8px;
            font-size: 0.85rem;
            color: #999;
        }}

        .stat-card.positive {{ border-bottom: 4px solid #00b894; }}
        .stat-card.neutral {{ border-bottom: 4px solid #fdcb6e; }}
        .stat-card.negative {{ border-bottom: 4px solid #e17055; }}

        .charts-section {{
            padding: 40px;
        }}

        .chart-container {{
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        }}

        .chart-container h2 {{
            color: #333;
            margin-bottom: 20px;
            text-align: center;
            font-size: 1.8rem;
            font-weight: 500;
        }}

        #sentimentChart, #keywordChart {{
            width: 100%;
            height: 400px;
        }}

        .section {{
            padding: 30px 40px;
        }}

        .section h2 {{
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
            font-size: 1.8rem;
            font-weight: 500;
        }}

        .comment-item {{
            background: #f8f9fa;
            padding: 20px;
            margin-bottom: 15px;
            border-radius: 10px;
            border-left: 4px solid #667eea;
            transition: transform 0.2s;
        }}

        .comment-item:hover {{
            transform: translateX(5px);
        }}

        .comment-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}

        .comment-score {{
            background: #667eea;
            color: white;
            padding: 5px 10px;
            border-radius: 5px;
            font-weight: bold;
        }}

        .negative-score {{
            background: #e17055;
        }}

        .comment-content {{
            color: #333;
            line-height: 1.8;
            margin-bottom: 10px;
        }}

        .pain-points {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}

        .pain-point-card {{
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 10px;
            padding: 20px;
            color: #856404;
            position: relative;
            overflow: hidden;
        }}

        .pain-point-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: #d63031;
        }}

        .pain-point-card h4 {{
            margin-bottom: 15px;
            color: #d63031;
            font-size: 1.2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}

        .pain-count {{
            background: #d63031;
            color: white;
            padding: 2px 8px;
            border-radius: 12px;
            font-size: 0.85rem;
        }}

        .progress-bar {{
            background: #e9ecef;
            height: 10px;
            border-radius: 5px;
            margin: 15px 0;
            overflow: hidden;
        }}

        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border-radius: 5px;
            transition: width 0.3s ease;
        }}

        .tag {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85rem;
            margin: 5px 5px 0 0;
        }}

        .footer {{
            text-align: center;
            padding: 30px;
            background: #f8f9fa;
            color: #666;
            margin-top: 20px;
        }}

        @media (max-width: 768px) {{
            .stats-grid {{
                grid-template-columns: repeat(2, 1fr);
            }}

            .pain-points {{
                grid-template-columns: 1fr;
            }}

            .header h1 {{
                font-size: 1.8rem;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 京东商品评论智能分析报告</h1>
            <p>基于AI深度分析的用户口碑洞察</p>
            <p style="opacity: 0.8; margin-top: 10px;">生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>

        <div class="stats-grid">
            <div class="stat-card">
                <h3>总评论数</h3>
                <div class="number">{analysis_result['total_comments']}</div>
                <div class="sub-text">全部评论</div>
            </div>
            <div class="stat-card positive">
                <h3>😊 好评</h3>
                <div class="number">{analysis_result['sentiment']['positive']}</div>
                <div class="sub-text">占比 {analysis_result['sentiment']['positive_rate']}</div>
            </div>
            <div class="stat-card neutral">
                <h3>😐 中性</h3>
                <div class="number">{analysis_result['sentiment']['neutral']}</div>
                <div class="sub-text">占比 {analysis_result['sentiment']['neutral_rate']}</div>
            </div>
            <div class="stat-card negative">
                <h3>😞 差评</h3>
                <div class="number">{analysis_result['sentiment']['negative']}</div>
                <div class="sub-text">占比 {analysis_result['sentiment']['negative_rate']}</div>
            </div>
        </div>

        <div class="charts-section">
            <div class="chart-container">
                <h2>😊 用户情感分布</h2>
                <div id="sentimentChart"></div>
            </div>

            <div class="chart-container">
                <h2>🔍 用户关注点TOP10</h2>
                <div id="keywordChart"></div>
            </div>
        </div>

        <div class="section">
            <h2>❌ 用户主要痛点汇总</h2>
            <div class="pain-points">
"""

        # 添加痛点卡片
        if pain_data:
            for point, count in pain_data[:6]:
                percentage = count / total_pain * 100
                html += f"""
                <div class="pain-point-card">
                    <h4>
                        {point}
                        <span class="pain-count">{count}次</span>
                    </h4>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {percentage}%"></div>
                    </div>
                    <p>在所有问题中占比 {percentage:.1f}%</p>
                </div>
                """
        else:
            html += '<p style="padding: 20px; color: #666;">暂无用户痛点数据</p>'

        html += """
            </div>
        </div>

        <div class="section">
            <h2>💬 差评详情展示</h2>
"""

        # 添加差评
        if analysis_result['negative_comments']:
            for i, comment in enumerate(analysis_result['negative_comments'][:10], 1):
                score_class = "negative-score" if comment.get('score', 5) <= 2 else ""
                html += f"""
            <div class="comment-item">
                <div class="comment-header">
                    <span>差评 #{i}</span>
                    <span class="comment-score {score_class}">{comment.get('score', 5)}.0分</span>
                </div>
                <div class="comment-content">
                    {self._escape_js_string(comment['content'])}
                </div>
                <div class="tags">
                    {self._generate_tags(comment)}
                </div>
            </div>
                """
        else:
            html += '<p style="padding: 20px; color: #666;">暂无差评数据</p>'

        html += """
        </div>

        <div class="footer">
            <p>© 2024 京东评论智能分析系统 | 基于Python爬虫技术</p>
            <p>本报告由AI自动生成，数据仅供参考</p>
        </div>
    </div>

    <script>
        // 情感分析饼图
        const sentimentChart = echarts.init(document.getElementById('sentimentChart'));
        sentimentChart.setOption({
            title: { text: '用户情感分布', left: 'center' },
            tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
            legend: { orient: 'vertical', left: 'left' },
            series: [{
                name: '情感分布',
                type: 'pie',
                radius: '50%',
                data: [
                    {value: """ + str(analysis_result['sentiment']['positive']) + """, name: '好评', itemStyle: {color: '#00b894'}},
                    {value: """ + str(analysis_result['sentiment']['neutral']) + """, name: '中性', itemStyle: {color: '#fdcb6e'}},
                    {value: """ + str(analysis_result['sentiment']['negative']) + """, name: '差评', itemStyle: {color: '#e17055'}}
                ],
                emphasis: {
                    itemStyle: {
                        shadowBlur: 10,
                        shadowOffsetX: 0,
                        shadowColor: 'rgba(0, 0, 0, 0.5)'
                    }
                }
            }]
        });

        // 关键词柱状图
        const keywordChart = echarts.init(document.getElementById('keywordChart'));
        keywordChart.setOption({
            title: { text: '用户关注点TOP10', left: 'center' },
            tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
            xAxis: { type: 'value', boundaryGap: [0, 0.1] },
            yAxis: {
                type: 'category',
                data: [""" + ', '.join(f'"{k}"' for k in keyword_names) + """],
                axisLabel: { interval: 0 }
            },
            series: [{
                name: '提及次数',
                type: 'bar',
                data: [""" + ', '.join(str(v) for v in keyword_values) + """],
                itemStyle: {
                    color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
                        {offset: 0, color: '#667eea'},
                        {offset: 1, color: '#764ba2'}
                    ])
                }
            }]
        });

        // 响应式调整
        window.addEventListener('resize', function() {
            sentimentChart.resize();
            keywordChart.resize();
        });
    </script>
</body>
</html>
        """

        return html

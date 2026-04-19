#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
京东商品评论智能分析 - 主运行脚本

功能：爬取京东商品评论，进行AI情感分析，生成可视化报告
"""

import sys
import os

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.scraper import JDCommentScraper
from src.analyzer import CommentAnalyzer
from src.reporter import ReportGenerator


def print_banner():
    """打印程序横幅"""
    print("=" * 60)
    print("🚀 京东商品评论智能分析系统")
    print("   爬取评论 · AI分析 · 可视化报告")
    print("=" * 60)


def get_user_input():
    """
    获取用户输入

    Returns:
        (url, max_pages): 商品URL和抓取页数
    """
    # 示例商品URL
    example_url = "https://item.jd.com/100278221408.html"
    print(f"\n示例商品URL：{example_url}")

    # 获取URL
    url = input("\n请输入京东商品URL（直接回车使用默认示例）：").strip()
    if not url:
        url = example_url
        print(f"✅ 使用示例：{url}")

    # 获取页数
    try:
        max_pages = int(input("要抓取的页数（默认5，最多10）：") or "5")
        max_pages = min(max_pages, 10)  # 限制最大页数
    except ValueError:
        max_pages = 5
        print("⚠️ 输入无效，使用默认值：5页")

    return url, max_pages


def print_summary(analysis_result):
    """
    打印分析结果摘要

    Args:
        analysis_result: 分析结果字典
    """
    print("\n" + "=" * 60)
    print("📊 分析结果摘要")
    print("=" * 60)
    print(f"总评论数：{analysis_result['total_comments']}")
    print(f"😊 好评：{analysis_result['sentiment']['positive']} 条 (占比 {analysis_result['sentiment']['positive_rate']})")
    print(f"😐 中性：{analysis_result['sentiment']['neutral']} 条 (占比 {analysis_result['sentiment']['neutral_rate']})")
    print(f"😞 差评：{analysis_result['sentiment']['negative']} 条 (占比 {analysis_result['sentiment']['negative_rate']})")

    print(f"\n🔍 主要关注点TOP5：")
    for i, (keyword, count) in enumerate(analysis_result['keywords'].most_common(5), 1):
        print(f"  {i}. {keyword}：{count}次")


def print_completion(report_file):
    """
    打印完成提示

    Args:
        report_file: 报告文件路径
    """
    print("\n" + "=" * 60)
    print("🎉 分析完成！")
    print("=" * 60)
    print(f"📊 HTML报告：{report_file}")
    print("\n💡 使用提示：")
    print("   1. 双击HTML文件即可查看交互式报告")
    print("   2. 报告支持手机、平板等各种设备")
    print("   3. 包含饼图、柱状图等多种可视化图表")


def print_error(error):
    """
    打印错误信息

    Args:
        error: 错误信息
    """
    print(f"❌ 运行出错：{error}")
    print("\n💡 故障排查：")
    print("   1. 请检查网络连接")
    print("   2. 确保输入的是有效的京东商品URL")
    print("   3. 如果持续失败，可能是京东API已更新")


def main():
    """主函数"""
    # 打印横幅
    print_banner()

    # 获取用户输入
    url, max_pages = get_user_input()

    # 创建各模块实例
    scraper = JDCommentScraper()
    analyzer = CommentAnalyzer()
    reporter = ReportGenerator(analyzer)

    try:
        # 提取商品ID
        product_id = scraper.get_product_id(url)
        if not product_id:
            print("❌ 无法从URL提取商品ID，请检查URL格式")
            return

        print(f"\n🎯 提取到商品ID：{product_id}")

        # 抓取评论
        comments = scraper.fetch_comments(product_id, max_pages)

        if not comments:
            print("❌ 未抓取到任何评论")
            return

        # AI分析
        analysis_result = analyzer.analyze_comments(comments)

        # 打印摘要
        print_summary(analysis_result)

        # 生成报告
        report_file = reporter.generate_report(product_id, comments, analysis_result)

        # 打印完成提示
        print_completion(report_file)

    except Exception as e:
        print_error(e)
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

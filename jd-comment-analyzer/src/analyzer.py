# -*- coding: utf-8 -*-
"""
分析模块 - 负责AI分析评论情感和关键词
"""

from collections import Counter
from .config import KEYWORDS, POSITIVE_WORDS, NEGATIVE_WORDS


class CommentAnalyzer:
    """评论分析器类"""

    def __init__(self):
        """初始化分析器"""
        self.keywords = KEYWORDS
        self.positive_words = POSITIVE_WORDS
        self.negative_words = NEGATIVE_WORDS

    def analyze_sentiment(self, comment):
        """
        分析评论的情感倾向

        Args:
            comment: 评论字典，包含content和score字段

        Returns:
            'positive'、'neutral' 或 'negative'
        """
        score = comment.get('score', 3)
        text = comment['content'].lower()

        # 优先根据评分判断
        if score >= 4:
            return "positive"
        elif score <= 2:
            return "negative"

        # 中性评分，根据内容判断
        pos_count = sum(1 for word in self.positive_words if word in text)
        neg_count = sum(1 for word in self.negative_words if word in text)

        if pos_count > neg_count:
            return "positive"
        elif neg_count > pos_count:
            return "negative"
        return "neutral"

    def analyze_keywords(self, comment):
        """
        分析评论中的关键词类别

        Args:
            comment: 评论字典

        Returns:
            关键词类别列表
        """
        text = comment['content']
        keywords_found = []

        # 遍历所有关键词类别
        for category, words in self.keywords.items():
            # 检查是否有匹配的关键词
            for word in words:
                if word in text:
                    keywords_found.append(category)
                    break  # 每个类别只添加一次

        return list(set(keywords_found))

    def analyze_comments(self, comments):
        """
        分析所有评论，生成完整的分析报告

        Args:
            comments: 评论列表

        Returns:
            包含分析结果的字典
        """
        print("\n🧠 AI正在分析评论...")

        # 统计数据
        sentiment_stats = Counter()      # 情感统计
        keyword_stats = Counter()        # 关键词统计
        negative_comments = []           # 差评列表
        positive_points = []             # 好评点
        pain_points = []                 # 痛点

        # 逐条分析评论
        for comment in comments:
            # 情感分析
            sentiment = self.analyze_sentiment(comment)
            sentiment_stats[sentiment] += 1

            # 关键词分析
            keywords = self.analyze_keywords(comment)
            keyword_stats.update(keywords)

            # 分类收集
            if sentiment == "negative":
                negative_comments.append(comment)
                pain_points.extend(keywords)
            elif sentiment == "positive":
                positive_points.extend(keywords)

        # 构建分析结果
        total_comments = len(comments)
        result = {
            'total_comments': total_comments,
            'sentiment': {
                'positive': sentiment_stats['positive'],
                'neutral': sentiment_stats['neutral'],
                'negative': sentiment_stats['negative'],
                # 各类评论占比
                'positive_rate': f"{sentiment_stats['positive']/total_comments*100:.1f}%" if total_comments > 0 else "0%",
                'neutral_rate': f"{sentiment_stats['neutral']/total_comments*100:.1f}%" if total_comments > 0 else "0%",
                'negative_rate': f"{sentiment_stats['negative']/total_comments*100:.1f}%" if total_comments > 0 else "0%"
            },
            'keywords': keyword_stats,
            'positive_points': Counter(positive_points).most_common(),
            'negative_comments': negative_comments,
            'pain_points': Counter(pain_points).most_common()
        }

        # 输出分析结果
        print("✅ AI分析完成！")
        print(f"   好评：{result['sentiment']['positive']}")
        print(f"   中性：{result['sentiment']['neutral']}")
        print(f"   差评：{result['sentiment']['negative']}")

        return result

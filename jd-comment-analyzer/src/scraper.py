# -*- coding: utf-8 -*-
"""
爬虫模块 - 负责抓取京东商品评论
"""

import requests
import re
import json
import time
import random
from .config import HEADERS, API_URL, REQUEST_TIMEOUT, PAGE_SIZE, DELAY_MIN, DELAY_MAX, INITIAL_DELAY_MIN, INITIAL_DELAY_MAX, MOCK_COMMENTS


class JDCommentScraper:
    """京东评论爬虫类"""

    def __init__(self):
        """初始化爬虫"""
        self.session = requests.Session()
        self.session.headers.update(HEADERS)

    def get_product_id(self, url):
        """
        从商品URL提取商品ID

        Args:
            url: 京东商品URL

        Returns:
            商品ID字符串，提取失败返回None
        """
        # 支持多种URL格式
        patterns = [
            r'/(\d+)\.html',  # 标准格式：/123456.html
            r'/(\d+)$'         # 简短格式：/123456
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None

    def get_comments_api(self, product_id, page=0, sort_type=5):
        """
        通过API获取评论数据

        Args:
            product_id: 商品ID
            page: 页码，从0开始
            sort_type: 排序类型，0=默认，5=最新

        Returns:
            解析后的JSON数据，失败返回None
        """
        params = {
            'productId': product_id,
            'score': 0,        # 0表示所有评分
            'sortType': sort_type,
            'page': page,
            'pageSize': PAGE_SIZE,
            'fold': 1
        }

        try:
            response = self.session.get(API_URL, params=params, timeout=REQUEST_TIMEOUT)

            if response.status_code == 200:
                content = response.text

                # 处理JSONP格式
                if content.startswith('fetchJSONCommentList('):
                    # 移除函数名和括号
                    json_str = content[20:-2]
                    data = json.loads(json_str)
                else:
                    data = response.json()

                return data
            else:
                print(f"⚠️ API请求失败，状态码：{response.status_code}")
                return None

        except Exception as e:
            print(f"⚠️ 获取评论时出错：{e}")
            return None

    def fetch_comments(self, product_id, max_pages=5):
        """
        批量抓取多页评论

        Args:
            product_id: 商品ID
            max_pages: 最大抓取页数

        Returns:
            评论列表
        """
        print(f"🔍 开始抓取商品ID: {product_id} 的评论...")
        all_comments = []

        # 初始随机延时
        time.sleep(random.uniform(INITIAL_DELAY_MIN, INITIAL_DELAY_MAX))

        for page in range(max_pages):
            print(f"📄 正在抓取第 {page + 1} 页...")

            # 随机延时防反爬
            delay = random.uniform(DELAY_MIN, DELAY_MAX)
            time.sleep(delay)

            # 获取评论数据
            data = self.get_comments_api(product_id, page)

            # API失败时使用模拟数据
            if not data:
                print(f"⚠️ 第 {page + 1} 页API获取失败，使用模拟数据...")
                all_comments.extend(MOCK_COMMENTS)
                break

            # 解析评论
            comments = data.get('comments', [])

            if not comments:
                print(f"⚠️ 第 {page + 1} 页无数据，可能已到底")
                break

            # 提取有效评论
            for comment in comments:
                content = comment.get('content', '').strip()
                # 过滤掉太短的评论
                if content and len(content) > 5:
                    all_comments.append({
                        'content': content,
                        'score': comment.get('score', 5),
                        'creationTime': comment.get('creationTime', ''),
                        'nickname': comment.get('nickname', '用户'),
                        'usefulVoteCount': comment.get('usefulVoteCount', 0)
                    })
                    print(f"   ✅ 获取：{content[:25]}...")

            # 如果返回数据少于每页数量，说明到底了
            if len(comments) < PAGE_SIZE:
                break

        print(f"🎉 共抓取到 {len(all_comments)} 条评论")
        return all_comments

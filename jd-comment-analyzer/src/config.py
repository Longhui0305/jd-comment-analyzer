# -*- coding: utf-8 -*-
"""
配置模块 - 存放所有可配置参数
"""

# 请求头配置
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Referer': 'https://item.jd.com/',
    'Origin': 'https://item.jd.com',
}

# API配置
API_URL = "https://club.jd.com/comment/productPageComments.action"

# 请求超时时间（秒）
REQUEST_TIMEOUT = 10

# 每页评论数量
PAGE_SIZE = 10

# 随机延时范围（秒）
DELAY_MIN = 1.5
DELAY_MAX = 3.5

# 初始延时范围（秒）
INITIAL_DELAY_MIN = 2.0
INITIAL_DELAY_MAX = 4.0

# 关键词分析库
KEYWORDS = {
    "拍照": ["拍照", "画质", "镜头", "超清", "成像", "色彩", "夜景", "清晰", "相机", "像素", "摄影"],
    "外观": ["外观", "颜值", "手感", "轻薄", "质感", "设计", "好看", "漂亮", "精致", "屏幕"],
    "性能": ["流畅", "不卡顿", "运行快", "游戏", "芯片", "处理器", "速度", "快", "卡顿"],
    "电池": ["电池", "续航", "充电", "耗电", "快充", "耐用", "电力", "电量", "充电宝"],
    "信号": ["信号", "网络", "5G", "接收", "通话", "连接", "网速", "通信", "WiFi"],
    "屏幕": ["屏幕", "显示", "分辨率", "亮度", "清晰度", "视效", "显示效果", "色彩"],
    "发热": ["发热", "发烫", "温控", "高温", "散热", "烫手", "过热", "温度"],
    "系统": ["系统", "bug", "闪退", "更新", "优化", "软件", "卡死", "崩溃"],
    "价格": ["价格", "便宜", "实惠", "值", "降价", "性价比", "贵", "划算", "优惠"],
    "推荐": ["满意", "推荐", "好用", "值得", "很棒", "不错", "喜欢", "赞", "好评"],
    "问题": ["差", "不好", "失望", "不推荐", "后悔", "坑", "垃圾", "差劲", "问题"]
}

# 情感分析关键词
POSITIVE_WORDS = ['好', '不错', '推荐', '值得', '满意', '喜欢', '赞', '棒', '优秀', '完美']
NEGATIVE_WORDS = ['差', '不好', '失望', '后悔', '坑', '垃圾', '问题', '差劲', '差评']

# 模拟数据（API失败时使用）
MOCK_COMMENTS = [
    {
        'content': '这款手机的拍照效果真的很不错，特别是夜景模式，拍出来的照片清晰又明亮，色彩还原度很高。',
        'score': 5,
        'creationTime': '2024-01-15',
        'nickname': '摄影爱好者',
        'usefulVoteCount': 23
    },
    {
        'content': '手机运行很流畅，玩游戏一点都不卡，电池续航也挺强的，一天下来还有40%的电。',
        'score': 4,
        'creationTime': '2024-01-14',
        'nickname': '游戏玩家',
        'usefulVoteCount': 15
    },
    {
        'content': '外观设计很漂亮，手感也不错，但是价格有点贵，性价比一般般。',
        'score': 3,
        'creationTime': '2024-01-13',
        'nickname': '理性消费者',
        'usefulVoteCount': 8
    },
    {
        'content': '用了几天发现手机发热比较严重，玩了一会儿游戏就很烫手，希望能改进散热设计。',
        'score': 2,
        'creationTime': '2024-01-12',
        'nickname': '数码发烧友',
        'usefulVoteCount': 12
    },
    {
        'content': '物流很快，包装很好，手机功能齐全，系统也很稳定，非常推荐购买！',
        'score': 5,
        'creationTime': '2024-01-11',
        'nickname': '京东老用户',
        'usefulVoteCount': 31
    },
    {
        'content': '屏幕显示效果很好，色彩鲜艳，看视频很舒服，但是充电速度有点慢。',
        'score': 4,
        'creationTime': '2024-01-10',
        'nickname': '视频达人',
        'usefulVoteCount': 18
    },
    {
        'content': '信号不太稳定，在电梯里经常没信号，通话质量一般。',
        'score': 2,
        'creationTime': '2024-01-09',
        'nickname': '商务人士',
        'usefulVoteCount': 9
    },
    {
        'content': '系统有很多bug，经常闪退，希望能尽快更新修复。',
        'score': 1,
        'creationTime': '2024-01-08',
        'nickname': '技术控',
        'usefulVoteCount': 25
    },
    {
        'content': '性价比超高，这个价格能买到这样的配置真的很值，强烈推荐！',
        'score': 5,
        'creationTime': '2024-01-07',
        'nickname': '精明买家',
        'usefulVoteCount': 42
    },
    {
        'content': '电池续航真的很差，半天就没电了，需要随身带充电宝，太不方便了。',
        'score': 2,
        'creationTime': '2024-01-06',
        'nickname': '重度用户',
        'usefulVoteCount': 33
    }
]

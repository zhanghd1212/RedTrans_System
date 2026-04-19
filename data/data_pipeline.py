"""
文件名: data_pipeline.py
功能: SNS社交网络文本数据清洗流水线
对应论文章节: 第3章 3.3.1 数据清洗与预处理
"""

import re
import emoji
import pandas as pd

class SNSDataCleaner:
    def __init__(self):
        # 编译正则表达式以提高效率
        self.url_pattern = re.compile(r'https?://[^\s]+|www\.[^\s]+')
        self.mention_pattern = re.compile(r'@[^\s]+')
        self.hashtag_pattern = re.compile(r'#[^\s]+')
        # 匹配连续重复超过3次的字符 (如 waaaaa -> waaa)
        self.repeat_pattern = re.compile(r'(.)\1{3,}') 

    def clean_text(self, text: str) -> str:
        """
        执行完整的清洗流程
        """
        if pd.isna(text):
            return ""
            
        # 1. 处理URL：替换为 <URL> 占位符
        text = self.url_pattern.sub('<URL>', text)
        
        # 2. 处理提及和话题：替换为 <MENTION> 和 <HASHTAG>
        text = self.mention_pattern.sub('<MENTION>', text)
        text = self.hashtag_pattern.sub('<HASHTAG>', text)
        
        # 3. Emoji处理：转换为语义描述
        # 例如：😂 -> [Face with Tears of Joy]
        text = emoji.demojize(text, language='en')
        
        # 4. 规范化重复字符 (解决复审要求的正则细节)
        # 保留最多3个重复字符，去除过多的语气拖长
        text = self.repeat_pattern.sub(r'\1\1\1', text)
        
        # 5. 去除多余空白
        text = ' '.join(text.split())
        
        return text

    def analyze_distribution(self, df: pd.DataFrame):
        """
        生成数据分布统计 (用于复审要求的饼状图数据)
        """
        total = len(df)
        stats = {
            'contains_url': (df['text'].str.contains('http')).sum(),
            'contains_emoji': (df['text'].str.contains('[\U00010000-\U0010ffff]', regex=True, na=False)).sum(),
            'contains_slang': 0 # 这里需要接入你的俚语词典匹配逻辑
        }
        # 计算比例
        ratios = {k: v/total for k, v in stats.items()}
        return ratios

# --- 模拟运行 (论文中不需要写这部分，仅用于生成数据) ---
if __name__ == "__main__":
    cleaner = SNSDataCleaner()
    
    # 示例数据 (模拟你的原始数据)
    sample_data = [
        "家人们谁懂啊,真的栓Q了人😂😂😂 http://example.com",
        "这波操作 yyds,直接破防了!!!",
        "今天加班到深夜💔，只想睡觉🛌。"
    ]
    
    print("清洗前 vs 清洗后对比：")
    for raw in sample_data:
        cleaned = cleaner.clean_text(raw)
        print(f"原始: {raw}")
        print(f"清洗: {cleaned}\n")
        
    # 这里可以输出一个CSV供你画图
    # df.to_csv("../docs/thesis_charts/cleaned_data_sample.csv")
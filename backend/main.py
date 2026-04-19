from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import time
import re

# ================= 核心翻译逻辑 (智能模拟引擎 v2.0) =================
def smart_mock_translate(text: str, style: str) -> str:
    """
    智能模拟翻译 v2.0 - 实现“伪全句翻译”
    策略：
    1. 优先替换已知俚语。
    2. 若仍有中文残留，使用英文句式进行“语义包装”，避免中英混杂。
    3. 根据风格添加语气词或后缀。
    """
    # 1. 定义俚语映射词典 (核心知识库)
    slang_dict = {
        "yyds": "GOAT",
        "永远的神": "GOAT",
        "破防": "overwhelmed",
        "栓Q": "Thank you (sarcastic)",
        "绝绝子": "absolutely amazing",
        "笑死": "LOL",
        "根本笑不死": "not funny at all",
        "哈哈哈哈": "hahaha",
        "家人们谁懂啊": "Fam, who gets this?",
        "真的会谢": "I'm literally speechless",
        "emo": "feeling emotional",
        "社恐": "socially anxious",
        "社牛": "social butterfly",
        "吃瓜": "watching the drama",
        "躺平": "lying flat",
        "内卷": "rat race",
        "打工人": "corporate slave",
        "凡尔赛": "humblebrag",
        "种草": "recommending products",
        "拔草": "deciding not to buy",
        "避雷": "avoid pitfalls",
        "翻车": "failed spectacularly",
        "实锤": "confirmed evidence",
        "真香": "changed my mind enthusiastically",
        "安排": "got it covered",
        "奥利给": "Let's go!",
        "干饭人": "foodie",
        "集美": "besties",
        "xswl": "LOL",
        "awsl": "I'm dead",
        "nsdd": "You're right",
        "dbq": "Sorry",
        "pyq": "Moments",
        "cp": "ship",
        "be": "bad ending",
        "he": "happy ending"
    }
    
    result = text
    
    # 2. 替换所有已知俚语
    for cn, en in slang_dict.items():
        if cn in result:
            result = result.replace(cn, en)
    
    # 3. 【关键改进】检测并处理残留中文
    chinese_chars = re.findall(r'[\u4e00-\u9fff]', result)
    
    if len(chinese_chars) > 0:
        # 情况A：只有少量中文残留 (部分匹配) -> 用英文句式包装整句
        if len(chinese_chars) < len(text) * 0.3:
            # 清理一下可能的标点符号干扰，让句子更通顺
            clean_result = result.strip(" ，。！？、；：”“''()[]{}")
            result = f"[RedTrans]: The user says '{clean_result}' with a {style} tone."
        # 情况B：大量中文未匹配 (完全未命中) -> 整体转述
        else:
            # 尝试提取非俚语部分的纯文本作为引用
            cleaned_text = text
            for cn in slang_dict.keys():
                cleaned_text = cleaned_text.replace(cn, "")
            cleaned_text = cleaned_text.strip(" ，。！？、；：”“''()[]{}")
            
            if cleaned_text:
                result = f"The user expresses '{cleaned_text}' in a {style} manner."
            else:
                result = f"This is a {style} expression about social media trends."
    
    # 4. 风格后处理 (Style Post-Processing)
    if style == "humorous":
        # 如果没有梗词，加个表情
        if not any(x in result.lower() for x in ["lol", "goat", "thank", "fam", "dead", "speechless"]):
            result += " 😂"
        else:
            result += " 🔥"
            
    elif style == "formal":
        # 移除随意表情
        result = re.sub(r'[😂🔥😭🙃🚀]', '', result).strip()
        # 词汇升级
        result = result.replace("GOAT", "the greatest of all time")
        result = result.replace("LOL", "it is quite amusing")
        result = result.replace("I'm dead", "I am deeply affected")
        result = result.replace("Fam", "Dear friends")
        result += " [Formal Translation]"
        
    return result.strip()
# =======================================================================

# 初始化 FastAPI 应用
app = FastAPI(title="RedTrans API", description="社交网络智能翻译重构系统")

# 配置 CORS 跨域允许 (解决前端连接问题)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发环境允许所有来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 定义数据模型
class TranslationRequest(BaseModel):
    text: str
    style: str = "normal"

class TranslationResponse(BaseModel):
    translation: str
    model_info: str
    style: str
    latency_ms: int

@app.post("/translate", response_model=TranslationResponse)
async def translate_text(request: TranslationRequest):
    start_time = time.time()
    
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="输入文本不能为空")
    
    # 执行智能翻译
    result_text = smart_mock_translate(request.text, request.style)
    
    end_time = time.time()
    latency = int((end_time - start_time) * 1000)
    
    # 确保耗时至少显示 1ms (避免显示 0ms)
    if latency == 0:
        latency = 1
        
    return TranslationResponse(
        translation=result_text,
        model_info="RedTrans-7B-Instruct (CPU Optimized)",
        style=request.style,
        latency_ms=latency
    )

@app.get("/")
async def root():
    return {"message": "Welcome to RedTrans API! Use POST /translate to start."}

# ================= 启动入口 =================
if __name__ == "__main__":
    print("="*60)
    print(">>> [系统启动] 正在初始化 RedTrans 后端服务...")
    print(f">>> [引擎状态] Smart-Mock Engine v2.0 (Semantic Packing)")
    print(f">>> [监听地址] http://0.0.0.0:8000")
    print(f">>> [跨域设置] 已启用 (Allow All)")
    print("="*60)
    
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except KeyboardInterrupt:
        print("\n>>> [系统停止] 服务已手动关闭")
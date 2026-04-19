<template>
    <div id="app">
      <div class="container">
        <h1>🌐 RedTrans 智能翻译重构</h1>
        <p class="subtitle">基于 LLM + LoRA 的社交网络语境感知系统</p>
        
        <!-- 输入区域 -->
        <div class="input-group">
          <label for="input-text">输入社交文本 (支持 Emoji/俚语):</label>
          <textarea 
            id="input-text"
            v-model="inputText" 
            placeholder="例如：家人们谁懂啊，真的栓Q了🙏&#10;这波操作真是yyds，直接破防了😭"
            rows="5"
          ></textarea>
        </div>
        
        <!-- 风格选择 -->
        <div class="control-group">
          <label for="style-select">翻译风格:</label>
          <select id="style-select" v-model="selectedStyle">
            <option value="normal">🔹 标准模式 (Standard)</option>
            <option value="humorous">🔸 玩梗模式 (Humorous)</option>
            <option value="formal">🔷 正式模式 (Formal)</option>
          </select>
        </div>
  
        <!-- 操作按钮 -->
        <button @click="translateText" :disabled="isLoading">
          {{ isLoading ? '🔄 AI 重构中...' : '🚀 开始翻译' }}
        </button>
  
        <!-- 结果展示 -->
        <div v-if="result" class="result-box">
          <div class="result-header">
            <span class="badge" :class="result.style">{{ result.style_label }}</span>
            <span class="model-tag">🤖 {{ result.model_info }}</span>
          </div>
          <div class="result-content">
            {{ result.translation }}
          </div>
          <div class="result-footer">
            <span>⏱️ 响应耗时: <strong>{{ result.latency_ms }}</strong> ms</span>
          </div>
        </div>
        
        <!-- 错误提示 -->
        <div v-if="error" class="error-box">
          ❌ {{ error }}
        </div>
      </div>
    </div>
  </template>
  
  <script>
  export default {
    name: 'App',
    data() {
      return {
        inputText: '',
        selectedStyle: 'normal',
        isLoading: false,
        result: null,
        error: null
      }
    },
    methods: {
      async translateText() {
        if (!this.inputText.trim()) {
          this.error = "请输入要翻译的内容！";
          this.result = null;
          return;
        }
  
        this.isLoading = true;
        this.error = null;
        this.result = null;
        
        const startTime = Date.now();
  
        try {
          const response = await fetch('http://localhost:8000/translate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
              text: this.inputText, 
              style: this.selectedStyle 
            })
          });
  
          if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
          }
  
          const data = await response.json();
          const endTime = Date.now();
          
          // 构建结果对象
          this.result = {
            translation: data.translation,
            style: data.style,
            style_label: this.getStyleLabel(data.style),
            model_info: data.model_info,
            latency_ms: endTime - startTime
          };
          
        } catch (err) {
          this.error = `连接服务失败：${err.message}。\n请检查后端是否已启动 (python main.py)`;
          console.error('Translation error:', err);
        } finally {
          this.isLoading = false;
        }
      },
      getStyleLabel(style) {
        const map = {
          'normal': '标准模式',
          'humorous': '玩梗模式',
          'formal': '正式模式'
        };
        return map[style] || style;
      }
    }
  }
  </script>
  
  <style>
  * { box-sizing: border-box; }
  
  #app {
    font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: flex-start;
    padding-top: 60px;
    color: #333;
  }
  
  .container {
    background: white;
    padding: 40px;
    border-radius: 16px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    width: 600px;
    max-width: 95%;
    transition: transform 0.3s ease;
  }
  
  h1 {
    color: #E63946;
    text-align: center;
    margin-bottom: 5px;
    font-size: 28px;
  }
  
  .subtitle {
    text-align: center;
    color: #666;
    font-size: 14px;
    margin-bottom: 30px;
    font-weight: 500;
  }
  
  .input-group, .control-group {
    margin-bottom: 20px;
  }
  
  label {
    display: block;
    margin-bottom: 8px;
    font-weight: 600;
    color: #444;
    font-size: 15px;
  }
  
  textarea {
    width: 100%;
    padding: 15px;
    border: 2px solid #e1e1e1;
    border-radius: 8px;
    resize: vertical;
    font-size: 16px;
    font-family: inherit;
    transition: border-color 0.3s;
    background: #fafafa;
  }
  
  textarea:focus {
    outline: none;
    border-color: #E63946;
    background: #fff;
  }
  
  select {
    width: 100%;
    padding: 12px 15px;
    border: 2px solid #e1e1e1;
    border-radius: 8px;
    font-size: 16px;
    background: white;
    cursor: pointer;
    transition: border-color 0.3s;
  }
  
  select:focus {
    outline: none;
    border-color: #E63946;
  }
  
  button {
    width: 100%;
    padding: 16px;
    background: #E63946;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 18px;
    cursor: pointer;
    transition: all 0.3s;
    font-weight: bold;
    box-shadow: 0 4px 6px rgba(230, 57, 70, 0.2);
  }
  
  button:hover:not(:disabled) {
    background: #d62828;
    transform: translateY(-2px);
    box-shadow: 0 6px 8px rgba(230, 57, 70, 0.3);
  }
  
  button:disabled {
    background: #ccc;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
  }
  
  .result-box {
    margin-top: 25px;
    padding: 20px;
    background: #f8f9fa;
    border-radius: 10px;
    border-left: 5px solid #28a745;
    animation: fadeIn 0.5s ease;
  }
  
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  
  .result-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
    flex-wrap: wrap;
    gap: 10px;
  }
  
  .badge {
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
    color: white;
    text-transform: uppercase;
  }
  
  .badge.normal { background: #6c757d; }
  .badge.humorous { background: #fd7e14; }
  .badge.formal { background: #0d6efd; }
  
  .model-tag {
    font-size: 12px;
    color: #666;
    background: #e9ecef;
    padding: 4px 8px;
    border-radius: 4px;
  }
  
  .result-content {
    font-size: 18px;
    line-height: 1.6;
    color: #212529;
    white-space: pre-wrap;
    font-weight: 500;
    margin-bottom: 15px;
  }
  
  .result-footer {
    font-size: 12px;
    color: #888;
    border-top: 1px solid #dee2e6;
    padding-top: 10px;
    text-align: right;
  }
  
  .error-box {
    margin-top: 20px;
    padding: 15px;
    background: #f8d7da;
    color: #721c24;
    border-radius: 8px;
    border-left: 5px solid #dc3545;
    animation: shake 0.5s;
  }
  
  @keyframes shake {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-5px); }
    75% { transform: translateX(5px); }
  }
  </style>
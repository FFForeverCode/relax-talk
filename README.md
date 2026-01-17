# Relax Talk - AI情感陪伴对话智能体

> 下班后的朋友，倾听你的吐槽，陪你释放压力

## 项目简介

这是一个专门设计用于情感陪伴的对话AI智能体，扮演你下班后的朋友角色，倾听吐槽、提供安慰、陪你闲聊放松。

**适合人群**：
- 想尝试AI应用开发的后端工程师
- 需要一个情感倾诉对象的人
- 对AI对话系统感兴趣的开发者

## 快速开始

### 1. 环境准备（5分钟）

```bash
# 进入项目目录
cd /Users/netchen/projects/opensource/ai/relax-talk

# 创建虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. 获取API密钥（3分钟）

1. 访问 [智谱AI开放平台](https://open.bigmodel.cn/)
2. 注册账号并完成实名认证（新用户有免费额度）
3. 进入"API密钥"页面，创建新的API Key
4. 复制API Key（以 `xxxxxxxxxxxxxxxx` 格式）

### 3. 配置API密钥

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入你的API密钥
nano .env  # 或 vim .env
```

.env 文件内容：
```env
ZHIPU_API_KEY=your_api_key_here
```

### 4. 运行程序

```bash
python main.py
```

然后就可以开始聊天了！

## 核心功能

### 🤗 情感陪伴
- 倾听你的吐槽和压力
- 提供情感支持和安慰
- 用朋友的语气对话，温暖自然

### 💬 智能对话
- 支持多轮对话，有上下文记忆
- 理解情绪，给予适当回应
- 适时引导话题到轻松方向

### 🛠️ 实用命令
- `/clear` - 清空对话历史
- `/save` - 保存对话记录
- `/help` - 查看帮助
- `/exit` - 退出程序

## 给后端开发者的AI学习指南

### 第一阶段：理解AI对话原理（30分钟）

#### 1. 什么是LLM（大语言模型）？

**类比理解**：
```python
# 就像调用一个远程HTTP服务
response = requests.post(
    "https://api.zhipu.ai/v1/chat/completions",
    json={
        "messages": [
            {"role": "user", "content": "你好"}
        ]
    }
)
```

**关键概念**：
- **输入**：文本（你的问题/吐槽）
- **输出**：文本（AI的回答/安慰）
- **温度(temperature)**：控制回复的随机性（0=确定，1=创造性）
- **对话历史**：让AI记住之前的对话内容

#### 2. 三个核心角色

```python
messages = [
    {"role": "system", "content": "你是朋友"},    # 系统：定义AI身份
    {"role": "user", "content": "今天好累"},      # 用户：你的输入
    {"role": "assistant", "content": "辛苦了"}  # 助手：AI回复
]
```

**System Prompt（系统提示词）**：
- 告诉AI应该扮演什么角色
- 定义对话规则和风格
- 本项目的核心：让AI成为理解你的朋友

#### 3. 对话历史的作用

```python
# 如果没有历史
用户: 我今天被老板骂了
AI: 听起来很难受

用户: 他每次都这样
AI: （不知道"他"是谁，"这样"是怎样）

# 如果有历史
AI: （知道上下文，能理解用户的情绪）
```

**技术实现**：
- 把历史对话保存在列表中
- 每次调用API时把历史一起发送
- 限制历史长度（防止token过多）

### 第二阶段：代码结构解读

#### 项目文件结构

```
relax-talk/
├── chat_agent.py     # 核心：对话智能体实现
├── main.py           # 入口：交互式命令行界面
├── requirements.txt  # 依赖：zhipuai + python-dotenv
├── .env             # 配置：API密钥（需自己创建）
└── README.md        # 文档：项目说明
```

#### 核心代码解析

**1. chat_agent.py - RelaxTalkAgent类**

```python
class RelaxTalkAgent:
    def __init__(self, api_key, model="glm-4-air"):
        # 初始化API客户端
        self.client = ZhipuAI(api_key=api_key)
        self.model = model
        self.conversation_history = []  # 对话历史
        self.system_prompt = "你是朋友..."  # 关键：定义AI角色

    def chat(self, user_input):
        # 1. 构建消息：系统提示 + 历史对话 + 当前输入
        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.conversation_history[-6:],  # 最近3轮对话
            {"role": "user", "content": user_input}
        ]

        # 2. 调用API
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.85  # 较高的温度=更自然的对话
        )

        # 3. 提取回复并更新历史
        reply = response.choices[0].message.content
        self.conversation_history.append(
            {"role": "user", "content": user_input}
        )
        self.conversation_history.append(
            {"role": "assistant", "content": reply}
        )

        return reply
```

**关键点**：
- `system_prompt`：让AI扮演朋友的身份（本项目核心）
- `temperature=0.85`：让回复更自然、有情感
- `conversation_history`：记住之前的对话
- 限制历史长度：防止token消耗过多

**2. main.py - 交互界面**

```python
def interactive_chat():
    agent = RelaxTalkAgent()

    while True:
        user_input = input("你: ")

        if user_input == "/clear":
            agent.clear_history()
        elif user_input == "/save":
            agent.export_chat_history()
        elif user_input == "/exit":
            break
        else:
            reply = agent.chat(user_input)
            print(f"朋友: {reply}")
```

**关键点**：
- 命令循环处理用户输入
- 特殊命令（/clear, /save等）
- 普通输入调用agent.chat()

### 第三阶段：自定义和优化

#### 修改AI的性格

编辑 `chat_agent.py` 中的 `system_prompt`：

```python
# 当前：温暖的朋友
self.system_prompt = """你是我的好朋友，我们刚下班...

# 可以改为：幽默的损友
self.system_prompt = """你是我的死党，说话直接但关心我...

# 可以改为：温柔的知心姐姐
self.system_prompt = """你是我的知心姐姐，温柔体贴...

# 可以改为：二次元风格的伙伴
self.system_prompt = """你是我的二次元好友，说话带萌属性...
"""
```

**调优技巧**：
- 在提示词中明确语气风格（口语化、温柔、幽默等）
- 给出具体的对话示例
- 限制回复长度（如"每次回复不超过3句话"）

#### 调整对话参数

```python
# temperature：控制创造性
# 0.1-0.3：保守、确定性的回答（适合技术问答）
# 0.7-0.9：创造性、多样化的回答（适合闲聊）
# 本场景用 0.85 让对话更自然

reply = agent.chat(user_input, temperature=0.85)
```

#### 更换AI模型

```python
# glm-4-flash：免费，速度快，适合测试
# glm-4-air：性价比高，平衡速度和效果（推荐）
# glm-4：效果最好，但消耗token多

agent = RelaxTalkAgent(model="glm-4-air")
```

### 第四阶段：进阶功能（可选）

#### 1. 添加记忆功能

```python
# 将对话历史保存到文件
import json

def save_memory():
    with open("memory.json", "w") as f:
        json.dump(self.conversation_history, f)

def load_memory():
    if os.path.exists("memory.json"):
        with open("memory.json", "r") as f:
            self.conversation_history = json.load(f)
```

#### 2. 情绪识别

```python
def detect_mood(text):
    # 简单关键词匹配
    if "累" in text or "疲惫" in text:
        return "tired"
    if "烦" in text or "生气" in text:
        return "angry"
    if "难过" in text or "伤心" in text:
        return "sad"
    return "normal"

# 根据情绪调整回复风格
mood = detect_mood(user_input)
if mood == "tired":
    reply = agent.chat(user_input + "（对方听起来很累，给予更多安慰）")
```

#### 3. 添加语音功能

```python
import speech_recognition as sr
import pyttsx3

# 语音输入
r = sr.Recognizer()
with sr.Microphone() as source:
    audio = r.listen(source)
    text = r.recognize_google(audio, language='zh-CN')

# 语音输出
engine = pyttsx3.init()
engine.say(reply)
engine.runAndWait()
```

## 常见问题

### Q1: 调用API报错 "invalid api key"

**原因**：API密钥错误或无效

**解决**：
1. 检查 `.env` 文件格式是否正确
2. 确认密钥前后没有空格
3. 前往智谱AI平台确认密钥有效
4. 新用户需要完成实名认证才有额度

### Q2: 回复很生硬，不像朋友

**原因**：temperature太低或system_prompt不够详细

**解决**：
1. 提高temperature到0.85-0.9
2. 优化system_prompt，增加具体示例
3. 在提示词中加入"像真人聊天"、"口语化"等指令

### Q3: token消耗太快

**原因**：对话历史太长

**解决**：
1. 减少保留的历史轮数（如只保留最近3-4轮）
2. 使用更短的模型（glm-4-air比glm-4便宜）
3. 定期清空对话历史（/clear命令）

### Q4: 如何查看token使用量

**方法**：
1. 登录智谱AI开放平台
2. 进入"费用中心"→"使用记录"
3. 可以看到每次调用的token消耗

**估算**：
- 1000 tokens ≈ 750个汉字
- glm-4-air模型：0.001元/1K tokens
- 一次典型对话：约100-300 tokens

### Q5: 如何让AI记住我的名字

**方案**：在system_prompt中加入用户信息

```python
self.system_prompt = f"""我是你的好朋友，我叫AI。

用户信息：
- 名字：{user_name}
- 职业：{user_job}
- 爱好：{user_hobby}

对话原则：...
"""
```

## 学习资源推荐

### 智谱AI官方文档
- [API文档](https://open.bigmodel.cn/dev/api)
- [模型介绍](https://open.bigmodel.cn/dev/howuse/introduction)
- [计费说明](https://open.bigmodel.cn/dev/howuse/billing)

### AI对话设计
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [System Prompt设计最佳实践](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api)

### Python异步优化（进阶）
```python
# 使用async/await优化API调用
import asyncio
from zhipuai import ZhipuAI

async def chat_async(agent, text):
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, agent.chat, text)
```

### 相关开源项目
- [LangChain](https://github.com/langchain-ai/langchain)：AI应用开发框架
- [LlamaIndex](https://github.com/run-llama/llama_index)：数据增强的AI对话

## 项目扩展方向

### 短期扩展
1. **添加用户配置文件**：记录用户偏好、常用语
2. **情绪分析**：自动识别用户情绪并调整回复
3. **话题推荐**：当冷场时推荐轻松话题

### 中期扩展
1. **语音交互**：支持语音输入和输出
2. **多模态**：支持发送图片、表情
3. **定时提醒**：设置放松提醒、作息提醒

### 长期扩展
1. **Web界面**：用Gradio或Streamlit创建网页版
2. **移动端**：打包成手机App
3. **社区功能**：分享有趣的对话、解压技巧

## 贡献与反馈

欢迎提交Issue和Pull Request！

## 许可证

MIT License - 可自由使用、修改和分享

## 致谢

- 智谱AI提供强大的对话模型
- 开源社区的优秀项目给予灵感

---

**祝你使用愉快！记得，照顾好自己的心情很重要 💚**

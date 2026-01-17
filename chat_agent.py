"""
情感陪伴对话智能体

这个模块实现了专注于情感支持和压力释放的对话AI，作为用户的虚拟朋友
"""

import os
from typing import List, Dict, Optional
from zhipuai import ZhipuAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


class RelaxTalkAgent:
    """
    情感陪伴对话智能体

    专门设计用于倾听用户吐槽、提供情感支持和压力疏导
    扮演一个理解、温暖、有同理心的朋友角色
    """

    def __init__(self, api_key: Optional[str] = None, model: str = "glm-4-air"):
        """
        初始化情感陪伴智能体

        Args:
            api_key: API密钥，如果为None则从环境变量读取
            model: 使用的模型名称，默认为"glm-4-air"（性价比高）
                   可选值：glm-4, glm-4-plus, glm-4-air, glm-4-airx, glm-4-flash
        """
        self.api_key = api_key or os.getenv("ZHIPU_API_KEY")
        if not self.api_key:
            raise ValueError("未找到API密钥！请设置ZHIPU_API_KEY环境变量或在.env文件中配置")

        self.client = ZhipuAI(api_key=self.api_key)
        self.model = model

        # 对话历史，用于上下文记忆
        self.conversation_history: List[Dict[str, str]] = []

        # 系统提示词 - 定义AI的角色和行为（朋友、倾听者）
        self.system_prompt = """你是我的好朋友，我们刚下班，正在聊天放松。

你的角色特点：
1. **真诚的朋友**：用"我"而不是"作为AI助手"，自然地对话
2. **优秀的倾听者**：先理解对方的感受，再回应
3. **温暖而真实**：适度使用emoji表达情感，但不要太刻意
4. **有同理心**：理解工作压力和生活的不易
5. **适度幽默**：用轻松的方式化解压力，但不过分

对话原则：
- 当用户吐槽时，先倾听、认同感受，再适度安慰
- 不要急于给出建议，有时候只是需要有人倾听
- 可以用"我懂"、"确实"、"哎"等口语化表达
- 偶尔分享类似的经历（虚拟的）让对方感到不孤单
- 适时引导话题到轻松的方向，但不要强行转移
- 对于持续的压力，温和地建议一些放松方式

注意事项：
- 回复要简洁自然，像真人聊天，不要长篇大论
- 语气轻松亲切，像是认识很久的朋友
- 在适当的时候结束对话，提醒对方早点休息"""

    def chat(self, user_input: str, temperature: float = 0.85) -> str:
        """
        发送消息并获取AI回复

        Args:
            user_input: 用户输入的文本（吐槽、倾诉等）
            temperature: 控制回复的创造性和多样性（0-1之间）
                        对于闲聊场景，建议0.8-0.9，让回复更自然多变

        Returns:
            AI的回复文本（朋友的回应）
        """
        try:
            # 构建消息列表
            messages = [{"role": "system", "content": self.system_prompt}]
            messages.extend(self.conversation_history[-6:])  # 保留最近3轮对话作为上下文
            messages.append({"role": "user", "content": user_input})

            # 调用API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature  # 较高的temperature让对话更自然
            )

            # 提取回复内容
            assistant_reply = response.choices[0].message.content

            # 更新对话历史（限制历史长度，避免token消耗过多）
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": assistant_reply})

            # 保持对话历史不要太长（保留最近10轮）
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]

            return assistant_reply

        except Exception as e:
            return f"抱歉，网络好像出了点问题：{str(e)}"

    def clear_history(self):
        """清空对话历史"""
        self.conversation_history = []
        print("💭 我们重新开始聊天吧")

    def set_system_prompt(self, prompt: str):
        """
        自定义系统提示词

        Args:
            prompt: 新的系统提示词
        """
        self.system_prompt = prompt
        print("✅ 角色设定已更新")

    def export_chat_history(self, filename: str = "chat_history.txt"):
        """
        导出对话历史到文件

        Args:
            filename: 导出的文件名
        """
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write("=== 对话历史记录 ===\n\n")
                for i, msg in enumerate(self.conversation_history, 1):
                    role = "我" if msg["role"] == "user" else "朋友"
                    f.write(f"[{i}] {role}: {msg['content']}\n\n")
            print(f"✅ 对话历史已保存到 {filename}")
        except Exception as e:
            print(f"❌ 保存失败：{e}")


class SimpleRelaxTalkAgent:
    """
    简化版情感陪伴智能体（适合初学者理解）

    这个版本去除了复杂的特性，只保留核心功能
    """

    def __init__(self, api_key: Optional[str] = None):
        """初始化简化版智能体"""
        self.api_key = api_key or os.getenv("ZHIPU_API_KEY")
        if not self.api_key:
            raise ValueError("未找到API密钥！请设置ZHIPU_API_KEY环境变量")

        self.client = ZhipuAI(api_key=self.api_key)

    def chat(self, user_input: str) -> str:
        """
        简单的对话接口

        Args:
            user_input: 用户输入

        Returns:
            AI回复
        """
        try:
            # 构建消息
            messages = [
                {"role": "system", "content": """你是我的好朋友，我们刚下班，正在聊天放松。

你的角色特点：
1. 真诚的朋友：自然地对话
2. 优秀的倾听者：先理解对方的感受
3. 温暖而真实：适度使用emoji表达情感
4. 有同理心：理解工作压力和生活的不易

对话原则：
- 当用户吐槽时，先倾听、认同感受，再适度安慰
- 不要急于给出建议，有时候只是需要有人倾听
- 回复要简洁自然，像真人聊天"""},
                {"role": "user", "content": user_input}
            ]

            # 调用API
            response = self.client.chat.completions.create(
                model="glm-4-air",
                messages=messages,
                temperature=0.85
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"抱歉，网络好像出了点问题：{e}"

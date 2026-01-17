"""
Relax Talk - AI情感陪伴对话程序

主程序入口，提供交互式对话界面
"""

from chat_agent import RelaxTalkAgent, SimpleRelaxTalkAgent
import os
from datetime import datetime


def print_welcome():
    """打印欢迎信息"""
    print("\n" + "=" * 50)
    print("🌙  Relax Talk - 你的AI聊天伙伴")
    print("=" * 50)
    print("\n忙碌了一天，想聊点什么？我在这里听着呢。")
    print("\n💡 使用提示：")
    print("   - 直接输入你想说的话")
    print("   - 输入 /clear 清空对话历史")
    print("   - 输入 /save 保存对话记录")
    print("   - 输入 /help 查看帮助")
    print("   - 输入 /exit 或 /quit 退出")
    print("\n" + "-" * 50 + "\n")


def print_help():
    """打印帮助信息"""
    print("\n" + "=" * 50)
    print("📖 帮助信息")
    print("=" * 50)
    print("""
这个程序是你的AI聊天伙伴，专门用于：
✨ 倾听你的吐槽和压力
😌 提供情感支持和安慰
💬 进行轻松的闲聊
🌟 让你感到被理解和支持

命令说明：
  /clear  - 清空对话历史，重新开始聊天
  /save   - 保存当前对话记录到文件
  /help   - 显示此帮助信息
  /exit   - 退出程序

聊天建议：
  • 分享你今天遇到的烦心事
  • 吐槽工作中的压力
  • 聊聊生活的点滴
  • 或者随便说点什么，我在这里听着
    """)
    print("=" * 50 + "\n")


def get_timestamp_filename():
    """生成带时间戳的文件名"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"chat_history_{timestamp}.txt"


def interactive_chat():
    """交互式对话主循环"""
    try:
        # 创建智能体实例
        agent = RelaxTalkAgent()
    except ValueError as e:
        print(f"❌ 初始化失败：{e}")
        print("\n请确保：")
        print("1. 已在 .env 文件中设置 ZHIPU_API_KEY")
        print("2. 或设置环境变量 ZHIPU_API_KEY")
        return

    print_welcome()

    while True:
        try:
            # 获取用户输入
            user_input = input("你: ").strip()

            # 处理空输入
            if not user_input:
                continue

            # 处理命令
            if user_input.startswith("/"):
                command = user_input.lower()

                if command in ["/exit", "/quit", "/bye"]:
                    print("\n👋 晚安，早点休息！明天又是新的一天。\n")
                    break

                elif command == "/clear":
                    agent.clear_history()
                    continue

                elif command == "/save":
                    filename = get_timestamp_filename()
                    agent.export_chat_history(filename)
                    continue

                elif command == "/help":
                    print_help()
                    continue

                else:
                    print(f"❓ 未知命令: {user_input}")
                    print("   输入 /help 查看可用命令")
                    continue

            # 调用AI获取回复
            print(f"\n🤖 正在倾听...\n")
            reply = agent.chat(user_input)
            print(f"朋友: {reply}\n")

        except KeyboardInterrupt:
            print("\n\n👋 再见！记得照顾好自己。\n")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            print("请检查网络连接或API密钥是否有效。\n")


def simple_demo():
    """简化版演示，适合快速测试"""
    print("\n" + "=" * 50)
    print("🌟 简化版演示模式")
    print("=" * 50)
    print("这种模式不使用对话历史，每次对话都是独立的。\n")

    try:
        agent = SimpleRelaxTalkAgent()
    except ValueError as e:
        print(f"❌ 初始化失败：{e}")
        return

    while True:
        user_input = input("\n你（输入exit退出）: ").strip()

        if not user_input or user_input.lower() in ["exit", "quit", "bye"]:
            break

        reply = agent.chat(user_input)
        print(f"\n朋友: {reply}")


def main():
    """主函数"""
    # 检查API密钥是否存在
    if not os.getenv("ZHIPU_API_KEY"):
        if not os.path.exists(".env"):
            print("⚠️  未找到 .env 文件")
            print("\n请按照以下步骤操作：")
            print("1. 复制 .env.example 为 .env")
            print("   cp .env.example .env")
            print("2. 在 .env 文件中填入你的智谱AI API密钥")
            print("3. 重新运行程序")
            print("\n还没有API密钥？前往 https://open.bigmodel.cn/ 注册获取")
            return
        else:
            print("⚠️  在 .env 文件中未找到 ZHIPU_API_KEY")
            print("请填写你的智谱AI API密钥后重试")
            return

    # 选择运行模式
    print("\n" + "=" * 50)
    print("请选择运行模式：")
    print("1. 完整模式（推荐）- 带对话历史和上下文记忆")
    print("2. 简化模式 - 每次对话独立，适合测试")
    print("=" * 50)

    choice = input("\n输入 1 或 2（默认1）: ").strip()

    if choice == "2":
        simple_demo()
    else:
        interactive_chat()


if __name__ == "__main__":
    main()

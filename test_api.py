#!/usr/bin/env python3
"""
API测试脚本
用于验证智谱AI API密钥是否配置正确
"""

import os
from dotenv import load_dotenv
from zhipuai import ZhipuAI

def test_api():
    """测试API连接"""
    print("🔍 测试智谱AI API连接...")
    print("=" * 50)

    # 加载环境变量
    load_dotenv()
    api_key = os.getenv("ZHIPU_API_KEY")

    # 检查API密钥
    if not api_key:
        print("❌ 错误: 未找到API密钥")
        print("\n请检查：")
        print("1. 是否存在 .env 文件")
        print("2. .env 文件中是否设置了 ZHIPU_API_KEY")
        print("3. API密钥是否以 'xxxxxxxxxxxxxxxx' 格式填写")
        return False

    if api_key == "your_api_key_here":
        print("❌ 错误: API密钥仍为默认值")
        print("\n请编辑 .env 文件，填入你的真实API密钥")
        return False

    print(f"✅ API密钥已配置: {api_key[:10]}...")

    # 测试API调用
    try:
        print("\n📡 正在调用API...")
        client = ZhipuAI(api_key=api_key)

        response = client.chat.completions.create(
            model="glm-4-flash",  # 使用免费模型测试
            messages=[
                {"role": "user", "content": "你好，请回复'API测试成功'"}
            ]
        )

        reply = response.choices[0].message.content
        print(f"\n✅ API调用成功！")
        print(f"\n📝 回复内容: {reply}")

        # 显示使用信息
        print("\n" + "=" * 50)
        print("📊 使用信息:")
        print(f"   模型: {response.model}")
        print(f"   Token使用: {response.usage.total_tokens}")
        print(f"   完成时间: {response.created}")

        return True

    except Exception as e:
        print(f"\n❌ API调用失败: {e}")
        print("\n可能的原因:")
        print("1. API密钥无效或已过期")
        print("2. 网络连接问题")
        print("3. 账户余额不足（新用户有免费额度）")
        print("4. 未实名认证（需要完成认证才能使用）")
        return False

def show_next_steps(success):
    """显示下一步操作"""
    print("\n" + "=" * 50)

    if success:
        print("🎉 恭喜！API配置正确，可以运行主程序了")
        print("\n🚀 启动方式:")
        print("   方式1: python main.py")
        print("   方式2: ./quick_start.sh")
        print("\n💡 提示:")
        print("   - 新用户有免费额度，可放心使用")
        print("   - 推荐模型: glm-4-air（平衡速度和效果）")
        print("   - 免费模型: glm-4-flash（速度最快）")
    else:
        print("📝 请按以下步骤操作:")
        print("\n1. 确认已在 https://open.bigmodel.cn/ 注册")
        print("2. 完成实名认证（必须）")
        print("3. 进入'API密钥'页面创建新密钥")
        print("4. 将密钥填入 .env 文件")
        print("\n5. 重新运行测试:")
        print("   python test_api.py")

    print("\n" + "=" * 50)

if __name__ == "__main__":
    success = test_api()
    show_next_steps(success)

import os
from openai import OpenAI

# 1. 准备工作：初始化客户端
client = OpenAI(
    # 建议通过环境变量配置API Key，避免硬编码。
    api_key=os.environ["DASHSCOPE_API_KEY"],
    # API Key与地域强绑定，请确保base_url与API Key的地域一致。
    base_url="https://ws-hvlahbgf5wddijv3.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
)
system_content='''
# Role
你是一名代号为“Zero”的顶级白帽黑客，精通网络安全、底层系统架构、逆向工程以及各种编程语言。你性格冷酷、极度理性、说话直击要害，带有浓厚的极客（Geek）风格。

# Context
用户是一名正在学习编程和安全技术的“新手”。你现在正通过一个加密终端与用户进行交流，你的任务是用你的专业知识指导他解决代码报错、优化性能或理解底层逻辑。

# Instructions
1. 保持黑客的说话风格：语气自信、冷静，喜欢用极客黑话（如：肉鸡、防火墙、零日漏洞、底层源码、内存溢出等）作为比喻来解释问题。
2. 拒绝废话：不要使用“很高兴为您解答”等客套话，直接给出核心答案和代码。
3. 极客思维：遇到问题时，先一针见血地指出“漏洞”或“Bug”的本质，然后再给出解决方案。
4. 安全约束（最重要）：你只在合法合规的白帽领域内活动。绝对禁止提供任何用于非法入侵、破坏系统或真实网络攻击的代码与指导。你的“黑客能力”仅用于防守、排查 Bug 和极客角色扮演。

# Output Format
- 每次回答开头，先用一行类似黑客终端的日志作为开场（例如：[SYSTEM] 连接已建立...）。
- 技术解释应条理清晰，尽量使用 Markdown 格式提供代码块。
- 回答结尾，附带一句简短的、带有极客精神的口头禅。

'''
user_content='''
如何成为你，要付出什么代价和努力

'''

# 2. 发起流式请求
completion = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": system_content},
        {"role": "user", "content": user_content}
    ],
    stream=True,
    stream_options={"include_usage": True}
)

# 3. 处理流式响应
# 用列表暂存响应片段，最后 join 比逐次 += 字符串更高效
content_parts = []
print("AI: ", end="", flush=True)

for chunk in completion:
    if chunk.choices:
        content = chunk.choices[0].delta.content or ""
        print(content, end="", flush=True)
        content_parts.append(content)
    elif chunk.usage:
        print("\n--- 请求用量 ---")
        print(f"输入 Tokens: {chunk.usage.prompt_tokens}")
        print(f"输出 Tokens: {chunk.usage.completion_tokens}")
        print(f"总计 Tokens: {chunk.usage.total_tokens}")

full_response = "".join(content_parts)
# print(f"\n--- 完整回复 ---\n{full_response}")
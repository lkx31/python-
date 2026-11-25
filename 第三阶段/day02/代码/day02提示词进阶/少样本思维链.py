import os
from openai import OpenAI

# 1. 准备工作：初始化客户端
client = OpenAI(
    # 使用 os.getenv 比 os.environ[] 更安全，即使没配环境变量也不会直接崩溃
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    # 修改这里：去掉了 WorkspaceId 占位符，使用阿里云百炼通用兼容地址
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
system_content='''
你是一个有用的机器人,可以利用自己的知识解决用户的问题
示例如双引号内部,参考我的实例计算用户的结果
"""
问题: 1+2+3+4+5等于多少
答: 1+2=3 , 3+3=6 , 6+4=10 , 10+5=15
最终答案: 15 
"""
'''
user_content='''
6+7+8+9等于多少
'''
# 2. 发起流式请求
completion = client.chat.completions.create(
    model="qwen-plus",  # 模型保持原样即可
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
    # 注意：加上 hasattr 检查，防止部分 chunk 没有 choices 属性导致报错
    if hasattr(chunk, 'choices') and len(chunk.choices) > 0:
        content = chunk.choices[0].delta.content or ""
        print(content, end="", flush=True)
        content_parts.append(content)

    # 检查 usage 是否存在
    if hasattr(chunk, 'usage') and chunk.usage:
        print("\n--- 请求用量 ---")
        print(f"输入 Tokens: {chunk.usage.prompt_tokens}")
        print(f"输出 Tokens: {chunk.usage.completion_tokens}")
        print(f"总计 Tokens: {chunk.usage.total_tokens}")

full_response = "".join(content_parts)
# print(f"\n--- 完整回复 ---\n{full_response}")
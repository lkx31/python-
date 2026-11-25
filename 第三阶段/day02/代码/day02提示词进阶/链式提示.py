import os
from openai import OpenAI

# 1. 初始化客户端
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

system_content = '你是一个信息抽取专家。请从下面的文本中提取出关键要点，包括：研究背景、研究方法、研究结果、结论。'
user_content = '近年来，深度学习在自然语言处理中的应用取得了突破性进展。本文提出了一种基于注意力机制的改进模型，并在文本分类任务中进行实验。实验结果表明，该方法相比传统方法提高了5%的准确率。研究结论显示，注意力机制能够显著提升模型的表达能力。'

# ==========================================
# 第一阶段：非流式请求（获取要点）
# ==========================================
print("【第一阶段：正在提取信息要点...】")

completion_1 = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": system_content},
        {"role": "user", "content": user_content}
    ],
    stream=False  # 这里必须是非流式，为了把结果完整拿出来给第二步用
)

# 把第一步的结果提取出来
extracted_points = completion_1.choices[0].message.content
print(f"提取到的要点：\n{extracted_points}\n")
print("-" * 40)

# ==========================================
# 第二阶段：流式请求（基于要点生成最终报告）
# ==========================================
print("【第二阶段：AI 正在生成最终分析报告...】\n")

# 构造一个新的提示词，把第一步的结果作为参考资料放进去
system_content_2 = '你是一个资深的学术报告总结专家。请根据用户提供的《核心要点参考》，写一段流畅、专业的总结报告。'
user_content_2 = f"下面是我提取出的核心要点，请据此写一份总结：\n\n{extracted_points}"

completion_2 = client.chat.completions.create(
    model="qwen-plus",
    messages=[
        {"role": "system", "content": system_content_2},
        {"role": "user", "content": user_content_2}  # 这里用到了第一步的提取结果
    ],
    stream=True,
    stream_options={"include_usage": True}
)

# 处理第二阶段的流式输出
content_parts = []
print("AI 最终报告: ", end="", flush=True)

for chunk in completion_2:
    if hasattr(chunk, 'choices') and len(chunk.choices) > 0:
        content = chunk.choices[0].delta.content or ""
        print(content, end="", flush=True)
        content_parts.append(content)

    if hasattr(chunk, 'usage') and chunk.usage:
        print("\n\n--- 第二阶段请求用量 ---")
        print(f"总计 Tokens: {chunk.usage.total_tokens}")

# 拼接完整报告（如果你需要保存的话）
full_response = "".join(content_parts)
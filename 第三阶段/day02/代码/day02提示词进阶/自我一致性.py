import os
from openai import OpenAI

client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"  env 环境
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",# 访问服务器的地址
)
# 传入提示词, 返回模型返回的内容
def getResponse(messages):
    completion = client.chat.completions.create(
        model="qwen3.7-plus", # 选择模型
        messages=messages
    )
    return completion.choices[0].message.content

#  提供思路
system_content="""
你是一个数学老师。请用3种不同的方法来推理这个问题，只需给出推理思路，不需要解答。思路需要简洁明了，并且合理有效。
                输出格式为：["思路1","思路2","思路3"]
"""
# 用户提示词
question='''
    一个商店卖铅笔，每支2元。如果小明有20元，他最多能买多少支铅笔？
'''
messages = [  # 发送给模型的消息 其实也就是 提示词
    {"role": "system", "content": system_content},
    {"role": "user", "content": question},  # 用户给服务器发送的提示词
]
result = getResponse(messages)
print(f"信息抽取的结果是: {result}")





# #  根据思路 解决问题
# 准备一个列表存储模型回复的答案
answer= []
for idea  in eval(result):
     # 得到每一个思路
     system_content = f"""
         你是一个数学老师。请严格按照我提供给你的思路来解决用户提出的问题
         根据思路解决完问题后,我只需要最后的结果即可不需要计算的过程
         '''
            {idea}
         '''
     """
     # 用户提示词
     question = """
         一个商店卖铅笔，每支2元。如果小明有20元，他最多能买多少支铅笔？
     """
     messages = [  # 发送给模型的消息 其实也就是 提示词
         {"role": "system", "content": system_content},
         {"role": "user", "content": question},  # 用户给服务器发送的提示词
     ]
     diff_result = getResponse(messages)
     # 将结果仍进列表中
     answer.append(diff_result)

print(f'三种方案最终的结果是:{answer}')



# 有一个投票专家  对结果进行投票
# 得到每一个思路
system_content = f"""
        你是一个公正的投票专家，能够根据用户输入的list格式的多个答案进行投票，哪个答案出现的次数最多
                你就返回哪个答案，需要注意，返回的答案只需要有计算结果就行，不要有过程。     
    """
# 用户提示词
question = f"""
        用户输入的多个答案：
        '''
           {answer}
        '''
    """
messages = [  # 发送给模型的消息 其实也就是 提示词
    {"role": "system", "content": system_content},
    {"role": "user", "content": question},  # 用户给服务器发送的提示词
]
result = getResponse(messages)
print(f"最后的结果是:{result}")
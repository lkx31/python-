# Please install OpenAI SDK first: `pip3 install openai`
import os
from openai import OpenAI

client = OpenAI(
    api_key="sk-e2ba8a095d904b5c9fa480b10a2375d7",
    base_url="https://api.deepseek.com",
)



system_content='''你是一个有用的机器人,可以利用自己的知识解决用户的问题'''

user_content='''
1+2+3+4+5+6+7+8+9等于多少
思维链的形式
'''
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": system_content},
        {"role": "user", "content": user_content},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}},
)

print(response.choices[0].message.content)
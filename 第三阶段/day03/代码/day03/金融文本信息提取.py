import json
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 55},
    {"name": "王五", "score": 92}
]
with open("student.json","w",encoding="utf-8") as f:
    json.dump(students,f,ensure_ascii=False)
with open("student.json","r",encoding="utf-8") as f1:
    data=json.load(f1)
    for i in data:
        print(f"{i['name']},{i['score']}")
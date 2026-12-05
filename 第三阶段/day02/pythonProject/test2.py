def analyze_students(students):
    if not students:
        print("没有学生数据")
        return

    total_score = 0
    count = 0
    max_score = None
    max_name = None

    for student in students:
        name = student.get("name")
        score = student.get("score")

        if score is None:
            continue

        total_score += score
        count += 1

        if max_score is None or score > max_score:
            max_score = score
            max_name = name

    if count == 0:
        print("没有有效分数")
        return

    avg_score = total_score / count

    print(f"平均分:{avg_score}")
    print(f"分数最高:{max_name}")


students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 59},
    {"name": "王五", "score": 92},
    {"name": "赵六", "score": 70}
]

analyze_students(students)
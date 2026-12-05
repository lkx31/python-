scores = [80, 90, 65, 70, 95]
max_score=scores[0]
min_score=scores[0]
for i in scores:
    if i >max_score:
        max_score=i
    if i<min_score:
        min_score=i
print(f"最大值:{max_score}")
print(f"最小值:{min_score}")
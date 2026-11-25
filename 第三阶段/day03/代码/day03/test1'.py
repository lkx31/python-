class Student:
    def __init__(self, name, num, score, denji):
        self.name = name
        self.num = num
        self.score = score
        self.denji = denji

    def __str__(self):

        return f"{self.name}'s student number is {self.num},and his grade is {self.score}.He submitted 3 assignments, each with a grade of {self.denji}"
name=input()
num=input()
score=int(input())
denji=input().split(",")
student=Student(name, num, score, denji)
print(student)



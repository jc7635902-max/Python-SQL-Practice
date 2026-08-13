"""
HackerRank:
Nested Lists

Topic:
Nested List
Sorting
"""

students = []

for _ in range(int(input())):
    name = input()
    score = float(input())

    students.append([name, score])


scores = [student[1] for student in students]


second_lowest = sorted(set(scores))[1]


names = []

for student in students:
    if student[1] == second_lowest:
        names.append(student[0])


names.sort()


for name in names:
    print(name)
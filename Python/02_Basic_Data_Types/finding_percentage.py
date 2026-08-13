"""
HackerRank:
Finding the Percentage

Topic:
Dictionary
List
Average calculation
"""


student_marks = {}

n = int(input())


for _ in range(n):
    data = input().split()

    name = data[0]

    marks = list(map(float, data[1:]))

    student_marks[name] = marks


query_name = input()


marks = student_marks[query_name]


average = sum(marks) / len(marks)


print("%.2f" % average)

三种常见写法对比
老写法（HackerRank常见）
print("%.2f" % average)
format写法
print("{:.2f}".format(average))
推荐现代写法
print(f"{average:.2f}")
if __name__ == '__main__':
    n = int(input())
    student_marks={}
    for _ in range(n):
        name,*line=input().split()
        scores=list(map(float,line))
        student_marks[name]=scores
    query_name=input()
    scores=student_marks[query_name]
    average=sum(scores)/len(scores)
    print('%.2f'% average)
    
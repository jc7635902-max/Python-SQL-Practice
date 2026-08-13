"""
HackerRank:
Find the Runner-Up Score!

Topic:
List
Set
Sorting
"""

n = int(input())

scores = list(map(int, input().split()))

unique_scores = sorted(set(scores))

print(unique_scores[-2])

方法1（推荐学习）：排序 + 去重
思路：
第一步：读取成绩
scores = list(map(int, input().split()))
例如：
输入：
2 3 6 6 5
得到：
[2,3,6,6,5]
第二步：去掉重复分数
因为：
6,6
只算一个最高分。
使用：
set(scores)
得到：
{2,3,5,6}
第三步：排序
升序：
sorted_scores = sorted(set(scores))
结果：
[2,3,5,6]
第四步：取倒数第二个
最高：
sorted_scores[-1]
第二高：
sorted_scores[-2]
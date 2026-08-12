The included code stub will read an integer, , from STDIN.

Without using any string methods, try to print the following:


Note that "" represents the consecutive values in between.

Example

Print the string .

Input Format

The first line contains an integer .

Constraints


Output Format

Print the list of integers from  through  as a string, without spaces.

Sample Input 0

3
Sample Output 0

答案
if __name__ == '__main__':
    n = int(input())
    for i in range(1,n+1):
        print(i,end="")
        
  for写法	遍历什么	i代表什么	常用场景
for i in list	列表元素	数据本身	处理数据
for i in string	字符	字符	文本处理
for i in dict	字典key	键	数据查询
for i in range(n)	数字序列	数字	重复执行
for i in range(len(list))	索引	位置	需要下标
for i,x in enumerate(list)	数据+位置	编号和数据	推荐写法
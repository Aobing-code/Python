"""100以内的质数"""
import time
print('质数生成 by 敖丙')
temp = input('输入范围：')
g = int(temp)
print('深度思考中…\n 好的，用户现在让我算', g, '以内的质数以及他们的和，这个问题似乎有点挑战性，不过我可以先试试')
time.sleep(2)
print('服务器繁忙，请稍后再试。')
time.sleep(2)
print('你真信了？？？假的，正在计算…')
sum = 0
num = [c for c in range(2,g)]
numsfind = [a for a in range(2,g)]

for i in range (g):
    for b in range(len(numsfind)):
        if i % numsfind[b] == 0:
            if i != numsfind[b]:
                z = num.count(i)
                if z != 0:
                    num.remove(i)
print(g, '以内的质数有:',end =' ')
for f in range (len(num)):
    print(num[f], end=' ')
    sum += num[f]
print()
print(g, '以内的质数之和为',sum)
print('由DeepSeek生成\n[旺柴]其实是我写的算法')

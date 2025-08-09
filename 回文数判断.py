temp = input('请输入一个正整数')
x = []
y = [a for a in temp]
for i in range(len(temp)):
    x.append(temp[i])
x = x[::-1]
if y == x:
    print('是回文数')
else:
    print('不是回文数')

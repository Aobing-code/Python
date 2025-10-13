print('平方根计算器 by 敖丙')
while True:
    b = 0
    c = []
    cache = []
    rresult = []
    result_1 = []
    result = 0
    input1 = input('输入一个大于零的数：')
    input2 = float(input1)
    statu = 0
    
    a = int(input('输入精度（小数点后第几位）：'))

    if input2 < 0:
        print('小于0的数有平方根吗？？？回答我')
        break
    else:
        if a < 0:
            print('精度需要大于0')
            break
    print('深度思考中……')

    b = input2 ** 0.5
    


    for i in str(b):
        c.append(i)

    d = c.index('.')
    

    result_max_length = len(str(b)) - d

    if a > result_max_length:
        print('精度只能支持到', result_max_length, '位')
        a = result_max_length
        statu = 1

    for f in range(d, len(c)):
        cache.append(c[f])
    
    
    rresult = cache[0:a]
    
    
    result_1 = c[0:d]
    
    result = result_1 + rresult
    
    #四舍五入
    if statu == 0:
        h = c[len(result)]
        
        if int(h) >= 5:
            x = result[-1]
            result.pop()
            x = str(int(x) + 1)
            result.append(x)
    
    result_1 = ''.join(result)
    print(result_1)

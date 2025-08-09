import random
counts = 3
answer = random.randint(1,10)

while counts > 0:
    temp = input("不妨猜一下我心里想的是哪一个数字:")
    guess = int(temp)

    if guess == answer:
        print("你是我心里的蛔虫吗？！")
        print("猜中了也没奖励")
        break
    else:
        if guess > 8answer:
            print('大了')
        else:
            print('小了')
    counts = counts - 1


print("游戏结束")

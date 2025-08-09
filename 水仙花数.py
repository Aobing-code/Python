
for i in range(100, 1000):
    x = str(i)
    if int(x) == int(x[0]) ** 3 + int(x[1]) ** 3 + int(x[2]) ** 3:
        print(i)

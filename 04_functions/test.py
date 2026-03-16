#lambda函数

chengji = lambda x, y: (x + y) / 2
print(chengji(80, 90))


# 1. 编写一个函数，判断一个数是否是素数
fns = lambda x: True if x > 1 and all(x % i != 0 for i in range(2, int(x**0.5) + 1)) else False
print(fns(7))
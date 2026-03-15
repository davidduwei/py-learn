# random模块的使用

import random

# 生成0-1之间的随机浮点数
print(f"Random float between 0 and 1: {random.random()}")

# 生成指定范围内的随机浮点数
print(f"Random float between 1 and 10: {random.uniform(1, 10)}")

# 生成指定范围内的随机整数
print(f"Random integer between 1 and 10: {random.randint(1, 10)}")

# 生成指定范围内的随机整数（不包括结束值）
print(f"Random integer between 1 and 10 (exclusive): {random.randrange(1, 10)}")

# 从序列中随机选择一个元素
fruits = ["apple", "banana", "cherry", "orange", "grape"]
print(f"Random fruit: {random.choice(fruits)}")

# 从序列中随机选择多个元素（可重复）
print(f"Random fruits with replacement: {random.choices(fruits, k=3)}")

# 从序列中随机选择多个元素（不可重复）
print(f"Random fruits without replacement: {random.sample(fruits, k=3)}")

# 打乱序列
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled numbers: {numbers}")

# 生成随机字节
print(f"Random bytes: {random.randbytes(5)}")

# 设置随机种子（用于可重现的结果）
print("\nWith seed set:")
random.seed(42)
print(f"First random number: {random.random()}")
print(f"Second random number: {random.random()}")

# 重置种子
random.seed(42)
print(f"\nAfter resetting seed:")
print(f"First random number: {random.random()}")
print(f"Second random number: {random.random()}")

# 正态分布随机数
print(f"\nNormal distribution (mu=0, sigma=1): {random.normalvariate(0, 1)}")

# 指数分布随机数
print(f"Exponential distribution (lambda=1): {random.expovariate(1)}")

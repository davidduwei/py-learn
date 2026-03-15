# itertools模块的使用

import itertools

# 无限迭代器
print("=== 无限迭代器 ===")

# count - 从指定值开始无限计数
print("count(10):")
for i, num in enumerate(itertools.count(10)):
    print(num, end=" ")
    if i >= 4:  # 只显示前5个
        break
print()

# cycle - 无限循环遍历序列
print("\ncycle(['A', 'B', 'C']):")
for i, item in enumerate(itertools.cycle(['A', 'B', 'C'])):
    print(item, end=" ")
    if i >= 8:  # 只显示前9个
        break
print()

# repeat - 无限重复一个值
print("\nrepeat('Hello', 3):")
for item in itertools.repeat('Hello', 3):
    print(item)

# 有限迭代器
print("\n=== 有限迭代器 ===")

# chain - 连接多个迭代器
print("chain([1, 2, 3], [4, 5, 6]):")
print(list(itertools.chain([1, 2, 3], [4, 5, 6])))

# compress - 根据布尔值过滤元素
print("\ncompress(['A', 'B', 'C', 'D'], [1, 0, 1, 0]):")
print(list(itertools.compress(['A', 'B', 'C', 'D'], [1, 0, 1, 0])))

# dropwhile - 丢弃满足条件的元素，直到不满足条件为止
print("\ndropwhile(lambda x: x < 5, [1, 3, 5, 7, 9]):")
print(list(itertools.dropwhile(lambda x: x < 5, [1, 3, 5, 7, 9])))

# takewhile - 保留满足条件的元素，直到不满足条件为止
print("\ntakewhile(lambda x: x < 5, [1, 3, 5, 7, 9]):")
print(list(itertools.takewhile(lambda x: x < 5, [1, 3, 5, 7, 9])))

# filterfalse - 保留不满足条件的元素
print("\nfilterfalse(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]):")
print(list(itertools.filterfalse(lambda x: x % 2 == 0, [1, 2, 3, 4, 5])))

# groupby - 根据键函数对元素分组
print("\ngroupby(['a', 'A', 'b', 'B', 'c'], lambda x: x.lower()):")
for key, group in itertools.groupby(['a', 'A', 'b', 'B', 'c'], lambda x: x.lower()):
    print(f"Key: {key}, Group: {list(group)}")

# 组合生成器
print("\n=== 组合生成器 ===")

# product - 笛卡尔积
print("product('AB', [1, 2]):")
print(list(itertools.product('AB', [1, 2])))

# permutations - 排列
print("\npermutations('ABC', 2):")
print(list(itertools.permutations('ABC', 2)))

# combinations - 组合（无重复）
print("\ncombinations('ABC', 2):")
print(list(itertools.combinations('ABC', 2)))

# combinations_with_replacement - 组合（有重复）
print("\ncombinations_with_replacement('ABC', 2):")
print(list(itertools.combinations_with_replacement('ABC', 2)))

# accumulate - 累加
print("\naccumulate([1, 2, 3, 4, 5]):")
print(list(itertools.accumulate([1, 2, 3, 4, 5])))

# accumulate with custom function
print("\naccumulate([1, 2, 3, 4, 5], lambda x, y: x * y):")
print(list(itertools.accumulate([1, 2, 3, 4, 5], lambda x, y: x * y)))

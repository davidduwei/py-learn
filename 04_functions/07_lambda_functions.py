# 07_lambda_functions.py

# 基本lambda函数
double = lambda x: x * 2
print(double(5))

# 在列表排序中使用lambda
tuples = [(1, 'one'), (3, 'three'), (2, 'two')]
tuples.sort(key=lambda x: x[0])  # 按第一个元素排序
print(tuples)

# 在filter()函数中使用lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# 在map()函数中使用lambda
squared = list(map(lambda x: x**2, numbers))
print(squared)

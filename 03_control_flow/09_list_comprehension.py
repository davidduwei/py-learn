# 09_list_comprehension.py

# 基本列表推导式
numbers = [1, 2, 3, 4, 5]
squared = [x**2 for x in numbers]
print(squared)

# 带条件的列表推导式
even_numbers = [x for x in range(10) if x % 2 == 0]
print(even_numbers)

# 嵌套列表推导式
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)

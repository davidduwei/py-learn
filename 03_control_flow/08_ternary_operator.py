# 08_ternary_operator.py

# 基本语法：value_if_true if condition else value_if_false
age = 18
status = "成年" if age >= 18 else "未成年"
print(status)

# 嵌套条件表达式
a = 10
b = 20
result = "a > b" if a > b else ("a < b" if a < b else "a == b")
print(result)

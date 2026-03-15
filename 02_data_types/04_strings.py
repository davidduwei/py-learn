# 04_strings.py

# 字符串
s1 = "Hello"
s2 = 'World'
s3 = """多行
字符串"""

print(s1, type(s1))
print(s2, type(s2))
print(s3, type(s3))

# 字符串操作
print("s1 + s2 =", s1 + s2)  # 拼接
print("s1 * 3 =", s1 * 3)  # 重复
print("s1[0] =", s1[0])  # 索引
print("s1[1:3] =", s1[1:3])  # 切片
print("len(s1) =", len(s1))  # 长度

# 字符串方法
print("s1.upper() =", s1.upper())
print("s1.lower() =", s1.lower())


print("s1.strip() =", s1.strip())

print("s1.split('e') =", s1.split('e'))
print("'e' in s1 =", 'e' in s1)

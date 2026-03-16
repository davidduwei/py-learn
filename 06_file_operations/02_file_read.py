# 02_file_read.py

# 读取整个文件
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

# 逐行读取
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip()去除换行符

# 读取指定字节数
with open("example.txt", "r") as file:
    content = file.read(10)  # 读取前10个字符
    print(content)

# 读取所有行到列表
with open("example.txt", "r") as file:
    lines = file.readlines()
    print(lines)
    # 遍历列表
for line in lines:
    print(line.strip())

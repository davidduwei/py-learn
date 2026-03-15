# 03_file_write.py

# 写入字符串
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Welcome to Python!\n")

# 写入列表
lines = ["First line\n", "Second line\n", "Third line\n"]
with open("output.txt", "w") as file:
    file.writelines(lines)

# 追加内容
with open("output.txt", "a") as file:
    file.write("Fourth line\n")

# 写入二进制数据
with open("binary.bin", "wb") as file:
    file.write(b"Hello, Binary!")

# 07_input_output.py

# 输入
name = input("请输入你的名字: ")
age = input("请输入你的年龄: ")

# 输出
print("你好,", name)
print("你今年", age, "岁")

# 格式化输出
print(f"你好, {name}! 你今年 {age} 岁")
print("你好, %s! 你今年 %s 岁" % (name, age))
print("你好, {}! 你今年 {} 岁".format(name, age))

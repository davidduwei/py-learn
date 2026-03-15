# 02_nested_if.py

num = 15
if num > 10:
    print("数字大于10")
    if num % 2 == 0:
        print("数字是偶数")
    else:
        print("数字是奇数")
else:
    print("数字小于或等于10")

# 05_variable_args.py

# 可变位置参数（*args）
def make_pizza(*toppings):
    """打印顾客点的所有配料"""
    print("Making a pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

# 调用可变参数函数
make_pizza("pepperoni")
make_pizza("mushrooms", "green peppers", "extra cheese")

# 可变关键字参数（**kwargs）
def build_profile(first, last, **user_info):
    """创建一个包含用户信息的字典"""
    user_info["first_name"] = first
    user_info["last_name"] = last
    return user_info

# 调用可变关键字参数函数
user_profile = build_profile("albert", "einstein", location="princeton", field="physics")
print(user_profile)

# 03_default_args.py

def describe_pet(pet_name, animal_type="dog"):
    """描述宠物，默认动物类型是狗"""
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

# 使用默认参数
describe_pet("Willie")  # 默认为狗
describe_pet("Harry", "hamster")  # 显式指定为仓鼠

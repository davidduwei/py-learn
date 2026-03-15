# 02_positional_args.py

def describe_pet(animal_type, pet_name):
    """描述宠物"""
    print(f"I have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name}.")

# 按照位置传递参数
describe_pet("hamster", "Harry")
describe_pet("dog", "Willie")

print(describe_pet.__doc__)

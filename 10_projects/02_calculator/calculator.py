#!/usr/bin/env python3
# 简单计算器应用

def add(a, b):
    """加法"""
    return a + b

def subtract(a, b):
    """减法"""
    return a - b

def multiply(a, b):
    """乘法"""
    return a * b

def divide(a, b):
    """除法"""
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def modulus(a, b):
    """取模"""
    if b == 0:
        return "Error: Division by zero!"
    return a % b

def exponentiation(a, b):
    """幂运算"""
    return a ** b

def get_number(prompt):
    """获取用户输入的数字"""
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Invalid input! Please enter a number.")

def main():
    """主函数"""
    while True:
        print("\nCalculator Application")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Exponentiation")
        print("7. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '7':
            print("Exiting...")
            break
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("Invalid choice! Please try again.")
            continue
        
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        if choice == '1':
            result = add(num1, num2)
        elif choice == '2':
            result = subtract(num1, num2)
        elif choice == '3':
            result = multiply(num1, num2)
        elif choice == '4':
            result = divide(num1, num2)
        elif choice == '5':
            result = modulus(num1, num2)
        elif choice == '6':
            result = exponentiation(num1, num2)
        
        print(f"Result: {result}")
        
        # 询问是否继续
        while True:
            continue_choice = input("\nDo you want to continue? (y/n): ").strip().lower()
            if continue_choice in ['y', 'n']:
                break
            print("Invalid input! Please enter 'y' or 'n'.")
        
        if continue_choice == 'n':
            print("Exiting...")
            break

if __name__ == "__main__":
    main()

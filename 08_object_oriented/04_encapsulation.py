# 封装

class BankAccount:
    """银行账户类"""
    
    def __init__(self, account_number, balance):
        # 私有属性 (使用双下划线前缀)
        self.__account_number = account_number
        self.__balance = balance
    
    # 公共方法 - 获取账户余额
    def get_balance(self):
        return self.__balance
    
    # 公共方法 - 存款
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited ${amount}. New balance: ${self.__balance}"
        else:
            return "Invalid deposit amount"
    
    # 公共方法 - 取款
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.__balance}"
        else:
            return "Invalid withdrawal amount or insufficient funds"
    
    # 公共方法 - 获取账户信息
    def get_account_info(self):
        return f"Account Number: {self.__account_number}, Balance: ${self.__balance}"

# 创建对象
account = BankAccount("123456789", 1000)

# 使用公共方法
print(account.get_account_info())
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())

# 尝试直接访问私有属性 (会失败)
try:
    print(account.__balance)
except AttributeError as e:
    print(f"Error: {e}")

# 尝试通过名称修饰访问 (不推荐)
print(f"Accessing via name mangling: {account._BankAccount__balance}")

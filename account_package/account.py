class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        self.__owner = owner
        self.__balance = 0.0
        self.balance = balance

    @property
    def owner(self):
        return self.__owner

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Баланс должен быть числом")
        if value < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.__balance = float(value)

    def deposit(self, amount: float):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.__balance += amount

    def withdraw(self, amount: float):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной")
        if amount > self.__balance:
            raise ValueError("Недостаточно средств")
        self.__balance -= amount

    def transfer(self, other, amount: float):
        if not isinstance(other, BankAccount):
            raise ValueError("Получатель должен иметь банковский счёт")
        self.withdraw(amount)
        other.deposit(amount)

    def get_info(self):
        return f"Счёт владельца {self.__owner}: {self.__balance:.2f} грн"

from account_package.account import BankAccount


if __name__ == "__main__":
    first = BankAccount("Артур", 1000)
    second = BankAccount("Олена", 300)

    first.deposit(500)
    first.withdraw(200)
    first.transfer(second, 400)

    print(first.get_info())
    print(second.get_info())

    try:
        first.withdraw(5000)
    except ValueError as error:
        print(f"Ошибка: {error}")

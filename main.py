from account_package.account import BankAccount

account = BankAccount("Артур", 1000)
print(account.owner, account.balance)

account.deposit(500)
account.withdraw(200)
print("Баланс:", account.balance)

try:
    account.withdraw(5000)
except ValueError as error:
    print(error)

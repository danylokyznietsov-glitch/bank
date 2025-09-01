class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.amount = amount
        if amount <= 0:
            print("Сумма має бути більше 0")
        self.balance = self.balance + amount
        print (f"Ваш баланс:  {self.balance}") 

    def get_balance(self):
        print (f"Баланс: {self.balance}")

    def withdraw(self, amount):
        self.amount = amount
        if self.balance >= self.amount:
            self.balance = self.balance - amount
            print (f"Ваш баланс:  {self.balance}") 
        else:
            print("Недостатньо коштів на балансі")
        


class Client:
    def __init__(self, name, password):
        self.name = name
        self.password = password
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)


client1 = Client("Данило", "123")
acc1 = Account()
client1.add_account(acc1)



while True:
    print("1: Deposit")
    print("2: Withdraw")
    print("3: Check balance")
    print("4: Exit")
    choice = input("Vuberit diy:")
    if choice == "1":
        amount = int(input("Yaky symmy vvestu?: "))
        acc1.deposit(amount)
    elif choice == "2":
        amount = int(input("Yaky symy vuvesty?: "))
        acc1.withdraw(amount)        
    elif choice == "3":
        acc1.get_balance()
    elif choice == "4":
        break

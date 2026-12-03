import json


class BankAccount:
    def __init__(self, owner, filename):
        self.filename = filename
        self.owner = owner
        self.history = []
        self.balance = 0
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, 'r', encoding='UTF-8') as f:
                data = json.load(f)
                self.balance = data["balance"]
                self.history = data["history"]
        except FileNotFoundError:
            print("Новый счёт")

    def save_data(self):
        with open(self.filename, "w", encoding="UTF-8") as f:
            data = {"balance": self.balance, "history": self.history}
            json.dump(data, f, ensure_ascii=False, indent=4)

    def deposit(self, amount):
        self.balance += amount
        self.history.append({"type": "deposit", "amount": amount})
        self.save_data()
        print(f"Пополнено на {amount}. Баланс: {self.balance}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            self.history.append({"type": "withdraw", "amount": amount})
            self.save_data()
            print(f"Снято {amount}. Баланс: {self.balance}")
        else:
            print("Недостаточно средств")

    def show_history(self):
        if not self.history:
            print("История пуста")
        else:
            for i in self.history:
                if i['type'] == 'deposit':
                    print(f"Пополнение: +{i['amount']}")
                elif i['type'] == 'withdraw':
                    print(f"Снятие: -{i['amount']}")


acc = BankAccount("Идибек", "account.json")
acc.deposit(1000)
acc.withdraw(300)
print("----История----")
acc.show_history()

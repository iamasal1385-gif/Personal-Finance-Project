from income import Income
from expense import Expense
from file_manager import FileManager


class FinanceManager:

    def __init__(self):
        self.transactions = []
        self.load()

    def add_income(self, id, title, amount, category, date):

        income = Income(id, title, amount, category, date)
        self.transactions.append(income)

    def add_expense(self, id, title, amount, category, date):

        expense = Expense(id, title, amount, category, date)
        self.transactions.append(expense)

    def show_transactions(self):

        if len(self.transactions) == 0:
            print("No transactions found.")
            return

        for item in self.transactions:
            item.display()
            print("-----------------------")

    def delete_transaction(self, id):

        for item in self.transactions:

            if item.id == id:
                self.transactions.remove(item)
                print("Transaction deleted.")
                return

        print("Transaction not found.")

    def edit_transaction(self, id):

        for item in self.transactions:

            if item.id == id:

                item.title = input("New title: ")

                try:
                    item.amount = float(input("New amount: "))
                except ValueError:
                    print("Invalid amount.")
                    return

                item.category = input("New category: ")
                item.date = input("New date: ")

                print("Transaction updated.")
                return

        print("Transaction not found.")

    def search_transaction(self, keyword):

        found = False

        for item in self.transactions:

            if keyword.lower() in item.title.lower():

                item.display()
                found = True

        if not found:
            print("Nothing found.")

    def calculate_balance(self):

        income = 0
        expense = 0

        for item in self.transactions:

            if isinstance(item, Income):
                income += item.amount

            elif isinstance(item, Expense):
                expense += item.amount

        balance = income - expense

        print("Total Income :", income)
        print("Total Expense:", expense)
        print("Balance      :", balance)

    def save(self):

        data = []

        for item in self.transactions:
            data.append(item.to_dict())

        FileManager.save_data("data.json", data)

    def load(self):

        data = FileManager.load_data("data.json")

        for item in data:

            if item["type"] == "Income":

                obj = Income(
                    item["id"],
                    item["title"],
                    item["amount"],
                    item["category"],
                    item["date"]
                )

            else:

                obj = Expense(
                    item["id"],
                    item["title"],
                    item["amount"],
                    item["category"],
                    item["date"]
                )

            self.transactions.append(obj)
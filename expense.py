from transaction import Transaction


class Expense(Transaction):

    def __init__(self, id, title, amount, category, date):
        super().__init__(id, title, amount, category, date)

    def display(self):
        print("------ Expense ------")
        print("ID:", self.id)
        print("Title:", self.title)
        print("Amount:", self.amount)
        print("Category:", self.category)
        print("Date:", self.date)
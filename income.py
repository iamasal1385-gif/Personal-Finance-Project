from transaction import Transaction


class Income(Transaction):

    def __init__(self, id, title, amount, category, date):
        super().__init__(id, title, amount, category, date)

    def display(self):
        print("------ Income ------")
        print("ID:", self.id)
        print("Title:", self.title)
        print("Amount:", self.amount)
        print("Category:", self.category)
        print("Date:", self.date)
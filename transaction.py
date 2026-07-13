from abc import ABC, abstractmethod


class Transaction(ABC):

    def __init__(self, id, title, amount, category, date):
        self.id = id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    @abstractmethod
    def display(self):
        pass

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "type": self.__class__.__name__
        }
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, id, name):
        self._id = id
        self._name = name
    
    @abstractmethod
    def show_info(self):
        pass

class Book(Person):
    def __init__(self, id, title, author, quantity):
        super().__init__(id, title)
        self._author = author
        self.__quantity = quantity
    
    @property
    def id(self):
        return self._id
    
    @property
    def title(self):
        return self._name
    
    @property
    def author(self):
        return self._author
    
    @property
    def quantity(self):
        return self.__quantity
    
    def set_quantity(self, amount):
        if amount < 0:
            raise ValueError("Số lượng không được âm")
        self.__quantity = amount
    
    def borrow(self):
        if self.__quantity > 0:
            self.__quantity -= 1
            return True
        return False
    
    def return_book(self):
        self.__quantity += 1
    
    def show_info(self):
        return f"{self._id} | {self._name} | {self._author} | {self.__quantity}"
from book import Person

class Student(Person):
    def __init__(self, id, name, class_name):
        super().__init__(id, name)
        self._class_name = class_name
    
    @property
    def id(self):
        return self._id
    
    @property
    def name(self):
        return self._name
    
    @property
    def class_name(self):
        return self._class_name
    
    def show_info(self):
        return f"{self._id} | {self._name} | {self._class_name}"
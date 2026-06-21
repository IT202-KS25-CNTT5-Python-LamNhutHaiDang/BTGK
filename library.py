from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = []
        self.students = []
    
    def add_book(self, id, title, author, quantity):
        if quantity < 0:
            raise ValueError("Số lượng không được âm")
        
        if self.find_book(id):
            raise ValueError("Mã sách đã tồn tại")
        
        book = Book(id, title, author, quantity)
        self.books.append(book)
    
    def view_books(self):
        if not self.books:
            return "Danh sách sách trống"
        return "\n".join([book.show_info() for book in self.books])
    
    def find_book(self, id):
        for book in self.books:
            if book.id == id:
                return book
        return None
    
    def search_book(self, id):
        book = self.find_book(id)
        if book:
            return book.show_info()
        return "Không tìm thấy sách"
    
    def delete_book(self, id):
        book = self.find_book(id)
        if book:
            self.books.remove(book)
            return "Xóa sách thành công"
        return "Không tìm thấy sách"
    
    def add_student(self, id, name, class_name):
        if self.find_student(id):
            raise ValueError("Mã sinh viên đã tồn tại")
        
        student = Student(id, name, class_name)
        self.students.append(student)
    
    def view_students(self):
        if not self.students:
            return "Danh sách sinh viên trống"
        return "\n".join([student.show_info() for student in self.students])
    
    def find_student(self, id):
        for student in self.students:
            if student.id == id:
                return student
        return None
    
    def search_student(self, id):
        student = self.find_student(id)
        if student:
            return student.show_info()
        return "Không tìm thấy sinh viên"
    
    def delete_student(self, id):
        student = self.find_student(id)
        if student:
            self.students.remove(student)
            return "Xóa sinh viên thành công"
        return "Không tìm thấy sinh viên"
    
    def borrow_book(self, student_id, book_id):
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        
        if not student:
            return "Không tìm thấy sinh viên"
        if not book:
            return "Không tìm thấy sách"
        
        if book.borrow():
            return "Mượn sách thành công"
        return "Sách không còn"
    
    def return_book(self, student_id, book_id):
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        
        if not student:
            return "Không tìm thấy sinh viên"
        if not book:
            return "Không tìm thấy sách"
        
        book.return_book()
        return "Trả sách thành công"
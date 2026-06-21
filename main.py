from library import Library

def main():
    library = Library()
    
    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        
        try:
            choice = input("\nNhập lựa chọn: ").strip()
            
            match choice:
                case "1":
                    id = input("Mã sách: ").strip()
                    title = input("Tên sách: ").strip()
                    author = input("Tác giả: ").strip()
                    quantity = int(input("Số lượng: "))
                    library.add_book(id, title, author, quantity)
                    print("Thêm sách thành công")
                
                case "2":
                    print(library.view_books())
                
                case "3":
                    id = input("Nhập mã sách: ").strip()
                    print(library.search_book(id))
                
                case "4":
                    id = input("Nhập mã sách cần xóa: ").strip()
                    print(library.delete_book(id))
                
                case "5":
                    id = input("Mã sinh viên: ").strip()
                    name = input("Họ tên: ").strip()
                    class_name = input("Lớp: ").strip()
                    library.add_student(id, name, class_name)
                    print("Thêm sinh viên thành công")
                
                case "6":
                    print(library.view_students())
                
                case "7":
                    id = input("Nhập mã sinh viên: ").strip()
                    print(library.search_student(id))
                
                case "8":
                    id = input("Nhập mã sinh viên cần xóa: ").strip()
                    print(library.delete_student(id))
                
                case "9":
                    student_id = input("Mã sinh viên: ").strip()
                    book_id = input("Mã sách: ").strip()
                    print(library.borrow_book(student_id, book_id))
                
                case "10":
                    student_id = input("Mã sinh viên: ").strip()
                    book_id = input("Mã sách: ").strip()
                    print(library.return_book(student_id, book_id))
                
                case "0":
                    print("Tạm biệt!")
                    break
                
                case _:
                    print("Lựa chọn không hợp lệ")
        
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi: {e}")

if __name__ == "__main__":
    main()
books = {}
def add_books():
     book_id = input("Enter Book ID: ")
     if book_id in books:
         print("Book already in bookstore")
         return

     title = input("Enter Book Title: ")
     author = input("Enter Book Author: ")
     price = int(input("Enter Book Price: "))
     quantity = int(input("Enter Book Quantity: "))

     books[book_id] = {
         "title": title,
         "author": author,
         "price" : price,
         "quantity": quantity
    }
     
     print("Book Added Succesfuly")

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

def view_books():
     if not books:
         print("No books available")
         return

     print("\nAvailable Books")
     for book_id, details in books.items():
         print(f"""
Book ID: {book_id}
Title: {details['title']}
Author: {details['author']}
Price: {details['price']}
Quantity: {details['quantity']}
----------------------------
""")
         
def search_books():
     book_id = input("Enter Book ID to search: ")
     if book_id in books:
         book = books[book_id]
         print(f"""
Title: {book['title']}
Author: {book['author']}
Price: {book['price']}
Quantity: {book['quantity']}
""")
     else:
         print("Book not found!")

def sell_books():
     book_id = input("Enter Book ID: ")
     if book_id not in books:
         print("Book Not Available")
         return

     quantity= int(input("Enter quantity to sell: "))

     if books[book_id]["quantity"] <= quantity:
         print("Not enough stock avalable")
         return

     books[book_id]["quantity"] -= quantity
     price = books[book_id]["price"]
     total_price = quantity * price
     print(f"Book sold! Total price = {total_price}"

def main():
    while True:
        print("""
Bookstore Management System
1. Add Book
2. View Books
3. Search Books
4. Sell Books
5. Exit
""")
        choice = input(" Enter Your Choice(1-5): ")
        if choice == "1":
           add_books()
        elif choice == "2":
           view_books()
        elif choice == "3":
           search_books()      
        elif choice == "4":
           sell_books()
        elif choice == "5":
           print("Thank You For Using Bookstore System")
           break
        else:
           print("Invalid Choice, Try Again.")


main()

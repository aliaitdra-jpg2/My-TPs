
from Management import*
from Data import*
from Display import*

def display_menu():
    print("========== LIBRARY MANAGEMENT MENU ==========")
    print("1. Add a new book")
    print("2. Delete a book")
    print("3. Search and display a book")
    print("4. Display the book with maximum copies")
    print("5. Display all books")
    print("6. Display the author with the highest number of books ")
    print("7. Modify the number of copies of a book")
    print("8. Delete all books")
    print("0. Exit")
    print("=============================================")
    return input("Enter your choice (0-8): ")

def main():
    charger_books()
    while True:
        choice = display_menu()
        match choice:
            case "1":
                isbn = input("Enter the ISBN of the new book: ")
                add_book(isbn)
            case "2":
                isbn = input("Enter the ISBN of the book to delete: ")
                delete_book(isbn)
            case "3":
                isbn = input("Enter the ISBN of the book to search: ")
                search_book(isbn)
            case "4":
                display_max_copies()
            case "5":
                display_books()
            case "6":
                display_top_author()
            case "7":
                isbn = input("Enter the ISBN of the book to modify copies: ")
                quantity = int(input("Enter the quantity to modify (positive to increase, negative to decrease): "))
                update_copies(isbn, quantity)
            case "8":
                delete_all_books()    
            case "0":
                print("Exiting the program.")
                save_books()
                break
            case _:
                print("Invalid choice. Please try again.")


main()
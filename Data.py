import os 

books=[]
def charger_books():
     global books
     if not os.path.exists("books.txt"):
         return
     with open("books.txt", "r") as f:
         for line in f:
             book_data = line.strip().split(",")
             book = {
                     "isbn": book_data[0],
                     "title": book_data[1],
                     "author": book_data[2],
                     "copies": int(book_data[3])
                 }
             books.append(book)

def save_books():
    global books
    with open("books.txt", "w") as f:
        for book in books:
            line = f"{book['isbn']},{book['title']},{book['author']},{book['copies']}\n"
            f.write(line)




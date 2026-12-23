from Data import books
#add a new book:
def add_book(isbn):
    
    for book in books:
         if isbn == book["isbn"]:
            print("le livre existe déjà")
            return
            
    title=input("donner le titre du livre: ")
    author=input("donner le nom de l'auteur: ")
    copies=int(input("donner le nombre de copies: "))
            
    if copies<0:
            copies=0
    books.append({"isbn":isbn,"title":title,"author":author,"copies":copies})
    print("le livre est ajouté avec succès")
    return
    
                      

#delete a book:
def delete_book(isbn):
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return
    for book in books:
         if book["isbn"]==isbn:
            books.remove(book)
            print("le livre est supprimé avec succès")
            return
        
    print("le livre n'existe pas")

# Increment or Decrement the Number of Copies 
def update_copies(isbn, quantity):
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return  
    for book in books:
        if book["isbn"]==isbn:
            if quantity>=0:
                 book["copies"]+=quantity
                 print("le nombre de copies est augmenté avec succès")
                 return
            elif quantity<0: 
                if book["copies"]+quantity<0:
                     print(f" la quantité demandée est invalide car la quantity > copies={book['copies']}")
                     return
                else:
                     book["copies"]+=quantity
                     print("le nombre de copies est diminué avec succès")
                     return    
    print("le livre n'existe pas")

#delete_all_books() 
def delete_all_books():
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return
    books.clear()
    print("tous les livres sont supprimés avec succès")                    

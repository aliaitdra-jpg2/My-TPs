from Data import*

#searching for a book by its ISBN:
def search_book(isbn):
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return        
    for book in books:
        if book["isbn"]==isbn:
            print("les informations du livre sont:", book)
            return
    print("le livre n'existe pas")

#  Display the Book with the Maximum Number of Copies
def display_max_copies():
       if len(books)==0:
           print("la liste des livres est vide actuellement")        
           return
       MX=0
       for book in books:
            if book["copies"]>MX:
                MX=book["copies"]
       print("les livres avec le nombre maximum de copies sont:")
       for book in books:
            if book["copies"]==MX:   
               print(book)

#  Display All Books 
def display_books():
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return   
    print("Tous les livres sont:")
    for book in books:
        print(book)

 # Display the Author with the Highest Number of Books 
def  display_top_author():
    if len(books)==0:
        print("la liste des livres est vide actuellement")
        return                             
    print("les auteurs ayant le plud grand nombre de livres sont:")
    MXL=0
    for book in books:
        Livres=0
        for livre in books:
            if book["author"]==livre["author"]:
                Livres+=1
        if Livres>MXL:    
            MXL=Livres
    authors=[]        
    for book in books:
        Livres=0
        for livre in books:
            if book["author"]==livre["author"]:
                Livres+=1
        if Livres==MXL:
            if book["author"] not in authors:
                authors.append(book["author"])
                print(book["author"], "a", MXL, "livres")



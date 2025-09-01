# Implement a class Book.
# Class fields should store the following:

# title,
# year of release,
# publisher,
# genre,
# author,
# price.
# Implement class methods for data input and output, 
# provide access to individual fields through class methods.

class Book:    
    def __init__(self, title, year, publisher, genre, author, price):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def input_book_info(self):
        self.title = input("Enter the title of the book: ")
        self.year = int(input("Enter the year of release: "))
        self.publisher = input("Enter the publisher: ")                     
        self.genre = input("Enter the genre: ")
        self.author = input("Enter the author: ")
        self.price = float(input("Enter the price: "))

    def display_book_info(self):
        print(f"Title: {self.title}")
        print(f"Year of Release: {self.year}")
        print(f"Publisher: {self.publisher}")
        print(f"Genre: {self.genre}")
        print(f"Author: {self.author}")
        print(f"Price: PLN{self.price}")
    
    def get_title(self):
        return self.title
    
    def get_year(self):
        return self.year
    
    def get_publisher(self):
        return self.publisher
    
    def get_genre(self):
        return self.genre
    
    def get_author(self):
        return self.author
    
    def get_price(self):
        return self.price

if __name__ == "__main__":
    MyBook = Book("", "", "", "", "","")
    MyBook.input_book_info()
    print("\n...Book information....")
    MyBook.display_book_info() 


    
import json
class Library:
    def __init__(self,name):
        self.name = name
        self.books =[]
    def add_book(self,):
        while True:
            if input("Do you want to add a book? Press any key to continue, or 0 (zero) to stop: ") == "0":
                return False
            t = input("Enter title: ")
            a = input("Enter author: ")
            y = input("Enter year: ")
            p = input("Enter pages: ")
            self.books.append({"title":t,"author":a,"year":y,"pages":p})
            print(self.books)
    def return_author(self):
        books1 = []
        b = input("Enter author: ")
        for k in self.books:
            if k["author"] == b:
                books1.append(k)
        return books1
    def average(self):
        average_sum_0 = 0
        for i in self.books:
            average_sum_0 += int(i["pages"])
        try: average_sum = average_sum_0 / len(self.books)
        except ZeroDivisionError:
            average_sum = 0
        return average_sum
    def save_book(self):
        with open("books.txt", "w", encoding="utf 8") as f:
            json.dump(self.books,f,ensure_ascii = False)
            print(f"Your library >{self.name}< has been saved")
    def load_book(self):
        try:
            with open("books.txt", "r", encoding= "utf 8") as f:
                self.books = json.load(f)
                print(f"Your library >{self.name}< has been loaded")
        except FileNotFoundError:
            print("File not found")
            return
library1 = Library("my library")

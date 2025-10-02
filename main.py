def get_shelfs_book(quantity_books):
    for number in range(quantity_books):
        num_shelf = input("На какую полку добавить книгу? ")
        book_name = input("Введите название книги: ")
        authors = input("Укажите имя автора: ")
        book_format = {"name": book_name, "authors": authors}
        with open("l.txt", "a", encoding="utf8") as f:
            f.write(f"Shelf_{num_shelf} : {book_format}\n")
    return "Книги добавлены"


def read_file_library():
    with open("l.txt", "r", encoding="utf8") as f:
        for line in f:
            print(line)


def main():
    quantity_books = int(input("Сколько книг вы хотите добавить? "))
    print(get_shelfs_book(quantity_books))
    read_file_library()


if __name__ == '__main__':
    main()


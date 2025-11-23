import logging; logging.basicConfig(level=logging.INFO)
from inventory import LibraryInventory

inv = LibraryInventory()
while True:
    print("1 Add 2 Issue 3 Return 4 View 5 Search 6 Exit")
    try:
        c = int(input("Choose: "))
        if c == 1:
            t = input("Title: ")
            a = input("Author: ")
            i = input("ISBN: ")
            inv.add_book(t, a, i)
        elif c == 2:
            i = input("ISBN to issue: ")
            for b in inv.search_by_isbn(i):
                b.issue(); inv.save()
        elif c == 3:
            i = input("ISBN to return: ")
            for b in inv.search_by_isbn(i):
                b.return_book(); inv.save()
        elif c == 4:
            inv.display_all()
        elif c == 5:
            option = input("Search: t for title, i for isbn: ")
            if option == "t":
                for b in inv.search_by_title(input("Title: ")): print(b)
            else:
                for b in inv.search_by_isbn(input("ISBN: ")): print(b)
        elif c == 6: break
    except Exception as e:
        logging.error(f"Input error: {e}")
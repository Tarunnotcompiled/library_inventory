##Library Inventory System


This Python project helps manage a small library by keeping track of books, their availability, and lending status. It stores book information in a JSON file to keep the data saved between uses.

#output :

<img width="910" height="425" alt="Screenshot 2025-11-23 at 5 28 58 PM" src="https://github.com/user-attachments/assets/109a7614-a39e-41c6-b319-606ee9e4b013" />

#issued :

<img width="924" height="112" alt="Screenshot 2025-11-23 at 5 28 05 PM" src="https://github.com/user-attachments/assets/1439e76c-2265-432f-bb5d-6c86d81a5039" />

#returned :

<img width="1040" height="134" alt="Screenshot 2025-11-23 at 5 28 20 PM" src="https://github.com/user-attachments/assets/306145c4-161f-409d-af28-8f87aa26a922" />


##Features


1. Add new books with title, author, and ISBN information.

2. Issue books to users, marking them as "issued" when checked out.

3. Return books, changing their status back to "available".

4. View the complete list of books in the library.

5. Search for books either by title or by ISBN for quick access.

##How It Works


1. The Book class holds details about each book and tracks if it is available or issued.

2. The LibraryInventory class manages the list of books, supports searching, adding, displaying, and saving book information to a JSON file.

3. The main.py file provides a simple command-line interface where users can choose options from a menu to add, issue, return, search, or view books.

4. Data persistence is handled by reading and writing the book list to books.json.

Usage
Run the main.py script in a terminal. Follow the on-screen menu to manage your book collection easily by typing numbers for different operations.

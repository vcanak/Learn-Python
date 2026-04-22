"""
QUESTION 1: The Neighborhood Library

Old Mr. Kemal has been running a small neighborhood library for 30 years.
He keeps track of everything in a dusty notebook — book titles, authors,
page counts, and whether each book is currently lent out or sitting on a shelf.

Recently, his granddaughter suggested he move to a digital system. She asked
you to help build a simple Book tracking program.

Here's what Mr. Kemal needs:

- Each book has a title, an author, a page count, and a status
  (available or lent out). By default, every new book is available.
- He wants to be able to lend a book out and return it back.
  If someone tries to lend a book that is already lent out, it should
  warn them. Same if someone tries to return a book that's already available.
- When he prints a book, he wants to see something readable like:
    "Kürk Mantolu Madonna - Sabahattin Ali (224 pages) [Available]"
- When he checks a book in the Python shell (repr), he wants to see:
    Book('Kürk Mantolu Madonna', 'Sabahattin Ali', 224)
- He also wants a way to quickly check if a book is "long" (more than
  300 pages) using a simple True/False call on the object — like bool(book).

Create a Book class that satisfies all of Mr. Kemal's requirements.

Test your solution with:
    book1 = Book("Kürk Mantolu Madonna", "Sabahattin Ali", 224)
    book2 = Book("Huzur", "Ahmet Hamdi Tanpınar", 432)

    print(book1)        # readable output
    print(repr(book2))  # developer output
    print(bool(book1))  # False (not long)
    print(bool(book2))  # True (long)

    book1.lend()        # should work
    book1.lend()        # should warn: already lent
    print(book1)        # status should show Lent Out
    book1.return_book() # should work
    print(book1)        # status should show Available

OOP Concepts: __init__, __str__, __repr__, __bool__, instance methods
"""

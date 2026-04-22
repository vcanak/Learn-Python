"""
SOLUTION 1: The Neighborhood Library
Three different approaches demonstrated.
"""

# ============================================================
# APPROACH 1: Classic OOP with explicit methods
# ============================================================
class BookV1:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_available = True

    def __str__(self):
        status = "Available" if self.is_available else "Lent Out"
        return f"{self.title} - {self.author} ({self.pages} pages) [{status}]"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __bool__(self):
        return self.pages > 300

    def lend(self):
        if not self.is_available:
            print(f"Warning: '{self.title}' is already lent out!")
            return
        self.is_available = False
        print(f"'{self.title}' has been lent out.")

    def return_book(self):
        if self.is_available:
            print(f"Warning: '{self.title}' is already available!")
            return
        self.is_available = True
        print(f"'{self.title}' has been returned.")


# ============================================================
# APPROACH 2: Using property and status as a string
# ============================================================
class BookV2:
    AVAILABLE = "Available"
    LENT_OUT = "Lent Out"

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self._status = BookV2.AVAILABLE

    @property
    def status(self):
        return self._status

    def __str__(self):
        return f"{self.title} - {self.author} ({self.pages} pages) [{self.status}]"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __bool__(self):
        return self.pages > 300

    def lend(self):
        if self._status == BookV2.LENT_OUT:
            print(f"Warning: '{self.title}' is already lent out!")
            return False
        self._status = BookV2.LENT_OUT
        print(f"'{self.title}' has been lent out.")
        return True

    def return_book(self):
        if self._status == BookV2.AVAILABLE:
            print(f"Warning: '{self.title}' is already available!")
            return False
        self._status = BookV2.AVAILABLE
        print(f"'{self.title}' has been returned.")
        return True


# ============================================================
# APPROACH 3: Using Enum for status and raising exceptions
# ============================================================
from enum import Enum


class BookStatus(Enum):
    AVAILABLE = "Available"
    LENT_OUT = "Lent Out"


class BookV3:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.status = BookStatus.AVAILABLE

    def __str__(self):
        return f"{self.title} - {self.author} ({self.pages} pages) [{self.status.value}]"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __bool__(self):
        return self.pages > 300

    def lend(self):
        if self.status == BookStatus.LENT_OUT:
            raise ValueError(f"'{self.title}' is already lent out!")
        self.status = BookStatus.LENT_OUT
        print(f"'{self.title}' has been lent out.")

    def return_book(self):
        if self.status == BookStatus.AVAILABLE:
            raise ValueError(f"'{self.title}' is already available!")
        self.status = BookStatus.AVAILABLE
        print(f"'{self.title}' has been returned.")


# ============================================================
# TEST
# ============================================================
if __name__ == "__main__":
    print("=== Approach 1: Classic ===")
    book1 = BookV1("Kürk Mantolu Madonna", "Sabahattin Ali", 224)
    book2 = BookV1("Huzur", "Ahmet Hamdi Tanpınar", 432)

    print(book1)
    print(repr(book2))
    print(f"Is book1 long? {bool(book1)}")
    print(f"Is book2 long? {bool(book2)}")
    book1.lend()
    book1.lend()
    print(book1)
    book1.return_book()
    print(book1)

    print("\n=== Approach 2: Property + Status Constants ===")
    book3 = BookV2("İnce Memed", "Yaşar Kemal", 436)
    print(book3)
    book3.lend()
    print(book3)
    book3.return_book()

    print("\n=== Approach 3: Enum + Exceptions ===")
    book4 = BookV3("Tutunamayanlar", "Oğuz Atay", 724)
    print(book4)
    book4.lend()
    print(book4)
    try:
        book4.lend()
    except ValueError as e:
        print(f"Error caught: {e}")
    book4.return_book()
    print(book4)

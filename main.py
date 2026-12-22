from models import Book, DVD, Magazine, Member


book = Book("Python 101", 1, "A. Rao")

magazine = Magazine("Science Monthly", 2, 42)

dvd = DVD("Planet Earth", 3, 110)

alice = Member("Alice", 101)

bob = Member("Bob", 102, max_items=1)

print("1. Borrowing and invalid borrow")

try:

    alice.borrow(book)

    print("Alice borrowed:", book.describe())

    bob.borrow(book)

except ValueError as error:

    print("Could not borrow:", error)

print("\n2. Borrow limit and returning an item not borrowed")

try:

    bob.borrow(magazine)

    bob.borrow(dvd)

except ValueError as error:

    print("Could not borrow:", error)

try:

    alice.return_item(dvd)

except ValueError as error:

    print("Could not return:", error)

bob.return_item(magazine)

alice.borrow(magazine)

alice.borrow(dvd)

print("\n3. Encapsulation")

try:

    print(book.__available)

except AttributeError:

    print("Direct access to book.__available raises AttributeError.")

print("Book available via is_available():", book.is_available())

print("\n4. Polymorphic late fees for 3 days")

items = [book, magazine, dvd]

for item in items:

    print(item.describe(), "-> late fee: Rs", item.late_fee(3))

print("\n5. Returning items")

for item in items:

    fee = alice.return_item(item, days_late=3)

    print(f"Alice returned {item.title}; late fee: Rs {fee}")

print("Alice's borrowed titles:", alice.borrowed_titles())

print("\nTotal items created:", Book.total_items)

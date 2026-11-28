
from books import add_book, view_books, search_book

# Add Book
add_book(
    "Python Programming",
    "John Doe",
    "Python",
    10
)

# View Books
view_books()

# Search Book
search_book(1)

from books import update_book, delete_book

# Update Book
update_book(
    1,
    "Advanced Python",
    "John Doe",
    "Python",
    15
)

# Delete Book
delete_book(1)
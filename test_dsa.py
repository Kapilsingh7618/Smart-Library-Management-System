
from dsa_operations import (
    linear_search,
    bubble_sort,
    category_book_count,
    get_book_names,
    get_student_names
)

# 1. Linear Search
books = get_book_names()
linear_search(books, "Python Programming")


# 2. Bubble Sort
students = get_student_names()
bubble_sort(students)


# 3. Dictionary
category_book_count()


from students import (
    add_student,
    view_students,
    search_student,
    update_student
)


# Add Student
add_student(
    "Rahul Kumar",
    "rahul@gmail.com",
    "9876543210",
    "Python Full Stack"
)


# View Students
view_students()


# Search Student
search_student(1)


# Update Student
update_student(
    1,
    "Rahul Sharma",
    "rahul@gmail.com",
    "9876543210",
    "Python Full Stack"
)

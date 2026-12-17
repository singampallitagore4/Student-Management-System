
from db_connection import get_connection


# 1. Add Student
def add_student():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    name = input("Enter student name: ")
    email = input("Enter email: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")
    phone = input("Enter phone: ")

    query = """
    INSERT INTO students (name, email, age, course, phone)
    VALUES (%s, %s, %s, %s, %s)
    """

    try:
        cursor.execute(query, (name, email, age, course, phone))
        connection.commit()
        print("Student added successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        cursor.close()
        connection.close()


# 2. View Students
def view_students():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    print("\n--- Student Records ---")

    for student in records:
        print(student)

    cursor.close()
    connection.close()


# 3. Search Student
def search_student():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    record = cursor.fetchone()

    if record:
        print("Student Found:", record)
    else:
        print("Student not found!")

    cursor.close()
    connection.close()


# 4. Update Student
def update_student():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter student ID: "))
    course = input("Enter new course: ")

    query = """
    UPDATE students
    SET course = %s
    WHERE student_id = %s
    """

    cursor.execute(query, (course, student_id))
    connection.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found or no changes made.")

    cursor.close()
    connection.close()


# 5. Delete Student
def delete_student():

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    student_id = int(input("Enter student ID: "))

    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":

        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    else:
        print("Deletion cancelled.")

    cursor.close()
    connection.close()

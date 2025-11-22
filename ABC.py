import mysql.connector


class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Tanmay@12345",
            database="emp"
        )
        self.cursor = self.conn.cursor()

    def commit(self):
        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()


db = Database()


def create_table():
    query = """
    CREATE TABLE IF NOT EXISTS students(
        student_id INT AUTO_INCREMENT PRIMARY KEY,
        full_name VARCHAR(100),
        course VARCHAR(100),
        year_level INT,
        email VARCHAR(100)
    );
    """
    db.cursor.execute(query)
    db.commit()
    print("✔ Table 'students' created or verified!")


def add_student():
    full_name = input("Enter Full Name: ")
    course = input("Enter Course Name: ")
    year_level = int(input("Enter Year Level (1–4): "))
    email = input("Enter Email: ")

    query = """
        INSERT INTO students (full_name, course, year_level, email)
        VALUES (%s, %s, %s, %s)
    """
    values = (full_name, course, year_level, email)

    db.cursor.execute(query, values)
    db.commit()
    print("✔ Student added successfully!")


def view_students():
    query = "SELECT * FROM students"
    db.cursor.execute(query)
    rows = db.cursor.fetchall()

    print("\n------ STUDENT LIST ------")
    for row in rows:
        print(row)
    print("---------------------------\n")


def update_student():
    student_id = int(input("Enter Student ID to update: "))

    print("\nWhich field do you want to update?")
    print("1. Name")
    print("2. Course")
    print("3. Year Level")
    print("4. Email")

    choice = input("Select option: ")

    if choice == "1":
        new_value = input("Enter New Name: ")
        column = "full_name"

    elif choice == "2":
        new_value = input("Enter New Course: ")
        column = "course"

    elif choice == "3":
        new_value = int(input("Enter New Year Level: "))
        column = "year_level"

    elif choice == "4":
        new_value = input("Enter New Email: ")
        column = "email"

    else:
        print("Invalid choice!")
        return

    query = f"UPDATE students SET {column}=%s WHERE student_id=%s"
    values = (new_value, student_id)

    db.cursor.execute(query, values)
    db.commit()
    print("✔ Student updated successfully!")



def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    query = "DELETE FROM students WHERE student_id=%s"
    values = (student_id,)

    db.cursor.execute(query, values)
    db.commit()
    print("✔ Student record deleted!")



def menu():
    create_table()

    while True:
        print("""
========== STUDENT COURSE MANAGEMENT ==========
1. Add Student
2. View All Students
3. Update Student
4. Delete Student
5. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("✔ Exiting system...")
            db.close()
            break
        else:
            print("❌ Invalid option, try again!")


menu()

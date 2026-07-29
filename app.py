import sqlite3

def add_student(name, roll, email, department):
    conn = sqlite3.connect("college.db")
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO students(name, roll, email, department)
    VALUES (?, ?, ?, ?)
    """, (name, roll, email, department))

    conn.commit()
    conn.close()


def view_students():
    conn = sqlite3.connect("college.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    students = cur.fetchall()

    conn.close()

    return students


def add_grievance(name, roll, subject, complaint):
    conn = sqlite3.connect("college.db")
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO grievances(student_name, roll, subject, complaint)
    VALUES (?, ?, ?, ?)
    """, (name, roll, subject, complaint))

    conn.commit()
    conn.close()


def view_grievances():
    conn = sqlite3.connect("college.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM grievances")

    data = cur.fetchall()

    conn.close()

    return data


# Example Usage
add_student("Rahul", "22CS001", "rahul@gmail.com", "CSE")

add_grievance(
    "Rahul",
    "22CS001",
    "Library Issue",
    "Library closes too early."
)

print(view_students())
print(view_grievances())

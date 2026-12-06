import random
from datetime import date, timedelta

random.seed(42)

first_names = [
    "Hetvi", "Yash", "keya", "Krishant", "Mitali",
    "Krishna", "Deepika", "Krusnkant", "Aura", "Shree",
    "Shridhha", "Chhavi"
]

last_names = [
    "Shah", "Patel", "Desai", "Mehta", "Joshi"
]

branches = ["MCA", "BCA", "BBA", "BCom", "MBA"]
years = [1, 2, 3]

students = []

for student_id in range(1, 61):
    name = (
        first_names[(student_id - 1) % len(first_names)]
        + " "
        + last_names[(student_id - 1) // len(first_names)]
    )

    students.append({
        "student_id": student_id,
        "student_name": name,
        "branch": random.choice(branches),
        "year": random.choice(years),
        "referred_by": None
    })

referral_students = random.sample(range(2, 61), 25)

for student_id in referral_students:
    students[student_id - 1]["referred_by"] = random.randint(1, student_id - 1)

# Event details :-
events = [
    (1, "Coding Competition", 200, "Hall A"),
    (2, "Dance Battle", 150, "Hall B"),
    (3, "Singing Competition", 100, "Hall C"),
    (4, "Photography", 100, "Hall D"),
    (5, "Quiz Competition", 50, "Hall A"),
    (6, "Drama Competition", 150, "Hall B"),
    (7, "Fashion Show", 250, "Hall C"),
    (8, "Art Competition", 100, "Hall D")
]

pairs = [
    (student_id, event_id)
    for student_id in range(1, 51)
    for event_id in range(1, 7)
]

selected_pairs = random.sample(pairs, 200)

registrations = []

start_date = date(2026, 1, 1)

for reg_id, (student_id, event_id) in enumerate(selected_pairs, start=1):
    reg_date = start_date + timedelta(days=random.randint(0, 364))

    registrations.append(
        (reg_id, student_id, event_id, reg_date)
    )

# SQL file
sql = []

sql.append("CREATE DATABASE IF NOT EXISTS fest_db;")
sql.append("USE fest_db;")

sql.append("DROP TABLE IF EXISTS registrations;")
sql.append("DROP TABLE IF EXISTS students;")
sql.append("DROP TABLE IF EXISTS events;")

sql.append("""
CREATE TABLE students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100),
    branch VARCHAR(50),
    year INT,
    referred_by INT,
    FOREIGN KEY (referred_by) REFERENCES students(student_id)
);
""")

sql.append("""
CREATE TABLE events (
    event_id INT PRIMARY KEY,
    event_name VARCHAR(100),
    fee_inr INT,
    hall VARCHAR(50)
);
""")

sql.append("""
CREATE TABLE registrations (
    reg_id INT PRIMARY KEY,
    student_id INT,
    event_id INT,
    reg_date DATE,
    UNIQUE (student_id, event_id),
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (event_id) REFERENCES events(event_id)
);
""")

for s in students:
    referred_by = (
        str(s["referred_by"])
        if s["referred_by"] is not None
        else "NULL"
    )

    sql.append(
        f"INSERT INTO students VALUES "
        f"({s['student_id']}, '{s['student_name']}', "
        f"'{s['branch']}', {s['year']}, {referred_by});"
    )

for e in events:
    sql.append(
        f"INSERT INTO events VALUES "
        f"({e[0]}, '{e[1]}', {e[2]}, '{e[3]}');"
    )

for r in registrations:
    sql.append(
        f"INSERT INTO registrations VALUES "
        f"({r[0]}, {r[1]}, {r[2]}, '{r[3]}');"
    )

with open("fest_seed.sql", "w", encoding="utf-8") as file:
    file.write("\n".join(sql))

print("fest_seed.sql created successfully!")
print("Students:", len(students))
print("Events:", len(events))
print("Registrations:", len(registrations))
print("Unique student-event pairs:", len(set(selected_pairs)))

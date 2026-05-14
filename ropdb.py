import sqlite3

conn = sqlite3.connect("rmp.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS professors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    subject_name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    professor_id INTEGER,
    rating INTEGER NOT NULL,
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (professor_id) REFERENCES professors(id)
)
""")

professors = [
    ("Dr Akash Mathur", "CSE AIML", "Semiconductor"),
    ("Anjali Patel", "CSE AIML", "OOPs using C++"),
    ("Dr. Prashant Kumar", "CSE AIML", "Probability and Statistics"),
    ("Dr. Nikhil Jindal", "CSE AIML", "Applied Aptitude"),
    ("Ram Shankar Choudary", "CSE AIML", "Discrete Mathematics"),
]

cursor.executemany(
    "INSERT INTO professors (name, department, subject_name) VALUES (?, ?, ?)",
    professors
)

conn.commit()
conn.close()

print("Database ready!")
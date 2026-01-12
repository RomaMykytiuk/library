import sqlite3

DB_PATH = 'school.db'

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        );
        """)
        conn.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL UNIQUE
        )
        """)
        conn.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL ,
            course_id INTEGER NOT NULL , 
            grade INTEGER NULL ,
            status TEXT NOT NULL DEFAULT 'active',
            FOREGIN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE,
            FOREGIN KEY(student_id) REFERENCES students(id) ON DELETE CASCADE,
            UNIQUE(student_id, course_id) ,
            ON DELETE CASCADE
            CHECK (status IN ('active', 'dropped'))
            CHECK (grade IS NULL OR (grade BETWEEN 1 AND 12))
        )
        """)






if __name__ == '__main__':
    init_db()
    print('ok')




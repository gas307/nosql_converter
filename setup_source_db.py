import sqlite3

def create_database():
    # Połączenie z plikiem bazy (stworzy go, jeśli nie istnieje)
    conn = sqlite3.connect('source_data.db')
    cursor = conn.cursor()

    # Tworzenie tabeli Użytkowników
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')

    # Tworzenie tabeli Postów (z kluczem obcym do Users)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            title TEXT NOT NULL,
            content TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    # Dodanie przykładowych danych
    users = [(1, 'jan_kowalski', 'jan@example.com'), (2, 'anna_nowak', 'anna@example.com')]
    posts = [
        (101, 1, 'First Post', 'Hello world from Jan!'),
        (102, 1, 'Second Post', 'SQL is cool.'),
        (103, 2, 'Anna Blog', 'Welcome to my blog.')
    ]

    cursor.executemany('INSERT OR IGNORE INTO users VALUES (?,?,?)', users)
    cursor.executemany('INSERT OR IGNORE INTO posts VALUES (?,?,?,?)', posts)

    conn.commit()
    conn.close()
    print("Database 'source_data.db' created successfully with sample data.")

if __name__ == "__main__":
    create_database()
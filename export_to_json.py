import sqlite3
import json

def get_data_from_sql():
    conn = sqlite3.connect('source_data.db')
    # Pozwala odwoływać się do kolumn po nazwach, a nie tylko indeksach
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()

    # 1. Pobieramy wszystkich użytkowników
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    json_output = []

    for user in users:
        # Tworzymy bazowy słownik dla użytkownika
        user_data = dict(user)
        
        # 2. Dla każdego użytkownika pobieramy jego posty (Relacja 1:N)
        cursor.execute("SELECT title, content FROM posts WHERE user_id = ?", (user_data['id'],))
        posts = [dict(row) for row in cursor.fetchall()]
        
        # 3. "Zagnieżdżamy" posty wewnątrz dokumentu użytkownika
        user_data['posts'] = posts
        
        json_output.append(user_data)

    conn.close()
    return json_output

def save_to_file(data, filename="output_document.json"):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print(f"Success! Data exported to {filename}")

if __name__ == "__main__":
    data = get_data_from_sql()
    save_to_file(data)
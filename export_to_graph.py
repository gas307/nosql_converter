import sqlite3

def generate_cypher():
    conn = sqlite3.connect('source_data.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cypher_queries = []

    # 1. Tworzymy węzły Użytkowników
    cursor.execute("SELECT * FROM users")
    for user in cursor.fetchall():
        query = f"CREATE (:User {{id: {user['id']}, username: '{user['username']}', email: '{user['email']}'}});"
        cypher_queries.append(query)

    # 2. Tworzymy węzły Postów i Relacje
    cursor.execute("SELECT * FROM posts")
    for post in cursor.fetchall():
        # Tworzymy węzeł Posta
        post_query = f"CREATE (:Post {{id: {post['id']}, title: '{post['title']}'}});"
        cypher_queries.append(post_query)
        
        # Tworzymy relację: (User) -> [PUBLISHED] -> (Post)
        # Szukamy użytkownika po ID i postu po ID, a potem ich łączymy
        rel_query = (
            f"MATCH (u:User {{id: {post['user_id']}}}), (p:Post {{id: {post['id']}}}) "
            f"CREATE (u)-[:PUBLISHED]->(p);"
        )
        cypher_queries.append(rel_query)

    conn.close()
    return cypher_queries

def save_to_cypher(queries, filename="output_graph.cypher"):
    with open(filename, 'w', encoding='utf-8') as f:
        for q in queries:
            f.write(q + "\n")
    print(f"Success! Cypher script saved to {filename}")

if __name__ == "__main__":
    queries = generate_cypher()
    save_to_cypher(queries)
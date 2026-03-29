import sqlite3
import pandas as pd

def export_to_columnar():
    conn = sqlite3.connect('source_data.db')
    
    # 1. Wczytujemy tabele do obiektów DataFrame (Pandas)
    df_users = pd.read_sql_query("SELECT * FROM users", conn)
    df_posts = pd.read_sql_query("SELECT * FROM posts", conn)

    # 2. Zapisujemy dane do formatu kolumnowego Parquet
    # W świecie Big Data to jest odpowiednik "tabeli kolumnowej"
    df_users.to_parquet('users_columnar.parquet')
    df_posts.to_parquet('posts_columnar.parquet')

    print("Success! Data exported to Parquet files (Columnar format).")
    
    # Dla celów demonstracyjnych na zajęcia, podejrzymy jak to wygląda "płasko"
    print("\nPreview of Users Columnar Data:")
    print(df_users.head())
    
    conn.close()

if __name__ == "__main__":
    export_to_columnar()
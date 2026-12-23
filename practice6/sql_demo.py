import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (name TEXT)")
cur.executemany("INSERT INTO users VALUES (?)", [("Алиса",), ("Боб",)])

def safe_search(username):
    cur.execute("SELECT name FROM users WHERE name = ?", (username,))
    return cur.fetchall()

print("Поиск 'Алиса':", safe_search("Алиса"))
print("Поиск 'Неизвестный':", safe_search("Неизвестный"))
print("Попытка инъекции:", safe_search("' OR '1'='1"))

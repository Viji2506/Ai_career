
import sqlite3

conn = sqlite3.connect('database/database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY,
name TEXT,
education TEXT,
interests TEXT
)
''')

conn.commit()
conn.close()

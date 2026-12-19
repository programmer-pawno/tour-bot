import sqlite3

class Database:
    def __init__(self, db_file):
        self.connection = sqlite3.connect(db_file)
        self.cursor = self.connection.cursor()

    def user_exists(self, user_id):
        with self.connection:
            query = self.cursor.execute('SELECT * FROM users WHERE user_id=?', (user_id,)).fetchone()
            return bool(query)

    def add_user(self, user_id, fullname, preferences):
        with self.connection:
            self.cursor.execute('INSERT INTO users (user_id, fullname, preferences) VALUES (?, ?, ?)', (user_id, fullname, preferences))
    def get(self, user_id, table, column):
        with self.connection:
            query = self.cursor.execute(f'SELECT {column} FROM {table} WHERE user_id=?', (user_id,)).fetchone()
            return query[0]
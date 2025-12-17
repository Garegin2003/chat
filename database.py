import sqlite3
import threading

class Database:
    def __init__(self, db_file):
        self.db_file = db_file
        self.local = threading.local()

    def get_connection(self):
        if not hasattr(self.local, 'connection'):
            self.local.connection = sqlite3.connect(self.db_file)
        return self.local.connection

    def get_cursor(self):
        return self.get_connection().cursor()

    def create_table(self):
        cursor = self.get_cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS messages
                        (id INTEGER PRIMARY KEY AUTOINCREMENT, message TEXT)''')
        self.get_connection().commit()

    def insert_message(self, message):
        try:
            cursor = self.get_cursor()
            cursor.execute('''INSERT INTO messages (message) VALUES (?)''', (message,))
            self.get_connection().commit()
        except sqlite3.Error as e:
            print("An error occurred:", e)

    def get_all_messages(self):
        cursor = self.get_cursor()
        cursor.execute('''SELECT message FROM messages''')
        messages = cursor.fetchall()
        return messages

    def close(self):
        self.get_connection().close()

import sqlite3
import os

from config.config import DATABASE_PATH


class Database:

    def __init__(self):

        os.makedirs(
            DATABASE_PATH.parent,
            exist_ok=True
        )

        self.conn = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False
        )

        self.cursor = self.conn.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fact TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS knowledge(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS programs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            path TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS aliases(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alias TEXT UNIQUE,
            path TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS media_library(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            path TEXT UNIQUE,
            media_type TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS file_index(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            path TEXT UNIQUE
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS libraries(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            path TEXT UNIQUE
        )
        """)

        self.conn.commit()

    def save_media(self, title, path, media_type):

        self.cursor.execute(
            """
            INSERT OR REPLACE INTO media_library(
                title,
                path,
                media_type
            )
            VALUES(?,?,?)
            """,
            (
                title,
                path,
                media_type
            )
        )

        self.conn.commit()


    def save_file_index(
        self,
        filename,
        path
    ):

        self.cursor.execute(
            """
            INSERT OR REPLACE INTO file_index(
                filename,
                path
            )
            VALUES(?,?)
            """,
            (
                filename,
                path
            )
        )

        self.conn.commit()



    def clear_file_index(self):

        self.cursor.execute(
            "DELETE FROM file_index"
        )

        self.conn.commit()



    def search_file_index(
        self,
        text
    ):

        self.cursor.execute(
            """
            SELECT filename,path
            FROM file_index
            WHERE filename LIKE ?
            LIMIT 20
            """,
            (
                f"%{text}%",
            )
        )

        return self.cursor.fetchall()
    
    def save_library(
        self,
        name,
        path
    ):

        self.cursor.execute(
            """
            INSERT OR REPLACE INTO libraries(
                name,
                path
            )
            VALUES(?,?)
            """,
            (
                name,
                path
            )
        )

        self.conn.commit()



    def get_libraries(self):

        self.cursor.execute(
            """
            SELECT name,path
            FROM libraries
            ORDER BY name
            """
        )

        return self.cursor.fetchall()
    
    def get_library_by_index(
        self,
        index
    ):

        libraries = self.get_libraries()

        if 0 <= index < len(libraries):

            return libraries[index]

        return None

    def get_media(self, media_type):

        self.cursor.execute(
            """
            SELECT title,path
            FROM media_library
            WHERE media_type=?
            ORDER BY title
            """,
            (
                media_type,
            )
        )

        return self.cursor.fetchall()



    def clear_media(self, media_type):

        self.cursor.execute(
            """
            DELETE FROM media_library
            WHERE media_type=?
            """,
            (
                media_type,
            )
        )

        self.conn.commit()

    def get_series(self):

        return self.get_media(
            "series"
        )
    
    def get_series_by_index(self, index):

        series = self.get_media(
            "series"
       )

        if 0 <= index < len(series):

            return series[index]

        return None

    def save_message(self, role, content):

        self.cursor.execute(
            """
            INSERT INTO messages(role, content)
            VALUES (?, ?)
            """,
            (role, content)
        )

        self.conn.commit()

    def get_last_messages(self, limit=20):

        self.cursor.execute(
            """
            SELECT role, content
            FROM messages
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        )

        return self.cursor.fetchall()

    def save_memory(self, fact):

        self.cursor.execute(
            """
            INSERT INTO memories(fact)
            VALUES(?)
            """,
            (fact,)
        )

        self.conn.commit()

    def get_memories(self):

        self.cursor.execute(
            """
            SELECT fact
            FROM memories
            ORDER BY id DESC
            """
        )

        return self.cursor.fetchall()

    def save_log(self, action):

        self.cursor.execute(
            """
            INSERT INTO logs(action)
            VALUES(?)
            """,
            (action,)
        )

        self.conn.commit()

    def save_program(self, name, path):

        self.cursor.execute(
            """
            INSERT OR REPLACE INTO programs(
                name,
                path
            )
            VALUES (?, ?)
            """,
            (name, path)
        )

        self.conn.commit()


    def get_program(self, name):

        self.cursor.execute(
            """
            SELECT path
            FROM programs
            WHERE name = ?
            """,
            (name,)
        )

        return self.cursor.fetchone()
    
    def delete_program(self, name):

        self.cursor.execute(
            """
            DELETE FROM programs
            WHERE name = ?
            """,
            (name,)
        )

        self.conn.commit()

    def save_alias(self, alias, path):

        self.cursor.execute(
            """
            INSERT OR REPLACE INTO aliases(
                alias,
                path
            )
            VALUES(?,?)
            """,
            (
                alias.lower(),
                path
            )
        )

        self.conn.commit()



    def get_alias(self, alias):

        self.cursor.execute(
            """
            SELECT path
            FROM aliases
            WHERE alias=?
            """,
            (
                alias.lower(),
            )
        )

        return self.cursor.fetchone()
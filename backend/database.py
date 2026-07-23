import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "chat.db"

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats(

        id TEXT PRIMARY KEY,

        title TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        chat_id TEXT,

        role TEXT,

        content TEXT,

        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(chat_id) REFERENCES chats(id)

    )
    """)

    conn.commit()
    conn.close()


def create_chat(chat_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chats(id,title)
        VALUES(?,?)
        """,
        (chat_id, "New Chat"),
    )

    conn.commit()
    conn.close()


def get_all_chats():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id,title
    FROM chats
    ORDER BY created_at DESC
    """)

    chats = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return chats


def get_chat_title(chat_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT title
        FROM chats
        WHERE id=?
        """,
        (chat_id,),
    )

    row = cursor.fetchone()

    conn.close()

    if row:
        return row["title"]

    return None


def update_chat_title(chat_id, title):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE chats
        SET title=?
        WHERE id=?
        """,
        (title, chat_id),
    )

    conn.commit()
    conn.close()


def add_message(chat_id, role, content):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO messages(chat_id,role,content)
        VALUES(?,?,?)
        """,
        (chat_id, role, content),
    )

    conn.commit()
    conn.close()


def get_messages(chat_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            role,
            content
        FROM messages
        WHERE chat_id=?
        ORDER BY id
        """,
        (chat_id,),
    )

    messages = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return messages
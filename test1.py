import sqlite3

def get_user_by_id(user_id):
    """
    通过 ID 获取用户信息
    """
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchone()

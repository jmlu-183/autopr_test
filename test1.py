import sqlite3

def get_user_by_id(user_id):
    """
    通过 ID 获取用户信息
    """
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # 使用参数化查询，这是安全的写法
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

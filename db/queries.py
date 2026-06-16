import sqlite3
from config import path_db


def get_connection():
    conn = sqlite3.connect(path_db)
    conn.row_factory = sqlite3.Row
    return conn


create_table = 'CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, tasks TEXT NOT NULL)'

insert_task = 'INSERT INTO tasks (tasks) VALUES (?)'

select_tasks = 'SELECT id, tasks FROM tasks'

update_task = 'UPDATE tasks SET tasks = ? WHERE id = ?'

delete_task = 'DELETE FROM tasks WHERE id = ?'

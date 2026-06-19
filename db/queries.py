import sqlite3
from config import path_db


def get_connection():
    conn = sqlite3.connect(path_db)
    conn.row_factory = sqlite3.Row
    return conn


create_table = 'CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, tasks TEXT NOT NULL, completed INTEGER DEFAULT 0)'

insert_task = 'INSERT INTO tasks (tasks) VALUES (?)'

select_tasks = 'SELECT id, tasks, completed FROM tasks'

select_tasks_completed = 'SELECT id, tasks, completed FROM tasks WHERE completed = 1'

select_tasks_uncompleted = 'SELECT id, tasks, completed FROM tasks WHERE completed = 0'

update_task = 'UPDATE tasks SET tasks = ? WHERE id = ?'
update_task_completed = 'UPDATE tasks SET completed = ? WHERE id = ?'

delete_task = 'DELETE FROM tasks WHERE id = ?'
delete_completed = 'DELETE FROM tasks WHERE completed = 1'

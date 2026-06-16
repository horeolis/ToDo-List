import flet as ft
from db import main_db


def main_page(page: ft.Page):
    page.title = "To-Do List"


    page.theme_mode = "dark"


    task_list = ft.Column()





    def view_tasks(task_id, task_text):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        def save_edit(_):
            main_db.update_task(task_id, new_task = task_field.value)
            task_field.read_only = True

        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_edit)






        def enable_edit(_):
            if task_field.read_only:
                task_field.read_only = False
            else:
                task_field.read_only = True
        
        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)

        def delete_task(_):
            main_db.delete_task_db(task_id)
            task_list.controls.remove(row)
            page.update()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_task, icon_color="red")

        row = ft.Row([task_field, edit_button, save_button, delete_button])
        return row
    


    task_input = ft.TextField(label="Новая задача", on_submit=None, expand=True)
    task_button = ft.IconButton(icon=ft.Icons.ADD, on_click=None)

    def add_task(_):
        if task_input.value and task_input.value.strip():
            task_text = task_input.value.strip()
            task_id = main_db.add_task_db(task=task_text)
            
            task_list.controls.append(view_tasks(task_id, task_text))
            task_input.value = ""


    task_input.on_submit = add_task
    task_button.on_click = add_task

    row_main = ft.Row([task_input, task_button])

    page.add(row_main, task_list)


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main_page)

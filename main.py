import flet as ft
from db import main_db


def main_page(page: ft.Page):
    page.title = "To-Do List"
    page.theme_mode = "dark"

    task_list = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=15)

    filter_type = "all"

    def load_task():
        task_list.controls.clear()
        for task_id, task, completed in main_db.get_tasks(filter_type=filter_type):
            task_list.controls.append(view_tasks(task_id=task_id, task_text=task, completed=completed))

    def toggle_theme(_):
        if page.theme_mode == "dark":
            page.theme_mode = "light"
        else:
            page.theme_mode = "dark"

    theme_change_button = ft.IconButton(icon=ft.Icons.CHANGE_CIRCLE, on_click=toggle_theme)

    def view_tasks(task_id, task_text, completed=None):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_task(task_id=task_id, is_completed=e.control.value)
        )

        def save_edit(_):
            main_db.update_task(task_id, new_task=task_field.value)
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

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_task, icon_color="red")

        row = ft.Row([checkbox, task_field, edit_button, save_button, delete_button])
        return row

    task_input = ft.TextField(label="Новая задача", on_submit=None, expand=True)
    task_button = ft.IconButton(icon=ft.Icons.ADD, on_click=None)

    def toggle_task(task_id, is_completed):
        main_db.update_task(task_id=task_id, completed=int(is_completed))
        load_task()

    def add_task(_):
        if task_input.value and task_input.value.strip():
            task_text = task_input.value.strip()
            task_id = main_db.add_task_db(task=task_text)
            task_list.controls.append(view_tasks(task_id, task_text))
            task_input.value = ""

    task_input.on_submit = add_task
    task_button.on_click = add_task

    def clear_completed_tasks(_):
        main_db.clear_completed()
        load_task()

    clear_button = ft.ElevatedButton("Очистить выполненные", on_click=clear_completed_tasks)

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_task()

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все задачи', on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('В работе', on_click=lambda e: set_filter('uncompleted')),
        ft.ElevatedButton('Готово', on_click=lambda e: set_filter('completed'))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    row_main = ft.Row([task_input, filter_buttons, task_button, theme_change_button])

    page.add(row_main, clear_button, task_list)
    load_task()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main_page)

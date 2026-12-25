from nicegui import ui, app

from backend.search import search
from backend.save import save
from backend.record import Record, new_record
from aes_bridge import encrypt, decrypt
from gui.generator import open_generator


def delete_record(i: int):
    def del_record():
        app.storage.client["records"].pop(i)
        save()
        custom_table.refresh()
        dial.close()
    with ui.dialog() as dial, ui.card():
        ui.label("Вы уверенны?")
        ui.button("Да").on_click(del_record)
        ui.button("Нет").on_click(dial.close)
    dial.open()


def add_record():
    app.storage.client["records"].append(new_record())
    save()
    custom_table.refresh()


@ui.refreshable
def custom_table():
    records = app.storage.client["records"]

    found = search(
        records=records,
        site=app.storage.client["site_filter"],
        login=app.storage.client["login_filter"],
        tags=app.storage.client["tag_filter"]
    )
    with ui.grid(columns=5):
        ui.label("№").classes('border border-gray-300 p-2 text-center')
        ui.label("Сайт").classes('border border-gray-300 p-2 text-center')
        ui.label("Логин").classes('border border-gray-300 p-2 text-center')
        ui.label("Тэги").classes('border border-gray-300 p-2 text-center')
        ui.label("Пароль").classes('border border-gray-300 p-2 text-center')
        for index in found:
            record = records[index]
            with ui.column().classes('border border-gray-300 p-2 text-center'):
                ui.label(f"{index}")
                ui.button("-", color="red").on_click(lambda i=index: delete_record(i))
            ui.input().bind_value(record, "Site").on_value_change(save).classes('border border-gray-300 p-2 text-center')
            ui.input().bind_value(record, "Login").on_value_change(save).classes('border border-gray-300 p-2 text-center')
            ui.input_chips().bind_value(record, "Tags").on_value_change(save).classes('border border-gray-300 p-2 text-center')
            password_cell(record)

    ui.button("+").classes("w-full").on_click(add_record)


def password_cell(record):
    # ячейка-контейнер: её содержимое заменяется на лету (input <-> кнопка 🔑)
    cell = ui.column()

    def on_change():
        save()
        if not record["Password"]:
            render()

    def render():
        cell.clear()
        with cell:
            if record["Password"]:
                ui.input().bind_value(record, "Password").on_value_change(on_change).classes('border border-gray-300 p-2 text-center')
            else:
                ui.button("🔑", on_click=lambda: open_generator(record, custom_table.refresh)).tooltip(
                    "Сгенерировать или ввести пароль"
                )

    render()

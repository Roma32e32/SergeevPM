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
    with ui.dialog() as dial, ui.card().classes('pm-confirm-card'):
        ui.label("Вы уверенны?").classes('text-lg')
        with ui.row().classes('pm-confirm-buttons'):
            ui.button("Да").on_click(del_record).classes('pm-btn-danger')
            ui.button("Нет").on_click(dial.close).props('flat')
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
    with ui.grid(columns=6).classes('pm-table'):
        ui.label("№").classes('pm-th')
        ui.label("Сайт").classes('pm-th')
        ui.label("Логин").classes('pm-th')
        ui.label("Тэги").classes('pm-th')
        ui.label("Пароль").classes('pm-th')
        ui.label("✕").classes('pm-th')
        for index in found:
            record = records[index]
            ui.label(f"{index}").classes('pm-idx')
            ui.input().bind_value(record, "Site").on_value_change(save).classes('text-center')
            ui.input().bind_value(record, "Login").on_value_change(save).classes('text-center')
            ui.input_chips().bind_value(record, "Tags").on_value_change(save)
            password_cell(record)
            ui.button("-", on_click=lambda i=index: delete_record(i)).classes('pm-del')

    ui.button("+").classes("pm-add").on_click(add_record)


def password_cell(record):
    # ячейка-контейнер: её содержимое заменяется на лету (input <-> кнопка 🔑)
    cell = ui.column().classes('pm-pw-cell')

    def on_change():
        save()
        if not record["Password"]:
            render()

    def render():
        cell.clear()
        with cell:
            if record["Password"]:
                ui.input().bind_value(record, "Password").on_value_change(on_change).classes('text-center')
            else:
                ui.button("🔑", on_click=lambda: open_generator(record, custom_table.refresh)).classes('pm-key').tooltip(
                    "Сгенерировать или ввести пароль"
                )

    render()

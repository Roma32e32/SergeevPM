from nicegui import ui

with ui.dialog() as dialog, ui.card():
    ui.label('Привет, мир!')
    ui.button('Закрыть', on_click=dialog.close)

ui.button('Открыть диалог', on_click=dialog.open)
ui.run(native=True)
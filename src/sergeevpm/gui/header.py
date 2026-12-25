from nicegui import ui

def nav():
    with ui.header().classes('pm-header'):
        ui.label('🔐 SergeevPM').classes('pm-brand')
        ui.space()
        ui.button("Главная", on_click=lambda: ui.navigate.to("/")).classes('pm-nav-btn').props('flat')
        ui.button("Открыть файл", on_click=lambda: ui.navigate.to("/open")).classes('pm-nav-btn').props('flat')
        ui.button("Манеджер Паролей", on_click=lambda: ui.navigate.to("/pm")).classes('pm-nav-btn').props('flat')
        # ui.button('Генератор Паролей', on_click=lambda: ui.navigate.to('gen'))

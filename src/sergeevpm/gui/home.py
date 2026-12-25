from nicegui import ui
from .header import nav

#@ui.page("/home")
def home():
    #nav()
    # ambient-фон: два медленно плывущих световых пятна (чистый CSS, за контентом)
    ui.element('div').classes('pm-aurora pm-aurora-1')
    ui.element('div').classes('pm-aurora pm-aurora-2')
    with ui.column().classes('pm-home'):
        ui.label('🔐').classes('pm-home-lock')
        ui.label("Сие замечательное приложение сделано студентом").classes('pm-home-title')
        ui.label("группы ИСП-225п").classes('pm-home-line')
        ui.label("Сергеевым Романом").classes('pm-home-line pm-home-author')
        with ui.row().classes('pm-home-badges'):
            for name in ('Python', 'NiceGUI 4.0', 'AES', 'офлайн'):
                ui.badge(name).classes('pm-badge')
        ui.label("В рамках учебной практики 04").classes('pm-home-line pm-home-dim')

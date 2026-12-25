from nicegui import ui
from gui.home import home
from gui.open_pwm import open_pwm
from gui.password_manager import password_manager
from gui.header import nav
from gui.styles import apply_styles

@ui.page('/')
def layout():
    apply_styles()
    nav()
    ui.sub_pages({
        '/' : home,
        '/open': open_pwm,
        '/pm': password_manager,
    })

ui.run(native=True, title='SergeevPM — Менеджер паролей', favicon='🔐', dark=True, window_size=(1100, 760))

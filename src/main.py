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

def main() -> None:
    # reload=False обязателен: при reload=True NiceGUI поднимает дочерний процесс
    # (multiprocessing), который реимпортирует приложение без ui.run() и падает
    # на lifespan с "You must call ui.run() to start the server".
    ui.run(native=True, reload=False, title='SergeevPM — Менеджер паролей', favicon='🔐', dark=True, window_size=(1100, 760))

if __name__ == '__main__':
    main()

"""Тема оформления приложения: тёмная «midnight» с неоновыми акцентами.

Весь CSS собран здесь. Чтобы вернуться к стандартному виду NiceGUI,
достаточно убрать вызов apply_styles() в main.py.
"""
from nicegui import ui

CSS = """
/* Всё оформление кладётся в слой utilities (он объявлен последним в NiceGUI),
   иначе правила Quasar/Tailwind с !important побеждают наши по каскаду слоёв. */
@layer utilities {

/* ========== Палитра ========== */
:root {
    --pm-accent-1: #7c5cff;   /* фиолетовый */
    --pm-accent-2: #00d4ff;   /* голубой */
    --pm-bg: #0a0d1c;         /* глубокий фон */
    --pm-surface: #141a35;    /* поверхности (панели, карточки) */
    --pm-surface-2: #1c2450;  /* приподнятые поверхности */
    --pm-border: #2c3663;     /* границы */
    --pm-text: #e9ecfa;       /* основной текст */
    --pm-dim: #97a0c8;        /* вторичный текст */
    --pm-danger: #ff5c7a;     /* удаление */
    --pm-success: #2ee59d;    /* сохранение */
    --pm-grad: linear-gradient(135deg, #7c5cff 0%, #00d4ff 100%);
}

/* ========== Фон страницы ========== */
body {
    background:
        radial-gradient(900px 480px at 12% -8%, rgba(124, 92, 255, 0.16), transparent 60%),
        radial-gradient(820px 420px at 108% 6%, rgba(0, 212, 255, 0.10), transparent 55%),
        var(--pm-bg) !important;
    color: var(--pm-text);
    font-family: "Segoe UI", system-ui, -apple-system, Roboto, "Helvetica Neue", Arial, sans-serif;
}
#q-app { background: transparent !important; }

/* Полосы прокрутки */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--pm-border); border-radius: 8px; }
::-webkit-scrollbar-thumb:hover { background: #3d4a85; }

/* ========== Шапка ========== */
.q-header.pm-header {
    background: linear-gradient(90deg, rgba(34, 20, 84, 0.92), rgba(17, 23, 58, 0.92) 55%, rgba(10, 32, 62, 0.92)) !important;
    border-bottom: 1px solid var(--pm-border);
    box-shadow: 0 6px 30px rgba(0, 0, 0, 0.45);
    padding: 0 20px;
    min-height: 58px;
    /* Quasar выставляет flex-start — центрируем содержимое по вертикали */
    align-items: center;
}
.pm-brand {
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 0.04em;
    background: var(--pm-grad);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    white-space: nowrap;
    margin-right: 8px;
}
.q-header .q-btn.pm-nav-btn {
    color: #ccd4f5;
    border-radius: 10px;
    letter-spacing: 0.06em;
    font-weight: 600;
    transition: color 0.18s, background 0.18s, box-shadow 0.18s;
}
.q-header .q-btn.pm-nav-btn:hover {
    color: #ffffff;
    background: rgba(124, 92, 255, 0.18);
    box-shadow: inset 0 0 0 1px rgba(124, 92, 255, 0.5);
}

/* ========== Панель поиска ========== */
.pm-search {
    background: var(--pm-surface);
    border: 1px solid var(--pm-border);
    border-radius: 16px;
    padding: 16px 18px;
    margin: 18px 18px 0;
    box-shadow: 0 10px 34px rgba(0, 0, 0, 0.35);
    gap: 14px;
    align-items: center;
}
.pm-search .q-field { flex: 1; }

/* ========== Таблица ========== */
.pm-table {
    background: var(--pm-surface);
    border: 1px solid var(--pm-border);
    border-radius: 16px;
    margin: 16px 18px;
    padding: 4px 16px 16px;
    box-shadow: 0 10px 34px rgba(0, 0, 0, 0.35);
    row-gap: 2px;
}
/* шапка таблицы */
.pm-th {
    color: var(--pm-dim);
    text-transform: uppercase;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.14em;
    padding: 14px 8px 10px;
    border-bottom: 2px solid;
    border-image: var(--pm-grad) 1;
    text-align: center;
}
/* зебра: чётные строки records (дети 7..12, 19..24, ...; по 6 ячеек в строке) */
.pm-table > *:nth-child(12n+7),
.pm-table > *:nth-child(12n+8),
.pm-table > *:nth-child(12n+9),
.pm-table > *:nth-child(12n+10),
.pm-table > *:nth-child(12n+11),
.pm-table > *:nth-child(12n+12) {
    background: rgba(124, 92, 255, 0.055);
    border-radius: 8px;
}
.pm-table > *:hover { background: rgba(0, 212, 255, 0.08); border-radius: 8px; }
/* ячейки с инпутами: убираем рамку Quasar, оставляем подчёркивание */
.pm-table .q-field { --q-field-border-color: transparent; }
.pm-table .q-field:not(.q-field--focused) .q-field__control:before {
    border-bottom: 1px solid var(--pm-border);
}
.pm-table .q-field .q-field__control:before { border-bottom-color: var(--pm-border); }
.pm-table .q-field--focused .q-field__control:before {
    border-bottom: 2px solid;
    border-image: var(--pm-grad) 1;
}
.pm-table .q-field__control, .pm-table .q-field__native { color: var(--pm-text); }
.pm-table .q-chip {
    background: rgba(124, 92, 255, 0.16);
    border: 1px solid rgba(124, 92, 255, 0.5);
    color: #cfc6ff;
}
.pm-idx { display: flex; align-items: center; justify-content: center; color: var(--pm-dim); }

/* ========== Поля ввода: текст во всех полях — по центру ========== */
.q-field input,
.q-field textarea { text-align: center; }

/* кнопки в таблице */
/* !!! У NiceGUI кнопки по умолчанию получают классы bg-primary/text-white
    (утилиты с !important), поэтому свои фоны/цвета переопределяем тоже через !important */
.q-btn.pm-del {
    color: var(--pm-danger) !important;
    background: transparent !important;
    border: 1px solid transparent;
    border-radius: 999px;
    min-width: 34px;
    transition: all 0.18s;
    /* кнопка — самостоятельная ячейка CSS-сетки: держим её компактной по центру */
    justify-self: center;
    align-self: center;
}
.q-btn.pm-del:hover {
    background: rgba(255, 92, 122, 0.14) !important;
    border-color: var(--pm-danger);
    box-shadow: 0 0 14px rgba(255, 92, 122, 0.35);
}
.q-btn.pm-key {
    font-size: 20px;
    border-radius: 999px;
    border: 1px solid var(--pm-border);
    background: rgba(28, 36, 80, 0.55) !important;
    color: var(--pm-text) !important;
    transition: all 0.18s;
}
.q-btn.pm-key:hover {
    border-color: var(--pm-accent-1);
    box-shadow: 0 0 18px rgba(124, 92, 255, 0.45);
    transform: translateY(-1px);
}
/* ячейка-контейнер пароля: кнопка генерации — по центру ячейки
   (у .nicegui-column NiceGUI ставит align-items: flex-start) */
.pm-pw-cell { align-items: center; justify-content: center; }
.q-btn.pm-add {
    background: var(--pm-grad) !important;
    color: #fff !important;
    font-weight: 700;
    font-size: 18px;
    border-radius: 12px;
    margin: 0 18px 18px;
    width: calc(100% - 36px);
    transition: filter 0.18s, box-shadow 0.18s;
}
.q-btn.pm-add:hover {
    filter: brightness(1.12);
    box-shadow: 0 0 22px rgba(124, 92, 255, 0.5);
}

/* ========== Кнопки-акценты ========== */
.q-btn.pm-btn-accent {
    background: var(--pm-grad) !important;
    color: #fff !important;
    font-weight: 700;
    letter-spacing: 0.05em;
    border-radius: 10px;
    transition: filter 0.18s, box-shadow 0.18s;
}
.q-btn.pm-btn-accent:hover {
    filter: brightness(1.12);
    box-shadow: 0 0 18px rgba(124, 92, 255, 0.5);
}
.q-btn.pm-btn-success {
    background: linear-gradient(135deg, #17c98d, #2ee59d) !important;
    color: #04281a !important;
    font-weight: 700;
    letter-spacing: 0.05em;
    border-radius: 10px;
    transition: filter 0.18s, box-shadow 0.18s;
}
.q-btn.pm-btn-success:hover {
    filter: brightness(1.1);
    box-shadow: 0 0 18px rgba(46, 229, 157, 0.45);
}
.q-btn.pm-btn-danger {
    background: linear-gradient(135deg, #ff5c7a, #ff8a5c) !important;
    color: #2b060f !important;
    font-weight: 700;
    border-radius: 10px;
    transition: filter 0.18s, box-shadow 0.18s;
}
.q-btn.pm-btn-danger:hover {
    filter: brightness(1.1);
    box-shadow: 0 0 18px rgba(255, 92, 122, 0.45);
}

/* ========== Диалоги ========== */
.q-dialog .q-card.pm-dialog-card,
.q-dialog .q-card.pm-confirm-card {
    background: var(--pm-surface);
    border: 1px solid var(--pm-border);
    border-radius: 18px;
    box-shadow: 0 0 70px rgba(124, 92, 255, 0.22), 0 24px 60px rgba(0, 0, 0, 0.55);
    padding: 26px 28px;
}
.pm-dialog-title {
    font-size: 22px;
    font-weight: 800;
    letter-spacing: 0.02em;
    background: var(--pm-grad);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}
.pm-mono input, .pm-mono .q-field__native, .pm-mono textarea {
    font-family: "Cascadia Code", "Consolas", "Courier New", monospace !important;
    letter-spacing: 0.04em;
}
/* слайдер и чекбоксы — в акцентных цветах */
.q-slider .q-slider__track { background: rgba(124, 92, 255, 0.25); }
.q-slider .q-slider__selection-range { background: var(--pm-grad); }
.q-slider .q-slider__thumb { background: var(--pm-accent-2); box-shadow: 0 0 12px rgba(0, 212, 255, 0.6); }
.q-checkbox .q-checkbox__inner svg { color: var(--pm-accent-1); }

/* ========== Сепаратор ========== */
.q-separator { background: var(--pm-border); opacity: 1; }

/* ========== Главная ========== */
/* NiceGUI сжимает контейнер sub-pages по контенту — растягиваем на всю ширину,
   чтобы центрирование колонок (.pm-home / .pm-open) работало */
.nicegui-sub-pages { width: 100%; }
.pm-dim-text { color: var(--pm-dim); }
.pm-open {
    align-items: center;
    justify-content: center;
    min-height: 70vh;
    gap: 14px;
    width: 100%;
}
.pm-home {
    align-items: center;
    justify-content: center;
    min-height: 70vh;
    gap: 10px;
    width: 100%;
}
.pm-home-title {
    font-size: 26px;
    font-weight: 800;
    background: var(--pm-grad);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
}
.pm-home-line { color: var(--pm-dim); font-size: 16px; }
.pm-home-author { color: var(--pm-text); font-weight: 700; }
.pm-home-dim { font-size: 14px; opacity: 0.75; }

/* ambient-фон главной: два размытых световых пятна, медленно плывущих за контентом */
.pm-aurora {
    position: fixed;
    border-radius: 50%;
    filter: blur(90px);
    opacity: 0.32;
    pointer-events: none;
    z-index: 0;
    animation: pm-fade-in 1.6s ease both;
}
.pm-aurora-1 {
    width: 460px; height: 460px;
    background: radial-gradient(circle, rgba(124, 92, 255, 0.55), transparent 70%);
    top: -100px; left: -100px;
    animation: pm-fade-in 1.6s ease both, pm-drift-1 16s ease-in-out infinite alternate;
}
.pm-aurora-2 {
    width: 420px; height: 420px;
    background: radial-gradient(circle, rgba(0, 212, 255, 0.4), transparent 70%);
    bottom: -80px; right: -80px;
    animation: pm-fade-in 1.6s ease both, pm-drift-2 20s ease-in-out infinite alternate;
}
@keyframes pm-fade-in { from { opacity: 0; } to { opacity: 0.32; } }
@keyframes pm-drift-1 { to { transform: translate(140px, 90px) scale(1.15); } }
@keyframes pm-drift-2 { to { transform: translate(-120px, -80px) scale(1.1); } }

/* появление контента главной: ступенчатый fade-up */
.pm-home { position: relative; z-index: 1; }
.pm-home > * { opacity: 0; animation: pm-rise 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards; }
.pm-home > *:nth-child(1) { animation-delay: 0.00s; }
.pm-home > *:nth-child(2) { animation-delay: 0.10s; }
.pm-home > *:nth-child(3) { animation-delay: 0.20s; }
.pm-home > *:nth-child(4) { animation-delay: 0.30s; }
.pm-home > *:nth-child(5) { animation-delay: 0.40s; }
.pm-home > *:nth-child(6) { animation-delay: 0.50s; }
@keyframes pm-rise {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}

/* замок: мягкая «дышащая» пульсация со свечением
   (pm-rise из .pm-home > * перезатёрт shorthand'ом — перечисляем обе анимации) */
.pm-home-lock {
    font-size: 64px;
    line-height: 1.1;
    filter: drop-shadow(0 0 22px rgba(124, 92, 255, 0.55));
    animation: pm-rise 0.65s cubic-bezier(0.22, 1, 0.36, 1) forwards,
               pm-lock-pulse 3.2s ease-in-out infinite;
}
@keyframes pm-lock-pulse {
    0%, 100% { transform: scale(1); filter: drop-shadow(0 0 16px rgba(124, 92, 255, 0.4)); }
    50% { transform: scale(1.07); filter: drop-shadow(0 0 30px rgba(0, 212, 255, 0.6)); }
}

/* бейджи стека: стеклянные пилюли с подъёмом при наведении */
.pm-home-badges { margin-top: 12px; gap: 8px; justify-content: center; }
.pm-badge {
    background: rgba(28, 36, 80, 0.55) !important;
    border: 1px solid var(--pm-border);
    color: var(--pm-text) !important;
    border-radius: 999px;
    padding: 6px 14px;
    font-size: 13px;
    transition: transform 0.18s, border-color 0.18s, box-shadow 0.18s;
}
.pm-badge:hover {
    border-color: var(--pm-accent-1);
    box-shadow: 0 0 16px rgba(124, 92, 255, 0.4);
    transform: translateY(-2px);
}

/* уважение к тем, кому анимации мешают */
@media (prefers-reduced-motion: reduce) {
    .pm-aurora, .pm-home-lock, .pm-home-title, .pm-home > * { animation: none !important; opacity: 1; }
}

} /* конец @layer utilities */
"""


def apply_styles() -> None:
    """Подключает тему к текущей странице (вызывается один раз на клиента)."""
    ui.add_css(CSS)

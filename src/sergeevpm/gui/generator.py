from nicegui import ui, app
from backend.generate import generate_password
from backend.save import save


# диалог создаётся один раз на клиента и переиспользуется
# (закрытый диалог не удаляется, а лишь скрывается)
_cards: dict[int, dict] = {}

app.on_disconnect(lambda client: _cards.pop(client.id, None))


def _build_card(state):
    def generate():
        state["password"].set_value(generate_password(
            length=state["length"].value,
            lower=state["lower"].value,
            upper=state["upper"].value,
            digits=state["digits"].value,
            symbols=state["symbols"].value,
        ))

    def apply():
        state["record"]["Password"] = state["password"].value
        save()
        state["dialog"].close()
        state["on_apply"]()

    # Диалог создаётся в стабильном контейнере уровня страницы (client.content),
    # а не в слоте таблицы: у ui.dialog есть canary-элемент, создаваемый в текущем
    # контексте слота; при refresh() таблицы он удаляется, и canary-финалайзер
    # удаляет сам диалог (issue #3028). В client.content canary живёт вечно.
    client = ui.context.client
    with client.content:
        with ui.dialog() as dialog, ui.card().classes("gap-4 pm-dialog-card"):
            ui.label("Генератор паролей").classes("pm-dialog-title")

            password = ui.input("Пароль").classes("w-96 pm-mono")

            length = ui.slider(min=4, max=64, value=16).classes("w-96 pm-slider")
            ui.label().bind_text_from(length, "value", lambda v: f"Длина: {v}").classes('pm-dim-text')

            with ui.row():
                lower = ui.checkbox("a-z", value=True)
                upper = ui.checkbox("A-Z", value=True)
                digits = ui.checkbox("0-9", value=True)
                symbols = ui.checkbox("!@#$%", value=True)

            with ui.row():
                ui.button("Сгенерировать", on_click=generate).classes('pm-btn-accent')
                ui.button("Сохранить", on_click=apply).classes('pm-btn-success')
                ui.button("Отмена", on_click=dialog.close).props("flat")

    state.update(
        dialog=dialog,
        password=password,
        length=length,
        lower=lower,
        upper=upper,
        digits=digits,
        symbols=symbols,
    )


def open_generator(record, on_apply):
    """Открывает карточку генератора паролей для записи ``record``.

    ``on_apply`` вызывается после сохранения сгенерированного/введённого пароля.
    """
    client = ui.context.client
    state = _cards.get(client.id)
    if state is None:
        state = _cards[client.id] = {}
        _build_card(state)
    state["record"] = record
    state["on_apply"] = on_apply
    state["dialog"].open()

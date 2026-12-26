"""Пакет-заглушка: uv_build при сборке проекта ищет пакет по имени проекта
(sergeevpm -> src/sergeevpm/). Реальные пакеты лежат в src/gui и src/backend
и попадают в sys.path через editable-установку (sergeevpm.pth -> src/)."""
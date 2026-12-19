# Chess Tracker 1.0

Консольное приложение для получения краткой статистики с сайтов **Chess.com** и **Lichess**.

## Возможности:
- Получение статистики по рапиду(в будущем добавится блиц, пуля и т.д.)
- Поддержка двух платформ: Chess.com и Lichess
- Обработка ошибок сети и HTTP-статусов(404, 429, 5xx)
- Единый формат вывода для обеих платформ
- Использование `pytest` для тестирования функций

## Технологии:
- Python 3.11
- `pytest` - Тестирование
- `requests` – HTTP-запросы к API 

## Установка:
```bash
git clone https://github.com/kozhukhar2293/chess-tracker.git
cd chess-tracker
python -m venv venv_chess
venv_chess\Scripts\activate    # Windows
pip install -r requirements.txt
```
## Использование:
```bash
python main.py
```
### Пример работы:
```bash
Введите название платформы на которой зарегистрирован ваш аккаунт(Chess.com / Lichess): chess
Введите свой username на chess для получения статистики для аккаунта: chudak969
Рейтинг в рапид: 810
Побед: 206
Поражений: 162
Ничьих: 18
Количество игр: 386
```
### Тесты:
```bash
pytest
```
## Архитектура

- `chess_tracker.py` — только запросы к API и парсинг ответов. Не знает про CLI.
- `main.py` — только ввод/вывод. Не знает про структуру JSON.
- `parse_chesscom_stat` и `parse_lichess_stat` — чистые функции, покрыты тестами.
- Ошибки сети и HTTP-статусы обрабатываются в `chess_get_stat` до парсинга.
## Структура проекта:
```text
chess-tracker/
├── chess_tracker.py   # логика: запросы к API и парсеры
├── main.py            # точка входа (CLI)
├── conftest.py        # настройка pytest
├── tests/
│   └── test_parser.py # тесты парсеров
├── .gitignore
├── requirements.txt
└── README.md 
```
## Автор
https://github.com/kozhukhar2293


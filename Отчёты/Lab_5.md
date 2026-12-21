# Лабораторная работа № 5. Хуки и GitHub Actions

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Отклонять ошибочные изменения до слияния и собирать архив после успешных
проверок.

## Ход работы

1. Хук pre-commit проверяет содержимое индекса, включая синтаксис Python,
   Markdown и признаки секретов. Commit-msg проверяет формат сообщения.
   Post-commit пишет время и хеш в commit.log, pre-push запускает тесты.

2. В CI добавлены задачи checks и security. Они запускают тесты, markdownlint
   и pip-audit. Для main обе проверки обязательны. Значение APP_VERSION
   изменено с 1.0.0 на 1.0.1.

3. В отдельной ветке для проверки CI намеренно пропущено двоеточие в calc.py.
   Проверка завершилась ошибкой, и слияние было заблокировано. Pull Request №
   4 закрыт без включения дефекта в main.

4. Для рабочей версии GitHub Actions опубликовал архив сборки и создал тег.
   Публикация архива служит учебным этапом поставки.

## Основные команды

~~~bash
bash install-hooks.sh
git config --get core.hooksPath
python -m unittest -v
gh pr checks 4
git tag --list
~~~

## Проверка результата

~~~text
add(17, 25) = 42
add(-9, 9) = 0
add(-7, 2) = -5
add(0.1, 0.2) ≈ 0.3

Локальные тесты — 4 из 4.
Контрольный запрос № 4 — BLOCKED.
Архив — addition-1.0.1. Тег — v1.0.1.
~~~

## Вывод

Хуки дают обратную связь до отправки кода. Обязательные проверки GitHub
повторяют контроль независимо от локальных настроек разработчика.

## Материалы

- [Настройка CI](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/3)
- [Пример ошибки](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/4)
- [Сборка](https://github.com/kirasvetenko/sistema-kontrolya-versiy/actions/runs/50826492714)
- [Версия](https://github.com/kirasvetenko/sistema-kontrolya-versiy/tree/v1.0.1)

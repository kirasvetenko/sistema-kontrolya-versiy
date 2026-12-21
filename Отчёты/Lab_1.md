# Лабораторная работа № 1. Git и GitHub

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Создать проект и проверить доступ к удалённому репозиторию.

## Ход работы

1. В Git Bash создана ветка main. Для коммитов задано имя автора и адрес
   GitHub noreply. Настройки действуют только в этом проекте.

2. Первый коммит содержит README.md с описанием. Во втором добавлен .gitignore
   для журналов, файлов IDE и кэша Python. Состояние двух файлов зафиксировано
   в ветке lab1.

3. Репозиторий связан с origin по HTTPS. Для отдельной проверки SSH создан
   временный ключ Ed25519 с правом чтения проекта. После проверки ключ удалён.

## Основные команды

~~~bash
git init -b main
git add README.md
git commit -m "docs: introduce version control coursework"
git remote -v
git push -u origin main
git log --oneline lab1
~~~

## Проверка результата

~~~text
600df5c chore: exclude temporary and local files
8dfb7a1 docs: introduce version control coursework
SSH — You've successfully authenticated, but GitHub does not provide shell access.
~~~

## Вывод

Индекс позволяет выбрать файлы для следующего коммита. После отправки ветки в
GitHub оба изменения доступны в истории проекта.

## Материалы

- [Начальная версия](https://github.com/kirasvetenko/sistema-kontrolya-versiy/tree/lab1)

# Лабораторная работа № 3. Совместная разработка

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Разделить работу над функцией и её включение в основную ветку.

## Ход работы

1. Локально созданы исходный репозиторий и его копия. В рабочем клоне origin
   указывает на копию, upstream — на исходный проект.

2. В feature/calculator добавлена функция add(a, b). Второй коммит поясняет
   возвращаемое значение. Проверен случай с аргументами −3 и 8.

3. После локального слияния синхронизированы обе копии. На GitHub создан и
   объединён отдельный Pull Request № 1. Работа с форком смоделирована
   локально. Другой студент в ревью не участвовал.

## Основные команды

~~~bash
git remote -v
git switch -c feature/calculator
python -c "from calc import add; assert add(-3, 8) == 5"
git push origin feature/calculator
# Синхронизация после слияния
git switch main
git fetch upstream
git merge upstream/main
git push origin main
~~~

## Проверка результата

~~~text
52e16c8 docs: describe the return value of add
3924c58 feat: add two numbers
add(-3, 8) = 5
~~~

## Вывод

Отдельная ветка сохраняет рабочую версию main до слияния. Команда fetch
загружает изменения, а merge включает их в выбранную ветку.

## Материалы

- [Запрос на слияние](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/1)
- [Код](https://github.com/kirasvetenko/sistema-kontrolya-versiy/blob/main/calc.py)
- [Локальная история](https://github.com/kirasvetenko/sistema-kontrolya-versiy/blob/main/Отчёты/history.txt)

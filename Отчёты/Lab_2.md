# Лабораторная работа № 2. Ветки и конфликты

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Перенести изменение на обновлённую ветку main и разрешить конфликт.

## Ход работы

1. Первая и вторая строки features.txt добавлены отдельными коммитами. В
   feature/third записана третья строка. Разница двух последних изменений
   сохранена в diff.txt.

2. В main команда revert отменила добавление второй строки. Вместо неё
   записана исправленная версия. При переносе третьей строки Git не смог
   однозначно определить её окружение.

3. Вручную оставлены исправленная строка и следующая за ней третья строка.
   После продолжения rebase выполнено слияние fast-forward. Граф сохранён в
   history.txt, создана ветка release.

## Основные команды

~~~bash
git diff HEAD~2 HEAD > diff.txt
git switch main
git revert --no-edit HEAD
# После коммита исправления
git switch feature/third
git rebase main
# После разрешения конфликта
git add features.txt
git rebase --continue
git switch main
git merge --ff-only feature/third
~~~

## Проверка результата

~~~text
первая фича
исправленная фича
третья фича

64c56ee docs: record conflict, comparison and commit graph
56c7fe3 feat: add third feature
50e78d8 fix: replace the second feature
e2d9e4e Revert "feat: add second feature"
~~~

## Вывод

Команда revert оставила запись об отмене. После rebase ветка main стала
предком feature/third, поэтому слияние передвинуло указатель без нового
коммита.

## Материалы

- [Конфликт](https://github.com/kirasvetenko/sistema-kontrolya-versiy/blob/release/conflict.txt)
- [Сравнение](https://github.com/kirasvetenko/sistema-kontrolya-versiy/blob/release/diff.txt)
- [Граф](https://github.com/kirasvetenko/sistema-kontrolya-versiy/blob/release/history.txt)

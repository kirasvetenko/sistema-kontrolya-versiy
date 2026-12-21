# Лабораторная работа № 4. История коммитов

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Исправить сообщения и исключить учебный файл из истории ветки.

## Ход работы

1. В feature/clean_history создано пять коммитов с изменениями guide.md.
   Последний отменён командой reset --soft. Подготовленные изменения остались
   в индексе и вошли в новый коммит.

2. Учебный secret.txt добавлен только в локальный коммит. Фильтрация через
   filter-branch исключила файл и пустой коммит. В опубликованных ветках файла
   нет.

3. При интерактивном переносе пяти коммитов для позиций 2 и 4 выбрано reword.
   Ветка обновлена с проверкой ожидаемого состояния удалённой ссылки.
   Изменения приняты через Pull Request № 2.

## Основные команды

~~~bash
git reset --soft HEAD~1
git commit -m "docs: compare the two revisions"
git filter-branch --index-filter \
  "git rm --cached --ignore-unmatch secret.txt" --prune-empty HEAD ^main
git rebase -i HEAD~5
git log --all -- secret.txt
git push --force-with-lease origin feature/clean_history
~~~

## Проверка результата

~~~text
До редактирования, от нового к старому
01c63d2 chore: write line 5 of history guide
0812808 chore: write line 4 of history guide
8eb50b8 chore: write line 3 of history guide
13b2a84 chore: write line 2 of history guide
c4bbe0b chore: write line 1 of history guide

После редактирования
11fa50b docs: compare the two revisions
3d12edb docs: separate verification steps
7064185 chore: write line 3 of history guide
e6c50df docs: separate title from instructions
c4bbe0b chore: write line 1 of history guide

Записей для secret.txt в истории веток — 0.
~~~

## Вывод

Сообщение входит в содержимое коммита. После его изменения меняется
идентификатор коммита и всех его потомков. Флаг --force-with-lease защищает от
перезаписи неожиданного обновления удалённой ветки.

## Материалы

- [Изменения истории](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/2)

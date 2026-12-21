# Лабораторная работа № 9. Стратегии ветвления

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Сравнить Git Flow, GitLab Flow и Trunk-based на одном приложении.

## Ход работы

1. От develop созданы feature/line-count, feature/word-count и
   feature/file-cli. Каждая ветка объединена с develop отдельным слиянием
   --no-ff. Из этой версии выделена releases/v1.0.0. Имя release уже
   занимает ветка второй лабораторной.

2. Тест с пустым файлом, который содержит только BOM, выявил лишнее слово. В
   hotfix/utf8-bom декодер изменён на utf-8-sig. Исправление возвращено в
   develop.

3. Для GitLab Flow выделены staging и production. Для Trunk-based добавлен
   флаг SHOW_CHARS. Без него прежний JSON сохраняет два поля.

4. В STRATEGIES.md сопоставлены три типа проектов. Выбор обоснован на
   слайдах docs/defense.html.

## Воспроизведение

~~~bash
git log --oneline --graph develop
python textstat.py features.txt
SHOW_CHARS=1 python textstat.py features.txt
~~~

## Результат

В обычном режиме получено три строки и шесть слов. Флаг добавляет поле
characters. Для первого релиза полезна стабилизация в отдельной ветке. Для
следующих небольших правок выбраны короткие ветки.

## Проверка на GitHub

Выпуск вошёл в main через запрос № 6. В запросе № 7 принято исправление
BOM. Ветка develop также содержит исправление. Ветки staging и production
опубликованы для версии 270a8dc8. Проверки CI прошли.

- [Слияние выпуска](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/6)
- [Исправление BOM](https://github.com/kirasvetenko/sistema-kontrolya-versiy/pull/7)
- [Выбор стратегии](../STRATEGIES.md)

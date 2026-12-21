# Лабораторная работа № 6. Автоматизация сборки

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Собрать приложение один раз и проверить именно ту версию, которую получает
пользователь.

## Ход работы

1. В .github/workflows/ci.yml добавлена задача build. Она помещает модуль
   textstat.py в архив textstat.pyz с точкой входа main. Задача
   integration_test скачивает этот артефакт и запускает его отдельным
   процессом.

2. Задача coverage_report строит XML в формате Cobertura. Покрытие измерено
   для calc.py и textstat.py. Эксперимент с SHOW_CHARS имеет
   continue-on-error. Основная задача checks требует успешного завершения
   тестов и отчёта.

3. Проверки назначены на понедельник в 04:17 UTC. Рабочая публикация
   вынесена в ручной процесс Environments для main.

4. В demo/title-one и demo/title-two по-разному изменена одна строка
   title.txt. В lab/conflict-resolution конфликт воспроизведён и разрешён
   формулировкой «TextStat • Анализ строк и слов».

## Воспроизведение

~~~bash
python -m pip install -r requirements-dev.txt
python -m coverage run --source=calc,textstat -m unittest
python -m coverage xml
mkdir -p dist && cp textstat.py dist/
python -m zipapp dist -o textstat.pyz -m textstat:main
python integration.py textstat.pyz
~~~

## Результат

Девять модульных тестов и пять проверок приложения прошли. Исполнены все 23
измеряемые строки. Отчёт сохранён в docs/cobertura.xml. Покрытие ветвей
условий отдельно не измерялось.

## Проверка на GitHub

В запросе № 6 выполнены все шесть заданий CI.
После слияния № 7 GitHub пометил № 8 как конфликтующий. Ранее успешные
тесты не позволяли объединить несовместимые изменения. После переноса
решения из lab/conflict-resolution GitHub повторил проверки и принял № 8.
Планировщик настроен, но запуска по понедельникам пока не наблюдалось.

[Проверки после разрешения конфликта](https://github.com/kirasvetenko/sistema-kontrolya-versiy/actions/runs/50832437101)

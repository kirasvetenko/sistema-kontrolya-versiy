# Система контроля версий

Кира Свитенко, ПИН-б-о-24(2).

Учебный калькулятор и утилита TextStat демонстрируют
работу с ветками, проверку изменений и автоматическую сборку.

![CI](https://github.com/kirasvetenko/sistema-kontrolya-versiy/actions/workflows/ci.yml/badge.svg)

## Запуск

В Git Bash выполните `bash install-hooks.sh` для подключения хуков.
Для проверки калькулятора запустите `python -m unittest -v`.
Потребуется Python 3.

## Отчёты

1. [Git и GitHub](Отчёты/Lab_1.md)
2. [Ветки и конфликты](Отчёты/Lab_2.md)
3. [Совместная разработка](Отчёты/Lab_3.md)
4. [История коммитов](Отчёты/Lab_4.md)
5. [Хуки и GitHub Actions](Отчёты/Lab_5.md)
6. [Сборка и тестирование](Отчёты/Lab_6.md)
7. [Окружения](Отчёты/Lab_7.md)
8. [Подмодули и контейнер](Отчёты/Lab_8.md)
9. [Ветвление](Отчёты/Lab_9.md)
10. [Защита TextStat](Отчёты/Lab_10.md)

## TextStat

Итоговый проект читает UTF-8 из файла или стандартного ввода. Программа
возвращает JSON. Для запуска требуется Python 3.10 или новее.

~~~bash
python textstat.py features.txt
printf 'Кира Свитенко\nGit' | python textstat.py -
SHOW_CHARS=1 python textstat.py features.txt
python integration.py textstat.py
~~~

Второй пример возвращает `{"lines": 2, "words": 3}`. Ошибки чтения и
некорректный UTF-8 дают код выхода 2. Программа читает файл целиком.

## Сборка и поставка

В .github/workflows находятся сборка и проверки, публикация сайта и образа.
Для сборки образа выполните `docker build -t textstat .`, затем
`echo "Hello Git" | docker run --rm -i textstat`.

- [Стратегии ветвления](STRATEGIES.md)
- [Правила участия](CONTRIBUTING.md)
- [История версий](CHANGELOG.md)
- [Условия использования](LICENSE)
- [Материалы защиты](docs/defense.md)

## Ссылки для защиты

- [Рабочая страница](https://kirasvetenko.github.io/sistema-kontrolya-versiy/production/)
- [Тестовая страница](https://kirasvetenko.github.io/sistema-kontrolya-versiy/staging/)
- [Вопросы к защите](docs/questions.md)
- [Запуск контейнера](https://github.com/kirasvetenko/shared-assets/actions/runs/50833164471)

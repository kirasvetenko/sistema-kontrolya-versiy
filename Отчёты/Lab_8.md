# Лабораторная работа № 8. Подмодули и Git LFS

- **Дисциплина** — Система контроля версий
- **Выполнила** — Свитенко Кира
- **Группа** — ПИН-б-о-24(2)
- **Дата** — 16 декабря

## Цель

Отделить исходный код, большие файлы и готовый образ приложения.

## Ход работы

1. В libs/shared-library подключён модуль анализа текста. В
   libs/shared-assets размещён входной пример. В libs/external добавлен
   сторонний octocat/Hello-World. Команда submodule status выводит три
   зафиксированные ревизии.

2. Для MP3 и MP4 настроены правила LFS. Созданы секундный тон 440 Гц и
   тестовые цветовые полосы. В Git записаны указатели. В pre-push после
   модульных тестов вызывается git lfs pre-push.

3. В package.yml добавлены получение LFS, проверка сигнатур и git submodule
   update --remote. Обновление выполняется в рабочей копии CI и не меняет
   зафиксированные версии в main.

4. Dockerfile использует Python 3.12 и запускает процесс без прав root.
   Перед отправкой в GHCR контейнер получает два слова через stdin. Тег
   берётся из APP_VERSION.

## Воспроизведение

~~~bash
git submodule status
git lfs ls-files
git lfs fsck
docker build -t textstat .
echo "Hello Git" | docker run --rm -i textstat
~~~

## Результат

Локальная проверка git lfs fsck завершилась без ошибок. Два указателя
ссылаются на разные объекты. Контрольный образец содержит две строки и три
слова.

## Проверка на GitHub

Опубликованы shared-library и shared-assets. Задание assets получило
три подмодуля и проверило оба объекта LFS. При первой попытке GHCR
отклонил публикацию тега. Повторный запуск успешно отправил образ
`ghcr.io/kirasvetenko/textstat:1.0.2`.

В отдельном репозитории shared-assets выполнены docker pull и docker run.
Проверка результата на sample.txt подтвердила две строки и три слова.

- [Сборка](https://github.com/kirasvetenko/sistema-kontrolya-versiy/actions/runs/50832708162)
- [Проверка потребителя](https://github.com/kirasvetenko/shared-assets/actions/runs/50833164471)

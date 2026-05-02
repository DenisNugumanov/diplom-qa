# Дипломная работа профессии «Инженер по тестированию»

## Описание
Дипломный проект — автоматизация тестирования комплексного сервиса, взаимодействующего с СУБД и API платёжной системы.
Автоматизация тестирования комплексного сервиса покупки тура с поддержкой PostgreSQL и MySQL. Тесты написаны на Python с использованием Selenium, pytest и Allure.

- [Дипломное задание](https://github.com/tanvartdinov/qapy-diplom/tree/main).
## Требования
- **Docker** и **Docker Compose** (версия 20.10+)
- **Python** (версия 3.10+)
- **Google Chrome** (устанавливается автоматически через webdriver-manager)
- **Allure CLI** (для просмотра отчётов, опционально)
- **Git** (для клонирования репозитория)

## Тестовая документация
1. [План тестирования]([https://github.com/DenisNugumanov/diplom-qa/blob/main/Plan.md](https://github.com/DenisNugumanov/diplom-qa/blob/main/documents/Plan.md))
2. [Отчёт об итогах тестов]([https://github.com/DenisNugumanov/diplom-qa/blob/main/Report.md](https://github.com/DenisNugumanov/diplom-qa/blob/main/documents/Report.md))
3. [Отчёт по итогам тестов]([https://github.com/DenisNugumanov/diplom-qa/blob/main/Summary.md](https://github.com/DenisNugumanov/diplom-qa/blob/main/documents/Summary.md))

## Запуск приложения
### Подготовка окружения
1. Установить и запустить PyCharm (IDE)
2. Установить и запустить Docker Desktop
3. Скопировать **[репозиторий](https://github.com/DenisNugumanov/diplom-qa)** с GitHub


## Запуск тестового окружения
- Для базы данных **PostgreSQL** через терминал командой: 

```bash
docker-compose -f docker-compose.postgres.yml up -d
```
- Для базы данных **MySQL** через терминал командой:
```bash
docker-compose -f docker-compose.mysql.yml up -d
```

| Время запуска | PostgreSQL | MySQL |
|---------------|------------|-------|
| секунды       | 60         | 90    |

- Приложение должно быть доступно по адресу:

Для базы данных **PostgreSQL** http://localhost:8080/

Для базы данных ****MySQL**** http://localhost:8081/



## Запуск тестов
Все тесты (PostgreSQL)
```bash
pytest -v --db=postgres --app-port=8080 --db-port=5432 --alluredir=allure-results
```
Все тесты (MySQL)
```bash
pytest -v --db=mysql --app-port=8081 --db-port=3307 --alluredir=allure-results
```


## Просмотр отчёта Allure
Генерация отчёта из результатов тестов
```bash
allure generate allure-results -o allure-report --clean
```
Открытие отчёта в браузере
```bash
allure open allure-report
```
## Очистка папок генерации отчетов Allure при необходимости
Очистить папку `allure-results`
```bash
if (Test-Path allure-results) { Remove-Item -Recurse -Force allure-results }
```
Очистить папку `allure-report`
```bash
if (Test-Path allure-report) { Remove-Item -Recurse -Force allure-report }
```
## Остановка окружения
```bash
docker-compose -f docker-compose.mysql.yml down -v
```
## Примечания
- ChromeDriver устанавливается автоматически через `webdriver-manager`

- Тесты запускаются в headless-режиме Chrome

- MySQL запускается медленнее PostgreSQL (90 секунд против 60)

- Порт 9999 используется эмулятором платёжного шлюза

- Флаг `-v` в `docker-compose down` удаляет все данные БД

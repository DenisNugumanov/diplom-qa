import os
import time
import sys
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def pytest_addoption(parser):
    """Добавляем опции командной строки"""
    parser.addoption(
        "--db",
        action="store",
        default="postgres",
        help="Тип базы данных: postgres или mysql"
    )
    parser.addoption(
        "--app-port",
        action="store",
        default="8080",
        help="Порт приложения (8080 для PostgreSQL, 8081 для MySQL)"
    )
    parser.addoption(
        "--db-port",
        action="store",
        default="5432",
        help="Порт базы данных (5432 для PostgreSQL, 3307 для MySQL)"
    )


@pytest.fixture(scope="session")
def db_type(request):
    return request.config.getoption("--db")


@pytest.fixture(scope="session")
def app_url(request):
    port = request.config.getoption("--app-port")
    return os.getenv("APP_URL", f"http://localhost:{port}")


@pytest.fixture(scope="session")
def api_url():
    return os.getenv("API_URL", "http://localhost:9999")


@pytest.fixture(scope="session")
def db_config(request):
    db = request.config.getoption("--db")
    port = request.config.getoption("--db-port")

    config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", port)),
        "dbname": os.getenv("DB_NAME", "app"),
        "user": os.getenv("DB_USER", "app"),
        "password": os.getenv("DB_PASSWORD", "pass"),
    }
    return config


@pytest.fixture(scope="function")
def db_helper(db_config, db_type):
    """Фикстура для работы с БД"""
    if db_type == "mysql":
        from utils.db_helper_mysql import MySQLHelper
        helper = MySQLHelper(db_config)
    else:
        from utils.db_helper_postgres import PostgresHelper
        helper = PostgresHelper(db_config)

    yield helper
    helper.close()


@pytest.fixture(scope="function")
def driver():
    """Фикстура для WebDriver"""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(10)

    yield browser

    browser.quit()


@pytest.fixture(scope="session", autouse=True)
def wait_for_app(app_url, request):
    """Ожидание готовности приложения перед тестами"""
    print(f"\nОжидание запуска приложения {app_url}...")
    max_retries = 30
    for i in range(max_retries):
        try:
            response = requests.get(app_url, timeout=2)
            if response.status_code == 200:
                print(f"Приложение {app_url} готово после {i + 1} попыток")
                return
        except requests.RequestException:
            pass
        time.sleep(2)

    print(f"ПРЕДУПРЕЖДЕНИЕ: Приложение {app_url} не ответило за {max_retries * 2} секунд")
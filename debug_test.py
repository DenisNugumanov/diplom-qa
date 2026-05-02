"""Диагностический тест для проверки работы Selenium и структуры страницы"""
import logging
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

APP_URL = "http://localhost:8081"


def check_app_available():
    """Проверяем, что приложение доступно"""
    logger.info("=" * 60)
    logger.info("ПРОВЕРКА ДОСТУПНОСТИ ПРИЛОЖЕНИЯ")
    logger.info("=" * 60)

    for i in range(10):
        try:
            response = requests.get(APP_URL, timeout=3)
            logger.info(f"Попытка {i + 1}: Статус {response.status_code}")

            if response.status_code == 200:
                html = response.text
                checks = ["Купить", "Номер карты", "Месяц", "Год", "Владелец", "CVC"]
                for check in checks:
                    if check in html:
                        logger.info(f"  ✓ Найден текст '{check}'")
                    else:
                        logger.warning(f"  ✗ Текст '{check}' не найден")
                return True
        except Exception as e:
            logger.error(f"Попытка {i + 1}: Ошибка подключения - {e}")

    logger.error("ПРИЛОЖЕНИЕ НЕ ЗАПУЩЕНО!")
    return False


def test_app_structure():
    """Исследуем структуру страницы"""
    logger.info("=" * 60)
    logger.info("АНАЛИЗ СТРУКТУРЫ СТРАНИЦЫ")
    logger.info("=" * 60)

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        logger.info(f"Открываем страницу {APP_URL} ...")
        driver.get(APP_URL)

        logger.info(f"Текущий URL: {driver.current_url}")
        logger.info(f"Заголовок страницы: {driver.title}")

        driver.save_screenshot("page_screenshot.png")
        logger.info("Скриншот сохранён в page_screenshot.png")

        # Ищем кнопки с явным ожиданием
        logger.info("Поиск кнопок...")
        buttons = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "button"))
        )
        logger.info(f"Найдено кнопок: {len(buttons)}")

        for i, btn in enumerate(buttons):
            text = btn.text.strip()
            classes = btn.get_attribute('class')
            logger.info(f"Кнопка {i + 1}: text='{text}', class='{classes}'")

            if text == "Купить":
                logger.info(f"Кликаем по кнопке '{text}'...")
                btn.click()

                # Явное ожидание появления полей ввода
                inputs = WebDriverWait(driver, 10).until(
                    EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
                )
                logger.info(f"Найдено полей ввода: {len(inputs)}")
                for j, inp in enumerate(inputs):
                    placeholder = inp.get_attribute('placeholder') or 'нет'
                    logger.info(f"Input {j + 1}: placeholder='{placeholder}'")

                # Заполняем форму
                logger.info("Заполняем форму...")
                card_input = driver.find_element(By.CSS_SELECTOR, 'input[placeholder*="0000"]')
                month_input = driver.find_element(By.CSS_SELECTOR, 'input[placeholder*="08"]')
                year_input = driver.find_element(By.CSS_SELECTOR, 'input[placeholder*="22"]')
                cvc_input = driver.find_element(By.CSS_SELECTOR, 'input[placeholder*="999"]')

                card_input.send_keys("4444 4444 4444 4441")
                month_input.send_keys("12")
                year_input.send_keys("25")
                cvc_input.send_keys("123")

                # Поле "Владелец"
                owner_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
                for inp in owner_inputs:
                    if not inp.get_attribute('placeholder'):
                        inp.send_keys("Ivan Petrov")
                        break

                logger.info("Нажимаем кнопку 'Продолжить'...")
                continue_btn = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Продолжить')]/ancestor::button"))
                )
                continue_btn.click()

                # Ждём уведомление
                try:
                    notification = WebDriverWait(driver, 15).until(
                        EC.visibility_of_element_located((By.CSS_SELECTOR, ".notification_status_ok, .notification_status_error"))
                    )
                    logger.info(f"Уведомление: '{notification.text}'")
                except:
                    logger.warning("Уведомление не найдено")
                    driver.save_screenshot("after_submit.png")

    except Exception as e:
        logger.error(f"Ошибка: {e}")

    finally:
        driver.quit()


if __name__ == "__main__":
    if check_app_available():
        test_app_structure()
    else:
        logger.error("ЗАПУСТИТЕ ПРИЛОЖЕНИЕ КОМАНДОЙ:")
        logger.error("docker-compose -f docker-compose.mysql.yml up -d")
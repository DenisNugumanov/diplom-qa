"""Диагностический тест для проверки работы Selenium и структуры страницы"""
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

APP_URL = "http://localhost:8081"  # Изменено на 8081


def check_app_available():
    """Проверяем, что приложение доступно"""
    print("=" * 60)
    print("ПРОВЕРКА ДОСТУПНОСТИ ПРИЛОЖЕНИЯ")
    print("=" * 60)

    for i in range(10):
        try:
            response = requests.get(APP_URL, timeout=3)
            print(f"Попытка {i + 1}: Статус {response.status_code}, размер ответа: {len(response.text)} символов")

            if response.status_code == 200:
                html = response.text
                checks = ["Купить", "Номер карты", "Месяц", "Год", "Владелец", "CVC"]
                for check in checks:
                    if check in html:
                        print(f"  ✓ Найден текст '{check}'")
                    else:
                        print(f"  ✗ Текст '{check}' не найден")
                return True
        except Exception as e:
            print(f"Попытка {i + 1}: Ошибка подключения - {e}")
        time.sleep(2)

    print("\n✗ ПРИЛОЖЕНИЕ НЕ ЗАПУЩЕНО!")
    return False


def test_app_structure():
    """Исследуем структуру страницы"""
    print("\n" + "=" * 60)
    print("АНАЛИЗ СТРУКТУРЫ СТРАНИЦЫ")
    print("=" * 60)

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        print(f"\n1. Открываем страницу {APP_URL} ...")
        driver.get(APP_URL)
        time.sleep(5)

        print(f"\n2. Текущий URL: {driver.current_url}")
        print(f"3. Заголовок страницы: {driver.title}")

        driver.save_screenshot("page_screenshot.png")
        print("4. Скриншот сохранён в page_screenshot.png")

        # Ищем все кнопки
        print("\n5. Поиск кнопок...")
        buttons = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "button"))
        )
        print(f"   Найдено кнопок: {len(buttons)}")
        for i, btn in enumerate(buttons):
            text = btn.text.strip()
            classes = btn.get_attribute('class')
            print(f"   Кнопка {i + 1}: text='{text}', class='{classes}'")

            # Кликаем на кнопку "Купить" (не "Купить в кредит")
            if text == "Купить":
                print(f"\n6. Кликаем по кнопке '{text}'...")
                btn.click()
                time.sleep(3)

                print("\n7. Ищем поля ввода после клика...")
                inputs = WebDriverWait(driver, 10).until(
                    EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
                )
                print(f"   Найдено полей ввода: {len(inputs)}")
                for j, inp in enumerate(inputs):
                    placeholder = inp.get_attribute('placeholder') or 'нет'
                    input_type = inp.get_attribute('type') or 'text'
                    input_class = inp.get_attribute('class') or ''
                    print(f"   Input {j + 1}: placeholder='{placeholder}', type='{input_type}', class='{input_class}'")

                # Ищем label-элементы
                print("\n8. Ищем метки полей (labels)...")
                labels = driver.find_elements(By.TAG_NAME, "label")
                for j, label in enumerate(labels):
                    text = label.text.strip()
                    if text:
                        print(f"   Label {j + 1}: '{text}'")

                # Пробуем заполнить форму
                print("\n9. Пробуем заполнить форму...")
                try:
                    # Ищем поля по CSS-селекторам
                    card_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[placeholder*="0000"]')
                    month_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[placeholder*="08"]')
                    year_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[placeholder*="22"]')
                    cvc_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[placeholder*="999"]')

                    print(f"   Поле номера карты: найдено {len(card_inputs)}")
                    print(f"   Поле месяца: найдено {len(month_inputs)}")
                    print(f"   Поле года: найдено {len(year_inputs)}")
                    print(f"   Поле CVC: найдено {len(cvc_inputs)}")

                    if card_inputs:
                        card_inputs[0].send_keys("4444 4444 4444 4441")
                        print("   ✓ Номер карты заполнен")
                    if month_inputs:
                        month_inputs[0].send_keys("12")
                        print("   ✓ Месяц заполнен")
                    if year_inputs:
                        year_inputs[0].send_keys("25")
                        print("   ✓ Год заполнен")
                    if cvc_inputs:
                        cvc_inputs[0].send_keys("123")
                        print("   ✓ CVC заполнен")

                    # Ищем поле "Владелец"
                    owner_inputs = driver.find_elements(By.XPATH, "//span[contains(text(), 'Владелец')]/following-sibling::span//input")
                    if not owner_inputs:
                        owner_inputs = driver.find_elements(By.XPATH, "//input[@type='text']")
                        # Фильтруем - исключаем поля с placeholder
                        owner_inputs = [inp for inp in owner_inputs if not inp.get_attribute('placeholder')]

                    if owner_inputs:
                        owner_inputs[0].send_keys("Ivan Petrov")
                        print(f"   ✓ Владелец заполнен (найдено полей: {len(owner_inputs)})")
                    else:
                        print("   ✗ Поле 'Владелец' не найдено!")
                        # Пробуем найти все text-input поля
                        all_text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
                        print(f"   Всего текстовых полей: {len(all_text_inputs)}")
                        for inp in all_text_inputs:
                            print(f"      placeholder='{inp.get_attribute('placeholder')}', class='{inp.get_attribute('class')}'")

                    # Ищем кнопку "Продолжить"
                    print("\n10. Поиск кнопки 'Продолжить'...")
                    continue_buttons = driver.find_elements(By.XPATH, "//span[contains(text(), 'Продолжить')]/ancestor::button")
                    if not continue_buttons:
                        continue_buttons = driver.find_elements(By.XPATH, "//button[contains(., 'Продолжить')]")

                    if continue_buttons:
                        print(f"   Найдено кнопок: {len(continue_buttons)}")
                        continue_buttons[0].click()
                        print("   ✓ Кнопка нажата")

                        time.sleep(5)

                        # Ищем уведомление
                        print("\n11. Поиск уведомления...")
                        success_notifications = driver.find_elements(By.CSS_SELECTOR, ".notification_status_ok")
                        error_notifications = driver.find_elements(By.CSS_SELECTOR, ".notification_status_error")

                        if success_notifications:
                            print(f"   ✓ УСПЕХ: '{success_notifications[0].text}'")
                        elif error_notifications:
                            print(f"   ✓ ОШИБКА: '{error_notifications[0].text}'")
                        else:
                            print("   ✗ Уведомление не найдено")
                            # Ищем любые видимые элементы с классом notification
                            all_notifications = driver.find_elements(By.CSS_SELECTOR, "[class*='notification']")
                            print(f"   Найдено элементов с 'notification': {len(all_notifications)}")
                            for notif in all_notifications:
                                print(f"      text='{notif.text}', class='{notif.get_attribute('class')}'")

                            driver.save_screenshot("after_submit.png")
                            print("   Скриншот сохранён в after_submit.png")
                    else:
                        print("   ✗ Кнопка 'Продолжить' не найдена!")

                except Exception as e:
                    print(f"   Ошибка при заполнении формы: {e}")
                    driver.save_screenshot("form_error.png")
                    import traceback
                    traceback.print_exc()

    except Exception as e:
        print(f"   Ошибка: {e}")
        print(f"   HTML страницы (первые 2000 символов): {driver.page_source[:2000]}")

    finally:
        driver.quit()


if __name__ == "__main__":
    if check_app_available():
        test_app_structure()
    else:
        print("\nЗАПУСТИТЕ ПРИЛОЖЕНИЕ КОМАНДОЙ:")
        print("docker-compose -f docker-compose.mysql.yml up -d")
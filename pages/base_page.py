import allure
import logging
from selenium.common import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class BasePage:
    """Базовый класс для всех страниц"""

    def __init__(self, driver, url=None):
        self.driver = driver
        self.url = url

    def open(self):
        """Открыть страницу и дождаться загрузки"""
        if self.url:
            with allure.step(f"Открыть страницу {self.url}"):
                self.driver.get(self.url)
                logger.info(f"Страница {self.url} загружена")
        return self

    def find_element(self, locator, timeout=10):
        """Найти элемент с явным ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=10):
        """Найти все элементы с явным ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def click(self, locator, timeout=15):
        """Кликнуть по кликабельному элементу"""
        with allure.step(f"Клик по элементу {locator}"):
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()

    def send_keys(self, locator, text, timeout=10):
        """Ввести текст в поле"""
        with allure.step(f"Ввод текста '{text}' в элемент {locator}"):
            element = self.find_element(locator, timeout)
            element.clear()
            element.send_keys(text)

    def get_text(self, locator, timeout=10):
        """Получить текст элемента"""
        element = self.find_element(locator, timeout)
        return element.text

    def is_element_present(self, locator, timeout=5):
        """Проверить наличие элемента на странице"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_notification(self, timeout=15):
        """Ожидание уведомления об успехе или ошибке"""
        success_locator = ("css selector", ".notification_status_ok")
        error_locator = ("css selector", ".notification_status_error")

        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: len(d.find_elements(*success_locator)) > 0 or
                         len(d.find_elements(*error_locator)) > 0
            )
            success_elements = self.driver.find_elements(*success_locator)
            if success_elements:
                return success_elements[0]
            error_elements = self.driver.find_elements(*error_locator)
            if error_elements:
                return error_elements[0]
            return None
        except TimeoutException:
            logger.warning("Уведомление не появилось за отведённое время")
            return None
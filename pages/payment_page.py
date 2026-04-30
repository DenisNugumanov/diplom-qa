import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class PaymentPage(BasePage):
    """Страница оплаты тура"""

    # Локаторы кнопок (точные XPath из браузера)
    BUY_BUTTON = (By.XPATH, "//*[@id='root']/div/button[1]")
    CREDIT_BUTTON = (By.XPATH, "//*[@id='root']/div/button[2]")
    CONTINUE_BUTTON = (By.XPATH, "//*[@id='root']/div/form/fieldset/div[4]/button")

    # Локаторы полей ввода
    CARD_NUMBER_FIELD = (By.CSS_SELECTOR, "input[placeholder='0000 0000 0000 0000']")
    MONTH_FIELD = (By.CSS_SELECTOR, "input[placeholder='08']")
    YEAR_FIELD = (By.CSS_SELECTOR, "input[placeholder='22']")
    OWNER_FIELD = (By.XPATH, "//span[text()='Владелец']/following-sibling::span//input")
    CVC_FIELD = (By.CSS_SELECTOR, "input[placeholder='999']")

    # Локаторы уведомлений
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, ".notification_status_ok")
    ERROR_NOTIFICATION = (By.CSS_SELECTOR, ".notification_status_error")

    # Локаторы ошибок валидации (span с классом input__sub)
    CARD_NUMBER_ERROR = (By.XPATH, "//input[@placeholder='0000 0000 0000 0000']/ancestor::span[@class='input__box']/following-sibling::span[@class='input__sub']")
    MONTH_ERROR = (By.XPATH, "//input[@placeholder='08']/ancestor::span[@class='input__box']/following-sibling::span[@class='input__sub']")
    YEAR_ERROR = (By.XPATH, "//input[@placeholder='22']/ancestor::span[@class='input__box']/following-sibling::span[@class='input__sub']")
    OWNER_ERROR = (By.XPATH, "//span[text()='Владелец']/following-sibling::span//input/ancestor::span[@class='input__box']/following-sibling::span[@class='input__sub']")
    CVC_ERROR = (By.XPATH, "//input[@placeholder='999']/ancestor::span[@class='input__box']/following-sibling::span[@class='input__sub']")

    def __init__(self, driver, url):
        super().__init__(driver, url)

    @allure.step("Нажать кнопку 'Купить'")
    def click_buy_button(self):
        self.click(self.BUY_BUTTON, timeout=10)
        return self

    @allure.step("Нажать кнопку 'Купить в кредит'")
    def click_credit_button(self):
        self.click(self.CREDIT_BUTTON, timeout=10)
        return self

    @allure.step("Заполнить поле 'Номер карты' значением: {card_number}")
    def fill_card_number(self, card_number):
        self.send_keys(self.CARD_NUMBER_FIELD, card_number)
        return self

    @allure.step("Заполнить поле 'Месяц' значением: {month}")
    def fill_month(self, month):
        self.send_keys(self.MONTH_FIELD, month)
        return self

    @allure.step("Заполнить поле 'Год' значением: {year}")
    def fill_year(self, year):
        self.send_keys(self.YEAR_FIELD, year)
        return self

    @allure.step("Заполнить поле 'Владелец' значением: {owner}")
    def fill_owner(self, owner):
        self.send_keys(self.OWNER_FIELD, owner)
        return self

    @allure.step("Заполнить поле 'CVC/CVV' значением: {cvc}")
    def fill_cvc(self, cvc):
        self.send_keys(self.CVC_FIELD, cvc)
        return self

    @allure.step("Нажать кнопку 'Продолжить'")
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON, timeout=10)
        return self

    @allure.step("Заполнить все поля формы")
    def fill_form(self, card_number, month, year, owner, cvc):
        self.fill_card_number(card_number)
        self.fill_month(month)
        self.fill_year(year)
        self.fill_owner(owner)
        self.fill_cvc(cvc)
        return self

    @allure.step("Получить уведомление об успехе")
    def get_success_notification(self, timeout=25):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.SUCCESS_NOTIFICATION)
            )
            return element
        except:
            return None

    @allure.step("Получить уведомление об ошибке")
    def get_error_notification(self, timeout=25):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.ERROR_NOTIFICATION)
            )
            return element
        except:
            return None

    @allure.step("Получить текст ошибки поля 'Номер карты'")
    def get_card_number_error(self):
        try:
            error_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.CARD_NUMBER_ERROR)
            )
            return error_element.text.strip()
        except:
            return ""

    @allure.step("Получить текст ошибки поля 'Месяц'")
    def get_month_error(self):
        try:
            error_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.MONTH_ERROR)
            )
            return error_element.text.strip()
        except:
            return ""

    @allure.step("Получить текст ошибки поля 'Год'")
    def get_year_error(self):
        try:
            error_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.YEAR_ERROR)
            )
            return error_element.text.strip()
        except:
            return ""

    @allure.step("Получить текст ошибки поля 'Владелец'")
    def get_owner_error(self):
        try:
            error_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.OWNER_ERROR)
            )
            return error_element.text.strip()
        except:
            return ""

    @allure.step("Получить текст ошибки поля 'CVC/CVV'")
    def get_cvc_error(self):
        try:
            error_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.CVC_ERROR)
            )
            return error_element.text.strip()
        except:
            return ""
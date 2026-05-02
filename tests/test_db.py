import logging
import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.payment_page import PaymentPage
from data.test_data import TestData

logger = logging.getLogger(__name__)


@allure.feature("Тесты базы данных")
@allure.story("Проверка записей в БД после операций")
class TestDatabaseChecks:

    @pytest.fixture(autouse=True)
    def setup(self, driver, app_url, db_helper):
        self.page = PaymentPage(driver, app_url)
        self.db = db_helper

    @allure.title("Проверка записи в БД после успешной оплаты (APPROVED)")
    @pytest.mark.db
    @pytest.mark.smoke
    def test_payment_approved_db(self):
        self.page.open()
        self.page.click_buy_button()
        self.page.fill_form(
            card_number=TestData.APPROVED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        self.page.click_continue()

        notification = self.page.get_success_notification(timeout=20)
        assert notification is not None, "Уведомление об успехе не появилось"
        logger.info("Уведомление об успехе получено")

        # Явное ожидание появления записи в БД (до 30 секунд)
        assert self.db.check_payment_exists(status="APPROVED", within_seconds=30), (
            "Запись в payment_entity не найдена"
        )
        assert self.db.check_order_exists(within_seconds=30), (
            "Запись в order_entity не найдена"
        )
        logger.info("Записи в БД успешно проверены")

    @allure.title("Проверка записи в БД после отклонения оплаты (DECLINED)")
    @pytest.mark.db
    def test_payment_declined_db(self):
        self.page.open()
        self.page.click_buy_button()
        self.page.fill_form(
            card_number=TestData.DECLINED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        self.page.click_continue()

        notification = self.page.get_error_notification(timeout=20)
        assert notification is not None, "Уведомление об ошибке не появилось"
        logger.info("Уведомление об ошибке получено")

        assert self.db.check_payment_exists(status="DECLINED", within_seconds=30), (
            "Запись в payment_entity не найдена"
        )
        assert self.db.check_order_exists(within_seconds=30), (
            "Запись в order_entity не найдена"
        )
        logger.info("Записи в БД успешно проверены")

    @allure.title("Проверка записи в БД после успешной заявки на кредит (APPROVED)")
    @pytest.mark.db
    def test_credit_approved_db(self):
        self.page.open()
        self.page.click_credit_button()
        self.page.fill_form(
            card_number=TestData.APPROVED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        self.page.click_continue()

        notification = self.page.get_success_notification(timeout=20)
        assert notification is not None, "Уведомление об успехе не появилось"
        logger.info("Уведомление об успехе получено")

        assert self.db.check_credit_request_exists(status="APPROVED", within_seconds=30), (
            "Запись в credit_request_entity не найдена"
        )
        assert self.db.check_order_exists(within_seconds=30), (
            "Запись в order_entity не найдена"
        )
        logger.info("Записи в БД успешно проверены")

    @allure.title("Проверка записи в БД после отклонения заявки на кредит (DECLINED)")
    @pytest.mark.db
    def test_credit_declined_db(self):
        self.page.open()
        self.page.click_credit_button()
        self.page.fill_form(
            card_number=TestData.DECLINED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        self.page.click_continue()

        notification = self.page.get_error_notification(timeout=20)
        assert notification is not None, "Уведомление об ошибке не появилось"
        logger.info("Уведомление об ошибке получено")

        assert self.db.check_credit_request_exists(status="DECLINED", within_seconds=30), (
            "Запись в credit_request_entity не найдена"
        )
        assert self.db.check_order_exists(within_seconds=30), (
            "Запись в order_entity не найдена"
        )
        logger.info("Записи в БД успешно проверены")

    @allure.title("Проверка отсутствия записей в БД при ошибке валидации")
    @pytest.mark.db
    @pytest.mark.negative
    def test_no_db_record_on_validation_error(self):
        self.page.open()
        self.page.click_buy_button()
        self.page.fill_form(
            card_number=TestData.APPROVED_CARD,
            month=TestData.EMPTY_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        self.page.click_continue()

        # Явное ожидание сообщения об ошибке валидации
        error_text = self.page.get_month_error()
        assert error_text != "", "Сообщение об ошибке валидации не появилось"
        logger.info(f"Получена ошибка валидации: '{error_text}'")

        # Проверяем отсутствие записей (даём небольшой интервал на возможную запись)
        assert not self.db.check_payment_exists(within_seconds=30), (
            "Найдена запись в payment_entity (не должно быть при ошибке валидации)"
        )
        assert not self.db.check_credit_request_exists(within_seconds=30), (
            "Найдена запись в credit_request_entity (не должно быть при ошибке валидации)"
        )
        logger.info("Записи в БД отсутствуют — корректно")
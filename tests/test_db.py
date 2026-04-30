import time
import allure
import pytest
from pages.payment_page import PaymentPage
from test_data import TestData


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

        notification = self.page.get_success_notification()
        assert notification is not None, "Уведомление об успехе не появилось"

        time.sleep(2)

        assert self.db.check_payment_exists(status="APPROVED"), "Запись в payment_entity не найдена"
        assert self.db.check_order_exists(), "Запись в order_entity не найдена"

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

        notification = self.page.get_error_notification()
        assert notification is not None, "Уведомление об ошибке не появилось"

        time.sleep(2)

        assert self.db.check_payment_exists(status="DECLINED"), "Запись в payment_entity не найдена"
        assert self.db.check_order_exists(), "Запись в order_entity не найдена"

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

        notification = self.page.get_success_notification()
        assert notification is not None, "Уведомление об успехе не появилось"

        time.sleep(2)

        assert self.db.check_credit_request_exists(status="APPROVED"), "Запись в credit_request_entity не найдена"
        assert self.db.check_order_exists(), "Запись в order_entity не найдена"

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

        notification = self.page.get_error_notification()
        assert notification is not None, "Уведомление об ошибке не появилось"

        time.sleep(2)

        assert self.db.check_credit_request_exists(status="DECLINED"), "Запись в credit_request_entity не найдена"
        assert self.db.check_order_exists(), "Запись в order_entity не найдена"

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

        assert "Неверный формат" in self.page.get_month_error()

        time.sleep(2)

        assert not self.db.check_payment_exists(within_seconds=30), "Найдена запись в payment_entity (не должно быть)"
        assert not self.db.check_credit_request_exists(within_seconds=30), "Найдена запись в credit_request_entity (не должно быть)"
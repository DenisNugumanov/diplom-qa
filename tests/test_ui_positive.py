import allure
import pytest
from pages.payment_page import PaymentPage
from data.test_data import TestData


@allure.feature("Позитивные UI тесты")
@allure.story("Покупка тура")
class TestPositiveScenarios:

    @allure.title("Успешная оплата дебетовой картой (APPROVED)")
    @pytest.mark.ui
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_payment_approved(self, driver, app_url):
        page = PaymentPage(driver, app_url)
        page.open()
        page.click_buy_button()
        page.fill_form(
            card_number=TestData.APPROVED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        page.click_continue()

        notification = page.get_success_notification(timeout=20)
        assert notification is not None, "Уведомление об успехе не появилось"
        print(f"Текст уведомления: '{notification.text}'")

    @allure.title("Успешная оплата в кредит (APPROVED)")
    @pytest.mark.ui
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_credit_approved(self, driver, app_url):
        page = PaymentPage(driver, app_url)
        page.open()
        page.click_credit_button()
        page.fill_form(
            card_number=TestData.APPROVED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        page.click_continue()

        notification = page.get_success_notification(timeout=20)
        assert notification is not None, "Уведомление об успехе не появилось"
        print(f"Текст уведомления: '{notification.text}'")

    @allure.title("Отклонение оплаты дебетовой картой (DECLINED)")
    @pytest.mark.ui
    @pytest.mark.positive
    def test_payment_declined(self, driver, app_url):
        page = PaymentPage(driver, app_url)
        page.open()
        page.click_buy_button()
        page.fill_form(
            card_number=TestData.DECLINED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        page.click_continue()

        notification = page.get_error_notification(timeout=20)
        assert notification is not None, "Уведомление об ошибке не появилось"
        print(f"Текст уведомления: '{notification.text}'")

    @allure.title("Отклонение оплаты в кредит (DECLINED)")
    @pytest.mark.ui
    @pytest.mark.positive
    def test_credit_declined(self, driver, app_url):
        page = PaymentPage(driver, app_url)
        page.open()
        page.click_credit_button()
        page.fill_form(
            card_number=TestData.DECLINED_CARD,
            month=TestData.VALID_MONTH,
            year=TestData.VALID_YEAR,
            owner=TestData.VALID_OWNER,
            cvc=TestData.VALID_CVC
        )
        page.click_continue()

        notification = page.get_error_notification(timeout=20)
        assert notification is not None, "Уведомление об ошибке не появилось"
        print(f"Текст уведомления: '{notification.text}'")
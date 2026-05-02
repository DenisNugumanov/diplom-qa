import allure
import pytest
from pages.payment_page import PaymentPage
from data.test_data import TestData


@allure.feature("Негативные UI тесты")
@allure.story("Валидация полей формы")
class TestNegativeScenarios:

    @pytest.fixture(autouse=True)
    def setup(self, driver, app_url):
        self.page = PaymentPage(driver, app_url)
        self.page.open()
        self.page.click_buy_button()

    # ========== Поле "Номер карты" ==========

    @allure.title("Поле 'Номер карты': пустое значение")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_empty_card_number(self):
        self.page.fill_form(TestData.EMPTY_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_card_number_error()
        print(f"Ошибка поля 'Номер карты': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Номер карты': короткий номер")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_short_card_number(self):
        self.page.fill_form(TestData.SHORT_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_card_number_error()
        print(f"Ошибка поля 'Номер карты': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Номер карты': нулевой номер")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_zero_card_number(self):
        self.page.fill_form(TestData.ZERO_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_card_number_error()
        print(f"Ошибка поля 'Номер карты': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    # ========== Поле "Месяц" ==========

    @allure.title("Поле 'Месяц': пустое значение")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_empty_month(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.EMPTY_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_month_error()
        print(f"Ошибка поля 'Месяц': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Месяц': значение 00")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_month_00(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.INVALID_MONTH_00,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_month_error()
        print(f"Ошибка поля 'Месяц': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Месяц': значение 13")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_month_13(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.INVALID_MONTH_13,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_month_error()
        print(f"Ошибка поля 'Месяц': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Месяц': одна цифра")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_month_single_digit(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.INVALID_MONTH_SINGLE,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_month_error()
        print(f"Ошибка поля 'Месяц': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    # ========== Поле "Год" ==========

    @allure.title("Поле 'Год': пустое значение")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_empty_year(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.EMPTY_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_year_error()
        print(f"Ошибка поля 'Год': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Год': истекший срок")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_past_year(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.PAST_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_year_error()
        print(f"Ошибка поля 'Год': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Год': слишком далекое будущее")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_far_future_year(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.FAR_FUTURE_YEAR, TestData.VALID_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_year_error()
        print(f"Ошибка поля 'Год': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    # ========== Поле "Владелец" ==========

    @allure.title("Поле 'Владелец': пустое значение")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_empty_owner(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.EMPTY_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_owner_error()
        print(f"Ошибка поля 'Владелец': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Владелец': кириллица")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_cyrillic_owner(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.CYRILLIC_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_owner_error()
        print(f"Ошибка поля 'Владелец': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Владелец': цифры в имени")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_numeric_owner(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.NUMERIC_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_owner_error()
        print(f"Ошибка поля 'Владелец': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Владелец': спецсимволы")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_special_char_owner(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.SPECIAL_CHAR_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_owner_error()
        print(f"Ошибка поля 'Владелец': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'Владелец': одно слово")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_single_word_owner(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.SINGLE_WORD_OWNER, TestData.VALID_CVC)
        self.page.click_continue()
        error = self.page.get_owner_error()
        print(f"Ошибка поля 'Владелец': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    # ========== Поле "CVC/CVV" ==========

    @allure.title("Поле 'CVC/CVV': пустое значение")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_empty_cvc(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.EMPTY_CVC)
        self.page.click_continue()
        error = self.page.get_cvc_error()
        print(f"Ошибка поля 'CVC/CVV': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'CVC/CVV': две цифры")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_two_digit_cvc(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.TWO_DIGIT_CVC)
        self.page.click_continue()
        error = self.page.get_cvc_error()
        print(f"Ошибка поля 'CVC/CVV': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'CVC/CVV': одна цифра")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_single_digit_cvc(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.SINGLE_DIGIT_CVC)
        self.page.click_continue()
        error = self.page.get_cvc_error()
        print(f"Ошибка поля 'CVC/CVV': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"

    @allure.title("Поле 'CVC/CVV': три нуля")
    @pytest.mark.ui
    @pytest.mark.negative
    def test_zero_cvc(self):
        self.page.fill_form(TestData.APPROVED_CARD, TestData.VALID_MONTH,
                            TestData.VALID_YEAR, TestData.VALID_OWNER, TestData.ZERO_CVC)
        self.page.click_continue()
        error = self.page.get_cvc_error()
        print(f"Ошибка поля 'CVC/CVV': '{error}'")
        assert error != "", "Сообщение об ошибке не появилось"
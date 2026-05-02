import allure
import pytest
import requests
from data.test_data import TestData


@allure.feature("API тесты")
@allure.story("Тестирование API платежного шлюза")
class TestAPIScenarios:

    @allure.title("POST /payment — успешная оплата (APPROVED)")
    @pytest.mark.api
    @pytest.mark.smoke
    def test_payment_approved_api(self, api_url):
        payload = {"number": TestData.APPROVED_CARD}
        response = requests.post(f"{api_url}/payment", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "APPROVED"
        assert "id" in data

    @allure.title("POST /payment — отклонение оплаты (DECLINED)")
    @pytest.mark.api
    def test_payment_declined_api(self, api_url):
        payload = {"number": TestData.DECLINED_CARD}
        response = requests.post(f"{api_url}/payment", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "DECLINED"
        assert "id" in data

    @allure.title("POST /payment — несуществующая карта")
    @pytest.mark.api
    @pytest.mark.negative
    def test_payment_invalid_card_api(self, api_url):
        payload = {"number": TestData.INVALID_CARD}
        response = requests.post(f"{api_url}/payment", json=payload)

        assert response.status_code == 400

    @allure.title("POST /credit — успешная заявка на кредит (APPROVED)")
    @pytest.mark.api
    def test_credit_approved_api(self, api_url):
        payload = {"number": TestData.APPROVED_CARD}
        response = requests.post(f"{api_url}/credit", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "APPROVED"
        assert "id" in data

    @allure.title("POST /credit — отклонение заявки (DECLINED)")
    @pytest.mark.api
    def test_credit_declined_api(self, api_url):
        payload = {"number": TestData.DECLINED_CARD}
        response = requests.post(f"{api_url}/credit", json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "DECLINED"
        assert "id" in data

    @allure.title("POST /payment — пустое тело запроса")
    @pytest.mark.api
    @pytest.mark.negative
    def test_payment_empty_body_api(self, api_url):
        response = requests.post(f"{api_url}/payment", json={})

        # Ожидаем, что сервер вернёт ошибку
        assert response.status_code in [400, 500]

    @allure.title("POST /payment — пустой номер карты")
    @pytest.mark.api
    @pytest.mark.negative
    def test_payment_empty_number_api(self, api_url):
        payload = {"number": ""}
        response = requests.post(f"{api_url}/payment", json=payload)

        assert response.status_code == 400
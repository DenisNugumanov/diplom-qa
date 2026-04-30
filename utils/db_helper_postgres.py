import allure
import psycopg2
import psycopg2.extras
from datetime import datetime, timedelta


class PostgresHelper:
    """Хелпер для работы с PostgreSQL"""

    def __init__(self, config):
        # Добавляем параметры кодировки
        self.conn = psycopg2.connect(
            host=config["host"],
            port=config["port"],
            dbname=config["dbname"],
            user=config["user"],
            password=config["password"],
            options="-c client_encoding=UTF8"  # Принудительная UTF-8 кодировка
        )
        # Регистрируем адаптеры для корректной работы с Unicode
        psycopg2.extras.register_default_json(loads=lambda x: x)
        self.cursor = self.conn.cursor()

    @allure.step("PostgreSQL: Проверить наличие записи о платеже")
    def check_payment_exists(self, status=None, within_seconds=60):
        query = """
            SELECT id, status, created 
            FROM payment_entity 
            WHERE created > %s
            ORDER BY created DESC
            LIMIT 1
        """
        since = datetime.now() - timedelta(seconds=within_seconds)
        self.cursor.execute(query, (since,))
        result = self.cursor.fetchone()

        if result:
            payment_id, payment_status, created = result
            # Декодируем с обработкой ошибок
            try:
                payment_id_str = str(payment_id)
                payment_status_str = str(payment_status) if payment_status else ""
                created_str = str(created)
            except:
                payment_id_str = repr(payment_id)
                payment_status_str = repr(payment_status)
                created_str = repr(created)

            allure.attach(
                f"ID: {payment_id_str}, Status: {payment_status_str}, Created: {created_str}",
                "PostgreSQL: Запись в payment_entity",
                allure.attachment_type.TEXT
            )

            if status:
                # Сравниваем статусы как строки
                assert str(payment_status) == str(status), (
                    f"Ожидался статус {status}, но найден {payment_status}"
                )
            return True
        return False

    @allure.step("PostgreSQL: Проверить наличие записи о кредитной заявке")
    def check_credit_request_exists(self, status=None, within_seconds=60):
        query = """
            SELECT id, status, created 
            FROM credit_request_entity 
            WHERE created > %s
            ORDER BY created DESC
            LIMIT 1
        """
        since = datetime.now() - timedelta(seconds=within_seconds)
        self.cursor.execute(query, (since,))
        result = self.cursor.fetchone()

        if result:
            request_id, request_status, created = result
            try:
                request_id_str = str(request_id)
                request_status_str = str(request_status) if request_status else ""
                created_str = str(created)
            except:
                request_id_str = repr(request_id)
                request_status_str = repr(request_status)
                created_str = repr(created)

            allure.attach(
                f"ID: {request_id_str}, Status: {request_status_str}, Created: {created_str}",
                "PostgreSQL: Запись в credit_request_entity",
                allure.attachment_type.TEXT
            )

            if status:
                assert str(request_status) == str(status), (
                    f"Ожидался статус {status}, но найден {request_status}"
                )
            return True
        return False

    @allure.step("PostgreSQL: Проверить наличие записи в таблице order_entity")
    def check_order_exists(self, within_seconds=60):
        query = """
            SELECT id, created, credit_id, payment_id 
            FROM order_entity 
            WHERE created > %s
            ORDER BY created DESC
            LIMIT 1
        """
        since = datetime.now() - timedelta(seconds=within_seconds)
        self.cursor.execute(query, (since,))
        result = self.cursor.fetchone()

        if result:
            order_id, created, credit_id, payment_id = result
            try:
                order_id_str = str(order_id)
                created_str = str(created)
                credit_id_str = str(credit_id) if credit_id else "None"
                payment_id_str = str(payment_id) if payment_id else "None"
            except:
                order_id_str = repr(order_id)
                created_str = repr(created)
                credit_id_str = repr(credit_id) if credit_id else "None"
                payment_id_str = repr(payment_id) if payment_id else "None"

            allure.attach(
                f"ID: {order_id_str}, Created: {created_str}, CreditID: {credit_id_str}, PaymentID: {payment_id_str}",
                "PostgreSQL: Запись в order_entity",
                allure.attachment_type.TEXT
            )
            return True
        return False

    def close(self):
        """Закрыть соединение с БД"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
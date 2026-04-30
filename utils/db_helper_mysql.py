import allure
import mysql.connector
from datetime import datetime, timedelta


class MySQLHelper:
    """Хелпер для работы с MySQL"""

    def __init__(self, config):
        self.conn = mysql.connector.connect(
            host=config["host"],
            port=config["port"],
            database=config["dbname"],
            user=config["user"],
            password=config["password"],
            autocommit=True
        )
        self.cursor = self.conn.cursor(dictionary=True)

    @allure.step("MySQL: Проверить наличие записи о платеже")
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
            payment_id = result["id"]
            payment_status = result["status"]
            created = result["created"]
            allure.attach(
                f"ID: {payment_id}, Status: {payment_status}, Created: {created}",
                "MySQL: Запись в payment_entity",
                allure.attachment_type.TEXT
            )
            if status:
                assert payment_status == status, (
                    f"Ожидался статус {status}, но найден {payment_status}"
                )
            return True
        return False

    @allure.step("MySQL: Проверить наличие записи о кредитной заявке")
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
            request_id = result["id"]
            request_status = result["status"]
            created = result["created"]
            allure.attach(
                f"ID: {request_id}, Status: {request_status}, Created: {created}",
                "MySQL: Запись в credit_request_entity",
                allure.attachment_type.TEXT
            )
            if status:
                assert request_status == status, (
                    f"Ожидался статус {status}, но найден {request_status}"
                )
            return True
        return False

    @allure.step("MySQL: Проверить наличие записи в таблице order_entity")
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
            order_id = result["id"]
            created = result["created"]
            credit_id = result["credit_id"]
            payment_id = result["payment_id"]
            allure.attach(
                f"ID: {order_id}, Created: {created}, CreditID: {credit_id}, PaymentID: {payment_id}",
                "MySQL: Запись в order_entity",
                allure.attachment_type.TEXT
            )
            return True
        return False

    def close(self):
        self.cursor.close()
        self.conn.close()
from mysql.connector import Error
from dotenv import load_dotenv
import mysql.connector
import os

load_dotenv()

QUERIES = {}

def handle_db_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Error as e:
            print(f"❌ Database error in {func.__name__}: {e}")
            return None
        except Exception as ex:
            print(f"❌ Unexpected error in {func.__name__}: {ex}")
            return None
    return wrapper

class ExpenseDAO:

    @staticmethod
    def load_queries():
        global QUERIES
        try:
            with open("queries.sql", "r") as f:
                content = f.read()
                for block in content.strip().split(";"):
                    if "-- name:" in block:
                        lines = block.strip().splitlines()
                        name = lines[0].split(":")[1].strip()
                        sql = "\n".join(lines[1:]).strip()
                        QUERIES[name] = sql
        except FileNotFoundError:
            raise FileNotFoundError("queries.sql file not found in the project directory.")
    @staticmethod
    def validate_db_env():
        required = ["DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD", "DB_NAME"]
        for var in required:
            if not os.getenv(var):
                raise EnvironmentError(f"❌ Missing DB config: {var} in .env")

    validate_db_env()

    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

    @staticmethod
    @handle_db_errors
    def insert_expense(date, category, amount, note):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["insert_expense"], (date, category, amount, note))
        conn.commit()
        conn.close()

    @staticmethod
    @handle_db_errors
    def fetch_all_expenses():
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["fetch_all_expenses"])
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    @handle_db_errors
    def fetch_expenses_by_date(date):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["fetch_expenses_by_date"], (date,))
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    @handle_db_errors
    def fetch_expenses_by_category(category):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["fetch_expenses_by_category"], (category.lower(),))
        data = cursor.fetchall()
        conn.close()
        return data

    @staticmethod
    @handle_db_errors
    def fetch_expense_by_id(exp_id):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(QUERIES["fetch_expense_by_id"], (exp_id,))
        row = cursor.fetchone()
        conn.close()
        return row

    @staticmethod
    @handle_db_errors
    def update_expense(exp_id, date, category, amount, note):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["update_expense"], (date, category, amount, note, exp_id))
        conn.commit()
        updated = cursor.rowcount > 0
        cursor.close()
        conn.close()
        return updated

    @staticmethod
    @handle_db_errors
    def delete_expense_by_id(exp_id):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["delete_expense_by_id"], (exp_id,))
        conn.commit()
        conn.close()

    @staticmethod
    @handle_db_errors
    def fetch_summary(start_date, end_date):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["fetch_summary"], (start_date, end_date))
        result = cursor.fetchall()
        conn.close()
        return result

    @staticmethod
    @handle_db_errors
    def fetch_monthly_totals():
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["fetch_monthly_totals"])
        result = cursor.fetchall()
        conn.close()
        return result

    @staticmethod
    @handle_db_errors
    def get_total_expenses_for_month(month):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor()
        cursor.execute(QUERIES["get_total_expenses_for_month"], (month,))
        total = cursor.fetchone()[0] or 0
        conn.close()
        return total

    @staticmethod
    @handle_db_errors
    def get_expense_by_id(expense_id):
        conn = ExpenseDAO.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(QUERIES["get_expense_by_id"], (expense_id,))
        result = cursor.fetchone()
        conn.close()
        return result

ExpenseDAO.load_queries()


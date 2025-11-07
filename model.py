import dao

expense_dao = dao.ExpenseDAO()

def insert_expense(date, category, amount, note):
    return expense_dao.insert_expense(date, category, amount, note)

def fetch_all_expenses():
    return expense_dao.fetch_all_expenses()

def fetch_expenses_by_date(date):
    return expense_dao.fetch_expenses_by_date(date)

def fetch_expenses_by_category(category):
    return expense_dao.fetch_expenses_by_category(category)

def fetch_expense_by_id(exp_id):
    return expense_dao.fetch_expense_by_id(exp_id)

def update_expense(exp_id, date, category, amount, note):
    return expense_dao.update_expense(exp_id, date, category, amount, note)

def delete_expense_by_id(exp_id):
    return expense_dao.delete_expense_by_id(exp_id)

def fetch_summary(start_date, end_date):
    return expense_dao.fetch_summary(start_date, end_date)

def fetch_monthly_totals():
    return expense_dao.fetch_monthly_totals()

def get_total_expenses_for_month(month):
    return expense_dao.get_total_expenses_for_month(month)
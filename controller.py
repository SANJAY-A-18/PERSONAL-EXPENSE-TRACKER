import model

def insert_expense(date, category, amount, note):
    model.insert_expense(date, category, amount, note)

def fetch_all_expenses():
    return model.fetch_all_expenses()

def get_expense_by_id(expense_id):
    return model.fetch_expense_by_id(expense_id)

def update_expense(exp_id, date, category, amount, note):
    return model.update_expense(exp_id, date, category, amount, note)

def delete_expense_by_id(exp_id):
    model.delete_expense_by_id(exp_id)

def fetch_expenses_by_date(date):
    return model.fetch_expenses_by_date(date)

def fetch_expenses_by_category(category):
    return model.fetch_expenses_by_category(category)

def fetch_summary(start, end):
    return model.fetch_summary(start, end)

def fetch_monthly_totals():
    return model.fetch_monthly_totals()

def get_total_expenses_for_month(year_month):
    return model.get_total_expenses_for_month(year_month)


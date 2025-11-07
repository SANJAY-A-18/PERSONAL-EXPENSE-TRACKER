-- name: insert_expense
INSERT INTO expenses (date, category, amount, note)
VALUES (%s, %s, %s, %s);

-- name: fetch_all_expenses
SELECT * FROM expenses
ORDER BY date DESC;

-- name: fetch_expenses_by_date
SELECT * FROM expenses
WHERE date = %s;

-- name: fetch_expenses_by_category
SELECT * FROM expenses
WHERE LOWER(category) = %s;

-- name: fetch_expense_by_id
SELECT * FROM expenses
WHERE id = %s;

-- name: update_expense
UPDATE expenses
SET date = %s, category = %s, amount = %s, note = %s
WHERE id = %s;

-- name: delete_expense_by_id
DELETE FROM expenses
WHERE id = %s;

-- name: fetch_summary
SELECT LOWER(category), SUM(amount)
FROM expenses
WHERE date BETWEEN %s AND %s
GROUP BY LOWER(category);

-- name: fetch_monthly_totals
SELECT DATE_FORMAT(date, '%Y-%m') AS month, SUM(amount)
FROM expenses
GROUP BY month
ORDER BY month;

-- name: get_total_expenses_for_month
SELECT SUM(amount)
FROM expenses
WHERE DATE_FORMAT(date, '%Y-%m') = %s;

-- name: get_expense_by_id
SELECT *
FROM expenses
WHERE id = %s;

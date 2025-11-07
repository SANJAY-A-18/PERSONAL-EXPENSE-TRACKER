from tabulate import tabulate
from decimal import Decimal
import controller
import traceback
import datetime
import reports
import mailer
import dotenv
import json
import os

dotenv.load_dotenv()

def is_valid_date(date_str):
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except:
        return False

def get_last_multiplier(month):
    path = f".limit_flags/{month}.json"
    if os.path.exists(path):
        try:
            with open(path, "r") as f:
                data = json.load(f)
                return data.get("last_multiplier", 0)
        except:
            return 0
    return 0

def set_last_multiplier(month, multiplier):
    os.makedirs(".limit_flags", exist_ok=True)
    path = f".limit_flags/{month}.json"
    with open(path, "w") as f:
        json.dump({"last_multiplier": multiplier}, f)

def add_expense():
    try:
        date_input = input("📅 Enter date (YYYY-MM-DD) [default: today]: ").strip()
        if not date_input:
            date = datetime.datetime.today().strftime("%Y-%m-%d")
        else:
            date = datetime.datetime.strptime(date_input, "%Y-%m-%d").strftime("%Y-%m-%d")
        category = input("📂 Enter category: ").strip()
        amount = float(input("💰 Enter amount: ").strip())
        note = input("📝 Enter note (optional): ").strip()
        controller.insert_expense(date, category, amount, note)
        print("✅ Expense added successfully.")
        try:
            limit = Decimal(os.getenv("MONTHLY_LIMIT", "0"))
            if limit > 0:
                month = date[:7]
                total = float(controller.get_total_expenses_for_month(month))
                multiplier = int(Decimal(total) // limit)
                last_sent = get_last_multiplier(month)
                if multiplier > last_sent:
                    print(f"⚠️ Warning: You have crossed your monthly limit (Rs.{limit:.2f}) by {multiplier}x. Current: Rs.{total:.2f}")
                    mailer.send_email(
                        "⚠️ Expense Limit Exceeded",
                        f"You crossed your monthly limit of Rs.{limit:.2f}.\nTotal for {month}: Rs.{total:.2f} ({multiplier}x)",
                        []
                    )
                    set_last_multiplier(month, multiplier)
        except Exception:
            print("⚠️ Could not check or send limit warning.")
            traceback.print_exc()
    except ValueError:
        print("❌ Invalid input. Please enter correct formats.")

def view_all_expenses():
    data = controller.fetch_all_expenses()
    if not data:
        print("📭 No expense records found.")
        return
    headers = ["ID", "Date", "Category", "Amount", "Note"]
    formatted_data = [[str(row[0]), row[1], row[2], f"Rs.{row[3]:.2f}", row[4]] for row in data]
    print("\n📋 All Expenses:\n")
    print(tabulate(formatted_data, headers=headers, tablefmt="grid", colalign=("left", "left", "left", "left", "left")))

def search_expenses():
    print("\n🔍 Search Expenses")
    print("1. Search by 📅 Date (YYYY-MM-DD)")
    print("2. Search by 📂 Category")
    choice = input("Enter choice: ").strip()
    if choice == '1':
        date = input("📅 Enter date (YYYY-MM-DD): ").strip()
        if not is_valid_date(date):
            print("❌ Invalid date format.")
            return
        data = controller.fetch_expenses_by_date(date)
        label = f"for date {date}"
    elif choice == '2':
        category = input("📂 Enter category: ").strip().lower()
        if not category:
            print("❌ Category cannot be empty.")
            return
        data = controller.fetch_expenses_by_category(category)
        label = f"in category '{category}'"
    else:
        print("❌ Invalid choice.")
        return
    if not data:
        print(f"📭 No expenses found {label}.")
        return
    print(f"\n📋 Expenses {label}:\n")
    for row in data:
        print(f"🆔 ID: {row[0]} | 📅 Date: {row[1]} | 📂 Category: {row[2]} | 💰 Rs.{row[3]:.2f} | 📝 Note: {row[4]}")

def edit_expense():
    try:
        id = int(input("🔢 Enter ID of the expense to edit: ").strip())
        old = controller.get_expense_by_id(id)
        if not old:
            print("❌ Expense not found.")
            return
        print("\n📝 Leave field blank to keep existing value.\n")
        date = input(f"📅 New date (YYYY-MM-DD) [{old['date']}]: ").strip()
        if not date:
            date = old['date']
        else:
            try:
                datetime.datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                print("❌ Invalid date format. Use YYYY-MM-DD.")
                return
        category = input(f"📂 New category [{old['category']}]: ").strip()
        if not category:
            category = old['category']
        amount_input = input(f"💰 New amount [{old['amount']}]: ").strip()
        if not amount_input:
            amount = old['amount']
        else:
            try:
                amount = float(amount_input)
            except ValueError:
                print("❌ Invalid amount.")
                return
        note = input(f"📝 New note [{old['note']}]: ").strip()
        if not note:
            note = old['note']
        success = controller.update_expense(id, date, category, amount, note)
        if success:
            updated = controller.get_expense_by_id(id)
            print("\n✅ Updated Record:")
            print(f"ID: {updated['id']} | Date: {updated['date']} | Category: {updated['category']} | Rs.{updated['amount']:.2f} | Note: {updated['note']}")
        else:
            print("❌ Update failed.")
    except ValueError:
        print("❌ Invalid input.")
    except Exception:
        traceback.print_exc()

def delete_expense():
    try:
        exp_id = int(input("🔢 Enter Expense ID to delete: ").strip())
    except ValueError:
        print("❌ Invalid ID format.")
        return
    record = controller.get_expense_by_id(exp_id)
    if not record:
        print("📭 Expense not found.")
        return
    confirm = input(f"⚠️ Are you sure you want to delete ID {exp_id}? [y/n]: ").strip().lower()
    if confirm != 'y':
        print("❌ Deletion cancelled.")
        return
    controller.delete_expense_by_id(exp_id)
    print("✅ Expense deleted (if the ID existed).")

def menu():
    while True:
        print("\n========= Expense Tracker =========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Summary by Date Range")
        print("7. Monthly Summary")
        print("8. Compare Monthly Totals")
        print("9. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_all_expenses()
        elif choice == '3':
            search_expenses()
        elif choice == '4':
            edit_expense()
        elif choice == '5':
            delete_expense()
        elif choice == '6':
            reports.generate_range_summary()
        elif choice == '7':
            reports.generate_monthly_summary()
        elif choice == '8':
            reports.compare_monthly_totals()
        elif choice == '9':
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice.")

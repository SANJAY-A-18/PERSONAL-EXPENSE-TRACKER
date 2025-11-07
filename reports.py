import matplotlib.pyplot as plt
from datetime import date
from fpdf import FPDF
import controller
import datetime
import calendar
import mailer
import json
import os

def generate_table_pdf(summary, start, end, pdf_path, image_path=None):
    os.makedirs("reports", exist_ok=True)
    total = sum(row[1] for row in summary)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", 'B', 18)
    pdf.set_text_color(0, 0, 0)  
    pdf.cell(0, 12, f"Expense Summary", ln=True, align='C')
    pdf.set_font("Arial", '', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, f"Period: {start} to {end}", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 12)
    pdf.set_fill_color(30, 30, 30)
    pdf.set_text_color(255, 255, 255)
    table_width = 130 
    page_width = pdf.w - 2 * pdf.l_margin
    start_x = (page_width - table_width) / 2 + pdf.l_margin
    pdf.set_x(start_x)
    pdf.cell(80, 10, "Category", border=1, fill=True, align='C')
    pdf.cell(50, 10, "Amount", border=1, ln=True, fill=True, align='C')
    pdf.set_font("Arial", '', 12)
    pdf.set_text_color(0, 0, 0)
    fill = False
    for cat, amt in summary:
        pdf.set_x(start_x)
        pdf.set_fill_color(245, 245, 245)
        pdf.cell(80, 10, cat.title(), border=1, fill=fill, align='L')
        pdf.cell(50, 10, f"Rs.{amt:.2f}", border=1, ln=True, fill=fill, align='L')
        fill = not fill
    pdf.set_font("Arial", 'B', 12)
    pdf.set_x(start_x)
    pdf.set_fill_color(245, 245, 245)
    pdf.cell(80, 10, "Total", border=1, fill=True, align='L')
    pdf.cell(50, 10, f"Rs.{total:.2f}", border=1, ln=True, fill=True, align='L')
    if image_path:
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.set_text_color(0, 100, 200)
        pdf.cell(0, 10, f"Top-Expenses for {start[:7]}", ln=True, align='C')
        pdf.set_text_color(0, 0, 0)
        pdf.ln(10)
        pdf.image(image_path, x=30, w=150)
    pdf.output(pdf_path)

def generate_range_summary():
    start = input("Enter start date (YYYY-MM-DD): ").strip()
    end = input("Enter end date (YYYY-MM-DD): ").strip()
    try:
        datetime.datetime.strptime(start, "%Y-%m-%d")
        datetime.datetime.strptime(end, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format.")
        return
    if start >= end:
        print("❌ Start date must be before end date.")
        return
    summary = controller.fetch_summary(start, end)
    if not summary:
        print("No data in this range.")
        return
    filename = f"reports/Summary_{start}_to_{end}.pdf".replace(":", "-")
    generate_table_pdf(summary, start, end, filename)
    mailer.send_email(f"Summary {start} to {end}", f"Expense summary from {start} to {end}.", [filename])
    print("✅ Summary report for given range sent.")

def generate_monthly_summary():
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        year, m = map(int, month.split('-'))
    except ValueError:
        print("❌ Invalid format.")
        return
    start = f"{month}-01"
    end = f"{month}-{calendar.monthrange(year, m)[1]}"
    summary = controller.fetch_summary(start, end)
    if not summary:
        print("No data found.")
        return
    os.makedirs("reports", exist_ok=True)
    pie_path = f"reports/pie_{month}.png"
    pdf_path = f"reports/Monthly_Summary_{month}.pdf"
    sorted_summary = sorted(summary, key=lambda x: x[1], reverse=True)
    top5 = sorted_summary[:5]
    rest = sorted_summary[5:]
    labels = [cat.title() for cat, _ in top5]
    data = [amt for _, amt in top5]
    if rest:
        others_total = sum(amt for _, amt in rest)
        labels.append("Others")
        data.append(others_total)
    total = sum(amt for _, amt in summary)
    labels = [f"{l} (Rs.{a:.2f})" for l, a in zip(labels, data)]
    plt.figure(figsize=(8, 8))
    plt.text(0, 0, f"Rs.{total:.2f}", ha='center', va='center', fontsize=14, fontweight='bold')
    plt.pie(
        data,
        labels=labels,
        autopct="%1.1f%%",
        startangle=140,
        labeldistance=1.25,     
        pctdistance=0.8         
    )
    plt.axis("equal")
    plt.savefig(pie_path, bbox_inches='tight', pad_inches=0.3)
    plt.close()
    generate_table_pdf(summary, start, end, pdf_path, pie_path)
    os.remove(pie_path)
    mailer.send_email(
        f"Monthly Summary {month}",
        f"Attached is your monthly summary for {month}.",
        [pdf_path]
    )
    print("✅ Monthly summary report sent.")
    
def compare_monthly_totals():
    data = controller.fetch_monthly_totals()
    if not data:
        print("No data.")
        return
    months, totals = zip(*data)
    chart_path = "reports/Monthly_Comparison.png"
    pdf_path = "reports/Monthly_Comparison_Report.pdf"
    plt.figure(figsize=(10, 5))
    bars = plt.bar(months, totals, color='skyblue')
    plt.xlabel("Month")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=45)
    for bar, total in zip(bars, totals):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height / 2, f"Rs.{total:.0f}", ha='center', va='center', fontsize=10, color='black', fontweight='bold')
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Monthly Comparison Report", ln=True, align='C')
    pdf.image(chart_path, x=10, y=30, w=190)
    pdf.output(pdf_path)
    os.remove(chart_path)
    mailer.send_email("Monthly Comparison", "Monthly comparison report attached.", [pdf_path])
    print("✅ Monthly comparison report sent.")

def auto_send_monthly_summary():
    today = date.today()
    last_day = calendar.monthrange(today.year, today.month)[1]
    flag_path = os.path.join(".limit_flags", "last_summary_sent.json")
    os.makedirs(".limit_flags", exist_ok=True)
    last_sent_date = None
    if os.path.exists(flag_path):
        try:
            with open(flag_path, "r") as f:
                data = json.load(f)
                last_sent_date = data.get("last_sent_date")
        except (json.JSONDecodeError, IOError):
            pass
    if today.day == last_day and str(today) != last_sent_date:
        print("📅 Last day of the month — sending monthly summary...")
        try:
            month = today.strftime("%Y-%m")
            summary = controller.fetch_summary(f"{month}-01", f"{month}-{last_day}")
            if summary:
                os.makedirs("reports", exist_ok=True)
                pie_path = f"reports/pie_{month}.png"
                pdf_path = f"reports/Monthly_Summary_{month}.pdf"
                labels = [cat.title() for cat, _ in summary]
                data = [amt for _, amt in summary]
                total = sum(data)
                labels = [f"{l} (Rs.{a:.2f})" for l, a in zip(labels, data)]
                plt.figure(figsize=(6, 6))
                plt.pie(data, labels=labels, autopct="%1.1f%%", startangle=140)
                plt.axis("equal")
                plt.tight_layout()
                plt.savefig(pie_path)
                plt.close()
                generate_table_pdf(summary, f"{month}-01", f"{month}-{last_day}", pdf_path, pie_path)
                os.remove(pie_path)
                mailer.send_email(f"Monthly Summary {month}", f"Attached is your monthly summary for {month}.", [pdf_path])
                print("✅ Monthly summary report sent.")
                with open(flag_path, "w") as f:
                    json.dump({"last_sent_date": str(today)}, f)
            else:
                print("ℹ️ No expenses found for this month. Skipping auto-summary.")
        except Exception as e:
            print(f"❌ Failed to send monthly summary automatically: {e}")



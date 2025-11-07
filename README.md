# 💰 Expense Tracker CLI (Python + MySQL)

A command-line based personal expense manager built with Python, MySQL, and email reporting support. This project follows an MVC architecture with DAO pattern and includes data visualization, monthly summaries, and alert notifications.

---

## 🚀 Features

- 📌 Add, view, edit, and delete expenses
- 🔍 Search by date or category
- 📈 Generate custom and monthly summary reports
- 📊 Pie chart and bar graph visualizations (matplotlib)
- 📄 Export reports as PDFs (fpdf)
- 📧 Automatically email reports to user
- ⚠️ Monthly limit alert system (configurable)
- ✅ Robust error handling for all input and system cases

---

## 🛠 Tech Stack

- **Language**: Python 3.8+
- **Database**: MySQL
- **Libraries**:
  - `mysql-connector-python`
  - `matplotlib`
  - `fpdf`
  - `tabulate`
  - `python-dotenv`
  - `smtplib`, `email`

---

## 🧾 Setup Instructions

1. **Clone this repo** and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. **Create MySQL database** using:
   ```sql
   SOURCE queries.sql;
   ```

3. **Set up `.env` file** in root:
   ```
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=expenses
   SENDER_EMAIL=your_email@gmail.com
   EMAIL_PASSWORD=your_email_password
   RECEIVER_EMAIL=receiver@gmail.com
   MONTHLY_LIMIT=5000
   ```

4. **Run the app**:
   ```bash
   python main.py
   ```

---

## 📂 Project Structure

```
├── main.py             # Entry point
├── controller.py       # Business logic
├── view.py             # CLI and user I/O
├── model.py            # Connects controller to DAO
├── dao.py              # DB query execution
├── reports.py          # Generates PDF summaries
├── mailer.py           # Sends emails with attachments
├── queries.sql         # MySQL table and query setup
├── .limit_flags/       # Tracks limit alert state (per month)
└── reports/            # Stores generated PDFs temporarily
```

---

## 🧠 Error Handling

- Handles invalid input (date, amount, category)
- Protects against DB or SMTP connection failures
- Recovers from corrupt JSON or file-not-found cases
- Uses `Decimal` for financial precision

---

## ✅ Sample Use Cases

- Track personal or household expenses
- Get automated monthly budget reports via email
- Visualize where your money goes
- Detect over-budgeting patterns using alerts

---

## 🔒 Notes

- Your email account must allow SMTP (Gmail may require app password).
- `.env` should be kept out of source control for security.

---

## 📧 Maintainer

Built by Sanjay.A. For queries or collaboration, email me at `sanjayclsmf@gmail.com`.

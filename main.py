import view
import os
from reports import auto_send_monthly_summary

def validate_env_startup():
    required = [
        "DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD", "DB_NAME",
        "SENDER_EMAIL", "APP_PASSWORD", "RECEIVER_EMAIL"
    ]
    for var in required:
        if not os.getenv(var):
            print(f"❌ Missing environment variable: {var}")
            exit(1)

validate_env_startup()
auto_send_monthly_summary()

if __name__ == "__main__":
    view.menu()

import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

ZENDESK_SUBDOMAIN = os.getenv("ZENDESK_SUBDOMAIN")
ZENDESK_EMAIL = os.getenv("ZENDESK_EMAIL")
ZENDESK_API_TOKEN = os.getenv("ZENDESK_API_TOKEN")
ZENDESK_USER_ID = os.getenv("ZENDESK_USER_ID")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "300"))  # seconds, default 5 min

BASE_URL = f"https://{ZENDESK_SUBDOMAIN}.zendesk.com/api/v2"
AUTH = (f"{ZENDESK_EMAIL}/token", ZENDESK_API_TOKEN)


def check_and_unsuspend():
    resp = requests.get(f"{BASE_URL}/users/{ZENDESK_USER_ID}.json", auth=AUTH)
    resp.raise_for_status()
    user = resp.json()["user"]

    if user["suspended"]:
        print(f"User '{user['name']}' is suspended — unsuspending...")
        update_resp = requests.put(
            f"{BASE_URL}/users/{ZENDESK_USER_ID}.json",
            auth=AUTH,
            json={"user": {"suspended": False}},
        )
        update_resp.raise_for_status()
        print("User unsuspended successfully.")
    else:
        print(f"User '{user['name']}' is active. No action needed.")


def main():
    print(f"Monitoring Zendesk user {ZENDESK_USER_ID} every {CHECK_INTERVAL}s...")
    while True:
        try:
            check_and_unsuspend()
        except requests.RequestException as e:
            print(f"API error: {e}")
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()

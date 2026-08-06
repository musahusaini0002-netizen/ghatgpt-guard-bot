import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GROUP_USERNAME = os.getenv("GROUP_USERNAME", "")
MAX_ADS_PER_DAY = int(os.getenv("MAX_ADS_PER_DAY", 2))
TIMEZONE = os.getenv("TIMEZONE", "Africa/Lagos")

NEW_MEMBER_LIMIT = 2
THREE_DAY_LIMIT = 4
SEVEN_DAY_LIMIT = 6
THIRTY_DAY_LIMIT = 999999

WARNING_MESSAGE = (
    "⚠️ You have reached your daily advertisement limit."
)

import csv
from datetime import datetime
from config import INTERACTION_HISTORY_PATH

def log_interaction(user_input, mood, bot_response):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(INTERACTION_HISTORY_PATH, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, user_input, mood, bot_response])

# დარეკვის თხოვნა: მომხმარებელი ტოვებს ნომერს, ფარმაცევტი ურეკავს.
# ნომერს კოდი ინახავს. GPT-სთან ის არ იგზავნება.
import csv
import re
from datetime import datetime
from pathlib import Path

CALLBACKS_FILE = Path(__file__).parent / "callbacks.csv"

CALLBACK_ANSWER = "გმადლობთ, თქვენი ნომერი ჩავინიშნეთ: {phone}. ფარმაცევტი დაგირეკავთ."

# მობილური: 5XX XX XX XX, სურვილისამებრ +995-ით
MOBILE = re.compile(r"(?<!\d)(?:(?:\+|00)?995[\s-]*)?(5(?:[\s-]*\d){8})(?!\d)")


def find_phone(text):
    match = MOBILE.search(text)
    if match is None:
        return None
    return re.sub(r"\D", "", match.group(1))


def save_callback(phone):
    is_new = not CALLBACKS_FILE.exists()
    with open(CALLBACKS_FILE, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        if is_new:
            writer.writerow(["დრო", "ტელეფონი"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), phone])

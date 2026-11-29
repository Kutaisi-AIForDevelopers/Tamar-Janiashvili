# დავალება 1 — AI მოგზაურობის დამგეგმავი (Structured Outputs + Pydantic)

import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-6-luna"


class Day(BaseModel):
    day: int = Field(description="დღის ნომერი, იწყება 1-დან")
    activities: list[str] = Field(description="ამ დღის 3-4 აქტივობა ქართულად")


class TravelPlan(BaseModel):
    city: str = Field(description="ქალაქის დასახელება ქართულად")
    days: list[Day]


instructions = """
შენ ხარ მოგზაურობის დამგეგმავი.
შექმენი გეგმა ზუსტად იმდენი დღისთვის, რამდენსაც მომხმარებელი მიუთითებს.
თითოეულ დღეს მიეცი 3-4 კონკრეტული აქტივობა რეალური ადგილების სახელებით.
დაწერე ქართულად, მოკლედ.
"""


def ask_days() -> int:
    while True:
        text = input("დღეების რაოდენობა: ").strip()
        if text.isdigit() and 1 <= int(text) <= 14:
            return int(text)
        print("შეიყვანეთ რიცხვი 1-დან 14-მდე.")


def main():
    city = input("შეიყვანეთ ქალაქი: ").strip()
    days_count = ask_days()

    response = client.responses.parse(
        model=MODEL,
        instructions=instructions,
        input=[
            {
                "role": "user",
                "content": f"ქალაქი: {city}. დღეების რაოდენობა: {days_count}.",
            }
        ],
        text_format=TravelPlan,
    )

    plan = response.output_parsed

    print(f"\nმოგზაურობის გეგმა — {plan.city}\n")
    for day in plan.days:
        print(f"დღე {day.day}:")
        for activity in day.activities:
            print(f"- {activity}")
        print()


if __name__ == "__main__":
    main()

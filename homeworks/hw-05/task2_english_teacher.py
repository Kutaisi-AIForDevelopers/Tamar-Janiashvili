# დავალება 2 — AI ინგლისური ენის მასწავლებელი (Structured Outputs + Pydantic)

import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gpt-6-luna"


class Mistake(BaseModel):
    original: str = Field(description="არასწორი ფრაგმენტი ზუსტად ისე, როგორც მომხმარებელმა დაწერა")
    correction: str = Field(description="სწორი ვარიანტი")
    explanation: str = Field(description="მოკლე განმარტება ქართულად")


class GrammarResponse(BaseModel):
    is_correct: bool
    corrected_sentence: str = Field(description="სრული სწორი წინადადება; თუ სწორია, იგივე წინადადება")
    mistakes: list[Mistake] = Field(description="ცარიელი სია, თუ წინადადება სწორია")


instructions = """
შენ ხარ ინგლისური ენის მასწავლებელი ქართულენოვანი მოსწავლისთვის.
შეამოწმე მომხმარებლის ინგლისური წინადადების გრამატიკა.
- თუ წინადადება სწორია: is_correct = true, mistakes = [].
- თუ შეცდომაა: is_correct = false, დააბრუნე შესწორებული წინადადება
  და თითოეული შეცდომა ცალკე, მოკლე ქართული განმარტებით.
სტილისტურ უპირატესობებს შეცდომად ნუ ჩათვლი.
"""


def main():
    print("ჩაწერეთ ინგლისური წინადადება (გასასვლელად: exit)\n")

    while True:
        sentence = input("You: ").strip()

        if sentence.lower() == "exit":
            print("პროგრამა დასრულდა.")
            break

        if not sentence:
            continue

        response = client.responses.parse(
            model=MODEL,
            instructions=instructions,
            input=[{"role": "user", "content": sentence}],
            text_format=GrammarResponse,
        )

        result = response.output_parsed

        if result.is_correct:
            print("წინადადება სწორია!\n")
            continue

        print("წინადადება არასწორია.")
        print(f"შესწორებული წინადადება: {result.corrected_sentence}\n")

        for number, mistake in enumerate(result.mistakes, start=1):
            print(f"შეცდომა {number}: {mistake.original} → {mistake.correction}")
            print(f"განმარტება: {mistake.explanation}")
        print()


if __name__ == "__main__":
    main()

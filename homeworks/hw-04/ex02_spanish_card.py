# =====================================================================
# სავარჯიშო 02: ესპანური ლექსიკის ბარათი
# წაიკითხეთ ერთი ინგლისური სიტყვა ტერმინალიდან. სთხოვეთ მოდელს, ეს სიტყვა ესპანურად თარგმნოს.
# შემოწმება: დაიბეჭდოს მხოლოდ თარგმანი.
# Expected terminal example:
# English word: apple
# manzana
# =====================================================================
from openai import OpenAI
client = OpenAI()
# TODO: write your solution here
word = input("English word: ")

response = client.responses.create(
    model="gpt-6-luna",
    input= word,
    instructions="Translate this english word into spanish.return only the tranlation."
)
print(response.output_text)


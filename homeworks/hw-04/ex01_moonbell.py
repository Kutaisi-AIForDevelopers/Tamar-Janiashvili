# =====================================================================
# სავარჯიშო 01: ბოტანიკური ბაღის ეტიკეტი
# წარმოიდგინეთ გამოგონილი მცენარე სახელად Moonbell. მისი ლურჯი ყვავილები შებინდებისას იშლება. ეს ფაქტები მოდელს გადაეცით input-ით, ხოლო ფორმატი მიუთითეთ instructions-ში.
# შემოწმება: დაიბეჭდოს ინგლისური ეტიკეტი ერთ წინადადებად, მოცემული ფაქტებით.
# Expected terminal example:
# Moonbell has blue flowers that open at dusk.
# =====================================================================
from openai import OpenAI
client = OpenAI()
# TODO: write your solution here

response = client.responses.create(
    model="gpt-6-luna",
    input="A fictional plant called Moonbell: ლურჯი ყვავილები,რომლებიც შებინდებისას იშლება",        # Moonbell-ის ფაქტები
    instructions="Write one English sentence for a botanical garden label."  # ფორმატის წესი
)
print(response.output_text)


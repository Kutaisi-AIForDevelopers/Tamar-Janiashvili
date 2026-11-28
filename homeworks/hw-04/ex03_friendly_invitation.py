# =====================================================================
# სავარჯიშო 03: მეგობრული მოწვევა
# მომხმარებელი წერს მოკლე შეტყობინებას. მოდელმა გადააკეთოს ის თბილ მოწვევად. ამ ერთჯერადი მოთხოვნისთვის გამოიყენეთ store=False.
# შემოწმება: დაიბეჭდოს ერთი ინგლისური წინადადება, რომელიც თავდაპირველ აზრს ინარჩუნებს.
# Expected terminal example:
# Message: Come to the reading club.
# We'd love to see you at the reading club!
# =====================================================================
from openai import OpenAI
client = OpenAI()
# TODO: write your solution here
MODEL = "gpt-6-luna"

# 1. ვკითხულობთ შეტყობინებას ტერმინალიდან
message = input("Message: ")

# 2. ვუგზავნით მოდელს: შეტყობინება + წესი + store=False
response = client.responses.create(
    model=MODEL,
    input=message,
    instructions="Rewrite the message as a warm invitation in one English sentence.",
    store=False,
)

# 3. ვბეჭდავთ პასუხის ტექსტს
print(response.output_text)
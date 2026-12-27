# აფთიაქი „ალიანსის“ წესები: ერთადერთი მთავარი ფაილი (source of truth).
# წესი შეიცვალა? შეასწორეთ აქ და პროგრამა თავიდან გაუშვით.
# ტექსტი ინგლისურია, რადგან text-embedding-3-small ქართულს სუსტად არჩევს.
# ერთი წესი = ერთი ნაჭერი (chunk).

PHONES = "0431 24 57 57, 0431 25 57 57"
UPDATED = "2026-12-27"

RULES = [
    {
        "source": "მისამართი",
        "text": "The pharmacy Alliance is in Kutaisi, 8/10 Grishashvili Street. "
                "It is possible to stop a car near the pharmacy.",
    },
    {
        "source": "სამუშაო საათები",
        "text": "The pharmacy is open every day, including Saturday, Sunday and public holidays, "
                "from 08:00 to 02:00 at night.",
    },
    {
        "source": "კონტაქტი და შეკვეთა",
        "text": f"To place an order or speak with a pharmacist, call the pharmacy: {PHONES}. "
                "Orders are taken by phone.",
    },
    {
        "source": "მიტანა",
        "text": "The pharmacy delivers orders to your home in Kutaisi and sends orders to other regions of Georgia by transport. "
                "Delivery to the regions usually takes 1 to 2 days.",
    },
    {
        # დამტკიცებული ტექსტი: „შენახვის პირობები დაცულია. სამაცივრე პროდუქტი
        # იგზავნება მაცივრით ან სპეციალური თერმოჩანთით.“
        "source": "ცივი ჯაჭვი",
        "text": "Cold chain: storage conditions are maintained. Refrigerated products are sent "
                "in a refrigerator or in a special thermal bag.",
    },
    {
        "source": "ფარმაცევტის ზარი",
        "text": "If you want the pharmacist to call you back, write your contact phone number here "
                "and the pharmacist will call you.",
    },
    {
        "source": "მიტანის ფასი",
        "text": f"The delivery price depends on the address. Call the pharmacy to find out: {PHONES}.",
    },
    {
        "source": "დაბრუნება",
        "text": "Purchased products cannot be returned to the pharmacy. By law, medicines cannot be returned or exchanged.",
    },
    {
        "source": "რეცეპტი",
        "text": "Prescription medicines are dispensed with a valid prescription. "
                "The pharmacy asks whether you have a doctor's prescription.",
    },
    {
        "source": "გადახდა",
        "text": "You can pay in cash, by bank card or by bank transfer. "
                "Please confirm the payment terms with the pharmacist.",
    },
    {
        "source": "წამლის შეკვეთა",
        "text": "If a medicine is hard to find or not in stock, the pharmacy can order it for you on request. "
                "It takes from 1 week to 10 days.",
    },
    {
        "source": "ფასდაკლება",
        "text": f"The pharmacy has discounts, including a discount for pensioners. Call for details: {PHONES}.",
    },
    {
        "source": "დაზღვევა",
        "text": f"Questions about insurance policies and state programs must be confirmed by phone: {PHONES}.",
    },
    {
        "source": "წნევის გაზომვა",
        "text": "You can have your blood pressure measured in the pharmacy for free.",
    },
    {
        "source": "ვაქცინაცია",
        "text": "The pharmacy does not give vaccinations.",
    },
    {
        "source": "სხვა პროდუქცია",
        "text": "The pharmacy sells glucometers, cosmetics and baby food. "
                f"Call to check a specific product: {PHONES}.",
    },
    {
        "source": "წამლის ფასი და მარაგი",
        "text": "This assistant does not know medicine prices or which medicines are in stock. "
                f"Call the pharmacy to check the price and availability of a medicine: {PHONES}.",
    },
]

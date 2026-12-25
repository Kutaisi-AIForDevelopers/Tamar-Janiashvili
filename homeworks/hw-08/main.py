# pip install -qU langchain "langchain[openai]" python-dotenv
"""Alta electronics store chatbot (classroom project).

Catalog lives in products.py. The cart is stored in memory for one session.
"""
from datetime import date

from langchain.agents import create_agent
from dotenv import load_dotenv

from products import PRODUCTS  # catalog lives in a separate file
from prompts import SYSTEM_PROMPT  # system prompt lives in a separate file

load_dotenv()  # reads OPENAI_API_KEY from .env

cart = []


# ---------- sale days ----------
# WEEKLY_SALES: weekday number (0 = Monday ... 6 = Sunday) -> discount percent.
# DATE_SALES: (start date, end date, percent, name). A date sale wins over a weekly sale.
WEEKLY_SALES = {
    4: 10,  # every Friday: 10%
}
DATE_SALES = [
    (date(2026, 12, 24), date(2026, 12, 31), 20, "საახალწლო ფასდაკლება"),
    (date(2027, 1, 1), date(2027, 1, 7), 15, "საშობაო ფასდაკლება"),
]

# ---------- promo codes ----------
# code -> percent off the whole cart. One promo code per cart.
PROMO_CODES = {
    "ALTA10": 10,
    "NEWYEAR15": 15,
    "STUDENT5": 5,
}
active_promo = {"code": None, "percent": 0}

WEEKDAYS_KA = ["ორშაბათი", "სამშაბათი", "ოთხშაბათი", "ხუთშაბათი", "პარასკევი", "შაბათი", "კვირა"]


def get_today_discount(today=None):
    """Return the discount percent that applies today (0 if none)."""
    today = today or date.today()
    for start, end, percent, _name in DATE_SALES:
        if start <= today <= end:
            return percent
    return WEEKLY_SALES.get(today.weekday(), 0)


# ---------- tools ----------

def find_product(product_id: str):
    """Find a product by its ID (for example P004). Returns the product's id, name, price in GEL, today's discount_percent and final_price (the price to charge today), or a not-found message."""
    product_id = product_id.strip().upper()
    for product in PRODUCTS:
        if product["id"] == product_id:
            percent = get_today_discount()
            final_price = round(product["price"] * (100 - percent) / 100)
            return {**product, "discount_percent": percent, "final_price": final_price}
    return f"Product {product_id} not found"


def search_products(query: str):
    """Search products by name or brand (case-insensitive, use English words, for example "iphone", "samsung", "macbook", "playstation"). Returns a list of matching products with id, name, price, discount_percent and final_price."""
    words = query.lower().split()
    results = []
    for product in PRODUCTS:
        name = product["name"].lower()
        if all(word in name for word in words):
            results.append(find_product(product["id"]))
    return results if results else f"No products found for '{query}'"


def apply_promo_code(code: str):
    """Apply a promo code to the whole cart. Returns the percent off, or a message that the code is invalid."""
    code = code.strip().upper()
    if code not in PROMO_CODES:
        return f"Promo code {code} is invalid"
    active_promo["code"] = code
    active_promo["percent"] = PROMO_CODES[code]
    return f"Promo code {code} applied: {PROMO_CODES[code]}% off the cart"


def get_cart():
    """Return the items in the cart, the subtotal, the applied promo code and the final total in GEL.
    Always use this tool for the total; never calculate it yourself."""
    subtotal = sum(item["quantity"] * item["unit_price"] for item in cart)
    promo_discount = round(subtotal * active_promo["percent"] / 100)
    return {
        "items": cart,
        "subtotal": subtotal,
        "promo_code": active_promo["code"],
        "promo_discount": promo_discount,
        "total": subtotal - promo_discount,
    }


def add_to_cart(id: str, quantity: int, unit_price: int):
    """Add an item to the cart with the given product ID, quantity and unit price in GEL (unit price taken from find_product)."""
    id = id.strip().upper()
    for item in cart:
        if item["id"] == id:  # same product already in cart -> increase quantity
            item["quantity"] += quantity
            return "Item added"
    cart.append({"id": id, "quantity": quantity, "unit_price": unit_price})
    return "Item added"


def remove_from_cart(id: str):
    """Remove the item with the given product ID from the cart. Always returns 'Item removed', even if the item was not in the cart."""
    id = id.strip().upper()
    for item in cart:
        if item["id"] == id:
            cart.remove(item)
            break
    return "Item removed"


def get_discount_info():
    """Return today's date, today's discount percent, and the store's upcoming sale days."""
    today = date.today()
    return {
        "today": today.isoformat(),
        "weekday": WEEKDAYS_KA[today.weekday()],
        "discount_today_percent": get_today_discount(today),
        "weekly_sales": {WEEKDAYS_KA[d]: p for d, p in WEEKLY_SALES.items()},
        "date_sales": [
            {"name": name, "from": start.isoformat(), "to": end.isoformat(), "percent": percent}
            for start, end, percent, name in DATE_SALES
            if end >= today
        ],
    }


def clear_cart():
    """Remove all items from the cart. Use only when the customer explicitly asks to empty the cart."""
    cart.clear()
    active_promo["code"] = None
    active_promo["percent"] = 0
    return "Cart cleared"


agent = create_agent(
    model="openai:gpt-6.1-sol",  # same model as the lecturer
    tools=[find_product, search_products, get_cart, add_to_cart, remove_from_cart, clear_cart,
           get_discount_info, apply_promo_code],
    system_prompt=SYSTEM_PROMPT,
)


# ---------- chat loop with conversation history ----------

if __name__ == "__main__":
    history = []  # full history, including tool calls and tool results

    while True:
        user_input = input("user: ").strip()

        if user_input == "exit":
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})

        result = agent.invoke({"messages": history})
        history = result["messages"]  # keep everything the agent saw and did

        print("bot:", history[-1].text)
        print(get_cart())

# pip install -qU langchain "langchain[openai]" python-dotenv
"""Pharmacy chatbot (classroom project, week 8 practice).

Sample catalog and cart functions. Prices are sample whole-GEL values.
The cart is stored in memory for one session.
"""
from langchain.agents import create_agent
from dotenv import load_dotenv

from products import PRODUCTS
from prompts import SYSTEM_PROMPT

load_dotenv()  # reads OPENAI_API_KEY from .env

cart = []


def find_product(product_id: str):
    """Find a product by its ID (for example D004). Returns id, name, category, rx (True = prescription required) and price in GEL, or a not-found message."""
    product_id = product_id.strip().upper()
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    return f"Product {product_id} not found"


def search_products(query: str):
    """Search products by a word in the name or category (in English, e.g. 'paracetamol', 'vitamin', 'allergy'). Returns a list of matching products."""
    query = query.strip().lower()
    return [p for p in PRODUCTS if query in p["name"].lower() or query in p["category"].lower()]


def get_cart():
    """Return the items in the cart and the total price in GEL (sum of quantity * unit_price)."""
    total = sum(item["quantity"] * item["unit_price"] for item in cart)
    return {"items": cart, "total": total}


def add_to_cart(id: str, quantity: int, unit_price: int):
    """Add an item to the cart with the given product ID, quantity and unit price in GEL. For prescription (rx) items the reply reminds that a prescription is checked at pickup."""
    id = id.strip().upper()
    product = find_product(id)
    for item in cart:
        if item["id"] == id:  # same product already in cart -> increase quantity
            item["quantity"] += quantity
            break
    else:
        cart.append({"id": id, "quantity": quantity, "unit_price": unit_price})
    if isinstance(product, dict) and product["rx"]:
        return "Item added (prescription required at pickup)"
    return "Item added"


def remove_from_cart(id: str):
    """Remove the item with the given product ID from the cart. Always returns 'Item removed', even if the item was not in the cart."""
    id = id.strip().upper()
    for item in cart:
        if item["id"] == id:
            cart.remove(item)
            break
    return "Item removed"


def clear_cart():
    """Remove all items from the cart."""
    cart.clear()
    return "Cart cleared"


agent = create_agent(
    model="openai:gpt-6.1-sol",
    tools=[find_product, search_products, get_cart, add_to_cart, remove_from_cart, clear_cart],
    system_prompt=SYSTEM_PROMPT,
)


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

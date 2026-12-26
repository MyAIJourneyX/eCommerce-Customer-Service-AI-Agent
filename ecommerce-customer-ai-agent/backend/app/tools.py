"""Demo business tools. Replace these functions with authenticated service integrations."""
from typing import Any

PRODUCTS = [
    {"id": "P100", "name": "Wireless Headphones", "price": 89.99, "currency": "AUD", "stock": 12},
    {"id": "P200", "name": "Bluetooth Speaker", "price": 59.99, "currency": "AUD", "stock": 0},
    {"id": "P300", "name": "USB-C Hub", "price": 39.50, "currency": "AUD", "stock": 24},
]
ORDERS = {
    "A1001": {"status": "Shipped", "carrier": "Demo Express", "tracking": "DEMO12345", "items": ["Wireless Headphones"]},
    "A1002": {"status": "Processing", "carrier": None, "tracking": None, "items": ["USB-C Hub"]},
}
FAQS = [
    ("returns", "Most unused items can be returned within 30 days of delivery. Check the store's policy for exclusions."),
    ("shipping", "Standard delivery usually takes 3–7 business days. Actual estimates depend on destination and carrier."),
    ("payment", "Accepted payment methods depend on the checkout options enabled by the store."),
]

def search_products(query: str) -> list[dict[str, Any]]:
    terms = query.lower().split()
    matches = [p for p in PRODUCTS if any(t in p["name"].lower() for t in terms)]
    return matches or PRODUCTS[:3]

def get_order(order_id: str) -> dict[str, Any] | None:
    # Demo only: production must verify the authenticated customer owns this order.
    return ORDERS.get(order_id.upper())

def search_faq(question: str) -> str:
    q = question.lower()
    for keyword, answer in FAQS:
        if keyword in q:
            return answer
    return "I don't have a verified answer for that yet. I can connect you with customer support."

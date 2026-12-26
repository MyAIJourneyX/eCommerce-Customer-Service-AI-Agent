import json
import os
from openai import OpenAI
from .tools import search_products, get_order, search_faq

SYSTEM_PROMPT = """You are a helpful e-commerce customer support assistant.
Be clear and concise. Never invent order, inventory, price, delivery, or policy facts.
Use the available tools for product, order, and FAQ questions.
Order lookup is demo-only; do not imply identity verification is implemented.
If information is unavailable, say so and offer human support."""

TOOLS = [
    {"type": "function", "name": "search_products", "description": "Search demo products by name or keywords.",
     "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"], "additionalProperties": False}},
    {"type": "function", "name": "get_order", "description": "Look up a demo order by order ID.",
     "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"], "additionalProperties": False}},
    {"type": "function", "name": "search_faq", "description": "Find a demo FAQ answer about shipping, returns, or payment.",
     "parameters": {"type": "object", "properties": {"question": {"type": "string"}}, "required": ["question"], "additionalProperties": False}},
]

def run_tool(name: str, args: dict):
    if name == "search_products":
        return search_products(args["query"])
    if name == "get_order":
        return get_order(args["order_id"]) or {"error": "Order not found in demo data."}
    if name == "search_faq":
        return search_faq(args["question"])
    return {"error": "Unknown tool"}

def mock_reply(message: str) -> str:
    q = message.lower()
    if any(x in q for x in ["order", "tracking", "where is"]):
        return "Please provide your demo order ID (for example, A1001) and I can look it up."
    if any(x in q for x in ["return", "refund", "shipping", "delivery", "payment"]):
        return search_faq(message)
    results = search_products(message)
    items = "\n".join(f"- {p['name']} — ${p['price']:.2f} {p['currency']} (stock shown: {p['stock']})" for p in results)
    return "Here are matching demo products:\n" + items

def respond(message: str) -> str:
    if os.getenv("USE_OPENAI", "false").lower() != "true" or not os.getenv("OPENAI_API_KEY"):
        return mock_reply(message)
    client = OpenAI()
    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        instructions=SYSTEM_PROMPT,
        input=message,
        tools=TOOLS,
    )
    # Handle a single tool round-trip, then ask the model to formulate the answer.
    outputs = []
    for item in response.output:
        if getattr(item, "type", None) == "function_call":
            args = json.loads(item.arguments)
            outputs.append({"type": "function_call_output", "call_id": item.call_id,
                            "output": json.dumps(run_tool(item.name, args))})
    if outputs:
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=SYSTEM_PROMPT,
            previous_response_id=response.id,
            input=outputs,
            tools=TOOLS,
        )
    return response.output_text or "I couldn't produce an answer just now. Please try again."

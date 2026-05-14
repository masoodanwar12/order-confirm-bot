"""
message.py
==========
Uses Groq AI (FREE) to generate a natural confirmation message.
"""

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def generate_message(order: dict) -> str:
    """
    Ask Groq to generate a natural, friendly order confirmation message.
    """
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    items_list = ", ".join(order["items"])
    total = order["total_price"]
    name = order["customer_name"]

    prompt = f"""
You are a friendly customer service agent for an online shop in Pakistan.
Generate a SHORT voice call message (max 3 sentences) to confirm an order.

Customer name: {name}
Items ordered: {items_list}
Total price: Rs.{total}

The message should:
- Greet the customer by name
- Mention the order briefly
- Ask them to press 1 to confirm or press 2 to cancel

Keep it natural, friendly, and in simple English.
Only return the message text, nothing else.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",   # Free Groq model
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=150
    )

    message = response.choices[0].message.content.strip()
    print(f"🤖 Groq generated message:\n   {message}\n")
    return message

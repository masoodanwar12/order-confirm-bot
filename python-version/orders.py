"""
orders.py
=========
Saves and manages customer orders.
"""

import json
import os
from datetime import datetime, timedelta

ORDERS_FILE = "orders.json"


def load_orders():
    """Load all orders from file."""
    if not os.path.exists(ORDERS_FILE):
        return []
    with open(ORDERS_FILE, "r") as f:
        return json.load(f)


def save_orders(orders):
    """Save all orders to file."""
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f, indent=2)


def add_order(customer_name: str, phone: str, items: list, total_price: float, delay_hours: float = 1):
    """
    Add a new order.
    delay_hours → how many hours to wait before calling (default: 1 hour)
    """
    orders = load_orders()

    # Calculate when to call
    call_time = datetime.now() + timedelta(hours=delay_hours)

    order = {
        "id": len(orders) + 1,
        "customer_name": customer_name,
        "phone": phone,
        "items": items,
        "total_price": total_price,
        "order_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "call_time": call_time.strftime("%Y-%m-%d %H:%M:%S"),
        "status": "pending",       # pending → called → confirmed / cancelled
        "call_status": "waiting"   # waiting → done
    }

    orders.append(order)
    save_orders(orders)

    print(f"📦 Order #{order['id']} added for {customer_name}")
    print(f"   Items: {', '.join(items)}")
    print(f"   Total: Rs.{total_price}")
    print(f"   📞 Will call at: {call_time.strftime('%I:%M %p')}")

    return order


def update_order_status(order_id: int, status: str, call_status: str = None):
    """Update order confirmation status."""
    orders = load_orders()
    for order in orders:
        if order["id"] == order_id:
            order["status"] = status
            if call_status:
                order["call_status"] = call_status
            break
    save_orders(orders)


def get_pending_calls():
    """Get all orders that are due for a call right now."""
    orders = load_orders()
    now = datetime.now()
    due = []
    for order in orders:
        call_time = datetime.strptime(order["call_time"], "%Y-%m-%d %H:%M:%S")
        if order["call_status"] == "waiting" and now >= call_time:
            due.append(order)
    return due


def show_all_orders():
    """Print all orders nicely."""
    orders = load_orders()
    if not orders:
        print("📭 No orders yet.")
        return

    print("\n📋 ALL ORDERS:")
    print("-" * 50)
    for o in orders:
        print(f"  #{o['id']} | {o['customer_name']} | Rs.{o['total_price']} | {o['status'].upper()}")
    print("-" * 50)

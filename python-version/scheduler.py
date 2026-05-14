"""
scheduler.py
============
Runs in background, checks every 30 seconds if any order is due for a call.
When due → generates message with Groq → makes call with Twilio.
"""

import time
from orders import get_pending_calls, update_order_status
from message import generate_message
from caller import make_confirmation_call


def process_due_orders():
    """Check and call all orders that are due right now."""
    due_orders = get_pending_calls()

    if not due_orders:
        return  # Nothing due yet

    print(f"\n🔔 {len(due_orders)} order(s) due for confirmation call!\n")

    for order in due_orders:
        print(f"📦 Processing Order #{order['id']} — {order['customer_name']} ({order['phone']})")

        # Step 1: Generate message using Groq (FREE AI)
        message = generate_message(order)

        # Step 2: Make the call using Twilio
        result = make_confirmation_call(
            phone=order["phone"],
            message=message,
            order_id=order["id"]
        )

        # Step 3: Update order status
        if result == "success":
            update_order_status(order["id"], status="called", call_status="done")
            print(f"✅ Order #{order['id']} — Call sent successfully!\n")
        else:
            update_order_status(order["id"], status="call_failed", call_status="done")
            print(f"❌ Order #{order['id']} — Call failed!\n")


def start_scheduler(check_interval: int = 30):
    """
    Start the scheduler loop.
    Checks every 30 seconds for due calls.
    """
    print(f"🔄 Scheduler started — checking every {check_interval} seconds...")

    while True:
        try:
            process_due_orders()
            time.sleep(check_interval)

        except KeyboardInterrupt:
            print("\n\n🛑 Scheduler stopped. Goodbye!\n")
            break

        except Exception as e:
            print(f"⚠️  Error in scheduler: {e}")
            time.sleep(check_interval)

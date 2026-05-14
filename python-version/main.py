"""
Order Confirmation Call Bot
============================
When a customer places an order, after X hours,
the system automatically calls them for confirmation.

Usage:
    python main.py                    → Start the system
    python main.py --demo             → Test with a demo order right now
"""

import argparse
from orders import add_order, show_all_orders
from scheduler import start_scheduler


def main():
    parser = argparse.ArgumentParser(description="Order Confirmation Call Bot")
    parser.add_argument("--demo", action="store_true", help="Add a demo order and call immediately")
    args = parser.parse_args()

    print("\n" + "=" * 55)
    print("       📦 ORDER CONFIRMATION CALL BOT")
    print("=" * 55)

    if args.demo:
        print("\n🧪 Demo Mode — Adding test order...\n")
        add_order(
            customer_name="Ahmed",
            phone="+923409319190",   # ← Change to your real number for testing
            items=["Shirt", "Shoes", "Watch", "Bag", "Belt"],
            total_price=4500,
            delay_hours=0.003        # ~10 seconds for demo (not 1 hour)
        )
        print("✅ Demo order added! Call will go out in ~10 seconds...\n")
    else:
        # Add a real order example
        print("\n📝 Adding new order...\n")
        add_order(
            customer_name="Sara",
            phone="+92345694002",   # ← Change to customer's real number
            items=["Kurta", "Dupatta", "Sandals", "Earrings", "Bag"],
            total_price=3200,
            delay_hours=1            # Call after 1 hour
        )
        print("✅ Order added! Customer will be called in 1 hour.\n")

    # Show all orders
    show_all_orders()

    # Start the scheduler (watches for due calls)
    print("\n⏳ Scheduler running... waiting for call time.\n")
    print("   Press Ctrl+C to stop.\n")
    start_scheduler()


if __name__ == "__main__":
    main()

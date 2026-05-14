"""
caller.py
=========
Uses Twilio to make the actual phone call.
Speaks the message and waits for customer to press 1 or 2.
"""

import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()


def make_confirmation_call(phone: str, message: str, order_id: int) -> str:
    """
    Call the customer and speak the confirmation message.
    Returns: 'success' or 'failed'
    """
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token  = os.getenv("TWILIO_AUTH_TOKEN")
    twilio_number = os.getenv("TWILIO_PHONE_NUMBER")

    client = Client(account_sid, auth_token)

    # TwiML — tells Twilio what to say and do during the call
    twiml = f"""
    <Response>
        <Say voice="alice" language="en-US">{message}</Say>
        <Gather numDigits="1" timeout="10">
            <Say voice="alice">Press 1 to confirm your order. Press 2 to cancel.</Say>
        </Gather>
        <Say voice="alice">We did not receive your input. We will try again later. Goodbye!</Say>
    </Response>
    """

    try:
        call = client.calls.create(
            twiml=twiml,
            to=phone,
            from_=twilio_number
        )
        print(f"📞 Call placed! SID: {call.sid}")
        print(f"   Calling: {phone}")
        return "success"

    except Exception as e:
        print(f"❌ Call failed: {e}")
        return "failed"

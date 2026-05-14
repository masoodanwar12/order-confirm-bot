# 🛒 Order Confirm Bot

> Automatically sends WhatsApp order confirmations to customers using Google Sheets + Groq AI + Twilio — available in both Python and n8n.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-Workflow-orange?logo=n8n&logoColor=white)
![Twilio](https://img.shields.io/badge/Twilio-WhatsApp-red?logo=twilio&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-AI-purple)
![License](https://img.shields.io/badge/license-MIT-green)

---

## 📌 What It Does

When a new order is added to your Google Sheet, this bot:

1. 🔍 Detects the new row with `call_status = waiting`
2. 🤖 Uses **Groq AI** to generate a friendly, personalized confirmation message in Urdu/English
3. 📲 Sends the message via **Twilio WhatsApp**
4. ✅ Updates the sheet with call status (`done` or `call_failed`)

---

## 📁 Project Structure

```
order-confirm-bot/
├── python-version/        ← Run with Python locally or on a server
│   ├── main.py            ← Entry point (--demo mode supported)
│   ├── scheduler.py       ← APScheduler: polls sheet every minute
│   ├── orders.py          ← Reads new orders from Google Sheets
│   ├── message.py         ← Groq AI message generation
│   ├── caller.py          ← Twilio WhatsApp sender
│   └── requirements.txt   ← Python dependencies
│
├── n8n-version/           ← Import into n8n, no coding needed
│   ├── workflow.json      ← Full n8n workflow
│   └── README.md          ← n8n setup instructions
│
└── README.md              ← You are here
```

---

## ⚡ Quick Start

### Option 1 — Python Version

```bash
# 1. Install dependencies
pip install -r python-version/requirements.txt

# 2. Add your credentials to .env
cp python-version/.env.example python-version/.env

# 3. Run in demo mode (no real messages sent)
python python-version/main.py --demo

# 4. Run for real
python python-version/main.py
```

### Option 2 — n8n Version

1. Open your n8n instance
2. Click **+ New Workflow**
3. Top-right menu → **Import from file**
4. Select `n8n-version/workflow.json`
5. Add your credentials (Google Sheets, Twilio, Groq)
6. Activate the workflow ✅

---

## 🔧 Environment Variables

Create a `.env` file inside `python-version/`:

```env
# Google Sheets
GOOGLE_SHEET_ID=your_sheet_id_here

# Groq AI
GROQ_API_KEY=your_groq_api_key

# Twilio
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
```

---

## 📊 Google Sheet Structure

Your sheet (`Sheet1`) must have these columns:

| Column | Description |
|---|---|
| `order_id` | Unique order ID |
| `customer_name` | Customer's name |
| `phone` | Phone number (e.g. `923001234567`) |
| `items` | Items ordered |
| `total_price` | Total in PKR |
| `order_time` | Order timestamp |
| `status` | Order status |
| `call_status` | Set to `waiting` for new orders |
| `call_sid` | Filled by bot after sending |
| `called_at` | Timestamp of message sent |

---

## 🚨 Common Errors

| Error | Fix |
|---|---|
| `The number is unverified` | Go to Twilio Console → Verified Caller IDs → add your number |
| `Invalid API Key` | Check your `.env` file for correct Groq/Twilio keys |
| `Sheet not found` | Make sure your Google Sheet ID is correct and shared |

---

## 🛠️ Built With

- [Python](https://python.org) + [APScheduler](https://apscheduler.readthedocs.io/)
- [n8n](https://n8n.io) — Open-source workflow automation
- [Groq API](https://groq.com) — Fast AI inference (Llama 3.1)
- [Twilio](https://twilio.com) — WhatsApp messaging
- [Google Sheets API](https://developers.google.com/sheets)

---

## 📄 License

MIT — free to use and modify.
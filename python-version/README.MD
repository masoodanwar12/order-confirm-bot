# 📦 Order Confirm Bot

An automated phone call system that confirms customer orders using **Groq AI** (free) for message generation and **Twilio** for voice calls. When an order is placed, the bot waits a set delay, then calls the customer — speaks a friendly AI-generated message — and asks them to press **1 to confirm** or **2 to cancel**.

---

## ✨ Features

- 🤖 **AI-generated messages** via Groq (LLaMA 3.3 70B) — natural, friendly, human-like
- 📞 **Automated voice calls** via Twilio — calls real phone numbers
- ⏰ **Smart scheduler** — runs in background, triggers calls at the right time
- 💾 **JSON-based order storage** — no database needed
- 🧪 **Demo mode** — test everything end-to-end in ~10 seconds
- 🇵🇰 Built for Pakistani e-commerce workflows (Rs. pricing, local numbers)

---

## 🗂️ Project Structure

```
order-confirm-bot/
│
├── main.py          → Entry point, adds orders & starts scheduler
├── scheduler.py     → Background loop, checks & triggers due calls
├── orders.py        → Order CRUD (add, load, save, update, get pending)
├── message.py       → Groq AI message generator
├── caller.py        → Twilio voice call maker
├── orders.json      → Auto-created order storage file
├── .env             → API keys (not committed to git)
├── .env.example     → Template for environment variables
└── requirements.txt → Python dependencies
```

---

## ⚙️ Setup

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/order-confirm-bot.git
cd order-confirm-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example file and fill in your keys:

```bash
cp .env.example .env
```

```env
# .env

GROQ_API_KEY=your_groq_api_key_here
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
```

| Variable | Where to get it |
|---|---|
| `GROQ_API_KEY` | [console.groq.com](https://console.groq.com) — Free |
| `TWILIO_ACCOUNT_SID` | [twilio.com/console](https://twilio.com/console) |
| `TWILIO_AUTH_TOKEN` | [twilio.com/console](https://twilio.com/console) |
| `TWILIO_PHONE_NUMBER` | Your Twilio number (buy one in console) |

---

## 🚀 Usage

### 🧪 Demo Mode (calls in ~10 seconds)

```bash
python main.py --demo
```

Tests the full pipeline instantly — adds a test order with a 10-second delay and calls the number.

### 📦 Normal Mode (calls after 1 hour)

```bash
python main.py
```

Adds a real customer order and starts the scheduler. The customer is called after 1 hour.

### 🛑 Stop the scheduler

```
Ctrl + C
```

---

## 🔄 How It Works

```
Order placed
     │
     ▼
delay_hours passes (e.g. 1 hour or 10 seconds in demo)
     │
     ▼
Scheduler detects due order
     │
     ▼
Groq AI generates friendly voice message
     │
     ▼
Twilio calls customer's phone
     │
     ▼
Customer presses 1 (confirm) or 2 (cancel)
     │
     ▼
Order status updated in orders.json
```

---

## 📋 Order Status Flow

| Status | Meaning |
|---|---|
| `pending` + `waiting` | Order added, call not made yet |
| `called` + `done` | Call was made successfully |
| `call_failed` + `done` | Call attempt failed |

---

## 📦 Requirements

```
groq
twilio
python-dotenv
```

Install all at once:

```bash
pip install groq twilio python-dotenv
```

---

## 🔧 Customization

**Change call delay** (in `main.py`):
```python
delay_hours=0.003   # ~10 seconds (demo)
delay_hours=1       # 1 hour (production)
delay_hours=24      # next day
```

**Change scheduler check interval** (in `main.py`):
```python
start_scheduler(check_interval=30)   # check every 30 seconds
```

**Change AI model** (in `message.py`):
```python
model="llama-3.3-70b-versatile"   # default (free)
model="llama-3.1-8b-instant"      # faster, lighter
```

---

## ⚠️ Notes

- Twilio trial accounts can only call **verified numbers**. Verify your number at [twilio.com/console](https://twilio.com/console).
- Groq is completely **free** with generous rate limits.
- `orders.json` is auto-created — no manual setup needed.
- Never commit your `.env` file. It's in `.gitignore`.

---

## 📄 .gitignore (recommended)

```
.env
orders.json
__pycache__/
*.pyc
```

---

## 🙌 Built With

- [Groq](https://groq.com) — Free, ultra-fast LLM inference
- [Twilio](https://twilio.com) — Voice call API
- [LLaMA 3.3 70B](https://groq.com/model/llama-3.3-70b-versatile) — AI message generation

---

## 📬 Contributing

Pull requests are welcome! For major changes, open an issue first.
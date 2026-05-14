# 📦 Order Confirm Bot — n8n Version

Automated WhatsApp order confirmation workflow for Pakistani online shops.
New order in Google Sheets? Customer gets a personalized AI-generated message in seconds — no code needed.

![n8n](https://img.shields.io/badge/n8n-Workflow-orange?logo=n8n&logoColor=white)
![Twilio](https://img.shields.io/badge/Twilio-WhatsApp-red?logo=twilio&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-AI-purple)
![Google Sheets](https://img.shields.io/badge/Google_Sheets-Trigger-green?logo=googlesheets&logoColor=white)

---

## ⚡ How to Import

1. Open your n8n instance
2. Click **+ New Workflow**
3. Top-right menu (⋯) → **Import from file**
4. Select `workflow.json`
5. Add your credentials (see below)
6. Click **Activate** ✅

---

## 🔧 Credentials Required

You need to set up **4 credentials** in n8n before activating:

| Credential | Used For | Where to Get |
|---|---|---|
| Google Sheets OAuth2 (Trigger) | Watch for new rows | [Google Cloud Console](https://console.cloud.google.com) |
| Google Sheets OAuth2 | Update row status | Same as above |
| HTTP Header Auth | Groq AI API | [console.groq.com](https://console.groq.com) |
| Twilio API | Send WhatsApp message | [console.twilio.com](https://console.twilio.com) |

---

## 🔁 Workflow Flow

```
Google Sheets (new row)
        ↓
Is call_status = "waiting"?
        ↓ YES
Mark row as "processing"
        ↓
Wait 20 seconds
        ↓
Groq AI generates message
        ↓
Send WhatsApp via Twilio
        ↓
Success? ──── YES ──→ Mark row "done" → Log ✅
         └─── NO  ──→ Mark row "call_failed" → Log ❌
```

---

## 📊 Google Sheet Structure

Your sheet must have these exact column names:

| Column | Description | Example |
|---|---|---|
| `order_id` | Unique order ID | `ORD-001` |
| `customer_name` | Customer full name | `Ali Hassan` |
| `phone` | Phone with country code | `923001234567` |
| `items` | Items ordered | `2x Shirt, 1x Cap` |
| `total_price` | Total in PKR | `2500` |
| `order_time` | Order timestamp | `2024-01-15 14:30` |
| `status` | Order status | `confirmed` |
| `call_status` | Set to `waiting` for new orders | `waiting` |
| `call_sid` | Filled by bot after sending | auto |
| `called_at` | Timestamp of message sent | auto |

---

## 🤖 AI Message

The bot uses **Groq AI (Llama 3.1)** to generate a friendly 2-sentence WhatsApp message like:

> *"Assalam o Alaikum Ali! Your order of 2x Shirt, 1x Cap worth Rs.2500 has been confirmed and will be delivered soon. 🎉"*

---

## 🚨 Common Errors

| Error | Fix |
|---|---|
| `The number is unverified` | Twilio trial accounts need verified numbers — add your number at console.twilio.com → Verified Caller IDs |
| `Authentication failed` | Re-connect your Google Sheets credential in n8n |
| `Groq API error` | Check your API key in the HTTP Header Auth credential |
| Workflow not triggering | Make sure `call_status` column has value `waiting` (lowercase) |

---

## 📁 Files

```
n8n-version/
├── workflow.json   ← Import this into n8n
└── README.md       ← You are here
```

---

> For the Python version, see [`python-version/`](../python-version/)
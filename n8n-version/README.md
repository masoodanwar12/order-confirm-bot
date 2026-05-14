# n8n Version

This is the n8n automation workflow for the order confirmation bot.

## How to import
1. Open your n8n instance
2. Click **+ New Workflow**
3. Top-right menu → **Import from file**
4. Select `workflow.json`

## What it does
- Watches Google Sheets for new orders
- Generates AI confirmation message via Groq
- Sends WhatsApp message via Twilio
- Updates sheet with call status

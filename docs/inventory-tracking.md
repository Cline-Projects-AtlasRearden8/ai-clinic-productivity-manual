# Inventory Tracking with Local AI

Clinic supply management is often overlooked until something critical is missing. This chapter shows how to use local AI and simple MCP-assisted spreadsheets to track inventory, automate reorder alerts, and maintain real-time visibility without expensive software or cloud dependencies.

## The Inventory Problem

At a typical small clinic, the front-desk coordinator manually checks supply stock once per week, records counts on a paper sheet, and places orders when stock runs low. This reactive approach leads to:

- Stockouts of critical items (gloves, alcohol swabs, printer paper) at inconvenient times
- Overstocking of items with short shelf lives, wasting money and storage space
- Inconsistent tracking — counts depend on who's doing the checking that day
- 30+ minutes per week of administrative time spent on manual inventory management

For a clinic with 10–20 staff members, these problems compound: multiple people ordering the same items, expired supplies discovered during audits, and no reliable data on consumption patterns.

## AI-Powered Inventory Tracking

The solution is to maintain a simple spreadsheet where each row represents a supply item, and use local AI to analyze consumption patterns, generate reorder alerts, and predict future needs — all running on your office computer without sending any data to the cloud.

### The Spreadsheet Setup

Create a spreadsheet (Google Sheets, Excel, or LibreOffice Calc) with these columns:

| Item Name | Current Stock | Minimum Stock | Maximum Stock | Average Weekly Usage | Days Since Last Order | Supplier Name | Order Lead Time | Last Order Date | Cost Per Unit |
|-----------|--------------|---------------|---------------|---------------------|----------------------|---------------|-----------------|-----------------|--------------|
| N95 masks | 45 | 30 | 100 | 5 | 14 | MedSupply Co | 7 | 2025-01-15 | $0.45 |
| Alcohol swabs | 120 | 50 | 300 | 15 | 3 | MedSupply Co | 7 | 2025-01-18 | $0.08 |
| Exam gloves (large) | 200 | 60 | 500 | 25 | 5 | Global Medics | 10 | 2025-01-20 | $0.12 |
| Hand sanitizer | 3 | 2 | 6 | 0.5 | 30 | BioClean Inc | 14 | 2024-12-01 | $3.50 |
### Using Local AI to Analyze Consumption

### Prompt: Analyze Current Stock Levels
### Prompt: Predict Future Order Quantities
### How to Use These Prompts in Practice
### Time Savings Calculation
### MCP Server for Inventory Automation
### Getting Started

See the Getting Started chapter for Ollama installation, model selection, and MCP server setup. Once those are complete, export your current supply list as a simple spreadsheet and try the analysis prompts with your local AI.

For clinics that want full automation, the MCP server can support a more sophisticated workflow:

- Automated weekly checks: A cron job reads the spreadsheet, sends the analysis prompt to the MCP server, and emails or SMSes the priority list to the coordinator
- Reorder auto-generation: The MCP server can generate a purchase order CSV that can be imported into your vendor's ordering system
- Consumption trend tracking: Over time, the LLM identifies seasonal patterns, helping you order the right quantities for flu season, holidays, etc.

A minimal MCP inventory setup:

mcp-server serve --model llama3.2:3b --port 8000 --mode inventory

Then use a simple weekly script:

python3 inventory_analysis.py | mail -s "Clinic Inventory Alerts" coordinator@clinic.example

Old way: Manual weekly check (30 minutes), plus unexpected restocking trips (45 minutes/month), plus time spent dealing with stockouts (15 minutes/incident × 4 incidents/month = 60 minutes).

New way: Export data (2 minutes) + AI analysis prompt (1 minute to send) + review recommendations (3 minutes) + place orders (3 minutes) + update spreadsheet (2 minutes) = 9 minutes total.

Savings: 81 minutes per week, 6.7 hours per month.

Plus: Data-driven ordering means you buy what you actually need, when you need it. Over a year, this can reduce supply costs by 15–25% by eliminating overstock and emergency purchases at premium prices.

#### Option 1: Manual Prompt & LLM Response (simplest)

1. Export your spreadsheet as CSV or copy the data as text
2. Paste the data into the {{spreadsheet_data}} field
3. Send the prompt to Ollama (direct API or MCP server)
4. Review the LLM's analysis and recommendations
5. Update your spreadsheet based on the recommendations

#### Option 2: MCP Server Integration (slightly more setup)

If you have an MCP server running, you can create a simple Python script that reads your spreadsheet and sends prompts to the MCP server:

```python
import requests
import csv

# Read spreadsheet data
with open('inventory.csv', 'r') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# Analyze reorder needs
prompt = f"""Analyze this clinic inventory spreadsheet. For each item where current_stock 
is below minimum_stock, generate a reorder alert. For items where current_stock 
is above maximum_stock, flag potential overstock. Calculate the estimated 
days-of-supply for each item based on average_weekly_usage and current_stock. 
Output a prioritized list of items that need attention, with the most urgent first. 
Include the projected stockout date for any item below minimum_stock.

Spreadsheet data:
"""
for row in rows:
    prompt += f"item_name={row['item_name']}, current_stock={row['current_stock']}, minimum_stock={row['minimum_stock']}, maximum_stock={row['maximum_stock']}, average_weekly_usage={row['average_weekly_usage']}, days_since_last_order={row['days_since_last_order']}, order_lead_time={row['order_lead_time']}, supplier_name={row['supplier_name']}, last_order_date={row['last_order_date']}\n"

resp = requests.post("http://localhost:8000/mcp", json={"prompt": prompt})
result = resp.json()
print(result["response"])
```

Based on this clinic inventory spreadsheet, predict the order quantity needed for each item over the next 30 days. Assume weekly usage remains constant at the stated average. For each item, calculate: (1) projected usage over 30 days, (2) current stock minus projected usage = projected ending stock, (3) order quantity needed to reach minimum_stock level after 30 days. Output a table with item_name, projected_30_day_usage, projected_ending_stock, and recommended_order_quantity. Use these placeholders: {{item_name}}, {{current_stock}}, {{average_weekly_usage}}, {{minimum_stock}}, {{maximum_stock}}. Do not invent data — use only what's in the spreadsheet.

Spreadsheet data:
{{spreadsheet_data}}

Analyze this clinic inventory spreadsheet. For each item where current_stock is below minimum_stock, generate a reorder alert. For items where current_stock is above maximum_stock, flag potential overstock. Calculate the estimated days-of-supply for each item based on average_weekly_usage and current_stock. Output a prioritized list of items that need attention, with the most urgent first. Include the projected stockout date for any item below minimum_stock. Use these placeholders: {{item_name}}, {{current_stock}}, {{minimum_stock}}, {{maximum_stock}}, {{average_weekly_usage}}, {{days_since_last_order}}, {{order_lead_time}}, {{supplier_name}}, {{last_order_date}}. Do not invent data — use only what's in the spreadsheet.

Spreadsheet data:
{{spreadsheet_data}}

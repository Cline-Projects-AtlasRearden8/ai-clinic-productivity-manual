# Patient Communication Templates with Local AI

Consistent, clear patient communication is essential — but re-typing the same message variants for every patient wastes hours each week. This chapter shows how to generate standardized templates using local AI, customize them for specific scenarios, and maintain your clinic's voice without hiring a copywriter.

## Common Communication Scenarios

Clinic staff routinely need to send messages for these situations: appointment confirmations, post-visit follow-ups, recall/reminder messages, billing/balance notices, new patient welcome, and office closure notifications.

Instead of writing each from scratch, you'll use a single prompt framework that generates the right message for any scenario.

## The Prompt Framework

Every prompt in this manual follows a consistent structure: Write a [SCENARIO] message in [CLINIC TONE] tone. Include these placeholders: [list of placeholders]. Keep it under [WORD COUNT] words. Do [or Dont] [specific guidance].

By varying only the bracketed parts, you generate dozens of message types from the same prompt structure.

### Example 1: Post-Visit Follow-Up

Write a post-visit follow-up message in a warm, professional clinic tone. Include these placeholders: {{patient_name}}, {{visit_date}}, {{provider_name}}. Ask how they're feeling and offer to answer questions. Keep under 60 words. Do not include any medical advice or diagnosis.

### Example 2: Annual Recall

Write an annual recall/reminder message in a friendly, welcoming tone. Include these placeholders: {{patient_name}}, {{current_date}}, {{last_visit_date}}. Mention it's time for their routine checkup. Provide a link to book online: {{booking_link}}. Keep under 50 words.

### Example 3: Balance Reminder

Write a friendly balance reminder message in a polite, professional tone. Include these placeholders: {{patient_name}}, {{amount_owed}}, {{due_date}}, and a payment link: {{payment_link}}. State this is just a reminder, not a demand. Keep under 40 words.

## Generating Templates with Ollama

Here's how to generate any of these templates in practice:

### Single Prompt (manual copy-paste)

```bash
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{"model": "llama3.2", "prompt": "Write a post-visit follow-up message in a warm, professional clinic tone. Include these placeholders: {{patient_name}}, {{visit_date}}, {{provider_name}}. Ask how they\'re feeling and offer to answer questions. Keep under 60 words. Do not include any medical advice or diagnosis."}'
```

### Using the MCP Server (one-liner)

If your MCP server is running on port 8000:

```bash
curl -X POST http://localhost:8000/mcp \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Write a post-visit follow-up message in a warm, professional clinic tone. Include these placeholders: {{patient_name}}, {{visit_date}}, {{provider_name}}. Ask how they\'re feeling and offer to answer questions. Keep under 60 words. Do not include any medical advice or diagnosis."}'
```

The server returns the generated text, which you can copy into your email client, patient portal message, or SMS system.

## Building a Template Library

### Step 1: Create a "templates" spreadsheet

Set up columns: template_name (e.g., post_visit_followup, annual_recall, balance_reminder), prompt (the full prompt text), generated_message (the LLM output), last_used (date), notes (any customizations for your specific clinic).

### Step 2: Populate the first 5 templates

Use the examples above, or create your own. For each: send the prompt to Ollama (via direct API or MCP), copy the output into the generated_message column, test it with a real patient name and dates to verify it makes sense, adjust the prompt if needed (e.g., "make it warmer," "add the clinic address").

### Step 3: Review and Refine

After using each template 3-5 times, note what works and what doesn't. Maybe the balance reminder needs a softer tone, or the annual recall needs a specific clinic phone number. Update the prompt and regenerate.

### Step 4: Train Staff

Once you have 5-7 reliable templates, train the front-desk team on how to: fill in the placeholders for the specific patient, review the generated message (2-minute task), send it via the preferred channel (portal, SMS, email), and update the template library over time.

## MCP-Powered Batch Generation

For clinics that want to generate multiple templates at once, the MCP server supports batch prompts. Create a simple Python script that sends multiple prompts and collects the responses.

## Time Savings Estimate

Imagine you send 10 post-visit follow-ups per week, 4 annual recall messages per month, and 3 balance reminders per week — roughly 40 messages total monthly.

Old way: 5 minutes per message to think, type, review = 200 minutes (3.3 hours)

New way: Fill placeholders: 1 minute per message = 40 minutes. Generate via AI: 1 minute total (one MCP call or batch). Review 40 messages: 20 minutes (30 seconds each). Total: ~61 minutes vs. 200 minutes — a 70% reduction.

Plus: Templates ensure consistent voice and reduce the risk of omitting key information (like booking links or phone numbers).
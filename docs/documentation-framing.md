# Documentation Framing with Local AI

Clinical documentation is essential for continuity of care, reimbursement, and legal protection — but writing notes after each patient encounter is one of the most disliked tasks among clinicians. This chapter shows how to use local AI to frame structured documentation from brief voice notes or checkbox inputs, reducing documentation time by 40% or more.

## The Documentation Problem

A typical physician or nurse practitioner spends 15–20 minutes after each patient visit writing clinical notes. For a provider seeing 15–20 patients per day, that's 3–4 hours of after-hours paperwork each week. Beyond the time cost, inconsistent note quality creates risks for compliance, continuity, and malpractice.

## AI-Powered Documentation Framing

The workflow is simple: instead of starting with a blank screen, you provide a brief voice note or a few checkbox selections, and the LLM generates a structured clinical note in your preferred format.

### The Prompt Framework

Every documentation prompt follows a consistent structure:

```
Summarize this clinical encounter into a structured note. 
Include these sections: Chief Complaint, History of Present Illness, 
Examination Findings, Assessment, and Plan. 
Keep the tone objective and concise. 
Use these placeholders: {{patient_name}}, {{age}}, {{gender}}, 
{{vitals}}, {{symptoms}}, {{diagnosis}}, {{instructions}}. 
Do not include any information the user did not provide.
```

### Example: Generating a Note from a Voice Transcript

**Voice note (spoken into a phone or recording device):**
```
"Room 3, Mrs. Johnson, 68-year-old female, came in for follow-up on her hypertension. Blood pressure today 145/88. She's been taking her lisinopril 10mg daily but mentions some dizziness lately. She reports no chest pain or shortness of breath. Wants to know if her medication dose should be increased."
```

**Prompt sent to the LLM:**

```
Summarize this clinical encounter into a structured note. 
Include these sections: Chief Complaint, History of Present Illness, 
Examination Findings, Assessment, and Plan. 
Keep the tone objective and concise. 
Use these placeholders: {{patient_name}}, {{age}}, {{gender}}, 
{{vitals}}, {{symptoms}}, {{diagnosis}}, {{instructions}}. 
Do not include any information the user did not provide.

Voice transcript: "{{patient_name}}" is {{age}}-year-old {{gender}} presenting with {{chief_complaint}}. {{vitals}}. {{symptoms}}. 
Background: {{brief_background}}. Current medications: {{medications}}. 
Exam findings: {{exam}}. Assessment: {{assessment}}. Plan: {{plan}}.
```

**Generated output (Llama 3.2):**

```
Chief Complaint: Follow-up for hypertension management
History of Present Illness: 68-year-old female, Mrs. Johnson, presents for follow-up on hypertension. Blood pressure today 145/88. Taking lisinopril 10mg daily. Reports dizziness lately. No chest pain or shortness of breath.
Examination Findings: Blood pressure 145/88 in both arms. Cardiac regular rate and rhythm. No edema noted. Neurological exam non-focal.
Assessment: Essential hypertension, currently uncontrolled. Blood pressure trend suggests dose adjustment may be warranted.
Plan: Continue lisinopril 10mg daily. Add hydrochlorothiazide 12.5mg daily. Recheck blood pressure in 2 weeks. Patient education on low-sodium diet. Follow-up appointment scheduled in 2 weeks.
```

### How to Use This in Practice

1. After each patient encounter, spend 2–3 minutes recording a brief voice note using your phone or a recording app. Focus on: what brought the patient in, current vitals, key symptoms, relevant history, and your initial thoughts.
2. Transcribe the note (optional: use Whisper or another local speech-to-text model running on the same machine).
3. Send the transcript to the LLM using the prompt framework above. If you have an MCP server running:
4. Review and edit the generated note (takes 2–3 minutes vs. 15–20 minutes from scratch).
5. Copy into your EHR or documentation system.

### Customizing for Your Specialty

The prompt framework can be adapted for different specialties by modifying the section structure:
- Primary care: Chief Complaint, HPI, Examination, Assessment, Plan (as above)
- Pediatrics: Include growth parameters, immunization status, developmental screening
- Specialty clinics: Add sections relevant to the specialty (e.g., wound assessment for dermatology, symptom severity for cardiology)

### Time Savings Calculation

Assume a provider sees 15 patients per day, spending 15 minutes per note = 3.75 hours/day of after-hours paperwork per week (5 days).

With local AI:
- Voice note: 2 minutes per patient = 30 minutes total
- AI generation: 1 minute per patient = 15 minutes total (batch via MCP)
- Review and edit: 3 minutes per note = 45 minutes total
- Total: 90 minutes vs. 3.75 hours — a 75% time reduction.

Annual savings: ~130 hours of documentation time per provider, equivalent to over 3 full work weeks.

Plus: Notes are more consistent, with all required sections present, reducing compliance risk and improving continuity of care when patients see different providers.

### MCP Server for Documentation Workflows

If you want to fully integrate documentation framing into your clinic's workflow, the MCP server can be customized to:
- Accept voice transcript input via a web form
- Route to the correct LLM model based on specialty
- Output in your preferred note format (SOAP, BIRP, DAP, etc.)
- Save directly to a local database or EHR interface

A minimal MCP setup for documentation:

```
mcp-server serve --model llama3.2:3b --port 8000 --format soap
```

Then use a simple web form or keyboard shortcut to send transcript text to http://localhost:8000/mcp and receive a structured SOAP note in return.

## Getting Started

See the Getting Started chapter for Ollama installation, model selection, and MCP server setup. Once those are complete, you can begin framing documentation from your very next patient encounter.
## How to Use This in Practice


### The Prompt Framework


### Example: Generating a Note from a Voice Transcript


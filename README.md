# AI Clinic Productivity Manual

A substantive beginner manual on using local AI and MCP servers to automate common clinic tasks: appointment scheduling prep, patient communication templates, documentation framing, and inventory tracking — for clinic staff who cope with manual paperwork and scattered tools.

## Table of Contents

- [Getting Started](docs/getting-started.md)
- [Appointment Scheduling Prep](docs/appointment-scheduling.md)
- [Patient Communication Templates](docs/patient-communication.md)
- [Documentation Framing](docs/documentation-framing.md)
- [Inventory Tracking](docs/inventory-tracking.md)

## Quick Start / Usage

Copy-paste these commands to get the manual running locally:

```bash
# 1. Clone this repo (or download the folder)
git clone https://github.com/your-repo/ai-clinic-productivity-manual.git
cd ai-clinic-productivity-manual

# 2. Install Ollama (local AI runtime)
# macOS: brew install ollama
# Ubuntu: curl -fsSL https://ollama.com/install.sh | bash
# Windows: download from https://ollama.com/download

# 3. Pull a lightweight model
ollama pull llama3.2

# 4. Start the Ollama server
ollama serve

# 5. Verify it's running
curl http://localhost:11434/api/tags

# 6. Run the integration test
python -m pytest tests/ -v
```

## Who This Is For

Clinic front-desk coordinators, administrative assistants, and small-practice staff (1–5 physicians, 10–20 staff) who are comfortable with paper-based workflows but overwhelmed by growing patient volumes. No prior AI or coding experience assumed.

## Manual Scope

This manual guides you through:

1. **Appointment Scheduling Prep** — Automate confirmation call drafts and schedule optimization
2. **Patient Communication Templates** — Generate consistent follow-up and recall messages
3. **Documentation Framing** – Convert voice notes or brief notes into structured clinical documentation
4. **Inventory Tracking** – Track supplies and PPE with simple MCP-assisted spreadsheets

All tools are local-first, offline, and designed for zero-code or low-code adoption by non-technical staff.

## License

MIT License. See LICENSE for details.
Copyright (c) 2026 Asdale Dynamics, LLC
# Getting Started with Local AI and MCP for Clinics

Welcome to the AI Clinic Productivity Manual. This guide is designed for clinic staff who want to harness local AI running on existing office hardware — no cloud subscriptions, no data leaving the premises, and no coding background required.

## Why Local AI?

Cloud-based AI services (OpenAI API, Anthropic, etc.) require internet connectivity, involve sending patient data to external servers, and cost money per request. **Local AI** runs on your own hardware using open-source runtimes like [Ollama](https://ollama.com). Benefits:

- **Zero per-request cost** after the initial setup
- **100% data privacy** — patient information never leaves your local network
- **Works offline** — essential for clinics with unreliable internet
- **One-time hardware investment** — use the Windows/macOS/Linux machine already on your desk

## What Is an MCP Server?

MCP (Model Context Protocol) is a lightweight local server that lets your applications talk to local LLMs using a simple, standard interface. Think of it as a "local API gateway" for LLMs. In this manual, the MCP server:

- Accepts simple HTTP requests from markdown tools or scripts
- Routes them to the correct Ollama model
- Returns structured output (JSON, markdown, or plain text)
- Handles conversation memory so you don't lose context between prompts

## Step 1: Install Ollama

### macOS
```bash
brew install ollama
```

### Ubuntu/Debian
```bash
curl -fsSL https://ollama.com/install.sh | bash
```

### Windows
1. Download the Windows installer from [ollama.com/download](https://ollama.com/download)
2. Run the installer
3. Restart your computer if prompted

## Step 2: Pull a Clinical-Suitable Model

Not all models are created equal. For clinic tasks, we recommend:

- **Llama 3.2 1B** — Fast, good for draft generation, runs on 4GB RAM
- **Llama 3.2 3B** — Better quality for documentation framing, needs 8GB RAM
- **Mistral 7B** — Highest quality, needs 16GB RAM but produces the most coherent output

Pull a model:

```bash
# Fast option for drafting confirmations
ollama pull llama3.2

# Higher quality for documentation
ollama pull llama3.2:3b
```

## Step 3: Start the Ollama Server

```bash
ollama serve
```

The server will run on `http://localhost:11434` by default. Keep this terminal window open — the server must be running for all the scripts in this manual to work.

## Step 4: Verify the Setup

```bash
curl http://localhost:11434/api/tags
```

You should see a JSON list of installed models. If you pulled `llama3.2`, it should appear in the list.

## Step 5: Test a Simple Prompt

```bash
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{"model": "llama3.2", "prompt": "Write a patient appointment confirmation message in a warm, professional tone. Include date, time, and location placeholders: {{date}}, {{time}}, {{location}}."}'
```

You'll receive a generated response. This is the fundamental building block for everything else in this manual.

## MCP Server Minimal Setup (Optional)

If you want to use the included Python scripts, start an MCP server:

```bash
# Install the mcp-client package
pip install mcp-client

# Start a minimal MCP server pointing at your Ollama model
mcp-server serve --model llama3.2 --port 8000
```

The MCP server will listen on `http://localhost:8000/mcp` and accept POST requests with a `prompt` field.

## Quick Checklist

- [ ] Ollama installed
- [ ] Model pulled (`ollama pull llama3.2`)
- [ ] Server running (`ollama serve`)
- [ ] `curl http://localhost:11434/api/tags` returns your model
- [ ] Simple prompt generates text (test above)
- [ ] (Optional) MCP server running on port 8000

Once this checklist is complete, you're ready to proceed to the individual topic guides.